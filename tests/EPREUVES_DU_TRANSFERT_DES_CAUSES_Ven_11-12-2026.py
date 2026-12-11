#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Épreuves de programmes/TRANSFERER_LES_CAUSES_DES_TROUS.py (A-1386 ②, R-117), avec sabotages. Simulation uniquement.

① RÔLE — Prouver que le transfert des causes de la règle n°48 vers la table unique `donnees/NATURE_DES_TROUS.csv`
  redonne les 32 séances du dépôt (AXA 16 dont 2000-10-13, SCHNEIDER 2001-01-15 en SUSPENSION), qu'il ne réécrit rien
  de déjà écrit, qu'il REFUSE (code 1) une ligne déjà écrite avec une autre nature, et (code 2) un nom sans mnémonique.
② CONTEXTE D'APPEL — `python3 -I -B tests/EPREUVES_DU_TRANSFERT_DES_CAUSES_Ven_11-12-2026.py <racine> [--saboter]`.
③ ENTRÉE — La racine d'un dépôt. ④ CONDITIONS D'ENTRÉE — programmes/ et donnees/ sous la racine.
⑤ SORTIE — Code 0 si Z0 vert et chaque sabotage mord ; 1 sinon ; 2 si l'épreuve n'a pas pu tourner. [rend: rien]
⑥ TRAITEMENT — Copie de programmes/ et de donnees/ (les fichiers lus, copiés ; les autres reliés) ; cas T1-T4 dans un
  processus neuf ; sabotages par remplacement de texte.
⑦ UNITÉ — Des séances. ⑧ POURQUOI — R-731 ; R-755 ② (tout programme modifié a son épreuve) ; R-732 (les vraies
  lignes de CAUSES_DES_SEANCES_SANS_COURS.csv). ⑨ CE QUI CLOCHE — —
⑩ EFFET — Écrit puis efface un dossier temporaire. ⑪ TERMINAISON — sys.exit ; chaque fils a 300 s.
"""
import os
import shutil
import subprocess
import sys
import tempfile

PROG = os.path.join("programmes", "TRANSFERER_LES_CAUSES_DES_TROUS.py")
SABOTAGES = {
    "Y1": (PROG, '"suspension": "SUSPENSION"}', '"suspension": "DONNEE_PERDUE"}', "la suspension devient une donnée perdue"),
    "Y2": (PROG, "            if par_cle[k][\"nature\"] != x[\"nature\"]:", "            if False:",
           "un conflit avec une ligne déjà écrite n'est plus vu"),
    "Y3": (PROG, "            if m is None:\n                erreurs.append(", "            if m is None:\n                continue\n                erreurs.append(",
           "un nom sans mnémonique est sauté en silence"),
    "Y4": (PROG, "            for d in jours:\n", "            for d in jours[:1]:\n", "une période ne donne plus que sa première séance"),
    # T-1 (relu préparatoire 4 de Cowork, 11-12-2026) : « --ecrire » n'écrit plus que les ajouts → T5 doit rougir
    "Y5": (PROG, "            w.writerows(sorted(par_cle.values(), key=lambda x: (x[\"mnemonique\"], x[\"date\"])))",
           "            w.writerows(sorted(ajout, key=lambda x: (x[\"mnemonique\"], x[\"date\"])))",
           "« --ecrire » sur une table déjà remplie n'écrit que les ajouts (efface le reste)"),
}
COPIES = ("NATURE_DES_TROUS.csv", "CAUSES_DES_SEANCES_SANS_COURS.csv")


def cas(d):
    """① T1-T5. ② `main` (fils). ③ `d`. ④ — ⑤ imprime VERT|ROUGE. [rend: rien] ⑥ appeler le programme.
    ⑦ — ⑧ — ⑨ — ⑩ réécrit les copies de `d`. ⑪ Rend la main."""
    def lancer(*a):
        p = subprocess.run([sys.executable, "-I", os.path.join(d, PROG), d] + list(a), capture_output=True, text=True,
                           timeout=300)
        return p.returncode, p.stdout
    nat = os.path.join(d, "donnees", "NATURE_DES_TROUS.csv")
    cau = os.path.join(d, "donnees", "CAUSES_DES_SEANCES_SANS_COURS.csv")
    garde_nat, garde_cau = open(nat, encoding="utf-8").read(), open(cau, encoding="utf-8").read()

    def dire(nom, ok, det):
        print("%s %s — %s" % ("VERT " if ok else "ROUGE", nom, det), flush=True)
    # T1 : depuis une table vide, les 32 séances, AXA 16, la suspension de Schneider
    open(nat, "w", encoding="utf-8").write(garde_nat.splitlines()[0] + "\n")
    c, o = lancer("--ecrire")
    t = open(nat, encoding="utf-8").read()
    dire("T1 table vide → 32 séances, AXA (CS) 16, SU 2001-01-15 SUSPENSION",
         c == 0 and t.count("\n") == 33 and t.count("\nCS,") == 16 and "\nSU,2001-01-15,SUSPENSION," in t
         and "\nCS,2000-10-13,DONNEE_PERDUE," in t, "code %d, %d lignes" % (c, t.count("\n") - 1))
    # T2 : relancé, rien à ajouter, et identique au fichier du dépôt
    c, o = lancer()
    dire("T2 relancé : rien à ajouter ; le fichier fabriqué = celui du dépôt",
         c == 0 and "à ajouter : 0" in o and t == garde_nat, o.strip()[:90])
    # T3 : une ligne déjà écrite avec une autre nature → code 1, rien écrit
    open(nat, "w", encoding="utf-8").write(garde_nat.replace("CS,2000-10-13,DONNEE_PERDUE,", "CS,2000-10-13,INCONNUE,", 1))
    avant = open(nat, encoding="utf-8").read()
    c, o = lancer("--ecrire")
    dire("T3 conflit de nature : code 1, rien écrit", c == 1 and "CONFLIT" in o and open(nat, encoding="utf-8").read() == avant,
         "code %d" % c)
    # T4 : un nom sans mnémonique → code 2
    open(nat, "w", encoding="utf-8").write(garde_nat)
    open(cau, "w", encoding="utf-8").write(garde_cau.replace("\nAXA,2000-10-13,", "\nAXXA,2000-10-13,", 1))
    c, o = lancer()
    dire("T4 nom sans mnémonique : code 2", c == 2 and "AXXA" in o, "code %d" % c)
    open(cau, "w", encoding="utf-8").write(garde_cau)
    # T5 (T-1, 11-12-2026) : « --ecrire » sur une table DÉJÀ REMPLIE (les 32 séances du dépôt, plus une ligne décidée à
    # la main qui ne vient pas de la table des causes) ne réécrit ni ne perd rien de déjà écrit : toutes les lignes
    # d'avant sont là, octet pour octet, et rien ne s'ajoute (NATURE_DES_TROUS.csv est lue par la garde M)
    main_ = "AI,2026-01-05,SUSPENSION,épreuve T5 : ligne décidée à la main,épreuve,2026-12-11"
    open(nat, "w", encoding="utf-8").write(garde_nat + main_ + "\n")
    avant = open(nat, encoding="utf-8").read().splitlines()
    c, o = lancer("--ecrire")
    apres = open(nat, encoding="utf-8").read().splitlines()
    dire("T5 table déjà remplie, --ecrire : rien de déjà écrit n'est perdu ni réécrit, rien ajouté",
         c == 0 and "à ajouter : 0" in o and sorted(apres) == sorted(avant) and main_ in apres,
         "code %d, %d lignes avant, %d après" % (c, len(avant), len(apres)))
    open(nat, "w", encoding="utf-8").write(garde_nat)


def passage(racine, sab):
    """① Un passage. ② `main`. ③ racine, sabotage. ④ — ⑤ (lignes, motif). [rend: 2] ⑥ copie, sabotage, fils.
    ⑦ — ⑧ R-752. ⑨ — ⑩ dossier temporaire. ⑪ fils 600 s."""
    d = tempfile.mkdtemp(prefix="transfert_")
    try:
        shutil.copytree(os.path.join(racine, "programmes"), os.path.join(d, "programmes"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        os.makedirs(os.path.join(d, "donnees"))
        for e in os.listdir(os.path.join(racine, "donnees")):
            src = os.path.join(racine, "donnees", e)
            if e in COPIES:
                shutil.copy(src, os.path.join(d, "donnees", e))
            else:
                os.symlink(src, os.path.join(d, "donnees", e))
        if sab:
            f, a, b, _ = SABOTAGES[sab]
            p = os.path.join(d, f)
            t = open(p, encoding="utf-8").read()
            if t.count(a) != 1:
                return None, "cible de %s trouvée %d fois" % (sab, t.count(a))
            open(p, "w", encoding="utf-8").write(t.replace(a, b))
        p = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), d, "--cas"], capture_output=True,
                           text=True, timeout=600)
        l = [x for x in p.stdout.splitlines() if x.startswith(("VERT", "ROUGE"))]
        return (l, None) if len(l) == 5 else (None, "fils sans ses 5 verdicts : " + p.stderr[-300:])
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main():
    """① Le programme. ② ligne de commande. ③ argv. ④ — ⑤ code. [rend: rien] ⑥ Z0 puis sabotages. ⑦ — ⑧ R-731, R-734.
    ⑨ — ⑩ Imprime. ⑪ sys.exit."""
    if len(sys.argv) > 2 and sys.argv[2] == "--cas":
        cas(sys.argv[1])
        return
    racine = os.path.abspath(sys.argv[1])
    z0, m = passage(racine, None)
    if z0 is None:
        print("NON FAIT : " + m)
        sys.exit(2)
    print("== Z0 (tel quel)\n" + "\n".join(z0))
    code = 1 if any(x.startswith("ROUGE") for x in z0) else 0
    if "--saboter" in sys.argv:
        for s in SABOTAGES:
            l, m = passage(racine, s)
            if l is None:
                print("== %s IMPOSSIBLE : %s" % (s, m))
                code = max(code, 2)
                continue
            mord = [x[6:].split(" — ")[0] for x in l if x.startswith("ROUGE")]
            print("== %s (%s) : %s" % (s, SABOTAGES[s][3], ("MORD : " + " | ".join(mord)) if mord else "NE MORD PAS"))
            code = code if mord else max(code, 1)
    print("VERDICT :", "VERT" if code == 0 else "ROUGE" if code == 1 else "NON FAIT")
    sys.exit(code)


if __name__ == "__main__":
    main()
