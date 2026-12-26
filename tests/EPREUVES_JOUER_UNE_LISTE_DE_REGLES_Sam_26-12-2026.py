#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_JOUER_UNE_LISTE_DE_REGLES — les épreuves de programmes/JOUER_UNE_LISTE_DE_REGLES.py, avec sabotages. Simulation uniquement.

① RÔLE — Prouver qu'une panne n'arrête pas les règles suivantes, que la réussite se lit dans l'état et le carnet et jamais au code
  de sortie, et que le tableau dit tout : résultats, pannes, nombre d'essais voisins. Chaque épreuve ROUGIT quand on retire ce
  qu'elle teste (R-731).
② CONTEXTE D'APPEL — Le certificateur, et à la main :
  `python3 tests/EPREUVES_JOUER_UNE_LISTE_DE_REGLES_Sam_26-12-2026.py <racine> [--saboter]`.
③ ENTRÉE — La racine d'un clone ; `--saboter`.
④ CONDITIONS D'ENTRÉE — git. AUCUN VRAI COURS : la copie, les stratégies, les cours et le carnet sont fabriqués par
  tests/EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py (R-708), dont les programmes de calcul sont des doublures.
⑤ SORTIE — UNE valeur : 0 tout est vert (avec --saboter : et chaque sabotage a rougi l'épreuve qu'il vise) · 1 sinon.
⑥ TRAITEMENT — Deux cas passent par le VRAI lanceur et un vrai carnet local ; les autres, par des états, un index et des lanceurs
  fabriqués. Avec --saboter : changer une ligne du programme, exiger que l'épreuve visée rougisse.
⑦ UNITÉ — des épreuves.
⑧ POURQUOI — BACKLOG A-1666.
⑨ CE QUI CLOCHE — Le vrai jeu, le vrai tri et la vraie fiche ne sont pas joués ici.
⑩ EFFET — Dossiers temporaires, effacés.
⑪ TERMINAISON — Chaque lancement est borné par le lanceur. [sort: oui — code]
"""
import contextlib
import importlib.util
import io
import json
import os
import shutil
import sys
import tempfile
import time
import types

sys.dont_write_bytecode = True
RACINE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else os.getcwd()
PROGRAMMES = os.path.join(RACINE, "programmes")
sys.path.insert(0, PROGRAMMES)
os.environ["MOULINETTE_HORS_GITHUB"] = "épreuve sur des dossiers fabriqués"
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import LANCER_UNE_STRATEGIE as LANCEUR  # noqa: E402

NOM = "JOUER_UNE_LISTE_DE_REGLES.py"
CODE = open(os.path.join(PROGRAMMES, NOM), encoding="utf-8").read()
_s = importlib.util.spec_from_file_location("epreuve_du_lanceur", os.path.join(RACINE, "tests", "EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py"))
EL = importlib.util.module_from_spec(_s)
_s.loader.exec_module(EL)
EL.SOURCE_DES_PROGRAMMES = PROGRAMMES
A, B, D = EL.SID, "FAUX-NON-VALIDEE", "FAUX-SUIVANTE"


def charger(code):
    """Rend le programme, peut-être saboté, chargé dans ce processus. (rend: 1 ; sort: non)"""
    m = types.ModuleType("liste")
    m.__file__ = os.path.join(PROGRAMMES, NOM)
    exec(compile(code, NOM, "exec"), m.__dict__)
    return m


def monde():
    """Fabrique une copie à TROIS stratégies factices, celle du milieu sans réglages validés ; rend (copie, clone du carnet). (rend: 2 ; sort: non)"""
    c = EL.fabriquer(os.path.join(tempfile.mkdtemp(), "copie"))
    clone = EL.carnet_d_epreuve(c)
    registre = os.path.join(c, C.REGISTRE_DES_STRATEGIES)
    lignes = open(registre, encoding="utf-8").read()
    patron = next(l for l in lignes.splitlines(True) if l.startswith(A + ","))
    with open(registre, "a", encoding="utf-8") as fh:
        fh.write(patron.replace(A, B) + patron.replace(A, D).replace(",4,2,10,", ",5,2,10,"))
    shutil.copyfile(registre, os.path.join(clone, C.REGISTRE_DES_STRATEGIES))
    tableau = os.path.join(c, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_E01.csv")
    regle = open(tableau % A, encoding="utf-8").read()
    for s, mention in ((B, "à valider"), (D, "Jean-Luc le 25-11-2026")):
        with open(tableau % s, "w", encoding="utf-8") as fh:
            fh.write(regle.replace(A, s).replace("Jean-Luc le 25-11-2026", mention))
    catalogue = os.path.join(c, C.CATALOGUE_DES_IDEES)
    texte = open(catalogue, encoding="utf-8").read()
    EL.ecrire_dans_la_copie(c, C.CATALOGUE_DES_IDEES, texte.replace("FICHE:" + A, "FICHE:%s | FICHE:%s | FICHE:%s" % (A, B, D)))
    # la doublure de la fiche donne aussi une ligne lisible par le tableau
    p = os.path.join(c, "programmes", "FAIRE_LA_FICHE_COMPLETE.py")
    texte = open(p, encoding="utf-8").read()
    assert texte.count('"id_version": "factice",') == 1
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(texte.replace('"id_version": "factice",', '"id_version": "factice", "comptabilite": C.UN_JETON, "operations": "777",'))
    return c, clone


def appeler(m, *argv):
    """Rend (code, écran) de la ligne de commande. (rend: 2 ; sort: non)"""
    ecran = io.StringIO()
    with contextlib.redirect_stdout(ecran):
        code = m.main(["x"] + list(argv))
    return code, ecran.getvalue()


def au_milieu(code):
    """Trois règles, la deuxième en panne : la troisième est jouée, le tableau montre les trois, code 1. Relancée une fois validée :
    code 0, et rien n'est rejoué. (rend: 1 ; sort: non)"""
    m, (c, clone) = charger(code), monde()
    sortie = os.path.join(os.path.dirname(c), "tableau.md")
    k, _e = appeler(m, c, clone, "--sortie=" + sortie, A, B, D)
    t = open(sortie, encoding="utf-8").read()
    ok = k == 1 and "| %s | 777 |" % A in t and "| %s | 777 |" % D in t and "| %s | PANNE |" % B in t and "ATTEND JEAN-LUC" in t \
        and "Essais voisins : 14 réglages" in t
    v = os.path.join(c, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_E01.csv" % B)
    texte = open(v, encoding="utf-8").read()
    with open(v, "w", encoding="utf-8") as fh:
        fh.write(texte.replace("à valider", "Jean-Luc le 25-11-2026").replace("%s,E01,sl,x,2," % B, "%s,E01,sl,x,2.5," % B))
    reg = os.path.join(c, C.REGISTRE_DES_STRATEGIES)      # B devient une autre règle qu'A : sinon le carnet la dit déjà jouée
    texte = open(reg, encoding="utf-8").read()
    for f in (reg, os.path.join(clone, C.REGISTRE_DES_STRATEGIES)):
        with open(f, "w", encoding="utf-8") as fh:
            fh.write(texte.replace(B + ",4,2,10,", B + ",6,2,10,"))
    k, _e = appeler(m, c, clone, "--sortie=" + sortie, A, B, D)
    t = open(sortie, encoding="utf-8").read()
    return ok and k == 0 and "PANNE" not in t and "Aucune panne" in t and "Essais voisins : 21 réglages" in t \
        and len(m.lire_le_carnet(clone)[0]) == 3


def deja_jouee(code):
    """Une règle voisine déjà au carnet est montrée et comptée sans être rejouée ; absente du carnet, c'est une panne. (rend: 1 ; sort: non)"""
    m, (c, clone) = charger(code), monde()
    sortie = os.path.join(os.path.dirname(c), "tableau.md")
    appeler(m, c, clone, "--sortie=" + sortie, A)
    k, _e = appeler(m, c, clone, "--sortie=" + sortie, "--deja-jouees=%s,JAMAIS-VUE" % A, D)
    t = open(sortie, encoding="utf-8").read()
    return k == 1 and "| %s | 777 |" % A in t and "| %s | 777 |" % D in t and "absente du carnet" in t and "Essais voisins : 14 réglages" in t


def etat(statut, ident, message="dit"):
    """Fabrique un dossier où le lanceur a écrit cet état pour la stratégie A ; rend la racine. (rend: 1 ; sort: non)"""
    r = tempfile.mkdtemp()
    ch = LANCEUR.V.dossier(r, A, "E01")
    os.makedirs(ch)
    with open(os.path.join(ch, LANCEUR.ETAT), "w", encoding="utf-8") as fh:
        json.dump({"statut": statut, "message": message, "carnet": {"id_lancement": ident}}, fh)
    return r


def ligne(ident, resultat=C.CARNET_VERSIONS_JOUEES, strategie=A, reglages="r1", versions="1"):
    """Fabrique une ligne de l'index. (rend: 1 ; sort: non)"""
    return dict.fromkeys(C.CARNET_DES_RESULTATS, "") | {"id_lancement": ident, "resultat": resultat, "strategie": strategie,
                                                        "empreinte_des_reglages": reglages, "versions": versions, "retenues_par_le_tri": "0"}


def verdict(code, attendu, racine, index, fiches=("L1",), empechement=""):
    """Vrai si `constater` rend l'état attendu. (rend: 1 ; sort: non)"""
    m = charger(code)
    return m.constater(racine, A, "E01", index, dict.fromkeys(fiches, []), empechement)[0] == getattr(m, attendu)


def faux_lanceur(code, corps, delai=30):
    """Appelle `lancer` avec un lanceur fabriqué, sur un dossier où l'état d'un appel précédent dit TERMINÉ ; rend (racine, ce qui
    est rendu, secondes). (rend: 3 ; sort: non)"""
    m, r, d = charger(code), etat("TERMINÉ", "L1"), tempfile.mkdtemp()
    with open(os.path.join(d, "LANCER_UNE_STRATEGIE.py"), "w", encoding="utf-8") as fh:
        fh.write(corps)
    m.ICI, m.DELAI_D_UNE_REGLE, t = d, delai, time.monotonic()
    return r, m.lancer(r, "carnet", A, "E01"), time.monotonic() - t


def mort_sans_ecrire(code):
    """Le lanceur meurt avant d'écrire : l'état d'hier ne passe pas pour celui d'aujourd'hui. (rend: 1 ; sort: non)"""
    r, dit, _t = faux_lanceur(code, "import sys; sys.exit(3)")
    return "sans écrire son état (code 3)" in dit and verdict(code, "A_REGARDER", r, [ligne("L1")], empechement=dit)


def trop_long(code):
    """Un lanceur qui ne finit pas est tué avec ses enfants. (rend: 1 ; sort: non)"""
    r, dit, t = faux_lanceur(code, "import subprocess, sys, time\nsubprocess.Popen([sys.executable, '-c', 'import time, sys; time.sleep(4); "
                             "open(sys.argv[1] + \"/VIVANT\", \"w\")', sys.argv[1]])\ntime.sleep(20)", delai=1)
    time.sleep(4)
    return "arrêtée" in dit and t < 10 and not os.path.exists(os.path.join(r, "VIVANT"))


def le_compte(code):
    """Un rejeu compte une fois ; un témoin, un abandon et une règle étrangère, zéro : 3 150 + 1. (rend: 1 ; sort: non)"""
    index = [ligne("L1", versions="3150"), ligne("L2", versions="3150"), ligne("L3", reglages="r2"),
             ligne("L4", C.CARNET_TEMOIN, reglages="r3"), ligne("L5", C.CARNET_ABANDONNE, reglages="r4", versions="99"),
             ligne("L6", strategie="ETRANGERE", reglages="r5", versions="7")]
    return charger(code).essais_voisins(index, {A}) == 3151


VIDE = C.RESULTAT_AUCUNE_OPERATION
CAS = {
    "au_milieu": au_milieu,
    "deja_jouee": deja_jouee,
    "faite": lambda c: verdict(c, "FAITE", etat("TERMINÉ", "L1"), [ligne("L1")]),
    "aucun_achat_est_un_resultat": lambda c: verdict(c, "FAITE", etat("ÉCHEC", "L1"), [ligne("L1", VIDE)]),
    "fiche_absente": lambda c: verdict(c, "A_REGARDER", etat("TERMINÉ", "L1"), [ligne("L1")], fiches=()),
    "juge_en_panne": lambda c: verdict(c, "A_REGARDER", etat("ÉCHEC", "L1"), [ligne("L1")]),
    "pas_au_carnet": lambda c: verdict(c, "PANNE", etat("TERMINÉ", "L1"), []),
    "ligne_d_une_autre": lambda c: verdict(c, "PANNE", etat("TERMINÉ", "L1"), [ligne("L1", strategie="AUTRE")]),
    "temoin_n_est_pas_un_resultat": lambda c: verdict(c, "PANNE", etat("TERMINÉ", "L1"), [ligne("L1", C.CARNET_TEMOIN)]),
    "sans_etat": lambda c: verdict(c, "PANNE", tempfile.mkdtemp(), [ligne("L1")]),
    "mort_sans_ecrire": mort_sans_ecrire,
    "trop_long": trop_long,
    "le_compte": le_compte,
}
# (texte retiré, son remplaçant, l'épreuve qui doit rougir)
SABOTAGES = [
    ("        empechements[sid] = lancer(racine, clone, sid, essai)\n",
     "        empechements[sid] = lancer(racine, clone, sid, essai)\n        if '\"ATTEND JEAN-LUC\"' in open(os.path.join(L.V.dossier(racine, sid, essai), L.ETAT)).read():\n            break\n", "au_milieu"),
    ("faits.append((s, PANNE, None,", "faits and (s, PANNE, None,", "deja_jouee"),
    ('(vide or etat.get("statut") == "TERMINÉ")', "False", "faite"),
    ("(vide or etat", "(etat", "aucun_achat_est_un_resultat"),
    ("not empechement and ident in fiches and", "not empechement and", "fiche_absente"),
    ('(vide or etat.get("statut") == "TERMINÉ")', "True", "juge_en_panne"),
    ("    if ligne is None:\n        return PANNE", "    if ligne is None:\n        return FAITE", "pas_au_carnet"),
    (' and l["strategie"] == sid and', " and", "ligne_d_une_autre"),
    ('l["resultat"] in (C.CARNET_VERSIONS_JOUEES, C.RESULTAT_AUCUNE_OPERATION)), None)', "True), None)", "temoin_n_est_pas_un_resultat"),
    ("        return PANNE, None, empechement or", "        return FAITE, None, empechement or", "sans_etat"),
    ('return "" if ecrit_le() != avant else', 'return "" if True else', "mort_sans_ecrire"),
    ("if not empechement and ident", "if ident", "mort_sans_ecrire"),
    ("os.killpg(p.pid, signal.SIGKILL)", "p.kill()", "trop_long"),
    ("p.wait(DELAI_D_UNE_REGLE)", "p.wait(12)", "trop_long"),
    ('(l["strategie"], l["empreinte_des_reglages"]):', '(l["strategie"], l["id_lancement"]):', "le_compte"),
    (' and l["resultat"] == C.CARNET_VERSIONS_JOUEES}', "}", "le_compte"),
]


def eprouver(code, nom):
    """Rend « » si l'épreuve passe, sinon ce qui ne va pas ; ses dossiers sont effacés. (rend: 1 ; sort: non)"""
    garde = tempfile.tempdir
    tempfile.tempdir = tempfile.mkdtemp(prefix="epreuves_liste_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    try:
        return "" if CAS[nom](code) else "rendu inattendu"
    except Exception as e:  # noqa: BLE001 — une épreuve qui plante est une épreuve rouge
        return "%s : %s" % (type(e).__name__, e)
    finally:
        shutil.rmtree(tempfile.tempdir, ignore_errors=True)
        tempfile.tempdir = garde


def principal():
    """Joue tout et rend le code de sortie. (rend: 1 ; sort: non)"""
    rates = {n: r for n, r in ((n, eprouver(CODE, n)) for n in CAS) if r}
    print("%d épreuves, %d rouge(s)" % (len(CAS), len(rates)))
    for n, r in rates.items():
        print("❌ %s : %s" % (n, r))
    if "--saboter" in sys.argv and rates:
        print("sabotages NON JOUÉS : une épreuve est déjà rouge")
    elif "--saboter" in sys.argv:
        muets = ["%s (%s)" % (vise, avant) for avant, apres, vise in SABOTAGES
                 if CODE.count(avant) != 1 or not eprouver(CODE.replace(avant, apres), vise)]
        jamais = sorted(set(CAS) - {s[2] for s in SABOTAGES})
        print("%d sabotages, %d muet(s) ; épreuves jamais sabotées : %s" % (len(SABOTAGES), len(muets), jamais or "aucune"))
        for x in muets:
            print("❌ sabotage non vu : " + x)
        rates.update(dict.fromkeys(muets + jamais, "sabotage"))
    return 1 if rates else 0


if __name__ == "__main__":
    sys.exit(principal())
