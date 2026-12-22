#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES M1JUGE — trois réparations de CONTRÔLE du juge (lot essai-m1-juge, Jeu 03-12-2026, Paris). Simulation
uniquement : aucune fiche réelle n'est jouée, aucun cours n'est lu.

① RÔLE — Éprouver, avec un cas qui doit passer et un cas qui doit rougir pour chacune : M1P-4 (le juge lit les quatre
  types de marché regroupés, A-1197), M1P-5 (l'empreinte du juge couvre trois programmes, A-1198), JQ-4 (une seule
  frontière 70/30, celle d'A-1155).
② CONTEXTE D'APPEL — À la main : `python3 tests/EPREUVES_M1JUGE_Jeu_03-12-2026.py [RACINE]` ; RACINE par défaut : le
  dépôt qui contient ce fichier. Le script de sabotages le lance sur une copie sabotée.
③ ENTRÉE — argv[1] facultatif : la racine dont on éprouve `programmes/`.
④ CONDITIONS D'ENTRÉE — `programmes/` et `emp.py` sous la racine ; `donnees/DECLARATIONS_DATEES.csv` et
  `donnees/cac40_strategies.csv` pour le cas réel E2 (lus, jamais écrits).
⑤ SORTIE — UN code de sortie : 0 si toutes les épreuves passent, 1 sinon ; une ligne OK/ÉCHEC par épreuve.
⑥ TRAITEMENT — T1-T9 (M1P-4, T8b et T9 ajoutées le 03-12-2026), E1-E2 (M1P-5), F1-F5 (JQ-4), dans cet ordre ; F6
  est portée par la répétition générale (E7, E8).
⑦ UNITÉ — Gains en euros ; dates AAAA-MM-JJ.
⑧ POURQUOI — R-731 : tout contrôle réparé s'éprouve, et chaque épreuve doit pouvoir rougir (R-740 ③).
⑨ CE QUI CLOCHE — ① La lecture du découpage figé est éprouvée SANS la relecture de l'indice (`lire_le_fige` sans
  racine, module remplacé) : la garde « indice inchangé » est celle de l'épreuve des types de marché, pas celle-ci.
  ② `juger_une_fiche` n'est pas joué ici (il exige un dépôt git propre et pousse un regard) : il l'est par la
  répétition générale (E6 à E8).
⑩ EFFET — Écrit dans des dossiers temporaires, supprimés à la fin.
⑪ TERMINAISON — Rend la main en quelques secondes ; aucune boucle non bornée.
"""
import ast
import csv
import hashlib
import json
import os
import shutil
import sys
import tempfile
import types as _types

RACINE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(
    __file__)))
sys.path.insert(0, os.path.join(RACINE, "programmes"))
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import MODULE_JUGEMENT as J  # noqa: E402
import DECLARER_UNE_STRATEGIE as D  # noqa: E402

ECHECS = []
TEMP = []


def ok(nom, cond, detail=""):
    """Note une épreuve. ① RÔLE — une ligne OK/ÉCHEC. ⑤ SORTIE — aucune. ⑩ EFFET — imprime, modifie ECHECS."""
    print(("OK     " if cond else "ÉCHEC  ") + nom + ("" if cond else "  ← %r" % (detail,)))
    if not cond:
        ECHECS.append(nom)


def op(achat, vente, net, valeur="AAA"):
    """Une opération fictive. ⑤ SORTIE — un dictionnaire aux champs lus par le contrôle."""
    return {"date_signal": achat, "date_entree": achat, "date_sortie": vente, "net": float(net), "valeur": valeur}


# ── M1P-4 : LES QUATRE TYPES ─────────────────────────────────────────────────────────────────────────────────
def figé_synthetique(dossier, types_par_date, non_terminees=(), nom="TYPES_FIGES.csv"):
    """Écrit un découpage figé fictif au contrat (CSV + fiche) ; rend (chemin relatif, empreinte).
    Lot V : `non_terminees` = les dates écrites avec phase_terminee = 0 (A-1232)."""
    chemin = os.path.join(dossier, nom)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=C.TYPES_DE_MARCHE)
        w.writeheader()
        for d, t in sorted(types_par_date.items()):
            w.writerow({"date": d, "cloture": "1", "sens": t.split("_")[0], "epoque": "1",
                        "phase_terminee": "0" if d in non_terminees else "1",
                        "volatilite": "0.01", "agitation": t.split("_")[-1], "type": t})
    with open(chemin, "rb") as f:
        emp = hashlib.sha256(f.read()).hexdigest()[:16]
    fiche = {k: "" for k in C.FIGEAGE_DES_TYPES_DE_MARCHE}
    fiche.update(empreinte_sortie=emp, jusqu_au=max(types_par_date))
    with open(chemin + ".fige.json", "w", encoding="utf-8") as f:
        json.dump(fiche, f)
    return os.path.relpath(chemin, dossier), emp


def epreuves_types():
    racine = tempfile.mkdtemp(prefix="m1juge_"); TEMP.append(racine)
    jours = ["2019-01-%02d" % i for i in range(1, 29)]
    quatre = [t for t in C.TYPES_DE_MARCHE_ADMIS if t != "INCONNU"]
    types = {d: quatre[i // 7] for i, d in enumerate(jours)}
    rel, emp = figé_synthetique(racine, types)
    marque = C.MARQUE_DES_TYPES_DE_MARCHE_FIGES
    EXAMEN = "%s..%s" % (jours[0], jours[-1])
    # le module des types, sans relecture de l'indice (⑨ ①)
    vrai = J._module_des_types_de_marche()
    faux = _types.SimpleNamespace(lire_le_fige=lambda chemin, racine=None: vrai.lire_le_fige(chemin),
                                  types_aux_dates=vrai.types_aux_dates,
                                  # réunion 2 : LA seule lecture de `phase_terminee` vit dans le module des types (R-708)
                                  phase_non_terminee=vrai.phase_non_terminee)
    J._module_des_types_de_marche = lambda: faux
    # T1 : l'ancien format chronologique est refusé
    t, m = J.lire_la_case_des_types_de_marche("2019-01-01..2019-01-14 ; 2019-01-15..2019-01-28", racine, jours)
    ok("T1 format v1 (époques chronologiques) refusé, NON JUGEABLE — epoques", t is None and
       m.startswith("NON JUGEABLE — epoques"), m)
    # T2 : lu juste
    case = "%s %s @ %s" % (marque, rel, emp)
    t, m = J.lire_la_case_des_types_de_marche(case, racine, jours)
    ok("T2 case juste : 28 séances typées, quatre types", m == "" and t and len(t) == 28
       and set(t.values()) == set(quatre), m)
    # T3 : empreinte déclarée fausse, CSV changé
    t3, m3 = J.lire_la_case_des_types_de_marche("%s %s @ %s" % (marque, rel, "0" * 16), racine, jours)
    with open(os.path.join(racine, rel), "a", encoding="utf-8") as f:
        f.write("2019-01-29,1,HAUSSE,1,1,0.01,CALME,HAUSSE_CALME\n")
    t3b, m3b = J.lire_la_case_des_types_de_marche(case, racine, jours)
    ok("T3 empreinte autre que celle déclarée → refus ; CSV changé → refus", t3 is None and "changé" in m3
       and t3b is None and "illisible ou changé" in m3b, (m3, m3b))
    # T4 : une perte concentrée dans UN type, gain d'ensemble positif → BLOQUE (le regroupement par type mord)
    ops = []
    for i, d in enumerate(jours[:7] + jours[14:21]):                     # HAUSSE_CALME et BAISSE_CALME : gains
        ops.append(op(d, d, 3000 + 10 * i))
    for i, d in enumerate(jours[21:28]):                                  # BAISSE_AGITEE : pertes nettes
        ops.append(op(d, d, -3000 - 37 * i))   # réunion 3 (A-1241) : pertes à l'échelle des gains (variance regroupée)
    r = J._epoques_calculees(ops, case, types, 0.05, "", "", None, jours, EXAMEN)
    ok("T4 type BAISSE_AGITEE perdant à coup sûr (gain d'ensemble > 0) → BLOQUE", r["etat"] == "BLOQUE"
       and "BAISSE_AGITEE" in r["raison"], (r["etat"], r["raison"]))
    # TV1-TV3 (lot V, A-1232, Jean-Luc 03-12-2026 à 20h15) : les phases NON TERMINÉES aux bouts des données sont EXCLUES
    # du contrôle « aucune époque perdante à coup sûr » et AFFICHÉES à part (trades, gain). Les 7 séances BAISSE_AGITEE
    # (celles des pertes de T4) sont écrites phase_terminee = 0 dans un second découpage figé.
    bout = jours[21:28]
    rel_v, emp_v = figé_synthetique(racine, types, non_terminees=set(bout), nom="TYPES_FIGES_BOUT.csv")
    case_v = "%s %s @ %s" % (marque, rel_v, emp_v)
    nt, m_nt = J.seances_des_phases_non_terminees(case_v, racine, jours)
    rel_t, emp_t = figé_synthetique(racine, types, nom="TYPES_FIGES_TERMINES.csv")   # T3 a changé le premier
    case_t = "%s %s @ %s" % (marque, rel_t, emp_t)
    ok("TV1 lecture : les 7 séances de phase non terminée, et aucune dans le découpage tout terminé",
       m_nt == "" and nt == set(bout) and J.seances_des_phases_non_terminees(case_t, racine, jours) == (set(), ""),
       (nt, m_nt))
    rv = J._epoques_calculees(ops, case_v, types, 0.05, "", "", None, jours, EXAMEN, seances_non_terminees=nt)
    a_part = (rv.get("detail") or {}).get("epoques_non_terminees") or {}
    perte = sum(o["net"] for o in ops if o["date_entree"] in nt)
    ok("TV2 mêmes opérations que T4, pertes dans la phase non terminée : EXCLUES → PASSE, affichées (7 trades, %.0f €)"
       % perte, rv["etat"] == "PASSE" and a_part.get("n_operations") == 7 and abs(a_part.get("gain_eur", 0) - perte) < 1e-9
       and a_part.get("role") == "AFFICHAGE", (rv["etat"], rv["raison"][:120], a_part))
    rv0 = J._epoques_calculees(ops, case_v, types, 0.05, "", "", None, jours, EXAMEN, seances_non_terminees=set())
    ok("TV3 sans séance non terminée : BLOQUE comme T4, affichage à zéro",
       rv0["etat"] == "BLOQUE" and (rv0.get("detail") or {}).get("epoques_non_terminees", {}).get("n_operations") == 0,
       (rv0["etat"], (rv0.get("detail") or {}).get("epoques_non_terminees")))
    # T5 : la grille ne lit plus une case chronologique
    r5 = J._epoques_calculees(ops, "2019-01-01..2019-01-28", types, 0.05, "", "", None, jours, EXAMEN)
    ok("T5 case v1 à la grille → INCONNU « NON JUGEABLE — epoques »", r5["etat"] == "INCONNU"
       and "NON JUGEABLE — epoques" in r5["raison"], r5)
    # T6 : type sans opération → passe, « aucune opération » affiché (A-1113)
    ops6 = [op(d, d, 500 + 3 * i) for i, d in enumerate(jours[:14])]
    r6 = J._epoques_calculees(ops6, case, types, 0.05, "", "", None, jours, EXAMEN)
    notes = {e["type_de_marche"]: e["note"] for e in r6["detail"]["epoques"]}
    ok("T6 deux types sans opération → PASSE, « aucune opération » affiché", r6["etat"] == "PASSE"
       and notes.get("BAISSE_AGITEE") == "aucune opération", (r6["etat"], notes))
    # T7 : achat un jour sans type → INCONNU (jamais rangé d'office)
    types7 = dict(types); types7[jours[3]] = "INCONNU"
    r7 = J._epoques_calculees(ops6, case, types7, 0.05, "", "", None, jours, EXAMEN)
    ok("T7 un achat un jour INCONNU → INCONNU, nommé", r7["etat"] == "INCONNU" and jours[3] in r7["raison"], r7)
    types8 = {d: x for d, x in types.items() if d != jours[5]}
    r8 = J._epoques_calculees(ops6, case, types8, 0.05, "", "", None, jours, EXAMEN)
    ok("T8 une séance d'examen absente du découpage → INCONNU « NON JUGEABLE — epoques »", r8["etat"] == "INCONNU"
       and "NON JUGEABLE — epoques" in r8["raison"], r8)
    # T8b (E4 du superviseur R-759) : un type posé sur une séance HORS des séances d'examen → INCONNU (garde `en_trop`)
    types8b = dict(types); types8b["2019-01-29"] = quatre[0]
    r8b = J._epoques_calculees(ops6, case, types8b, 0.05, "", "", None, jours, EXAMEN)
    ok("T8b un type hors des séances d'examen → INCONNU « NON JUGEABLE — epoques », nommé", r8b["etat"] == "INCONNU"
       and "NON JUGEABLE — epoques" in r8b["raison"] and "2019-01-29" in r8b["raison"], r8b)
    # T9 (E3 du superviseur R-759 ; R-505 v2 ⓔ, A-1107) : chaque type AFFICHE ses séances et ses observations retenues
    lignes9 = {e["type_de_marche"]: e for e in r6["detail"]["epoques"]}
    ok("T9 chaque type affiche n_seances (7) et observations_retenues (gardé par le filtre du contrat)",
       all(lignes9[x].get("n_seances") == 7 for x in quatre)
       and lignes9[quatre[0]].get("observations_retenues", 0) > 0
       and all("observations_retenues" in e for e in lignes9.values()), lignes9)
    J._module_des_types_de_marche = lambda: vrai


# ── M1P-5 : L'EMPREINTE DU JUGE COUVRE TROIS PROGRAMMES ─────────────────────────────────────────────────────
def epreuves_empreinte():
    d = tempfile.mkdtemp(prefix="m1juge_emp_"); TEMP.append(d)
    os.makedirs(os.path.join(d, "programmes"))
    shutil.copy(os.path.join(RACINE, "emp.py"), d)
    for chemin in D.programmes_du_juge(RACINE):     # A-1257 : la fermeture des imports, sans quoi l'empreinte lève
        shutil.copy(os.path.join(RACINE, chemin), os.path.join(d, chemin))
    with open(os.path.join(d, "programmes", "SIG.py"), "w", encoding="utf-8") as f:
        f.write("def signal():\n    return 1\n")
    e0 = D.empreintes_du_code(d, "programmes/SIG.py")[0]
    changes = {}
    for chemin in C.PROGRAMMES_DU_JUGE:
        p = os.path.join(d, chemin)
        avant = open(p, encoding="utf-8").read()
        with open(p, "a", encoding="utf-8") as f:
            f.write("\n# un commentaire seul\n")
        commentaire = D.empreintes_du_code(d, "programmes/SIG.py")[0]
        with open(p, "a", encoding="utf-8") as f:
            f.write("SABOTAGE_DU_CALCUL = 1\n")
        changes[chemin] = (commentaire == e0, D.empreintes_du_code(d, "programmes/SIG.py")[0] != e0)
        with open(p, "w", encoding="utf-8") as f:
            f.write(avant)
    ok("E1 un code changé dans CHACUN des trois programmes change l'empreinte ; un commentaire non",
       len(changes) == 3 and all(a and b for a, b in changes.values()), changes)
    # E2 : la déclaration réelle D1 d'IND-001-RETEST (empreinte écrite le 02-12-2026) ne correspond plus
    with open(os.path.join(RACINE, "donnees", "DECLARATIONS_DATEES.csv"), encoding="utf-8") as f:
        d1 = [r for r in csv.DictReader(f) if r["fiche_id"] == "IND-001-RETEST"]
    with open(os.path.join(RACINE, *C.REGISTRE_DES_STRATEGIES.split("/")), encoding="utf-8") as f:
        fiche = [r for r in csv.DictReader(f) if r["id"] == "IND-001-RETEST"][-1]
    juge = D.empreintes_du_code(RACINE, fiche["module_signal"])[0]
    print("       E2 déclaration D1 : empreinte_code_juge écrite %s ; recalculée (trois programmes) %s"
          % (d1[0]["empreinte_code_juge"] if d1 else None, juge))
    ok("E2 cas réel : la ligne D1 d'IND-001-RETEST porte une autre empreinte → NON JUGEABLE à la lecture (attendu)",
       len(d1) >= 1 and d1[0]["date_declaration"] == "2026-12-02T19:45+01:00" and d1[0]["empreinte_code_juge"] != juge,
       (d1 and d1[0]["empreinte_code_juge"], juge))
    # E2b (réunion 4, D1BIS refaite ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160) : la DERNIÈRE ligne d'IND-001-RETEST, celle
    # qui fera foi au regard, porte l'empreinte du code ACTUEL des trois programmes du juge (A-1198 : entre cette
    # déclaration et le verdict, on ne touche plus au juge ; un juge touché après elle rougit ici)
    print("       E2b dernière déclaration (%s) : empreinte_code_juge écrite %s ; recalculée %s"
          % (d1[-1]["date_declaration"] if d1 else None, d1[-1]["empreinte_code_juge"] if d1 else None, juge))
    ok("E2b cas réel : la dernière déclaration d'IND-001-RETEST porte l'empreinte du juge actuel",
       len(d1) >= 2 and d1[-1]["empreinte_code_juge"] == juge, (d1 and d1[-1]["empreinte_code_juge"], juge))


# ── JQ-4 : UNE SEULE FRONTIÈRE ───────────────────────────────────────────────────────────────────────────────
def epreuves_frontiere():
    dec = C.FRONTIERE_70_30_DECIDEE
    fin = C.FIN_DES_ANNEES_D_EXAMEN_DECIDEE      # lot M1FUS8 (R4-2) : la fin décidée, lue au contrat comme la frontière
    ok("F1 frontière décidée, examen qui y commence et finit à la fin décidée → accepté",
       J.frontiere_refusee(dec, dec, fin) == "")
    m2 = J.frontiere_refusee("2018-10-16", dec, fin)
    ok("F2 frontière d'une séance plus tard → NON JUGEABLE avec le motif", m2.startswith(
        "NON JUGEABLE — frontière 70/30") and "2018-10-16" in m2, m2)
    ok("F3 aucune frontière (None) → refus", J.frontiere_refusee(None, dec, fin) != "")
    ok("F4 examen déclaré qui commence ailleurs → refus",
       "années d'examen" in J.frontiere_refusee(dec, "2019-01-02", fin))
    # F7, F8 (lot M1FUS8, R4-2 du RELU Cowork du 03-12-2026) : la FIN des années d'examen est confrontée à la décision
    # A-1155 (« Examen du 15-10-2018 au 29-12-2023 ») — avant, « 2018-10-15..2020-01-02 » passait
    m7 = J.frontiere_refusee(dec, dec, "2020-01-02")
    ok("F7 examen déclaré qui finit plus tôt (2020-01-02) → NON JUGEABLE, le motif nomme la fin",
       m7.startswith("NON JUGEABLE — frontière 70/30") and "finissent le 2020-01-02" in m7 and fin in m7, m7)
    ok("F8 aucune fin (None) → refus", "finissent le None" in J.frontiere_refusee(dec, dec, None))
    # F5 : la date ne s'écrit qu'à UN endroit du code (constante du contrat) — propriété, pas énumération
    lieux = []
    for nom in sorted(os.listdir(os.path.join(RACINE, "programmes"))):
        if nom.endswith(".py"):
            arbre = ast.parse(open(os.path.join(RACINE, "programmes", nom), encoding="utf-8").read())
            for n in ast.walk(arbre):
                if isinstance(n, ast.Constant) and n.value == dec:
                    lieux.append("%s:%d" % (nom, n.lineno))
    ok("F5 « %s » écrite une seule fois dans le code de programmes/" % dec,
       len(lieux) == 1 and lieux[0].startswith("CONTRATS_DES_FICHIERS.py:"), lieux)
    # F9 (lot M1FUS8) : la fin décidée ne s'écrit, elle aussi, qu'à UN endroit du code (R-708), à côté de la frontière
    lieux_f = []
    for nom in sorted(os.listdir(os.path.join(RACINE, "programmes"))):
        if nom.endswith(".py"):
            arbre = ast.parse(open(os.path.join(RACINE, "programmes", nom), encoding="utf-8").read())
            for n in ast.walk(arbre):
                if isinstance(n, ast.Constant) and n.value == fin:
                    lieux_f.append("%s:%d" % (nom, n.lineno))
    ok("F9 « %s » écrite une seule fois dans le code de programmes/" % fin,
       len(lieux_f) == 1 and lieux_f[0].startswith("CONTRATS_DES_FICHIERS.py:"), lieux_f)
    # F6 (lecture du code) RETIRÉE le 03-12-2026 (E5 du superviseur R-759) : la porte tourne désormais de bout en bout,
    # cas 2, dans tests/REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-2026.py, étapes E7 (frontière autre que
    # celle du dépôt → NON JUGEABLE, aucun regard) et E8 (figé changé après la déclaration → NON JUGEABLE, aucun regard).


if __name__ == "__main__":
    try:
        epreuves_types()
        epreuves_empreinte()
        epreuves_frontiere()
    finally:
        for t in TEMP:
            shutil.rmtree(t, ignore_errors=True)
    print("ÉCHECS : %d" % len(ECHECS))
    sys.exit(1 if ECHECS else 0)
