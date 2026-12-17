#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DE LA MARGE DES TIRAGES DU JUGE — Jeu 17-12-2026 (Paris). SIMULATION UNIQUEMENT.

LE SENS EN TÊTE — L'expert Praticien (revue des experts du 16-12-2026, passe 2 ligne 39, maintenue en passe 3) exige
que le juge tire assez de hasard pour que la plus petite p atteignable du contrôle 2 vaille au plus la MOITIÉ de la
barre 0,05 ÷ k : « nombre de tirages + 1 ≥ k ÷ 0,05 × 2 ». p vaut (1 + tirages au moins aussi bons) ÷ (1 + tirages)
(`MODULE_JUGEMENT.p_du_hasard`) ; avec le seul minimum de DÉL-D38 (1 ÷ tirages < barre), la plus petite p est collée
à la barre. Ces épreuves vérifient : la fonction unique `MODULE_CONTROLE_2_DU_HASARD.compter_les_tirages_avec_marge`
(propriété et minimalité), que le juge (`JUGER_UNE_FICHE._hasard`) tire EXACTEMENT ce nombre, que sa porte du plafond
(A-1133) confronte ce même nombre, et le cas d'une VRAIE ligne : le plafond lu au vrai fichier des seuils.

USAGE : python3 -B tests/EPREUVES_DE_LA_MARGE_DES_TIRAGES_Jeu_17-12-2026.py <racine> [--sans-sabotage]
CODE : 0 si tout est vert et chaque sabotage rougit ; 1 sinon ; 2 si l'épreuve n'a pas pu tourner (R-734).

① RÔLE — Éprouver la marge du Praticien, à la fonction et chez le juge.
② CONTEXTE D'APPEL — À la main (épreuve courte, quelques secondes, sabotages compris).
③ ENTRÉE — La racine d'un dépôt ou d'une copie ; l'option --sans-sabotage.
④ CONDITIONS D'ENTRÉE — Sous la racine : programmes/ et donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv.
⑤ SORTIE — Le code ; à l'écran une ligne par épreuve et par sabotage, un verdict.
  [rend: 1]
⑥ TRAITEMENT — ① M1 propriété et minimalité pour k = 1 à 2 000 · M2 jamais sous le minimum de DÉL-D38 · M3 le juge
  tire ce nombre (tirage remplacé par un relevé, rien n'est joué) · M4 la porte du plafond et `_hasard` appellent la
  fonction, aucune autre formule dans le juge (R-708) · M5 vraie ligne : le plafond d'A-1133 lu au fichier, le plus
  grand k jugeable avec marge · M6 (A-1504 ⑥) un achat tiré que les frais ne chiffrent pas rend le contrôle 2 INCONNU,
  dit, sans frais inventé ; une autre LookupError remonte ; M6c vraie ligne : EDEN en 2024 au vrai VALEURS_TTF.csv ;
  M6d `_apres_le_regard` passe par `_hasard_ou_sa_raison` · ② chaque sabotage sur une copie de programmes/, dans un sous-processus, doit rougir.
⑦ UNITÉ — Des tirages ; barres et p des probabilités.
⑧ POURQUOI — R-731 (épreuves sabotées), R-732 (une vraie ligne), R-734 (fermé par défaut).
⑨ CE QUI CLOCHE — M4 lit le CODE SOURCE du juge (arbre syntaxique) : la porte du plafond vit dans `_apres_le_regard`,
  qu'on n'atteint qu'après un regard inscrit ; la durée réelle du juge n'est pas mesurée ici (echanges/A_RELIRE.md).
⑩ EFFET — Écrit et efface un dossier temporaire.
⑪ TERMINAISON — Rend la main ; chaque sous-processus est borné à 300 s.
  [sort: oui]
"""
import ast
import os
import shutil
import subprocess
import sys
import tempfile

ECHECS = []


def ok(nom, cond, detail=""):
    """Note une épreuve. ①affiche ②— ③nom, condition, détail ④— ⑤aucune ⑥ajoute aux échecs si faux ⑦— ⑧trace
    ⑨— ⑩écrit à l'écran ⑪rend la main. [rend: 0] [sort: non]"""
    print(("VERT  " if cond else "ROUGE ") + nom + ((" — " + detail) if detail else ""))
    if not cond:
        ECHECS.append(nom)


def appels_dans(arbre, fonction):
    """Rend les noms d'attributs appelés dans une fonction de premier niveau. ①relever ②M4 ③arbre, nom ④— ⑤une liste
    ⑥parcours ⑦— ⑧R-708 ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    for n in arbre.body:
        if isinstance(n, ast.FunctionDef) and n.name == fonction:
            return [c.func.attr for c in ast.walk(n) if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute)]
    return None


def epreuves(racine):
    """①éprouver ②main ③racine ④programmes/ ⑤aucune ⑥M1-M5 ⑦tirages ⑧R-731 ⑨— ⑩écrit ⑪rend.
    [rend: 0] [sort: non]"""
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import MODULE_CONTROLE_2_DU_HASARD as C2
    import MODULE_JUGEMENT as J
    import JUGER_UNE_FICHE as JUF
    f = C2.compter_les_tirages_avec_marge
    # M1 — propriété 1 ÷ (n + 1) ≤ barre ÷ 2, et minimalité (n − 1 ne la tient pas), pour k = 1 à 2 000
    faux = []
    for k in range(1, 2001):
        b = 0.05 / k
        n = f(b)
        if not (1.0 / (n + 1) <= b / 2 and 1.0 / n > b / 2):
            faux.append(k)
    ok("M1 marge tenue et minimale pour k = 1 à 2 000", not faux, str(faux[:10]))
    ok("M1b exemple k = 21 : 839 tirages (1 ÷ 840 ≤ 0,05 ÷ 21 ÷ 2)", f(0.05 / 21) == 839, str(f(0.05 / 21)))
    # M2 — jamais sous le minimum de DÉL-D38, y compris aux bords (barre 1 : le minimum, 2, domine)
    sous = [b for b in (1.0, 0.9, 0.5, 0.3, 0.05, 0.05 / 7, 0.05 / 69) if f(b) < C2.nombre_de_tirages(b)]
    ok("M2 jamais sous le minimum de DÉL-D38", not sous and f(1.0) == 2, "f(1)=%d %s" % (f(1.0), sous))
    try:
        f(5e-324)
        ok("M2b seuil sous-normal → ValueError", False, "aucune erreur")
    except ValueError:
        ok("M2b seuil sous-normal → ValueError", True)
    # M3 — le juge tire EXACTEMENT ce nombre : le tirage est remplacé par un relevé (rien n'est joué)
    vus = []
    J.etalon_hasard = lambda *a, **kw: vus.append(kw.get("n_tirages")) or {}
    C2.mecanique_du_tirage = lambda *a, **kw: (None, None)
    C2.mecanique_de_la_revente = lambda *a, **kw: None
    JUF.QJ.decoupage_par_defaut = lambda r: None
    jeu = {"cours": {}, "lecture": None, "mod_pos": None, "tp": 0.04, "sl": 0.025, "h": 20, "recu": None,
           "ops": [], "univ": [], "periode": None}
    for k in (1, 7, 21, 69):
        vus.clear()
        JUF._hasard(racine, jeu, 0.05 / k)
        ok("M3 juge, k = %d : %d tirages par mode = la marge" % (k, f(0.05 / k)),
           bool(vus) and all(v == f(0.05 / k) for v in vus) and all(1.0 / (v + 1) <= 0.05 / k / 2 for v in vus),
           str(vus))
    # M4 — R-708 : dans le juge, la seule formule est la fonction ; la porte du plafond la confronte
    arbre = ast.parse(open(os.path.join(racine, "programmes", "JUGER_UNE_FICHE.py"), encoding="utf-8").read())
    tous = [c.func.attr for c in ast.walk(arbre) if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute)]
    porte = appels_dans(arbre, "_apres_le_regard") or []
    ok("M4 aucune autre formule du nombre de tirages dans le juge", "nombre_de_tirages" not in tous,
       "%d appel(s) de nombre_de_tirages" % tous.count("nombre_de_tirages"))
    ok("M4b la porte du plafond confronte la marge", "compter_les_tirages_avec_marge" in porte
       and "plafond_des_tirages" in porte)
    # M5 — VRAIE LIGNE (R-732) : le plafond d'A-1133 lu au vrai fichier des seuils en attente de la racine
    plafond, r = C2.plafond_des_tirages(J.table_des_seuils_en_attente(racine))
    ok("M5 plafond lu au vrai fichier (A-1133)", plafond == 1000000, "%r %s" % (plafond, r))
    if plafond:
        k_max = max(k for k in range(1, 60001) if f(0.05 / k) <= plafond)
        ok("M5b avec marge, le plus grand k jugeable sous le plafond est 25 000", k_max == 25000, str(k_max))

    # M6 — A-1504 ⑥ (EDEN 2024) : un achat TIRÉ que les frais ne chiffrent pas → (None, « INCONNU — … »), jamais un frais
    sys.modules.pop("MODULE_POSITIONS", None)
    import MODULE_POSITIONS as P
    try:
        P.cout_d_un_ordre("EDEN", "2024-03-04", "achat", P.CAPITAL)
        vraie = None
    except P.FraisNonChiffrables as e:
        vraie = e
    ok("M6c vraie ligne : EDEN le 2024-03-04 ne se chiffre pas au vrai VALEURS_TTF.csv", vraie is not None, str(vraie))
    def leve(e):
        def f(*a, **kw):
            raise e
        return f
    jeu_p = dict(jeu, mod_pos=P)
    J.etalon_hasard = leve(vraie if vraie is not None else P.FraisNonChiffrables("EDEN 2024"))
    rendus, raison = JUF._hasard_ou_sa_raison(racine, jeu_p, 0.05 / 21)
    ok("M6 achat tiré non chiffrable → contrôle INCONNU, dit", rendus is None and raison.startswith("INCONNU")
       and "EDEN" in raison, repr(raison)[:120])
    J.etalon_hasard = leve(KeyError("autre"))
    try:
        JUF._hasard_ou_sa_raison(racine, jeu_p, 0.05 / 21)
        ok("M6b une autre LookupError remonte", False, "avalée")
    except KeyError:
        ok("M6b une autre LookupError remonte", True)
    J.etalon_hasard = lambda *a, **kw: {}
    rendus, raison = JUF._hasard_ou_sa_raison(racine, jeu_p, 0.05 / 21)
    ok("M6e sans erreur, les rendus passent", rendus == [{}, {}, {}] and raison == "", "%r %r" % (rendus, raison))
    ok("M6d `_apres_le_regard` passe par `_hasard_ou_sa_raison`", "_hasard_ou_sa_raison" in
       [c.func.id for c in ast.walk([n for n in arbre.body if isinstance(n, ast.FunctionDef)
                                     and n.name == "_apres_le_regard"][0])
        if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)])


SABOTAGES = [
    ("S1 marge retirée (moitié de la barre → barre entière)", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     "    demi = seuil / DIVISEUR_DE_LA_MARGE\n", "    demi = seuil\n"),
    ("S2 le juge revient au minimum", "programmes/JUGER_UNE_FICHE.py",
     "    n = C2.compter_les_tirages_avec_marge(s_hasard)\n", "    n = C2.nombre_de_tirages(s_hasard)\n"),
    ("S3 la porte du plafond confronte le minimum", "programmes/JUGER_UNE_FICHE.py",
     "plafond is not None and C2.compter_les_tirages_avec_marge(s_hasard) > plafond:",
     "plafond is not None and C2.nombre_de_tirages(s_hasard) > plafond:"),
    ("S4 un tirage de trop (non minimal)", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     "    return max(minimum, n)\n", "    return max(minimum, n + 1)\n"),
    ("S5 le minimum de DÉL-D38 oublié", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     "    return max(minimum, n)\n", "    return n\n"),
    ("S6 l'achat non chiffrable relève l'exception (garde retirée)", "programmes/JUGER_UNE_FICHE.py",
     "        if not (isinstance(frais, type) and isinstance(e, frais)):\n            raise\n",
     "        raise\n"),
    ("S7 toute LookupError avalée", "programmes/JUGER_UNE_FICHE.py",
     "        if not (isinstance(frais, type) and isinstance(e, frais)):\n            raise\n",
     "        pass\n"),
    ("S8 le juge rappelle `_hasard` directement", "programmes/JUGER_UNE_FICHE.py",
     "            rendus, r_frais = _hasard_ou_sa_raison(racine, jeu, s_hasard)\n",
     "            rendus, r_frais = _hasard(racine, jeu, s_hasard), \"\"\n"),
]


def saboter(racine):
    """Chaque sabotage sur une copie de programmes/, dans un sous-processus : il doit rougir. ①éprouver les épreuves
    ②main ③racine ④— ⑤aucune ⑥copie, remplacement unique, relance, code attendu 1 ⑦— ⑧une épreuve qui reste verte
    est une décoration ⑨— ⑩écrit/efface un dossier temporaire ⑪borné à 300 s. [rend: 0] [sort: non]"""
    for nom, fichier, avant, apres in SABOTAGES:
        tmp = tempfile.mkdtemp(prefix="marge_sabo_")
        try:
            shutil.copytree(os.path.join(racine, "programmes"), os.path.join(tmp, "programmes"),
                            ignore=shutil.ignore_patterns("__pycache__"))
            os.symlink(os.path.join(racine, "donnees"), os.path.join(tmp, "donnees"))
            p = os.path.join(tmp, fichier)
            t = open(p, encoding="utf-8").read()
            if t.count(avant) != 1:
                ok(nom + " (motif introuvable)", False, "%d occurrence(s)" % t.count(avant))
                continue
            open(p, "w", encoding="utf-8").write(t.replace(avant, apres))
            q = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), tmp, "--sans-sabotage"],
                               capture_output=True, text=True, timeout=300)
            rouges = [l for l in q.stdout.splitlines() if l.startswith("ROUGE")]
            ok(nom + " → l'épreuve rougit", q.returncode == 1 and bool(rouges),
               "code %d ; %s" % (q.returncode, rouges[0][6:70] if rouges else "aucun rouge"))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


def main(argv):
    """①lancer ②main ③argv ④racine ⑤code ⑥épreuves, sabotages ⑦— ⑧R-734 ⑨— ⑩écrit ⑪sort.
    [rend: 1] [sort: oui]"""
    if len(argv) < 2 or not os.path.isdir(os.path.join(argv[1], "programmes")):
        print("usage : <racine> [--sans-sabotage]")
        return 2
    racine = os.path.abspath(argv[1])
    try:
        epreuves(racine)
        if "--sans-sabotage" not in argv:
            saboter(racine)
    except Exception as ex:  # R-734 : une épreuve qui n'a pas pu tourner n'est pas verte
        print("ROUGE épreuve interrompue : %s: %s" % (type(ex).__name__, ex))
        return 1 if "--sans-sabotage" in argv else 2
    print("VERDICT : %s (%d rouge(s))" % ("VERT" if not ECHECS else "ROUGE", len(ECHECS)))
    return 0 if not ECHECS else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
