#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DE programmes/VERSER_UNE_LISTE_AU_BACKLOG.py (action A0 de la liste du 12-12-2026, A-1378).

Simulation uniquement : on range des actions de travail, aucun ordre n'est jamais passé.

LE SENS EN TÊTE — Le programme verse une liste d'actions au BACKLOG sous des numéros A-n libres sur TOUTES les
branches, parce que les numéros A-1401 à A-1431 se sont chevauchés sur quatre branches. Ces épreuves prouvent, dans un
petit dépôt fabriqué (branches posées par `git update-ref`), qu'il prend le numéro suivant le plus haut de toutes les
branches, qu'il n'ajoute rien quand on le relance, qu'il refuse un numéro pris ou cité, qu'il refuse une action déjà
versée ailleurs, et qu'il marque « À DÉCIDER » les actions d'un bloc de DÉCISIONS. La liste lue est la VRAIE liste
echanges/A_FAIRE_APRES_L_INSTALLATION_DE_TRAVAIL-OBJECTIF.md de la racine (R-732 : un cas au moins vient d'une
vraie ligne). Chaque sabotage retire une des propriétés et doit faire rougir au moins un cas.

① RÔLE — Éprouver le versement d'une liste au BACKLOG.
② CONTEXTE D APPEL — À la main :
    python3 -B tests/EPREUVES_DE_VERSER_UNE_LISTE_AU_BACKLOG_Sam_12-12-2026.py <racine>             (cas, ~10 s)
    python3 -B tests/EPREUVES_DE_VERSER_UNE_LISTE_AU_BACKLOG_Sam_12-12-2026.py <racine> --saboter   (~1 min)
③ ENTRÉE — La racine d'un dépôt qui porte programmes/VERSER_UNE_LISTE_AU_BACKLOG.py, programmes/verif_backlog.py
  et la liste.
④ CONDITIONS D ENTRÉE — git dans le PATH ; Python 3.9+.
⑤ SORTIE — Une ligne VERT/ROUGE par cas, « -> MORD » ou « -> NE MORD PAS » par sabotage, puis « VERDICT ». UNE
  valeur : le code de sortie — 0 tout vert (ou chaque sabotage a mordu) · 1 un rouge (ou un sabotage n'a pas mordu)
  · 2 l'épreuve n'a pas pu tourner (fichier absent, ancre de sabotage introuvable — R-734).
⑥ TRAITEMENT — Pour chaque cas : fabriquer un dépôt neuf dans un dossier temporaire, y copier le programme (tel
  quel ou saboté), le lancer, comparer.
⑦ UNITÉ — Des numéros d'action.
⑧ POURQUOI — R-731 : tout code passe des épreuves avec sabotages.
⑨ CE QUI CLOCHE — Le dépôt fabriqué n'a que deux branches ; la lecture des 4 336 branches réelles n'est éprouvée
  que par le versement fait le 12-12-2026 (sortie capturée dans la note). Deux lancements simultanés ne sont pas
  éprouvés.
⑩ EFFET — Écrit seulement dans des dossiers temporaires, effacés à la fin.
⑪ TERMINAISON — Rend un code de sortie ; chaque lancement du programme a un délai de 120 s.
"""
import os
import shutil
import subprocess
import sys
import tempfile

PROGRAMME = "programmes/VERSER_UNE_LISTE_AU_BACKLOG.py"
LISTE = "echanges/A_FAIRE_APRES_L_INSTALLATION_DE_TRAVAIL-OBJECTIF.md"
ENTETE = ("| ID | Action | Statut·MAJ | Responsable | Origine | Déclencheur / échéance | "
          "Preuve (si close) ou renvoi |")
BACKLOG_ICI = ("# BACKLOG\n\n> **CONTRÔLE AUTOMATIQUE : OK** — essai\n\n## SECTION 0\n\n" + ENTETE + "\n"
               "|---|---|---|---|---|---|---|\n"
               "| A-1 | un | À FAIRE·01/12 | — | — | — | — |\n"
               "| A-5 | cinq, cite A-999 en exemple | À FAIRE·01/12 | — | — | — | — |\n\n## DOSSIERS\n\ntexte\n")

SABOTAGES = {
    "S1_branches_ignorees": ('releve["lignes"] |= ', 'releve["lignes"] |= set() and '),
    "S2_pas_idempotent": ("        if cle in backlog:\n", "        if False:\n"),
    "S3_numero_pris_accepte": ("        if n in pris or n in cites:\n", "        if False:\n"),
    "S4_deja_versee_ailleurs_acceptee": ('        if cle in releve["cles"]:\n', "        if False:\n"),
    "S5_decision_en_a_faire": ('decision = "DÉCISIONS" in action["bloc"].upper()', "decision = False"),
}


def fabriquer(racine, dossier, sabotage=None):
    """Fabrique un petit dépôt git : BACKLOG local, la vraie liste, le programme, deux branches distantes.

    ① RÔLE — Préparer un monde d'essai neuf.
    ② CONTEXTE D APPEL — `cas`, une fois par cas.
    ③ ENTRÉE — `racine` : le vrai dépôt · `dossier` : le dossier vide où fabriquer · `sabotage` : un couple
      (ancre, remplacement) appliqué au programme copié, ou None.
    ④ CONDITIONS D ENTRÉE — L'ancre d'un sabotage figure une fois dans le programme.
    ⑤ SORTIE — UNE valeur : le chemin du BACKLOG fabriqué.
      [rend: 1]
    ⑥ TRAITEMENT — ① copier programme, verif_backlog et liste · ② écrire le BACKLOG (A-1, A-5) · ③ commit ·
      ④ branche « origin/autre » : un BACKLOG qui porte une ligne A-7 · ⑤ branche « origin/deja » : un BACKLOG
      qui porte le repère de D0, versé là-bas.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un monde fabriqué connaît sa bonne réponse : le premier numéro libre est A-8.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit dans `dossier`.
    ⑪ TERMINAISON — Rend la main ; lève si git échoue ou si l'ancre manque.
      [sort: non]
    """
    for rel in (PROGRAMME, "programmes/verif_backlog.py", LISTE):
        os.makedirs(os.path.join(dossier, os.path.dirname(rel)), exist_ok=True)
        shutil.copy(os.path.join(racine, rel), os.path.join(dossier, rel))
    if sabotage:
        p = os.path.join(dossier, PROGRAMME)
        s = open(p, encoding="utf-8").read()
        if s.count(sabotage[0]) != 1:
            raise RuntimeError(f"ancre de sabotage introuvable ou multiple : {sabotage[0]!r}")
        open(p, "w", encoding="utf-8").write(s.replace(sabotage[0], sabotage[1]))
    g = lambda *a: subprocess.run(["git", "-C", dossier] + list(a), check=True, capture_output=True, text=True)
    g("init", "-q")
    g("config", "user.email", "essai@exemple.invalid")
    g("config", "user.name", "essai")
    g("config", "commit.gpgsign", "false")
    chemin = os.path.join(dossier, "BACKLOG_DECISIONS.md")
    for nom, texte in (("autre", BACKLOG_ICI.replace("| A-5 |", "| A-7 |")),
                       ("deja", BACKLOG_ICI + "D0 : …/A_FAIRE_APRES_L_INSTALLATION_DE_TRAVAIL-OBJECTIF.md, "
                                              "repère D0 (versée là-bas)\n")):
        open(chemin, "w", encoding="utf-8").write(texte)
        g("add", "-A")
        g("commit", "-q", "-m", nom)
        g("update-ref", f"refs/remotes/origin/{nom}", "HEAD")
    open(chemin, "w", encoding="utf-8").write(BACKLOG_ICI)
    return chemin


def lancer(dossier, *options):
    """Lance le programme copié dans le monde d'essai et rend (code, sortie).

    ① RÔLE — Un lancement du programme.
    ② CONTEXTE D APPEL — `cas`.
    ③ ENTRÉE — `dossier` : le monde d'essai · `options` : les options de la ligne de commande.
    ④ CONDITIONS D ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le code de sortie, la sortie standard.
      [rend: 2]
    ⑥ TRAITEMENT — subprocess, délai 120 s.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le programme est jugé tel qu'on le lance, code de sortie compris.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui du programme, dans le monde d'essai.
    ⑪ TERMINAISON — Rend la main ; un dépassement du délai lève.
      [sort: non]
    """
    r = subprocess.run([sys.executable, "-B", os.path.join(dossier, PROGRAMME), dossier] + list(options),
                       capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout + r.stderr


def cas(racine, sabotage=None):
    """Joue les six cas et rend la liste des cas rouges.

    ① RÔLE — Le jeu de cas, tel quel ou sous un sabotage.
    ② CONTEXTE D APPEL — `main`.
    ③ ENTRÉE — `racine` : le vrai dépôt · `sabotage` : un couple (ancre, remplacement), ou None.
    ④ CONDITIONS D ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des noms des cas rouges.
      [rend: 1]
    ⑥ TRAITEMENT — V1 premier numéro = A-8 (plus haut de toutes les branches + 1) et le reste suit · V2 relancé,
      le fichier ne change pas · V3 `--premier 7` (pris sur une branche) refusé, code 2, rien écrit · V4
      `--premier 999` (cité dans le texte) refusé · V5 une liste dont D0 est déjà versée sur origin/deja : refus ·
      V6 les lignes du bloc E sont « À DÉCIDER », celles du bloc A « À FAIRE ». V1, V2 et V6 se jouent avec D0 retirée de
      la liste, puisque D0 est versée sur origin/deja ; V5 la garde.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Chaque propriété du programme a son cas.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit dans des dossiers temporaires, effacés.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    rouges = []

    def juge(nom, vrai, detail=""):
        """Affiche un cas et retient un rouge.

        ① RÔLE — Une ligne VERT/ROUGE.
        ② CONTEXTE D APPEL — `cas`.
        ③ ENTRÉE — `nom` : le cas · `vrai` : le résultat · `detail` : ce qu'on a vu.
        ④ CONDITIONS D ENTRÉE — —
        ⑤ SORTIE — Rien.
          [rend: 0]
        ⑥ TRAITEMENT — Afficher ; ajouter le nom aux rouges si faux.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit à l'écran.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        print(f"  {'VERT ' if vrai else 'ROUGE'} {nom}" + (f"  — {detail}" if detail else ""))
        if not vrai:
            rouges.append(nom)

    def sans_d0(dossier):
        """Retire la ligne D0 de la liste copiée (elle est versée sur origin/deja).

        ① RÔLE — Préparer V1, V2, V6.
        ② CONTEXTE D APPEL — `cas`.
        ③ ENTRÉE — `dossier` : le monde d'essai.
        ④ CONDITIONS D ENTRÉE — La liste copiée porte une ligne « D0. ».
        ⑤ SORTIE — Rien.
          [rend: 0]
        ⑥ TRAITEMENT — Réécrire la liste sans ses lignes qui commencent par « D0. ».
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Sans cela, le refus de V5 masquerait V1.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit la liste copiée.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        p = os.path.join(dossier, LISTE)
        lignes = open(p, encoding="utf-8").read().split("\n")
        open(p, "w", encoding="utf-8").write("\n".join(l for l in lignes if not l.startswith("D0. ")))

    with tempfile.TemporaryDirectory() as d:
        chemin = fabriquer(racine, d, sabotage)
        sans_d0(d)
        code, sortie = lancer(d)
        texte = open(chemin, encoding="utf-8").read()
        nouvelles = [l for l in texte.split("\n") if "repère " in l and l.startswith("| A-")]
        premiers = [l.split(" | ")[0] for l in nouvelles[:2]]
        juge("V1 premier numéro = plus haut de TOUTES les branches + 1 (A-8), puis A-9", code == 0
             and premiers == ["| A-8", "| A-9"], f"code {code}, {premiers}")
        avant = texte
        code2, sortie2 = lancer(d)
        apres = open(chemin, encoding="utf-8").read()
        juge("V2 relancé : rien n'est ajouté, code 0", code2 == 0 and apres == avant,
             f"code {code2}, lignes avant {avant.count(chr(10))}, après {apres.count(chr(10))}")
        e = [l for l in nouvelles if "repère E1 (" in l]
        a = [l for l in nouvelles if "repère A1 (" in l]
        juge("V6 bloc E « À DÉCIDER », bloc A « À FAIRE »", bool(e) and bool(a) and " | À DÉCIDER·" in e[0]
             and " | À FAIRE·" in a[0], f"{len(e)} E1, {len(a)} A1")
    for nom, numero in (("V3 --premier 7, pris sur une branche : refus, rien écrit", "7"),
                        ("V4 --premier 999, cité dans un texte : refus, rien écrit", "999")):
        with tempfile.TemporaryDirectory() as d:
            chemin = fabriquer(racine, d, sabotage)
            sans_d0(d)
            code, sortie = lancer(d, "--premier", numero)
            juge(nom, code == 2 and open(chemin, encoding="utf-8").read() == BACKLOG_ICI,
                 f"code {code}, {sortie.strip().splitlines()[-1][:90] if sortie.strip() else ''}")
    with tempfile.TemporaryDirectory() as d:
        chemin = fabriquer(racine, d, sabotage)
        code, sortie = lancer(d)
        juge("V5 D0 déjà versée sur origin/deja, absente ici : refus, rien écrit",
             code == 2 and open(chemin, encoding="utf-8").read() == BACKLOG_ICI, f"code {code}")
    return rouges


def main():
    """Lit la ligne de commande, joue les cas ou les sabotages, rend le code de sortie.

    ① RÔLE — Point d'entrée.
    ② CONTEXTE D APPEL — La ligne de commande (voir l'en-tête).
    ③ ENTRÉE — —
    ④ CONDITIONS D ENTRÉE — La racine en premier argument.
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2 (voir l'en-tête).
      [rend: 1]
    ⑥ TRAITEMENT — Cas tels quels ; avec --saboter, chaque sabotage, qui doit faire rougir au moins un cas.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une épreuve qui reste verte quand on retire ce qu'elle teste n'est pas une preuve.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit à l'écran.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if len(sys.argv) < 2 or not os.path.isfile(os.path.join(sys.argv[1], PROGRAMME)):
        print("VERDICT : l'épreuve n'a pas pu tourner — racine sans le programme")
        return 2
    racine = sys.argv[1]
    try:
        print("== Z0 (tel quel)")
        rouges = cas(racine)
        if rouges:
            print("VERDICT : ROUGE —", ", ".join(rouges))
            return 1
        if "--saboter" not in sys.argv:
            print("VERDICT : conforme")
            return 0
        restes = []
        for nom, couple in SABOTAGES.items():
            print(f"== {nom}")
            r = cas(racine, couple)
            print(f"  -> {'MORD (' + ', '.join(r) + ')' if r else 'NE MORD PAS'}")
            if not r:
                restes.append(nom)
    except (RuntimeError, OSError, subprocess.SubprocessError) as e:
        print(f"VERDICT : l'épreuve n'a pas pu tourner — {e}")
        return 2
    print("VERDICT : " + ("conforme" if not restes else "NE MORD PAS : " + ", ".join(restes)))
    return 0 if not restes else 1


if __name__ == "__main__":
    sys.exit(main())
