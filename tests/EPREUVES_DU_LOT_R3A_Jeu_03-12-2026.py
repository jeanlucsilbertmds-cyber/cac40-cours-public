#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_LOT_R3A — les gestes du lot R3A du plan R505, un cas par geste, puis leurs sabotages.
Écrit le Jeu 03-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais. N'écrit que dans des dossiers
temporaires ; ne lit jamais l'indice réel pour concevoir quoi que ce soit ; ne joue aucune stratégie.

USAGE
    python3 -B tests/EPREUVES_DU_LOT_R3A_Jeu_03-12-2026.py <racine> [--saboter]
    python3 -B tests/EPREUVES_DU_LOT_R3A_Jeu_03-12-2026.py --un-cas <CAS> <racine>   (protocole du prouveur des lignes)

LE SENS EN TÊTE. Le lot R3A (DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160 ③) : R1, la moulinette lancée par l'enchaîneur lit
le figé que NOMME la déclaration de la mère (A-1197) ; R2, VERSER garde l'ancien constat en tête (Q-R2-4) ; R5,
P-ANNEES-JAMAIS-VUES, lecture la plus stricte (A-1231) ; R6, l'ordre de passage par la raison (A-1090, Q-P1, Q-P2).
① RÔLE — Éprouver chaque geste sur un cas, dont un au moins vient d'une VRAIE ligne (R-732) ; puis chaque sabotage doit
  faire rougir SON cas (R-731).
② CONTEXTE D'APPEL — À la main ; le prouveur des lignes (« --un-cas »).
③ ENTRÉE — la racine d'un dépôt (copie), qui porte programmes/ et donnees/.
④ CONDITIONS D'ENTRÉE — programmes/ et donnees/ sous la racine.
⑤ SORTIE — Un code : 0 tout vert (et, avec --saboter, chaque sabotage mord) ; 1 sinon ; 2 usage.
⑥ TRAITEMENT — les cas de CAS, chacun dans un processus neuf pour --un-cas ; les sabotages : une copie EN VRAIS
  FICHIERS de programmes/ (jamais de liens), le texte remplacé, le cas visé rejoué dans un processus neuf.
⑦ UNITÉ — —
⑧ POURQUOI — R-731, R-732, R-734.
⑨ CE QUI CLOCHE — R5 éprouve la fonction `regards_avant_la_regle_de_l_univers` avec un registre fourni à la main (la
  lecture du registre remplacée dans le processus) ; l'APPEL depuis `lire_la_declaration` n'est vu par aucun cas (NON
  ÉPROUVÉ, nommé dans la note du lot).
⑩ EFFET — Écrit et efface des dossiers temporaires ; affiche.
⑪ TERMINAISON — Rend la main ; chaque processus fils est borné à 120 s.
"""
import csv
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))


def _module(racine, nom):
    """Charge un programme de la racine. ① RÔLE — éprouver la copie. ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — racine,
    nom. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur, le module. [rend: 1] ⑥ TRAITEMENT — sys.path, import.
    ⑦ UNITÉ — —. ⑧ POURQUOI — jamais le dossier de ce fichier. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — sys.path.
    ⑪ TERMINAISON — rend la main ou lève ImportError. [sort: non]"""
    p = os.path.join(racine, "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    return __import__(nom)


class _ContratFactice:
    """Un contrat réduit : la marque du vrai contrat, et une déclaration fournie. ① RÔLE — isoler R1. [sort: non]"""
    def __init__(self, vrai, decl=None, absent=False):
        self.MARQUE_DES_TYPES_DE_MARCHE_FIGES = vrai.MARQUE_DES_TYPES_DE_MARCHE_FIGES
        self._decl, self._absent = decl, absent

    def declaration_de_la_fiche(self, base, sid, instant):
        """Rend la déclaration fournie, ou lève FileNotFoundError. [rend: 1] [sort: non]"""
        if self._absent:
            raise FileNotFoundError("donnees/DECLARATIONS_DATEES.csv")
        return self._decl


def r1(racine):
    """R1 — `JOUER_LES_VERSIONS.case_des_types_de_la_declaration` : la VRAIE déclaration d'IND-001-RETEST en vigueur le
    2026-12-03 à 21h00 (D1, case en texte libre) est refusée en disant pourquoi ; une déclaration absente ou un fichier
    absent sont refusés ; une case qui nomme un figé est rendue telle quelle. R1b (réunion 4, D1BIS refaite, DÉLÉGUÉ — À
    REVOIR PAR JEAN-LUC, A-1160) : la DERNIÈRE vraie déclaration d'IND-001-RETEST, lue juste après sa date, est rendue,
    et elle nomme le figé du contrat (CONTRATS.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE) — un contrat repointé sans
    redéclarer la mère, ou une mère redéclarée en texte libre, rougit ici. [rend: 2] [sort: non]"""
    import datetime as _dt
    JV, C = _module(racine, "JOUER_LES_VERSIONS"), _module(racine, "CONTRATS_DES_FICHIERS")
    instant = "2026-12-03T21:00:00+01:00"
    case_r, refus_r = JV.case_des_types_de_la_declaration(racine, "IND-001-RETEST", C, instant)
    derniere = [l for l in C.declarations_du_fichier(racine) if l["fiche_id"] == "IND-001-RETEST"][-1]
    apres = (_dt.datetime.fromisoformat(derniere["date_declaration"]) + _dt.timedelta(minutes=1)).isoformat()
    case_n, refus_n = JV.case_des_types_de_la_declaration(racine, "IND-001-RETEST", C, apres)
    bonne = "%s donnees/types_de_marche/X.csv @ 0123456789abcdef" % C.MARQUE_DES_TYPES_DE_MARCHE_FIGES
    c1, m1 = JV.case_des_types_de_la_declaration(racine, "S", _ContratFactice(C, {"epoques": bonne,
                                                                                  "date_declaration": "d"}), instant)
    c2, m2 = JV.case_des_types_de_la_declaration(racine, "S", _ContratFactice(C, None), instant)
    c3, m3 = JV.case_des_types_de_la_declaration(racine, "S", _ContratFactice(C, absent=True), instant)
    c4, m4 = JV.case_des_types_de_la_declaration(racine, "S", _ContratFactice(C, {"epoques": "",
                                                                                  "date_declaration": "d"}), instant)
    ok = (case_r is None and "ne nomme pas de découpage figé" in (refus_r or "") and "A-1197" in refus_r
          and c1 == bonne and m1 is None
          and c2 is None and "aucune déclaration datée" in m2
          and c3 is None and "aucune déclaration datée" in m3
          and c4 is None and "ne nomme pas" in m4
          and C.OPTION_TYPES_DE_LA_DECLARATION == JV.OPTION_TYPES_DE_LA_DECLARATION
          and refus_n is None and case_n == C.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE)
    return ok, "réel IND-001-RETEST : %s · bonne %r · sans décl. %r · case vide %r · R1b dernière (%s) : %s" % (
        (refus_r or "")[-140:], c1 is not None, (m2 or "")[-60:], (m4 or "")[-60:], derniere["date_declaration"],
        "nomme le figé du contrat" if case_n == C.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE else
        "case %r · contrat %r · refus %r" % (case_n, C.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE, (refus_n or "")[-120:]))


def r2(racine):
    """R2 — VERSER garde l'ancien constat en tête : `constat_garde` sur quatre cas, puis un versement RÉEL d'un fragment
    sur la vraie ligne E2-1 de la grille, dans une copie : l'ancien constat reste en tête, rien d'autre ne change.
    [rend: 2] [sort: non]"""
    V = _module(racine, "VERSER_LES_FRAGMENTS_DE_LA_GRILLE")
    ok = (V.constat_garde("A", "B") == "A · B" and V.constat_garde("", "B") == "B"
          and V.constat_garde("A", "A · B") == "A · B" and V.constat_garde("A · B", "B") == "A · B")
    C = _module(racine, "CONTRATS_DES_FICHIERS")
    t = tempfile.mkdtemp(prefix="r3a_r2_")
    try:
        for d in ("programmes", os.path.dirname(C.GRILLE_R505)):
            os.makedirs(os.path.join(t, d), exist_ok=True)
        for f in ("CONTRATS_DES_FICHIERS.py", "CONTROLER_LA_GRILLE.py", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py"):
            shutil.copyfile(os.path.join(racine, "programmes", f), os.path.join(t, "programmes", f))
        shutil.copyfile(os.path.join(racine, C.GRILLE_R505), os.path.join(t, C.GRILLE_R505))
        lire = lambda: {l["identifiant"]: l for l in csv.DictReader(open(os.path.join(t, C.GRILLE_R505),
                                                                         encoding="utf-8"), delimiter=";")}
        avant = lire()
        frag = os.path.join(t, "FRAG.csv")
        with open(frag, "w", encoding="utf-8", newline="") as f:
            f.write("identifiant;etat;constat\nE2-1;%s;CONSTAT NEUF DE L'ÉPREUVE R2\n" % avant["E2-1"]["etat"])
        code = V.verser(t, [frag], ecrire=True, dire=lambda *_: None)
        apres = lire()
        ok = ok and code == 0 and apres["E2-1"]["constat"] == avant["E2-1"]["constat"].strip() + \
            " · CONSTAT NEUF DE L'ÉPREUVE R2" and all(apres[i] == avant[i] for i in avant if i not in ("E2-1",
                                                                                                    "LOI-EMPREINTE"))
        return ok, "E2-1 : %r … %r" % (apres["E2-1"]["constat"][:40], apres["E2-1"]["constat"][-40:])
    finally:
        shutil.rmtree(t, ignore_errors=True)


def r5(racine):
    """R5 — `TENIR_LE_REGISTRE_DES_ESSAIS.regards_avant_la_regle_de_l_univers` : un registre fourni (trois regards de
    DEUX autres fiches) ; seuls ceux qui touchent les années d'examen ET datent du jour de la règle ou d'avant sont
    rendus ; une période illisible rend None. [rend: 2] [sort: non]"""
    T = _module(racine, "TENIR_LE_REGISTRE_DES_ESSAIS")
    def e(fiche, periode, quand):
        return {"nature": "PREENREGISTREMENT", "fiche_id": fiche, "genre_d_essai": "ESSAI",
                "hypothese": {"periode": periode}, "horodatage_paris": quand}
    reg = {"a1": e("AUTRE-1", "2020-01-02..2021-12-31", "2026-10-01T10:00:00+02:00"),
           "b2": e("AUTRE-2", "2022-01-03..2022-12-30", "2026-11-15T09:00:00+01:00"),
           "c3": e("AUTRE-1", "2010-01-04..2011-12-30", "2026-10-01T10:00:00+02:00")}
    garde = T.lire_le_registre
    try:
        T.lire_le_registre = lambda _r: (dict(reg), [])
        x1 = T.regards_avant_la_regle_de_l_univers(racine, "2018-10-15..2023-12-29", "2026-11-01")
        x2 = T.regards_avant_la_regle_de_l_univers(racine, "2018-10-15..2023-12-29", "2026-11-15")
        x3 = T.regards_avant_la_regle_de_l_univers(racine, "2018-10-15..2023-12-29", "2026-09-30")
        x4 = T.regards_avant_la_regle_de_l_univers(racine, "2018-10-15..2023-12-29", "01-11-2026")
        reg["d4"] = e("AUTRE-3", "illisible", "2026-10-01T10:00:00+02:00")
        x5 = T.regards_avant_la_regle_de_l_univers(racine, "2018-10-15..2023-12-29", "2026-11-01")
    finally:
        T.lire_le_registre = garde
    ok = (x1 == (["a1"], "") and x2 == (["a1", "b2"], "") and x3 == ([], "") and x4[0] is None
          and x5[0] is None)
    return ok, "règle 01-11 : %s · 15-11 : %s · 30-09 : %s · date illisible : %s · période illisible : %s" % (
        x1[0], x2[0], x3[0], x4[1][:40], (x5[1] or "")[:50])


def r6(racine):
    """R6 — `ORDONNER_LES_PASSAGES` : les fiches LABO sans essai, celles qui ont une raison d'abord ; « inconnue »
    (toute casse, accents) ne compte pas ; la VRAIE raison déclarée d'IND-001-RETEST compte. [rend: 2] [sort: non]"""
    O, C = _module(racine, "ORDONNER_LES_PASSAGES"), _module(racine, "CONTRATS_DES_FICHIERS")
    fiches = {"F1": {"etat_vie": "LABO"}, "F2": {"etat_vie": "LABO"}, "F3": {"etat_vie": "QA"},
              "F4": {"etat_vie": " labo "}, "F5": {"etat_vie": "LABO"}, "F6": {"etat_vie": "LABO"}}
    attente = O.fiches_en_attente(fiches, {"F5": 2}, C.ETAT_D_UNE_VERSION_DE_MOULINETTE)
    ordre = O.ordre_de_passage(attente, {"F1": "Inconnue", "F2": "les vendeurs forcés paient la liquidité",
                                         "F4": "", "F6": "INCONNUE."})
    reelle = [l for l in C.declarations_du_fichier(racine) if l["fiche_id"] == "IND-001-RETEST"][-1]["raison"]
    ok = (attente == ["F1", "F2", "F4", "F6"] and ordre == [("F2", True), ("F1", False), ("F4", False), ("F6", False)]
          and O.a_une_raison(reelle) and not O.a_une_raison("Aucune") and not O.a_une_raison(None))
    return ok, "attente %s · ordre %s · raison réelle d'IND-001-RETEST comptée : %s" % (attente, ordre,
                                                                                      O.a_une_raison(reelle))


CAS = (("R1", r1), ("R2", r2), ("R5", r5), ("R6", r6))
# (nom, programme, texte exact, remplacement, cas visé) — chacun doit faire rougir SON cas
SABOTAGES = (
    ("SR1_case_libre_acceptee", "JOUER_LES_VERSIONS.py",
     "    if not case.startswith(contrat.MARQUE_DES_TYPES_DE_MARCHE_FIGES):\n", "    if False:\n", "R1"),
    ("SR1b_sans_declaration_accepte", "JOUER_LES_VERSIONS.py",
     "    if decl is None:\n        return None, tete +", "    if False:\n        return None, tete +", "R1"),
    ("SR1c_contrat_repointe_sans_redeclarer", "CONTRATS_DES_FICHIERS.py",
     "TYPES_DE_MARCHE_FIGES_FENETRE_21_AMORCE_1990_2000-01-03_AU_2026-10-30_Sam_05-12-2026_20h55.csv @ 72db4ed891d193ef",
     "TYPES_DE_MARCHE_FIGES_FENETRE_21_2000-01-03_AU_2026-10-30_Jeu_03-12-2026_22h41.csv @ 8afc09db5e39169d", "R1"),
    ("SR2_constat_remplace", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     "            v = constat_garde(par_id[ident][c], v)\n", "            pass\n", "R2"),
    ("SR5_toutes_les_dates", "TENIR_LE_REGISTRE_DES_ESSAIS.py",
     'if str(entrees[n].get("horodatage_paris") or "")[:10] <= regle)', "if True)", "R5"),
    ("SR5b_jour_meme_exclu", "TENIR_LE_REGISTRE_DES_ESSAIS.py",
     'if str(entrees[n].get("horodatage_paris") or "")[:10] <= regle)',
     'if str(entrees[n].get("horodatage_paris") or "")[:10] < regle)', "R5"),
    ("SR6_inconnue_compte", "ORDONNER_LES_PASSAGES.py",
     "    return bool(t) and t not in MOTS_SANS_RAISON\n", "    return bool(t)\n", "R6"),
    ("SR6b_ordre_du_registre", "ORDONNER_LES_PASSAGES.py",
     "    return sorted(marques, key=lambda x: not x[1])\n", "    return marques\n", "R6"),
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
        # PROTOCOLE D'UN CAS (CONTRATS.OPTION_D_UN_CAS) : 0 vert · 1 rouge · 2 cas inconnu ou arguments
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
    travail = tempfile.mkdtemp(prefix="r3a_sab_")
    try:
        for nom, prog, avant, apres, vise in SABOTAGES:
            sab = os.path.join(travail, nom)
            # COPIE EN VRAIS FICHIERS (jamais de liens : incident du lot M) — programmes/ et les données lues
            shutil.copytree(os.path.join(racine, "programmes"), os.path.join(sab, "programmes"),
                            ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copytree(os.path.join(racine, "donnees"), os.path.join(sab, "donnees"),
                            ignore=shutil.ignore_patterns("cours_maitre.csv", "sources_indice", "historique*"))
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
            print("%s %-30s vise %s · %s" % ("MORD       " if mord else "NE MORD PAS", nom, vise,
                                             (p.stdout + p.stderr).strip()[-220:]))
            shutil.rmtree(sab, ignore_errors=True)
    finally:
        shutil.rmtree(travail, ignore_errors=True)
    print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert, chaque sabotage mord"))
    return 1 if rouge else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
