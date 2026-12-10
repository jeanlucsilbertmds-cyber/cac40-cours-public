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
cours du fichier maître, sort GAGNANTE — à l'objectif — sous chacun des quatre réglages de sortie que la chaîne de
l'épreuve décline (stop 2,5 % ou sans stop ; durée 20 ou « aucune »). Sur le signal au hasard d'avant, elle rougit.

ÉPREUVES :
  F1 chaque signal joué sort à l'objectif (motif TP ou TP_GAP), sous les quatre réglages, sur toutes les valeurs du
     fichier maître de 2024-01-02 à la frontière 70/30 de la fiche (2025-12-23).
  F2 il y a des signaux : au moins 30 par réglage (sans quoi F1 serait vraie sans rien prouver).
SABOTAGE (« --saboter ») : le module d'AVANT le 10-12-2026 (tirage au hasard seul, SIGNAL_AU_HASARD) : F1 DOIT rougir.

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
  de la série ; le signal ne garde que des sorties en 15 séances au plus, loin de 20. ② Les dividendes ne sont pas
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
DEBUT, FRONTIERE = "2024-01-02", "2025-12-23"
REGLAGES = (("0.025", "20"), ("0.025", "aucune"), ("sans stop", "20"), ("sans stop", "aucune"))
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


def series(racine):
    """Rend {valeur : [séances]} du fichier maître, du DEBUT à la FRONTIERE. ①lire les cours ②main ③la racine ④—
    ⑤UNE valeur [rend: 1] ⑥csv, prix en float, tri par date ⑦euros ⑧R-732 ⑨— ⑩lit ⑪rend la main. [sort: non]"""
    par = {}
    with open(os.path.join(racine, "donnees", "cours_maitre.csv"), encoding="utf-8-sig", newline="") as fh:
        for l in csv.DictReader(fh):
            if DEBUT <= l["date"] <= FRONTIERE:
                par.setdefault(l["valeur"], []).append(
                    {"date": l["date"], "open": float(l["open"]), "high": float(l["high"]),
                     "low": float(l["low"]), "close": float(l["close"])})
    return {v: sorted(s, key=lambda b: b["date"]) for v, s in par.items()}


def eprouver(racine, texte_du_module):
    """Rend {épreuve : (vert, texte)}. ①F1, F2 ②main ③racine, texte du module ④— ⑤UNE valeur [rend: 1] ⑥voir l'en-tête
    ⑦séances ⑧R-731 ⑨voir l'en-tête ⑩exécute le texte du module dans un espace à part ⑪rend la main. [sort: non]"""
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import COMMUN
    pos = charger(os.path.join(racine, "programmes", "MODULE_POSITIONS.py"), "pos_factice_jquand")
    espace = {}
    exec(compile(texte_du_module, "SIGNAL_FACTICE_DE_JQUAND.py", "exec"), espace)
    cours = series(racine)
    perdants, comptes = {}, {}
    for sl, h in REGLAGES:
        vente = {"tp": 0.04, "sl": COMMUN.STOP_AUCUN if sl == "sans stop" else float(sl),
                 "horizon": COMMUN.HORIZON_AUCUNE if h == "aucune" else int(h)}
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
        comptes[(sl, h)], perdants[(sl, h)] = n, mauvais
    return {
        "F1": (not any(perdants.values()),
               " · ".join("%s/%s : %d hors objectif sur %d%s" % (sl, h, len(perdants[(sl, h)]), comptes[(sl, h)],
                                                                   (" (ex. %s)" % perdants[(sl, h)][0])
                                                                   if perdants[(sl, h)] else "")
                          for sl, h in REGLAGES)),
        "F2": (min(comptes.values()) >= 30, "signaux joués par réglage : %s" % sorted(comptes.values())),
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
        texte = SIGNAL_AU_HASARD if opts else e1.TEXTE_DU_MODULE
        res = eprouver(racine, texte)
    except Exception as e:      # noqa: BLE001 — l'épreuve n'a pas pu tourner : dit, code 2 (R-734)
        print("ARRÊT : l'épreuve n'a pas pu tourner : %s: %s" % (type(e).__name__, e))
        return 2
    for k, (ok, t) in res.items():
        print("%s %s %s" % ("VERT " if ok else "ROUGE", k, t))
    if opts:
        mord = not res["F1"][0]
        print("SABOTAGE (module au hasard d'avant) : F1 %s" % ("rougit — mord" if mord else "reste VERTE — NE MORD PAS"))
        return 0 if mord else 1
    return 0 if all(ok for ok, _t in res.values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
