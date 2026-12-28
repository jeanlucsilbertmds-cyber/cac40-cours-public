#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_REUNION_I1_Sam_28-11-2026.py — Sam 28-11-2026 (Paris), réunion I1 du plan R505. Simulation
uniquement : des opérations FICTIVES, aucun ordre réel, aucune stratégie réelle jouée.

LE SENS EN TÊTE — La réunion des lots du plan R505 (branche lot-r505-I1) devait résoudre les cinq contradictions de la
relecture neuve V2 (preuves/V2_RELU.md) et trois sabotages restés verts qui « peuvent fausser un verdict ». Ce fichier
éprouve CE QUE LA RÉUNION A CHANGÉ, une propriété par cas, et sabote chaque correction pour montrer que son cas rougit.

① RÔLE — Les épreuves de la réunion I1 : C1 (une seule règle « position non terminée »), C2 (AFFICHAGE_EN_CAS_2), C3 (k
  du juge par ressemblance), C5 (A-1117 : opérations sans type exclues du contrôle 2 et comptées), le jour absent du
  découpage jamais admis, la mise à part non jetée dans la porte du juge.
② CONTEXTE D'APPEL — À la main ou par GitHub : `python3 -B tests/EPREUVES_DE_LA_REUNION_I1_Sam_28-11-2026.py <racine>
  [--saboter]`.
③ ENTRÉE — La racine d'un dépôt (programmes/ dessous).
④ CONDITIONS D'ENTRÉE — numpy (pour `k_du_juge`).
⑤ SORTIE — Le code de sortie : 0 tout vert (et, avec --saboter, chaque sabotage mord) ; 1 sinon ; 2 si une cible de
  sabotage est introuvable ou si le contrôle n'a pas pu tourner (R-734).
⑥ TRAITEMENT — Z0 sur une copie intacte, puis chaque sabotage sur une copie.
⑦ UNITÉ — Euros ; probabilités.
⑧ POURQUOI — R-731 : une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration.
⑨ CE QUI CLOCHE — ① La grille (contrôle ⑥ décidé par le seul « meme_type ») s'éprouve dans EPREUVES_B_DU_BLOC_5A
  (G2, G2c), pas ici. ② Aucun cas ne tire de VRAIE ligne de nos fichiers, sauf R8 (le découpage du jour même réel,
  première séance de l'indice) : les autres sont des opérations fictives (R-732 partiel, dit dans la note).
⑩ EFFET — Dossiers temporaires, effacés.
⑪ TERMINAISON — Chaque relance est bornée à 600 s.
"""
import ast
import math
import os
import shutil
import subprocess
import sys
import tempfile

SABOTAGES = {
    "S1_predicat_motif_seul": [("MODULE_JUGEMENT.py",
                                '    return o.get("motif") == _commun().MOTIF_FIN_DES_DONNEES or not o.get("date_sortie")\n',
                                '    return o.get("motif") == _commun().MOTIF_FIN_DES_DONNEES\n')],
    # S2, S6 recalés le 02-12-2026 (lot A645, A-1154) sur le code d'après la décision ; même intention (la marque recopiée
    # par le motif seul). S5 et S8 RETIRÉS le même jour : la purge ne lit plus la marque (une non terminée, vendue au
    # dernier cours, est purgée par sa date ; épreuve JugeSansStop R5/J4), et `_operations_jugees` rend désormais TOUT
    # par décision (A-1154) — rendre tout n'est plus un sabotage.
    "S2_mise_a_part_recopiee": [("MODULE_JUGEMENT.py", "    a_part = [o for o in toutes if est_non_terminee(o)]",
                                 '    a_part = [o for o in toutes if o.get("motif") == "FIN_DES_DONNEES"]')],
    "S3_w2d_copie_locale": [("MODULE_PARCOURS_A_UN_JETON.py", "    return MODULE_JUGEMENT.est_non_terminee(o)",
                             '    return o.get("motif") == COMMUN.MOTIF_FIN_DES_DONNEES')],
    "S4_w2d_sans_latent": [("MODULE_PARCOURS_A_UN_JETON.py",
                            '            "resultat_latent_non_terminees_eur": a_part["resultat_latent_eur"],',
                            '            "resultat_latent_non_terminees_eur": 0.0,')],
    "S6_resumer_motif_seul": [("JUGE_DES_STRATEGIES.py", "    ouvertes = [o for o in ops if _non_terminee(o)]\n",
                               "    ouvertes = [o for o in ops if o[\"motif\"] == MOTIF_FIN_DES_DONNEES]\n")],
    "S7_porte_jette_la_mise_a_part": [("JUGER_UNE_FICHE.py", "        jeu, _non_terminees = _operations_jugees(jeu)\n",
                                       "        _jeu_t, _non_terminees = _operations_jugees(jeu)\n")],
    "S9_affichage_sans_A1103": [("MODULE_JUGEMENT.py",
                                 'AFFICHAGE_EN_CAS_2 = ("gain_bat_zero", "observations_independantes")',
                                 'AFFICHAGE_EN_CAS_2 = ("gain_bat_zero",)')],
    "S10_jour_absent_calme": [("MODULE_QUAND_JOUER.py", "    return decoupage.types.get(date_signal, INCONNU) in ens",
                               '    return decoupage.types.get(date_signal, "HAUSSE_CALME") in ens')],
    "S11_sans_type_non_exclu": [("MODULE_CONTROLE_2_DU_HASARD.py",
                                 "        gardees = [o for o in (ops or []) if o.get(\"date_signal\") not in dates_sans_type]",
                                 "        gardees = list(ops or [])")],
    "S12_sans_type_non_compte": [("MODULE_CONTROLE_2_DU_HASARD.py",
                                  '            "operations_exclues_sans_type": exclues,',
                                  '            "operations_exclues_sans_type": 0 if exclues is not None else None,')],
    "S13_sans_achat_admis": [("MODULE_CONTROLE_2_DU_HASARD.py", '    if rendu.get("operations_sans_achat_tirable"):',
                              "    if False:")],
    "S14_k_du_registre": [("JUGER_UNE_FICHE.py", "    k = k_r if k_r is not None else \"INCONNU\"",
                           "    k = k_r if k_r is not None else (bilan[\"k\"] or {}).get(\"valeur\", \"INCONNU\")")],
    "S15_series_entete_non_confrontee": [("COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                                          "        if list(r.fieldnames or []) != list(CT.SERIE_D_UNE_VERSION_ENVOYEE):",
                                          "        if False:")],   # indentation recalée (A-1294 : `_lire_les_lignes`)
    # S16 recalé le 28-11-2026 (lot I1FIX) : la case est désormais suivie de celles d'A-1118 (b) et de W2bFIX-1
    "S16_etalon_sans_signaux": [("MODULE_JUGEMENT.py", '                   "signaux_sans_type": sorted(set(signaux_sans_type)),\n',
                                 "")],
    # lot I1FIX (28-11-2026) : A-1118 (b), W2a-N3, W2bFIX-1 — chacun retire la propriété que garde R13, R14 ou R15
    "S17_absent_exclu_comme_2000": [("MODULE_JUGEMENT.py",
                                     '            if t is None:\n                signaux_absents.append(o["date_signal"])\n'
                                     '            elif t == "INCONNU":\n',
                                     '            if t is None or t == "INCONNU":\n')],
    "S18_absent_non_verifie": [("MODULE_CONTROLE_2_DU_HASARD.py", "    if absentes:\n", "    if False:\n")],
    "S19_tirages_formule_seule": [("MODULE_CONTROLE_2_DU_HASARD.py",
                                   "    n = max(1, int(inverse))\n    while 1.0 / n >= seuil:",
                                   "    n = int(inverse) + 1\n    while False:")],   # l'ancienne formule, W2a-N3 (cible recalée par I1FIX2, D6)
    # S20 recalé le 28-11-2026 (lot I1FIX2) : A-1128 a remplacé le saut par le remplacement ; même visée (R15)
    # S20 retourné le 02-12-2026 (lot A645, A-1154) : il REMET l'exclusion du tiré non terminé ; R15 et R17 rougissent
    # S20 recalé le 13-12-2026 (A-1471) sur le texte du MOTIF DÉCALÉ : même intention (le tiré non terminé exclu de la
    # somme au lieu d'être compté au dernier cours) ; R15 et R17 rougissent
    "S20_tire_non_termine_exclu": [("MODULE_JUGEMENT.py",
                                    "                if est_non_terminee(op):\n"
                                    "                    non_termines += 1             # A-1154 : gardée au dernier cours, comptée à part\n",
                                    "                if est_non_terminee(op):\n"
                                    "                    non_termines += 1             # A-1154 : gardée au dernier cours, comptée à part\n"
                                    "                    continue\n")],
    # lot I1FIX2 (28-11-2026) : A-1128 (R16, R17), D6 (R18), D1 (R19), D4 (R16) ; la lecture du registre par la porte
    # (D1 en intégration) et l'instant passé à k_du_juge (D2) se sabotent dans EPREUVES_J_PORTE_D_ENTREE (V12)
    # S21 recalé le 13-12-2026 (A-1471) : même intention — l'achat sans lendemain est SAUTÉ (la grappe est gardée
    # sans lui) au lieu d'être remplacé par un autre départ ; R20 rougit (moins de 20 opérations par tirage)
    "S21_saut_remis_au_lieu_du_remplacement": [("MODULE_JUGEMENT.py",
                                                "                    if not nonnes:\n                        tirees = jouees\n",
                                                "                    if True:\n"
                                                "                        tirees = [x for x in jouees if x is not None]\n")],
    "S22_borne_d_A1128_non_verifiee": [("MODULE_CONTROLE_2_DU_HASARD.py", '    if rendu["operations_sans_achat_termine"]:\n',
                                        "    if False:\n")],
    "S23_seuil_sous_normal_admis": [("MODULE_CONTROLE_2_DU_HASARD.py", "    if not math.isfinite(inverse):\n", "    if False:\n")],
    "S24_non_termines_tus_par_le_controle": [("MODULE_CONTROLE_2_DU_HASARD.py",
                                              '            "achats_tires_non_termines": (rendu or {}).get("achats_tires_non_termines"),\n', "")],
    # lot I1FIX3 (29-11-2026) : I1-10 (R20 : S27, et S20 recalé), A-1133 (R21 : S29, S30), L5-2 (R22 : S31)
    # S27 recalé le 02-12-2026 (lot A645) : même intention — un achat de dernière séance (None) sauté au lieu d'être remplacé
    # S27 recalé le 13-12-2026 (A-1471) : même intention — un achat de dernière séance fait abandonner la grappe pour
    # ce tirage au lieu de la replacer ; R20 rougit (la borne compte ses opérations, contrôle INCONNU au lieu de BLOQUE)
    "S27_achat_de_derniere_seance_saute": [("MODULE_JUGEMENT.py",
                                            "                    non_termines += nonnes\n",
                                            "                    non_termines += nonnes\n                    break\n")],
    "S31_apres_coup_admis": [("MODULE_QUAND_JOUER.py", '    if not getattr(decoupage, "jour_meme", False):\n',
                              "    if False:\n")],
    "S32_forme_de_la_loi_non_lue": [("MODULE_JUGEMENT.py",
                                     '        m = re.match(r"^\\s*(\\d{1,3}(?:[ \\u00a0\\u202f]\\d{3})+|',
                                     '        m = None and re.match(r"^\\s*(\\d{1,3}(?:[ \\u00a0\\u202f]\\d{3})+|')],
    "S29_plafond_retire": [("MODULE_CONTROLE_2_DU_HASARD.py", "        if exige > plafond:\n", "        if False:\n")],
    "S30_plafond_illisible_admis": [("MODULE_CONTROLE_2_DU_HASARD.py", "        if plafond is None:\n            return fin(",
                                     "        if False:\n            return fin(")],
    "S26_jugement_non_juge_compte": [("COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                                      '        if d <= limite and res["verdict"] != "NON JUGEABLE":\n',
                                      "        if d <= limite:\n")],
}


def lancer(racine, sabotage):
    """Copie programmes/, applique un sabotage, relance ce fichier en « --cas » et rend (code, sortie).
    ① RÔLE — Un passage sur une copie, intacte (Z0) ou sabotée. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `racine` ;
    `sabotage` : un nom de SABOTAGES ou None. ④ CONDITIONS D'ENTRÉE — programmes/ existe. ⑤ SORTIE — DEUX valeurs : le
    code (2 si une cible est introuvable) et la sortie. [rend: 2] ⑥ TRAITEMENT — copier, remplacer (texte présent une
    fois exactement), relancer. ⑦ UNITÉ — — ⑧ POURQUOI — R-731 : le sabotage porte sur une COPIE. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — un dossier temporaire, effacé. ⑪ TERMINAISON — bornée à 600 s. [sort: non]"""
    tmp = tempfile.mkdtemp(prefix="I1_epreuve_")
    try:
        prog = os.path.join(tmp, "programmes")
        shutil.copytree(os.path.join(racine, "programmes"), prog, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        # lot I1FIX3 : le vrai fichier des seuils en attente (le plafond d'A-1133, R21), s'il est là
        seuils = os.path.join(racine, "donnees", "SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv")
        if os.path.isfile(seuils):
            os.makedirs(os.path.join(tmp, "seuils_reels", "donnees"))
            shutil.copy2(seuils, os.path.join(tmp, "seuils_reels", "donnees"))
        # lot I1FIX3 : la loi v2 telle que travail-carte la porte (copie versée au dépôt), pour R21e
        loi = os.path.join(racine, "echanges", "preuves_I1FIX3", "loi_R505_v2_travail-carte_0ad8edf63.md")
        if os.path.isfile(loi):
            shutil.copy2(loi, os.path.join(tmp, "loi_v2.md"))
        for fichier, avant, apres in (SABOTAGES[sabotage] if sabotage else []):
            p = os.path.join(prog, fichier)
            s = open(p, encoding="utf-8").read()
            if s.count(avant) != 1:
                return 2, "CIBLE INTROUVABLE (%d fois) dans %s : %r" % (s.count(avant), fichier, avant[:70])
            open(p, "w", encoding="utf-8").write(s.replace(avant, apres))
        try:
            r = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--cas", tmp],
                               capture_output=True, text=True, timeout=600)
            return r.returncode, r.stdout + r.stderr
        except subprocess.TimeoutExpired:
            return 1, "DÉLAI DÉPASSÉ"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def cas(racine):
    """Joue les cas sur la copie `racine` et rend le nombre de rouges.
    ① RÔLE — Les propriétés de la réunion I1. ② CONTEXTE D'APPEL — `main --cas`. ③ ENTRÉE — la racine de la copie.
    ④ CONDITIONS D'ENTRÉE — programmes/ sous la racine. ⑤ SORTIE — UNE valeur : le nombre de rouges. [rend: 1]
    ⑥ TRAITEMENT — R1 à R22, chacun isolé (une exception est un rouge). ⑦ UNITÉ — euros. ⑧ POURQUOI — R-731.
    ⑨ CE QUI CLOCHE — voir l'en-tête. ⑩ EFFET — affiche ; un dossier temporaire pour R12. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    prog = os.path.join(racine, "programmes")
    sys.path.insert(0, prog)
    import MODULE_JUGEMENT as J
    import MODULE_PARCOURS_A_UN_JETON as P
    import JUGE_DES_STRATEGIES as JS
    import JUGER_UNE_FICHE as JUF
    import MODULE_QUAND_JOUER as QJ
    import MODULE_CONTROLE_2_DU_HASARD as C2
    import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as KR
    rouges = []

    def ok(nom, cond, detail=""):
        print("%s %s %s" % ("VERT " if cond else "ROUGE", nom, detail))
        if not cond:
            rouges.append(nom)

    def essai(nom, f):
        try:
            f()
        except Exception as ex:   # une exception est un rouge, jamais un silence (R-734)
            ok(nom + " (exception)", False, "%s: %s" % (type(ex).__name__, ex))

    FIN = "FIN_DES_DONNEES"
    # la table minimale des 30 % : la barre et le plafond d'A-1133 (lot I1FIX3), la valeur du plafond LUE au vrai
    # fichier des seuils en attente quand la copie le porte (R-732), sinon la ligne manque et le contrôle doit le dire
    TABLE_30 = {"seuil_du_hasard": {"valeur": "0,05 ÷ k"}}
    try:
        TABLE_30.update({c: v for c, v in J.table_des_seuils_en_attente(os.path.join(racine, "seuils_reels")).items()
                         if c == "tirages_du_hasard_maximum"})
    except Exception:   # noqa: BLE001 — une lecture qui tombe laisse la ligne absente : R21 rougit
        pass
    tp_ok = {"motif": "OBJECTIF", "date_signal": "2030-01-07", "date_sortie": "2030-01-10", "net": 300.0}
    fin = {"motif": FIN, "date_signal": "2030-01-08", "date_sortie": "2030-01-20", "net": -500.0}
    sans_sortie = {"motif": "OBJECTIF", "date_signal": "2030-01-09", "date_sortie": "", "net": -200.0}
    horizon = {"motif": "HORIZON", "date_signal": "2030-01-06", "date_sortie": "2030-01-15", "net": 50.0}
    quatre = [tp_ok, fin, sans_sortie, horizon]
    attendu = [False, True, True, False]

    def r1():
        ok("R1 est_non_terminee : FIN_DES_DONNEES ou sortie absente, pas OBJECTIF ni HORIZON datés",
           [J.est_non_terminee(o) for o in quatre] == attendu, [J.est_non_terminee(o) for o in quatre])
    essai("R1", r1)

    def r2():
        # A-1154 (Jean-Luc, 02-12-2026 à 16h04, remplace A-1108) : les non terminées sont COMPTÉES, et relevées à part
        t, a = J.mettre_a_part_les_non_terminees([dict(o) for o in quatre])
        ok("R2 relevé (A-1154) : 2 non terminées relevées, résultat −700 €, les 4 opérations gardées",
           a["n"] == 2 and abs(a["resultat_latent_eur"] + 700) < 1e-9 and len(t) == 4, (a, len(t)))
    essai("R2", r2)

    def r3():
        ok("R3 W2d : _non_terminee rend ce que rend la règle unique",
           [P._non_terminee(o) for o in quatre] == [J.est_non_terminee(o) for o in quatre] == attendu)
        r = P._resumer({"pris": [dict(tp_ok, valeur="AI"), dict(fin, valeur="OR"), dict(sans_sortie, valeur="MC")]}, 1.0)
        ok("R3b W2d _resumer : 2 non terminées, résultat −700 €, gain −400 € (300 − 500 − 200, A-1154)",
           r["non_terminees"] == 2 and abs(r.get("resultat_latent_non_terminees_eur", 1) + 700) < 1e-9
           and abs(r["gain_net_eur"] + 400) < 1e-9, {k: r.get(k) for k in ("non_terminees", "gain_net_eur",
                                                                             "resultat_latent_non_terminees_eur")})
    essai("R3", r3)

    def r4():
        # R-708 sur tout programmes/ : AUCUNE comparaison au motif FIN_DES_DONNEES hors de la règle unique, sauf la plus
        # longue opération du juge (autre question, ⑨ ② d'est_non_terminee) et l'écrivain du motif (MODULE_POSITIONS).
        # Motif calibré : il trouve la règle unique elle-même (cas qui doit être trouvé).
        trouves = []
        for nom in sorted(os.listdir(prog)):
            if not nom.endswith(".py"):
                continue
            arbre = ast.parse(open(os.path.join(prog, nom), encoding="utf-8").read())
            for f in [n for n in ast.walk(arbre) if isinstance(n, ast.FunctionDef)]:
                for n in ast.walk(f):
                    if isinstance(n, ast.Compare):
                        txt = ast.unparse(n)
                        if "MOTIF_FIN_DES_DONNEES" in txt or "'FIN_DES_DONNEES'" in txt or '"FIN_DES_DONNEES"' in txt:
                            trouves.append("%s:%s" % (nom, f.name))
        trouves = sorted(set(trouves))
        permis = {"MODULE_JUGEMENT.py:est_non_terminee", "JUGE_DES_STRATEGIES.py:duree_d_embargo_sans_horizon"}
        autres = [t for t in trouves if t not in permis and not t.startswith("MODULE_POSITIONS.py:")
                  and not t.startswith("EPREUVES")]
        ok("R4 calibrage : la règle unique est trouvée par le motif", "MODULE_JUGEMENT.py:est_non_terminee" in trouves,
           trouves[:6])
        ok("R4b R-708 : aucune autre reconnaissance d'une position non terminée", not autres, autres[:8])
    essai("R4", r4)

    def r5():
        r = JS.resumer([dict(tp_ok, valeur="AI"), dict(sans_sortie, valeur="MC")])
        ok("R5 resumer du juge : la position sans sortie est comptée (n = 2, total +100 €) et redite à part (1, −200 €)",
           r.get("fin_des_donnees") == {"n": 1, "net": -200.0} and r["n"] == 2 and r["net"] == 100.0,
           (r.get("fin_des_donnees"), r.get("n"), r.get("net")))
    essai("R5", r5)

    def r6():
        # lot V (03-12-2026, A-1068 (c)) : une opération du juge porte toujours son gain glissement payé
        jeu = {"ops": [dict(o, net_glissement_paye=o["net"] - 7.0) for o in quatre], "autre": 1}
        j2, a = JUF._operations_jugees(jeu)
        sans = None
        try:
            JUF._operations_jugees({"ops": [dict(o) for o in quatre]})
        except ValueError as e:
            sans = str(e)
        ok("R6c porte (lot V) : le gain jugé est glissement compris (net − 7 €) ; une opération sans glissement lève",
           [o["net"] for o in j2["ops"]] == [o["net"] - 7.0 for o in quatre]
           and [o["net_frais_et_taxe"] for o in j2["ops"]] == [o["net"] for o in quatre] and sans is not None,
           ([o["net"] for o in j2["ops"]], sans))
        ok("R6 porte : _operations_jugees garde les 4 opérations et relève les 2 non terminées (A-1154)",
           len(j2["ops"]) == 4 and a["n"] == 2
           and len(jeu["ops"]) == 4 and j2["autre"] == 1, (len(j2["ops"]), a["n"]))
        src = open(os.path.join(prog, "JUGER_UNE_FICHE.py"), encoding="utf-8").read()
        # (28-12-2026) ces gestes vivent depuis le 03-12-2026 dans `_apres_le_regard`, que la porte d'une fiche ET celle d'un
        # envoi appellent chacune une fois ; aucune des deux n'a de second jeu, hasard ou mesure à elle (vérifié ici)
        toutes = {n.name: n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef)}
        f = toutes["_apres_le_regard"]
        gestes = ("_operations_jugees", "mesurer", "_hasard_ou_sa_raison", "J.point_mort_des_operations")
        ailleurs = [(nom, ast.unparse(n.func)) for nom, g in toutes.items() if g is not f for n in ast.walk(g)
                    if isinstance(n, ast.Call) and ast.unparse(n.func) in gestes]
        portes = [sum(isinstance(n, ast.Call) and ast.unparse(n.func) == "_apres_le_regard" for n in ast.walk(toutes[p]))
                  for p in ("_juger_une_fiche_dans_la_fenetre", "_juger_un_envoi_dans_la_fenetre")]
        affect = [n for n in ast.walk(f) if isinstance(n, ast.Assign) and isinstance(n.value, ast.Call)
                  and ast.unparse(n.value.func) == "_operations_jugees"]
        lien = (len(affect) == 1 and isinstance(affect[0].targets[0], ast.Tuple)
                and ast.unparse(affect[0].targets[0].elts[0]) == "jeu" and ast.unparse(affect[0].value.args[0]) == "jeu")
        ligne = affect[0].lineno if affect else 10 ** 9
        appels = {}
        for n in ast.walk(f):
            if isinstance(n, ast.Call):
                appels.setdefault(ast.unparse(n.func), []).append(n.lineno)
        apres = [min(appels.get(x, [0])) for x in ("mesurer", "_hasard_ou_sa_raison", "J.point_mort_des_operations")]
        ok("R6b porte : le jeu MIS À PART remplace le jeu (jeu = …) avant le Kelly, le hasard et le point mort",
           lien and all(ligne < x for x in apres) and not ailleurs and portes == [1, 1],
           (lien, ligne, apres, ailleurs, portes))
    essai("R6", r6)

    def r7():
        ok("R7 AFFICHAGE_EN_CAS_2 porte A-1103 (observations) et le gain > 0",
           set(J.AFFICHAGE_EN_CAS_2) == {"gain_bat_zero", "observations_independantes"}, J.AFFICHAGE_EN_CAS_2)
    essai("R7", r7)

    def r8():
        d = QJ.Decoupage("essai", {"2030-01-07": "HAUSSE_CALME"}, jour_meme=True)
        admis = [QJ.admis(q, d, "2030-01-08") for q in ("HAUSSE_CALME", "CALME", "HAUSSE", "HAUSSE+BAISSE")]
        ok("R8 jour ABSENT du découpage : jamais admis", admis == [False] * 4, admis)
        vrai = QJ.decoupage_par_defaut(os.path.dirname(prog)) if os.path.isdir(os.path.join(os.path.dirname(prog),
                                                                                             "donnees")) else None
        if vrai is not None:
            premier = min(vrai.types)
            ok("R8b vraie première séance de l'indice (%s, %s) non admise en HAUSSE_CALME" % (premier, vrai.types[premier]),
               vrai.types[premier] != "INCONNU" or not QJ.admis("HAUSSE_CALME", vrai, premier))
    essai("R8", r8)

    def r9():
        tirages = {"mode": "meme_type", "n_tirages": 99, "gains_des_tirages": [150.0 + i for i in range(99)],
                   "signaux_sans_type": ["2030-01-08"], "operations_sans_type": 1, "operations_sans_achat_tirable": 0,
                   "signaux_absents_du_decoupage": [],
                   "operations_sans_achat_termine": 0,   # (lot I1FIX2) la borne d'A-1128, non atteinte
                   "operations_par_type": {"HAUSSE_CALME": 1}, "achats_permis_par_type": {"HAUSSE_CALME": 5}}
        ops = [dict(tp_ok, net=100.0), dict(tp_ok, date_signal="2030-01-08", net=1.0e6)]
        r = C2.controle_2(ops, tirages, "70", largeur=0.2)
        ok("R9 A-1117 : l'opération sans type est EXCLUE (gain comparé 100 € → BLOQUE) et comptée (1)",
           r["etat"] == "BLOQUE" and r["operations_exclues_sans_type"] == 1, (r["etat"], r["operations_exclues_sans_type"],
                                                                                r["raison"]))
        r2 = C2.controle_2(ops, dict(tirages, operations_sans_achat_tirable=1), "70", largeur=0.2)
        ok("R9b une opération TYPÉE sans achat tirable rend INCONNU", r2["etat"] == "INCONNU", r2["raison"])
        t3 = dict(tirages)
        del t3["signaux_sans_type"]
        r3 = C2.controle_2(ops, t3, "70", largeur=0.2)
        ok("R9c rendu sans `signaux_sans_type` : INCONNU", r3["etat"] == "INCONNU", r3["raison"])
    essai("R9", r9)

    def r10():
        # l'étalon « meme_type » rend les dates des signaux sans type (la donnée qu'exige R9)
        class D:
            jour_meme, nom = True, "essai"
            types = {"2030-01-07": "HAUSSE_CALME", "2030-01-08": "INCONNU"}
        cours = {"AI": [{"date": "2030-01-07"}, {"date": "2030-01-08"}, {"date": "2030-01-09"}]}
        ops = [dict(tp_ok, valeur="AI"), dict(fin, valeur="AI")]
        h = J.etalon_hasard(ops, cours, ["AI"], None, None, None, None, mode="meme_type", n_tirages=5, graine=1,
                            entree=lambda v, j: {"net": 10.0, "motif": "OBJECTIF", "date_sortie": "2030-01-09"},
                            admis=lambda v, j: True, periode=None, decoupage=D())
        ok("R10 étalon meme_type : signaux_sans_type = [2030-01-08], 1 sans type, 0 sans achat",
           h.get("signaux_sans_type") == ["2030-01-08"] and h.get("operations_sans_type") == 1
           and h.get("operations_sans_achat_tirable") == 0, {k: h.get(k) for k in ("signaux_sans_type",
                                                                                     "operations_sans_type")})
    essai("R10", r10)

    def r11():
        src = open(os.path.join(prog, "JUGER_UNE_FICHE.py"), encoding="utf-8").read()
        # (28-12-2026) k se compte dans `_apres_le_regard`, commune aux deux portes (R6b vérifie qu'elles l'appellent)
        f = [n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef) and n.name == "_apres_le_regard"][0]
        k_affecte = [ast.unparse(n.value) for n in ast.walk(f) if isinstance(n, ast.Assign)
                     and any(ast.unparse(t) == "k" for t in n.targets)]
        appelle = any(isinstance(n, ast.Call) and ast.unparse(n.func) == "KR.k_du_juge" for n in ast.walk(f))
        ok("R11 porte : k vient de k_du_juge seul (le compte du registre n'entre pas dans k)",
           appelle and len(k_affecte) == 1 and "bilan" not in k_affecte[0] and "k_r" in k_affecte[0], k_affecte)
    essai("R11", r11)

    def r12():
        tmp = tempfile.mkdtemp(prefix="I1_k_")
        try:
            os.makedirs(os.path.join(tmp, "programmes"))
            for nom in os.listdir(prog):
                if nom.endswith(".py"):
                    shutil.copy(os.path.join(prog, nom), os.path.join(tmp, "programmes", nom))
            k, d, r = KR.k_du_juge(tmp, "FICTIVE-I1", None)
            ok("R12 sans séries : k None, raison dite", k is None and "absentes" in r, r[:90])
            # A-1294 (05-12-2026) : le chemin du juge porte le RELEVÉ des morceaux ; le morceau est posé par l'outil
            # unique (tests/outils/POSER_DES_SERIES_EN_MORCEAUX.py, l'écrivain officiel), puis son en-tête est faussé
            # et le relevé refait par le même écrivain — seul l'en-tête des SÉRIES est hors contrat (S15)
            import importlib.util
            import CONTRATS_DES_FICHIERS as CT
            import VERIFIER_LA_CHAINE as VC
            spec = importlib.util.spec_from_file_location(
                "poser_i1", os.path.join(os.path.dirname(os.path.abspath(__file__)), "outils",
                                         "POSER_DES_SERIES_EN_MORCEAUX.py"))
            outil = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(outil)
            ch = VC.dossier(tmp, "FICTIVE", "E01")
            outil.poser(tmp, ch, [[["V1", "2030-01-07", 1.0]]], ["FICTIVE-I1"], KR, VC, CT)
            with open(os.path.join(ch, "e2", "tranche_0" + CT.SUFFIXE_DES_SERIES_A_COTE), "w", encoding="utf-8") as f:
                f.write("version,date,gain\nV1,2030-01-07,1\n")
            KR.ecrire_le_releve_des_morceaux(tmp, ch, ["FICTIVE-I1"])
            k, d, r = KR.k_du_juge(tmp, "FICTIVE-I1", None)
            ok("R12b en-tête des séries hors contrat : k None", k is None and "en-tête" in r and "relevé" not in r,
               r[:90])
            releve = os.path.join(tmp, CT.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id="FICTIVE-I1"))
            with open(releve, "w", encoding="utf-8") as f:
                f.write("version,date,gain\nV1,2030-01-07,1\n")
            k, d, r = KR.k_du_juge(tmp, "FICTIVE-I1", None)
            ok("R12c relevé des morceaux hors contrat : k None", k is None and "relevé des morceaux : en-tête" in r,
               r[:90])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    essai("R12", r12)

    # ── lot I1FIX (28-11-2026) ─────────────────────────────────────────────────────────────────────────────────────
    def etalon_2030(types):
        """Fabrique les cours et le découpage FICTIFS des cas R13 à R15.
        ① RÔLE — Un jeu à vérité connue pour l'étalon « meme_type ». ② CONTEXTE D'APPEL — R13, R13b, R15. ③ ENTRÉE —
        `types` : date → type de marché (une date absente du dictionnaire est un jour ABSENT du découpage).
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : les cours de deux valeurs fictives A et B (quatre séances
        de 2030) et un découpage « du jour même ». [rend: 2] ⑥ TRAITEMENT — construire. ⑦ UNITÉ — dates ISO.
        ⑧ POURQUOI — dates 2030 : aucun regard sur de vraies années (préambule §4). ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        class D:
            jour_meme, nom = True, "essai_I1FIX"
        D.types = types
        dates = ["2030-01-07", "2030-01-08", "2030-01-09", "2030-01-10"]
        cours = {v: [{"date": d} for d in dates] for v in "AB"}
        return cours, D()

    def monde_2030(n, type_du_rang, valeurs="AB"):
        """Fabrique un monde FICTIF de n séances de 2030 pour le MOTIF DÉCALÉ (A-1471, 13-12-2026).

        ① RÔLE — Donner aux cas R13b, R15, R16, R17, R17b et R20 la place que le motif décalé exige : depuis la règle
          des placements (décision de Jean-Luc du 13-12-2026 à 14h24), le contrôle 2 rend INCONNU si le nombre TOTAL de
          placements distincts (produit des départs des grappes) est inférieur à 1 ÷ la barre (5 pour la barre 0,2 ;
          60 pour 0,05 ÷ 3) ; le monde de quatre séances d'`etalon_2030` n'offre qu'un ou deux départs.
        ② CONTEXTE D'APPEL — R13b, R15, R16, R17, R17b, R20, R20b.
        ③ ENTRÉE — `n` : nombre de séances · `type_du_rang` : fonction rang → type de marché · `valeurs` : les valeurs.
        ④ CONDITIONS D'ENTRÉE — n ≥ 4.
        ⑤ SORTIE — TROIS valeurs : les dates (AAAA-MM-JJ, une par jour depuis le 2030-01-07), les cours et le découpage
          « du jour même ».
          [rend: 3]
        ⑥ TRAITEMENT — construire.
        ⑦ UNITÉ — Dates ISO.
        ⑧ POURQUOI — Recalage d'A-1471 : chaque cas garde la MÊME propriété qu'avant ; seul le monde s'élargit.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        import datetime as _dt
        dates = [(_dt.date(2030, 1, 7) + _dt.timedelta(days=i)).isoformat() for i in range(n)]

        class D:
            jour_meme, nom = True, "essai_motif"
        D.types = {d: type_du_rang(i) for i, d in enumerate(dates)}
        return dates, {v: [{"date": d} for d in dates] for v in valeurs}, D()

    def r13():
        # A-1118 (Jean-Luc, 28-11-2026 à 15h48, « 1 ») — le cas M1 de Cowork : la version fictive gagne 50 € un jour
        # typé et perd 90 000 € un jour ABSENT du découpage (−89 950 € au total) : le contrôle 2 doit être INCONNU.
        sortie = {"motif": "OBJECTIF", "date_sortie": "2030-01-10"}
        entree = lambda v, j: dict(sortie, net=10.0)  # noqa: E731
        # RECALÉ LE 13-12-2026 (A-1471) : l'opération gagnante est vendue le 2030-01-08 (avant : le 2030-01-10, dernière
        # séance) ; sous le motif décalé, une grappe qui court jusqu'à la dernière séance n'a qu'un départ (le sien) et
        # rendait R13b INCONNU « A-1471 » au lieu d'éprouver A-1118 (a). Même propriété, même gain (50 € contre 10 €).
        ops = [dict(sortie, valeur="A", date_signal="2030-01-07", net=50.0, date_sortie="2030-01-08"),
               dict(sortie, valeur="A", date_signal="2030-01-09", net=-90000.0)]
        typ_b = {"2030-01-07": "HAUSSE_CALME", "2030-01-08": "HAUSSE_CALME"}            # 2030-01-09 ABSENT
        cours, dec = etalon_2030(typ_b)
        h = J.etalon_hasard(ops, cours, ["A", "B"], None, None, None, None, mode="meme_type", n_tirages=20, graine=1,
                            entree=entree, admis=lambda v, j: True, periode=None, decoupage=dec)
        r = C2.controle_2(ops, h, "70", largeur=0.2)
        ok("R13 A-1118 (b) : perte de 90 000 € un jour ABSENT du découpage (gain total −89 950 €) → INCONNU, compté (1)",
           r["etat"] == "INCONNU" and r["operations_absentes_du_decoupage"] == 1 and "A-1118" in r["raison"]
           and h.get("signaux_absents_du_decoupage") == ["2030-01-09"] and h.get("signaux_sans_type") == [],
           (r["etat"], r["operations_absentes_du_decoupage"], r["raison"][:80], math.fsum(o["net"] for o in ops)))
        # (a) le même jour TYPÉ « INCONNU » (première année des données) : exclu et affiché, le contrôle conclut
        # RECALÉ LE 13-12-2026 (A-1471, règle des placements de Jean-Luc à 14h24) : monde de 20 séances (avant : 4) —
        # la barre 0,2 exige au moins 1 ÷ 0,2 = 5 placements distincts ; le monde de 4 séances n'en offrait que 2
        _d, cours, dec = monde_2030(20, lambda i: "INCONNU" if i == 2 else "HAUSSE_CALME")
        h2 = J.etalon_hasard(ops, cours, ["A", "B"], None, None, None, None, mode="meme_type", n_tirages=20, graine=1,
                             entree=entree, admis=lambda v, j: True, periode=None, decoupage=dec)
        r2 = C2.controle_2(ops, h2, "70", largeur=0.2)
        ok("R13b A-1118 (a) : le jour typé INCONNU est EXCLU et affiché (1), le contrôle conclut (50 € > 10 € → PASSE)",
           r2["etat"] == "PASSE" and r2["operations_exclues_sans_type"] == 1
           and r2["operations_absentes_du_decoupage"] == 0, (r2["etat"], r2["operations_exclues_sans_type"],
                                                              r2["operations_absentes_du_decoupage"], r2["raison"][:80]))
        # un rendu qui ne dit pas quels jours manquent au découpage : INCONNU (jamais lu comme « aucun »)
        h3 = dict(h2)
        del h3["signaux_absents_du_decoupage"]
        r3 = C2.controle_2(ops, h3, "70", largeur=0.2)
        ok("R13c rendu sans `signaux_absents_du_decoupage` : INCONNU", r3["etat"] == "INCONNU", r3["raison"][:90])
    essai("R13", r13)

    def r14():
        # W2a-N3 : pour k de 1 à 200, la barre 0,05 ÷ k doit pouvoir être passée : 1 ÷ tirages STRICTEMENT sous la
        # barre (la même inégalité que `controle_2`), et le nombre est le plus petit qui le fasse
        faux = []
        for k in range(1, 201):
            b = 0.05 / k
            n = C2.nombre_de_tirages(b)
            if not (1.0 / n < b and 1.0 / (n - 1) >= b):
                faux.append(k)
        ok("R14 W2a-N3 : tirages suffisants et minimaux pour k = 1 à 200 (dont 21, 42, 49, 83)", not faux, faux[:10])
    essai("R14", r14)

    def r15():
        # A-1154 (02-12-2026, remplace W2bFIX-1 et A-1128 pour les positions ouvertes) : un achat TIRÉ encore ouvert au
        # dernier jour (motif FIN_DES_DONNEES) COMPTE dans la somme du tirage, au dernier cours, et il est compté à part.
        # La valeur B rend toujours une position non terminée à −5 000 €.
        def entree(v, j):
            if v == "B":
                return {"motif": FIN, "date_sortie": "2030-01-10", "net": -5000.0}
            return {"motif": "OBJECTIF", "date_sortie": "2030-01-10", "net": 10.0}
        # RECALÉ LE 13-12-2026 (A-1471) : monde de 20 séances (avant : 4) ; les trois achats de la version (07, 08, 09,
        # vendus le 10) forment UNE grappe de 4 séances que le motif décale en bloc vers 17 départs possibles
        dates, cours, dec = monde_2030(20, lambda i: "HAUSSE_CALME")
        ops = [{"motif": "OBJECTIF", "valeur": "A", "date_signal": d, "date_sortie": "2030-01-10", "net": 10.0}
               for d in ("2030-01-07", "2030-01-08", "2030-01-09")]
        h = J.etalon_hasard(ops, cours, ["A", "B"], None, None, None, None, mode="meme_type", n_tirages=30, graine=1,
                            entree=entree, admis=lambda v, j: True, periode=None, decoupage=dec)
        ok("R15 A-1154 : les tirages COMPTENT la position non terminée (−5 000 €), et la relèvent à part",
           h.get("gains_des_tirages") and min(h["gains_des_tirages"]) < 0 and h.get("achats_tires_non_termines", 0) > 0,
           (h.get("gains_des_tirages", [None])[:1], h.get("achats_tires_non_termines")))
    essai("R15", r15)

    # ── lot I1FIX2 (28-11-2026) ────────────────────────────────────────────────────────────────────────────────────
    def r16():
        # A-1128 (Jean-Luc, 28-11-2026 à 19h30, « 1 ») — le cas du relecteur neuf de I1FIX (D3) : une opération, deux
        # valeurs fictives, A se termine, B reste ouverte au dernier jour ; 61 tirages demandés (k = 3 : 1 ÷ 61 < 0,05 ÷ 3).
        # Avant : 29 tirages exploitables sur 61, contrôle INCONNU (DÉL-D38). Désormais : B est remplacé, 61 tirages.
        def entree(v, j):
            if v == "B":
                return {"motif": FIN, "date_sortie": "2030-01-10", "net": -5000.0}
            return {"motif": "OBJECTIF", "date_sortie": "2030-01-10", "net": 10.0}
        # RECALÉ LE 13-12-2026 (A-1471) : monde de 80 séances (avant : 4, où la grappe 07 → 10 n'avait qu'un départ) ;
        # la barre 0,05 ÷ 3 exige au moins 60 placements distincts (règle de Jean-Luc du 13-12-2026 à 14h24) : 77 ici
        dates, cours, dec = monde_2030(80, lambda i: "HAUSSE_CALME")
        ops = [{"motif": "OBJECTIF", "valeur": "A", "date_signal": "2030-01-07", "date_sortie": "2030-01-10", "net": 50.0}]
        n = C2.nombre_de_tirages(0.05 / 3)
        h = J.etalon_hasard(ops, cours, ["A", "B"], None, None, None, None, mode="meme_type", n_tirages=n, graine=1,
                            entree=entree, admis=lambda v, j: True, periode=None, decoupage=dec)
        r = C2.controle_2(ops, h, "30", k=3, table=TABLE_30)
        ok("R16 A-1128 : 61 tirages demandés, achats non terminés REMPLACÉS → 61 exploitables, contrôle conclu (pas "
           "INCONNU), le nombre remplacé et la moyenne par tirage (1 face à 1) affichés",
           n == 61 and h.get("n_tirages") == 61 and r["etat"] != "INCONNU" and r["tirages"] == 61
           and r.get("achats_tires_non_termines", 0) > 0 and r.get("operations_sans_achat_termine") == 0
           and r.get("operations_moyennes_par_tirage") == 1.0 and r.get("operations_de_la_version") == 1,
           (n, h.get("n_tirages"), r["etat"], r["raison"][:70], r.get("achats_tires_non_termines"),
            r.get("operations_moyennes_par_tirage"), r.get("operations_de_la_version")))
    essai("R16", r16)

    def r17():
        # A-1128, LA BORNE : un type de marché dont TOUS les achats restent ouverts (BAISSE_AGITEE, le 2030-01-08) n'a
        # plus d'achat qui se termine → INCONNU, et la raison le dit ; la moyenne par tirage (1) est affichée face à 2
        # RECALÉ LE 13-12-2026 (A-1471) : sous le motif décalé, seul le PREMIER jour d'une grappe choisit le type ; pour
        # garder la propriété (« un type dont TOUS les achats restent ouverts est joué quand même »), l'achat du type
        # BAISSE_AGITEE est une grappe à lui seul : monde de 20 séances, BAISSE_AGITEE aux rangs 1 et 3 (deux départs,
        # le minimum d'A-1471), dont tous les achats restent ouverts ; la version achète au rang 1 (BAISSE_AGITEE, vendu
        # au rang 2) et au rang 7 (HAUSSE_CALME, vendu au rang 8) — avant : 07 et 08 vendus le 10, une seule grappe.
        # 40 séances : 2 × 37 = 74 placements, au-dessus des 60 qu'exige la barre 0,05 ÷ 3 (règle de 14h24)
        dates, cours, dec = monde_2030(40, lambda i: "BAISSE_AGITEE" if i in (1, 3) else "HAUSSE_CALME")

        def entree(v, j):
            if j - 1 in (1, 3):
                return {"motif": FIN, "date_sortie": dates[-1], "net": -5000.0}
            return {"motif": "OBJECTIF", "date_sortie": dates[j], "net": 10.0}
        ops = [{"motif": "OBJECTIF", "valeur": "A", "date_signal": dates[i], "date_sortie": dates[i + 1], "net": 50.0}
               for i in (1, 7)]
        h = J.etalon_hasard(ops, cours, ["A", "B"], None, None, None, None, mode="meme_type", n_tirages=61, graine=1,
                            entree=entree, admis=lambda v, j: True, periode=None, decoupage=dec)
        r = C2.controle_2(ops, h, "30", k=3, table=TABLE_30)
        # A-1154 (02-12-2026) : l'achat ouvert est COMPTÉ au dernier cours ; la borne d'A-1128 ne s'atteint plus pour lui
        ok("R17 A-1154 : un type dont tous les achats restent ouverts est joué quand même (comptés au dernier cours) → "
           "contrôle conclu, moyenne 2 face à 2",
           r["etat"] != "INCONNU" and h.get("operations_sans_achat_termine") == 0
           and r.get("operations_moyennes_par_tirage") == 2.0 and r.get("operations_de_la_version") == 2,
           (r["etat"], r["raison"][:80], h.get("operations_sans_achat_termine"), r.get("operations_moyennes_par_tirage")))
    essai("R17", r17)

    def r17b():
        # A-1128, LA BORNE, toujours vivante pour un achat de DERNIÈRE séance (`entree` rend None, aucune séance pour le
        # vendre) : un type dont tous les achats tombent ainsi → INCONNU « A-1128 » (lot A645 : depuis A-1154, une
        # position ouverte est comptée, la borne ne se voit plus que par ce cas ; S22 doit faire rougir R17b)
        # RECALÉ LE 13-12-2026 (A-1471), même monde que R17 : tous les achats du type BAISSE_AGITEE (rangs 1 et 3) sont
        # sans lendemain (`entree` rend None) ; le motif retire chaque départ qui y mène, puis la grappe n'a plus de
        # départ : la borne d'A-1128 compte 1 opération par tirage → 61, contrôle INCONNU « A-1128 »
        dates, cours, dec = monde_2030(20, lambda i: "BAISSE_AGITEE" if i in (1, 3) else "HAUSSE_CALME")

        def entree(v, j):
            return None if j - 1 in (1, 3) else {"motif": "OBJECTIF", "date_sortie": dates[j], "net": 10.0}
        ops = [{"motif": "OBJECTIF", "valeur": "A", "date_signal": dates[i], "date_sortie": dates[i + 1], "net": 50.0}
               for i in (1, 7)]
        h = J.etalon_hasard(ops, cours, ["A", "B"], None, None, None, None, mode="meme_type", n_tirages=61, graine=1,
                            entree=entree, admis=lambda v, j: True, periode=None, decoupage=dec)
        r = C2.controle_2(ops, h, "30", k=3, table=TABLE_30)
        ok("R17b A-1128 borne (achat de dernière séance) : plus aucun achat du type qui se vend → INCONNU « A-1128 »",
           r["etat"] == "INCONNU" and "A-1128" in r["raison"] and h.get("operations_sans_achat_termine") == 61,
           (r["etat"], r["raison"][:80], h.get("operations_sans_achat_termine")))
    essai("R17b", r17b)

    def r18():
        # D6 : un seuil sous-normal (5e-324) passe la garde ]0, 1] mais 1 ÷ seuil n'est pas fini → ValueError (promis)
        try:
            C2.nombre_de_tirages(5e-324)
            ok("R18 D6 : seuil 5e-324 → ValueError", False, "aucune erreur")
        except ValueError as ex:
            ok("R18 D6 : seuil 5e-324 → ValueError", True, str(ex)[:60])
        except Exception as ex:   # noqa: BLE001 — l'OverflowError d'avant le lot est un ROUGE, pas une épreuve qui tombe
            ok("R18 D6 : seuil 5e-324 → ValueError", False, "%s: %s" % (type(ex).__name__, ex))
    essai("R18", r18)

    def r19():
        # D1 (A-1082 : « compter k par programme à partir du journal des jugements ») — le journal est le registre des
        # essais : une entrée RESULTAT aux clés de RESULTAT_D_UN_JUGEMENT compte, sauf NON JUGEABLE, échec, ou après
        # l'instant ; un rendu du juge sans verdict ne compte pas ; un instant passé en datetime est refusé (D5)
        import CONTRATS_DES_FICHIERS as CF
        V = CF.MOTS_DU_VERDICT
        pre = lambda f: {"nature": "PREENREGISTREMENT", "fiche_id": f, "horodatage_paris": "2030-01-01T10:00:00+01:00"}  # noqa: E731
        res = lambda p, h, v: {"nature": "RESULTAT", "preenregistrement": p, "horodatage_paris": h, "echec": "",  # noqa: E731
                               "resultat": None if v is None else {"verdict": v, "motif": "", "premier_controle_bloquant": ""}}
        e = {"pa": pre("F1"), "pb": pre("F2"), "pc": pre("F3"), "pd": pre("F4"), "pe": pre("F5"),
             "ra": res("pa", "2030-01-02T10:00:00+01:00", V[2]),           # NON TRANCHÉE : compte
             "rb": res("pb", "2030-01-02T11:00:00+01:00", V[3]),           # NON JUGEABLE : ne compte pas
             "rc": res("pc", "2030-01-02T12:00:00+01:00", None),           # échec : ne compte pas
             "rd": res("pd", "2030-01-09T10:00:00+01:00", V[1]),           # après l'instant : ne compte pas
             "re": dict(res("pe", "2030-01-02T13:00:00+01:00", V[1]), resultat={"n": 3, "net": 10.0}),  # sans verdict
             "rf": res("pa", "2030-01-03T10:00:00+01:00", V[1])}           # F1 rejugée : compte (« À PRÉCISER » ⑩)
        n, liste = KR.strategies_deja_jugees(racine, "2030-01-05T00:00:00+01:00", entrees=e)
        ok("R19 D1 : k compte les jugements du registre des essais (2 : F1 jugée puis rejugée), hors NON JUGEABLE, "
           "échec, futur et rendu sans verdict", n == 2 and sorted(liste) == [("F1", "2030-01-02T10:00:00+01:00"),
                                                                             ("F1", "2030-01-03T10:00:00+01:00")], liste)
        try:
            from datetime import datetime as _dt
            KR.strategies_deja_jugees(racine, _dt(2030, 1, 5), entrees=e)
            ok("R19b D5 : un instant passé en datetime est refusé (ValueError)", False, "accepté")
        except ValueError:
            ok("R19b D5 : un instant passé en datetime est refusé (ValueError)", True, "")
    essai("R19", r19)

    # ── lot I1FIX3 (29-11-2026) ────────────────────────────────────────────────────────────────────────────────────
    def r20():
        # I1-10 — le cas M3 de Cowork (relecture du 28-11-2026 à 23h55) : la valeur B, tirée, tombe à la DERNIÈRE séance
        # (`entree` rend None, comme MODULE_POSITIONS.vendre sans séance après l'achat) ; A rend +10 €. La version
        # fictive fait 20 opérations à +8 € : PIRE que tout achat tiré qui se termine. Avant : B sauté, le hasard jouait
        # ~10 opérations contre 20, et la version PASSAIT. Attendu : B remplacé, 20 opérations par tirage → BLOQUE.
        # RECALÉ LE 13-12-2026 (A-1471) : sous le motif décalé, un achat sans lendemain fait RETIRER son DÉPART pour
        # toutes les actions ; une valeur B « toujours sans lendemain » retirerait peu à peu tous les départs (cas qui
        # n'existe pas : `MODULE_POSITIONS.vendre` ne rend rien seulement pour un achat à la DERNIÈRE séance). Le cas M3
        # de Cowork se garde donc tel qu'il arrive : monde de 60 séances, la version achète A 20 fois, un jour sur deux
        # (rangs 0, 2 … 38, chaque achat vendu le lendemain : 20 grappes d'un jour), à +8 € ; tout achat tiré rend
        # +10 €, sauf à la dernière séance (None), qui doit être REMPLACÉ, jamais sauté → 20 opérations par tirage,
        # BLOQUE. Avant : 20 dates de février hors des cours, B toujours None.
        dates, cours, dec = monde_2030(60, lambda i: "HAUSSE_CALME")

        def entree(v, j):
            return None if j >= len(dates) - 1 else {"motif": "OBJECTIF", "date_sortie": dates[j + 1], "net": 10.0}
        typ = {"2030-01-07": "HAUSSE_CALME", "2030-01-08": "HAUSSE_CALME", "2030-01-09": "HAUSSE_CALME"}
        # RECALÉE LE 10-12-2026 (A-1380 ③, tirage par JOURNÉE d'achat) : les 20 opérations de la version tombaient le
        # MÊME jour sur la MÊME valeur A — 20 achats d'un jour qui n'en permet que deux ; tirées par journée, aucun jour
        # ne les porte et le contrôle est INCONNU (R20b). Le cas M3 de Cowork se garde à l'identique avec 20 JOURNÉES
        # d'un achat : 20 dates de signal du type HAUSSE_CALME (hors des cours : seul le type de la date est lu pour
        # tirer), le hasard tiré dans les trois jours des cours, B toujours à la dernière séance et REMPLACÉ.
        ops = [{"motif": "OBJECTIF", "valeur": "A", "date_signal": dates[i], "date_sortie": dates[i + 1], "net": 8.0}
               for i in range(0, 40, 2)]
        n = C2.nombre_de_tirages(0.05 / 3)
        h = J.etalon_hasard(ops, cours, ["A", "B"], None, None, None, None, mode="meme_type", n_tirages=n, graine=1,
                            entree=entree, admis=lambda v, j: True, periode=None, decoupage=dec)
        r = C2.controle_2(ops, h, "30", k=3, table=TABLE_30)
        ok("R20 I1-10 : version pire que le hasard (+8 € contre +10 €), achat de dernière séance REMPLACÉ → BLOQUE, "
           "20 opérations par tirage", r["etat"] == "BLOQUE" and r.get("operations_moyennes_par_tirage") == 20.0
           and h.get("n_tirages") == n and r.get("achats_tires_non_termines", 0) > 0,
           (r["etat"], r["raison"][:80], r.get("operations_moyennes_par_tirage"), h.get("n_tirages"),
            r.get("achats_tires_non_termines")))
        # R20b (A-1380 ③, RECALÉ LE 13-12-2026, A-1471) — une journée qu'AUCUN jour ne porte → aucun tirage, contrôle
        # INCONNU, jamais PASSE. Avant : 20 achats de la MÊME valeur le même jour ; sous le motif décalé, la même valeur
        # plusieurs fois se reproduit (même action tirée) et ce jeu devient jouable. La journée impossible est
        # désormais 3 valeurs DISTINCTES (A, B, C) quand l'univers n'en a que 2 : aucune permutation ne la place.
        ops_b = [dict(ops[0], valeur=v) for v in "ABC"]
        cours_b = dict(cours, C=cours["A"])
        h_b = J.etalon_hasard(ops_b, cours_b, ["A", "B"], None, None, None, None, mode="meme_type", n_tirages=n,
                              graine=1, entree=entree, admis=lambda v, j: True, periode=None, decoupage=dec)
        r_b = C2.controle_2(ops_b, h_b, "30", k=3, table=TABLE_30)
        ok("R20b A-1471 : une journée de 3 valeurs distinctes dans un univers de 2 → aucun tirage, contrôle INCONNU",
           r_b["etat"] == "INCONNU" and h_b.get("n_tirages") == 0 and "A-1471" in r_b["raison"],
           (r_b["etat"], r_b["raison"][:80]))
    essai("R20", r20)

    def r21():
        # A-1133 (Jean-Luc, 28-11-2026 à 22h57, « Prenons un plafond à 1 million ») — la valeur est LUE au vrai fichier
        # donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv (R-732) ; k = 50 000 → barre 1e-6 → 1 000 001 tirages
        # exigés : INCONNU « A-1133 » ; k = 49 999 → 999 981 tirages : le plafond ne parle pas
        pl, rp = C2.plafond_des_tirages(TABLE_30)
        ok("R21 plafond lu au vrai fichier des seuils en attente = 1 000 000", pl == 1000000, (pl, rp[:80]))
        ops = [{"motif": "OBJECTIF", "valeur": "A", "date_signal": "2030-01-07", "date_sortie": "2030-01-10", "net": 8.0}]
        h = {"mode": "meme_type", "n_tirages": 0, "signaux_sans_type": [], "signaux_absents_du_decoupage": []}
        r = C2.controle_2(ops, h, "30", k=50000, table=TABLE_30)
        ok("R21b k = 50 000 : 1 000 001 tirages exigés > plafond → INCONNU « A-1133 »",
           r["etat"] == "INCONNU" and "A-1133" in r["raison"], (r["etat"], r["raison"][:90]))
        r2 = C2.controle_2(ops, h, "30", k=49999, table=TABLE_30)
        ok("R21c k = 49 999 : sous le plafond, la raison n'est pas le plafond", "A-1133" not in r2["raison"],
           (r2["etat"], r2["raison"][:90]))
        r3 = C2.controle_2(ops, h, "30", k=3, table={"seuil_du_hasard": {"valeur": "0,05 ÷ k"}})
        ok("R21d table sans la ligne du plafond → INCONNU « A-1133 » (jamais « sans plafond »)",
           r3["etat"] == "INCONNU" and "A-1133" in r3["raison"], (r3["etat"], r3["raison"][:90]))
        # R21e (coordinateur, 29-11-2026 vers 01h40) : la VRAIE ligne de la table de la loi v2 (R-732), « 1 000 000 ;
        # au-delà, le contrôle 2 rend INCONNU et le dit (jamais réussi) », se lit — sinon, à l'installation, le fichier
        # des seuils en attente archivé, le contrôle 2 serait toujours INCONNU ; une virgule au lieu du « ; » reste
        # illisible (« 0,05 ÷ k, k d'A-1082 »)
        tab = J.table_de_la_loi(open(os.path.join(racine, "loi_v2.md"), encoding="utf-8").read())
        pl2, rp2 = C2.plafond_des_tirages(tab)
        ok("R21e plafond lu à la VRAIE ligne de la loi v2 (« 1 000 000 ; au-delà… ») = 1 000 000", pl2 == 1000000,
           (pl2, rp2[:80], tab.get("tirages_du_hasard_maximum", {}).get("valeur", "")[:40]))
        s_h = J.seuil_de_la_loi(tab, "seuil_du_hasard", 3)
        ok("R21f « 0,05 ÷ k, k d'A-1082 » (virgule, pas « ; ») reste illisible", s_h[0] is None, s_h)
    essai("R21", r21)

    def r22():
        # L5-2 (Cowork ; lot I1FIX3) — A-1079 (Jean-Luc, 27-11-2026 à 16h30) : « quand jouer » se mesure LE JOUR MÊME,
        # « JAMAIS par la datation après coup de l'étape 2 ». Un découpage déclaré après coup (comme les lignes du lot
        # L5, `decoupage_depuis_des_lignes(…, jour_meme=False)`) est REFUSÉ par `admis` ; le même, du jour même, passe.
        lignes = [{"date": "2030-01-07", "type": "HAUSSE_CALME"}]
        apres = QJ.decoupage_depuis_des_lignes(lignes, "L5_apres_coup", False)
        jour = QJ.decoupage_depuis_des_lignes(lignes, "jour_meme", True)
        try:
            QJ.admis("HAUSSE_CALME", apres, "2030-01-07")
            ok("R22 L5-2 : un découpage après coup est refusé par `admis` (A-1079)", False, "accepté")
        except ValueError as ex:
            ok("R22 L5-2 : un découpage après coup est refusé par `admis` (A-1079)", "A-1079" in str(ex), str(ex)[:80])
        ok("R22b le même découpage, du jour même, est admis", QJ.admis("HAUSSE_CALME", jour, "2030-01-07") is True)
    essai("R22", r22)

    print("== %d rouge(s)" % len(rouges))
    return len(rouges)


def main():
    """Point d'entrée : Z0, puis les sabotages demandés.
    ① RÔLE — Orchestrer. ② CONTEXTE D'APPEL — la ligne de commande. ③ ENTRÉE — sys.argv. ④ — ⑤ SORTIE — par
    sys.exit. [rend: rien] ⑥ « --cas » : jouer ; sinon Z0 puis sabotages. ⑦ — ⑧ R-731, R-734. ⑨ — ⑩ affiche.
    ⑪ TERMINAISON — sort par sys.exit. [sort: oui — code de sortie]"""
    a = sys.argv[1:]
    if a[:1] == ["--cas"]:
        sys.exit(1 if cas(a[1]) else 0)
    if not a:
        print("usage : <racine> [--saboter | <sabotage>]")
        sys.exit(2)
    racine = os.path.abspath(a[0])
    if not os.path.isdir(os.path.join(racine, "programmes")):
        print("DONNÉE MANQUANTE : programmes/")
        sys.exit(2)
    code, sortie = lancer(racine, None)
    print("== Z0 (code intact)\n" + sortie)
    if code != 0:
        print("VERDICT : Z0 ROUGE")
        sys.exit(2 if code == 2 else 1)
    noms = list(SABOTAGES) if a[1:2] == ["--saboter"] else a[1:]
    muets, introuvables = [], []
    for nom in noms:
        if nom not in SABOTAGES:
            print("SABOTAGE INCONNU : %s" % nom)
            sys.exit(2)
        code, sortie = lancer(racine, nom)
        rougis = [l.strip() for l in sortie.splitlines() if l.strip().startswith("ROUGE")]
        if code == 2:
            introuvables.append(nom)
            print("  %s : %s" % (nom, sortie.strip()[:160]))
        elif code == 0 or not rougis:
            muets.append(nom)
            print("  %s : MUET — aucun cas n'a rougi" % nom)
        else:
            print("  %s : mord (%d rouge(s)) — %s" % (nom, len(rougis), rougis[0][:110]))
    if noms:
        print("== %d sabotage(s), %d muet(s), %d introuvable(s)" % (len(noms), len(muets), len(introuvables)))
    print("VERDICT : %s" % ("conforme" if not muets and not introuvables else "NON CONFORME"))
    sys.exit(2 if introuvables else (1 if muets else 0))


if __name__ == "__main__":
    main()
