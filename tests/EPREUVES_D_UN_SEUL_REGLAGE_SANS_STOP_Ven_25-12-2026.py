#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_D_UN_SEUL_REGLAGE_SANS_STOP_Ven_25-12-2026.py — Ven 25-12-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Une grille d'UN SEUL réglage, vendue sur signal, sans stop ni durée (la règle du livre de Connors, A-1656),
traverse-t-elle TOUTE la chaîne, et sa fiche complète sort-elle avec tous ses chiffres, retenue ou non ? Joué en vrai, par les
vrais programmes, dans deux MONDES FABRIQUÉS : l'un où les baisses se rattrapent (la règle gagne), l'autre au hasard (elle
perd ses frais). AUCUN VRAI COURS : du fichier des 20 ans, seuls restent les noms, les jours de cotation, les trous et les
grandes divisions d'actions ; chaque prix est tiré au sort. AUCUNE STRATÉGIE RÉELLE N'EST JOUÉE.

USAGE
    python3 -B tests/EPREUVES_D_UN_SEUL_REGLAGE_SANS_STOP_Ven_25-12-2026.py <racine> [--saboter] [--a-date-fixe | --a-prix-fixe]
        --a-date-fixe : les mêmes cas avec la vente à date fixe « sans objectif » (C-102, A-1666, 27-12-2026), à la place de la vente
        sur signal ; à la main, la nuit ne la joue pas (elle n'a pas la place)
        --a-prix-fixe : de même avec l'ACHAT à prix fixé (C-105, A-1666, 27-12-2026). Le jour au hasard n'y est pas mesuré, tant que la
        façon de tirer n'est pas décidée : le tri doit écarter la règle en le DISANT, même dans le monde gagnant ; à la main aussi

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main ; par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée.
④ CONDITIONS D'ENTRÉE — git ; 1 Go libre dans /dev/shm (ou le dossier temporaire).
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 un cas tombe ou un sabotage ne mord pas · 2 usage.
⑥ TRAITEMENT — le monde gagnant, par la commande unique jouée ici, puis les deux témoins ; le monde perdant, comme sur GitHub : le lanceur calcule les tranches et écrit la commande · la machine
  « GitHub » joue la tranche générique · le centre prépare, décline, rassemble, assemble, trie · la fiche · le carnet (dépôt jetable) ·
  le séquenceur y reconnaît la fiche. Puis, avec --saboter, deux réparations du même jour retirées une à une.
⑦ UNITÉ — euros ; pourcents ; tout est inventé.
⑧ POURQUOI — Promis à Jean-Luc le 25-12-2026. Le premier passage de cette épreuve a trouvé trois arrêts que rien n'annonçait :
  le calibrage refusé faute de stop, p70 jamais mesurée à une version, une seule tranche refusée par la machine.
⑨ CE QUI CLOCHE — ⓪ Constaté le 25-12-2026, non éprouvé ici : après un jeu sur GitHub, la sortie de JOUER ne revenait pas et
  l'étape ④ s'arrêtait ; réparé le 31-12-2026, éprouvé par tests/EPREUVES_DE_DECOUPER_LA_MOULINETTE_Ven_27-11-2026.py (D19 à D25). ① Les empreintes du fichier de cours et du manque figé sont recalées DANS LA COPIE, sinon les gardes du
  circuit refusent, à raison, un fichier changé. ② L'étape ④ S'ARRÊTE pour une version sans stop dès qu'un cours manque
  pendant une position (A-1388) : l'épreuve le constate, elle ne le répare pas. ③ L'examen final n'est pas joué.
⑩ EFFET — Dossiers temporaires, effacés.
⑪ TERMINAISON — chaque programme est borné à 1 200 s. [sort: oui — code]
"""
import concurrent.futures
import csv
import hashlib
import importlib.util
import math
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
SID, ESSAI = "ESSAI-UN-SEUL-REGLAGE", "E01"
# la fiche recopiée, et ce que la fiche complète doit en dire
MERE, DIT, AUTRE = ("CONNORS-TROIS-BAISSES-LIVRE", "Vendu à la date prévue", {"reglages_signal": '{"baisses": 6}'}) if "--a-date-fixe" in sys.argv else (
    "CONNORS-RSI2-LIVRE", "Vendu sur le signal", {})
PRIX_FIXE = "--a-prix-fixe" in sys.argv
if PRIX_FIXE:   # 1 % et non 5 % : dans ces mondes inventés, bien plus calmes que la Bourse, 5 % n'achèterait presque jamais
    MERE, DIT, AUTRE = "CONNORS-BAISSE-DE-PLUS-LIVRE", "Vendu à la date prévue", {"entree": "prix fixé 1 % sous la clôture"}
# SIX baisses et non trois : à trois, plus de 20 000 achats, et le contrôle du jour au hasard ne trouve plus de jours libres (« grappe non
# placée faute d'actions permises », mesuré ici le 27-12-2026 sur cours inventés). C'est une limite du contrôle, pas de la vente.
JV = "programmes/JOUER_LES_VERSIONS.py"
SABOTAGES = {   # nom : (fichier, texte visé, remplaçant, le cas qui doit tomber, le monde gagnant ?)
    "S1 le calibrage refuse encore une fiche sans stop": (JV, "sans_stop = p.returncode == 1 and", "sans_stop = False and", "M1", False),
    "S2 p70 encore vide à une version": (JV, "1.0 / n_versions if n_versions > 1", "1.0 / n_versions if n_versions > 0", "M3", True),
}
if PRIX_FIXE:   # relecture du 27-12-2026, D3 : sans l'achat de la fiche, le hasard serait tiré à l'ouverture, en silence
    SABOTAGES = {"S3 le jour au hasard de la moulinette oublie le prix fixé": (JV, "achat=J.achat_de_la_fiche(fusion))", "achat=None)", "M3", True)}


def charger(nom, chemin):
    """Charge un programme par son chemin. [rend: 1] ①–⑪ : outil ; exécute son code de tête ; rend la main. [sort: non]"""
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def fabriquer(racine, d, COMPO, cours, gagnant, sabotage):
    """Fabrique la copie jetable et son monde. [rend: rien]

    ①–⑪ : ③ `COMPO` : l'épreuve de la composition du jour (sa copie par liens, R-708) ; `cours` : le chemin du fichier des
    20 ans ; `gagnant` : le monde ; `sabotage` ou None · ⑥ programmes copiés, données liées ; la fiche MERE recopiée sous SID
    et son tableau validé ; les prix tirés au sort, graine fixe ; les deux empreintes recalées ; le sabotage · ⑧ Une vraie
    grande division garde son saut : la garde de nature du fichier la cherche · ⑩ écrit sous `d` · ⑪ lève LookupError si le
    sabotage ne trouve pas son texte une fois. [sort: non]"""
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(d, "programmes"), ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copyfile(os.path.join(racine, "emp.py"), os.path.join(d, "emp.py"))
    os.makedirs(os.path.join(d, "tests"))
    os.symlink(os.path.join(racine, "tests", "temoins"), os.path.join(d, "tests", "temoins"))      # le calibrage des témoins
    for x in ("donnees", "temoins", "etudes", "gouvernance"):
        os.makedirs(os.path.join(d, x))
        for e in os.listdir(os.path.join(racine, x)):
            os.symlink(os.path.join(racine, x, e), os.path.join(d, x, e))
    registre = COMPO.materialiser(d, COMPO.REGISTRE)
    with open(registre, encoding="utf-8-sig", newline="") as fh:
        lignes = list(csv.DictReader(fh))
    with open(registre, "a", encoding="utf-8", newline="") as fh:
        csv.DictWriter(fh, list(lignes[0])).writerow(dict([l for l in lignes if l["id"] == MERE][-1], id=SID, nom="FICTIVE", note="épreuve", **AUTRE))
    COMPO.OUTIL.fige_du_contrat_en_vrai(d, racine)
    tableau = "donnees/combinatoires/VARIABLES_DE_DECLINAISON_%s_%s.csv"
    with open(os.path.join(racine, tableau % (MERE, ESSAI)), encoding="utf-8", newline="") as fh:
        regles = list(csv.DictReader(fh))
    COMPO.materialiser(d, COMPO.VOISINAGE)          # donnees/combinatoires devient un vrai dossier
    with open(os.path.join(d, tableau % (SID, ESSAI)), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, list(regles[0]))
        w.writeheader()
        w.writerows(dict(l, **({"valeur_fiche": AUTRE["entree"], "valeurs_a_essayer": AUTRE["entree"]} if PRIX_FIXE and l["parametre"] == "entree" else {}),
                         strategie=SID, valide_par="Jean-Luc le 27-12-2026" if l["jouable"] == "OUI" else "") for l in regles)
    r, etats = random.Random(5), {}
    f = COMPO.materialiser(d, cours)
    with open(os.path.join(racine, cours), encoding="utf-8", newline="") as e, open(f, "w", encoding="utf-8", newline="") as s:
        lus = csv.DictReader(e)
        w = csv.DictWriter(s, lus.fieldnames, lineterminator="\n")
        w.writeheader()
        for l in lus:
            vrai = math.log(float(l["close"]))
            fond, ecart, veille, vrai_veille = etats.get(l["valeur"], (vrai, 0.0, vrai, vrai))
            if abs(vrai - vrai_veille) > .25:       # une grande division d'actions : son saut, et rien d'autre du vrai cours
                fond, veille = fond + vrai - vrai_veille, veille + vrai - vrai_veille
            fond += .0004 + r.gauss(0, .001 if gagnant else .013)
            ecart = .5 * ecart + r.gauss(0, .02) if gagnant else 0.0
            c, o = fond + ecart, veille + r.gauss(0, .002)
            etats[l["valeur"]] = (fond, ecart, c, vrai)
            prix = {"open": o, "high": max(o, c) + abs(r.gauss(0, .003)), "low": min(o, c) - abs(r.gauss(0, .003)), "close": c}
            w.writerow(dict(l, **{k: "%.4f" % math.exp(x) for k, x in prix.items()}))
    sha = lambda chemin: hashlib.sha256(open(chemin, "rb").read()).hexdigest()
    contrat = COMPO.materialiser(d, COMPO.CONTRAT)
    figes = [os.path.join("temoins", n) for n in sorted(os.listdir(os.path.join(racine, "temoins")))
             if n.startswith("MANQUE_FIGE") or n == os.path.basename(cours)[:-4] + "_MANIFESTE.json"]
    paires = [(sha(os.path.join(racine, cours)), sha(f))]
    for rel in figes + ["programmes/CONTRATS_DES_FICHIERS.py"]:
        g = contrat if rel.startswith("programmes") else COMPO.materialiser(d, rel)
        with open(g, encoding="utf-8") as fh:
            t = fh.read()
        for avant, apres in paires:
            t = t.replace(avant, apres).replace(avant[:16], apres[:16])
        with open(g, "w", encoding="utf-8") as fh:
            fh.write(t)
        paires.append((sha(os.path.join(racine, rel)), sha(g)))
    if sabotage:
        motif = COMPO.remplacer_une_fois(os.path.join(d, sabotage[0]), sabotage[1], sabotage[2])
        if motif:
            raise LookupError(motif)


# LE PROGRAMME DES TÉMOINS SUR UN INDICE INVENTÉ : mêmes dates, prix au hasard, graine fixe. AUCUN VRAI COURS. Le 25-12-2026 vers
# 17h11, l'auteur avait oublié l'indice : le témoin 1 a tourné une fois sur le vrai. Le fichier lui-même ne peut pas être
# remplacé : il date aussi les types de marché, et le jeu s'arrête.
TEMOIN_SUR_UN_INDICE_INVENTE = """
import math, random, sys
sys.path.insert(0, "programmes")
import MESURER_LE_TEMOIN_COMME_LE_LIVRE as M
vrai = M.clotures_de_l_indice
def invente(racine, fin):
    jours, r, x, prix = vrai(racine, fin)[0], random.Random(7), math.log(1000.0), []
    for _ in jours:
        x += .0003 + r.gauss(0, .01)
        prix.append(round(math.exp(x), 2))
    return jours, prix
M.clotures_de_l_indice = invente
sys.exit(M.main(["temoin"] + sys.argv[1:]))
"""


def passage(racine, gagnant, sabotage=None):
    """Joue un monde de bout en bout ; rend {cas : (vert, détail)}. [rend: 1]

    ①–⑪ : ③ `sabotage` : (fichier, texte, remplaçant, cas) ; le passage s'arrête alors au tri · ⑥ voir ⑥ de l'en-tête ; un cas
    qui lève est rouge, les suivants ne sont pas joués · ⑩ dossier temporaire effacé · ⑪ rend la main. [sort: non]"""
    retenu = gagnant and not PRIX_FIXE      # à prix fixé, le tri ne retient rien : le jour au hasard n'est pas mesuré
    d = tempfile.mkdtemp(prefix="un_seul_reglage_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    copie, res = os.path.join(d, "copie"), {}
    os.makedirs(copie)
    prog = lambda nom: os.path.join(copie, "programmes", nom)

    def py(nom, *args):
        """Lance un programme de la copie ; rend (code, sortie). [rend: 2] ①–⑪ : outil ; borné à 1 200 s. [sort: non]"""
        p = subprocess.run([sys.executable, "-B", prog(nom), *args], capture_output=True, text=True, timeout=1200, cwd=copie)
        return p.returncode, p.stdout + p.stderr

    def lire(chemin):
        """Rend les lignes d'un CSV. [rend: 1] ①–⑪ : outil ; lit. [sort: non]"""
        with open(chemin, encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(fh))
    ench = lambda *a: py("ENCHAINER_LA_MOULINETTE.py", copie, SID, ESSAI, *a)
    try:
        COMPO = charger("compo_" + os.path.basename(d), os.path.join(ICI, "EPREUVES_DE_LA_MOULINETTE_SUR_LA_COMPOSITION_DU_JOUR_Mer_02-12-2026.py"))
        with open(os.path.join(racine, "programmes", "PREPARER_LA_MOULINETTE_D_ESSAI.py"), encoding="utf-8") as fh:
            cours = re.search(r'^COURS_DES_VINGT_ANS = "([^"]+)"', fh.read(), re.M).group(1)
        fabriquer(racine, copie, COMPO, cours, gagnant, sabotage)
        ch = os.path.join(copie, "CHAINE_%s_%s" % (SID, ESSAI))
        L = charger("lanceur_" + os.path.basename(d), os.path.join(ICI, "EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py"))
        L._outil_garde.accord_hors_github([(SID, ESSAI)])   # l'accord hors de GitHub, factice, pour CETTE fiche factice (A-1696)
        clone = L.carnet_d_epreuve(os.path.join(d, "banc"))
        L.poser_la_fiche_de_l_idee(copie, SID)      # stratégie inventée : le lanceur exige sa fiche (26-12-2026)
        shutil.copyfile(os.path.join(copie, *COMPO.REGISTRE.split("/")), os.path.join(clone, *COMPO.REGISTRE.split("/")))
        carnet = lambda *a: py("TENIR_LE_CARNET_DES_RESULTATS.py", clone, *a)
        tableau = lambda: lire(os.path.join(ch, "e2", "RESULTATS_%s_%s.csv" % (SID, ESSAI)))[0]
        base = os.path.join(ch, "FICHE_%s_%s" % (SID, ESSAI))

        def la_fiche():
            """Juge la fiche complète ; rend (vert, détail). [rend: 2] ①–⑪ : outil ; lit ; rend la main. [sort: non]"""
            with open(base + ".txt", encoding="utf-8") as a, open(base + "_DETAIL.txt", encoding="utf-8") as b:
                court, detail = a.read(), b.read()
            vides = [sorted(c for c, x in l.items() if x == "") for l in lire(base + ".csv")]
            permis = {"rang_du_choix", "creux_1_sur_20_sur_5_ans_eur", "jours_plus_long_creux_rattrape", "jours_du_creux_en_cours", "creux_en_cours_eur",
                      "jours_pour_atteindre_l_objectif", "jours_pour_atteindre_l_objectif_moyenne", "jours_pour_atteindre_l_objectif_9_sur_10", "candidates_a_la_preselection"}
            limites = "Vos limites"
            if PRIX_FIXE:   # une position n'est pas mesurée (relecture du 27-12-2026, D1) : la raison à la place du nombre, le reste vide, aucun chiffre au texte
                raison = "non mesuré : achat à prix fixé, la veille on ne sait pas quels ordres passeront"
                une = [l for l in lire(base + ".csv") if l["operations"] == raison]
                depart = lire(os.path.join(ch, "FOURCHETTE_%s_%s.csv" % (SID, ESSAI)))
                if not (len(une) == 1 and une[0]["comptabilite"] == "un_jeton" and not une[0]["gain_net_par_an_eur"] and len(depart) == 2 and {l[c] for l in depart for c in ("mauvais_eur", "normal_eur", "bon_eur", "departs_perdants_pct")} == {raison}
                        and all("2. UNE POSITION À LA FOIS — non mesuré." in x and not any(y in x for y in ("aurait vécu", "Selon le jour où", "Vos limites", "Limites de Jean-Luc")) for x in (court, detail))):
                    return False, (une, depart, court[-1500:])
                vides, limites = [v for v, l in zip(vides, lire(base + ".csv")) if l["operations"] != raison] * 2, "EN CLAIR"
            # la raison ne se redit pas si la fiche vient de la donner (`decision_sans_redite`, 29-12-2026) ; elle doit alors être dite AVANT
            dite = "pas retenu, pour la raison ci-dessus." if "pas retenu, pour la raison ci-dessus." in court and "ne prouve rien.\n" in court[:court.find(
                "Décision du tri")] else "pas retenu, parce qu"
            return (-1 < court.find("1. TOUS LES SIGNAUX") < court.find("Décision du tri, avec tous les signaux : %s" % ("retenu." if retenu else dite)) < court.find("2. UNE POSITION") < court.find(limites)
                    and ("il est retenu" if retenu else "il n'est pas retenu") in court and "bjectif" not in court + detail and "None" not in court + detail
                    and ("non mesuré" in court) == PRIX_FIXE and (not PRIX_FIXE or "seulement si le cours descend 1 % sous la clôture de la veille" in court and "seulement si le cours descend 1 %" in detail) and len(vides) == 2 and not set().union(*vides) - permis and DIT in detail), (court[400:], vides)
        if gagnant and not sabotage:
            # LE CHEMIN DU 25-12-2026 : une seule commande, hors GitHub par l'exception dite, rangée au carnet
            code, s = py("LANCER_UNE_STRATEGIE.py", copie, SID, ESSAI, "--tranches=1", "--carnet=" + clone)
            # À DATE FIXE, l'étape ④ s'arrête (⑨ ② de l'en-tête) : on détient plus souvent une action le jour où un cours manque. Accepté pour
            # cette seule raison, lue par la fonction du circuit (R-708) ; tout autre arrêt est rouge.
            textes = [open(os.path.join(p, f), encoding="utf-8", errors="replace").read() for p, _s, fs in os.walk(ch) for f in fs if f.endswith(".txt") or "sortie" in f] if code else []
            sys.path.insert(0, os.path.join(racine, "programmes"))
            import JOUER_LES_VERSIONS as JVE
            attendu = 1 if any(JVE.seul_empechement_sans_stop(t, SID + "-%s-0001" % ESSAI) for t in textes) and AUTRE else 0
            res["N1 une seule commande, jouée ici : du tableau validé au carnet, fiche imprimée"] = (code == attendu and "FICHE — FICTIVE" in s, (code, "arrêt ④ faute de stop : %s" % bool(attendu), s[-900:] if code != attendu else ""))
            res["N2 la fiche complète, tous ses chiffres, %s" % ("retenue" if retenu else "écartée faute de jour au hasard, et elle le dit")] = la_fiche()
            r, f = tableau(), os.path.join(d, "temoins.csv")
            q = subprocess.run([sys.executable, "-B", "-c", TEMOIN_SUR_UN_INDICE_INVENTE, copie, ch, "--sortie=" + f], capture_output=True,
                               text=True, timeout=1200, cwd=copie)
            code, s = q.returncode, q.stdout + q.stderr
            if PRIX_FIXE:   # ces témoins ne savent pas jouer un prix fixé : refusés par leur nom, rien d'écrit
                res["N3 les témoins refusent, en le nommant"] = (code == 2 and "achat à prix fixé" in s and not os.path.exists(f), (code, s[-300:]))
                controle, encore = carnet("--controler"), py("LANCER_UNE_STRATEGIE.py", copie, SID, ESSAI, "--tranches=1", "--carnet=" + clone)
                res["N4 le carnet : le résultat et la fiche ; relancée, la commande ne rejoue rien"] = (
                    controle[0] == 0 and "0 défaut(s), 0 lancement(s)" in controle[1] and encore[0] == attendu, (controle[1][-200:], encore[0], encore[1][-200:]))
                return res
            l = lire(f) if code == 0 else []
            tous = [x for x in l if x["comptabilite"] == l[1]["comptabilite"]]
            par = {(x["temoin"][:8], x["frais_comptes"][:4], x["comptabilite"]): x for x in l}
            sans, avec = [[x for x in tous if x["temoin"].startswith("témoin 1") and x["frais_comptes"].startswith(k)] for k in ("sans", "frais")]
            actions = [x for x in tous if x["temoin"].startswith("témoin 2")]
            ok = code == 0 and len(l) == len(par) == 6 and {x["nature"] for x in l} == {"TÉMOIN, JAMAIS RETENU"} and len(sans) == len(avec) == len(actions) == 1 \
                and sans[0]["operations"] == avec[0]["operations"] and float(sans[0]["gain_net_total_eur"]) > float(avec[0]["gain_net_total_eur"]) \
                and abs(int(float(actions[0]["operations"])) - int(r["operations_70"])) < .1 * int(r["operations_70"]) \
                and all(x["periode_fin"] < r["frontiere_70_30"] and x["taux_reussite_pct"] and x["gain_net_par_an_eur"] for x in l)
            res["N3 les deux témoins, six mesures, mêmes indicateurs, coupés avant l'examen"] = (ok, [(x["temoin"][:9], x["frais_comptes"][:10], x["comptabilite"], x["operations"], x["taux_reussite_pct"][:5]) for x in l] or s[-900:])
            range_, controle, encore = carnet("--temoin", f), carnet("--controler"), py("LANCER_UNE_STRATEGIE.py", copie, SID, ESSAI, "--tranches=1", "--carnet=" + clone)
            res["N4 le carnet : le résultat, la fiche et les témoins ; relancée, la commande ne rejoue rien"] = (
                range_[0] == 0 and controle[0] == 0 and "0 défaut(s), 0 lancement(s)" in controle[1] and encore[0] == attendu and len(lire(os.path.join(ch, "e2", "RESULTATS_%s_%s.csv" % (SID, ESSAI)))) == 1,
                (range_[1][-300:], controle[1][-200:], encore[0], encore[1][-200:]))
            return res
        # la machine « GitHub » : la commande écrite par le lanceur, la tranche générique, un bloc rendu
        ecrit = subprocess.run([sys.executable, "-B", "-c", (
            "import sys; sys.path.insert(0, 'programmes'); import LANCER_UNE_STRATEGIE as L; L.compter_les_versions = lambda ch: 1; "
            "n = L.nombre_de_tranches('x', 64)[0]; L.fixer_la_strategie_a_jouer('.', %r, %r, n, False); print(n)" % (SID, ESSAI))],
            capture_output=True, text=True, cwd=copie, timeout=120)
        n = ecrit.stdout.strip().splitlines()[-1:] or [ecrit.stderr[-300:]]
        code, bloc = py("DECOUPER_LA_MOULINETTE.py", "tranche-generique", copie, "0", "64")
        sortie = os.path.join(ch, "e2", "sortie_0.txt")
        with open(sortie, encoding="utf-8") if os.path.exists(sortie) else open(os.devnull, encoding="utf-8") as fh:
            texte = fh.read()
        sans_pire = "LE JUGE REND 1 POUR LA FICHE" in texte     # le monde perdant doit contenir ce cas, sinon il ne prouve rien
        res["M1 le lanceur demande une tranche, la machine la joue sans stop ni durée"] = (
            n == ["1"] and code == 0 and (gagnant or sans_pire), "tranches %s, code %d, test du pire impossible : %s %s" % (n, code, sans_pire, texte[-400:] if code else ""))
        if code:
            return res
        os.rename(ch, os.path.join(d, "chaine_de_la_machine"))
        f_bloc = os.path.join(d, "bloc.txt")
        with open(f_bloc, "w", encoding="utf-8") as fh:
            fh.write(bloc)
        codes = [ench("preparer")[0], ench("decliner")[0], py("DECOUPER_LA_MOULINETTE.py", "rassembler", copie, SID, ESSAI, "1", f_bloc)[0],
                 ench("assembler")[0]]
        tri = ench("trier")
        codes.append(tri[0])
        r = lire(os.path.join(ch, "e2", "RESULTATS_%s_%s.csv" % (SID, ESSAI)))
        retenues = [l["id_version"] for l in lire(os.path.join(ch, "e3", "TRI_%s_%s.csv" % (SID, ESSAI)))]
        res["M2 préparer, décliner, rassembler, trier : une version, un verdict du tri"] = (
            codes == [0] * 5 and len(r) == 1 and len(retenues) == int(retenu) and "UNE SEULE VERSION ESSAYÉE" in tri[1], (codes, len(r), retenues, tri[1][-300:]))
        r = r[0]
        if PRIX_FIXE:
            import_ = subprocess.run([sys.executable, "-B", "-c", "import sys; sys.path.insert(0, 'programmes'); import COMMUN, MODULE_JUGEMENT as J; print(COMMUN.MOTIF_PRIX_FIXE_SANS_HASARD); print(J.PRIX_FIXE_NE_PROUVE_RIEN)"], capture_output=True, text=True, cwd=copie, timeout=60)
            # A-1668 (28-12-2026) : la part « jour » dit que ce contrôle ne prouve rien ; « action » et « revente », tirées, gardent leur raison
            motif, du_jour = ([x[:100] for x in import_.stdout.strip().splitlines()] + ["", ""])[:2]
            vu = {c: r[c] for c in r if c in ("p70", "p_hasard_70", "tirages_hasard_70", "operations_70", "raison_e4_2_70", "types_perdants_70") or "action" in c or "revente" in c or "origine" in c}
            res["M3 à prix fixé : p70, types de marché et revente au hasard mesurés ; jour et action au hasard vides, la raison écrite"] = (
                bool(r["p70"] and r["types_perdants_70"]) and not r["p_hasard_70"] and motif and du_jour and du_jour in r["raison_e4_2_70"] and int(r["operations_70"]) > 500
                and (float(r["gain_net_euros_70"]) > 0) == gagnant and any("revente" in c and x for c, x in vu.items()) and any(motif in str(x) for c, x in vu.items() if "raison" in c and c != "raison_e4_2_70"), vu)
        else:
            res["M3 le tableau : p70, jour au hasard et types de marché mesurés"] = (
            all(r[c] for c in ("p70", "p_hasard_70", "tirages_hasard_70", "types_perdants_70")) and not r["raison_e4_2_70"]
            and int(r["operations_70"]) > 500 and (float(r["gain_net_euros_70"]) > 0) == gagnant, {c: r[c] for c in ("p70", "p_hasard_70", "operations_70", "raison_e4_2_70")})
        if sabotage:
            return res
        code, s = py("FAIRE_LA_FICHE_COMPLETE.py", copie, ch)
        ok, det = la_fiche()
        res["M4 la fiche complète, tous ses chiffres, %s" % ("retenue" if retenu else "rien de retenu")] = (code == 0 and ok, (code, det))
        # le carnet et le séquenceur, sur un dépôt jetable
        range_, fiche, controle = carnet("--importer", ch), carnet("--ajouter-la-fiche", ch), carnet("--controler")
        vu = subprocess.run([sys.executable, "-B", "-c", "import sys; sys.path.insert(0, 'programmes'); import ENCHAINER_LES_STRATEGIES as S; "
                             "h = S.K.sommet(sys.argv[1]); print(len(S.avec_fiche(sys.argv[1], h)))", clone], capture_output=True, text=True, cwd=copie, timeout=120)
        res["M5 le carnet range le résultat et la fiche ; le séquenceur la reconnaît"] = (
            (range_[0], fiche[0], controle[0]) == (0, 0, 0) and "0 défaut(s), 0 lancement(s)" in controle[1] and vu.stdout.strip() == "1",
            (range_[1][-300:], fiche[1][-200:], controle[1][-200:], vu.stdout, vu.stderr[-200:]))
    except Exception as e:  # noqa: BLE001 — un cas qui lève est un rouge, nommé
        res["ARRÊT"] = (False, "%s : %s" % (type(e).__name__, str(e)[:600]))
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return res


def main(argv):
    """La ligne de commande. [rend: 1] ①–⑪ : voir USAGE et ⑤ de l'en-tête. [sort: non]"""
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1 or set(argv[1:]) - set(pos) - {"--saboter", "--a-date-fixe", "--a-prix-fixe"} or PRIX_FIXE and "--a-date-fixe" in argv:
        print(__doc__)
        return 2
    racine, mauvais = os.path.abspath(pos[0]), []
    with concurrent.futures.ThreadPoolExecutor(2) as deux:
        mondes = {"monde gagnant": deux.submit(passage, racine, True), "monde perdant": deux.submit(passage, racine, False)}
        sabotes = {n: deux.submit(passage, racine, s[4], s) for n, s in SABOTAGES.items()} if "--saboter" in argv else {}
        for monde, f in mondes.items():
            for nom, (ok, det) in f.result().items():
                print("  %s %s, %s — %s" % ("VERT " if ok else "ROUGE", monde, nom, str(det)[:300 if ok else 5000]), flush=True)
                mauvais += [] if ok else [nom]
        for nom, f in sabotes.items():
            rouges = [n.split()[0] for n, (ok, _d) in f.result().items() if not ok]
            mord = SABOTAGES[nom][3] in rouges
            print("  %s %s — %s" % ("MORD       " if mord else "NE MORD PAS", nom, " · ".join(rouges)), flush=True)
            mauvais += [] if mord else [nom]
    print("VERDICT : %s" % ("conforme" if not mauvais else "NON CONFORME %s" % mauvais))
    return 1 if mauvais else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
