#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DU CONTRÔLE 2 « MIEUX QUE LE HASARD » — Sam 28-11-2026 (Paris), lot W2a du plan R505. SIMULATION UNIQUEMENT.

LE SENS EN TÊTE — RECALÉES LE 28-12-2026 (A-1668, accord de Jean-Luc à 23h02) : le contrôle 2 ne tire plus de jours au sort ; il compare la
version à un placement sans idée fait dans la MÊME MÉTÉO du marché, connue la veille (A-1072, A-1105). Les propriétés gardées : même météo,
deux barres (A-1081 : filtre large sur les 70 %, 0,05 ÷ k sur les 30 %, A-1070, A-1095 corrigée), types sans opération affichés, opération sans
type exclue et comptée. Retirées avec l'ancien tirage : P1b, P1c et Q1 à Q8 (la FORME du tirage par journée et par motif), S8 à S13. Le calcul
lui-même s'éprouve dans tests/EPREUVES_DE_LA_METEO_EGALE_Lun_28-12-2026.py. Chaque propriété a son épreuve ; chaque épreuve est SABOTÉE : une
épreuve qui reste verte quand on retire ce qu'elle teste est une décoration.

USAGE : python3 -B tests/EPREUVES_DU_CONTROLE_2_DU_HASARD_Sam_28-11-2026.py <racine> [--sans-sabotage] [--cas-reel]
  --cas-reel : rejoue en plus une stratégie FICTIVE sur les VRAIS cours de 2024-2026 et le VRAI découpage du jour
  même (aucun regard sur 2000-2023 : aucune opération avant 2024).
CODE : 0 si tout est vert et chaque sabotage rougit ; 1 sinon ; 2 si l'épreuve n'a pas pu tourner (R-734).

① RÔLE — Éprouver `MODULE_JUGEMENT.etalon_hasard` en mode « meme_type » et `MODULE_CONTROLE_2_DU_HASARD`.
② CONTEXTE D'APPEL — À la main, et sur GitHub (ENVOYER_LES_EPREUVES_SUR_GITHUB.py) pour le cas réel.
③ ENTRÉE — La racine d'un dépôt ou d'une copie ; les deux options.
④ CONDITIONS D'ENTRÉE — Sous la racine : programmes/ ; pour --cas-reel, donnees/cours_maitre.csv et l'indice.
⑤ SORTIE — Le code ; à l'écran une ligne par épreuve et par sabotage, un verdict.
  [rend: 1]
⑥ TRAITEMENT — ① les épreuves sur un jeu fabriqué · ② chaque sabotage sur une copie temporaire de programmes/, dans un
  sous-processus, qui doit rougir · ③ le cas réel si demandé.
⑦ UNITÉ — Gains en EUROS ; p et barres des probabilités.
⑧ POURQUOI — R-731, R-732 (un cas d'une vraie ligne), R-734.
⑨ CE QUI CLOCHE — Le cas réel lit tout le fichier des cours (les prix de 2000-2023 sont lus, jamais une stratégie n'y est jouée) ; sa durée
  locale n'est pas garantie sous 2 minutes.
⑩ EFFET — Écrit et efface un dossier temporaire.
⑪ TERMINAISON — Rend la main ; chaque sous-processus est borné à 300 s.
  [sort: oui]
"""
import os
import shutil
import subprocess
import sys
import tempfile

ECHECS = []


def ok(nom, cond, detail=""):
    """Note une épreuve. ①affiche ②— ③nom, condition, détail ④— ⑤aucune ⑥ajoute aux échecs si faux ⑦— ⑧trace
    ⑨— ⑩écrit à l'écran ⑪rend la main. [rend: 0] [sort: non]"""
    print(("VERT  " if cond else "ROUGE ") + nom + ((" — " + detail) if detail else ""))
    if not cond:
        ECHECS.append(nom)


def jeu_fabrique(QJ):
    """Un monde à vérité connue : trois actions, 240 séances, météo par blocs de 10. [rend: 4] [sort: non]

    ① RÔLE — Donner des cours dont on sait qui gagne. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — `QJ`. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — QUATRE
    valeurs : cours, dates, découpage du jour même, et `acheter(rangs, choix)` qui rend les opérations. ⑥ TRAITEMENT — Chaque séance ouvre à la
    clôture de la veille. Le marché monte de 1 % par séance dont la veille est HAUSSE_CALME et perd 0,5 % sinon, à un bruit près ; chaque
    séance, une action fait 1 % de mieux que le marché et une autre 1 % de moins. ⑦ UNITÉ — euros. ⑧ POURQUOI — Qui choisit la meilleure a du
    talent ; qui choisit la pire n'en a pas ; qui achète tout, les seuls jours de HAUSSE_CALME, n'a fait que choisir la météo. ⑨ CE QUI
    CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main."""
    import datetime
    import random
    hasard, d0 = random.Random(5), datetime.date(2024, 1, 1)
    dates = [(d0 + datetime.timedelta(days=i)).isoformat() for i in range(240)]
    ordre = ["HAUSSE_CALME", "BAISSE_AGITEE", "BAISSE_CALME", "HAUSSE_CALME", "BAISSE_CALME"]
    types = {d: ordre[(i // 10) % 5] for i, d in enumerate(dates)}
    types[dates[25]] = "INCONNU"
    cours, prix, rangs_du_jour = {v: [] for v in "ABC"}, dict.fromkeys("ABC", 100.0), []
    for i, d in enumerate(dates):
        marche = (0.01 if i and types[dates[i - 1]] == "HAUSSE_CALME" else -0.005) + hasard.gauss(0, 0.004)
        ordre_du_jour = hasard.sample("ABC", 3)
        rangs_du_jour.append(ordre_du_jour)
        for v, plus in zip(ordre_du_jour, (0.01, 0.0, -0.01)):
            clot = prix[v] * (1 + marche + plus)
            cours[v].append({"date": d, "open": prix[v], "close": clot, "high": max(prix[v], clot), "low": min(prix[v], clot)})
            prix[v] = clot

    def acheter(rangs, choix):
        """Achète à l'ouverture qui suit le signal de chaque rang, vend le soir. `choix` : 0 la meilleure, 2 la pire, None toutes. [rend: 1] [sort: non]"""
        ops = []
        for i in rangs:
            for v in (rangs_du_jour[i + 1] if choix is None else [rangs_du_jour[i + 1][choix]]):
                b = cours[v][i + 1]
                ops.append({"valeur": v, "date_signal": dates[i], "date_entree": b["date"], "date_sortie": b["date"], "pe": b["open"],
                            "px": b["close"], "motif": "HORIZON", "net": 1e5 * (b["close"] / b["open"] - 1) - 300})
        return ops
    return cours, dates, QJ.Decoupage("jour_meme_fabrique", types, jour_meme=True), acheter


def epreuves(racine):
    """Les épreuves sur le jeu fabriqué. ①éprouver ②main ③racine ④programmes/ ⑤aucune ⑥voir chaque `ok` ⑦—
    ⑧une épreuve par propriété ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    import random
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import MODULE_JUGEMENT as J
    import MODULE_QUAND_JOUER as QJ
    import MODULE_CONTROLE_2_DU_HASARD as C
    cours, dates, dec, acheter = jeu_fabrique(QJ)
    admis = lambda v, j: True  # noqa: E731

    def entree(v, j):
        """Un achat vendu le soir même, pour le mode « valeur ». [rend: 1] [sort: non]"""
        b = cours[v][j]
        return {"net": 1e5 * (b["close"] / b["open"] - 1), "motif": "HORIZON", "date_sortie": b["date"]}

    def comparer(ops, periode=None, **k):
        """Le chemin du juge. [rend: 1] [sort: non]"""
        return C.tirer_le_jour_au_hasard(ops, cours, sorted(cours), entree, admis, periode, k.pop("decoupage", dec), 199, **k)
    reglage, examen = range(0, 150), range(170, 238)
    # P1 — LA MÊME MÉTÉO : acheter tout l'indice, deux jours sur trois de HAUSSE_CALME, gagne beaucoup (le marché y monte) sans choisir mieux
    # que le hasard de ces jours-là. Comparée à tous les jours mêlés, la version passerait ; à météo égale, elle ne passe pas.
    au_hasard = random.Random(2)
    calmes = [i for i in range(238) if dec.types[dates[i]] == "HAUSSE_CALME" and au_hasard.random() < 0.67]
    r = comparer(acheter(calmes, None))
    a = r["a_meteo_egale"]
    ok("P1 même météo : choisir les jours de hausse ne suffit pas (p ≥ 0,05), alors que tous jours mêlés cela passerait",
       a["p"] is not None and a["p"] >= 0.05 and a["note_avec_une_seule_attente"] > 1.645, "p=%r, note tous jours mêlés %r" % (
           a["p"], a["note_avec_une_seule_attente"]))
    # P2 — un découpage fait APRÈS COUP est refusé, et l'absence de découpage aussi
    gagnant, perdant = acheter(examen, 0), acheter(examen, 2)
    for nom, d in (("après coup", QJ.Decoupage("apres_coup", dec.types, jour_meme=False)), ("absent", None)):
        try:
            comparer(gagnant, decoupage=d)
            ok("P2 découpage %s refusé" % nom, False, "aucun refus")
        except ValueError:
            ok("P2 découpage %s refusé" % nom, True)
    # P3 — barre stricte des 30 % : 0,05 ÷ k lu à la table ; l'historique du réglage est exigé
    table = {"seuil_du_hasard": {"valeur": "0,05 ÷ k"}}
    periode = (dates[170], dates[239])
    passe = {c: {"debut": dates[0], "fin": dates[149], "operations": acheter(reglage[:148], c)} for c in (0, 2)}
    rG, rP = comparer(gagnant, periode, reglage=passe[0]), comparer(perdant, periode, reglage=passe[2])
    c = C.controle_2(gagnant, comparer(gagnant, periode), "30", k=10, table=table)
    ok("P3a examen sans l'historique du réglage → INCONNU", c["etat"] == "INCONNU" and abs(c["seuil"] - 0.005) < 1e-12
       and "historique" in c["raison"], c["raison"][:70])
    c = C.controle_2(gagnant, rG, "30", k=10, table=table)
    ok("P3b version qui choisit la meilleure action → PASSE", c["etat"] == "PASSE" and c["valeur"] < 0.005, "%s p=%r" % (c["etat"], c["valeur"]))
    c = C.controle_2(perdant, rP, "30", k=10, table=table)
    ok("P3c version qui choisit la pire → BLOQUE", c["etat"] == "BLOQUE" and c["valeur"] > 0.5, "%s p=%r" % (c["etat"], c["valeur"]))
    c = C.controle_2(gagnant, rG, "30", k=None, table=table)
    ok("P3d k absent → INCONNU", c["etat"] == "INCONNU", c["raison"])
    etats = [C.controle_2(gagnant, dict(rG, a_meteo_egale=dict(rG["a_meteo_egale"], p=0.01)), "30", k=k_, table=table)["etat"] for k_ in (4, 5, 6)]
    ok("P3e la barre est 0,05 ÷ k, stricte : p = 0,01 PASSE pour k = 4, BLOQUE pour 5 et 6", etats == ["PASSE", "BLOQUE", "BLOQUE"], str(etats))
    ok("P3f DÉL-D38, à la fonction qui la porte : 20 tirages pour 0,005 → INCONNU ; 201 → jugé",
       [C.juger_la_barre(0.001, n_, 0.005)[0] for n_ in (20, 200, 201)] == ["INCONNU", "INCONNU", "PASSE"])
    # P4 — filtre large des 70 % : sans largeur → INCONNU ; avec une largeur passée → PASSE / BLOQUE
    # ① sur une COPIE des seuils PRIVÉE de la ligne du filtre large, la largeur est None et le contrôle INCONNU ; ② sur le vrai fichier, la
    # largeur rendue est CELLE DU FICHIER, relue par la table (jamais recopiée ici, R-708), dans ]0, 1[. S7 rougit par ①.
    import CONTRATS_DES_FICHIERS as CT
    copie_sans = tempfile.mkdtemp(prefix="w2a_sans_largeur_")
    try:
        cible = os.path.join(copie_sans, CT.SEUILS_EN_ATTENTE_DU_REGISTRE)
        os.makedirs(os.path.dirname(cible))
        lignes = open(os.path.join(racine, CT.SEUILS_EN_ATTENTE_DU_REGISTRE), encoding="utf-8").read().splitlines(True)
        open(cible, "w", encoding="utf-8").write("".join(l for l in lignes
                                                         if not l.startswith(C.CLE_DU_FILTRE_LARGE + ",")))
        larg_sans, raison_sans = C.largeur_du_filtre_large(copie_sans)
    finally:
        shutil.rmtree(copie_sans, ignore_errors=True)
    r70, p70 = comparer(acheter(reglage, 0)), comparer(acheter(reglage, 2))
    c = C.controle_2(acheter(reglage, 0), r70, "70", largeur=larg_sans, raison_largeur=raison_sans)
    ok("P4a filtre large absent des seuils → INCONNU", larg_sans is None and c["etat"] == "INCONNU", c["raison"][:70])
    larg, raison = C.largeur_du_filtre_large(racine)
    lu, _r = J.seuil_de_la_loi(J.table_des_seuils_en_attente(racine), C.CLE_DU_FILTRE_LARGE)
    ok("P4a' filtre large du vrai fichier = la valeur de la table, dans ]0, 1[",
       larg is not None and larg == lu and 0.0 < larg < 1.0, "%r (%s)" % (larg, raison[:60]))
    ok("P4b filtre large 0,5 : la meilleure → PASSE", C.controle_2(acheter(reglage, 0), r70, "70", largeur=0.5)["etat"] == "PASSE")
    ok("P4c filtre large 0,5 : la pire → BLOQUE", C.controle_2(acheter(reglage, 2), p70, "70", largeur=0.5)["etat"] == "BLOQUE")
    # P5 — les types sans opération sont affichés
    ok("P5 types sans opération affichés", C.types_sans_operation(r) == ["HAUSSE_AGITEE", "BAISSE_CALME", "BAISSE_AGITEE"]
       and C.controle_2(acheter(calmes, None), r, "70", largeur=0.5)["types_sans_operation"] == C.types_sans_operation(r), str(C.types_sans_operation(r)))
    # P6 — une opération dont le jour n'a pas de type mesuré le jour même est EXCLUE et comptée (A-1117) ; même p que sans elle
    avec, sans = acheter(range(0, 60), 0), acheter([i for i in range(0, 60) if i != 25], 0)
    c, c_ref = (C.controle_2(o, comparer(o), "70", largeur=0.5) for o in (avec, sans))
    ok("P6 opération sans type → EXCLUE et comptée (A-1117), même p que sans elle",
       c["operations_exclues_sans_type"] == 1 and c["etat"] != "INCONNU" and c["valeur"] == c_ref["valeur"], str((c["etat"], c["valeur"], c_ref["valeur"])))
    # P7 — un hasard tiré au sort (l'ancien calcul, ou un autre mode) n'est pas accepté, même complété des cases que lit le contrôle
    rd = dict(J.etalon_hasard(gagnant, cours, ["A", "B"], None, None, None, None, mode="date", n_tirages=30, entree=entree, admis=admis),
              signaux_sans_type=[], signaux_absents_du_decoupage=[])
    c = [C.controle_2(gagnant, x, "30", k=10, table=table) for x in (rd, dict(rd, mode="meme_type"))]
    ok("P7 un hasard tiré au sort est refusé par le contrôle", all(x["etat"] == "INCONNU" and "tirage au sort" in x["raison"] for x in c), c[0]["raison"][:70])
    # P8 — les autres modes gardent leur forme (13 cases)
    rv = J.etalon_hasard(gagnant, cours, ["A", "B"], None, None, None, None, mode="valeur", n_tirages=5, entree=entree, admis=admis)
    ok("P8 mode « valeur » inchangé (13 cases)", len(rv) == 13 and "operations_par_type" not in rv, str(len(rv)))


SABOTAGES = [
    ("S1 refus de l'après coup retiré", "programmes/MODULE_JUGEMENT.py", '    if du_jour_meme is not True:', '    if False:'),
    ("S2 tous les jours mêlés", "programmes/MODULE_JUGEMENT.py", '        for y in set(types.tolist()):\n            ici = types == y\n',
     '        for y in (0,):\n            ici = types > -9\n'),
    ("S3 garde des tirages insuffisants retirée", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     # cible recalée le 10-12-2026 (A-1380 ③) : depuis la scission E4-2 (05-12-2026) la garde vit dans `juger_la_barre`
     # et ce sabotage rougissait « motif introuvable » ; même garde, même effet attendu (P3a)
     'if 1.0 / tirages >= seuil:', 'if False:'),
    ("S3b barre stricte sans ÷ k", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     'J.seuil_de_la_loi(table, CLE_DU_SEUIL_STRICT, k)', '(0.05 if k else None, "")'),
    ("S4 types sans opération tus", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     'return [t for t in QJ.TYPES_DE_MARCHE if not par.get(t)]', 'return []'),
    ("S5 opérations sans type acceptées", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     'gardees = [o for o in (ops or []) if o.get("date_signal") not in dates]', 'gardees = list(ops or [])'),
    ("S6 un tirage au sort accepté", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     '    if not isinstance(meteo, dict):\n', '    if meteo is None:\n        return fin("", 0.0001)\n    if False:\n'),
    ("S6b examen sans historique accepté", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     'if part == "30" and isinstance(meteo, dict) and not meteo["historique_du_reglage"]:', 'if False:'),
    ("S7 filtre large inventé dans le code", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     'if not isinstance(table, dict) or CLE_DU_FILTRE_LARGE not in table:', 'if False:\n        pass\n    return 0.5, ""\n    if True:'),
]


def saboter(racine):
    """Chaque sabotage sur une copie de programmes/, dans un sous-processus : il doit rougir. ①éprouver les épreuves
    ②main ③racine ④— ⑤aucune ⑥copie, remplacement unique, relance, code attendu 1 ⑦— ⑧une épreuve qui reste verte
    est une décoration ⑨— ⑩écrit/efface un dossier temporaire ⑪borné à 300 s. [rend: 0] [sort: non]"""
    for nom, fichier, avant, apres in SABOTAGES:
        tmp = tempfile.mkdtemp(prefix="w2a_sabo_")
        try:
            shutil.copytree(os.path.join(racine, "programmes"), os.path.join(tmp, "programmes"),
                            ignore=shutil.ignore_patterns("__pycache__"))
            for sous in ("donnees",):
                src = os.path.join(racine, sous)
                if os.path.isdir(src):
                    os.symlink(src, os.path.join(tmp, sous))
            p = os.path.join(tmp, fichier)
            t = open(p, encoding="utf-8").read()
            if t.count(avant) != 1:
                ok(nom + " (motif introuvable)", False, "%d occurrence(s)" % t.count(avant))
                continue
            open(p, "w", encoding="utf-8").write(t.replace(avant, apres))
            q = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), tmp, "--sans-sabotage"],
                               capture_output=True, text=True, timeout=300)
            rouges = [l for l in q.stdout.splitlines() if l.startswith("ROUGE")]
            ok(nom + " → l'épreuve rougit", q.returncode == 1 and bool(rouges),
               "code %d ; %s" % (q.returncode, rouges[0][6:60] if rouges else "aucun rouge"))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


def cas_reel(racine):
    """Stratégie FICTIVE sur les vrais cours 2024-2026 et le vrai découpage du jour même. ①cas réel R-732 ②main
    ③racine ④cours et indice ⑤aucune ⑥jouer une fiche fictive (achat toutes les 15 séances de trois valeurs) par la
    mécanique du juge, tirer le hasard du même type, afficher ⑦euros ⑧R-732 ⑨période bornée à l'indice ⑩lit
    ⑪rend. [rend: 0] [sort: non]"""
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import JUGE_DES_STRATEGIES as JS
    import MODULE_QUAND_JOUER as QJ
    import MODULE_CONTROLE_2_DU_HASARD as C
    import MODULE_JUGEMENT as J      # lot I1FIX3 : la lecture du plafond d'A-1133
    mnemo = JS.table_mnemoniques(JS.trouver(racine, "REFERENTIEL_VALEURS"))
    f_cours = JS.fichiers_de_cours(racine)[0]
    cours, lecture = JS.lire_par_le_lecteur(racine, os.path.relpath(f_cours, racine), mnemo)
    mod_pos = JS.charger_module(JS.trouver(racine, "MODULE_POSITIONS.py"), "pos_w2a")
    cal = JS.calendrier_pour_la_vente(cours, lecture, mod_pos)
    dec = QJ.decoupage_par_defaut(racine)
    fin_indice = max(dec.types)
    periode = ("2024-01-02", fin_indice)
    tp, sl, h = 0.04, 0.025, 10
    univ = sorted(cours)[:3]
    entree = lambda v, j: JS.jouer_une_entree(v, cours[v], j, tp, sl, h, mod_pos, lecture, None, seances=cal)  # noqa
    admis = lambda v, j: JS.achat_admis(v, cours[v], j, lecture)  # noqa: E731
    ops = []
    for v in univ:
        s = cours[v]
        for j in range(1, len(s)):
            if periode[0] <= s[j - 1]["date"] <= periode[1] and j % 15 == 0 and admis(v, j):
                o = entree(v, j)
                if o is not None:
                    ops.append(dict(o, valeur=v, date_signal=s[j - 1]["date"]))
    ok("R0 cas réel : opérations jouées toutes après 2023", bool(ops) and min(o["date_signal"] for o in ops) >= "2024",
       "%d opérations, %s → %s, valeurs %s" % (len(ops), min(o["date_signal"] for o in ops) if ops else "-",
                                              max(o["date_signal"] for o in ops) if ops else "-", univ))
    k = 3
    n = C.nombre_de_tirages(0.05 / k)
    r = C.tirer_le_jour_au_hasard(ops, cours, univ, entree, admis, periode, dec, n)
    c30 = C.controle_2(ops, r, "30", k=k, table={"seuil_du_hasard": {"valeur": "0,05 ÷ k"},
                                                 **{c: v for c, v in J.table_des_seuils_en_attente(racine).items()
                                                    if c == "tirages_du_hasard_maximum"}})   # lot I1FIX3, A-1133
    larg, rl = C.largeur_du_filtre_large(racine)
    c70 = C.controle_2(ops, r, "70", largeur=larg, raison_largeur=rl)
    print("CAS RÉEL : %d tirage ; opérations par type %s ; achats tirables %s ; sans type %s ; types sans opération %s"
          % (r.get("n_tirages", 0), r.get("operations_par_type"), r.get("achats_permis_par_type"),
             r.get("operations_sans_type"), c30["types_sans_operation"]))
    print("CAS RÉEL : 30 %% → %s p=%r barre=%r ; 70 %% → %s (%s)" % (c30["etat"], c30["valeur"], c30["seuil"],
                                                                  c70["etat"], c70["raison"][:60]))
    ok("R1 cas réel : le contrôle rend un état, et l'examen sans historique est INCONNU", c30["etat"] == "INCONNU" and c70["etat"] in ("PASSE", "BLOQUE"))
    ok("R2 cas réel : chaque opération a son type du jour même", r.get("operations_sans_type") == 0,
       str(r.get("operations_sans_type")))
    ok("R3 cas réel : toutes les opérations sont comparées", r["a_meteo_egale"]["operations_comparees"] == len(ops), str(len(ops)))


def main(argv):
    """①lancer ②main ③argv ④racine ⑤code ⑥épreuves, sabotages, cas réel ⑦— ⑧R-734 ⑨— ⑩écrit ⑪sort.
    [rend: 1] [sort: oui]"""
    if len(argv) < 2 or not os.path.isdir(os.path.join(argv[1], "programmes")):
        print("usage : <racine> [--sans-sabotage] [--cas-reel]")
        return 2
    racine = os.path.abspath(argv[1])
    try:
        epreuves(racine)
        if "--sans-sabotage" not in argv:
            saboter(racine)
        if "--cas-reel" in argv:
            cas_reel(racine)
    except Exception as ex:  # R-734 : une épreuve qui n'a pas pu tourner n'est pas verte
        print("ROUGE épreuve interrompue : %s: %s" % (type(ex).__name__, ex))
        return 1 if "--sans-sabotage" in argv else 2
    print("VERDICT : %s (%d rouge(s))" % ("VERT" if not ECHECS else "ROUGE", len(ECHECS)))
    return 0 if not ECHECS else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
