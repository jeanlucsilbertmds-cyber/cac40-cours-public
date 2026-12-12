#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DES TRANCHES DE ShB1 (Sam 12-12-2026, Paris). Simulation uniquement : on vérifie un découpage d'épreuves,
aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — ShB1 rejoue, idée par idée, le calcul du Sharpe dégonflé « à la façon des auteurs » sur les 134
idées de B1 où au moins une version est jugée (tests/EPREUVES_DU_SHARPE_DEGONFLE_PAR_GROUPES_Mer_02-12-2026.py
--reproduire-b1). D'un tenant, elle a été coupée au passage GitHub 48911004157 après 19 136 s (code 124), avec 90 idées
sur 134 vérifiées, toutes vertes : il faudrait environ 28 000 s, au-delà des 6 h d'une tâche GitHub. Décision de
Jean-Luc du 12-12-2026 à 13h42 (« OK pour la voix 2 », action A3 d'A-1378) : la faire jouer EN ENTIER, en tranches.
La table (tests/LANCEMENT_DES_EPREUVES.json) porte donc « ShB1 » en FAMILLE : la tranche k sur N joue
« --reproduire-b1 --tranche k N ». Ces épreuves prouvent que le découpage ne perd ni ne double aucune idée, que la
plus longue tranche tient sous la durée d'une tâche, et que chaque sabotage du découpage fait rougir.

① RÔLE — Éprouver la famille « ShB1 » de la table, telle que le circuit la déplie, contre la vraie épreuve ShB1.
② CONTEXTE D'APPEL — À la main (machine du Chat, de Cowork) :
    python3 -B tests/EPREUVES_DES_TRANCHES_DE_SHB1_Sam_12-12-2026.py <racine>             les cas (quelques secondes)
    python3 -B tests/EPREUVES_DES_TRANCHES_DE_SHB1_Sam_12-12-2026.py <racine> --saboter   les cas, puis chaque sabotage
③ ENTRÉE — La racine d'un dépôt : tests/LANCEMENT_DES_EPREUVES.json, programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py,
  programmes/BANC_DES_STRATEGIES_SIMULEES.py, tests/EPREUVES_DU_SHARPE_DEGONFLE_PAR_GROUPES_Mer_02-12-2026.py,
  etudes/R505_V2/preuves/B1/T0.txt à T3.txt.
④ CONDITIONS D'ENTRÉE — Python 3.9+, numpy (l'épreuve ShB1 charge le banc).
⑤ SORTIE — Une ligne VERT/ROUGE par cas, puis « VERDICT ». UNE valeur : le code de sortie — 0 tout est vert (avec
  --saboter : en plus, chaque sabotage a fait rougir au moins un cas) · 1 un rouge, ou un sabotage resté vert · 2
  l'épreuve n'a pas pu tourner (fichier manquant, table illisible, option inconnue — R-734).
⑥ TRAITEMENT — Les tranches sont lues par FABRIQUER_LE_CIRCUIT_PUBLIC.tranches_du_circuit, la lecture même du
  circuit (R-708). Chaque tranche est passée à la VRAIE fonction `main` de l'épreuve ShB1, avec ses arguments tels
  que le circuit les remplace ; seule la fonction `e2` (le rejeu, environ 212 s par idée) est remplacée EN MÉMOIRE par
  un relevé des graines demandées. La référence est relue ici, indépendamment : les graines de T*.txt dont une
  largeur porte au moins un « juge » non vide.
  T1 la famille existe, N ≥ 2, ses codes sont ShB1T0 … ShB1T{N-1} · T2 chaque tranche rend le code 0 et au moins une
  idée · T3 l'union des tranches = les idées jugées de B1, sans doublon · T4 une tranche hors bornes (k = N) est
  REFUSÉE par ShB1 (code 2), jamais jouée en silence · T5 la tranche la plus longue, estimée, tient sous
  DUREE_D_UNE_EPREUVE_LONGUE (lue dans le fabricant).
  ESTIMATION DE T5 : facteur = 19 136 s (mesure du passage 48911004157) ÷ somme des « duree_s » de B1 des 90 premières
  idées jugées (celles que ce passage a vérifiées, dans l'ordre de tranche_des_idees(320, 0, 1)) ; durée d'une tranche
  = facteur × somme des « duree_s » de B1 de ses idées.
  SABOTAGES (chacun doit rougir) : S1 une tranche de MOINS jouée (k = 0 … N-2) · S2 une tranche de TROP jouée
  (k = 0 … N) · S3 la table rendue « d'un tenant » (ShB1 sans « tranches ») · S4 ShB1 choisit ses idées sans
  regarder k (tranche_des_idees(320, 0, 1) dans son `main`, texte remplacé en mémoire). Un ancien S5 (« la table à
  2 tranches ») est RESTÉ VERT le 12-12-2026 : 2 tranches tiennent aussi sous la durée d'une tâche à l'estimation
  (environ 14 000 s chacune) ; ce n'est pas un défaut, il a été retiré. Le dépassement de durée est mordu par S4
  (28 056 s par tranche).
⑦ UNITÉ — Durées en secondes ; tranches en nombre.
⑧ POURQUOI — R-731 : tout code écrit ou modifié passe une épreuve qui rougit sous sabotage ; une tranche oubliée
  laisserait des idées jamais vérifiées, et rien ne le dirait (même défaut que la note « LivrerSabotsT0 … T3 » du
  09-12-2026, qui ne jouait que la moitié des sabotages).
⑨ CE QUI CLOCHE — ① Le facteur 5,04 est UNE mesure, sur une machine GitHub, à une pointe donnée : les tranches
  peuvent être plus lentes si le code change encore. ② Le rejeu lui-même (e2) n'est PAS joué ici : seule la
  répartition est éprouvée ; les verdicts viennent des tranches sur GitHub. ③ Le refus de T4 passe par la
  ValueError de tranche_des_idees, que `main` rend en code 2.
⑩ EFFET — Lit des fichiers ; S3 écrit une copie de la table dans un dossier temporaire, effacé à la fin.
  N'écrit rien dans la racine.
⑪ TERMINAISON — Rend un code de sortie ; aucun sous-processus, aucun appel réseau.
"""
import contextlib
import glob
import importlib.util
import io
import json
import os
import shutil
import sys
import tempfile

FAMILLE = "ShB1"
EPREUVE = "tests/EPREUVES_DU_SHARPE_DEGONFLE_PAR_GROUPES_Mer_02-12-2026.py"
TABLE = "tests/LANCEMENT_DES_EPREUVES.json"
B1 = "etudes/R505_V2/preuves/B1"
GRAINE_B1 = 20261202           # GRAINE du banc B1 (programmes/BANC_DES_STRATEGIES_SIMULEES.py) : idée m ↔ GRAINE + 1000 m
MESURE_S = 19136               # passage GitHub 48911004157, ShB1 d'un tenant coupée (code 124)
IDEES_FAITES = 90              # idées vérifiées (vertes) avant la coupure, dans ce même passage
SELECTION_DE_SHB1 = "            tranche = banc.tranche_des_idees(320, k, n)\n"   # ancre de S4, une fois dans ShB1
SABOTAGES = ["S1_une_tranche_de_moins", "S2_une_tranche_de_trop", "S3_table_d_un_tenant",
             "S4_selection_sans_k"]


def charger(chemin, nom, texte=None):
    """Charge un module depuis un fichier, éventuellement depuis un texte remplacé en mémoire.
    ① RÔLE — import sans toucher sys.modules d'un autre · ② `cas` · ③ chemin, nom, texte (None : le fichier) ·
    ④ le fichier existe · ⑤ UNE valeur : le module [rend: 1] · ⑥ compile et exécute · ⑦ — · ⑧ S4 sabote en mémoire,
    jamais sur le disque · ⑨ — · ⑩ — · ⑪ rend ou lève. [sort: non]"""
    if texte is None:
        spec = importlib.util.spec_from_file_location(nom, chemin)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    import types
    mod = types.ModuleType(nom)
    mod.__file__ = chemin
    exec(compile(texte, chemin, "exec"), mod.__dict__)
    return mod


def reference(racine):
    """Rend (graines jugées dans l'ordre de m, {graine : duree_s}) relus dans T*.txt, sans passer par ShB1.
    ① RÔLE — la référence indépendante · ② `cas` · ③ racine · ④ T0.txt à T3.txt présents · ⑤ DEUX valeurs
    [rend: 2] · ⑥ lignes « IDEE {json} » ; jugée = une largeur porte un « juge » non vide · ⑦ secondes · ⑧ R-731 :
    la référence ne vient pas du code éprouvé · ⑨ — · ⑩ lit quatre fichiers · ⑪ rend ou lève FileNotFoundError.
    [sort: non]"""
    fichiers = sorted(glob.glob(os.path.join(racine, B1, "T[0-3].txt")))
    if len(fichiers) != 4:
        raise FileNotFoundError("%s/T0.txt à T3.txt : %d trouvé(s)" % (B1, len(fichiers)))
    duree, jugees = {}, []
    for f in fichiers:
        with open(f, encoding="utf-8") as h:
            for ligne in h:
                if ligne.startswith("IDEE "):
                    x = json.loads(ligne[5:])
                    duree[x["graine"]] = float(x["duree_s"])
                    if any(r.get("juge") for r in x["par_largeur"].values()):
                        jugees.append(x["graine"])
    jugees.sort(key=lambda g: (g - GRAINE_B1) // 1000)
    return jugees, duree


def jouer_les_tranches(racine, shb1, tranches):
    """Passe chaque tranche à la vraie `main` de ShB1, e2 remplacée par un relevé.
    ① RÔLE — ce que chaque tranche jouerait · ② `cas` · ③ racine, module ShB1, [(code, args, k, n)] · ④ args[0] est
    « {copie} » · ⑤ UNE valeur : {code : (code de sortie, [graines])} [rend: 1] · ⑥ args[0] → racine ; sortie
    imprimée de ShB1 avalée · ⑦ — · ⑧ éprouver le chemin réel (lecture des arguments, choix des idées) sans le rejeu
    · ⑨ — · ⑩ modifie shb1.e2 et shb1.ROUGES en mémoire · ⑪ rend. [sort: non]"""
    rendu = {}
    for code, args, _k, _n in tranches:
        vues = []
        shb1.e2 = lambda _r, idees, *_a, _v=vues: _v.extend(idees)
        del shb1.ROUGES[:]
        with contextlib.redirect_stdout(io.StringIO()):
            c = shb1.main([racine] + [a for a in args[1:]])
        rendu[code] = (c, list(vues))
    return rendu


def cas(racine, sabotage=None):
    """Joue T1 à T5 ; rend la liste des noms rouges.
    ① RÔLE — les cas, sains ou sous un sabotage · ② `main` · ③ racine, nom de sabotage ou None · ④ celles de
    l'en-tête · ⑤ UNE valeur : la liste des rouges [rend: 1] · ⑥ voir ⑥ de l'en-tête · ⑦ secondes · ⑧ R-731 ·
    ⑨ — · ⑩ imprime ; S3 écrit une table dans un dossier temporaire, effacé · ⑪ rend ou lève
    (FileNotFoundError, ValueError : code 2 dans `main`). [sort: non]"""
    rouges = []

    def ok(nom, cond, detail=""):
        print("  %s %s%s" % ("VERT " if cond else "ROUGE", nom, ("  — %s" % (detail,))[:400] if detail != "" else ""))
        if not cond:
            rouges.append(nom)

    sys.path.insert(0, os.path.join(racine, "programmes"))
    F = charger(os.path.join(racine, "programmes", "FABRIQUER_LE_CIRCUIT_PUBLIC.py"), "FABRIQUER_POUR_SHB1")
    racine_table, tmp = racine, None
    if sabotage == "S3_table_d_un_tenant":
        tmp = tempfile.mkdtemp(prefix="shb1_table_")
        os.makedirs(os.path.join(tmp, "tests"))
        with open(os.path.join(racine, TABLE), encoding="utf-8") as h:
            table = json.load(h)
        e = table["epreuves_longues"][FAMILLE]
        e.pop("tranches")
        e["arguments"] = ["{copie}", "--reproduire-b1"]
        with open(os.path.join(tmp, TABLE), "w", encoding="utf-8") as h:
            json.dump(table, h, ensure_ascii=False)
        racine_table = tmp
    try:
        tranches = [(t[0], t[2], t[4], t[5]) for t in F.tranches_du_circuit(racine_table) if t[3] == FAMILLE]
    finally:
        if tmp:
            shutil.rmtree(tmp, ignore_errors=True)
    n = tranches[0][3] if tranches else 0
    ok("T1 la famille %s existe, N = %d ≥ 2, codes %s…%s" % (FAMILLE, n, FAMILLE + "T0", FAMILLE + "T%d" % (n - 1)),
       n >= 2 and [t[0] for t in tranches] == [F.FORME_D_UNE_TRANCHE % (FAMILLE, k) for k in range(n)])
    if sabotage == "S1_une_tranche_de_moins":
        tranches = tranches[:-1]
    elif sabotage == "S2_une_tranche_de_trop" and tranches:
        a = list(tranches[-1][1])
        a[a.index("--tranche") + 1] = str(n)          # la tranche k = N, une de plus que la table
        tranches = tranches + [(F.FORME_D_UNE_TRANCHE % (FAMILLE, n), a, n, n)]
    texte = None
    chemin = os.path.join(racine, EPREUVE)
    if sabotage == "S4_selection_sans_k":
        with open(chemin, encoding="utf-8") as h:
            texte = h.read()
        if texte.count(SELECTION_DE_SHB1) != 1:
            raise FileNotFoundError("ancre de S4 introuvable une fois dans %s" % EPREUVE)
        texte = texte.replace(SELECTION_DE_SHB1, SELECTION_DE_SHB1.replace("(320, k, n)", "(320, 0, 1)"))
    shb1 = charger(chemin, "SHB1_POUR_TRANCHES", texte)
    jugees, duree = reference(racine)
    joue = jouer_les_tranches(racine, shb1, tranches)
    ok("T2 chaque tranche rend le code 0 et au moins une idée",
       bool(joue) and all(c == 0 and g for c, g in joue.values()),
       {k: (c, len(g)) for k, (c, g) in joue.items()})
    toutes = [g for _c, gs in joue.values() for g in gs]
    ok("T3 union des %d tranches = les %d idées jugées de B1, sans doublon" % (len(joue), len(jugees)),
       sorted(toutes) == sorted(jugees) and len(toutes) == len(set(toutes)),
       "jouées %d, distinctes %d, manquantes %d" % (len(toutes), len(set(toutes)), len(set(jugees) - set(toutes))))
    if n >= 1:
        hors = jouer_les_tranches(racine, shb1, [("hors", ["{copie}", "--reproduire-b1", "--tranche", str(n), str(n)],
                                                  n, n)])
        ok("T4 la tranche k = N = %d est refusée par ShB1 (code 2)" % n, hors["hors"][0] == 2, hors["hors"][0])
    facteur = MESURE_S / sum(duree[g] for g in jugees[:IDEES_FAITES])
    par_tranche = {k: round(facteur * sum(duree[g] for g in gs)) for k, (_c, gs) in joue.items()}
    plafond = F.DUREE_D_UNE_EPREUVE_LONGUE * 60
    pointe = max(par_tranche.values()) if par_tranche else 0
    ok("T5 tranche la plus longue estimée %d s ≤ %d s (facteur mesuré %.2f)" % (pointe, plafond, facteur),
       len(joue) >= 2 and 0 < pointe <= plafond, par_tranche)
    return rouges


def main(argv):
    """Le chef d'orchestre.
    ① RÔLE — lire la ligne de commande · ② la ligne de commande · ③ argv · ④ — · ⑤ UNE valeur : le code [rend: 1] ·
    ⑥ cas sains, puis (--saboter) chaque sabotage · ⑦ — · ⑧ — · ⑨ — · ⑩ imprime · ⑪ rend. [sort: non]"""
    if not argv or len(argv) > 2 or (len(argv) == 2 and argv[1] != "--saboter"):
        print("usage : <racine> [--saboter]")
        return 2
    racine = os.path.abspath(argv[0])
    try:
        print("CAS SAINS")
        rouges = cas(racine)
        code = 1 if rouges else 0
        if len(argv) == 2:
            for s in SABOTAGES:
                print("SABOTAGE %s" % s)
                r = cas(racine, s)
                print("  -> %s" % ("MORD (%s)" % ", ".join(r) if r else "RESTE VERT"))
                if not r:
                    code = 1
    except (FileNotFoundError, OSError, ValueError, KeyError, IndexError) as x:
        print("NON JUGÉ : %s : %s" % (type(x).__name__, x))
        return 2
    print("VERDICT : %s" % ("conforme" if code == 0 else "NON CONFORME"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
