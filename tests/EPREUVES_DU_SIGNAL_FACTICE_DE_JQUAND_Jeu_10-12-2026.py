#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_FACTICE_DE_JQUAND_Jeu_10-12-2026.py — Jeu 10-12-2026 (Paris). Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. Les épreuves « quand jouer » (tests/EPREUVES_DU_JUGE_QUAND_JOUER_Mer_02-12-2026.py et
tests/EPREUVES_QUAND_JOUER_PARTOUT_Mer_02-12-2026.py) ont besoin qu'au moins une version BAISSE_CALME et une version
HAUSSE_CALME de leur fiche FICTIVE soient RETENUES par le tri. Depuis que le tri applique les conditions de LOI de
l'étape 4 (E4-3 : aucun type de marché perdant, réunion 2 du 03-12-2026 ; E4-2 : p70 < 1/N et le filtre large,
A-781, A-1301, lot du 05-12-2026), un signal TIRÉ AU HASARD n'est plus jamais retenu : mesuré le 10-12-2026 sur la
pointe 28b2ef5a9, ses 12 versions ont p70 entre 0,65 et 1 (la barre est 1/12 = 0,083), et 6 ont un type perdant ;
« RETENUES : 0 », puis « ARRÊT : versions retenues [] » au passage public 48425832592 (tranches QuandJouerSabT0…T7).
La barre ne s'abaisse pas (« renforcer son talent, JAMAIS élargir la barre ni la largeur » : répétition générale,
condition E2) : la fiche fictive reçoit un TALENT PLANTÉ, un signal clairvoyant qui ne garde que les séances dont
l'achat du lendemain touche l'objectif avant le stop.
Cette épreuve courte (quelques secondes, sans chaîne) éprouve CETTE PROPRIÉTÉ, la cause du rouge : chaque séance que
rend le signal factice, rejouée par LA décision de vente du dépôt (`MODULE_POSITIONS.vendre`, R-708) sur les vrais
cours du fichier maître, sort GAGNANTE — à l'objectif — sous chacun des réglages de sortie que la chaîne de l'épreuve
décline. Ces réglages sont LUS là où ils vivent (R-708, relecteur neuf du 10-12-2026) : tp, sl, horizon et la période
dans `LIGNES_DU_TABLEAU` et `PERIODE` de l'épreuve du juge quand jouer (ce qu'écrit `fabriquer`), les sœurs par
`PREPARER_UNE_CHAINE_D_EPREUVE.listes_avec_les_soeurs` (ce qu'ajoute `tableau_avec_les_soeurs`), les marges du talent
dans `TALENT_HAUT`, `TALENT_BAS`, `TALENT_SEANCES`. Sur le signal au hasard d'avant, elle rougit.

ÉPREUVES :
  F1 chaque signal joué sort à l'objectif (motif TP ou TP_GAP), sous chaque réglage (tp × sl × horizon du tableau,
     sœurs comprises), sur toutes les valeurs du fichier maître, sur toute la PERIODE de la fiche (70 % et 30 %).
  F2 il y a des signaux : au moins 30 par réglage (sans quoi F1 serait vraie sans rien prouver).
  F3 les réglages restent dans les marges du talent : tout stop chiffré au moins aussi large que TALENT_BAS, tout
     objectif au plus TALENT_HAUT, toute durée chiffrée au moins TALENT_SEANCES (sinon le talent ne garantit rien).
SABOTAGES (« --saboter ») : ① le module d'AVANT le 10-12-2026 (tirage au hasard seul, SIGNAL_AU_HASARD) : F1 DOIT
rougir ; ② une sœur de stop plus serrée que la marge (sl « 1.5 » ajouté au tableau lu) : F3 DOIT rougir.

① RÔLE — Éprouver le talent planté du signal factice de JQUAND.
② CONTEXTE D'APPEL — À la main, ou par la certification : `python3 -B tests/EPREUVES_DU_SIGNAL_FACTICE_DE_JQUAND_Jeu_10-12-2026.py
  <racine> [--saboter]`.
③ ENTRÉE — `<racine>` : un clone ou worktree, jamais modifié.
④ CONDITIONS D'ENTRÉE — La racine porte donnees/cours_maitre.csv, programmes/MODULE_POSITIONS.py, programmes/COMMUN.py
  et tests/EPREUVES_DU_JUGE_QUAND_JOUER_Mer_02-12-2026.py.
⑤ SORTIE — UNE valeur, le code : 0 toutes vertes (sous --saboter : F1 a rougi) · 1 une rouge (sous --saboter : F1 est
  restée verte) · 2 l'épreuve n'a pas pu tourner. [rend: 1]
⑥ TRAITEMENT — lire le texte du module dans l'épreuve du juge quand jouer (une seule définition), l'exécuter dans un
  espace à part, lire les cours, appeler le signal valeur par valeur, rejouer chaque signal par `vendre`.
⑦ UNITÉ — séances, fractions du prix d'achat.
⑧ POURQUOI — R-731 (une épreuve rouge avant, verte après, avec son sabotage) ; R-732 (vraies lignes du fichier maître).
⑨ CE QUI CLOCHE — ① `vendre` est appelé sans le calendrier officiel (`seances=None`) : l'horizon se compte en lignes
  de la série ; F3 exige une durée au moins égale à TALENT_SEANCES, sans marge pour un trou de cotation. ② Les dividendes ne sont pas
  appliqués (ils baissent l'objectif et le stop ensemble). ③ L'univers est le fichier maître entier, plus large que
  celui de la fiche (AI, BNP, MC, OR, SAN, TTE) : la propriété est plus forte. ④ Ni p70 ni le tri ne sont rejoués ici
  (plus de 2 minutes) : la tranche GitHub QuandJouerSabT0…T7 et le lancement simple des deux épreuves les rejouent.
⑩ EFFET — Aucun : lit seulement.
⑪ TERMINAISON — Rend la main. [sort: oui — code]
"""
import csv
import importlib.util
import os
import sys

sys.dont_write_bytecode = True
# LE MODULE D'AVANT (jusqu'au 09-12-2026), tel qu'il était : le sabotage le remet
SIGNAL_AU_HASARD = '''import random


def signal(serie, k=3, graine=11):
    alea = random.Random(graine)
    return [{"i": i} for i in range(len(serie)) if alea.random() < 1.0 / k]
'''


def charger(chemin, nom):
    """Charge un fichier Python sous un nom. ①charger ②main ③chemin, nom ④le fichier existe ⑤UNE valeur, le module
    [rend: 1] ⑥importlib ⑦— ⑧lire les programmes de la racine reçue ⑨— ⑩exécute le module ⑪rend la main ou lève.
    [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, chemin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def series(racine, debut, fin):
    """Rend {valeur : [séances]} du fichier maître, de `debut` à `fin` (AAAA-MM-JJ). ①lire les cours ②`eprouver`
    ③la racine, deux dates ④— ⑤UNE valeur [rend: 1] ⑥csv, prix en float, tri par date ⑦euros ⑧R-732 ⑨— ⑩lit
    ⑪rend la main. [sort: non]"""
    par = {}
    with open(os.path.join(racine, "donnees", "cours_maitre.csv"), encoding="utf-8-sig", newline="") as fh:
        for l in csv.DictReader(fh):
            if debut <= l["date"] <= fin:
                par.setdefault(l["valeur"], []).append(
                    {"date": l["date"], "open": float(l["open"]), "high": float(l["high"]),
                     "low": float(l["low"]), "close": float(l["close"])})
    return {v: sorted(s, key=lambda b: b["date"]) for v, s in par.items()}


def reglages_lus(racine, e1, sl_en_plus=None):
    """Rend la liste des réglages (tp, sl, horizon) en TEXTE, tels que la chaîne de l'épreuve les décline.
    ①R-708 : lire, jamais recopier ②`eprouver` ③racine, module de l'épreuve du juge quand jouer, une valeur de sl à
    ajouter (sabotage ②) ④`LIGNES_DU_TABLEAU` porte tp, sl, horizon ⑤UNE valeur [rend: 1] ⑥les valeurs à essayer du
    tableau, passées par `listes_avec_les_soeurs`, croisées ⑦pourcents, séances ⑧relecteur neuf du 10-12-2026 ⑨—
    ⑩— ⑪rend la main ; KeyError si un paramètre manque. [sort: non]"""
    sys.path.insert(0, os.path.join(racine, "tests", "outils"))
    import PREPARER_UNE_CHAINE_D_EPREUVE as OUTIL
    listes = {p: v for p, _vf, v, _u in e1.LIGNES_DU_TABLEAU if p in ("tp", "sl", "horizon")}
    if sl_en_plus:
        listes["sl"] = listes["sl"] + ";" + sl_en_plus
    listes = OUTIL.listes_avec_les_soeurs(listes, racine)
    morceaux = {p: [x.strip() for x in listes[p].split(";") if x.strip()] for p in ("tp", "sl", "horizon")}
    return [(t, s, h) for t in morceaux["tp"] for s in morceaux["sl"] for h in morceaux["horizon"]]


def eprouver(racine, texte_du_module, e1, sl_en_plus=None):
    """Rend {épreuve : (vert, texte)}. ①F1, F2, F3 ②main ③racine, texte du module, module de l'épreuve du juge quand
    jouer, sl ajouté (sabotage ②) ④— ⑤UNE valeur [rend: 1] ⑥voir l'en-tête ⑦séances, fractions ⑧R-731, R-708 ⑨voir
    l'en-tête ⑩exécute le texte du module dans un espace à part ⑪rend la main. [sort: non]"""
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import COMMUN
    pos = charger(os.path.join(racine, "programmes", "MODULE_POSITIONS.py"), "pos_factice_jquand")
    espace = {}
    exec(compile(texte_du_module, "SIGNAL_FACTICE_DE_JQUAND.py", "exec"), espace)
    debut, fin = [x.strip() for x in e1.PERIODE.split("->")]
    cours = series(racine, debut, fin)
    reglages = reglages_lus(racine, e1, sl_en_plus)
    hors_marge = []
    for tp, sl, h in reglages:
        if float(tp) / 100 > e1.TALENT_HAUT:
            hors_marge.append("tp %s > %r" % (tp, e1.TALENT_HAUT))
        if sl != COMMUN.MOT_DU_STOP_AUCUN and float(sl) / 100 < e1.TALENT_BAS:
            hors_marge.append("sl %s plus serré que %r" % (sl, e1.TALENT_BAS))
        if h != COMMUN.MOT_DE_L_HORIZON_AUCUNE and int(h) < e1.TALENT_SEANCES:
            hors_marge.append("horizon %s < %d" % (h, e1.TALENT_SEANCES))
    perdants, comptes = {}, {}
    for tp, sl, h in reglages:
        vente = {"tp": float(tp) / 100,
                 "sl": COMMUN.STOP_AUCUN if sl == COMMUN.MOT_DU_STOP_AUCUN else float(sl) / 100,
                 "horizon": COMMUN.HORIZON_AUCUNE if h == COMMUN.MOT_DE_L_HORIZON_AUCUNE else int(h)}
        n, mauvais = 0, []
        for v, s in sorted(cours.items()):
            for sg in espace["signal"](s, k=3, graine=11):
                j = sg["i"] + 1
                if j >= len(s):
                    continue
                op = pos.vendre(s, j, vente, "vendre")
                if op is None:
                    continue
                n += 1
                if op["motif"] not in ("TP", "TP_GAP"):
                    mauvais.append("%s %s %s" % (v, s[j]["date"], op["motif"]))
        comptes[(tp, sl, h)], perdants[(tp, sl, h)] = n, mauvais
    return {
        "F1": (not any(perdants.values()),
               " · ".join("%s/%s/%s : %d hors objectif sur %d%s" % (tp, sl, h, len(perdants[(tp, sl, h)]),
                                                                    comptes[(tp, sl, h)],
                                                                    (" (ex. %s)" % perdants[(tp, sl, h)][0])
                                                                    if perdants[(tp, sl, h)] else "")
                          for tp, sl, h in reglages)),
        "F2": (min(comptes.values()) >= 30, "signaux joués par réglage : %s" % sorted(comptes.values())),
        "F3": (not hors_marge, "réglages lus (tp/sl/horizon) %s · marges du talent : objectif %r, stop %r, %d séances "
               "· hors marge : %s" % (["/".join(x) for x in reglages], e1.TALENT_HAUT, e1.TALENT_BAS,
                                      e1.TALENT_SEANCES, hors_marge or "aucun")),
    }


def main(argv):
    """Rend le code. ①enchaîner ②ligne de commande ③argv ④— ⑤UNE valeur [rend: 1] ⑥lire le module de l'épreuve du juge
    quand jouer, éprouver, sous --saboter le module d'avant ⑦— ⑧R-731 ⑨— ⑩affiche ⑪rend la main. [sort: oui — code]"""
    args = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(args) != 1 or opts not in ([], ["--saboter"]):
        print("USAGE : %s <racine> [--saboter]" % argv[0])
        return 2
    racine = os.path.abspath(args[0])
    try:
        e1 = charger(os.path.join(racine, "tests", "EPREUVES_DU_JUGE_QUAND_JOUER_Mer_02-12-2026.py"), "_jquand_f")
        if not opts:
            res = eprouver(racine, e1.TEXTE_DU_MODULE, e1)
        else:
            s1 = eprouver(racine, SIGNAL_AU_HASARD, e1)
            s2 = eprouver(racine, e1.TEXTE_DU_MODULE, e1, sl_en_plus="1.5")
    except Exception as e:      # noqa: BLE001 — l'épreuve n'a pas pu tourner : dit, code 2 (R-734)
        print("ARRÊT : l'épreuve n'a pas pu tourner : %s: %s" % (type(e).__name__, e))
        return 2
    if opts:
        m1, m2 = not s1["F1"][0], not s2["F3"][0]
        print("SABOTAGE ① (module au hasard d'avant) : F1 %s" % ("rougit — mord" if m1 else "reste VERTE — NE MORD PAS"))
        print("SABOTAGE ② (sœur de stop 1.5, plus serrée que la marge) : F3 %s"
              % ("rougit — mord" if m2 else "reste VERTE — NE MORD PAS"))
        return 0 if m1 and m2 else 1
    for k, (ok, t) in res.items():
        print("%s %s %s" % ("VERT " if ok else "ROUGE", k, t))
    return 0 if all(ok for ok, _t in res.values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
