#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_DEUX_VERROUS_DU_CIRCUIT_Mer_30-12-2026.py — BACKLOG A-1696. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. Une stratégie se teste DANS le circuit. Le 30-12-2026, le Chat en était sorti par deux portes : un tableau de 180
réglages au lieu de la liste commune, et une phrase écrite par lui-même pour calculer hors de GitHub. Cette épreuve prouve que les deux
portes sont fermées, le cas réel compris, et que rien de permis n'est refusé.

USAGE
    python3 -B tests/EPREUVES_DES_DEUX_VERROUS_DU_CIRCUIT_Mer_30-12-2026.py [<racine>] [--sans-sabotages]

① RÔLE — Éprouver PREPARER.valeurs_communes_absentes, ENCHAINER.liste_commune_incomplete, ENCHAINER.accord_hors_github, et leurs appels.
② CONTEXTE D'APPEL — À la main, sur une copie ; la certification.
③ ENTRÉE — la racine d'une copie du dépôt (par défaut, celle de ce fichier).
④ CONDITIONS D'ENTRÉE — Pas de .git : PREPARER y écrit une ligne de mise à part. git installé.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 un cas tombe ou un sabotage est muet · 2 rien n'a pu être éprouvé (R-734).
⑥ TRAITEMENT — les cas ; puis chaque sabotage : une ligne d'un programme changée dans un dossier à part, les cas rejoués, le cas visé
  doit tomber.
⑦ UNITÉ — des cas.
⑧ POURQUOI — R-731, R-732 : le tableau raccourci et la phrase sont les vrais du 30-12-2026, recopiés mot pour mot.
⑨ CE QUI CLOCHE — `faire` de l'enchaîneur est remplacée : on éprouve ce qui est refusé ou laissé passer AVANT elle, rien n'est joué.
⑩ EFFET — Dossiers temporaires, effacés ; une ligne au fichier des mises à part de la copie.
⑪ TERMINAISON — Chaque processus est borné. [sort: oui — code]
"""
import contextlib
import csv
import glob
import io
import os
import shutil
import subprocess
import sys
import tempfile

# LA COPIE DE CERTIFICATION (cause 01 a, superviseur R-759 du 09-12-2026) : cette épreuve ne tourne que sur une copie
# SANS .git ; elle le DÉCLARE ici, et programmes/CERTIFIER_LA_VERSION.py (`copie_declaree`) la joue sur une copie
# sans .git, vérifiée. Sans cette ligne, elle recevait la copie commune et s'arrêtait (« porte .git »).
COPIE_DE_CERTIFICATION = "sans_git"
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
OPTIONS = [a for a in sys.argv[1:] if a.startswith("--")]
RACINE = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("--")), os.path.dirname(ICI)))
PROG = next((a.split("=", 1)[1] for a in OPTIONS if a.startswith("--programmes=")), os.path.join(RACINE, "programmes"))
sys.path.insert(0, os.path.join(ICI, "outils"))
sys.path.insert(0, PROG)
PR, EN, LA = ("PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py", "ENCHAINER_LA_MOULINETTE.py", "LANCER_UNE_STRATEGIE.py")
C104, C102, C105 = "CONNORS-RSI-CUMULE-LIVRE", "CONNORS-TROIS-BAISSES-LIVRE", "CONNORS-BAISSE-DE-PLUS-LIVRE"
# LE CAS RÉEL : les valeurs du tableau du 30-12-2026 à 14h20 (180 réglages), telles quelles
RACCOURCI = {"tp": "RSI2 > 65;RSI2 > 75;clôture = plus haut de 7;clôture > MM10;clôture > MM5", "sl": "10;sans stop", "horizon": "10;aucune",
             "quand_jouer": "toujours;HAUSSE_CALME;BAISSE_CALME"}
# LA VRAIE PHRASE du 30-12-2026 à 13h28
PHRASE = ("Jean-Luc, 30-12-2026 a 13h26 : jouer C-102 et C-105, rejuger six strategies du livre, un seul reglage chacune (A-1695) ; "
          "quelques minutes chacune, plus court ici que l'envoi sur GitHub")


def lignes_de(chemin):
    """Rend les lignes d'un CSV. [rend: 1] [sort: non]"""
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def tableau(P, fiche, commune, essai, **change):
    """Rend le tableau complet d'une fiche, validé, avec les valeurs de `change` à la place des siennes. [rend: 1] [sort: non]"""
    t, manques = P.preparer(dict(fiche, univers="COMPOSITION DU JOUR"), commune, essai, "2026-12-30 14h20 Paris", set())
    assert not manques, manques
    for l in t:
        if l["jouable"] == "OUI":
            l["valide_par"] = "Jean-Luc le 30-12-2026"
        l["valeurs_a_essayer"] = change.get(l["parametre"], l["valeurs_a_essayer"])
    return t


def les_cas(tmp):
    """Joue tous les cas ; rend [(nom, tenu, détail)]. [rend: 1] [sort: non]"""
    import ENCHAINER_LA_MOULINETTE as E
    import LANCER_UNE_STRATEGIE as L
    import PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES as P
    import PREPARER_UNE_CHAINE_D_EPREUVE as OUTIL
    r = []
    W = os.path.join(tmp, "W")
    comb = os.path.join(W, "donnees", "combinatoires")
    os.makedirs(comb)
    for f in [os.path.join(RACINE, E.REG)] + glob.glob(os.path.join(RACINE, "donnees", "REFERENTIEL_VALEURS*.csv")):
        shutil.copy(f, os.path.join(W, "donnees"))
    f_commune = os.path.join(RACINE, "donnees", "combinatoires", "VOISINAGE.csv")
    shutil.copy(f_commune, comb)
    fiches = E.C.fiches_du_registre(os.path.join(W, E.REG))
    commune = {l["parametre"]: l for l in lignes_de(f_commune)}
    absentes = lambda sid, essai="E02", **c: P.valeurs_communes_absentes(tableau(P, fiches[sid], commune, essai, **c), fiches[sid], commune)
    appels = []
    E.faire = lambda *a, **k: appels.append(a[3]) or 0

    def etape(nom, t, sid=C104, essai="E02"):
        """Pose une chaîne dont ⓪ (et ①) sont faits avec le tableau `t`, et lance l'étape ; rend (code, écran, a-t-elle travaillé)."""
        ch = E.V.dossier(W, sid, essai)
        shutil.rmtree(ch, ignore_errors=True)
        os.makedirs(ch)
        with open(os.path.join(ch, "t.csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(t[0]))
            w.writeheader()
            w.writerows(t)
        for temoin in list(E.V.ORDRE[:E.EXIGEES[nom]]):
            E.V.temoigner(ch, temoin, "t.csv")
        appels.clear()
        ecran, garde = io.StringIO(), os.environ.get(E.VARIABLE_DE_GITHUB)
        os.environ[E.VARIABLE_DE_GITHUB] = E.VALEUR_SUR_GITHUB
        try:
            with contextlib.redirect_stdout(ecran):
                code = E.main(["x", W, sid, essai, nom] + (["0", "1"] if nom == "jouer" else []))
        finally:
            os.environ.pop(E.VARIABLE_DE_GITHUB) if garde is None else os.environ.update({E.VARIABLE_DE_GITHUB: garde})
        return code, ecran.getvalue(), bool(appels)

    court, entier = tableau(P, fiches[C104], commune, "E02", **RACCOURCI), tableau(P, fiches[C104], commune, "E02")
    dits = ("« sl » : 13 valeur(s)", "« horizon » : 4 valeur(s)", "« quand_jouer » : 2 valeur(s)")
    for nom, titre in (("decliner", "A1"), ("jouer", "A2")):
        code, dit, fait = etape(nom, court)
        r.append((titre + " le tableau raccourci du 30-12 est refusé à « %s », sur GitHub aussi" % nom,
                  code == 1 and not fait and all(d in dit for d in dits), "code %s ; %s" % (code, dit[-300:])))
    # le même, en E01, tel qu'il avait été préparé
    code, dit, fait = etape("decliner", [dict(l, essai="E01") for l in court], essai="E01")
    r.append(("A1b le même en essai E01, comme le 30-12, est refusé", code == 1 and not fait and dits[0] in dit, dit[-200:]))
    # A-1703 ② : l'essai du livre, un seul réglage, permis en E01, recopié sous le nom d'un E02 ou d'une autre stratégie
    livre = [dict(l, essai="E01", valeurs_a_essayer=l["valeur_fiche"] if l["jouable"] == "OUI" else l["valeurs_a_essayer"]) for l in entier]
    vus = [(etape(n, livre, essai=e), e) for n in ("decliner", "jouer") for e in ("E01", "E02")]
    r.append(("A1c le tableau E01 du livre passe en E01 ; recopié sous le nom d'un E02, il est refusé aux deux étapes (A-1703)",
              all((c, f) == (0, True) if e == "E01" else (c, f) == (1, False) and "%s E01 (A-1703)" % C104 in d for (c, d, f), e in vus), str([(x[0], e) for x, e in vus])))
    code, dit, fait = etape("decliner", [dict(l, strategie=C102) for l in entier])
    r.append(("A1d le tableau d'une autre stratégie est refusé (A-1703)", code == 1 and not fait and "%s E02 (A-1703)" % C102 in dit, dit[-200:]))
    passes = [etape(n, entier) for n in ("decliner", "jouer")]
    r.append(("A3 le tableau entier passe aux deux étapes", all(c == 0 and f for c, _d, f in passes), str([p[:2] for p in passes])))
    muets, n = [], 0
    for sid in (C104, C102, C105, "IND-001-RETEST"):
        for l in tableau(P, fiches[sid], commune, "E02"):
            vals = l["valeurs_a_essayer"].split(";")
            for v in vals if l["parametre"] in commune and len(vals) > 1 else ():
                if l["parametre"] != "quand_jouer" and P.valeur_de_sortie(l["parametre"], v) == P.valeur_de_sortie(l["parametre"], l["valeur_fiche"]):
                    continue   # la valeur de la fiche : DECLINER l'exige déjà
                n += 1
                m = absentes(sid, **{l["parametre"]: ";".join(x for x in vals if x != v)})
                if len(m) != 1 or "1 valeur(s)" not in m[0] or v not in m[0]:
                    muets.append((sid, l["parametre"], v, m))
    r.append(("A4 une SEULE valeur ôtée est refusée et nommée", n > 60 and not muets, "%d valeurs ôtées une à une ; muettes : %s" % (n, muets[:3])))
    r.append(("A5 une valeur ajoutée passe ; « 5.0 » vaut « 5 »", not absentes(C104, sl=entier[1]["valeurs_a_essayer"] + ";20")
              and not absentes(C104, horizon="5.0;10;15;20;25;aucune"), ""))
    seul = {l["parametre"]: l["valeur_fiche"] for l in entier if l["jouable"] == "OUI"}
    r.append(("A6 le réglage du livre seul : permis en E01, refusé en E02, refusé en E01 avec une autre valeur que la fiche",
              not absentes(C104, "E01", **seul) and len(absentes(C104, "E02", **seul)) == 3 and len(absentes(C104, "E01", **dict(seul, sl="10"))) == 3, ""))
    r.append(("A7 les exceptions d'A-1666 passent, sans rien permettre d'autre", not absentes(C102) and not absentes(C105)
              and len(absentes(C102, sl="sans stop")) == 1 and len(absentes(C105, horizon="5;10")) == 1, ""))
    code, dit, fait = etape("decliner", [l for l in entier if l["parametre"] != "quand_jouer"])
    r.append(("A8 une ligne entière absente est refusée", code == 1 and not fait and "« quand_jouer » : 5" in dit, dit[-200:]))
    os.remove(os.path.join(comb, "VOISINAGE.csv"))
    code, dit, fait = etape("decliner", entier)
    shutil.copy(f_commune, comb)
    r.append(("A9 sans liste commune, rien ne passe (R-734)", code == 2 and not fait, "code %s %s" % (code, dit[-160:])))
    # PREPARER, en ligne de commande : une liste raccourcie donnée à la main
    court_v = os.path.join(tmp, "court.csv")
    with open(court_v, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(commune["sl"]))
        w.writeheader()
        w.writerows([dict(l, liste=RACCOURCI[p] if p != "tp" else l["liste"]) for p, l in commune.items()])
    codes = []
    for v, essai in ((court_v, "E03"), (f_commune, "E04")):
        p = subprocess.run([sys.executable, "-B", os.path.join(PROG, PR), os.path.join(W, E.REG), C104, v, essai, comb], capture_output=True,
                           text=True, timeout=300)
        codes.append((p.returncode, dits[0] in p.stdout, os.path.exists(os.path.join(comb, "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (C104, essai)))))
    r.append(("A10 PREPARER refuse une liste raccourcie et n'écrit rien ; il écrit la liste entière", codes == [(1, True, False), (0, False, True)],
              "%s %s" % (codes, (p.stdout + p.stderr)[-300:])))
    # LA RACINE D'ÉPREUVE : permise à l'enchaîneur, fermée au lanceur
    OUTIL.monde_d_epreuve(W, RACINE)
    code, dit, fait = etape("decliner", court)
    ecran = io.StringIO()
    with contextlib.redirect_stdout(ecran):
        k = L.main(["x", W, C104, "E05", "--tranches=1"])
    r.append(("A11 racine d'épreuve : le tableau court passe en le disant, et le lanceur refuse d'y lancer quoi que ce soit",
              code == 0 and fait and "MONDE D'ÉPREUVE" in dit and k == 1 and "déclarée racine d'épreuve" in ecran.getvalue(),
              "%s %s %s" % (code, k, ecran.getvalue()[-200:])))

    # ② L'ACCORD HORS DE GITHUB
    def depot(texte, ref=E.REF_OFFICIELLE):
        """Fabrique un clone factice dont `ref` porte ce BACKLOG ; rend son chemin."""
        d = tempfile.mkdtemp(dir=tmp)
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        with open(os.path.join(d, "BACKLOG_DECISIONS.md"), "w", encoding="utf-8") as f:
            f.write(texte)
        for a in (["init", "-q"], ["add", "-A"], ["-c", "user.name=e", "-c", "user.email=e@invalide", "-c", "commit.gpgsign=false", "commit", "-qm", "f"],
                  ["update-ref", ref, "HEAD"]):
            subprocess.run(["git", "-C", d] + a, check=True, capture_output=True, timeout=60, env=env)
        return d

    def admis(valeur, sid=C104, essai="E02"):
        """Dit si « jouer » est admis ici avec cette valeur de la variable."""
        with contextlib.redirect_stdout(io.StringIO()):
            return E.motif_hors_github("jouer", {E.VARIABLE_D_EXCEPTION: valeur} if valeur is not None else {}, sid, essai) == []

    mot = "| A-1700 | texte. ACCORD HORS GITHUB : %s %s, Jean-Luc le %s à %s. suite |\n"
    bon = depot("| A-1699 | rien |\n" + mot % (C104, "E02", "30-12-2026", "10h05"))
    r.append(("B1 la vraie phrase du 30-12, une phrase, le vide : refusés", not any(map(admis, (PHRASE, "épreuve", "", "  ", None, "A-1700", "A-1700|", "|" + bon))), ""))
    r.append(("B2 l'accord écrit pour cette stratégie et cet essai est admis", admis("A-1700|" + bon), ""))
    r.append(("B3 le même accord ne sert ni à une autre stratégie, ni à un autre essai, ni sans dire laquelle",
              not admis("A-1700|" + bon, C102) and not admis("A-1700|" + bon, C104, "E03") and not admis("A-1700|" + bon, C104, "E0")
              and not admis("A-1700|" + bon, "CONNORS-RSI-CUMULE") and not admis("A-1700|" + bon, None, None) and not admis("A-1700|" + bon, ".*", "E02"), ""))
    r.append(("B4 une autre action, ou une action sans accord, est refusée", not admis("A-1699|" + bon) and not admis("A-170|" + bon) and not admis("A-1|" + bon), ""))
    faux = [depot(mot % (C104, "E02", j, h)) for j, h in (("45-13-2026", "10h05"), ("30-12-2099", "10h05"), ("30-12-2026", "25h00"))]
    r.append(("B5 date ou heure qui n'existe pas, ou à venir : refusée", not any(admis("A-1700|" + d) for d in faux), ""))
    local = depot(mot % (C104, "E02", "30-12-2026", "10h05"), "refs/heads/brouillon")
    r.append(("B6 un accord écrit ici mais pas sur la version officielle est refusé", not admis("A-1700|" + local) and not admis("A-1700|/n/existe/pas"), ""))
    double = depot(mot % (C104, "E02", "30-12-2026", "10h05") * 2)
    r.append(("B7 un numéro d'action en double est refusé", not admis("A-1700|" + double), ""))
    garde = {k: os.environ.pop(k, None) for k in (E.VARIABLE_DE_GITHUB, E.VARIABLE_D_EXCEPTION)}
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            ou = []
            for v in (PHRASE, "A-1700|" + bon):
                os.environ[E.VARIABLE_D_EXCEPTION] = v
                ou.append(L.ou_jouer(W, None, C104, "E02")[0])
        t = [subprocess.run([sys.executable, "-B", os.path.join(PROG, EN), W, C104, "E02", "jouer", "0", "1"], capture_output=True, text=True,
                            timeout=120, env=dict(os.environ, **{E.VARIABLE_D_EXCEPTION: v})).stdout for v in (PHRASE, "A-1700|" + bon)]
    finally:
        for k, v in garde.items():
            os.environ.pop(k, None) if v is None else os.environ.update({k: v})
    r.append(("B8 le lanceur et l'enchaîneur appliquent la même porte", ou == ["manque", "local"] and "passe sur GitHub" in t[0]
              and "EXCEPTION HORS GITHUB DITE" in t[1], "%s %s" % (ou, [x[:120] for x in t])))
    return r


SABOTAGES = (   # (nom, programme, texte, remplacement, début du cas visé ; "" : rien n'est changé, TOUT doit rester vert)
    ("S0 témoin : le dossier à part, sans rien changer", EN, "def main(argv):", "def main(argv):", ""),
    ("S1 l'enchaîneur ne confronte plus rien", EN, "            if incomplete:\n", "            if False:\n", "A1 "),
    ("S1b un tableau d'un autre essai passe", EN, "    if autre:\n", "    if False:\n", "A1c"),
    ("S1c l'essai seul est lu, pas la stratégie", EN, "    return [] if lus == {(sid, essai)} else", "    return [] if {e for _s, e in lus} == {essai} else", "A1d"),
    ("S2 contrôle au moment de décliner seulement", EN, 'ETAPES_DE_LA_LISTE_COMMUNE = ("decliner", "jouer")', 'ETAPES_DE_LA_LISTE_COMMUNE = ("decliner",)', "A2 "),
    ("S3 trois mots seulement, comme avant", PR, "            absentes = [v for c, v in cles(l).items() if c not in",
     "            absentes = [v for c, v in cles(l).items() if v in (\"sans stop\", \"aucune\", \"toujours\") and c not in", "A4 "),
    ("S4 l'exception E01 sans regarder les valeurs", PR, "            len(cles(l)) == 1 and (", "            True or (", "A1b"),
    ("S5 l'exception du livre à tout essai", PR, '{l.get("essai") for l in lignes} == {"E01"}', "True", "A6 "),
    ("S6 une valeur seule, même pas celle de la fiche", PR, " in cles(l) for l in jouables):", " is not cles for l in jouables):", "A6 "),
    ("S7 PREPARER n'est plus branché", PR, "        manques = valeurs_communes_absentes(lignes, fiche,", "        valeurs_communes_absentes(lignes, fiche,", "A10"),
    ("S8 toute racine est une racine d'épreuve", EN, "        if B.racine_jetable(racine)[0] is True:", "        if True:", "A1 "),
    ("S9 le lanceur accepte une racine d'épreuve", LA, "    if BANC.racine_jetable(racine)[0] is True:", "    if False:", "A11"),
    ("S10 une phrase suffit de nouveau", EN, '    if accord:\n        print("EXCEPTION', '    if texte:\n        print("EXCEPTION', "B1 "),
    ("S11 l'accord vaut pour toute stratégie", EN, "(re.escape(str(sid)), re.escape(str(essai)))", '("[^ ]+", re.escape(str(essai)))', "B3 "),
    ("S12 l'accord vaut pour tout essai", EN, "(re.escape(str(sid)), re.escape(str(essai)))", '(re.escape(str(sid)), "E[0-9]+")', "B3 "),
    ("S13 le nom de la stratégie lu comme un motif", EN, "(re.escape(str(sid)), re", "(str(sid), re", "B3 "),
    ("S14 une date à venir passe", EN, '        if quand <= datetime.now(ZoneInfo("Europe/Paris")):', "        if True:", "B5 "),
    ("S15 le brouillon local suffit", EN, 'REF_OFFICIELLE + ":BACKLOG', '"HEAD:BACKLOG', "B6 "),
    ("S16 une action en double passe", EN, "    if len(siennes) != 1:", "    if not siennes:", "B7 "),
    ("S17 le lanceur ne dit plus quelle stratégie", LA, "E.ETAPE_DE_CALCUL, os.environ, sid, essai)", "E.ETAPE_DE_CALCUL, os.environ)", "B8 "),
    ("S18 l'enchaîneur n'appelle plus la porte", EN, "    hors_github = motif_hors_github(etape, os.environ, sid, essai)", "    hors_github = []", "B8 "),
)


def main():
    """Joue les cas, puis les sabotages ; rend le code. [rend: 1] [sort: non]"""
    if os.path.lexists(os.path.join(RACINE, ".git")):
        print("IMPOSSIBLE — %s porte .git : l'épreuve ne tourne que sur une copie" % RACINE)
        return 2
    tmp = tempfile.mkdtemp(prefix="verrous_")
    try:
        cas = les_cas(tmp)
        for nom, tenu, detail in cas:
            print("%s  %s%s" % ("VERT " if tenu else "ROUGE", nom, "" if tenu and "ôtées" not in detail else " — " + detail))
        rate = [c for c in cas if not c[1]]
        if "--sans-sabotages" in OPTIONS or rate:
            return 1 if rate else 0
        muets = 0
        # UN dossier à part : programmes/ en VRAIS fichiers et donnees/ en vrai dossier, le reste en liens (le contrat refuse un module de
        # signal hors de sa racine, et cherche le référentiel sans suivre un dossier lié) ; le sabotage « S0 » prouve qu'il est sain
        d = os.path.join(tmp, "sabote", "programmes")
        shutil.copytree(PROG, d, ignore=shutil.ignore_patterns("__pycache__"))
        os.makedirs(os.path.join(tmp, "sabote", "donnees"))
        for f in os.listdir(RACINE) + ["donnees/" + x for x in os.listdir(os.path.join(RACINE, "donnees"))]:
            if f not in ("programmes", "donnees", "rapports"):
                os.symlink(os.path.join(RACINE, f), os.path.join(tmp, "sabote", f))
        for nom, prog, avant, apres, vise in SABOTAGES:
            code = open(os.path.join(PROG, prog), encoding="utf-8").read()
            if code.count(avant) != 1:
                print("IMPOSSIBLE — %s : le texte visé est présent %d fois" % (nom, code.count(avant)))
                return 2
            with open(os.path.join(d, prog), "w", encoding="utf-8") as f:
                f.write(code.replace(avant, apres))
            p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), RACINE, "--sans-sabotages", "--programmes=" + d], capture_output=True,
                               text=True, timeout=600)
            shutil.copy(os.path.join(PROG, prog), os.path.join(d, prog))
            rouges = [l for l in p.stdout.splitlines() if l.startswith("ROUGE")]
            mord = any(l.startswith("ROUGE  " + vise) for l in rouges) if vise else p.returncode == 0 and not rouges
            if not vise and not mord:
                print("IMPOSSIBLE — le dossier à part rougit de lui-même : %s" % (rouges or p.stderr[-300:]))
                return 2
            muets += not mord
            print("%s  %s (visé %s) — %s" % ("MORD " if mord else "MUET ", nom, vise.strip(),
                                            ", ".join(l.split()[1] for l in p.stdout.splitlines() if l.startswith("ROUGE")) or p.stderr[-300:]))
        print("%d cas tenus, %d sabotages, %d muet(s)" % (len(cas), len(SABOTAGES) - 1, muets))
        return 1 if muets else 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
