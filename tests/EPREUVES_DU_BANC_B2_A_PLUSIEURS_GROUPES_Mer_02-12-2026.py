#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_BANC_B2_A_PLUSIEURS_GROUPES_Mer_02-12-2026.py — Mer 02-12-2026 (Paris). SIMULATION UNIQUEMENT : des
stratégies FICTIVES dans un marché FICTIF ; aucun cours réel n'est lu pour jouer, aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — Au banc B1, les 16 versions d'une idée forment toujours UN groupe : le Sharpe dégonflé des auteurs
(N = nombre de groupes) y a joué N = 1, sans dégonfler (lot SHARPE, 02-12-2026). Jean-Luc, 02-12-2026 à 15h04 : « Pour
choisir entre les deux, il faut que les deux étaient bien testés ». Le banc B2 (mode `--banc=B2` de
programmes/BANC_DES_STRATEGIES_SIMULEES.py) donne à chaque idée des FAMILLES qui diffèrent vraiment. Ces épreuves
vérifient une PROPRIÉTÉ chacune ; `--saboter` fausse ce que chacune teste et exige qu'elle ROUGISSE.

① RÔLE — Éprouver le banc B2 avant de l'envoyer sur GitHub (A-1095, A-1152, A-1094).
② CONTEXTE D'APPEL — `python3 -B tests/EPREUVES_DU_BANC_B2_A_PLUSIEURS_GROUPES_Mer_02-12-2026.py <racine> [--saboter]`.
③ ENTRÉE — La racine d'un dépôt ou d'une copie ; `--saboter`.
④ CONDITIONS D'ENTRÉE — numpy ; la racine porte programmes/, donnees/, gouvernance/REGISTRE_REGLES.md et
  etudes/R505_V2/preuves/REFK/REFERENCES_DU_CALIBRAGE_REFK.json.
⑤ SORTIE — Le code : 0 tout vert (et, avec --saboter, chaque sabotage a fait rougir son épreuve) · 1 sinon · 2 ligne
  de commande fausse. Une ligne VERT/ROUGE par cas.
⑥ TRAITEMENT — E1 « toutes les valeurs, tous les jours » rend les signaux de B1 au bit près · E2 les familles : nombre
  tiré dans la liste, 16 versions chacune, signaux dans l'univers ET les jours permis de la famille · E3 une idée B2
  réduite : N employé par le Sharpe dégonflé des auteurs = nombre de groupes, pour chaque version jugée, et au moins
  un N > 1 · E4 l'assemblage : verdict « AGIT » sur l'idée réelle, « N'AGIT PAS » quand N vaut 1 partout ; la
  référence du calibrage est lue au fichier REFK (vraie ligne, R-732) · E5 la ligne de commande (banc inconnu → 2 ;
  assemblage d'une idée à N = 1 → 1). Sabotages : S1 « jours permis ignorés » (E2) · S2 « N forcé à 1 » dans
  MODULE_SHARPE_DEGONFLE (E3) · S3 « verdict toujours AGIT » (E4) · S4 « référence écrite en dur » (E4) · E6 (A-1395) les vraies preuves B2 T0 à T3, sans
  « dsr_a1239 », font REFUSER l'assemblage (B2 et B1) · S5 « colonne absente comptée non PASSE » (E6) · E7 (défaut
  D3, 11-12-2026) le verdict lit le N du calcul affiché (« n_a1239 ») quand les deux N diffèrent · S6 « verdict calculé
  sur n_auteurs » (E7).
⑦ UNITÉ — —
⑧ POURQUOI — R-731 (épreuves avec sabotages), R-732 (un cas tiré d'un vrai fichier), R-734 (un contrôle qui n'a pas
  pu tourner ne rend pas 0).
⑨ CE QUI CLOCHE — Les mondes sont RÉDUITS (séances, valeurs) pour tenir en quelques minutes : la calibration réelle du
  banc (groupes par idée) se lit dans les sorties de GitHub, pas ici. Les sabotages sont posés EN MÉMOIRE (texte du
  module réexécuté dans son propre espace) ; aucun fichier n'est modifié.
⑩ EFFET — Écrit sur la sortie standard ; un fichier temporaire pour E5, retiré.
⑪ TERMINAISON — Bornée ; environ 2 à 4 minutes, le double avec --saboter.
"""
import copy
import json
import os
import subprocess
import sys
import tempfile

RESULTATS = []
IDEE_REDUITE = (20261203, 0.6, 0.0)   # graine, talent, dérive : choisie parce qu'elle envoie au juge des
# versions de plusieurs groupes dans le monde réduit (mesure du 02-12-2026 ; E3 le vérifie au lieu de le supposer)


def ok(nom, cond, detail=""):
    """Note un cas. ① un cas · ② épreuves · ③ nom, condition, détail · ④ — · ⑤ UNE valeur : la condition [rend: 1] ·
    ⑥ écrire VERT/ROUGE · ⑦ — · ⑧ trace · ⑨ — · ⑩ écrit · ⑪ rend. [sort: non]"""
    RESULTATS.append((nom, bool(cond)))
    print("%s %s%s" % ("VERT " if cond else "ROUGE", nom, (" — " + detail) if detail else ""), flush=True)
    return bool(cond)


def reduire(B):
    """Réduit le monde du banc B2 pour des épreuves courtes. ① vitesse · ② `main` · ③ le module · ④ — · ⑤ — [rend: 0]
    · ⑥ moins de séances, de valeurs, de familles · ⑦ séances · ⑧ quelques minutes · ⑨ voir ⑨ de l'en-tête ·
    ⑩ modifie les réglages du module en mémoire · ⑪ rend. [sort: non]"""
    B.N_SEANCES, B.N_VALEURS_B2, B.VALEURS_PAR_FAMILLE_B2, B.SIGNAUX_PAR_VALEUR_B2 = 1400, 16, 4, 50
    B.FAMILLES_PAR_IDEE_B2 = (3,)


def e1(B):
    """E1 — Sans univers ni jours permis, les signaux sont ceux de B1 au bit près. ① régression B1 · ② `toutes` ·
    ③ module · ④ — · ⑤ UNE valeur [rend: 1] · ⑥ comparer · ⑦ — · ⑧ le mode B1 ne doit pas bouger · ⑨ — · ⑩ — ·
    ⑪ rend. [sort: non]"""
    m = B.fabriquer_le_monde(7, 0.0, n_seances=400, n_valeurs=6)
    a = B.fabriquer_les_signaux(m, 8, 0.3, 20)
    b = B.fabriquer_les_signaux(m, 8, 0.3, 20, valeurs=set(m["cours"]), jours_permis=lambda j: True)
    return ok("E1 univers entier et jours tous permis = signaux de B1", a == b)


def e2(B):
    """E2 — Les familles respectent leurs réglages. ① familles · ② `toutes` · ③ module · ④ — · ⑤ UNE valeur [rend: 1]
    · ⑥ compter, vérifier chaque signal · ⑦ — · ⑧ des familles qui diffèrent VRAIMENT · ⑨ — · ⑩ — · ⑪ rend.
    [sort: non]"""
    m = B.fabriquer_le_monde(11, 0.06, n_valeurs=B.N_VALEURS_B2)
    vs = B.familles_de_l_idee(m, 12, 0.2)
    fams = sorted({v["v"][0] for v in vs})
    bon = ok("E2a nombre de familles tiré dans la liste", len(fams) in B.FAMILLES_PAR_IDEE_B2, "%d" % len(fams))
    bon &= ok("E2b 16 versions par famille", all(sum(1 for v in vs if v["v"][0] == f) == 16 for f in fams))
    hors_u, hors_j, n = 0, 0, 0
    for v in vs:
        fam = v["famille"]
        for (val, j) in v["signaux"]:
            n += 1
            hors_u += val not in fam["valeurs"]
            if fam["quand"] != "toujours":
                hors_j += m["regimes"][j - 1] != (0 if fam["quand"] == "calme" else 1)
    quand = sorted({v["famille"]["quand"] for v in vs})
    bon &= ok("E2c signaux dans l'univers de la famille", n > 0 and hors_u == 0, "%d hors sur %d" % (hors_u, n))
    bon &= ok("E2d signaux dans les jours permis de la famille", any(q != "toujours" for q in quand) and hors_j == 0,
              "%d hors ; quand = %s" % (hors_j, quand))
    return bon


def e3(B, racine, M, S):
    """E3 — Sur une idée B2 réduite, le N du Sharpe dégonflé des auteurs vaut le nombre de groupes, et dépasse 1.
    ① la propriété au cœur du lot · ② `toutes` · ③ module, racine, modules, seuils · ④ — · ⑤ DEUX valeurs : le
    verdict et l'idée jouée [rend: 2] · ⑥ jouer, comparer chaque n_auteurs à len(groupes) · ⑦ — · ⑧ un banc où N = 1
    ne teste pas le dégonflage · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    g, t, dr = IDEE_REDUITE
    idee = json.loads(json.dumps(B.jouer_une_idee(racine, M, S, g, t, dr, banc="B2")))
    ecarts, plus, vus = 0, 0, 0
    for L, res in idee["par_largeur"].items():
        for j in res["juge"].values():
            vus += 1
            if j["n_auteurs"] is not None:
                ecarts += j["n_auteurs"] != len(res["groupes"])
                plus += j["n_auteurs"] > 1
    bon = ok("E3a N employé = nombre de groupes, chaque version jugée", vus > 0 and ecarts == 0,
             "%d versions jugées, %d écarts" % (vus, ecarts))
    bon &= ok("E3b au moins une version jugée avec N > 1", plus > 0, "%d" % plus)
    bon &= ok("E3c calibrage présent", set(idee.get("calibrage", {})) >= {"versions", "actives", "groupes", "k_plein"})
    return bon, idee


def e4(B, idee, racine):
    """E4 — L'assemblage dit AGIT sur l'idée réelle, N'AGIT PAS si N = 1 partout ; référence lue au fichier REFK.
    ① verdict · ② `toutes` · ③ module, idée, racine · ④ idée de E3 · ⑤ UNE valeur [rend: 1] · ⑥ assembler deux fois ·
    ⑦ — · ⑧ la comparaison doit détecter un N forcé à 1 · ⑨ — · ⑩ lit la référence · ⑪ rend. [sort: non]"""
    idee = dict(idee, pbo_seuils={"registre": 0.30, "attente": 0.05})
    texte, agit = B.assembler_b2([idee], racine)
    plat = copy.deepcopy(idee)
    for res in plat["par_largeur"].values():
        for j in res["juge"].values():
            j[B.N_DU_CALCUL[B.CALCUL_EN_VIGUEUR]] = 1   # le N du calcul affiché (défaut D3, 11-12-2026)
    texte1, agit1 = B.assembler_b2([plat], racine)
    with open(os.path.join(racine, B.REFERENCE_DU_CALIBRAGE), encoding="utf-8") as f:
        _refk = json.load(f)
    ref = _refk["references"]
    attendu = "k plein %.2f ÷ %d versions" % (ref["k_plein"][0], ref["versions_avec_operations"])
    # T5-1 du relu préparatoire 5 de Cowork (12-12-2026) : la valeur n'est plus écrite en dur (127.01, périmée par la
    # reprise REFK) ; « vraie ligne » = le k plein lu se retrouve dans la ligne du journal source que le JSON désigne,
    # et cette ligne est bien dans ce journal (R-708 : un chiffre qui existe ailleurs ne se recopie pas)
    _src = _refk["sources"]["k_plein"]
    with open(os.path.join(racine, _src["fichier"]), encoding="utf-8") as f:
        _vraie = _src["ligne"] in f.read().splitlines()
    _k_dans_la_ligne = _vraie and ("%.2f" % ref["k_plein"][0]) in _src["ligne"]
    bon = ok("E4a verdict AGIT sur l'idée jouée", agit and "LE DÉGONFLAGE AGIT" in texte)
    bon &= ok("E4b verdict N'AGIT PAS quand N = 1 partout", (not agit1) and "N'AGIT PAS" in texte1)
    bon &= ok("E4c référence réelle lue au fichier REFK (vraie ligne)", attendu in texte and _k_dans_la_ligne,
              attendu)
    # A-1395 (Jean-Luc, 11-12-2026 13h00, « 1 ») : la colonne « auteurs » était une copie d'A-1239 et est retirée ;
    # le tableau affiche le calcul en vigueur et le DIT (note de retrait)
    bon &= ok("E4d tableau à deux colonnes (calcul en vigueur A-1239 / calcul A) et note de retrait A-1395",
              "| Sharpe dégonflé en vigueur (A-1239) | calcul A" in texte and "RETIRÉE" in texte
              and "(auteurs)" not in texte)
    return bon


def e5(racine, idee):
    """E5 — Codes de sortie. ① ligne de commande · ② `toutes` · ③ racine, idée · ④ — · ⑤ UNE valeur [rend: 1] ·
    ⑥ lancer le programme · ⑦ — · ⑧ R-734 · ⑨ — · ⑩ fichier temporaire, retiré · ⑪ bornée. [sort: non]"""
    prog = os.path.join(racine, "programmes", "BANC_DES_STRATEGIES_SIMULEES.py")
    r = subprocess.run([sys.executable, "-B", prog, racine, "--tranche", "0", "4", "--banc=B3"], capture_output=True)
    bon = ok("E5a banc inconnu → code 2", r.returncode == 2, str(r.returncode))
    plat = copy.deepcopy(dict(idee, pbo_seuils={"registre": 0.30, "attente": 0.05}))
    for res in plat["par_largeur"].values():
        for j in res["juge"].values():
            j["n_auteurs"] = j["n_a1239"] = 1   # les deux N à 1 : le verdict N'AGIT PAS quel que soit celui qu'il lit
    ligne = "IDEE " + json.dumps(plat, ensure_ascii=False) + "\n"

    def assembler(option, *sorties):
        """(code, texte) de l'assemblage de ces sorties. ① outil d'E5 · ② `e5` · ③ option, textes · ④ — · ⑤ DEUX valeurs [rend: 2] ·
        ⑥ lancer · ⑦ — · ⑧ — · ⑨ — · ⑩ dossier temporaire, effacé · ⑪ bornée. [sort: non]"""
        with tempfile.TemporaryDirectory() as d:
            chemins = [os.path.join(d, "S%d.txt" % k) for k in range(len(sorties))]
            for ch, t in zip(chemins, sorties):
                with open(ch, "w", encoding="utf-8") as f:
                    f.write(t)
            r = subprocess.run([sys.executable, "-B", prog, option] + chemins, capture_output=True, text=True, encoding="utf-8")
        return r.returncode, r.stdout
    sortie = lambda i, n, corps, k: "BANC B2 — tranche %d/%d, 2 idées au total ; seuils\n%sFIN DE TRANCHE %d/%d : %d idée(s) jouée(s), code 0\n" % (
        i, n, corps, i, n, k)
    code, texte = assembler("--assembler-b2", sortie(0, 1, ligne, 1))
    bon &= ok("E5b assemblage d'une idée à N = 1 → code 1", code == 1 and "REFUSÉ" not in texte, "%d %s" % (code, texte[:80]))
    # S-6 du superviseur du 24-12-2026 : une sortie en moins rendait un tableau, code 0
    autre = "IDEE " + json.dumps(dict(plat, graine=plat["graine"] + 1), ensure_ascii=False) + "\n"
    for option in ("--assembler", "--assembler-b2"):
        for nom, sorties, attendu in (
                ("absente", [sortie(0, 3, ligne, 1), sortie(2, 3, autre, 1)], "tranche(s) absente(s) sur 3 : 1"),
                ("coupée", [sortie(0, 2, ligne, 1), sortie(1, 2, autre, 1).split("FIN DE")[0]], "tranche 1/2 coupée"),
                ("incomplète", [sortie(0, 2, ligne, 1), sortie(1, 2, "", 1)], "tranche 1/2 coupée ou incomplète"),
                ("en double", [sortie(0, 2, ligne, 1), sortie(1, 2, autre, 1), sortie(1, 2, "", 0)], "tranche(s) en double : 1"),
                ("d'un autre découpage", [sortie(0, 2, ligne, 1), sortie(1, 3, autre, 1)], "2 découpages différents")):
            code, texte = assembler(option, *sorties)
            bon &= ok("E5c %s : tranche %s → refusée, nommée, code 1" % (option, nom), code == 1 and attendu in texte, "%d %s" % (code, texte[-160:]))
    code, texte = assembler("--assembler", sortie(0, 2, ligne, 1), sortie(1, 2, autre, 1))
    bon &= ok("E5d toutes les tranches là → pas de refus", "REFUSÉ" not in texte and "Échecs relevés" in texte, "%d %s" % (code, texte[-160:]))
    return bon


def e6(B, racine):
    """E6 — A-1395 (décision du Chat du 11-12-2026 vers 14h15, à confirmer par Jean-Luc ; superviseur R-759) : un tableau
    de MESURE refuse une colonne de calcul ABSENTE d'une version jugée, au lieu de la compter « non PASSE ».
    ① garde contre un tableau ouvert sur un calcul absent · ② `toutes` · ③ module, racine · ④ les VRAIES preuves
    publiées etudes/R505_V2/preuves/B2/T0.txt à T3.txt (R-732), qui n'ont aucune colonne « dsr_a1239 » · ⑤ UNE valeur
    [rend: 1] · ⑥ a) `assembler_b2` sur les quatre preuves → texte de refus (DEBUT_D_UN_REFUS_DE_MESURE), « agit »
    faux, la colonne « dsr_a1239 » et chacune des quatre tranches nommées, et AUCUN « 0/94 » (le tableau qui ouvrait
    la porte, mesuré par le superviseur à 3ceeb6fc3) ; b) `assembler` (banc B1) sur les mêmes → refus aussi ; c) une
    idée complète forgée (toutes les colonnes) n'est pas refusée par `refus_des_colonnes_absentes` · ⑦ — · ⑧ A-1057 :
    sans ce refus, « θ = 0 (FAUSSES validées) 0/94 (0 %) [0.0 ; 3.9] » passait sous les 5 % d'A-1381 · ⑨ — · ⑩ lit
    quatre fichiers · ⑪ rend. [sort: non]"""
    chemins = [os.path.join(racine, "etudes", "R505_V2", "preuves", "B2", "T%d.txt" % k) for k in range(4)]
    idees, _ = B.lire_les_idees(chemins)
    texte, agit = B.assembler_b2(idees, racine)
    a_ok = (texte.startswith(B.DEBUT_D_UN_REFUS_DE_MESURE) and not agit and "« dsr_a1239 »" in texte
            and all("T%d.txt" % k in texte for k in range(4)) and "0/94" not in texte)
    b_ok = B.assembler(idees).startswith(B.DEBUT_D_UN_REFUS_DE_MESURE)
    complet = {"par_largeur": {"0.1": {"juge": {"0": {c: "PASSE" for c in B.CALCULS_DU_CONTROLE_1
                                                       + B.COLONNES_DE_LA_GRILLE}}}}}
    c_ok = B.refus_des_colonnes_absentes([complet], B.CALCULS_DU_CONTROLE_1 + B.COLONNES_DE_LA_GRILLE) == []
    return ok("E6 vraies preuves B2 sans dsr_a1239 → assemblage REFUSÉ (B2 et B1), idée complète acceptée",
              a_ok and b_ok and c_ok, "%d idées · a %s · b %s · c %s · %s" % (len(idees), a_ok, b_ok, c_ok,
                                                                          texte.splitlines()[1][:120] if "\n" in texte else texte[:120]))


def e7(B, idee, racine):
    """E7 — Défaut D3 (RELU PRÉPARATOIRE 3 de Cowork, 11-12-2026) : le verdict « LE DÉGONFLAGE AGIT-IL ? » porte sur le
    N du calcul AFFICHÉ (« n_a1239 », A-1239), pas sur celui des auteurs (« n_auteurs »).
    ① verdict et colonne parlent du même calcul · ② `toutes` · ③ module, idée de E3, racine · ④ idée de E3 · ⑤ UNE
    valeur [rend: 1] · ⑥ deux copies de l'idée où les deux N DIFFÈRENT : a) n_auteurs = 1, n_a1239 = 7 partout → AGIT ;
    b) n_auteurs = 7, n_a1239 = 1 partout → N'AGIT PAS ; et la ligne 2 du tableau nomme « n_a1239 » · ⑦ — · ⑧ R-708 :
    lu sur n_auteurs, le verdict certifiait une colonne qu'il ne mesurait pas ; depuis A-1385 les deux probabilités
    coïncident quand les N sont égaux, seul un cas à N différents distingue les deux · ⑨ les N sont FORGÉS (7 et 1),
    pas joués : l'épreuve vise la lecture, pas le calcul de N (E3) · ⑩ lit la référence · ⑪ rend. [sort: non]"""
    base = dict(idee, pbo_seuils={"registre": 0.30, "attente": 0.05})
    def forger(n_aut, n_vig):
        """Copie de l'idée aux deux N forcés. ① forger · ② `e7` · ③ deux entiers · ④ — · ⑤ UNE valeur [rend: 1] ·
        ⑥ copier, écrire · ⑦ — · ⑧ — · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
        d = copy.deepcopy(base)
        for res in d["par_largeur"].values():
            for j in res["juge"].values():
                j["n_auteurs"], j["n_a1239"] = n_aut, n_vig
        return d
    ta, aa = B.assembler_b2([forger(1, 7)], racine)
    tb, ab = B.assembler_b2([forger(7, 1)], racine)
    return ok("E7 verdict sur le N du calcul affiché (n_a1239), pas sur n_auteurs, quand les deux N diffèrent",
              aa and "LE DÉGONFLAGE AGIT" in ta and (not ab) and "N'AGIT PAS" in tb and "« n_a1239 »" in ta,
              "n_auteurs 1 / n_a1239 7 → agit %s ; n_auteurs 7 / n_a1239 1 → agit %s" % (aa, ab))


def toutes(B, racine, M, S):
    """Joue E1 à E7. ① ensemble · ② `main`, `saboter` · ③ module, racine, modules, seuils · ④ — · ⑤ UNE valeur :
    {épreuve : verdict} [rend: 1] · ⑥ dans l'ordre · ⑦ — · ⑧ — · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    v = {"E1": e1(B), "E2": e2(B)}
    v["E3"], idee = e3(B, racine, M, S)
    v["E4"] = e4(B, idee, racine)
    v["E5"] = e5(racine, idee)
    v["E6"] = e6(B, racine)
    v["E7"] = e7(B, idee, racine)
    return v


SABOTAGES = {   # nom : (module visé, texte exact, remplacement, épreuve qui doit rougir)
    "S1_jours_permis_ignores": ("B", "            if jours_permis is not None and not jours_permis(j):",
                                "            if False:", "E2"),
    "S2_N_force_a_1": ("SD", "    ng = len(groupes)\n", "    ng = 1\n", "E3"),
    "S3_verdict_toujours_AGIT": ("B", "    agit = bool(jugees) and plus * 2 > len(jugees)\n", "    agit = True\n", "E4"),
    "S4_reference_ecrite_en_dur": ("B", '    k_reel, v_reel = ref["k_plein"][0], ref["versions_avec_operations"]\n',
                                   "    k_reel, v_reel = 122.0, 2450\n", "E4"),
    # A-1395 : remettre « absente = non PASSE » (ne plus compter une colonne manquante) doit faire rougir E6
    "S5_colonne_absente_comptee_non_passe": ("B", "                    if c not in j:\n", "                    if False:\n", "E6"),
    # défaut D3 (11-12-2026) : remettre le verdict sur le N des auteurs doit faire rougir E7
    "S6_verdict_calcule_sur_n_auteurs": ("B", "    col_n = N_DU_CALCUL[col]\n", '    col_n = "n_auteurs"\n', "E7"),
}


def saboter(B, racine, M, S):
    """Pose chaque sabotage EN MÉMOIRE et exige que son épreuve rougisse. ① mordre · ② `main` · ③ module, racine,
    modules, seuils · ④ textes exacts présents une fois · ⑤ UNE valeur : vrai si tous mordent [rend: 1] · ⑥ réexécuter
    le texte saboté dans l'espace du module, rejouer, restaurer · ⑦ — · ⑧ une épreuve qui reste verte sans ce qu'elle
    teste est une décoration · ⑨ — · ⑩ modifie puis restaure les modules en mémoire · ⑪ rend. [sort: non]"""
    tous = True
    for nom, (cible, avant, apres, ep) in SABOTAGES.items():
        mod = B if cible == "B" else M["SD"]
        with open(mod.__file__, encoding="utf-8") as f:
            texte = f.read()
        if texte.count(avant) != 1:
            tous &= ok("SABOTAGE %s posé" % nom, False, "texte introuvable ou en double")
            continue
        sauve = dict(mod.__dict__)
        exec(compile(texte.replace(avant, apres), mod.__file__, "exec"), mod.__dict__)
        if cible == "B":
            reduire(B)
        print("--- sabotage %s (doit rougir : %s)" % (nom, ep), flush=True)
        try:
            v = toutes(B, racine, M, S)
            mord = not v[ep]
        except Exception as x:   # un sabotage qui fait tomber l'épreuve la fait rougir
            print("    exception : %s: %s" % (type(x).__name__, str(x)[:200]))
            mord = True
        mod.__dict__.clear()
        mod.__dict__.update(sauve)
        tous &= ok("SABOTAGE %s mord" % nom, mord)
    return tous


def main(argv):
    """Point d'entrée. ① lancer · ② ligne de commande · ③ racine [--saboter] · ④ — · ⑤ UNE valeur : code 0/1/2
    [rend: 1] · ⑥ charger, réduire, jouer, saboter · ⑦ — · ⑧ R-734 · ⑨ — · ⑩ écrit · ⑪ rend. [sort: non]"""
    pos = [a for a in argv if not a.startswith("--")]
    opts = [a for a in argv if a.startswith("--")]
    if len(pos) != 1 or any(o != "--saboter" for o in opts):
        print("usage : EPREUVES_DU_BANC_B2… <racine> [--saboter]")
        return 2
    racine = os.path.abspath(pos[0])
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import BANC_DES_STRATEGIES_SIMULEES as B
    reduire(B)
    M = B._charger(racine)
    S = B.lire_les_seuils_du_banc(racine, M)
    toutes(B, racine, M, S)
    verts = all(c for n, c in RESULTATS)
    if "--saboter" in opts:
        nb = len(RESULTATS)
        mordent = saboter(B, racine, M, S)
        print("BILAN : %d cas, %s ; sabotages : %s" % (nb, "tout vert" if verts else "ROUGE",
                                                        "tous mordent" if mordent else "UN NE MORD PAS"))
        return 0 if (verts and mordent) else 1
    print("BILAN : %d cas, %s" % (len(RESULTATS), "tout vert" if verts else "ROUGE"))
    return 0 if verts else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
