#!/usr/bin/env python3
"""ÉPREUVES DE L'IMPÔT DE BOURSE D'AVANT 2008 (BACKLOG A-1645). SIMULATION UNIQUEMENT, aucun ordre réel, jamais.

USAGE : python3 -B tests/EPREUVES_DE_L_IMPOT_DE_BOURSE_D_AVANT_2008_Jeu_24-12-2026.py <racine> [--saboter | --avant <commit>]

① RÔLE — Prouver que l'impôt sur les opérations de bourse, perçu en France jusqu'au 31-12-2007, est compté comme
  l'article 978 du code général des impôts le disait : sur l'achat ET sur la vente ; 0,3 % jusqu'à 153 000 €, 0,15 %
  au-delà ; moins 23 € par opération ; jamais plus de 610 € (en francs avant 2002 : 1 000 000 F, 150 F, 4 000 F).
② CONTEXTE D'APPEL — À la main, ou par la certification.
③ ENTRÉE — La racine du dépôt. `--saboter` : chaque sabotage est joué. `--avant <commit>` : compare les frais d'une
  grille d'ordres sous le code et le barème de ce commit, puis sous ceux de la racine.
④ CONDITIONS D'ENTRÉE — Sous la racine : programmes/, donnees/BAREME_FRAIS.csv, donnees/VALEURS_TTF.csv. Pour
  `--avant` : un dépôt Git qui connaît le commit. Sinon : code 2.
⑤ SORTIE — Le code : 0 tout tient · 1 une épreuve rouge, ou un sabotage que rien ne voit · 2 lecture impossible (R-734).
⑥ TRAITEMENT — Copie jetable des programmes et des deux tableaux, module des positions chargé neuf, onze épreuves.
⑦ UNITÉ — Euros.
⑧ POURQUOI — R-505 ⑤ exige « la taxe aux taux et dates de chaque époque » ; le barème ne portait rien avant le
  01-08-2012. Les attendus I1 à I3 sont calculés à la main, sur de VRAIES lignes de cours (R-732).
⑨ CE QUI CLOCHE — I5 refait la formule de l'article 978 : une mauvaise LECTURE de la loi serait commune aux deux.
  L'ordre « abattement, puis plafond » vient de la doctrine (Revue fiduciaire, fin 2007), pas
  de la loi ; il est sans effet sous 253 667 €. La ligne de
  programmes/JOUER_LES_VERSIONS.py qui explique un écart entre deux barèmes n'est pas jouée ici.
⑩ EFFET — Dossiers jetables, effacés.
⑪ TERMINAISON — Rend la main ; sort par sys.exit. [sort: oui]
"""
import importlib.util
import io
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile

POS, BAR, TTF = "programmes/MODULE_POSITIONS.py", "donnees/BAREME_FRAIS.csv", "donnees/VALEURS_TTF.csv"
EURO, FRANC = ",0.003,-23,7666.68,", ",0.003,-22.8674,7622.46,"
SABOTAGES = {
    "S01_vente_oubliee": [(BAR, "achat_et_vente" + EURO, "achat" + EURO)],
    "S02_abattement_retire": [(BAR, EURO, ",0.003,0,7666.68,")],
    "S03_plafond_retire": [(BAR, ",0,610,269000.01,", ",0.0015,206.5,269000.01,")],
    "S04_impot_encore_du_en_2008": [(BAR, EURO + "153000,2002-01-01,2007-12-31", EURO + "153000,2002-01-01,2008-12-31")],
    "S05_remise_du_jour_meme": [(POS, "- exoneree + a[\"impot_de_bourse\"]",
                                 "- exoneree + (a[\"impot_de_bourse\"] if date_achat != date_vente else 0.0)")],
    "S06_oublie_dans_frais_ordre": [(POS, " + c[\"impot_de_bourse\"]", "")],
    "S07_oublie_dans_le_majorant": [(POS, "taxe = max(taxe, _impot_de_bourse(l, plus_grand))", "pass")],
    "S08_taux_0_2": [(BAR, EURO, ",0.002,-23,7666.68,")],
    "S09_francs_oublies": [(BAR, "achat_et_vente" + FRANC, "aucun" + FRANC)],
    "S10_taxe_de_2013_a_0_3": [(BAR, "ttf,achat,0.002,", "ttf,achat,0.003,")],
    "S12_achat_chiffre_a_la_date_de_vente": [(POS, 'cout_d_un_ordre(valeur, date_achat, "achat"', 'cout_d_un_ordre(valeur, date_vente, "achat"')],
    "S13_annee_2000_gratuite": [(BAR, FRANC + "152449.02,1993-07-26,", FRANC + "152449.02,2001-01-01,")],
    "S14_gros_ordres_gratuits_fin_2007": [(BAR, ",0.0015,206.5,153000.01,269000,2002-01-01,2007-12-31", ",0.0015,206.5,153000.01,269000,2002-01-01,2007-06-30")],
    "S15_rien_a_la_vente_a_cheval_sur_deux_annees": [(POS, " + v[\"impot_de_bourse\"]",
                                                       " + (v[\"impot_de_bourse\"] if date_achat[:4] == date_vente[:4] else 0.0)")],
    "S11_oublie_a_la_vente_de_l_aller_retour": [(POS, " + v[\"impot_de_bourse\"]", "")],
}


def copie(racine, changements=()):
    """Pose une copie jetable des programmes et des deux tableaux, changée. ① RÔLE — ne jamais toucher le dépôt.
    ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la racine ; des (fichier, texte, remplacement). ④ CONDITIONS D'ENTRÉE —
    chaque texte est présent une fois exactement. ⑤ SORTIE — UNE valeur : le dossier. [rend: 1] ⑥ TRAITEMENT — copier,
    remplacer. ⑦ UNITÉ — —. ⑧ POURQUOI — un sabotage qui ne s'applique plus doit le dire. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — crée un dossier. ⑪ TERMINAISON — Rend la main, ou lève LookupError. [sort: non]"""
    d = tempfile.mkdtemp(prefix="iob_")
    os.makedirs(os.path.join(d, "programmes"))
    os.makedirs(os.path.join(d, "donnees"))
    for n in os.listdir(os.path.join(racine, "programmes")):
        if n.endswith(".py"):
            shutil.copy(os.path.join(racine, "programmes", n), os.path.join(d, "programmes", n))
    for rel in (BAR, TTF):
        shutil.copy(os.path.join(racine, rel), os.path.join(d, rel))
    for rel, a, b in changements:
        with open(os.path.join(d, rel), encoding="utf-8", newline="") as f:
            t = f.read()
        if t.count(a) != 1:
            shutil.rmtree(d, ignore_errors=True)
            raise LookupError("%s : %d fois %r" % (rel, t.count(a), a))
        with open(os.path.join(d, rel), "w", encoding="utf-8", newline="") as f:
            f.write(t.replace(a, b))
    return d


def charger(d):
    """Charge le module des positions d'un dossier. ① RÔLE — un module neuf, cache vide. ② CONTEXTE D'APPEL — `main`,
    `comparer_avant`. ③ ENTRÉE — le dossier. ④ CONDITIONS D'ENTRÉE — il porte le module. ⑤ SORTIE — UNE valeur : le
    module. [rend: 1] ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — —. ⑧ POURQUOI — le barème est gardé en mémoire par module.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]"""
    s = importlib.util.spec_from_file_location("pos_" + os.path.basename(d), os.path.join(d, POS))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def epreuves(P):
    """Joue I1 à I11. ① RÔLE — le cœur. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — le module des positions. ④ CONDITIONS
    D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : la liste des (nom, vrai ou faux, détail). [rend: 1] ⑥ TRAITEMENT — voir chaque
    commentaire. ⑦ UNITÉ — euros. ⑧ POURQUOI — en-tête. ⑨ CE QUI CLOCHE — en-tête. ⑩ EFFET — —. ⑪ TERMINAISON — Rend la
    main ; une erreur du module devient une épreuve rouge. [sort: non]"""
    out = []

    def dire(nom, obtenu, attendu):
        """Compare à un demi-centime. ① RÔLE — une ligne du bilan. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — nom ;
        fonction ; liste attendue. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — rien. [rend: rien] ⑥ TRAITEMENT — comparer.
        ⑦ UNITÉ — euros. ⑧ POURQUOI — une seule façon de comparer. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit `out`.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        try:
            v = obtenu()
            ok = len(v) == len(attendu) and all(abs(x - y) < 0.005 for x, y in zip(v, attendu))
            out.append((nom, ok, "obtenu %s, attendu %s" % ([round(x, 2) for x in v][:9], attendu[:9])))
        except Exception as e:  # noqa: BLE001
            out.append((nom, False, "%s: %s" % (type(e).__name__, e)))

    def trade(pe, px, de, ds):
        """[frais d'achat, frais de vente, gain net] de 100 000 € de Renault. ① RÔLE — un trade entier. ② CONTEXTE
        D'APPEL — I1 à I4. ③ ENTRÉE — prix et dates. ④ CONDITIONS D'ENTRÉE — dates du calendrier. ⑤ SORTIE — UNE
        liste. [rend: 1] ⑥ TRAITEMENT — les fonctions du circuit. ⑦ UNITÉ — euros. ⑧ POURQUOI — le chemin réel du juge.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]"""
        f = P.frais_aller_retour(100000.0 / pe, pe, px, "RENAULT", de, ds)
        return [f["achat"], f["vente"], P.pnl_net(pe, px, "RENAULT", de, ds)]

    # I1 — 2005, vraies lignes : ouverture de Renault 69,60 le 15-06-2005, 71,00 le 22-06-2005 (témoin des 20 ans).
    #   Achat 100 000 : courtage 150,00 ; impôt 0,3 % = 300,00 − 23 = 277,00 → 427,00.
    #   Vente 100 000 × 71 / 69,6 = 102 011,49 : courtage 153,02 ; impôt 306,03 − 23 = 283,03 → 436,05.
    #   Gain 2 011,49 − 427,00 − 436,05 = 1 148,44.
    dire("I1 2005 : impôt à l'achat ET à la vente", lambda: trade(69.6, 71.0, "2005-06-15", "2005-06-22"),
         [427.00, 436.05, 1148.44])
    # I2 — 2008 : 97,19 le 02-01-2008, 86,00 le 09-01-2008. Plus d'impôt : 150,00 et 88 486,47 × 0,15 % = 132,73.
    #   Gain −11 513,53 − 282,73 = −11 796,26.
    dire("I2 2008 : courtage seul", lambda: trade(97.19, 86.0, "2008-01-02", "2008-01-09"), [150.00, 132.73, -11796.26])
    # I3 — 2013 : 56,62 le 17-06-2013, 51,88 le 24-06-2013. Taxe de 2012 : 0,2 % à l'achat seul → 350,00 ;
    #   vente 91 628,40 × 0,15 % = 137,44 ; gain −8 371,60 − 487,44 = −8 859,04.
    dire("I3 2013 : taxe de 0,2 % à l'achat seul", lambda: trade(56.62, 51.88, "2013-06-17", "2013-06-24"),
         [350.00, 137.44, -8859.04])
    # I4 — acheté et revendu le même jour de 2005 au même prix : deux opérations, deux impôts, aucune remise.
    dire("I4 même jour de 2005 : les deux ordres paient", lambda: trade(100.0, 100.0, "2005-06-15", "2005-06-15"),
         [427.00, 427.00, -854.00])

    # I8 à I10 — les trois trades demandés par le second superviseur (echanges/RAPPORT_SUPERVISEUR_IMPOT_DE_BOURSE_2_2026-12-24.md) : prix
    #   ronds, dates réelles, chiffres faits à la main.
    # I8 — à cheval : achat le 27-12-2007, 150 + 277 = 427,00 ; vente 95 000 le 03-01-2008, 142,50, plus d'impôt.
    dire("I8 à cheval sur 2007 et 2008 : l'achat paie, la vente non", lambda: trade(100.0, 95.0, "2007-12-27", "2008-01-03"),
         [427.00, 142.50, -5569.50])
    # I9 — vente de 160 000 € le dernier jour de l'impôt : 240 + (160 000 × 0,15 % + 206,50) = 686,50.
    dire("I9 vente de 160 000 € le 31-12-2007 : seconde tranche", lambda: trade(100.0, 160.0, "2007-12-24", "2007-12-31"),
         [427.00, 686.50, 58886.50])
    # I10 — 2000, en francs : 150 + 300 − 22,87 = 427,13 à l'achat comme à la vente.
    dire("I10 année 2000, en francs", lambda: trade(100.0, 100.0, "2000-06-15", "2000-06-22"), [427.13, 427.13, -854.27])
    # I11 — à cheval sur deux années où l'impôt court : les deux ordres paient. Sans ce cas, S15 ne se voyait nulle part :
    #   en I8, la vente de 2008 ne doit rien de toute façon.
    dire("I11 à cheval sur 2005 et 2006 : les deux ordres paient", lambda: trade(100.0, 100.0, "2005-12-28", "2006-01-04"),
         [427.00, 427.00, -854.00])

    # I5 — la formule de l'article 978, refaite à part, sur 9 montants, les deux sens et les deux monnaies.
    montants = [1000.0, 7000.0, 7700.0, 100000.0, 152800.0, 153000.0, 200000.0, 268000.0, 1000000.0]
    F = 6.55957

    def loi(m, seuil, abattement, plafond):
        """Impôt selon l'article 978. ① RÔLE — le second calcul. ② CONTEXTE D'APPEL — I5. ③ ENTRÉE — ordre et trois
        montants de la loi. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — deux tranches,
        abattement, plafond. ⑦ UNITÉ — euros. ⑧ POURQUOI — contrôler les tranches du barème. ⑨ CE QUI CLOCHE — en-tête.
        ⑩ EFFET — —. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        return min(plafond, max(0.0, 0.003 * min(m, seuil) + 0.0015 * max(0.0, m - seuil) - abattement))
    for sens in ("achat", "vente"):
        dire("I5 loi en euros, " + sens, lambda s=sens: [P.cout_d_un_ordre("SORTIE41", "2005-06-15", s, m)[
            "impot_de_bourse"] for m in montants], [loi(m, 153000.0, 23.0, 610.0) for m in montants])
        dire("I5 loi en francs, " + sens, lambda s=sens: [P.cout_d_un_ordre("SORTIE41", "2001-01-03", s, m)[
            "impot_de_bourse"] for m in montants], [loi(m, 1e6 / F, 150 / F, 4000 / F) for m in montants])
    # I6 — les bornes : dernier jour des francs, premier de l'euro, dernier de l'impôt, lendemain.
    dire("I6 bornes de dates", lambda: [P.frais_ordre(1000.0, 100.0, "RNO", d, "achat") for d in (
        "2001-12-31", "2002-01-01", "2007-12-31", "2008-01-01")], [427.13, 427.00, 427.00, 150.00])
    # I7 — le majorant couvre un ordre de vente de 2001 : 150,00 + 277,13 ; à l'achat il reste 150 + 400.
    dire("I7 majorant", lambda: [P.frais_au_plus_d_un_ordre(100000.0, s) for s in ("achat", "vente")], [550.00, 427.13])
    return out


def comparer_avant(racine, commit):
    """Compare les frais avant et après, sur une grille d'ordres. ① RÔLE — dire ce qui change, et que rien d'autre ne
    change. ② CONTEXTE D'APPEL — `--avant`. ③ ENTRÉE — racine, commit. ④ CONDITIONS D'ENTRÉE — Git connaît le commit.
    ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — `git archive` des programmes et des deux tableaux dans un
    dossier jetable ; pour chaque année de 1999 à 2026, quatre dates × deux sens × quatre montants (un par tranche) × deux valeurs, comparer
    `frais_ordre`. ⑦ UNITÉ — euros. ⑧ POURQUOI — « rien d'autre ne change » se mesure. ⑨ CE QUI CLOCHE — un échantillon
    de dates. ⑩ EFFET — un dossier jetable. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]"""
    d = tempfile.mkdtemp(prefix="iob_avant_")
    apres = copie(racine)
    try:
        brut = subprocess.run(["git", "-C", racine, "archive", commit, "programmes", BAR, TTF], check=True,
                              stdout=subprocess.PIPE).stdout
        with tarfile.open(fileobj=io.BytesIO(brut)) as t:
            t.extractall(d)
        A, B = charger(d), charger(apres)
        bilan = {}
        for an in range(1999, 2027):
            for jour in ("01-02", "04-01", "08-01", "12-31"):
                for sens in ("achat", "vente"):
                    for m in (5000.0, 100000.0, 200000.0, 400000.0):
                        for v in ("RNO", "AIR"):
                            q = ("%d-%s" % (an, jour), sens)
                            e = B.frais_ordre(1.0, m, v, q[0], sens) - A.frais_ordre(1.0, m, v, q[0], sens)
                            bilan.setdefault(an, []).append(round(e, 2))
        fautes, attendus = 0, {5000.0: 0, 100000.0: 1, 200000.0: 1, 400000.0: 1}   # avant 2008, l'impôt frappe les ordres de plus de 7 667 €
        for an, e in sorted(bilan.items()):
            print("%d : %d ordres, %d changés, écarts %s" % (an, len(e), sum(1 for x in e if x), sorted(set(e))))
            fautes += [bool(x) for x in e] != [an < 2008 and bool(attendus[m]) for _j in range(8) for m in (5000.0, 100000.0, 200000.0, 400000.0) for _v in range(2)]
        print("VERDICT : " + ("chaque ordre taxable jusqu'au 31-12-2007 change, et aucun autre" if not fautes else "ROUGE"))
        return 1 if fautes else 0
    finally:
        shutil.rmtree(d, ignore_errors=True)
        shutil.rmtree(apres, ignore_errors=True)


def main():
    """Joue les épreuves, puis les sabotages. ① RÔLE — en-tête. ② CONTEXTE D'APPEL — ligne de commande. ③ ENTRÉE —
    sys.argv. ④ CONDITIONS D'ENTRÉE — en-tête. ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — en-tête.
    ⑦ UNITÉ — —. ⑧ POURQUOI — en-tête. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — dossiers jetables. ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    args = sys.argv[1:]
    racine = os.path.abspath(args[0]) if args and not args[0].startswith("--") else os.getcwd()
    if "--avant" in args:
        return comparer_avant(racine, args[args.index("--avant") + 1])
    code = 0
    for nom, ch in [("Z0", [])] + (sorted(SABOTAGES.items()) if "--saboter" in args else []):
        d = copie(racine, ch)
        try:
            r = epreuves(charger(d))
        finally:
            shutil.rmtree(d, ignore_errors=True)
        rouges = [n for n, ok, _ in r if not ok]
        if nom == "Z0":
            for n, ok, det in r:
                print("  %s  %s — %s" % ("VERT " if ok else "ROUGE", n, det))
            print("== Z0 : %d vertes, %d rouges" % (len(r) - len(rouges), len(rouges)))
            code = 1 if rouges else 0
        else:
            print("%s : %s" % (nom, "MORD — " + " · ".join(x.split(" ")[0] for x in rouges) if rouges
                               else "NE MORD PAS"))
            code = code or (0 if rouges else 1)
    print("VERDICT : " + ("conforme" if code == 0 else "ROUGE"))
    return code


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, LookupError, subprocess.CalledProcessError) as e:
        print("ARRÊT, l'épreuve n'a pas pu tourner : %s: %s" % (type(e).__name__, e))
        sys.exit(2)
