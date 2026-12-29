#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_REUNION_5 — R6-1 : une durée « aucune » sans opération dans les 70 % ne doit plus arrêter le tri.
Écrit le Ven 04-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais. N'écrit que dans des dossiers
temporaires ; ne joue aucune stratégie ; ne lit aucun cours.

USAGE
    python3 -B tests/EPREUVES_DE_LA_REUNION_5_Ven_04-12-2026.py <racine> [--saboter]
    python3 -B tests/EPREUVES_DE_LA_REUNION_5_Ven_04-12-2026.py --un-cas <CAS> <racine>

LE SENS EN TÊTE. Réunion 5 (DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160). Le RELU de Cowork c2db2c4d5 (04-12-2026, 00h59)
a mesuré R6-1 : sur GitHub (Enchainer, passage 47219395336), le tri s'ARRÊTE sur la version C5E10-OBS-V1-E01-0061,
durée « aucune », zéro opération dans la partie de réglage : JOUER écrit la réussite VIDE (comme pour toute version
sans opération) et le tri exigeait les quatre cases de la partie de réglage remplies ou vides ensemble. La règle
écrite au ④ de l'en-tête de TRIER_LES_VARIANTES — « une version à zéro opération porte un gain « 0.00 » et une
réussite vide » — vaut pour toutes les durées ; le lecteur l'applique maintenant à la durée « aucune » aussi.
R1 : la VRAIE ligne (R-732), jouée par l'épreuve Enchainer sur une copie de la pointe 12cbc686c (rejouée chez le
Chat le 04-12-2026 vers 02h50, même arrêt que GitHub), est lue et rangée « non mesurable, zéro opération ».
Seule retouche : `versions_dans_l_essai` vaut « 1 » (le fichier de l'épreuve n'en porte qu'une ; vraie valeur 3234).
R2 : la même ligne avec une réussite ÉCRITE à zéro opération reste refusée. R3 : une « aucune » avec des opérations
et une réussite vide reste arrêtée par le contrôle « vides en partie seulement ». R4 : la ligne d'avant A-1106 (les
quatre cases vides, période non jouée) reste lue, « non mesurable, embargo non tranché ».
① RÔLE — Éprouver la réparation de R6-1 ; puis chaque sabotage doit faire rougir SON cas (R-731).
② CONTEXTE D'APPEL — À la main.
③ ENTRÉE — la racine d'un dépôt (copie ou arbre de travail ; rien n'y est écrit).
④ CONDITIONS D'ENTRÉE — programmes/ sous la racine.
⑤ SORTIE — Un code : 0 tout vert (et, avec --saboter, chaque sabotage mord) ; 1 sinon ; 2 usage.
⑥ TRAITEMENT — chaque cas dans un processus neuf, sur un fichier de résultats écrit dans un dossier temporaire ; un
  sabotage : une copie de programmes/, le texte remplacé (une occurrence exactement), le cas rejoué.
⑦ UNITÉ — —
⑧ POURQUOI — R-731, R-732, R-734 ; R-708 (une seule règle de la réussite à zéro opération, celle du lecteur).
⑨ CE QUI CLOCHE — R1 ne rejoue pas JOUER : la ligne est recopiée de sa sortie (le jeu prend 3 min). Le nombre de
  versions « aucune » sans opération d'IND-001 n'est pas mesuré (IND-001 n'est jamais joué ici). Sur la copie
  d'Enchainer, 49 versions « aucune » sur 539 n'ont aucune opération dans les 70 % (mesuré le 04-12-2026).
⑩ EFFET — Écrit et efface des dossiers temporaires ; affiche.
⑪ TERMINAISON — Rend la main ; chaque processus fils est borné à 120 s.
"""
import csv
import os
import shutil
import subprocess
import sys
import tempfile


def _passe_e4_2(T, ligne, conditions):
    """Appelle `TRIER_LES_VARIANTES.passe_le_critere` avec les deux barres d'E4-2 (lot essai-e42, 05-12-2026), les cases
    d'E4-2 rendues NEUTRES (p70 = 0, p_hasard_70 = 0 à météo égale, A-1668, sous N = 1 et la largeur 0,5) : cette épreuve
    éprouve d'autres conditions ; E4-2 a ses épreuves (tests/EPREUVES_DU_FILTRE_LARGE_E4_2_Sam_05-12-2026.py).
    ①appeler ②cette épreuve ③module, ligne, conditions ④— ⑤les trois valeurs de passe_le_critere ⑥copie de la ligne
    ⑦— ⑧la signature a gagné `barres` ⑨— ⑩— ⑪rend. [rend: 3] [sort: non]"""
    return T.passe_le_critere(dict(ligne, p70="0", p_hasard_70="0", tirages_hasard_70="aucun, à météo égale"), conditions,
                              {"N": 1, "largeur": 0.5})


# LA VRAIE LIGNE C5E10-OBS-V1-E01-0061 (RESULTATS_C5E10-OBS-V1_E01.csv écrit par l'épreuve Enchainer, pointe
# 12cbc686c, copie jetable, 04-12-2026) — recopiée telle quelle, colonne par colonne, sauf `versions_dans_l_essai`.
LIGNE_0061 = {
    "id_version": "C5E10-OBS-V1-E01-0061",
    "strategie": "C5E10-OBS-V1",
    "essai": "E01",
    "versions_dans_l_essai": "3234",
    "tp": "0.02",
    "sl": "0.015",
    "horizon": "aucune",
    "univers": "FGR",
    "periode_debut": "2024-01-02",
    "periode_fin": "2025-07-24",
    "operations": "0",
    "reussite_pourcents_exacte": "",
    "gain_net_euros": "0.00",
    "bareme": "REEL",
    "fin_ecrite_dans_la_fiche": "2026-07-10",
    "cours_joues": "donnees/cours_maitre.csv",
    "empreinte_des_cours": "d47410529c3e76f0",
    "frontiere_70_30": "2025-10-06",
    "embargo_seances": "21",
    "operations_70": "0",
    "reussite_pourcents_exacte_70": "",
    "gain_net_euros_70": "0.00",
    "operations_a_part_fin_des_donnees": "0",
    "gain_net_euros_a_part_fin_des_donnees": "0.00",
    "empreinte_des_reglages": "44f4ca424beb32b3",
    "empreinte_de_la_fiche": "4487073fe436dfd9",
    "empreinte_du_bareme": "ca6cd9eb0fa3e88d",
    "types_de_marche_figes": "TYPES DE MARCHÉ FIGÉS : donnees/types_de_marche/TYPES_DE_MARCHE_FIGES_FENETRE_21_2000-01-03_AU_2026-10-30_Jeu_03-12-2026_22h41.csv @ 8afc09db5e39169d",
    "operations_70_au_dela_de_l_alerte": "0",
    "types_perdants_70": "",
    "operations_70_retirees_par_la_purge": "0",
    "operations_70_jour_meme_HAUSSE_CALME": "0",
    "gain_net_euros_70_jour_meme_HAUSSE_CALME": "0.00",
    "operations_70_jour_meme_HAUSSE_AGITEE": "0",
    "gain_net_euros_70_jour_meme_HAUSSE_AGITEE": "0.00",
    "operations_70_jour_meme_BAISSE_CALME": "0",
    "gain_net_euros_70_jour_meme_BAISSE_CALME": "0.00",
    "operations_70_jour_meme_BAISSE_AGITEE": "0",
    "gain_net_euros_70_jour_meme_BAISSE_AGITEE": "0.00",
    "operations_70_jour_meme_INCONNU": "0",
    "gain_net_euros_70_jour_meme_INCONNU": "0.00",
    "operations_70_apres_coup_HAUSSE_CALME": "0",
    "gain_net_euros_70_apres_coup_HAUSSE_CALME": "0.00",
    "operations_70_apres_coup_HAUSSE_AGITEE": "0",
    "gain_net_euros_70_apres_coup_HAUSSE_AGITEE": "0.00",
    "operations_70_apres_coup_BAISSE_CALME": "0",
    "gain_net_euros_70_apres_coup_BAISSE_CALME": "0.00",
    "operations_70_apres_coup_BAISSE_AGITEE": "0",
    "gain_net_euros_70_apres_coup_BAISSE_AGITEE": "0.00",
    "operations_70_apres_coup_INCONNU": "0",
    "gain_net_euros_70_apres_coup_INCONNU": "0.00",
}
VRAIE_ANNONCE = "3234"


def _modules(racine):
    """Charge le tri et le contrat de la racine. [rend: 2] [sort: non]"""
    p = os.path.join(racine, "programmes")
    sys.path.insert(0, p)
    import TRIER_LES_VARIANTES as T
    import CONTRATS_DES_FICHIERS as C
    return T, C


def _lire(racine, **changes):
    """Écrit la ligne (changée) dans un fichier de résultats et le lit par le tri.
    [rend: 3 — (lignes ou None, message d'arrêt ou « », T)] [sort: non]"""
    T, C = _modules(racine)
    ligne = dict(LIGNE_0061, versions_dans_l_essai="1", **changes)
    d = tempfile.mkdtemp(prefix="reu5_")
    try:
        f = os.path.join(d, "RESULTATS_C5E10-OBS-V1_E01.csv")
        with open(f, "w", encoding="utf-8", newline="") as h:
            w = csv.DictWriter(h, fieldnames=list(C.RESULTATS_DES_VERSIONS))
            w.writeheader()
            w.writerow(ligne)
        try:
            return T.lire_les_resultats(f, C), "", T
        except ValueError as e:
            return None, str(e), T
    finally:
        shutil.rmtree(d, ignore_errors=True)


def r1(racine):
    """R1 — la vraie ligne 0061 est lue ; le tri la dit non mesurable, zéro opération. [rend: 2] [sort: non]"""
    lignes, arret, T = _lire(racine)
    if lignes is None:
        return False, "ARRÊT : %s" % arret[:300]
    p = _passe_e4_2(T, lignes[0], [("gain_net_euros_70", ">", 0.0)])
    return p == (False, True, T.RAISON_ZERO), "lue ; critère : %s" % (p,)


def r2(racine):
    """R2 — la même ligne avec une réussite écrite à zéro opération : refusée. [rend: 2] [sort: non]"""
    lignes, arret, _T = _lire(racine, reussite_pourcents_exacte_70="50.000000")
    return lignes is None and "zéro opération_70" in arret, arret[:200] or "LUE"


def r3(racine):
    """R3 — « aucune », 3 opérations, réussite vide : arrêt « vides en partie seulement ». [rend: 2] [sort: non]"""
    lignes, arret, _T = _lire(racine, operations_70="3", gain_net_euros_70="120.00")
    return lignes is None and "en partie seulement" in arret, arret[:200] or "LUE"


def r4(racine):
    """R4 — la ligne d'avant A-1106 (quatre cases vides, période non jouée) : lue, embargo non tranché.
    [rend: 2] [sort: non]"""
    vide = {c: "" for c in ("operations_70", "reussite_pourcents_exacte_70", "gain_net_euros_70", "embargo_seances",
                            "operations", "reussite_pourcents_exacte", "gain_net_euros")}
    lignes, arret, T = _lire(racine, **vide)
    if lignes is None:
        return False, "ARRÊT : %s" % arret[:300]
    p = _passe_e4_2(T, lignes[0], [("gain_net_euros_70", ">", 0.0)])
    return p == (False, True, T.RAISON_AUCUNE), "lue ; critère : %s" % (p,)


CAS = (("R1", r1), ("R2", r2), ("R3", r3), ("R4", r4))
# (nom, programme, texte exact, remplacement, cas visé) — chacun doit faire rougir SON cas
SABOTAGES = (
    ("SR1_quatre_cases_exigees", "TRIER_LES_VARIANTES.py",
     "        if aucune and remplies and any(c not in remplies for c in attendues):\n",
     "        if aucune and remplies and len(remplies) != len(CASES_DE_LA_PARTIE_DE_REGLAGE):\n", "R1"),
    ("SR2_vides_en_partie_admis", "TRIER_LES_VARIANTES.py",
     "        if aucune and remplies and any(c not in remplies for c in attendues):\n", "        if False:\n", "R3"),
    ("SR3_reussite_toujours_exemptee", "TRIER_LES_VARIANTES.py",
     "                             and int(l[\"operations_70\"].strip()) == 0)]\n", ")]\n", "R3"),
    ("SR4_reussite_ecrite_a_zero_admise", "TRIER_LES_VARIANTES.py",
     "            if int(ops) == 0 and (gain != 0 or reussite):\n", "            if int(ops) == 0 and gain != 0:\n", "R2"),
)


def un_cas(nom, racine):
    """Joue un cas, rend (vert, détail). [rend: 2] [sort: non]"""
    try:
        return dict(CAS)[nom](racine)
    except Exception as e:  # noqa: BLE001 — une exception est un rouge
        return False, "EXCEPTION %s: %s" % (type(e).__name__, e)


def main(argv):
    """Verdict. ① RÔLE — cas, puis sabotages. ⑤ SORTIE — 0, 1 ou 2. [rend: 1] [sort: non]"""
    if argv[1:2] == ["--un-cas"]:
        if len(argv) != 4 or argv[2] not in dict(CAS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        ok, d = un_cas(argv[2], os.path.abspath(argv[3]))
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", argv[2], d[:500]))
        return 0 if ok else 1
    pos = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--saboter"} or not os.path.isdir(os.path.join(pos[0], "programmes")):
        print(__doc__.split("LE SENS")[0])
        return 2
    racine = os.path.abspath(pos[0])
    rouge = False
    for nom, _f in CAS:
        p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", nom, racine],
                           capture_output=True, text=True, timeout=120)
        rouge |= p.returncode != 0
        print((p.stdout + p.stderr).strip()[-600:])
    if rouge or "--saboter" not in opts:
        print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert"))
        return 1 if rouge else 0
    travail = tempfile.mkdtemp(prefix="reu5_sab_")
    try:
        for nom, prog, avant, apres, vise in SABOTAGES:
            sab = os.path.join(travail, nom)
            shutil.copytree(os.path.join(racine, "programmes"), os.path.join(sab, "programmes"),
                            ignore=shutil.ignore_patterns("__pycache__"))
            f = os.path.join(sab, "programmes", prog)
            texte = open(f, encoding="utf-8").read()
            if texte.count(avant) != 1:
                print("NON APPLICABLE %s (%d occurrences)" % (nom, texte.count(avant)))
                rouge = True
                continue
            open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
            p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", vise, sab],
                               capture_output=True, text=True, timeout=120)
            mord = p.returncode == 1
            rouge |= not mord
            print("%s %-34s vise %s · %s" % ("MORD       " if mord else "NE MORD PAS", nom, vise,
                                             (p.stdout + p.stderr).strip()[-220:]))
            shutil.rmtree(sab, ignore_errors=True)
    finally:
        shutil.rmtree(travail, ignore_errors=True)
    print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert, chaque sabotage mord"))
    return 1 if rouge else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
