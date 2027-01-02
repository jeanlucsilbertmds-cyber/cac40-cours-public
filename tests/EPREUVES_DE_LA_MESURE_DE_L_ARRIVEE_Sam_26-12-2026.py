#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DE LA MESURE DU DÉLAI DE L'ÉPREUVE D'ARRIVÉE DES SIGNAUX (outil tests/outils/FABRIQUER_LA_MESURE_DE_L_ARRIVEE.py). Simulation uniquement.

① RÔLE — Prouver que l'outil recopie juste la sortie d'un lancement, et refuse toute sortie dont le délai sortirait trop court.
② CONTEXTE D'APPEL — Le certificateur, et à la main : `python3 tests/EPREUVES_DE_LA_MESURE_DE_L_ARRIVEE_Sam_26-12-2026.py <racine>`.
③ ENTRÉE — La racine d'un clone.
④ CONDITIONS D'ENTRÉE — — (la grande épreuve n'est pas jouée ; sa fonction `delais_d_une_mesure` est lue).
⑤ SORTIE — UNE valeur : 0 tout est vert et chaque sabotage a rougi l'épreuve qu'il vise · 1 sinon · 2 usage.
⑥ TRAITEMENT — Une petite sortie, faite de vraies lignes du passage GitHub 51867407667 du 26-12-2026 (R-732), passée telle quelle puis abîmée
  d'une seule façon par cas. Puis les sabotages, TOUJOURS joués (moins
  d'une seconde en tout ; un lancement à part compterait 300 s de plus dans la nuit) : changer une ligne de l'outil, exiger que l'épreuve visée rougisse.
⑦ UNITÉ — des secondes.
⑧ POURQUOI — R-731. Le 26-12-2026, la grande épreuve a dépassé 1 700 s : sa mesure ne connaissait que 3 signaux.
⑨ CE QUI CLOCHE — Si la grande épreuve change la forme de ses lignes, ces cas restent verts : c'est l'outil qui refusera, au premier usage.
⑩ EFFET — Écrit dans un dossier temporaire, effacé.
⑪ TERMINAISON — Rend la main. [sort: oui — code]
"""
import contextlib
import io
import os
import sys
import tempfile

sys.dont_write_bytecode = True
OUTIL = os.path.join("tests", "outils", "FABRIQUER_LA_MESURE_DE_L_ARRIVEE.py")
SORTIE = """délais tirés de tests/resultats/x.tsv : un signal 1300 s, un lancement « --cas » 1700 s
Z0 dépôt tel quel : tout vert
   durée : 100 s
  signal programmes/EPREUVE_ARRIVEE_HONNETE_DECALAGE.py · signaux · réglages {"decalage": 0} · déclaration · lancé en 8.3 s
      -> code 0 · PASSE · donnees/cours_maitre.csv · 40 valeurs
  signal programmes/MODULE_SIGNAL_AU_HASARD.py · signaux_au_hasard · réglages {"graine": 7, "proportion": 0.02} · déclaration · lancé en 19.1 s
      -> code 0 · PASSE · donnees/cours_maitre.csv · 40 valeurs
  VALEUR · programmes/MODULE_SIGNAL_AU_HASARD.py · donnees/cours_maitre.csv · ACCOR · 763 · - · 0.32
  signal programmes/MODULE_SIGNAL_RSI2_CONNORS.py · signaux_rsi2 · réglages {"periode": 2, "seuil": 10, "tendance": 200} · déclaration · lancé en 17.2 s
      -> code 0 · PASSE · donnees/cours_maitre.csv · 40 valeurs
  VALEUR · programmes/MODULE_SIGNAL_RSI2_CONNORS.py · donnees/sources_yahoo/historique_long_repare.csv · VEOLIA · 6706 · 200 · 0.11
  signal programmes/MODULE_SIGNAL_RSI2_CONNORS.py · signaux_rsi2 · réglages {"periode": 2, "seuil": 5, "tendance": 200} · fiche CONNORS-RSI2-SOUS5 · lancé en 16.8 s
      -> code 0 · PASSE · donnees/cours_maitre.csv · 40 valeurs
  VALEUR · programmes/MODULE_SIGNAL_RSI2_CONNORS.py · donnees/sources_yahoo/historique_long_repare.csv · VINCI · 6842 · 200 · 0.10
  ok    A1 chaque signal du dépôt passe — 3 signaux du dépôt, tous passent oui
FIN DES CAS : 11
VERDICT : tout est conforme
"""
# le reste : 100 − (19,1 + 17,2 + 16,8) = 46,9 s, calculé à la main ; les 8,3 s du module d'épreuve en font partie
ATTENDU = """signal\tfichier\tvaleur\tseances\tmemoire\tsecondes
programmes/MODULE_SIGNAL_AU_HASARD.py\tdonnees/cours_maitre.csv\tACCOR\t763\t-\t0.32
programmes/MODULE_SIGNAL_RSI2_CONNORS.py\tdonnees/sources_yahoo/historique_long_repare.csv\tVEOLIA\t6706\t200\t0.11
programmes/MODULE_SIGNAL_RSI2_CONNORS.py\tdonnees/sources_yahoo/historique_long_repare.csv\tVINCI\t6842\t200\t0.10
RESTE_DU_CAS\t-\t-\t0\t-\t46.9
"""
# l'exemple calculé à la main de la fiche de `delais_d_une_mesure` (cas A10 de la grande épreuve) : 9 700 · 9 800 · 9 900
DEUX_LIGNES = "# note\nsignal\tfichier\tvaleur\tseances\tmemoire\tsecondes\nS\tf\ta\t800\t-\t3204\nS\tf\tb\t800\t-\t1602\nRESTE_DU_CAS\t-\t-\t0\t-\t100\n"
VEOLIA = [l for l in SORTIE.splitlines(True) if "VEOLIA" in l][0]


def abimer(avant, apres):
    """Rend la sortie changée en un seul endroit, ou lève. [rend: 1] [sort: non]"""
    assert SORTIE.count(avant) == 1, avant
    return SORTIE.replace(avant, apres)


# cas → la sortie que l'outil doit REFUSER, sans rien écrire
REFUS = {
    "M02 lancement coupé par son délai": lambda: SORTIE.split("  signal")[0] + "délai de 1700 s dépassé\nVERDICT : ECHEC\n",
    "M03 sans la ligne de fin": lambda: abimer("FIN DES CAS : 11\n", ""),
    "M04 deux lancements dans une sortie": lambda: abimer("   durée : 100 s\n", "   durée : 100 s\n   durée : 90 s\n"),
    "M05 un réglage muet d'un module mesuré par ailleurs": lambda: abimer(VEOLIA, ""),
    "M06 un signal sans verdict (code 3)": lambda: abimer('· déclaration · lancé en 17.2 s\n      -> code 0', '· déclaration · lancé en 17.2 s\n      -> code 3'),
    "M07 un signal du dépôt absent de la sortie": lambda: abimer("3 signaux du dépôt", "4 signaux du dépôt"),
    "M08 les signaux durent plus que le lancement": lambda: abimer("durée : 100 s", "durée : 53 s"),
    "M09 une mesure sous le lancement d'un autre signal": lambda: abimer("VALEUR · programmes/MODULE_SIGNAL_AU_HASARD.py", "VALEUR · programmes/MODULE_SIGNAL_AUTRE.py"),
}
SABOTAGES = [
    ('sum(d[2] for d in depot)', 'sum(d[2] for d in depot[1:])', "M01"),
    ('None if "/EPREUVE_ARRIVEE_" in s.group(1) else ', '', "M01"),
    ('len(duree) != 1 or not any(l.startswith("FIN DES CAS") for l in lignes)', 'len(duree) != 1', "M03"),
    ('len(duree) != 1 or ', 'not duree or ', "M04"),
    (' if c != 0 or not n]', ' if c != 0]', "M05"),
    (' if c != 0 or not n]', ' if not n]', "M06"),
    (' or "%d signaux du dépôt" % len(depot) not in texte', '', "M07"),
    ('if reste < 0:', 'if False:', "M08"),
    ('if not verdict or v.group(1) != verdict[0]:', 'if not verdict:', "M09"),
    ('argv[3])\n        with open(argv[2], "x"', 'argv[3])\n        with open(argv[2], "w"', "M10"),
    ('        return 2\n    print("ÉCRIT', '        return 0\n    print("ÉCRIT', "M02"),
    ('(un_signal)d s · les cas %(cas)d', '(un_signal)d s · les cas %(un_signal)d', "M11"),
    ('or not argv[3].strip()', 'or not argv[3]', "M12"),
]


def eprouver(racine, code, seulement=None):
    """Joue les cas sur l'outil donné en texte ; rend {cas : vrai ou faux}. [rend: 1] [sort: non]"""
    outil = {"__name__": "outil", "__file__": os.path.join(racine, OUTIL)}
    exec(compile(code, OUTIL, "exec"), outil)
    with tempfile.TemporaryDirectory() as d:
        entree, produit = os.path.join(d, "SORTIE.txt"), os.path.join(d, "m.tsv")

        def lancer(texte, *arguments):
            with open(entree, "w", encoding="utf-8") as fh:
                fh.write(texte)
            ecran = io.StringIO()
            with contextlib.redirect_stdout(ecran):
                try:
                    rendu = outil["main"](["outil"] + list(arguments))
                except Exception as e:                       # un outil qui s'effondre n'a pas refusé
                    rendu = repr(e)
            ecrit = open(produit, encoding="utf-8").read() if os.path.exists(produit) else None
            return rendu, ecrit, ecran.getvalue()

        def m01():
            rendu, ecrit, _e = lancer(SORTIE, entree, produit, "essai, sans la couverture")
            return rendu == 0 and "essai, sans la couverture" in ecrit and "".join(l for l in ecrit.splitlines(True) if l[0] != "#") == ATTENDU

        def m10():
            with open(produit, "w", encoding="utf-8") as fh:
                fh.write("ancienne")
            return lancer(SORTIE, entree, produit, "essai")[:2] == (2, "ancienne")

        def m11():
            return "un signal 9700 s · les cas 9800 s · lancement normal 9900 s" in lancer(DEUX_LIGNES, "--delais", entree)[2]

        cas = {"M01 copie juste et reste calculé à la main": m01, "M10 n'écrase jamais une mesure": m10,
               "M11 délais de l'exemple calculé à la main": m11,
               "M12 provenance vide refusée": lambda: lancer(SORTIE, entree, produit, " ")[:2] == (2, None)}
        for nom, faire in REFUS.items():
            cas[nom] = lambda faire=faire: lancer(faire(), entree, produit, "essai")[:2] == (2, None)
        verdicts = {}
        for nom in sorted(cas):
            if seulement in (None, nom[:3]):
                if os.path.exists(produit):
                    os.remove(produit)
                verdicts[nom] = bool(cas[nom]())
    return verdicts


def main(argv):
    """La ligne de commande. ①–⑪ : voir l'en-tête. [rend: 1] [sort: non]"""
    if len(argv) != 2:
        print(__doc__)
        return 2
    racine = os.path.abspath(argv[1])
    with open(os.path.join(racine, OUTIL), encoding="utf-8") as fh:
        code = fh.read()
    verdicts = eprouver(racine, code)
    for nom, ok in verdicts.items():
        print(("  ok    " if ok else "  ÉCHEC ") + nom)
    faute = not all(verdicts.values()) or len(verdicts) != 12
    if not faute:
        for i, (avant, apres, vise) in enumerate(SABOTAGES, 1):
            mord = code.count(avant) == 1 and list(eprouver(racine, code.replace(avant, apres), vise).values()) == [False]
            print("  %s S%02d vise %s : %s" % ("mord " if mord else "MUET ", i, vise, avant.strip().split("\n")[0][:70]))
            faute = faute or not mord
        jamais = sorted({n[:3] for n in verdicts} - {s[2] for s in SABOTAGES})
        if jamais:
            print("  cas qu'aucun sabotage ne fait rougir : %s" % ", ".join(jamais))
            faute = True
    print("VERDICT : %s" % ("ÉCHEC" if faute else "tout est conforme"))
    return 1 if faute else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
