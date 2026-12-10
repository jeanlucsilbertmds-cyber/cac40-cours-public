#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EPREUVES_DU_LOT_V_Jeu_03-12-2026.py — Jeu 03-12-2026 (Paris). Simulation uniquement : aucun cours réel, aucun ordre.

USAGE
    python3 -B tests/EPREUVES_DU_LOT_V_Jeu_03-12-2026.py <racine> [--saboter]
    python3 -B tests/EPREUVES_DU_LOT_V_Jeu_03-12-2026.py --un-cas <CAS> <racine>   (protocole du prouveur des lignes)

LE SENS EN TÊTE — Le lot V met le code en accord avec quatre décisions déjà prises. Un cas par décision :
  V1  VERDICT-2 (A-1074, A-1071 ; R-505 v2 l. 67) : RÉFUTÉE se juge sur la COURBE DU COMPTE AU JOUR LE JOUR, au cours
      (`MODULE_JUGEMENT.rendements_de_la_courbe`), au niveau lu dans la table de la PORTE RÉELLE (REGISTRE + fichier
      des seuils en attente). Opérations GAGNANTES + courbe franchement perdante → RÉFUTÉE ; opérations PERDANTES +
      courbe gagnante → pas RÉFUTÉE ; sans courbe → jamais RÉFUTÉE.
  V2  A-1068 (c) : le gain jugé est glissement compris (`MODULE_JUGEMENT.operations_au_gain_juge`). Mêmes opérations,
      2 000 € de glissement chacune : le contrôle du gain passe sans, bloque avec.
  V3  A-1074 au sens standard (DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160 ③) : le niveau lu par la porte est 0,025, un
      côté de la fourchette bilatérale à 95 % ; une courbe dont p d'un côté vaut 0,03 (entre 0,025 et 0,05) n'est PAS
      RÉFUTÉE.
  V4  A-1232 (Jean-Luc, 03-12-2026 à 20h15) : les opérations achetées dans une phase NON TERMINÉE sont exclues du
      contrôle « aucune époque perdante à coup sûr » et affichées à part (`controle_des_types_de_marche`).

① RÔLE — Prouver chaque branchement par un cas qui appelle sa fonction, et que retirer le branchement le fait rougir.
② CONTEXTE D'APPEL — À la main ; le prouveur des lignes (`PROUVER_LES_LIGNES_BRANCHEES.py`, « --un-cas »).
③ ENTRÉE — Voir USAGE.
④ CONDITIONS D'ENTRÉE — programmes/ sous la racine (MODULE_JUGEMENT, CONTRATS_DES_FICHIERS, MODULE_COURBE_DU_COMPTE),
  gouvernance/REGISTRE_REGLES.md et le fichier des seuils en attente (V1, V3).
⑤ SORTIE — Code : 0 tout vert (avec --saboter : chaque sabotage a fait rougir son cas) ; 1 un rouge ou un sabotage
  muet ; 2 usage, cas inconnu ou fichier manquant (R-734).
  [rend: 1]
⑥ TRAITEMENT — Les cas V1 à V4 ; --saboter : chaque sabotage réécrit UN texte de MODULE_JUGEMENT.py dans une copie de
  programmes/ (liens pour le reste) et rejoue son cas, qui doit rougir.
⑦ UNITÉ — Euros ; rendements en fractions par séance ; probabilités.
⑧ POURQUOI — R-731 (une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration) ; R-734.
⑨ CE QUI CLOCHE — ① Les courbes sont fabriquées (une séance par gain) : la vraie fonction de la courbe a ses épreuves
  (EPREUVES_DE_LA_COURBE_DU_COMPTE). ② V1 et V3 lisent la table réelle : si la porte change son ordre de lecture
  (REGISTRE puis seuils en attente), ces cas ne le voient pas.
⑩ EFFET — Écrit et efface un dossier temporaire (--saboter) ; rien sous la racine.
⑪ TERMINAISON — Rend la main ; chaque sabotage est un sous-processus borné à 120 s.
  [sort: oui — code de sortie]
"""
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.abspath(__file__)


def _modules(racine):
    """Charge les modules de la racine. ① RÔLE — lire les programmes de CETTE racine. ⑤ SORTIE — UNE valeur : (J, C).
    [rend: 1] ⑩ EFFET — modifie sys.path. ⑪ TERMINAISON — rend la main ou lève ImportError. [sort: non]"""
    p = os.path.join(racine, "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    import MODULE_JUGEMENT as J
    import CONTRATS_DES_FICHIERS as C
    return J, C


def _table_de_la_porte(racine, J):
    """La table comme la porte la compose : REGISTRE, puis le fichier des seuils en attente par-dessus.
    ⑤ SORTIE — UNE valeur : {clé : case}. [rend: 1] ⑨ CE QUI CLOCHE — ordre recopié de JUGER_UNE_FICHE. [sort: non]"""
    t = {}
    with open(os.path.join(racine, "gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as f:
        t.update(J.table_de_la_loi(f.read()))
    t.update(J.table_des_seuils_en_attente(racine))
    return t


def _ops(gains, pas=3):
    """Des opérations fictives espacées : une par gain. ⑤ SORTIE — (opérations, séances). [rend: 2] [sort: non]"""
    import datetime as dt
    d0 = dt.date(2019, 1, 1)
    seances = []
    d = d0
    while len(seances) < pas * len(gains) + 5:
        if d.weekday() < 5:
            seances.append(d.isoformat())
        d += dt.timedelta(days=1)
    ops = [{"valeur": "AAA", "date_signal": seances[pas * i], "date_entree": seances[pas * i],
            "date_sortie": seances[pas * i + 1], "net": float(g), "net_glissement_paye": float(g), "motif": "TP"} for i, g in enumerate(gains)]
    return ops, seances


def _courbe(gains, mode="au_cours"):
    """Une courbe fabriquée : un rendement par gain (÷ 100 000 €). [rend: 1] [sort: non]"""
    return {"mode": mode, "rendements": [g / 100000.0 for g in gains]}


def _grille(J, table, ops, **kw):
    """La grille avec ce qu'il faut pour que la voie RÉFUTÉE soit ouverte (années, regard, cas 2). [rend: 1]"""
    a = dict(ops=ops, declaration_manquants=[], seances_hors_examen=0, regards_anterieurs=[])
    a.update(kw)
    return J.grille_de_validation(table, "2", 1, **a)


def v1(racine):
    """VERDICT-2 : RÉFUTÉE sur la courbe, au niveau de la porte réelle. [rend: 2]"""
    J, C = _modules(racine)
    t = _table_de_la_porte(racine, J)
    refutee = C.MOTS_DU_VERDICT[1]
    perd = [-900.0] * 40 + [300.0] * 20
    gagne = [900.0] * 40 + [-300.0] * 20
    ops_g, _s = _ops(gagne)
    ops_p, _s = _ops(perd)
    a = _grille(J, t, ops_g, courbe_du_compte=_courbe(perd))["verdict"]
    b = _grille(J, t, ops_p, courbe_du_compte=_courbe(gagne))["verdict"]
    c = _grille(J, t, ops_p)["verdict"]
    d = _grille(J, t, ops_p, courbe_du_compte=_courbe(perd, mode="lissee"))["verdict"]
    ok = a == refutee and b != refutee and c != refutee and d != refutee
    return ok, ("ops gagnantes + courbe perdante : %s · ops perdantes + courbe gagnante : %s · sans courbe : %s · "
                "courbe lissée : %s" % (a, b, c, d))


def v2(racine):
    """A-1068 (c) : gain jugé glissement compris. [rend: 2]"""
    J, C = _modules(racine)
    t = _table_de_la_porte(racine, J)
    gagne = [900.0] * 40 + [-300.0] * 20
    ops, _s = _ops(gagne)
    glisse = [dict(o, net_glissement_paye=o["net"] - 2000.0) for o in ops]
    e0 = _grille(J, t, ops)["controles"]["gain_bat_zero"]
    e1 = _grille(J, t, glisse)["controles"]["gain_bat_zero"]
    conv = J.operations_au_gain_juge(glisse)
    ok = (e0["valeur"] is not None and e1["valeur"] is not None and e1["valeur"] > e0["valeur"]
          and e1["valeur"] > 0.5 and conv[0]["net"] == glisse[0]["net"] - 2000.0
          and conv[0]["net_frais_et_taxe"] == glisse[0]["net"])
    return ok, "p du gain sans glissement %r, avec 2 000 € par opération %r" % (e0["valeur"], e1["valeur"])


def v3(racine):
    """A-1074 bilatéral : niveau 0,025 lu à la porte ; p = 0,03 n'est pas RÉFUTÉE. [rend: 2]"""
    J, C = _modules(racine)
    t = _table_de_la_porte(racine, J)
    niveau, r = J.seuil_de_la_loi(t, "refutation_borne_haute")
    # une courbe dont la probabilité d'un côté tombe entre 0,025 et 0,05 : on cherche le décalage par dichotomie
    base = [((i * 7919) % 200 - 100) * 10.0 for i in range(120)]
    def p_de(dec):
        x = [g + dec for g in base]
        return J.probabilite_epoque_perdante([g / 1e5 for g in x], len(x))["p_perdante"], x
    lo, hi = -300.0, 0.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if p_de(mid)[0] < 0.03:
            lo = mid
        else:
            hi = mid
    p, x = p_de(lo)
    ops, _s = _ops([-900.0] * 40 + [300.0] * 20)     # observations mesurables : la voie RÉFUTÉE est ouverte
    v = _grille(J, t, ops, courbe_du_compte=_courbe(x))["verdict"]
    # témoin : la même grille au niveau 0,05 RÉFUTE cette courbe — c'est bien le niveau 0,025 qui la sauve
    t05 = dict(t, refutation_borne_haute=dict(t["refutation_borne_haute"], valeur="0,05"))
    v05 = _grille(J, t05, ops, courbe_du_compte=_courbe(x))["verdict"]
    ok = (niveau == 0.025 and 0.025 < p < 0.05 and v != C.MOTS_DU_VERDICT[1]
          and v05 == C.MOTS_DU_VERDICT[1])
    return ok, "niveau lu %r (%s) · p d'un côté %.4f · verdict %s · au niveau 0,05 : %s" % (niveau, r, p, v, v05)


def v4(racine):
    """A-1232 : phases non terminées exclues du contrôle ⑦, affichées. [rend: 2]"""
    J, C = _modules(racine)
    quatre = [x for x in C.TYPES_DE_MARCHE_ADMIS if x != "INCONNU"]
    jours = ["2019-01-%02d" % i for i in range(1, 29)]
    types = {d: quatre[i // 7] for i, d in enumerate(jours)}
    ops = [{"valeur": "AAA", "date_signal": d, "date_entree": d, "date_sortie": d, "net": 3000.0 + 10 * i}
           for i, d in enumerate(jours[:7] + jours[14:21])]
    # réunion 3 (A-1241) : pertes à l'échelle des gains — la variance regroupée (tous les trades) prouve la perte
    ops += [{"valeur": "AAA", "date_signal": d, "date_entree": d, "date_sortie": d, "net": -3000.0 - 37 * i}
            for i, d in enumerate(jours[21:28])]
    bout = set(jours[21:28])
    avec = J.controle_des_types_de_marche(ops, types, 0.05, None, seances_non_terminees=bout)
    sans = J.controle_des_types_de_marche(ops, types, 0.05, None)
    a_part = avec["detail"].get("epoques_non_terminees", {})
    ok = (avec["etat"] == "PASSE" and sans["etat"] == "BLOQUE" and a_part.get("n_operations") == 7
          and abs(a_part.get("gain_eur") - sum(o["net"] for o in ops if o["date_entree"] in bout)) < 1e-9)
    return ok, "avec l'exclusion : %s, à part %s · sans : %s" % (avec["etat"], a_part, sans["etat"])


def v5(racine):
    """A-1068 (c) au TRI : la partie de réglage (colonnes « _70 ») est chiffrée glissement compris. [rend: 2]"""
    J, C = _modules(racine)
    import importlib.util
    sp = importlib.util.spec_from_file_location("JOUER_LES_VERSIONS_lot_v",
                                                os.path.join(racine, "programmes", "JOUER_LES_VERSIONS.py"))
    JV = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(JV)
    ops, seances = _ops([900.0, -300.0] * 20, pas=5)
    ops = [dict(o, net_glissement_paye=o["net"] - 100.0) for o in ops]
    fr = seances[int(0.7 * len(seances))]
    # seules les opérations des 70 % moins la bande : la coupure refuse le reste (garde-fou d'A-1078)
    garde = [o for o in ops if o["date_sortie"] < fr]
    c = J.coupure_70_30(garde, seances, horizon=5, frontiere=fr)
    garde = [o for o in garde if o["date_signal"] < fr][:max(0, c.get("res_70", {}).get("n", 0))]
    _emb, r70 = JV.partie_de_reglage(J, garde, seances, 5, fr)
    attendu = round(sum(o["net"] - 100.0 for o in garde), 2)
    ok = r70.get("n", 0) > 0 and abs(r70["net"] - attendu) < 0.01
    return ok, "%d opérations des 70 %% : gain %r, attendu glissement compris %r (frais seuls %r)" % (
        r70.get("n", 0), r70.get("net"), attendu, round(sum(o["net"] for o in garde), 2))


def v6(racine):
    """Réunion 2 (R-708) : UNE seule lecture de `phase_terminee` pour les deux regroupements — par époque (lot T,
    `DATER_LES_TYPES_DE_MARCHE.epoques_non_terminees`) et par séance (lot V, `seances_des_phases_non_terminees`).
    Une ligne valide « 0 » est non terminée des deux côtés ; une valeur illisible est REFUSÉE des deux côtés (la plus
    stricte des deux anciennes lectures). [rend: 2]"""
    J, _C = _modules(racine)
    dater = J._module_des_types_de_marche()
    bonnes = [{"date": "2019-01-0%d" % i, "epoque": "1" if i < 4 else "2", "sens": "HAUSSE",
               "phase_terminee": "0" if i < 4 else "1"} for i in range(1, 7)]
    folle = bonnes[:5] + [dict(bonnes[5], phase_terminee="peut-être")]
    vrai = J._decoupage_de_la_case
    try:
        J._decoupage_de_la_case = lambda texte, racine: (bonnes, "")
        lu_b = J.seances_des_phases_non_terminees("case", racine, [l["date"] for l in bonnes])
        J._decoupage_de_la_case = lambda texte, racine: (folle, "")
        lu_f = J.seances_des_phases_non_terminees("case", racine, [l["date"] for l in folle])
    finally:
        J._decoupage_de_la_case = vrai
    ep_b = [e["epoque"] for e in dater.epoques_non_terminees(bonnes)]
    try:
        dater.epoques_non_terminees(folle)
        ep_f = "ACCEPTÉE"
    except ValueError as e:
        ep_f = "refusée : %s" % e
    ok = (lu_b == ({"2019-01-01", "2019-01-02", "2019-01-03"}, "") and ep_b == [1]
          and lu_f[0] is None and lu_f[1].startswith("NON JUGEABLE") and ep_f.startswith("refusée"))
    return ok, "par séance %r · par époque %r · illisible : séance %r, époque %s" % (lu_b, ep_b, lu_f, ep_f)


CAS = (("V1", v1), ("V2", v2), ("V3", v3), ("V4", v4), ("V5", v5), ("V6", v6))

# LES SABOTAGES : (nom, texte présent UNE fois, remplacement, cas qui doit rougir[, programme, défaut MODULE_JUGEMENT])
SABOTAGES = (
    # réunion 3 : ancre devenue double (essai-r3b, `retirees_par_la_purge_70`) ; elle vise la coupure de `partie_de_reglage`
    ("SV5_tri_hors_glissement", "    # Les colonnes de la période entière (comparées au témoin) restent frais et taxe seuls.\n"
     "    c = mod_jug.coupure_70_30(mod_jug.operations_au_gain_juge(ops), seances_de_la_fiche, horizon=horizon,",
     "    # Les colonnes de la période entière (comparées au témoin) restent frais et taxe seuls.\n"
     "    c = mod_jug.coupure_70_30(ops, seances_de_la_fiche, horizon=horizon,", "V5", "JOUER_LES_VERSIONS.py"),
    ("SV1_refutation_par_operation", "        jours, _rc = rendements_de_la_courbe(courbe_du_compte)\n",
     "        jours, _rc = list(gains), \"\"\n", "V1"),
    ("SV1b_courbe_lissee_admise", '    if courbe.get("mode") != CC.AU_COURS:', "    if False:", "V1"),
    # SV2 réancré le 09-12-2026 (A-1349, cause 04 des rouges du certificat du 09-12 à 09h55 : « trouvée 0 fois ») : la
    # réunion 3 a rendu l'appel STRICT et l'a placé sous `try` ; même geste saboté : la conversion au gain jugé disparaît.
    ("SV2_gain_hors_glissement", "        ops = operations_au_gain_juge(ops, exiger=True)\n", "        pass\n", "V2"),
    ("SV3_niveau_double", '    niveau, _rn = seuil_de_la_loi(table, "refutation_borne_haute")\n',
     '    niveau, _rn = seuil_de_la_loi(table, "refutation_borne_haute")\n    niveau = None if niveau is None else 2 * niveau\n',
     "V3"),
    ("SV4_exclusion_retiree", '    ops = [o for o in ops if o.get("date_entree") not in hors]\n', "", "V4"),
    # réunion 2 : la lecture commune rendue laxiste (l'ancienne lecture du lot T : tout sauf « 1 » est non terminé)
    ("SV6_lecture_commune_laxiste", '    if v not in ("0", "1"):\n        raise ValueError("phase_terminee illisible',
     '    if False:\n        raise ValueError("phase_terminee illisible', "V6", "DATER_LES_TYPES_DE_MARCHE.py"),
    # réunion 2 : le juge relit le champ à sa façon au lieu d'appeler la lecture commune (R-708)
    ("SV6b_seconde_lecture_au_juge", "    lire = _module_des_types_de_marche().phase_non_terminee",
     '    lire = lambda l: str(l.get("phase_terminee")) != "1"', "V6"),
)


def un_cas(nom, racine):
    """Joue un cas, rend (vert, détail). [rend: 2]"""
    try:
        return dict(CAS)[nom](racine)
    except Exception as e:  # noqa: BLE001 — une exception est un rouge
        return False, "EXCEPTION %s: %s" % (type(e).__name__, e)


def main(argv):
    """Verdict. ① RÔLE — cas, puis sabotages. ⑤ SORTIE — 0, 1 ou 2. [rend: 1] [sort: non]"""
    if argv[1:2] == ["--un-cas"]:
        # PROTOCOLE D'UN CAS (CONTRATS.OPTION_D_UN_CAS) : 0 vert · 1 rouge · 2 cas inconnu ou arguments
        if len(argv) != 4 or argv[2] not in dict(CAS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        ok, d = un_cas(argv[2], os.path.abspath(argv[3]))
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", argv[2], d[:400]))
        return 0 if ok else 1
    pos = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--saboter"} or not os.path.isdir(os.path.join(pos[0], "programmes")):
        print(__doc__.split("LE SENS")[0])
        return 2
    racine = os.path.abspath(pos[0])
    rouge = False
    for nom, _f in CAS:
        ok, d = un_cas(nom, racine)
        rouge |= not ok
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", nom, d[:400]))
    if rouge or "--saboter" not in opts:
        return 1 if rouge else 0
    travail = tempfile.mkdtemp(prefix="lot_v_sab_")
    try:
        for s in SABOTAGES:
            nom, avant, apres, vise = s[:4]
            prog = s[4] if len(s) > 4 else "MODULE_JUGEMENT.py"
            sab = os.path.join(travail, nom)
            os.makedirs(sab)
            for x in os.listdir(racine):
                if x != "programmes":
                    os.symlink(os.path.join(racine, x), os.path.join(sab, x))
            shutil.copytree(os.path.join(racine, "programmes"), os.path.join(sab, "programmes"))
            f = os.path.join(sab, "programmes", prog)
            texte = open(f, encoding="utf-8").read()
            if texte.count(avant) != 1:
                print("IMPOSSIBLE — ancre du sabotage %s trouvée %d fois" % (nom, texte.count(avant)))
                return 2
            open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
            p = subprocess.run([sys.executable, "-B", ICI, "--un-cas", vise, sab], capture_output=True, text=True,
                               timeout=120)
            mord = p.returncode == 1
            rouge |= not mord
            print("%s %s → %s : %s" % ("MORD " if mord else "MUET ", nom, vise, (p.stdout + p.stderr).strip()[-200:]))
            shutil.rmtree(sab, ignore_errors=True)
    finally:
        shutil.rmtree(travail, ignore_errors=True)
    print("VERDICT : %s" % ("conforme" if not rouge else "NON CONFORME"))
    return 1 if rouge else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
