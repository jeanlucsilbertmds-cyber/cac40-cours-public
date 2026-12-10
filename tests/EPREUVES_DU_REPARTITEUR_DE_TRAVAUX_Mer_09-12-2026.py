#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_REPARTITEUR_DE_TRAVAUX — Mer 09-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Éprouve `empiler_les_versions` de programmes/PILOTER_UN_PLANNING.py, la file d'intégration du
RÉPARTITEUR DE TRAVAUX (répartir sur GitHub, sur Cowork et sur le Chat ; demandé par Jean-Luc le 09-12-2026 de 16h08
à 16h19) : version 1 = main + lot 1, version 2 = version 1 + lot 2, épreuves en parallèle, installation dans l'ordre,
et, quand un lot change, tout l'aval à rejouer.

① RÔLE — Dire, cas par cas, si la fonction rend le bon plan, et, avec « --saboter », que chaque sabotage fait tomber
  au moins un cas.
② CONTEXTE D'APPEL — À la main, et chaque nuit par la certification (tout fichier tests/*.py) :
  python3 -B tests/EPREUVES_DU_REPARTITEUR_DE_TRAVAUX_Mer_09-12-2026.py <racine> [--saboter]
③ ENTRÉE — La racine du dépôt à éprouver (son programmes/PILOTER_UN_PLANNING.py est copié) ; « --saboter ».
④ CONDITIONS D'ENTRÉE — python3 ; aucun réseau, aucun git.
⑤ SORTIE — Code 0 si tout passe (et chaque sabotage mord) ; 1 sinon ; 2 sur un argument inconnu ou une ancre de
  sabotage perdue.
  [rend: 1]
⑥ TRAITEMENT — Chaque passage charge une COPIE du programme (sabotée ou non) sous un nom à elle, et joue R1 à R9.
⑦ UNITÉ — —
⑧ POURQUOI — R-731 : épreuves à la main avec sabotages ; un jeu d'épreuves se sabote contre sa propre correction.
⑨ CE QUI CLOCHE — La fonction ne touche aucun dépôt : ce qu'elle annonce (G1 refuserait…) est éprouvé ailleurs,
  tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py, cas F1 à F4.
⑩ EFFET — Crée et efface un dossier temporaire.
⑪ TERMINAISON — Sort par sys.exit.
  [sort: oui]
"""
import contextlib
import importlib.util
import io
import os
import shutil
import sys
import tempfile

PROGRAMME = os.path.join("programmes", "PILOTER_UN_PLANNING.py")

SABOTAGES = (
    ("P1 base de la version 2 prise sur main", "        base = amont or officielle\n", "        base = officielle\n"),
    ("P2 version qui ne contient que son lot", '"contient": list(lots[:k]),', '"contient": [lot],'),
    ("P3 aval non rejoué", "        for k in range(c + 1, len(lots)):\n", "        for k in range(0):\n"),
    ("P4 doublon accepté", "    if len(set(branches)) != len(branches):\n", "    if False:\n"),
    ("P5 lot changé inconnu accepté", "    if change is not None and change not in lots:\n", "    if False:\n"),
    ("P6 relecture depuis la version amont", 'f"git diff origin/{officielle}...origin/{branche}"',
     'f"git diff origin/{base}...origin/{branche}"'),
    ("P7 ordre d'installation inversé", 'for b in branches],\n            "a_rejouer"',
     'for b in reversed(branches)],\n            "a_rejouer"'),
)


def charger(chemin, nom):
    """Charge le programme à `chemin` comme module `nom`. ① RÔLE — Éprouver une copie. ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `chemin` · `nom`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le module. [rend: 1]
    ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Exécute le haut du module.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def leve(f, motif=""):
    """Rend vrai si `f()` lève ValueError dont le message contient `motif`.

    ① RÔLE — Éprouver qu'un refus dit SA raison (R-734). ② CONTEXTE D'APPEL — `jouer` (R6, R7).
    ③ ENTRÉE — `f` : une fonction sans argument · `motif` : un morceau du message attendu ("" : tout message).
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai ou faux. [rend: 1]
    ⑥ TRAITEMENT — Appel ; ValueError rattrapée, son texte lu. ⑦ UNITÉ — — ⑧ POURQUOI — Sabotage P5 : un refus venu
    d'ailleurs (list.index) passait pour le bon. ⑨ CE QUI CLOCHE — Une autre exception remonte. ⑩ EFFET — Celui de `f`.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    try:
        f()
    except ValueError as e:
        return motif in str(e)
    return False


def jouer(P):
    """Joue R1 à R9 sur le module `P` ; rend la liste des (nom, vrai si passé).

    ① RÔLE — Un passage. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `P` : le module. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste. [rend: 1]
    ⑥ TRAITEMENT — R1 bases empilées · R2 contenu cumulé · R3 épreuves toutes en parallèle et installation dans
      l'ordre · R4 lot 2 changé : lots 2 et 3 à rejouer, le 3 rebâti sur le 2 · R5 aucun changement : rien à rejouer ·
      R6 doublon refusé · R7 lot changé inconnu refusé · R8 boucle de check par version (--branche, jamais --amont) et relecture depuis main · R9 la ligne de
      commande rend le plan (0) et refuse un nom invalide (2) — un cas tiré du VRAI nom de branche installée ce jour,
      « travail-indice-gr-mensuel » (R-732), pris tel quel.
    ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    r = []
    plan = P.empiler_les_versions(["A", "B", "C"])
    v = plan["versions"]
    r.append(("R1", [x["base"] for x in v] == ["main", "travail-A", "travail-B"] and v[0]["amont"] is None))
    r.append(("R2", [x["contient"] for x in v] == [["A"], ["A", "B"], ["A", "B", "C"]]))
    r.append(("R3", plan["epreuves_en_parallele"] == ["travail-A", "travail-B", "travail-C"]
              and plan["ordre_d_installation"] == [f"python3 -B programmes/INSTALLER.py travail-{x}" for x in "ABC"]))
    rej = P.empiler_les_versions(["A", "B", "C"], change="B")["a_rejouer"]
    r.append(("R4", [x["branche"] for x in rej] == ["travail-B", "travail-C"]
              and "--onto origin/travail-B" in rej[1]["commandes"][0]))
    r.append(("R5", plan["a_rejouer"] == []))
    r.append(("R6", leve(lambda: P.empiler_les_versions(["A", "travail-A"]), "même nom")))
    r.append(("R7", leve(lambda: P.empiler_les_versions(["A"], change="Z"), "n'est pas dans la file") and leve(lambda: P.empiler_les_versions([]))))
    r.append(("R8", v[1]["boucle"].endswith("--branche travail-B") and "--amont" not in v[1]["boucle"]
              and [x["relire"] for x in v] == [f"git diff origin/main...origin/travail-{x}" for x in "ABC"]
              and v[0]["boucle"].endswith("--branche travail-A")))
    vrai = P.empiler_les_versions(["travail-indice-gr-mensuel", "file-integration"])["versions"]
    with contextlib.redirect_stdout(io.StringIO()) as sortie:
        codes = (P.main(["x", "--empiler=A,B"]), P.main(["x", "--empiler=A,B/C"]), P.main(["x", "--empiler=A", "--json"]))
    r.append(("R9", codes == (0, 2, 2) and '"travail-B"' in sortie.getvalue()
              and [x["branche"] for x in vrai] == ["travail-indice-gr-mensuel", "travail-file-integration"]))
    return r


def main():
    """Voir l'en-tête. ① RÔLE — Point d'entrée. ② CONTEXTE D'APPEL — La ligne de commande. ③ ENTRÉE — sys.argv.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien : sort (0, 1, 2). [rend: rien] ⑥ TRAITEMENT — passage propre, puis
    un passage par sabotage. ⑦ UNITÉ — — ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Dossier
    temporaire. ⑪ TERMINAISON — sys.exit. [sort: oui]"""
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = [a for a in sys.argv[1:] if a.startswith("--")]
    if len(args) > 1 or any(o != "--saboter" for o in opts):
        print("❌ ÉCHEC — usage : <racine> [--saboter]")
        sys.exit(2)
    source = open(os.path.join(os.path.abspath(args[0] if args else "."), PROGRAMME), encoding="utf-8").read()
    d = tempfile.mkdtemp(prefix="epreuve_repartiteur_")
    ok = True
    try:
        chemin = os.path.join(d, "propre.py")
        open(chemin, "w", encoding="utf-8").write(source)
        for nom, passe in jouer(charger(chemin, "propre")):
            print(("✅ " if passe else "❌ ") + nom, flush=True)
            ok = ok and passe
        if "--saboter" in opts:
            for i, (nom, avant, apres) in enumerate(SABOTAGES):
                if source.count(avant) != 1:
                    print(f"❌ {nom} : ancre trouvée {source.count(avant)} fois")
                    sys.exit(2)
                chemin = os.path.join(d, f"sabote_{i}.py")
                open(chemin, "w", encoding="utf-8").write(source.replace(avant, apres))
                try:
                    tombes = [n for n, passe in jouer(charger(chemin, f"sabote_{i}")) if not passe]
                except Exception as e:   # noqa: BLE001 — un sabotage qui fait lever mord aussi
                    tombes = [f"levé {type(e).__name__}"]
                print((f"✅ {nom} → {' '.join(tombes)} tombe(nt)" if tombes else f"❌ {nom} NE MORD PAS"), flush=True)
                ok = ok and bool(tombes)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    print("TOUT PASSE" if ok else "ÉCHEC")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
