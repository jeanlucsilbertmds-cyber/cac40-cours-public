#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_JUGE_SANS_STOP_ET_SANS_DELAI — Mer 02-12-2026 (Paris), lot A645. Simulation uniquement — aucun ordre réel.

LE SENS EN TÊTE. Décision de Jean-Luc du 02-12-2026 à 13h20 : « sans stop » et « horizon aucune » sont des réglages
VOULUS ; le circuit doit les TRAITER, pas les refuser. Jusqu'à ce lot, `JUGE_DES_STRATEGIES.juger` levait
« NON JUGEABLE » pour l'un et l'autre, et l'épreuve E1 (défaut E1-D6) voyait le juge sortir en 1. Ce fichier prouve
que le juge JUGE désormais ces deux versions, selon des règles déjà décidées :
  · SANS STOP — A-541 ④ (19-10-2026) : le point mort suppose qu'une perte s'arrête au stop ; il n'est pas défini ; le
    juge le DIT, n'APPELLE PAS son calcul et ne rend AUCUN verdict face à lui (coupure 70/30, fenêtres) ; le stop ne
    bouge pas au voisinage (un réglage absent du centre ne bouge pas, `COMMUN.grille_du_voisinage` ⑨ ①).
  · SANS DÉLAI — A-1106 (27-11-2026, application d'A-305 ②) : la coupure PURGE ; ce lot applique la même règle à
    chaque fenêtre glissante, par la fonction unique `MODULE_JUGEMENT.purgee_sans_delai` (R-708) : aucune opération
    comptée dans une partie n'est vendue à la première séance de sa bande ou après.
  · LES POSITIONS NON TERMINÉES — A-1154 (Jean-Luc, 02-12-2026 à 16h04, « 1 », qui remplace A-1108) : COMPTÉES au
    dernier cours dans toutes les mesures, avec la marque « non terminée », affichées à part.
  · RIEN NE CHANGE POUR UNE VERSION À DURÉE ET STOP CHIFFRÉS : la sortie de `juger` est identique, au caractère près,
    à celle du juge d'avant ce lot (copie gardée dans l'épreuve même, sous `--avant`).

CE QUI EST ÉPROUVÉ (stratégies FICTIVES — un achat toutes les 40 séances — sur les VRAIES séries du témoin du golden,
2024-01-02 → 2026-07-10, R-732 ; aucune stratégie réelle, aucune année 2000-2023) :
  J1 sans stop, durée 20 : `juger` rend la main ; « POINT MORT NON DEFINI » ; `point_mort_des_operations` jamais
     appelé ; coupure et fenêtres « verdict NON RENDU » ; voisinage « ne bouge pas sl ».
  J2 durée « aucune », stop −3 % : `juger` rend la main ; un point mort chiffré ; la coupure dit ses purgées.
  J3 LE CAS A645-1 de la relecture de Cowork (02-12-2026) : +4 % / sans stop / « aucune ». Des positions restent
     ouvertes en perte ; elles sont COMPTÉES (A-1154) : « NON TERMINEES » affiché, la ligne « OBSERVATIONS » compte
     TOUTES les opérations, la réussite est sous 100 % et le pire creux est négatif (avant A-1154 : 100 % et 0 €).
  J4 fenêtres « aucune », cas écrit à la main (30 séances, 1 fenêtre, bande de 5) : l'opération vendue AVANT la bande
     compte, celle vendue LE JOUR où la bande commence est purgée, celle vendue après aussi, la non terminée aussi :
     n = 1, n_purgees = 3.
  J5 PROPRIÉTÉ sur les vraies opérations de J2 : dans chaque fenêtre, le nombre compté = les opérations signalées dans
     la fenêtre avant sa bande ET vendues avant le début de sa bande (oracle recalculé ici, indépendamment).
  J6 NON-RÉGRESSION : une version chiffrée (+4 % / −2,5 % / 20) jugée par le juge d'avant et par le nouveau : sortie
     identique.
SABOTAGES (chacun doit faire rougir au moins une épreuve) : R1 le refus « sans stop » remis · R2 le point mort appelé
sans stop · R3 le refus « aucune » remis · R4 la purge des fenêtres retirée · R5 la purge laisse passer la vente du
jour de la bande · R6 les non terminées gardées dans les mesures · R7 le verdict face au point mort rendu sans stop
(fenêtres) · R8 le stop bouge au voisinage · R6 (refait le 02-12-2026) l'exclusion d'A-1108 remise dans la
règle unique `mettre_a_part_les_non_terminees`.

① RÔLE — Prouver que le juge traite « sans stop » et « aucune ». ② CONTEXTE D'APPEL — À la main ; GitHub (épreuves
longues) ; la certification. ③ ENTRÉE — la racine du dépôt, puis « --saboter » ou un nom de sabotage. ④ CONDITIONS
D'ENTRÉE — le témoin du golden sous temoins/, `donnees/combinatoires/VOISINAGE_DU_JUGE.csv`, le module de statistiques.
⑤ SORTIE — le code de sortie ; une ligne par sabotage et par épreuve rouge. [rend: 1] ⑥ TRAITEMENT — pour Z0 puis
chaque sabotage : copier `programmes/`, saboter, jouer J1-J6 dans un sous-processus de la copie (le juge d'avant ce
lot est lu par `git show` du commit de base). ⑦ UNITÉ — seuils en pourcents écrits sur la fiche ; euros ; séances.
⑧ POURQUOI — voir le sens en tête. ⑨ CE QUI CLOCHE — J6 compare au juge du commit `BASE` (origin/main au départ du
lot) : quand ce commit n'est pas dans le clone, J6 rougit avec la raison (jamais vert par défaut). Le voisinage et
l'étalon de hasard tournent en vrai (26 voisins, 2 × 120 tirages) : l'épreuve dure plusieurs minutes.
⑩ EFFET — dossiers temporaires sous /tmp, effacés. ⑪ TERMINAISON — chaque sous-processus est borné à 1500 s.
[sort: oui — code]
"""
import os, shutil, subprocess, sys, tempfile, json

_args = [a for a in sys.argv[1:] if not a.startswith("--")]
DEPOT = os.path.abspath(_args[0] if _args else ".")
BASE = "76a015228"   # origin/main au départ du lot A645 (02-12-2026) : le juge d'avant, pour J6
JU, MJ = "programmes/JUGE_DES_STRATEGIES.py", "programmes/MODULE_JUGEMENT.py"

SABOTAGES = {   # R2 et R7 recalés le 25-12-2026 (A-645, la vente sur signal) : mêmes intentions, lignes visées réécrites
    "Z0": [],
    "R1_refus_sans_stop_remis": [(JU, '    sans_stop = sl is STOP_AUCUN\n',
                                  '    sans_stop = sl is STOP_AUCUN\n    if sans_stop:\n        raise ValueError(MOTIF_SANS_STOP_NON_JUGEABLE)\n')],
    "R2_point_mort_appele_sans_stop": [(JU, '    pm = None if sans_stop or sur_signal else J.point_mort_des_operations(tp, sl, ops, mod_pos, bareme)',
                                        '    pm = J.point_mort_des_operations(tp, sl, ops, mod_pos, bareme)')],
    "R3_refus_aucune_remis": [(JU, '    _h_emb = h\n', '    if h is HORIZON_AUCUNE:\n        raise ValueError("NON JUGEABLE — horizon")\n    _h_emb = h\n')],
    "R4_purge_des_fenetres_retiree": [(MJ, '            _p = [o for o in dedans if purgee_sans_delai(o, _debut_bande)]',
                                       '            _p = []')],
    "R5_vente_du_jour_de_la_bande_gardee": [(MJ, '    return not o.get("date_sortie") or not o["date_sortie"] < debut_bande',
                                             '    return not o.get("date_sortie") or not o["date_sortie"] <= debut_bande')],
    "R6_exclusion_d_A1108_remise": [(MJ, '    return toutes, {', '    return [o for o in toutes if not est_non_terminee(o)], {')],
    "R7_verdict_des_fenetres_sans_point_mort": [(JU, '            if pm is None:\n                print("      verdict            NON RENDU — point mort non defini (%s)" % (\n                    "stop « sans stop », A-541 ④" if sans_stop else "vente sur signal, A-645"))\n            elif fg.get("toutes_tiennent") is not None:',
                                                 '            if fg.get("toutes_tiennent") is not None or pm is None:')],
    "R8_le_stop_bouge_au_voisinage": [(JU, '            if not sans_stop:\n                _centre["sl"] = round(sl * 100, 4)',
                                       '            _centre["sl"] = round(sl * 100, 4) if not sans_stop else 2.5')],
}

CODE = r'''
import sys, os, glob, io, contextlib, json, importlib.util
sys.path.insert(0, "programmes")
import JUGE_DES_STRATEGIES as B, MODULE_JUGEMENT as J, MODULE_POSITIONS as P, COMMUN
sp = importlib.util.spec_from_file_location("st", sorted(glob.glob("programmes/MODULE_STATISTIQUES_*.py"))[-1])
S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
res = {}
def note(nom, ok, det):
    res[nom] = [bool(ok), str(det)[:400]]
def essai(nom, f):
    try:
        f()
    except BaseException as e:
        note(nom, False, "leve %s : %s" % (type(e).__name__, e))
cours = B.charger_cours(glob.glob("temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN*.csv")[0])
mnemo = B.table_mnemoniques(glob.glob("donnees/REFERENTIEL_VALEURS_*.csv")[0])
VAL = {"ENGIE": cours["ENGIE"], "VINCI": cours["VINCI"], "AIRBUS": cours["AIRBUS"]}
SIG = B.SignalNomme(lambda x: [{"i": k} for k in range(0, len(x) - 1, 40)], {}, "epreuve A645 : un achat toutes les 40 seances")
SEANCES = {x["date"] for s in VAL.values() for x in s}
def fiche(tp, sl, h):
    return {"id": "A645-ESSAI", "tp": tp, "sl": sl, "horizon": h, "univers": "ENGI,DG,AIR", "entree": "DÉFAUT",
            "donnees_demandees": "cours", "periode": ""}
APPELS = []
_pm = J.point_mort_des_operations
def _espion(*a, **k):
    APPELS.append(a[1])
    return _pm(*a, **k)
J.point_mort_des_operations = _espion
def juger(f):
    ops, _ = B.jouer(f, VAL, mnemo, SIG, P)
    t = io.StringIO()
    with contextlib.redirect_stdout(t):
        B.juger(f, ops, VAL, SEANCES, J, S, P, mnemo, None, (SIG,), None, None, racine=".")
    return ops, t.getvalue()

def j1():
    del APPELS[:]
    ops, s = juger(fiche("+4%", "sans stop", "20"))
    o = {"point mort dit non defini": "POINT MORT           NON DEFINI" in s,
         "calcul jamais appele": APPELS == [],
         "coupure : verdict non rendu": s.count("verdict            NON RENDU") == 2,
         "aucun chiffre de point mort": "point mort de" not in s and "point mort moyen" not in s,
         "voisinage : sl ne bouge pas": "ne bouge pas       sl : stop" in s,
         "voisinage mesure": "VOISINAGE            EN" not in s and "VOISINAGE" in s,
         "coupure mesuree": "COUPURE 70/30        frontiere" in s, "fenetres mesurees": "TROIS FENETRES       embargo" in s,
         "aucune SL": not any(x["motif"].startswith("SL") for x in ops)}
    note("J1 sans stop : juge, point mort NON DEFINI et non calcule, aucun verdict face a lui, sl immobile au voisinage",
         all(o.values()), {k: v for k, v in o.items() if not v} or len(ops))
essai("J1", j1)

def j2():
    ops, s = juger(fiche("+4%", "-3%", "aucune"))
    o = {"point mort chiffre": "POINT MORT           " in s and "NON DEFINI" not in s,
         "coupure mesuree avec purge dite": "purgee(s) des 70 %" in s,
         "fenetres mesurees avec purge dite": "TROIS FENETRES       embargo 21 seances" in s and "purgee(s) : non refermees" in s,
         "aucune HORIZON": not any(x["motif"] == "HORIZON" for x in ops)}
    note("J2 duree aucune : juge, coupure et fenetres purgees (A-1106), point mort chiffre", all(o.values()),
         {k: v for k, v in o.items() if not v} or len(ops))
essai("J2", j2)

def j3():
    import re
    ops, s = juger(fiche("+4%", "sans stop", "aucune"))
    ouvertes = [x for x in ops if COMMUN.MOTIF_FIN_DES_DONNEES == x["motif"]]
    lig = [l for l in s.splitlines() if l.startswith("    OBSERVATIONS")]
    pm = re.search(r"reussite ([0-9.]+) %", s)
    cr = re.search(r"PIRE CREUX +([+-][0-9 ]+) EUR", s)
    creux = float(cr.group(1).replace(" ", "")) if cr else None
    o = {"des non terminees en perte": any(x["net"] < 0 for x in ouvertes),
         "affichees": ("NON TERMINEES        %d position(s)" % len(ouvertes)) in s,
         "observations sur TOUTES les operations": bool(lig) and lig[0].split()[1] == str(len(ops)),
         "reussite sous 100 %": bool(pm) and float(pm.group(1)) < 100.0,
         "creux negatif": creux is not None and creux < 0}
    note("J3 cas A645-1 (+4 % / sans stop / aucune) : non terminees comptees au dernier cours (A-1154), reussite < 100 %, creux < 0",
         all(o.values()), ({k: v for k, v in o.items() if not v}, len(ouvertes), len(ops), lig[:1], pm and pm.group(1), creux))
essai("J3", j3)

def j4():
    cal = ["2026-01-%02d" % d for d in range(1, 31)]
    op = lambda sig, sor, m="TP": {"date_signal": sig, "date_entree": sig, "date_sortie": sor, "motif": m, "net": 10.0}
    # une fenetre de 30 seances, bande de 5 : la bande commence a la seance de rang 25, le 2026-01-26
    ops = [op("2026-01-02", "2026-01-25"), op("2026-01-03", "2026-01-26"), op("2026-01-04", "2026-01-29"),
           op("2026-01-05", "2026-01-30", COMMUN.MOTIF_FIN_DES_DONNEES)]
    f = J.fenetres_glissantes(ops, cal, n=1, embargo=5, horizon=COMMUN.HORIZON_AUCUNE)
    o = (f["fenetres"][0]["n"], f.get("n_purgees"))
    note("J4 fenetre aucune ecrite a la main : vendue avant la bande comptee, le jour de la bande et apres purgees", o == (1, 3), o)
essai("J4", j4)

def j5():
    ops, _ = B.jouer(fiche("+4%", "-3%", "aucune"), VAL, mnemo, SIG, P)
    cal = sorted(SEANCES)
    f = J.fenetres_glissantes(ops, cal, n=3, horizon=COMMUN.HORIZON_AUCUNE)
    taille, e, attendu = len(cal) // 3, f["embargo_seances"], []
    rang = {d: i for i, d in enumerate(cal)}
    for k in range(3):
        a, z = k * taille, ((k + 1) * taille if k < 2 else len(cal))
        attendu.append(sum(1 for x in ops if a <= rang[x["date_signal"]] < z - e and x["date_sortie"] < cal[z - e]))
    trouve = [w["n"] for w in f["fenetres"]]
    note("J5 propriete sur les vraies operations : chaque fenetre ne compte que les ventes avant sa bande",
         trouve == attendu and f.get("n_purgees", 0) > 0, (trouve, attendu, f.get("n_purgees")))
essai("J5", j5)

def j6():
    avant = os.environ.get("A645_AVANT")
    if not avant or not os.path.isdir(avant):
        note("J6 non-regression : le juge d'avant est introuvable", False, avant)
        return
    f = fiche("+4%", "-2.5%", "20")
    # LOT D (03-12-2026) : le juge applique désormais R-113 (A-656, changement DÉLIBÉRÉ de définition) ; le juge d'avant
    # ne la connaît pas. La non-régression du lot A645 se juge donc SANS dividendes des deux côtés : le nouveau juge
    # joue ici avec une lecture des dividendes qui ne rend rien ; ce que R-113 change est éprouvé par
    # tests/EPREUVES_DU_LOT_D_Jeu_03-12-2026.py.
    _vrai_div = P.dividendes_de_la_position
    P.dividendes_de_la_position = lambda v, d: {"detachements": [], "inconnus": [], "couverte_jusqu_au": "9999-12-31"}
    try:
        _, s = juger(f)
    finally:
        P.dividendes_de_la_position = _vrai_div
    sys.path.insert(0, avant)
    for m in ("JUGE_DES_STRATEGIES", "MODULE_JUGEMENT"):
        sys.modules.pop(m, None)
    import JUGE_DES_STRATEGIES as B0, MODULE_JUGEMENT as J0
    sys.path.pop(0)
    ops0, _ = B0.jouer(f, VAL, mnemo, B0.SignalNomme(SIG.fonction, {}, SIG.declaration), P)
    t = io.StringIO()
    with contextlib.redirect_stdout(t):
        B0.juger(f, ops0, VAL, SEANCES, J0, S, P, mnemo, None, (B0.SignalNomme(SIG.fonction, {}, SIG.declaration),),
                 None, None, racine=".")
    s0 = t.getvalue()
    diff = [(a, b) for a, b in zip(s0.splitlines(), s.splitlines()) if a != b]
    note("J6 non-regression : version chiffree, sortie de juger identique au juge d'avant", s0 == s and "POINT MORT" in s,
         diff[:2] or (len(s0), len(s)))
essai("J6", j6)
print("RESULTATS " + json.dumps(res, ensure_ascii=False))
'''


def epreuves(sab, avant):
    """Joue J1-J6 sur une copie sabotée. ① RÔLE — une copie par sabotage. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — le
    nom du sabotage, le dossier du juge d'avant. ④ CONDITIONS D'ENTRÉE — chaque cible présente UNE fois. ⑤ SORTIE —
    le dictionnaire des résultats. [rend: 1] ⑥ TRAITEMENT — copier, saboter, lancer CODE. ⑦ UNITÉ — —. ⑧ POURQUOI —
    une cible introuvable ne sabote rien : elle lève LookupError. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — un dossier
    temporaire, effacé. ⑪ TERMINAISON — sous-processus borné à 1500 s. [sort: non]"""
    d = tempfile.mkdtemp(prefix="a645_%s_" % sab)
    try:
        shutil.copytree(os.path.join(DEPOT, "programmes"), os.path.join(d, "programmes"))
        for x in ("donnees", "temoins"):
            os.symlink(os.path.join(DEPOT, x), os.path.join(d, x))
        for f, a, b in SABOTAGES[sab]:
            p = os.path.join(d, f)
            t = open(p, encoding="utf-8").read()
            if t.count(a) != 1:
                raise LookupError("sabotage %s : cible trouvee %d fois dans %s" % (sab, t.count(a), f))
            open(p, "w", encoding="utf-8").write(t.replace(a, b))
        r = subprocess.run([sys.executable, "-B", "-c", CODE], cwd=d, capture_output=True, text=True, timeout=1500,
                           env=dict(os.environ, A645_AVANT=avant or ""))
        lignes = [l for l in r.stdout.splitlines() if l.startswith("RESULTATS ")]
        if not lignes:
            return {"PLANTAGE": [False, (r.stderr or r.stdout)[-400:]]}
        return json.loads(lignes[-1][len("RESULTATS "):])
    finally:
        shutil.rmtree(d, ignore_errors=True)


def juge_d_avant():
    """Extrait du commit BASE le juge et le module de jugement d'avant ce lot. ① RÔLE — l'étalon de J6. ② CONTEXTE
    D'APPEL — `main`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — BASE présent dans le clone. ⑤ SORTIE — le dossier, ou
    None. [rend: 1] ⑥ TRAITEMENT — copier programmes/, y écrire les deux fichiers de BASE. ⑦ UNITÉ — —. ⑧ POURQUOI —
    la non-régression se mesure contre le code d'avant, jamais contre un chiffre recopié (R-728). ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — un dossier temporaire, effacé par `main`. ⑪ TERMINAISON — git borné à 60 s. [sort: non]"""
    d = tempfile.mkdtemp(prefix="a645_avant_")
    shutil.copytree(os.path.join(DEPOT, "programmes"), os.path.join(d, "p"))
    for f in (JU, MJ):
        r = subprocess.run(["git", "-C", DEPOT, "show", "%s:%s" % (BASE, f)], capture_output=True, timeout=60)
        if r.returncode:
            shutil.rmtree(d, ignore_errors=True)
            return None
        open(os.path.join(d, "p", os.path.basename(f)), "wb").write(r.stdout)
    return d


def main():
    """① RÔLE — Z0 puis les sabotages. ② CONTEXTE D'APPEL — ligne de commande. ③ ENTRÉE — argv. ④ CONDITIONS
    D'ENTRÉE — —. ⑤ SORTIE — le code : 0 si Z0 est vert et chaque sabotage joué mord ; 1 sinon ; 2 si une cible de
    sabotage est introuvable ou le nom inconnu (R-734). [rend: 1] ⑥ TRAITEMENT — jouer, compter. ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche. ⑪ TERMINAISON — rend le code. [sort: non]"""
    choix = list(SABOTAGES) if "--saboter" in sys.argv else (["Z0"] + _args[1:2] if len(_args) > 1 else ["Z0"])
    if any(c not in SABOTAGES for c in choix):
        print("ARRET : sabotage inconnu %s" % [c for c in choix if c not in SABOTAGES])
        return 2
    avant = juge_d_avant()
    code = 0
    try:
        for sab in choix:
            try:
                res = epreuves(sab, avant and os.path.join(avant, "p"))
            except LookupError as e:
                print("ARRET : %s" % e)
                return 2
            rouges = [k for k, v in res.items() if not v[0]]
            print("== %s : %d vertes, %d rouges" % (sab, len(res) - len(rouges), len(rouges)))
            for k in rouges:
                print("     ROUGE %s · %s" % (k, res[k][1]))
            if (sab == "Z0") == bool(rouges):
                code = 1
                if sab != "Z0":
                    print("     NE MORD PAS")
    finally:
        if avant:
            shutil.rmtree(avant, ignore_errors=True)
    print("CODE %d" % code)
    return code


if __name__ == "__main__":
    sys.exit(main())
