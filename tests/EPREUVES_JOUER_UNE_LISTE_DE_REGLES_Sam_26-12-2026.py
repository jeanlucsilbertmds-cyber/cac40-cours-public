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
# l'accord hors de GitHub, factice, est posé par l'épreuve du lanceur, importée plus bas (A-1696)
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
    ligne = '"id_version": "factice", "empreinte_des_resultats"'
    assert texte.count(ligne) == 1
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(texte.replace(ligne, '"comptabilite": C.UN_JETON, "operations": "777", ' + ligne))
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
    lue = {l.split(" | ")[0][2:]: l for l in t.split("## Une position à la fois")[1].splitlines() if l.startswith("| FAUX") or l.startswith("| " + A)}
    ok = ok and all(" | -2700 | 4300 | 9800 | 18 | " in lue[x] for x in (A, D))
    vrai = m.K.git                                            # la même lecture, comme si D avait été rangée avant le 27-12-2026
    m.K.git = lambda depot, *a, **o: b"\n".join(l for l in vrai(depot, *a, **o).split(b"\n") if b"FOURCHETTE_%s" % D.encode() not in l) if a[0] == "ls-tree" else vrai(depot, *a, **o)
    try:
        index, fiches = m.lire_le_carnet(clone)
    finally:
        m.K.git = vrai
    t = m.tableau([(l["strategie"], m.FAITE, l, "") for l in index], index, fiches)
    ok = ok and "| ancienne fiche | ancienne fiche | ancienne fiche | ancienne fiche |" in next(l for l in t.split("## Une position à la fois")[1].splitlines() if l.startswith("| " + D)) \
        and " | -2700 | 4300 | 9800 | 18 | " in t
    v = os.path.join(c, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_E01.csv" % B)
    texte = open(v, encoding="utf-8").read()
    with open(v, "w", encoding="utf-8") as fh:
        fh.write(texte.replace("à valider", "Jean-Luc le 25-11-2026").replace("%s,E01,sl,x,2," % B, "%s,E01,sl,x,2.5," % B))
    reg = os.path.join(c, C.REGISTRE_DES_STRATEGIES)      # B devient une autre règle qu'A : sinon le carnet la dit déjà jouée
    texte = open(reg, encoding="utf-8").read()
    for f in (reg, os.path.join(clone, C.REGISTRE_DES_STRATEGIES)):
        with open(f, "w", encoding="utf-8") as fh:
            fh.write(texte.replace(B + ",4,2,10,", B + ",6,2,10,"))
    sortie = os.path.join(os.path.dirname(c), "tableau_2.md")
    k, _e = appeler(m, c, clone, "--sortie=" + sortie, A, B, D)
    t = open(sortie, encoding="utf-8").read()
    return ok and k == 0 and "PANNE" not in t and "Aucune panne" in t and "Essais voisins : 21 réglages" in t \
        and len(m.lire_le_carnet(clone)[0]) == 3


def deja_jouee(code):
    """Une règle voisine déjà au carnet est montrée et comptée sans être rejouée ; absente du carnet, c'est une panne. (rend: 1 ; sort: non)"""
    m, (c, clone) = charger(code), monde()
    sortie = os.path.join(os.path.dirname(c), "tableau.md")
    appeler(m, c, clone, "--sortie=" + sortie + ".avant", A)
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


def les_chiffres(code):
    """Chaque case du tableau vient de SA colonne, de SA comptabilité et du rang 1 : une fiche où toutes les cases diffèrent, le rang 2
    écrit avant. Retenue par le tri : oui et non. Réglages essayés : celui de la fiche (2) passe avant celui du carnet (7) ; sans fiche,
    celui du carnet ; un seul réglage dit 1. La fourchette : celle de LA version, sur 5 ans, à la centaine, en une position ; sinon sa raison. (rend: 1 ; sort: non)"""
    m, fiches = charger(code), {}
    for ident, essais, depart in (("L1", 2, 0), ("L2", 1, 5000)):
        fiches[ident] = [dict({c: str(depart + 1000 * n + k) for k, c in enumerate(C.FICHE_COMPLETE)}, comptabilite=compta,
                              rang_du_choix=rang, versions_essayees=str(essais))
                         for n, (compta, rang) in enumerate((q, r) for q in (C.UN_JETON, C.JETONS_ILLIMITES) for r in ("2", "1"))]
    depart = [dict.fromkeys(C.FOURCHETTE_SELON_LE_DEPART, "") | dict(zip(("id_version", "duree_ans", "mauvais_eur", "normal_eur", "bon_eur", "departs_perdants_pct"), x)) for x in (
        ("AUTRE", "5", "", "", "", ""), (fiches["L1"][1]["id_version"], "1", "2", "2", "2", "2"), (fiches["L1"][1]["id_version"], "5", "-31444", "3250", "-49", "34"),
        (fiches["L1"][3]["id_version"], "5", "7", "7", "7", "7"))]
    cases = lambda f: [f[0][c] for _t, c in m.COLONNES_DU_DEPART]
    if cases(m.avec_le_depart([{"id_version": "AUTRE"}], depart)) != ["période trop courte"] * 4 or \
            cases(m.avec_le_depart([{"id_version": "PERDUE"}], depart)) != ["FOURCHETTE ABSENTE"] * 4:
        return False
    fiches["L1"], fiches["L2"] = m.avec_le_depart(fiches["L1"], depart), m.avec_le_depart(fiches["L2"], None)
    faits = [(A, m.FAITE, ligne("L1", versions="7") | {"retenues_par_le_tri": "1"}, ""), (D, m.FAITE, ligne("L2", strategie=D), ""),
             (B, m.A_REGARDER, ligne("L3", strategie=B, versions="3150"), "fiche absente")]
    if cases(m.avec_le_depart([{"id_version": "AUTRE", "operations": "0"}], depart)) != ["aucun achat"] * 4:
        return False
    # achat à prix fixé : la raison dans la case « Achats », « non mesuré » pour les trois cas, aucun chiffre (A-1666, 27-12-2026)
    non = C.NON_MESURE_A_PRIX_FIXE
    fixe = m.avec_le_depart([dict.fromkeys(C.FICHE_COMPLETE, "") | {"id_version": "P", "operations": non, "comptabilite": C.UN_JETON, "versions_essayees": "1"}],
                            [dict.fromkeys(C.FOURCHETTE_SELON_LE_DEPART, non) | {"id_version": "P", "duree_ans": "5"}])
    if "| %s | %s | %s1 |" % (A, non, "— | " * 8 + "non mesuré | " * 4) not in m.tableau([(A, m.FAITE, ligne("L1"), "")], [], {"L1": [dict(x, sortie_du_tri=None) for x in fixe]}):
        return False
    with open(os.path.join(RACINE, "tests", "temoins", "SORTIE_DU_TRI_VRAIE_CONNORS-PLUS-BAS-10-LIVRE.txt"), encoding="utf-8") as fh:
        fiches["L2"] = [dict(x, sortie_du_tri=dit) for dit in [fh.read()] for x in fiches["L2"]]
    tete, tous = m.tableau(faits, [], fiches).split("## Tous les signaux joués")
    tous, un = tous.split("## Une position à la fois")
    if "il n'écarte aucune stratégie" not in tete or "Années de réglage seulement" not in tete or "tous les jours possibles essayés" not in un or \
            "cela ne prouve aucun gain" not in un or "Retenue par le tri" in un:
        return False
    hasard = " | non | le contrôle « contre des achats faits d'autres jours » n'a pas pu se mesurer"
    attendues = ("operations", "operations_par_mois", "taux_reussite_pct", "point_mort_constate_pct", "gain_moyen_eur", "gain_net_par_an_eur",
                 "gain_net_par_an_borne_basse_eur", "pire_creux_eur", "jours_de_garde")      # récrites ici, dans l'ordre des titres
    for bloc, n, titre, cas, tri in ((un, 1, " 5 ans, mauvais cas, € par an | 5 ans, cas normal, € par an | 5 ans, bon cas, € par an | 5 ans, départs perdants % |",
                                 ("-31400 | 3200 | 0 | 34 | ", "ancienne fiche | " * 4), ("", "")),
                                (tous, 3, "", ("", ""), (" | oui | raison absente des fichiers du tri", hasard))):
        titres = "| Règle | Achats | Par mois | Réussite % | Il faudrait % | Gain moyen € | Gain par an € | Au pire, par an € | Pire creux € | Jours gardés |" + titre + " Réglages essayés |" + (" Retenue par le tri | Raison du tri |" if n == 3 else "\n")
        for sid, depart, dit, retenue, trois in ((A, 0, "meilleur de 2", tri[0], cas[0]), (D, 5000, "1", tri[1], cas[1])):
            voulue = "| %s | %s | %s%s%s |" % (sid, " | ".join(str(depart + 1000 * n + C.FICHE_COMPLETE.index(c)) for c in attendues), trois, dit, retenue)
            if voulue not in bloc or titres not in bloc:
                return False
        if not any(l.startswith("| %s | " % B) and l.endswith("| meilleur de 3150%s |" % (" | non | raison absente des fichiers du tri" if n == 3 else "")) for l in bloc.splitlines()):
            return False
    return True


def dernier_lancement(code):
    """Une règle « déjà jouée » montre son DERNIER résultat : ni le plus ancien, ni un témoin plus récent, comme CONNORS-RSI2-LIVRE en a
    un au vrai carnet. (rend: 1 ; sort: non)"""
    m, d = charger(code), tempfile.mkdtemp()
    index = [ligne("ANCIEN") | {"joue_le": "2026-12-23 10h00m00"}, ligne("DERNIER") | {"joue_le": "2026-12-25 18h56m29"},
             ligne("TEMOIN", C.CARNET_TEMOIN) | {"joue_le": "2026-12-25 19h01m14"}]
    fiches = {i: [dict.fromkeys(C.FICHE_COMPLETE, "") | {"comptabilite": C.UN_JETON, "operations": n}] for i, n in (("ANCIEN", "111"), ("DERNIER", "222"))}
    m.lancer, m.lire_le_carnet = lambda *a: "", lambda clone: (index, fiches)
    t = appeler(m, d, d, "--sortie=" + os.path.join(d, "t.md"), "--deja-jouees=" + A, D)[1]
    return "| %s | 222 |" % A in t and "| %s | 111 |" % A not in t


def tableau_deja_la(code):
    """Un tableau existant n'est pas écrasé, un lien mort ou un dossier absent est refusé, et rien n'est lancé ; un tableau apparu
    pendant le jeu n'est pas écrasé non plus. (rend: 1 ; sort: non)"""
    m, d, partis = charger(code), tempfile.mkdtemp(), []
    m.lancer = lambda *a: partis.append(a) or ""
    m.lire_le_carnet = lambda clone: ([], {})
    la = os.path.join(d, "la.md")
    with open(la, "w", encoding="utf-8") as fh:
        fh.write("ancien")
    os.symlink(os.path.join(d, "nulle_part"), os.path.join(d, "mort.md"))
    codes = [appeler(m, d, d, "--sortie=" + s, A)[0] for s in (la, os.path.join(d, "absent", "t.md"), os.path.join(d, "mort.md"))]
    ok = codes == [2, 2, 2] and not partis and open(la, encoding="utf-8").read() == "ancien"
    pendant = os.path.join(d, "pendant.md")
    m.lancer = lambda *a: shutil.copyfile(la, pendant) and ""
    return ok and appeler(m, d, d, "--sortie=" + pendant, A)[0] == 2 and open(pendant, encoding="utf-8").read() == "ancien"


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
    "les_chiffres": les_chiffres,
    "dernier_lancement": dernier_lancement,
    "tableau_deja_la": tableau_deja_la,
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
    ('if x["comptabilite"] == compta] if ligne', 'if x["comptabilite"] == C.UN_JETON] if ligne', "les_chiffres"),
    ('("Gain moyen €", "gain_moyen_eur")', '("Gain moyen €", "gain_net_total_eur")', "les_chiffres"),
    ('if x["rang_du_choix"] == "1"', "if True", "les_chiffres"),
    ('"meilleur de %d" % n if n > 1 else str(n or "—")', "str(n)", "les_chiffres"),
    ('"oui" if gardees else "non"', '"non"', "les_chiffres"),
    ('"oui" if gardees else "non"', '"oui"', "les_chiffres"),
    ('(f or {}).get("sortie_du_tri")', "None", "les_chiffres"),
    ("Années de réglage seulement ; ", "", "les_chiffres"),
    (" : il n'écarte aucune stratégie", "", "les_chiffres"),
    ("tous les jours possibles essayés, ", "", "les_chiffres"),
    ("Ces départs se recouvrent : cela ne prouve aucun gain. ", "", "les_chiffres"),
    ('rien if l.get("operations") == "0"', 'rien if False', "les_chiffres"),
    ('% n if n > 1 else', '% n if n > 2 else', "les_chiffres"),
    ('(f or {}).get("versions_essayees") or (ligne or {}).get("versions")', '(ligne or {}).get("versions")', "les_chiffres"),
    ('(f or {}).get("versions_essayees") or (ligne or {}).get("versions")', '(f or {}).get("versions_essayees")', "les_chiffres"),
    ('max(l, key=lambda x: x["joue_le"])', 'min(l, key=lambda x: x["joue_le"])', "dernier_lancement"),
    ('if x["strategie"] == s and x["resultat"] in (C.CARNET_VERSIONS_JOUEES, C.RESULTAT_AUCUNE_OPERATION)]', 'if x["strategie"] == s]', "dernier_lancement"),
    ('os.path.lexists(options["sortie"])', 'os.path.exists(options["sortie"])', "tableau_deja_la"),
    ('open(options["sortie"], "x"', 'open(options["sortie"], "w"', "tableau_deja_la"),
    ('if os.path.lexists(options["sortie"]) or not', "if not", "tableau_deja_la"),
    ('if os.path.lexists(options["sortie"]) or not os.path.isdir(os.path.dirname(os.path.abspath(options["sortie"]))):', 'if os.path.lexists(options["sortie"]):', "tableau_deja_la"),
    ("p.wait(DELAI_D_UNE_REGLE)", "p.wait(12)", "trop_long"),
    # la fourchette selon le jour de départ (A-1669, 27-12-2026)
    (" if depart in presents else None)]", ")]", "au_milieu"),
    ("lire(depart, C.FOURCHETTE_SELON_LE_DEPART) if depart in presents else None", "None", "au_milieu"),
    ('if l["duree_ans"] == DUREE_DU_DEPART}', "}", "au_milieu"),
    ('("mauvais cas, € par an", "mauvais_eur")', '("mauvais cas, € par an", "bon_eur")', "les_chiffres"),
    ('C.JETONS_ILLIMITES, COLONNES,', 'C.JETONS_ILLIMITES, COLONNES + COLONNES_DU_DEPART,', "les_chiffres"),
    ('par_version.get(l["id_version"], sans)', "next(iter(par_version.values()), sans)", "les_chiffres"),
    ('"période trop courte" if x == "" else', '"—" if x == "" else', "les_chiffres"),
    (' else "non mesuré" if x == C.NON_MESURE_A_PRIX_FIXE', "", "les_chiffres"),
    ('"FOURCHETTE ABSENTE")', '"ancienne fiche")', "les_chiffres"),
    ('-2 if c.endswith("_eur") else 0', "0", "les_chiffres"),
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
