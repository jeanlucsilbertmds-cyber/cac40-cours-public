#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_STRATEGIES_A_SORTIR_Mer_02-12-2026.py — Mer 02-12-2026 (Paris). EN ESSAI · épreuve. Simulation uniquement.

LE SENS EN TÊTE. Éprouve le lot SORTIR (BACKLOG A-1148, A-1149, A-1150) : une stratégie IMPOSSIBLE est refusée à
l'entrée avec son numéro de critère (A1 à A8, CONTRATS_DES_FICHIERS.CRITERES_IMPOSSIBLES), un réglage VOULU par Jean-Luc
(objectif très haut, « sans stop », horizon « aucune », stop de 100 % pile) passe, la fiche refusée est écrite au
fichier des mises à part (FICHES_MISES_A_PART) et le traitement continue pour les autres ; et les défauts E1-D2, E1-D3,
E1-D4 sont réparés dans le circuit (mesure, ⓪ PREPARER, point mort). Les fiches éprouvées sont de VRAIES lignes du
registre (R-732), une case changée ; tout se joue sur une COPIE, jamais sur le dépôt. Puis un SABOTAGE par critère et
par réparation : chacun doit faire rougir EXACTEMENT ses épreuves, puis redevenir vert une fois retiré (R-731).

USAGE
    python3 -B tests/EPREUVES_DES_STRATEGIES_A_SORTIR_Mer_02-12-2026.py <source> [<travail>] [--sabotages=S-A1,S-A8,...]
    <source> : la racine d'un worktree du dépôt ; <travail> : un dossier qui n'existe pas encore (omis : un dossier
    jetable, effacé en sortant, comme tests/EPREUVES_DU_CONTRAT_DE_STRATEGIE_Jeu_19-11-2026.py).

① RÔLE — Prouver les huit critères, les réglages voulus, l'isolement par le fichier des mises à part, et les trois
  réparations, chacun avec un sabotage qui le fait tomber.
② CONTEXTE D'APPEL — À la main (le Chat, le relecteur) ; sur GitHub par la table des épreuves longues si le Chat l'y met.
③ ENTRÉE — La ligne de commande (USAGE). Avec « --sonde <racine> » : appel interne, en sous-processus.
④ CONDITIONS D'ENTRÉE — <travail> n'existe pas ; <source> porte programmes/, donnees/ et donnees/combinatoires/.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve ou un sabotage ne se comporte pas comme attendu · 2 une
  épreuve n'a pas pu tourner (R-734).
⑥ TRAITEMENT — ① copie A : programmes/, les .py de la racine, les fichiers du premier niveau de donnees/,
  donnees/combinatoires/ ; deux DERNIÈRES lignes ajoutées au registre de la copie : SORTIR-A3 (la vraie fiche
  C5-EI-PARAMS, tp « -3% ») et SORTIR-TP150 (la vraie fiche C5E10-OBS-V1, tp « +150% ») · ② la sonde intacte : tout
  vert · ③ chaque sabotage : poser, sonder (les épreuves attendues rouges, elles seules), retirer à l'octet, sonder
  (tout vert) · ④ bilan.
⑦ UNITÉ — —
⑧ POURQUOI — Consigne du Chat du 02-12-2026 (lot SORTIR, ④) : « une fiche par critère A (refusée seule, motif exact, les
  autres continuent) + sabotage par critère ; vraies lignes du registre (R-732) ».
⑨ CE QUI CLOCHE — ① Le résultat « aucune opération » de JOUER_LES_VERSIONS (E1-D5) n'est PAS éprouvé ici : il faut une
  chaîne complète ⓪→② ; il l'est par E1 (tests/EPREUVES_PAR_PROPRIETES_DE_LA_CHAINE_Ven_20-11-2026.py, mode des
  centaines, branche du lot E1) sur GitHub. ② L'écriture des mises à part par le détecteur, le teneur, la mesure et la
  porte du juge n'est éprouvée que pour la mesure (MES) et pour ⓪ (ISO) ; les autres le sont par les épreuves du soir
  (SoirFiche, SoirDecide, ProprietesBout). ③ « Les autres continuent » est mesuré à ⓪ par deux lancements successifs.
⑩ EFFET — Écrit sous <travail> seulement.
⑪ TERMINAISON — Chaque programme lancé par la sonde est borné à 300 s, chaque sonde à 600 s. [sort: oui — code]
"""
import csv
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True

# LE CHEMIN DU REGISTRE DES STRATÉGIES SE LIT AU CONTRAT, jamais recopié ici (R-708 : deux écritures d'une même chose
# divergent toujours ; garde-fou G1 de tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py, réparé le
# 21-12-2026). Le contrat du dépôt de cette épreuve est chargé sous un nom propre, sans toucher sys.path ni
# sys.modules : un `import CONTRATS_DES_FICHIERS` fait plus loin depuis une copie reste celui de la copie.
import importlib.util as _iu_du_registre  # noqa: E402
_spec_du_registre = _iu_du_registre.spec_from_file_location("_contrat_du_registre", os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "programmes", "CONTRATS_DES_FICHIERS.py"))
_contrat_du_registre = _iu_du_registre.module_from_spec(_spec_du_registre)
_spec_du_registre.loader.exec_module(_contrat_du_registre)
REGISTRE_DES_STRATEGIES = _contrat_du_registre.REGISTRE_DES_STRATEGIES     # « donnees/<nom du registre> »

CONTRAT = "programmes/CONTRATS_DES_FICHIERS.py"
PREP = "programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py"
MESURE = "programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py"
JUGEMENT = "programmes/MODULE_JUGEMENT.py"
JOUER = "programmes/JOUER_LES_VERSIONS.py"
ENCHAINER = "programmes/ENCHAINER_LA_MOULINETTE.py"
DECLINER = "programmes/DECLINER_LES_STRATEGIES.py"
LABO = "C5-EI-PARAMS"        # vraie fiche du laboratoire (LABO) : le soir ne la lit pas, ses refus sont ceux du contrat
QA = "C5E10-QA-V1"           # vraie fiche suivie par le soir (QA)

# (nom, fichier, texte à remplacer, remplaçant, épreuves qui doivent rougir — elles seules)
SABOTAGES = (
    ("S-A1 le critère A1 n'est plus posé", CONTRAT,
     '            trouves.append(("A1", case, "%s lu %r" % (case, _lu(case))))',
     "            pass", {"SA1"}),
    ("S-A2 le critère A2 n'est plus posé", CONTRAT,
     '        trouves.append(("A2", "tp",', '        (("A2", "tp",', {"SA2"}),
    ("S-A3 le critère A3 n'est plus posé", CONTRAT,
     '            trouves.append(("A3", "tp", "tp lu %r" % _lu("tp")))', "            pass", {"SA3", "ISO"}),
    ("S-A4 le critère A4 n'est plus posé", CONTRAT,
     '            trouves.append(("A4", "sl", "sl lu %r" % sl_texte))', "            pass", {"SA4"}),
    ("S-A5 le critère A5 n'est plus posé", CONTRAT,
     '            trouves.append(("A5", "sl",', '            (("A5", "sl",', {"SA5"}),
    ("S-A5b le stop de 100 % pile est refusé", CONTRAT,
     "        elif sl_v is not None and sl_v > _COMMUN.STOP_MAXIMUM_EN_FRACTION:",
     "        elif sl_v is not None and sl_v >= _COMMUN.STOP_MAXIMUM_EN_FRACTION:", {"PILE"}),
    ("S-A6 le critère A6 n'est plus posé", CONTRAT,
     '        trouves.append(("A6", "horizon", "horizon lu %r" % _lu("horizon")))', "        pass", {"SA6"}),
    ("S-A7 le critère A7 n'est plus posé", CONTRAT,
     '        trouves.append(("A7", "periode", J.bornes_de_la_periode(_lu("periode"))[1]))', "        pass", {"SA7"}),
    ("S-A8 le critère A8 n'est plus posé", CONTRAT,
     "                    a8.append(motif_a8)", "                    pass", {"SA8"}),
    ("S-PM la garde du point mort refuse de nouveau un objectif de 100 % ou plus (E1-D4)", JUGEMENT,
     '    for nom, v in (("sl", sl),):', '    for nom, v in (("tp", tp), ("sl", sl)):', {"PM", "VOULU150", "PREP150"}),
    ("S-MES la mesure lève de nouveau sur un point mort impossible (E1-D2)", MESURE,
     "        if not isinstance(e, _jugement().PointMortImpossible) and (_fnc is None or not isinstance(e, _fnc)):",
     "        if _fnc is None or not isinstance(e, _fnc):", {"MES"}),
    ("S-ISO PREPARER n'écrit plus la mise à part", PREP,
     '        CONTRAT.mettre_a_part_les_refus(racine, ident, manques, "PREPARER ⓪")', "        pass", {"ISO"}),
    ("S-PREP PREPARER borne de nouveau l'objectif à 50 % (E1-D3)", PREP,
     "    if v is None or not POURCENT_MINIMUM <= v <= COMMUN.pourcent_maximum_du_reglage(parametre):",
     "    if v is None or not POURCENT_MINIMUM <= v <= POURCENT_MAXIMUM:", {"PREP150"}),
    ("S-FUS la fusion d'une version recopie de nouveau « 1.5 » tel quel (relu +1,5 %)", JOUER,
     '        f[k] = COMMUN.seuil_de_version_pour_la_fiche(version[k]) if k in ("tp", "sl") else version[k]',
     "        f[k] = version[k]", {"FUS"}),
    ("S-ENC la fiche jugée écrite par ENCHAINER reprend « 1.5 » tel quel (SO-4 ① du RELU Cowork)", ENCHAINER,
     '("tp", COMMUN.seuil_de_version_pour_la_fiche(v["tp"]))', '("tp", v["tp"])', {"ENC"}),
    ("S-DEC DECLINER borne de nouveau l'objectif à 50 % (SO-4 ②)", DECLINER,
     "<= COMMUN.pourcent_maximum_du_reglage(parametre)", "<= PREPARER.POURCENT_MAXIMUM", {"DEC"}),
)


def sonde(racine):
    """Joue les épreuves dans CE processus, modules chargés depuis `racine`/programmes ; affiche un JSON.

    ① RÔLE — Mesurer le lot tel qu'il est écrit dans la copie (intacte ou sabotée), en un processus neuf.
    ② CONTEXTE D'APPEL — `__main__` avec « --sonde », lancé par `lancer_la_sonde`.
    ③ ENTRÉE — `racine` : la copie A.
    ④ CONDITIONS D'ENTRÉE — La copie faite par `copier`.
    ⑤ SORTIE — Aucune valeur rendue ; un JSON {épreuve: [vert, détail]} affiché. [rend: 0]
    ⑥ TRAITEMENT — T0 les deux vraies fiches passent · SA1 à SA8 : la vraie fiche LABO, UNE case changée, refusée avec
      le critère attendu SEUL (relu par `critere_d_un_refus`) · PILE sl « -100% » passe · VOULU150 tp « +150% » passe,
      sans avis · VOULU sl « sans stop », horizon « aucune » et tp « +1% » (A-1140) passent au LABO · PM le point mort
      accepte tp 1,5 et sl 1,0, refuse sl 1,5 · MES la mesure rend « point mort non chiffrable » pour tp « +0.01% » au
      lieu de lever · ISO ⓪ refuse SORTIR-A3 (code 1) et l'écrit au fichier des mises à part (en-tête du contrat, id,
      critère A3, maillon), puis laisse passer C5E10-OBS-V1 (code 0) · PREP150 ⓪ laisse passer SORTIR-TP150 (code 0) ·
      FUS une version « 1.5 » / « 1 » fusionnée par JOUER_LES_VERSIONS.fusionner se relit 1,5 / 1,0.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un processus neuf par mesure : un module saboté ne reste pas en mémoire.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Charge les modules de la copie ; ISO et PREP150 lancent PREPARER, qui écrit sous des dossiers neufs
      voisins de la copie, et ajoute au fichier des mises à part de la copie.
    ⑪ TERMINAISON — Rend la main ; ISO et PREP150 lancent un programme borné à 300 s. [sort: non]
    """
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CONTRATS_DES_FICHIERS as CT
    import JUGE_DES_STRATEGIES as J
    res = {}

    def e(nom, fn):
        try:
            ok, det = fn()
        except Exception as x:          # noqa: BLE001 — une épreuve qui lève est rouge, avec sa raison
            ok, det = False, "LÈVE %s: %s" % (type(x).__name__, x)
        res[nom] = [bool(ok), str(det)[:400]]

    fiches = CT.fiches_du_registre(os.path.join(racine, CT.REGISTRE_DES_STRATEGIES))
    m = lambda f: CT.manques_du_contrat(f, racine, J=J)

    def criteres(refus):
        return {CT.critere_d_un_refus(r) for r in refus} - {CT.CRITERE_HORS_TYPOLOGIE}

    e("T0 les vraies fiches %s et %s passent" % (QA, LABO), lambda: (
        m(fiches[QA]) == [] and m(fiches[LABO]) == [], "QA %s · LABO %s" % (m(fiches[QA]), m(fiches[LABO]))))
    cas = (("SA1", "A1", {"periode": "banane"}), ("SA2", "A2", {"tp": "", "sl": "sans stop", "horizon": "aucune"}),
           ("SA3", "A3", {"tp": "-3%"}), ("SA4", "A4", {"sl": "+2%"}), ("SA5", "A5", {"sl": "-150%"}),
           ("SA6", "A6", {"horizon": "0"}), ("SA7", "A7", {"periode": "2026-03-11 -> 2024-04-29"}),
           ("SA8", "A8", {"tp": "+0.01%"}))
    for nom, numero, cases in cas:
        def un_cas(numero=numero, cases=cases):
            r = m(dict(fiches[LABO], **cases))
            return criteres(r) == {numero} and any(CT.MARQUE_DU_CRITERE % (numero, CT.RAISON_DU_CRITERE[numero])
                                                   in x for x in r), "refus %s" % r
        e("%s %s refusée seule sur %s, motif exact" % (nom, cases, numero), un_cas)
    e("PILE sl « -100% » (100 % pile = sans stop) passe", lambda: (
        m(dict(fiches[LABO], sl="-100%")) == [], m(dict(fiches[LABO], sl="-100%"))))

    def voulu150():
        f = dict(fiches[QA], tp="+150%")
        r, a = m(f), CT.avis_du_contrat(f, J=J)
        return r == [] and not any(x.startswith("tp") for x in a), "refus %s · avis %s" % (r, a)
    e("VOULU150 tp « +150% » : ni refus ni avis (A-1149, A-1150)", voulu150)

    def voulu():
        r = {k: m(dict(fiches[LABO], **c)) for k, c in (("sans stop", {"sl": "sans stop"}),
                                                        ("aucune", {"horizon": "aucune"}), ("+1%", {"tp": "+1%"}))}
        return all(v == [] for v in r.values()), r
    e("VOULU « sans stop », horizon « aucune », tp « +1% » (A-1140) passent au LABO", voulu)

    def pm():
        mj = J.charger_module(os.path.join(racine, JUGEMENT), "jug_sonde")
        mp = J.charger_module(os.path.join(racine, "programmes", "MODULE_POSITIONS.py"), "pos_sonde")
        a = mj.point_mort_en_fractions(1.5, 0.025, mp, "TTE", "2025-06-02")
        b = mj.point_mort_en_fractions(0.04, 1.0, mp, "TTE", "2025-06-02")
        try:
            mj.point_mort_en_fractions(0.04, 1.5, mp, "TTE", "2025-06-02")
            leve = False
        except ValueError:
            leve = True
        return 0 <= a <= 100 and 0 <= b <= 100 and leve, "tp 1,5 → %s · sl 1,0 → %s · sl 1,5 lève : %s" % (a, b, leve)
    e("PM point mort : tp 1,5 et sl 1,0 admis, sl 1,5 refusé (E1-D4)", pm)

    def mes():
        mod = J.charger_module(os.path.join(racine, MESURE), "mes_sonde")
        ops = [{"strategie": "X", "valeur": "TTE", "date_entree": "2025-06-02", "date_sortie": "2025-06-10",
                "pnl_net_eur": "120.5", "pnl_net_convention_eur": "120.5"}]
        s = mod.stats(ops, "pnl_net_eur")
        r = mod.ligne("2026-12-01", "X", "un_jeton", "QA", s, {"tp": "+0.01%", "sl": "-2.5%"}, None, "", "", None,
                      "src", ops)
        return r["verdict_c7"].startswith(mod.PREFIXE_NON_CHIFFRABLE), r["verdict_c7"][:160]
    e("MES la mesure met à part un point mort impossible au lieu de lever (E1-D2)", mes)

    def lancer_prep(ident):
        sortie = tempfile.mkdtemp(prefix="sortie_prep_", dir=os.path.dirname(racine))
        p = subprocess.run([sys.executable, "-B", os.path.join(racine, PREP),
                            os.path.join(racine, CT.REGISTRE_DES_STRATEGIES), ident,
                            os.path.join(racine, "donnees/combinatoires/VOISINAGE.csv"), "E01", sortie],
                           capture_output=True, text=True, timeout=300)
        return p.returncode, p.stdout + p.stderr

    def iso():
        f_map = os.path.join(racine, CT.FICHES_MISES_A_PART)
        avant = open(f_map, encoding="utf-8").read() if os.path.exists(f_map) else ""
        c1, o1 = lancer_prep("SORTIR-A3")
        c2, o2 = lancer_prep("C5E10-OBS-V1")
        lignes = list(csv.reader(io.StringIO(open(f_map, encoding="utf-8").read()))) if os.path.exists(f_map) else []
        neuves = [l for l in lignes[1:] if l and l[0] == "SORTIR-A3"]
        ok = (c1 == 1 and c2 == 0 and lignes and lignes[0] == CT.FICHE_MISE_A_PART and len(neuves) >= 1
              and all(l[1] == "A3" and l[3] == "PREPARER ⓪" for l in neuves)
              and not any(l and l[0] == "C5E10-OBS-V1" for l in lignes[1:]) and avant == "")
        return ok, "SORTIR-A3 code %d · OBS-V1 code %d · lignes %s" % (c1, c2, lignes[:3])
    e("ISO ⓪ met à part SORTIR-A3 (critère A3), puis C5E10-OBS-V1 passe", iso)

    def prep150():
        c, o = lancer_prep("SORTIR-TP150")
        return c == 0, "code %d : %s" % (c, " | ".join(l.strip() for l in o.splitlines() if "tp" in l)[:300])
    e("PREP150 ⓪ laisse passer un objectif de +150 % (E1-D3)", prep150)

    def fus():
        # LA VERSION « 1.5 » (fraction de la combinatoire, +150 %) FUSIONNÉE DANS LA VRAIE FICHE C5E10-OBS-V1 : le juge
        # doit y relire 1,5 et non 0,015 (rejeu d'E1 du 02-12-2026, PROP-C030) ; une version sous 1 ne change pas.
        sys.path.insert(0, os.path.join(racine, "programmes"))
        import JOUER_LES_VERSIONS as JV
        fiche = fiches["C5E10-OBS-V1"]
        haut = JV.fusionner(fiche, dict({k: fiche[k] for k in JV.REGLAGES}, tp="1.5", sl="1"))
        bas = JV.fusionner(fiche, dict({k: fiche[k] for k in JV.REGLAGES}, tp="0.04", sl="0.025"))
        lu = (J.seuil_de_la_fiche(haut, "tp"), J.seuil_de_la_fiche(haut, "sl"), bas["tp"], bas["sl"])
        return lu == (1.5, 1.0, "0.04", "0.025"), "lu %s" % (lu,)
    e("FUS une version à +150 % / 100 % fusionnée garde sa valeur ; sous 1, le texte est inchangé", fus)

    def enc():
        # LA FICHE DE LA VERSION RETENUE, ÉCRITE AU REGISTRE DE LA COPIE PAR L'ENCHAÎNEUR (étape juger) : tp « 1.5 »
        # (+150 %) doit s'y relire 1,5 (SO-4 ① du RELU Cowork du 02-12-2026).
        import ENCHAINER_LA_MOULINETTE as EN
        base = fiches["C5E10-OBS-V1"]
        EN.ajouter_la_fiche(racine, "C5E10-OBS-V1", "E01", {"id_version": "SORTIR-ENC", "tp": "1.5", "sl": "0.025",
                                                             "horizon": base["horizon"], "univers": base["univers"]})
        f = CT.fiches_du_registre(os.path.join(racine, CT.REGISTRE_DES_STRATEGIES))["SORTIR-ENC"]
        return J.seuil_de_la_fiche(f, "tp") == 1.5, "tp écrit %r" % f.get("tp")
    e("ENC la fiche jugée écrite par ENCHAINER garde +150 %", enc)

    def dec():
        import DECLINER_LES_STRATEGIES as DE
        a, b = DE.normaliser("tp", "150"), DE.normaliser("sl", "150")
        return a is not None and b is None, "tp 150 -> %r · sl 150 -> %r" % (a, b)
    e("DEC DECLINER admet un objectif de 150 %, refuse un stop de 150 % (A-1150)", dec)
    # LE FICHIER DES MISES À PART EST REMIS À ZÉRO pour la sonde suivante (ISO exige qu'il parte vide)
    f_map = os.path.join(racine, CT.FICHES_MISES_A_PART)
    if os.path.exists(f_map):
        os.remove(f_map)
    print(json.dumps(res, ensure_ascii=False))


def copier(source, travail):
    """Fabrique la copie A sous `travail` et rend son chemin.

    ① RÔLE — Ne jamais éprouver sur le dépôt.
    ② CONTEXTE D'APPEL — `main`, une fois.
    ③ ENTRÉE — `source` : la racine du worktree ; `travail` : le dossier de travail (créé ici).
    ④ CONDITIONS D'ENTRÉE — `travail` n'existe pas.
    ⑤ SORTIE — UNE valeur : la racine A. [rend: 1]
    ⑥ TRAITEMENT — programmes/ (sans __pycache__), les .py de la racine, les fichiers du premier niveau de donnees/,
      donnees/combinatoires/ ; puis deux DERNIÈRES lignes au registre (la dernière ligne d'un identifiant fait foi,
      décision n°83) : SORTIR-A3 = la vraie dernière ligne de C5-EI-PARAMS, tp « -3% » ; SORTIR-TP150 = celle de
      C5E10-OBS-V1, tp « +150% ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-732 : des VRAIES lignes, une case changée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `travail`.
    ⑪ TERMINAISON — Rend la main ; lève FileExistsError si `travail` existe, AssertionError si une fiche manque.
      [sort: non]
    """
    os.makedirs(travail)
    A = os.path.join(travail, "A")
    shutil.copytree(os.path.join(source, "programmes"), os.path.join(A, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    for n in os.listdir(source):
        if n.endswith(".py") and os.path.isfile(os.path.join(source, n)):
            shutil.copy2(os.path.join(source, n), os.path.join(A, n))
    os.makedirs(os.path.join(A, "donnees"))
    for n in os.listdir(os.path.join(source, "donnees")):
        p = os.path.join(source, "donnees", n)
        if os.path.isfile(p):
            shutil.copy2(p, os.path.join(A, "donnees", n))
    shutil.copytree(os.path.join(source, "donnees", "combinatoires"), os.path.join(A, "donnees", "combinatoires"))
    reg = os.path.join(A, *REGISTRE_DES_STRATEGIES.split("/"))
    texte = open(reg, encoding="utf-8").read()
    lignes = texte.split("\n")
    entete = next(l for l in lignes if l.startswith("id,") or ",univers," in l)
    toutes = list(csv.DictReader(lignes[lignes.index(entete):]))
    tampon = io.StringIO()
    w = csv.DictWriter(tampon, fieldnames=next(csv.reader([entete])), lineterminator="\n")
    for ident, nouveau, cases in ((LABO, "SORTIR-A3", {"tp": "-3%"}), ("C5E10-OBS-V1", "SORTIR-TP150", {"tp": "+150%"})):
        trouvees = [r for r in toutes if r.get("id") == ident]
        assert trouvees, "%s absente du registre" % ident
        w.writerow(dict(trouvees[-1], id=nouveau, **cases))
    open(reg, "a", encoding="utf-8").write(("" if texte.endswith("\n") else "\n") + tampon.getvalue())
    return A


def lancer_la_sonde(A):
    """Lance la sonde dans un processus neuf ; rend le dictionnaire des épreuves.

    ① RÔLE — Mesurer la copie À CET INSTANT.
    ② CONTEXTE D'APPEL — `main`, une fois intacte, puis deux fois par sabotage.
    ③ ENTRÉE — `A` : la racine de la copie.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {épreuve: [vert, détail]}. [rend: 1]
    ⑥ TRAITEMENT — `python3 -B <ce fichier> --sonde <A>`, dernière ligne lue en JSON.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un processus neuf : aucun module chargé ne survit au sabotage suivant.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de la sonde.
    ⑪ TERMINAISON — Rend la main ; lève RuntimeError sans JSON, subprocess.TimeoutExpired au-delà de 600 s.
      [sort: non]
    """
    p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--sonde", A],
                       capture_output=True, text=True, timeout=600, cwd=A)
    try:
        return json.loads(p.stdout.strip().splitlines()[-1])
    except (IndexError, ValueError):
        raise RuntimeError("la sonde n'a pas rendu de JSON (code %d) : %s" % (p.returncode, (p.stdout + p.stderr)[-800:]))


def main(argv):
    """Rend le code de sortie : copie, épreuves, sabotages, bilan.

    ① RÔLE — Le déroulé (⑥ de l'en-tête).
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` : [programme, source], puis facultativement travail, puis facultativement « --sabotages=… ».
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête.
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1]
    ⑥ TRAITEMENT — ① copie · ② sonde intacte, tout vert · ③ chaque sabotage choisi : poser, sonder (EXACTEMENT les
      épreuves attendues rouges), retirer à l'octet, sonder (tout vert) · ④ « SABOTAGES JOUÉS : n sur N », bilan.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous <travail> ; affiche.
    ⑪ TERMINAISON — Rend la main ; `__main__` passe le code à `sys.exit`. [sort: non]
    """
    choix = [a.split("=", 1)[1].split(",") for a in argv[2:] if a.startswith("--sabotages=")]
    inconnus = sorted(set(sum(choix, [])) - {n.split(" ")[0] for n, *_ in SABOTAGES})
    places = len(argv) - 1 - len(choix)
    if places not in (1, 2) or len(choix) > 1 or inconnus or any(a.startswith("--") for a in argv[1:1 + places]):
        if inconnus:
            print("sabotages inconnus : %s" % inconnus)
        print(__doc__.split("① RÔLE")[0])
        return 2
    source = os.path.abspath(argv[1])
    jetable = None
    if places == 2:
        travail = os.path.abspath(argv[2])
    else:
        jetable = tempfile.mkdtemp(prefix="sortir_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
        travail = os.path.join(jetable, "travail")
        print("DOSSIER DE TRAVAIL FABRIQUÉ : %s (effacé en sortant)" % travail)
    try:
        A = copier(source, travail)
        rouge = 0
        print("— LOT SORTIR INTACT —")
        for k, (ok, det) in lancer_la_sonde(A).items():
            print("  %s %s\n      %s" % ("✅" if ok else "❌", k, det))
            rouge += not ok
        joues = 0
        for nom, fichier, avant, apres, attendues in SABOTAGES:
            if choix and nom.split(" ")[0] not in choix[0]:
                continue
            joues += 1
            cible = os.path.join(A, fichier)
            original = open(cible, "rb").read()
            texte = original.decode("utf-8")
            if texte.count(avant) != 1:
                raise RuntimeError("%s : le texte à saboter n'est pas unique (%d)" % (nom, texte.count(avant)))
            open(cible, "w", encoding="utf-8").write(texte.replace(avant, apres))
            sab = lancer_la_sonde(A)
            open(cible, "wb").write(original)
            retire = lancer_la_sonde(A)
            rouges = {k.split(" ")[0] for k, (ok, _) in sab.items() if not ok}
            verts = all(ok for ok, _ in retire.values()) and open(cible, "rb").read() == original
            juste = rouges == attendues
            print("— %s — posé : %s %s (attendu %s) ; retiré : %s" % (
                nom, "ROUGE" if rouges else "VERT", sorted(rouges), sorted(attendues),
                "VERT ✅" if verts else "ROUGE ❌") + ("" if juste else "  ❌"))
            for k, (ok, det) in sab.items():
                if not ok:
                    print("      %s sous sabotage : %s" % (k.split(" ")[0], det[:200]))
            rouge += (not juste) + (not verts)
        attendus = len(set(choix[0])) if choix else len(SABOTAGES)
        print("SABOTAGES JOUÉS : %d sur %d%s" % (joues, attendus, "" if choix else " (la série entière)"))
        rouge += joues != attendus
        print("BILAN : %s" % ("TOUT TIENT" if not rouge else "%d défaut(s)" % rouge))
        return 0 if not rouge else 1
    except (OSError, RuntimeError, AssertionError, subprocess.TimeoutExpired) as x:
        print("ÉPREUVE IMPOSSIBLE (R-734) : %s: %s" % (type(x).__name__, x))
        return 2
    finally:
        if jetable:
            shutil.rmtree(jetable, ignore_errors=True)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--sonde":
        sonde(sys.argv[2])
        sys.exit(0)
    sys.exit(main(sys.argv))
