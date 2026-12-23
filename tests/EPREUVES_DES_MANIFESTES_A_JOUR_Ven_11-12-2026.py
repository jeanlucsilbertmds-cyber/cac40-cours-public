#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Épreuves de R-118 : le manifeste d'un témoin figé dit ce que le lecteur unique en mesure aujourd'hui. Ven 11-12-2026.
Simulation uniquement, jamais d'ordre réel.

① RÔLE — Prouver, sur les VRAIES données, que `programmes/CONTROLER_LES_MANIFESTES.py` est vert sur le dépôt remis à
  jour, rouge sur le cas réel de la nuit du 10 au 11-12-2026 (l'ancien manifeste, archivé), rouge quand une entrée du
  lecteur change sans remesure, et que le garde-fou des livraisons l'appelle ; et que chaque preuve tombe quand on
  retire ce qu'elle prouve (R-731).
② CONTEXTE D'APPEL — À la main, par le relecteur, ou par la certification qui lance chaque fichier de tests/ avec la
  racine : `python3 -B tests/EPREUVES_DES_MANIFESTES_A_JOUR_Ven_11-12-2026.py <racine> [--saboter]`.
③ ENTRÉE — La racine d'un clone.
④ CONDITIONS D'ENTRÉE — Le témoin des 20 ans, son manifeste remesuré le 11-12-2026 et l'ancien manifeste archivé
  (ARCHIVE) sont au dépôt. Rien n'est écrit dans la racine : chaque monde est un dossier temporaire où programmes/ est
  copié et le reste RELIÉ (liens symboliques), sauf le fichier que le cas change.
⑤ SORTIE — Un code de sortie : 0 tous les cas verts (et, avec --saboter, chaque sabotage fait rougir SON cas) ; 1
  sinon ; 2 si l'épreuve n'a pas pu tourner (R-734).
  [rend: rien]
⑥ TRAITEMENT — M1 le dépôt tel quel : aucun défaut, au moins un manifeste confronté · M2 le VRAI cas : l'ancien
  manifeste (archivé) remis à côté du témoin → un défaut qui nomme le champ « trous » et AIR « NON DÉCIDÉE » →
  « DONNEE_PERDUE » · M3 la table des natures privée de sa vraie ligne SU 2001-01-15 SUSPENSION, sans remesure → un
  défaut sur « trous » qui nomme SU · M4 `refus_des_manifestes` du garde-fou des livraisons, PAR SON COMPORTEMENT : rien
  sur M1, un refus « MANIFESTE PÉRIMÉ » sur M2, un refus « NON MESURÉS » sans le programme de contrôle. Sabotages : S1 la
  comparaison du contrôle neutralisée → M2 et M3 rougissent · S2 le refus d'un manifeste périmé retiré du garde-fou → M4
  rougit · M5 (PD-1 du relu préparatoire 2 de Cowork) `main` du garde-fou met le rendu de `refus_des_manifestes(…)` dans ses refus,
  lu dans l'arbre syntaxique — S3 le retire · M6 (PD-2) le champ « doublons » changé seul → défaut sur « doublons » — S4
  réduit la comparaison à « trous » · M7 un manifeste qui n'est pas du JSON → « manifeste illisible » — S5 le saute ·
  M8 la ligne de commande rend 0, 1, 2 (à jour, périmé, sans ASSEMBLER) — S6 et S7 rendent 0.
⑦ UNITÉ — —
⑧ POURQUOI — DÉCISION DE JEAN-LUC DU VEN 11-12-2026 À 10H38 (BACKLOG A-1390, règle R-118), « 1 + regle » : le
  manifeste du témoin des 20 ans, figé le 10-12-2026 à 17h47, est resté périmé après que la table des causes des
  séances sans cours a été remplie le même soir à 23h17 (A-1386 ②) — 32 séances « NON DÉCIDÉE » devenues
  DONNEE_PERDUE ou SUSPENSION, total inchangé (4 507) —, et rien n'a rougi avant l'épreuve longue VingtAns de GitHub
  (P5). La règle demande un contrôle qui rougit tôt ; ces épreuves prouvent qu'il rougit pour la bonne raison
  (R-731 : épreuves à la main avec sabotages ; R-732 : un cas au moins vient d'une VRAIE ligne, ici l'ancien manifeste
  réel et la vraie ligne SU de la table).
⑨ CE QUI CLOCHE — M4 joue la fonction du garde-fou, pas `main` entier (plus de dix minutes) : que `main` l'appelle
  repose sur deux lignes, le rendu de `refus_des_manifestes(…)` puis `refus.append`, que M5 lit dans l'arbre syntaxique ; LIMITE
  (superviseur R-759 du 11-12-2026, PD-1) : M5 ne voit que le premier niveau de `main` (pas une branche morte depuis le
  22-12-2026) ; il prouve la présence de l'appel, pas qu'il s'exécute. Les liens symboliques supposent un système qui les accepte (Linux de GitHub et de l'agent).
⑩ EFFET — Écrit dans des dossiers temporaires, effacés à la fin.
⑪ TERMINAISON — Sort par sys.exit. Chaque monde est lu par le contrôle en quelques secondes ; aucun appel ne boucle.
  [sort: oui]
"""
import importlib.util
import os
import shutil
import sys
import tempfile

TEMOIN = "temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv"
MANIFESTE = TEMOIN[:-4] + "_MANIFESTE.json"
ARCHIVE = ("archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47_MANIFESTE_REMPLACE_PAR_LE_"
           "MANIFESTE_REMESURE_DU_11-12-2026_NATURES_DES_TROUS_A-1386.json")
NATURES = "donnees/NATURE_DES_TROUS.csv"
LIGNE_SU = "SU,2001-01-15,SUSPENSION,"          # la VRAIE ligne (R-732), début tel qu'écrit dans la table
CONTROLE = "programmes/CONTROLER_LES_MANIFESTES.py"
GARDE_FOU = "programmes/CONTROLER_MA_LIVRAISON.py"
SABOTAGES = {
    "S1": (CONTROLE, "if lu.get(k) != ecrit.get(k)", "if False", ("M2", "M3"),
           "la comparaison du contrôle neutralisée"),
    "S2": (GARDE_FOU, "    if perimes:\n        return [", "    if False:\n        return [",
           ("M4",), "le refus d'un manifeste périmé retiré du garde-fou"),
    # relu préparatoire 2 de Cowork (11-12-2026), PD-1 et PD-2 : chaque garantie a son cas et son sabotage
    "S3": (GARDE_FOU, "        refus.append(_manifestes[0])", "        str(_manifestes[0])", ("M5",),
           "l'appel du contrôle retiré de main du garde-fou (son rendu ne va plus dans refus)"),
    "S4": (CONTROLE, "        champs = sorted(k for k in set(lu) | set(ecrit) if lu.get(k) != ecrit.get(k))",
           "        champs = [\"trous\"] if lu.get(\"trous\") != ecrit.get(\"trous\") else []", ("M6",),
           "la comparaison réduite au seul champ trous"),
    "S5": (CONTROLE, "            defauts.append(\"%s : manifeste illisible (%s : %s)\" % (f_m, type(e).__name__, e))",
           "            pass", ("M7",), "un manifeste illisible sauté en silence"),
    "S6": (CONTROLE, "        sys.exit(1)", "        sys.exit(0)", ("M8",), "la ligne de commande rend 0 sur un manifeste périmé"),
    "S7": (CONTROLE, "        print(\"CONTRÔLE IMPOSSIBLE (R-734) : %s : %s\" % (type(e).__name__, e))\n        sys.exit(2)",
           "        print(\"CONTRÔLE IMPOSSIBLE (R-734) : %s : %s\" % (type(e).__name__, e))\n        sys.exit(0)", ("M8",),
           "la ligne de commande rend 0 quand le contrôle ne peut pas tourner"),
}


def monde(racine, remplaces, sabotage=None):
    """Fabrique un monde de lecture : programmes/ copié, tout le reste relié, sauf les fichiers remplacés ; rend son
    chemin.

    ① RÔLE — Changer UN fichier sans copier le dépôt entier ni toucher la racine.
    ② CONTEXTE D'APPEL — `cas`, une fois par cas.
    ③ ENTRÉE — `racine` · `remplaces` : {chemin relatif : octets} · `sabotage` : None ou (fichier, visé, remplacement).
    ④ CONDITIONS D'ENTRÉE — Le texte visé d'un sabotage est présent UNE fois, sinon LookupError.
    ⑤ SORTIE — UNE valeur : le dossier du monde.
      [rend: 1]
    ⑥ TRAITEMENT — ① programmes/ copié · ② chaque autre entrée de la racine reliée, sauf les dossiers qui portent un
      fichier remplacé, recréés entrée par entrée (récursivement, seulement le long du chemin) · ③ les fichiers
      remplacés écrits · ④ le sabotage appliqué à la copie.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le dépôt pèse plus d'un gigaoctet ; le contrôle ne lit que quelques fichiers, par la racine qu'on lui
      donne.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit un dossier temporaire.
    ⑪ TERMINAISON — Rend la main ou lève. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    d = tempfile.mkdtemp(prefix="manifestes_")
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(d, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))

    def relier(rel):
        """Relie ou recrée `rel`. ① RÔLE — le parcours du monde. ② CONTEXTE D'APPEL — `monde`. ③ ENTRÉE — un chemin
        relatif. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune valeur. [rend: 0] ⑥ TRAITEMENT — un dossier sur le
        chemin d'un remplacé est recréé et parcouru ; le reste est relié. ⑦ UNITÉ — —. ⑧ POURQUOI — voir `monde`.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit. ⑪ TERMINAISON — récursion bornée par la profondeur des chemins
        remplacés. [sort: non]"""
        for x in sorted(os.listdir(os.path.join(racine, rel) if rel else racine)):
            r = os.path.join(rel, x) if rel else x
            if r in ("programmes", ".git") or r in remplaces:
                continue
            if any(p == r or p.startswith(r + os.sep) for p in remplaces):
                os.makedirs(os.path.join(d, r), exist_ok=True)
                relier(r)
            else:
                os.symlink(os.path.join(racine, r), os.path.join(d, r))
    relier("")
    for r, octets in remplaces.items():
        os.makedirs(os.path.dirname(os.path.join(d, r)), exist_ok=True)
        open(os.path.join(d, r), "wb").write(octets)
    if sabotage:
        f, vise, neuf = sabotage
        p = os.path.join(d, f)
        t = open(p, encoding="utf-8").read()
        if t.count(vise) != 1:
            raise LookupError("sabotage : texte visé présent %d fois dans %s" % (t.count(vise), f))
        open(p, "w", encoding="utf-8").write(t.replace(vise, neuf))
    return d


def controle(d):
    """Charge le contrôle DU MONDE et rend son verdict. ① RÔLE — appeler le vrai contrôle. ② CONTEXTE D'APPEL — `cas`.
    ③ ENTRÉE — le monde. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : défauts, nombre confronté. [rend: 2]
    ⑥ TRAITEMENT — importlib par chemin, nom neuf. ⑦ UNITÉ — —. ⑧ POURQUOI — un sabotage du monde doit être celui qui
    tourne. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — Rend la main ou lève. [sort: non]"""
    spec = importlib.util.spec_from_file_location("controle_%d" % id(d), os.path.join(d, CONTROLE))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.manifestes_perimes(d)


def cas(racine, sabotage=None):
    """Joue M1 à M4 ; rend {cas : (vert, détail)}.

    ① RÔLE — Le corps des épreuves. ② CONTEXTE D'APPEL — `main`, sans puis avec chaque sabotage.
    ③ ENTRÉE — la racine ; le sabotage (fichier, visé, remplacement) ou None.
    ④ CONDITIONS D'ENTRÉE — Celles du programme. ⑤ SORTIE — UNE valeur : le dictionnaire. [rend: 1]
    ⑥ TRAITEMENT — ⑥ en tête du fichier. ⑦ UNITÉ — —. ⑧ POURQUOI — ⑧ en tête du fichier.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — dossiers temporaires, effacés. ⑪ TERMINAISON — Rend la main ou lève. [sort: non]"""
    r, faits = {}, []
    try:
        d = monde(racine, {}, sabotage)
        faits.append(d)
        defauts, n = controle(d)
        r["M1"] = (not defauts and n >= 1, "%d confronté(s), défauts %s" % (n, [x[:120] for x in defauts]))
        d = monde(racine, {MANIFESTE: open(os.path.join(racine, ARCHIVE), "rb").read()}, sabotage)
        faits.append(d)
        defauts, n = controle(d)
        texte = " ".join(defauts)
        r["M2"] = ("['trous']" in texte and "AIR {'NON DÉCIDÉE': 1} → {'DONNEE_PERDUE': 1}" in texte,
                   texte[:240] or "aucun défaut")
        lignes = open(os.path.join(racine, NATURES), encoding="utf-8").read().splitlines(True)
        gardees = [x for x in lignes if not x.startswith(LIGNE_SU)]
        if len(gardees) != len(lignes) - 1:
            raise LookupError("la vraie ligne %s n'est pas présente une fois dans %s" % (LIGNE_SU, NATURES))
        d = monde(racine, {NATURES: "".join(gardees).encode("utf-8")}, sabotage)
        faits.append(d)
        defauts, n = controle(d)
        texte = " ".join(defauts)
        r["M3"] = ("['trous']" in texte and "SU {" in texte, texte[:240] or "aucun défaut")
        # M4 PAR COMPORTEMENT (superviseur R-759 du 11-12-2026 : relever le texte du garde-fou était une rustine) :
        # `refus_des_manifestes` du garde-fou DU MONDE, appelée sur le monde de M2 (périmé) puis sur un monde sans le
        # programme de contrôle ; elle doit refuser les deux fois, et rien refuser sur le monde de M1.
        gf = os.path.join(faits[0], GARDE_FOU)
        spec = importlib.util.spec_from_file_location("garde_fou_%d" % id(gf), gf)
        g = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(g)
        r_m1, r_m2 = g.refus_des_manifestes(faits[0]), g.refus_des_manifestes(faits[1])
        sans = monde(racine, {CONTROLE: b"raise ImportError('controle absent')\n"})   # le garde-fou jugé est celui de faits[0]
        faits.append(sans)
        r_sans = g.refus_des_manifestes(sans)
        r["M4"] = (r_m1 == [] and len(r_m2) == 1 and "MANIFESTE PÉRIMÉ" in r_m2[0]
                   and len(r_sans) == 1 and "NON MESURÉS" in r_sans[0],
                   "garde-fou : à jour %s · périmé %s · contrôle absent %s" % (
                       r_m1, [x[:60] for x in r_m2], [x[:60] for x in r_sans]))
        # M5 (PD-1) : PROPRIÉTÉ LUE DANS L'ARBRE SYNTAXIQUE du garde-fou du monde — `main` range le rendu de
        # `refus_des_manifestes(…)` sous un nom, et le premier texte de ce nom va dans les refus (`refus.append(nom[0])`)
        # sous le seul test de ce nom (« append » depuis le 22-12-2026, A-1622)
        import ast as _ast
        arbre = _ast.parse(open(gf, encoding="utf-8").read())
        fm = next(n for n in arbre.body if isinstance(n, _ast.FunctionDef) and n.name == "main")
        noms = {c.id for n in fm.body if isinstance(n, _ast.Assign) and isinstance(n.value, _ast.Call)
                and getattr(n.value.func, "id", "") == "refus_des_manifestes" for c in n.targets if isinstance(c, _ast.Name)}
        appel = any(isinstance(n, _ast.If) and isinstance(n.test, _ast.Name) and n.test.id in noms
                    and _ast.unparse(n.body[0]) == "refus.append(%s[0])" % n.test.id for n in fm.body)
        r["M5"] = (appel, "main du garde-fou : le rendu de refus_des_manifestes(…) va dans refus : %s"
                   % ("présent" if appel else "ABSENT"))
        # M6 (PD-2, « tous les champs ») : le manifeste réel, champ « doublons » changé, rien d'autre
        import json as _json
        mf = _json.load(open(os.path.join(racine, MANIFESTE), encoding="utf-8"))
        mf["lecture_par_le_lecteur_unique"]["doublons"] = mf["lecture_par_le_lecteur_unique"]["doublons"] + 1
        d6 = monde(racine, {MANIFESTE: _json.dumps(mf, ensure_ascii=False).encode()}, sabotage)
        faits.append(d6)
        texte = " ".join(controle(d6)[0])
        r["M6"] = ("['doublons']" in texte, texte[:160] or "aucun défaut")
        # M7 (PD-2, manifeste illisible) : un manifeste qui n'est pas du JSON
        d7 = monde(racine, {MANIFESTE: b"pas du json"}, sabotage)
        faits.append(d7)
        texte = " ".join(controle(d7)[0])
        r["M7"] = ("manifeste illisible" in texte, texte[:160] or "aucun défaut")
        # M8 (PD-2, codes de sortie, R-734) : la ligne de commande sur le monde à jour (0), le monde de M2 (1), un monde
        # sans ASSEMBLER (2)
        import subprocess as _sp
        d8 = monde(racine, {"programmes/ASSEMBLER_LES_VINGT_ANS.py": b"raise ImportError('sans assembleur')\n"}, sabotage)
        faits.append(d8)
        codes = [_sp.run([sys.executable, "-B", os.path.join(x, CONTROLE), x], capture_output=True, text=True,
                         timeout=600).returncode for x in (faits[0], faits[1], d8)]
        r["M8"] = (codes == [0, 1, 2], "codes à jour / périmé / sans assembleur : %s (attendu [0, 1, 2])" % codes)
    finally:
        for d in faits:
            shutil.rmtree(d, ignore_errors=True)
    return r


def main():
    """Le déroulé : Z0, puis chaque sabotage ; imprime et sort.
    ① RÔLE — le point d'entrée. ② CONTEXTE D'APPEL — la ligne de commande. ③ ENTRÉE — sys.argv.
    ④ CONDITIONS D'ENTRÉE — une racine ; « --saboter » facultatif. ⑤ SORTIE — Ne rend rien : sort. [rend: rien]
    ⑥ TRAITEMENT — `cas` sans sabotage, puis avec chacun ; un sabotage doit faire rougir au moins un de SES cas.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — imprime.
    ⑪ TERMINAISON — Sort par sys.exit (0, 1, 2). [sort: oui]"""
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1 or not os.path.isdir(args[0]):
        print("USAGE : EPREUVES_DES_MANIFESTES_A_JOUR_Ven_11-12-2026.py <racine> [--saboter]")
        sys.exit(2)
    racine = os.path.abspath(args[0])
    try:
        z0 = cas(racine)
    except Exception as e:   # noqa: BLE001 — R-734
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s : %s" % (type(e).__name__, e))
        sys.exit(2)
    print("== Z0")
    for k, (ok, dit) in z0.items():
        print("   %s  %s — %s" % ("VERT " if ok else "ROUGE", k, dit))
    echec = not all(ok for ok, _ in z0.values())
    if "--saboter" in sys.argv:
        for nom, (f, vise, neuf, attendus, quoi) in SABOTAGES.items():
            try:
                rs = cas(racine, (f, vise, neuf))
            except Exception as e:   # noqa: BLE001 — R-734
                print("CONTRÔLE IMPOSSIBLE (R-734) : %s : %s : %s" % (nom, type(e).__name__, e))
                sys.exit(2)
            rouges = sorted(k for k, (ok, _) in rs.items() if not ok)
            mord = bool(set(rouges) & set(attendus))
            print("== %s %s : rouges %s (attendu parmi %s) → %s" % (nom, quoi, rouges, list(attendus),
                                                                    "MORD" if mord else "NE MORD PAS"))
            echec = echec or not mord
    print("VERDICT : %s" % ("NON CONFORME" if echec else "conforme"))
    sys.exit(1 if echec else 0)


if __name__ == "__main__":
    main()
