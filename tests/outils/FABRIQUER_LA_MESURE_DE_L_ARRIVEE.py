#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FABRIQUER_LA_MESURE_DE_L_ARRIVEE — tirer la mesure par valeur de l'épreuve d'arrivée des signaux de la SORTIE d'un de ses lancements normaux. Simulation uniquement.

LE SENS EN TÊTE. Le délai de cette épreuve se calcule depuis tests/resultats/MESURE_DE_L_ARRIVEE_DES_SIGNAUX_PAR_VALEUR_*.tsv, jamais à la
main (R-728). La mesure du 06-11-2026 connaît 3 signaux ; le dépôt en a 16 lancements le 26-12-2026, et le délai de 1 700 s ne suffit
plus. Le programme qui l'avait fabriquée n'est pas au dépôt : le voici.

USAGE
    python3 -B tests/outils/FABRIQUER_LA_MESURE_DE_L_ARRIVEE.py <SORTIE.txt> <fichier.tsv> "<d'où vient cette sortie : machine, avec ou sans la mesure de couverture>"
    python3 -B tests/outils/FABRIQUER_LA_MESURE_DE_L_ARRIVEE.py --delais <fichier.tsv>      affiche les délais qui en sortent
    python3 -B tests/outils/FABRIQUER_LA_MESURE_DE_L_ARRIVEE.py --durees <fichier.tsv> "<d'où viennent ces sorties>" <facteur>=<SORTIE.txt> …
        la durée de CHAQUE signal (module, fonction, réglages) sur GitHub, qui répartit les tranches de la famille « ArriveeSignaux »
        (02-01-2027, DR-2). facteur : 1 pour une sortie prise sur GitHub ; sinon, combien de fois GitHub est plus lent que cette machine.
        L'ancien fichier de durées va alors dans archives/ : l'épreuve en exige UN seul.

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main, quand des signaux s'ajoutent. L'ancienne mesure va alors dans archives/ : l'épreuve en exige UNE seule.
③ ENTRÉE — La sortie entière d'un lancement normal (Z0) allé au bout, où chaque signal du dépôt a passé.
④ CONDITIONS D'ENTRÉE — Elle porte « FIN DES CAS », une seule ligne « durée : N s », et des lignes « VALEUR · » pour chaque signal du dépôt.
⑤ SORTIE — UNE valeur, le code : 0 écrit · 2 refus, rien n'est écrit (R-734).
⑥ TRAITEMENT — Recopier chaque ligne « VALEUR · » ; le reste du cas est la durée du lancement moins celles des signaux du dépôt.
⑦ UNITÉ — des secondes, des séances.
⑧ POURQUOI — R-728, R-754.
⑨ CE QUI CLOCHE — ① Il ne sait pas si la sortie a été prise sous la mesure de couverture : il recopie ce qu'on lui en dit. ② Un module lancé
  avec plusieurs réglages y est compté sous son seul nom : le délai d'UN signal couvre alors tous ses réglages ensemble, c'est le sens sûr.
⑩ EFFET — Crée un fichier, sans jamais en écraser un.
⑪ TERMINAISON — Rend la main. [sort: oui — code]
"""
import glob
import os
import re
import sys

SIGNAL = re.compile(r"^  signal (programmes/\S+\.py) · \S+ · réglages (\{.*?\}) · .* · lancé en ([0-9.]+) s$")
CODE = re.compile(r"^      -> code (-?\d+) · ")
VALEUR = re.compile(r"^  VALEUR · (programmes/\S+\.py) · (\S+) · (.+) · (\d+) · (\d+|-) · ([0-9.]+)$")
SIGNAL_ENTIER = re.compile(r"^  signal (programmes/\S+\.py) · (\S+) · réglages (\{.*\}) · .* · lancé en ([0-9.]+) s$")
CHAMPS_DES_DUREES = ("module", "fonction", "reglages", "secondes_github", "origine")
CHAMPS = ("signal", "fichier", "valeur", "seances", "memoire", "secondes")


def fabriquer(texte, provenance):
    """Rend le texte de la mesure, ou lève ValueError.

    ① RÔLE — Le calcul, à part de l'écriture. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `texte` : la sortie · `provenance`.
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête. ⑤ SORTIE — UNE valeur : le texte. [rend: 1]
    ⑥ TRAITEMENT — ① refuser une sortie incomplète · ② refuser un LANCEMENT d'un signal du dépôt sans code 0 ou sans ligne « VALEUR · » (par lancement :
    un module lancé avec six réglages peut n'en manquer qu'un, cas réel de MODULE_SIGNAL_PLUS_BAS.py le 26-12-2026) · ③ composer.
    ⑦ UNITÉ — — ⑧ POURQUOI — Une mesure partielle donnerait un délai trop court, sans le dire. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — — ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    lignes = texte.splitlines()
    duree = [float(m.group(1)) for m in (re.match(r"^\s*durée : ([0-9.]+) s$", l) for l in lignes) if m]
    if len(duree) != 1 or not any(l.startswith("FIN DES CAS") for l in lignes):
        raise ValueError("ce n'est pas la sortie d'UN lancement normal allé au bout")
    depot, valeurs, verdict = [], [], None       # depot : [module, réglages, secondes, code, nombre de lignes « VALEUR · »]
    for l in lignes:
        s, v, c = SIGNAL.match(l), VALEUR.match(l), CODE.match(l)
        if s:
            verdict = None if "/EPREUVE_ARRIVEE_" in s.group(1) else [s.group(1), s.group(2), float(s.group(3)), None, 0]
            depot += [verdict] if verdict else []
        elif c and verdict:
            verdict[3] = int(c.group(1))
        elif v:
            if not verdict or v.group(1) != verdict[0]:
                raise ValueError("une ligne « VALEUR · » ne suit pas le lancement de son signal : %s" % l.strip())
            verdict[4] += 1
            valeurs.append(v.groups())
    sans = ["%s %s (code %s, %d mesures)" % (m, r, c, n) for m, r, _t, c, n in depot if c != 0 or not n]
    if sans or not depot or "%d signaux du dépôt" % len(depot) not in texte:
        raise ValueError("signaux du dépôt sans mesure complète : %s ; %d lancés" % (", ".join(sans) or "aucun", len(depot)))
    reste = duree[0] - sum(d[2] for d in depot)
    if reste < 0:
        raise ValueError("les signaux durent plus que le lancement")
    tete = ["# MESURE PAR VALEUR DE L'ÉPREUVE D'ARRIVÉE DES SIGNAUX — fabriquée par tests/outils/FABRIQUER_LA_MESURE_DE_L_ARRIVEE.py (R-728)",
            "# D'où elle vient : %s" % " ".join(provenance.split()),
            "# Lancement de %d s ; signaux du dépôt : %s" % (duree[0], ", ".join("%s %.1f s" % (d[0].split("/")[1], d[2]) for d in depot))]
    return "\n".join(tete + ["\t".join(CHAMPS)] + ["\t".join(v) for v in valeurs] + ["\t".join(("RESTE_DU_CAS", "-", "-", "0", "-", "%.1f" % reste)), ""])


def durees(sorties, provenance):
    """Rend le texte des durées par signal, ou lève ValueError.

    ① RÔLE — Le calcul de « --durees ». ② CONTEXTE D'APPEL — `main` ; l'épreuve des tranches. ③ ENTRÉE — `sorties` : des (facteur, nom,
    texte) · `provenance`. ④ CONDITIONS D'ENTRÉE — Facteur > 0. ⑤ SORTIE — UNE valeur : le texte, trié par signal. [rend: 1]
    ⑥ TRAITEMENT — Chaque lancement d'un signal du dépôt suivi de « code 0 » : secondes × facteur ; la PLUS LONGUE est gardée.
    ⑦ UNITÉ — Des secondes, sur GitHub. ⑧ POURQUOI — R-728. ⑨ CE QUI CLOCHE — Le facteur est cru. ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève si aucune durée n'est lue. [sort: non]
    """
    plus_longue = {}
    for facteur, nom, texte in sorties:
        en_cours = None
        for l in texte.splitlines():
            s, c = SIGNAL_ENTIER.match(l), CODE.match(l)
            if s:
                en_cours = None if "/EPREUVE_ARRIVEE_" in s.group(1) else s.groups()
            elif c and en_cours:
                if c.group(1) == "0":
                    sec = float(en_cours[3]) * facteur
                    if sec > plus_longue.get(en_cours[:3], (0, ""))[0]:
                        plus_longue[en_cours[:3]] = (sec, "%s s × %g, %s" % (en_cours[3], facteur, nom))
                en_cours = None
    if not plus_longue:
        raise ValueError("aucun signal du dépôt passé dans ces sorties")
    tete = ["# DURÉE DE CHAQUE SIGNAL SUR GITHUB — fabriquée par tests/outils/FABRIQUER_LA_MESURE_DE_L_ARRIVEE.py --durees (R-728)",
            "# D'où elle vient : %s" % " ".join(provenance.split()), "\t".join(CHAMPS_DES_DUREES)]
    return "\n".join(tete + ["\t".join(cle + ("%.1f" % sec, origine)) for cle, (sec, origine) in sorted(plus_longue.items())] + [""])


def main(argv):
    """La ligne de commande. ①–⑪ : voir l'en-tête ; `--delais` passe par `delais_de_la_mesure` de l'épreuve (R-708). [rend: 1] [sort: non]"""
    try:
        if len(argv) == 3 and argv[1] == "--delais":
            racine = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            import csv
            import importlib.util
            epreuve, = glob.glob(os.path.join(racine, "tests", "EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_*.py"))
            s = importlib.util.spec_from_file_location("arrivee", epreuve)
            m = importlib.util.module_from_spec(s)
            s.loader.exec_module(m)
            with open(argv[2], encoding="utf-8") as fh:
                d = m.delais_d_une_mesure(list(csv.DictReader((l for l in fh if not l.startswith("#")), delimiter="\t")))
            print("un signal %(un_signal)d s · les cas %(cas)d s · lancement normal %(lancement_normal)d s" % d)
            return 0
        if len(argv) > 4 and argv[1] == "--durees" and argv[3].strip() and all("=" in a for a in argv[4:]):
            sorties = []
            for facteur, _, chemin in (a.partition("=") for a in argv[4:]):
                with open(chemin, encoding="utf-8") as fh:
                    sorties.append((float(facteur), os.path.basename(chemin), fh.read()))
            if any(not 0 < x[0] < 100 for x in sorties):
                raise ValueError("un facteur est hors de 0 à 100")
            texte = durees(sorties, argv[3])
            with open(argv[2], "x", encoding="utf-8") as fh:
                fh.write(texte)
            print("ÉCRIT : %s" % argv[2])
            return 0
        if len(argv) != 4 or not argv[3].strip():
            print(__doc__.split("USAGE\n")[1].split("\n\n")[0])
            return 2
        with open(argv[1], encoding="utf-8") as fh:
            texte = fabriquer(fh.read(), argv[3])
        with open(argv[2], "x", encoding="utf-8") as fh:
            fh.write(texte)
    except (OSError, ValueError) as e:
        print("REFUS, rien n'est écrit : %s: %s" % (type(e).__name__, e))
        return 2
    print("ÉCRIT : %s" % argv[2])
    return 0


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    sys.exit(main(sys.argv))
