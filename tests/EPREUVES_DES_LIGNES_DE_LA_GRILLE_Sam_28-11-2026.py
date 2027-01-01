#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_LIGNES_DE_LA_GRILLE_Sam_28-11-2026.py — Sam 28-11-2026 (Paris), lot GRILLE du plan R505. Simulation
uniquement : des opérations FICTIVES, aucun ordre réel, aucune stratégie réelle jouée.

LE SENS EN TÊTE — La grille de R-505 v2 (donnees/GRILLE_R505_V2.csv) retient le verdict tant qu'une ligne des étapes 1 à
5 n'est pas BRANCHÉE (A-1109, confirmé par Jean-Luc le 28-11-2026 à 12h25, A-1114). Ce fichier prouve, une propriété
par cas, les lignes que le lot GRILLE a branchées ou reconnues couvertes dans le juge (MODULE_JUGEMENT.grille_de_validation),
et sabote chaque propriété pour montrer que son cas rougit. Les seuils viennent de la VRAIE table de R-505 du REGISTRE
et du vrai fichier des seuils en attente (R-732) ; les opérations sont fictives.

① RÔLE — Les épreuves des lignes AFF-4, AFF-5, AFF-7 (rôle), AFF-EPOQUES-GAGNANTES, VERDICT-1, VERDICT-3, VERDICT-4,
  VERDICT-PREMIER-BLOQUANT, VERDICT-DONNEES-DE-CHOIX, E5-REGARD-UNIQUE, E5-6, E1-DECLARATION, P-CAS-1.
② CONTEXTE D'APPEL — À la main ou par GitHub : `python3 -B tests/EPREUVES_DES_LIGNES_DE_LA_GRILLE_Sam_28-11-2026.py
  <racine> [--saboter]` ; en interne `--cas <copie>`.
③ ENTRÉE — La racine d'un dépôt (programmes/, gouvernance/REGISTRE_REGLES.md, donnees/ dessous).
④ CONDITIONS D'ENTRÉE — Le REGISTRE porte la table de R-505 ; le fichier des seuils en attente est lisible.
⑤ SORTIE — Le code de sortie : 0 tout vert (et, avec --saboter, chaque sabotage mord) ; 1 sinon ; 2 si une cible de
  sabotage est introuvable ou si le contrôle n'a pas pu tourner (R-734).
⑥ TRAITEMENT — Z0 sur une copie intacte, puis chaque sabotage sur une copie de programmes/.
⑦ UNITÉ — Euros ; probabilités ; pourcents pour le point mort.
⑧ POURQUOI — R-731 : une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration.
⑨ CE QUI CLOCHE — ① Les opérations sont fictives : seule la table des seuils est une vraie ligne (R-732 partiel).
  ② La porte (JUGER_UNE_FICHE) n'est pas jouée ici : ces cas appellent la grille directement ; la jonction est éprouvée
  par EPREUVES_DE_LA_PORTE (GitHub, PorteEntree). ③ AFF-7 : seul le RÔLE est éprouvé, en CAS 2 (RETIRES_EN_CAS_2 du lot
  I1FIX3, fusionné le 02-12) ; en cas 1, voisins et frais doublés restent des CONDITIONS (décision pour Jean-Luc), d'où
  leurs mesures fournies au cas de référence. La mesure des voisins n'a pas d'auteur à la porte.
⑩ EFFET — Dossiers temporaires, effacés.
⑪ TERMINAISON — Chaque relance est bornée à 600 s.
"""
import datetime as dt
import os
import random
import shutil
import subprocess
import sys
import tempfile

G = "MODULE_JUGEMENT.py"
SABOTAGES = {
    "S1_taux_redevient_condition": [(G, '("taux_face_au_point_mort", "borne_basse_du_gain")})',
                                     '("borne_basse_du_gain",)})')],
    "S2_borne_redevient_condition": [(G, '("taux_face_au_point_mort", "borne_basse_du_gain")})',
                                      '("taux_face_au_point_mort",)})')],
    "S3_voisins_redevient_condition_en_cas_2": [(G, 'RETIRES_EN_CAS_2 = ("voisins", "frais_doubles")',
                                                 'RETIRES_EN_CAS_2 = ("frais_doubles",)')],
    "S4_hors_du_verdict_reste_inconnu": [(G, '        if cle in HORS_DU_VERDICT and x["etat"] == "INCONNU":\n',
                                          '        if False:\n')],
    "S5_inclusion_refuse_hors_du_verdict": [(G, '            if cle in HORS_DU_VERDICT and role == "AFFICHAGE":\n',
                                             '            if False:\n')],
    "S6_inclusion_admet_tout_sans_objet": [(G, '            if cle in HORS_DU_VERDICT and role == "AFFICHAGE":\n',
                                            '            if True:\n')],
    "S7_minimum_d_epoques_bloque": [(G, '    if perdantes:\n        rendu["etat"] = "BLOQUE"\n',
                                     '    if perdantes or (minimum is not None and gagnants < minimum):\n'
                                     '        rendu["etat"] = "BLOQUE"\n')],
    "S8_motif_des_donnees_de_choix": [(G, '    "annees_d_examen": "DONNÉES DE CHOIX",', '    "annees_d_examen": "TROP PETIT",')],
    "S9_non_jugeable_devient_non_tranchee": [(G, '        rendu.update(verdict=mots[3], motif=declaration_manquants[0]',
                                              '        rendu.update(verdict=mots[2], motif=declaration_manquants[0]')],
    "S10_regard_jamais_bloque": [(G, '    elif regards_anterieurs:\n        c["regard_unique"]',
                                  '    elif False:\n        c["regard_unique"]')],
    "S11_kelly_minimum_ecrit_dans_le_code": [(G, '    kmin, r_kmin = seuil_de_la_loi(table, "kelly_minimum")',
                                              '    kmin, r_kmin = 0.0, ""')],
    "S12_condition_inconnue_admise": [(G, '        if role == "CONDITION":\n            if etat == "PASSE":\n'
                                          '                continue\n            return cle',
                                       '        if role == "CONDITION":\n            continue')],
    "S13_cas_1_sans_sans_objet": [(G, '            c[cle] = _controle("SANS_OBJET", raison="cas 1 : stratégie figée (R-505 ⑧)")',
                                   '            c[cle] = _controle("INCONNU", raison="cas 1")')],
}


def lancer(racine, sabotage):
    """Copie programmes/ (et lie gouvernance/, donnees/), applique un sabotage, relance ce fichier en « --cas ».
    ① RÔLE — Un passage sur une copie, intacte (Z0) ou sabotée. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `racine` ;
    `sabotage` : un nom de SABOTAGES ou None. ④ CONDITIONS D'ENTRÉE — programmes/ existe. ⑤ SORTIE — DEUX valeurs : le
    code (2 si une cible est introuvable) et la sortie. [rend: 2] ⑥ TRAITEMENT — copier, remplacer (texte présent une
    fois exactement), relancer. ⑦ UNITÉ — — ⑧ POURQUOI — R-731 : le sabotage porte sur une COPIE. ⑨ CE QUI CLOCHE —
    gouvernance/ et donnees/ sont LIÉS, pas copiés : aucun cas n'y écrit. ⑩ EFFET — un dossier temporaire, effacé.
    ⑪ TERMINAISON — bornée à 600 s. [sort: non]"""
    tmp = tempfile.mkdtemp(prefix="GRILLE_epreuve_")
    try:
        prog = os.path.join(tmp, "programmes")
        shutil.copytree(os.path.join(racine, "programmes"), prog, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for d in ("gouvernance", "donnees"):
            os.symlink(os.path.join(os.path.abspath(racine), d), os.path.join(tmp, d))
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


# PROTOCOLE_D_UN_CAS (lot M1FUS12) : le cas que « --un-cas » fait jouer seul, s'il a été joué, et s'il a rougi.
UN_CAS = {"nom": None, "joue": False, "rouge": False}


def cas(racine):
    """Joue les cas sur la copie `racine` et rend le nombre de rouges.
    ① RÔLE — Les propriétés des lignes de la grille branchées par le lot GRILLE. ② CONTEXTE D'APPEL — `main --cas`.
    ③ ENTRÉE — la racine de la copie. ④ CONDITIONS D'ENTRÉE — programmes/, gouvernance/, donnees/ sous la racine.
    ⑤ SORTIE — UNE valeur : le nombre de rouges. [rend: 1] ⑥ TRAITEMENT — L0 à L13, chacun isolé (une exception est un
    rouge). ⑦ UNITÉ — euros. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — voir l'en-tête. ⑩ EFFET — affiche.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import MODULE_JUGEMENT as J
    import CONTRATS_DES_FICHIERS as C
    import CONTRATS_DES_FICHIERS as C
    rouges = []

    def ok(nom, cond, detail=""):
        print("%s %s %s" % ("VERT " if cond else "ROUGE", nom, detail))
        if not cond:
            rouges.append(nom)

    def essai(nom, f):
        # PROTOCOLE_D_UN_CAS (lot M1FUS12, A-1160) : avec « --un-cas », seul le cas nommé se joue, et son rouge à lui
        # seul fait le code
        if UN_CAS["nom"] is not None and nom != UN_CAS["nom"]:
            return
        avant = len(rouges)
        try:
            f()
        except Exception as ex:   # une exception est un rouge, jamais un silence (R-734)
            ok(nom + " (exception)", False, "%s: %s" % (type(ex).__name__, ex))
        if nom == UN_CAS["nom"]:
            UN_CAS["joue"], UN_CAS["rouge"] = True, len(rouges) > avant

    # LA VRAIE TABLE (R-732) : R-505 du REGISTRE, recouverte par les seuils en attente, comme la porte (JUGER_UNE_FICHE ①ter)
    table = J.table_de_la_loi(open(os.path.join(racine, "gouvernance/REGISTRE_REGLES.md"), encoding="utf-8").read())
    table.update(J.table_des_seuils_en_attente(racine))
    # LA VERSION 2 DE LA LOI (A-1679) RETIRE voisins ET frais_doubles (« — ») ; leur sort au cas 1 est la question QA-1, à Jean-Luc.
    # Le juge les y exige toujours : avec la vraie table, aucune stratégie figée n'est validée, et L0v le vérifie. Les autres cas
    # jouent le cas 1 avec les deux lignes de la version 1, pour éprouver chaque contrôle seul.
    table_vraie = dict(table)
    table.update({"voisins": {"valeur": "26 voisins à ±10 %, tous gagnants", "sens": "version 1", "source": "DÉL-D36"},
                  "frais_doubles": {"valeur": "courtage et taxe × 2, gain > 0", "sens": "version 1", "source": "DÉL-D36"}})
    VALIDEE, REFUTEE, NON_TRANCHEE, NON_JUGEABLE = C.MOTS_DU_VERDICT
    # Une stratégie au gain franc : 60 opérations sans chevauchement, 40 à +900 €, 20 à −300 €.
    gains = [900] * 40 + [-300] * 20
    random.Random(7).shuffle(gains)
    d0 = dt.date(2030, 1, 1)
    seances = [(d0 + dt.timedelta(days=i)).isoformat() for i in range(len(gains) * 3 + 5)]
    bonnes = [{"net": float(g), "net_glissement_paye": float(g), "date_signal": seances[i * 3], "date_entree": seances[i * 3],
               "date_sortie": seances[i * 3 + 1], "valeur": "X"} for i, g in enumerate(gains)]

    def hasard(net, n=2000, au_dessus=0):
        g = sorted([net - 1000.0 - i for i in range(n - au_dessus)] + [net + 1.0 + i for i in range(au_dessus)])
        # RECALÉ LE 28-12-2026 (A-1668) : le contrôle ne tire plus rien. Le rendu synthétique porte la MÊME probabilité qu'avant,
        # (1 + au_dessus) ÷ (1 + n), calculée ici et non lue au programme ; les gains restent, pour les modes affichés
        return {"mode": "meme_type", "n_tirages": n, "gains_des_tirages": g, "signaux_sans_type": [],
                "operations_sans_type": 0, "signaux_absents_du_decoupage": [],
                "a_meteo_egale": {"p": (1.0 + au_dessus) / (1.0 + n), "operations_comparees": None, "impossible": "",
                                  "ne_prouve_rien": "", "historique_du_reglage": True, "avertissements": []}}

    def _pour(ops, liste):
        """Dit à chaque rendu combien d'opérations il compare : celles de la grille. [rend: 1] [sort: non]"""
        return [dict(h, a_meteo_egale=dict(h["a_meteo_egale"], operations_comparees=len(ops))) for h in liste]
    m = len(seances) // 2
    voisins_ok = {"n_voisins": 26, "n_voisins_gagnants": 26, "ecart_pct": 10.0}
    # cas 1 : voisins et frais doublés restent des CONDITIONS (lot I1FIX3, RETIRES_EN_CAS_2 en cas 2 seulement) : mesurés ici
    frais_ok = {"gain_moyen_frais_doubles_eur": 200.0, "multiplicateur_des_frais": 2.0}
    base_ext = {"kelly": {"kelly": 0.2, "gain_moyen_net_eur": 500.0}, "voisins": voisins_ok, "frais_doubles": frais_ok}

    def g(**kw):
        a = dict(cas="1", k=1, ops=bonnes, point_mort_pct=40.0, declaration_manquants=[], seances_hors_examen=0,
                 regards_anterieurs=[], hasard=[hasard(sum(gains))], mesures_externes=base_ext,
                 # A-1197 (lot essai-m1-juge) : la case nomme le découpage figé ; la grille reçoit les types des séances
                 epoques_declarees=C.MARQUE_DES_TYPES_DE_MARCHE_FIGES + " fictif.csv @ " + "0" * 16,
                 types_des_seances_d_examen={s: ("HAUSSE_CALME" if i < m else "BAISSE_CALME")
                                             for i, s in enumerate(seances)},
                 annees_d_examen="%s..%s" % (seances[0], seances[-1]), seances_d_examen=seances,
                 # lot J (03-12-2026) : le contrôle 3 du jour même — version « toujours », tout en hausse calme
                 ou_la_version_joue={"quand_jouer": "toujours", "jour_meme": True,
                                     "types_du_jour_meme": {s: "HAUSSE_CALME" for s in seances}})
        a.update(kw)
        a["hasard"] = _pour(a["ops"], a["hasard"]) if a["ops"] and a["hasard"] else a["hasard"]
        return J.grille_de_validation(a.pop("la_table", table), **a)

    def l0():
        r = g()
        ok("L0 référence : tout fourni sauf les mesures retirées du verdict → Validée", r["verdict"] == VALIDEE,
           (r["verdict"], r["premier_controle_bloquant"]))
    essai("L0", l0)

    def l0v():   # la vraie table de la loi version 2, au cas 1 puis au cas 2
        r = g(la_table=table_vraie)
        x = [r["controles"][c]["etat"] for c in ("voisins", "frais_doubles")]
        ok("L0v loi version 2, cas 1 : voisins et frais doublés INCONNUS, jamais Validée (question QA-1)",
           x == ["INCONNU", "INCONNU"] and r["verdict"] == NON_TRANCHEE and r["premier_controle_bloquant"] == "voisins",
           (x, r["verdict"], r["premier_controle_bloquant"]))
        r2 = g(la_table=table_vraie, cas="2")
        y = [r2["controles"][c]["role"] for c in ("voisins", "frais_doubles")]
        ok("L0v loi version 2, cas 2 : ces deux contrôles ne sont pas des conditions", y == ["AFFICHAGE", "AFFICHAGE"], y)
    essai("L0v", l0v)

    def l1():   # AFF-4 (A-1084)
        r = g(point_mort_pct=99.0)
        x = r["controles"]["taux_face_au_point_mort"]
        ok("L1 AFF-4 : taux sous le point mort (99 %) → BLOQUE affiché, rôle AFFICHAGE, verdict Validée",
           x["etat"] == "BLOQUE" and x["role"] == "AFFICHAGE" and r["verdict"] == VALIDEE, (x["etat"], x["role"], r["verdict"]))
    essai("L1", l1)

    def l2():   # AFF-5 (A-1085)
        x = g()["controles"]["borne_basse_du_gain"]
        ok("L2 AFF-5 : le pire cas en argent est un AFFICHAGE mesuré (borne basse en euros)",
           x["role"] == "AFFICHAGE" and x["etat"] in ("PASSE", "BLOQUE") and isinstance(x["valeur"], float),
           (x["role"], x["etat"], x["valeur"]))
    essai("L2", l2)

    def l3():   # AFF-7 (A-1066), rôle seulement, en cas 2 (RETIRES_EN_CAS_2 du lot I1FIX3 ; cas 1 : décision pour Jean-Luc)
        r = g(cas="2", mesures_externes={**base_ext, "voisins": {"n_voisins": 26, "n_voisins_gagnants": 25, "ecart_pct": 10.0}})
        x = r["controles"]["voisins"]
        ok("L3 AFF-7 : cas 2, 25 voisins gagnants sur 26 → AFFICHAGE, ne retient pas le verdict",
           x["role"] == "AFFICHAGE" and r["premier_controle_bloquant"] != "voisins", (x["role"], x["etat"], r["premier_controle_bloquant"]))
    essai("L3", l3)

    def l4():   # VERDICT-1 : hors du verdict (A-1092, A-1114)
        r = g()
        etats = {c: (r["controles"][c]["etat"], r["controles"][c]["role"]) for c in J.HORS_DU_VERDICT}
        ok("L4 VERDICT-1 : gain et creux en un jeton non mesurés → SANS_OBJET affichés, Validée",
           all(v == ("SANS_OBJET", "AFFICHAGE") for v in etats.values()) and r["verdict"] == VALIDEE, etats)
        r = g(mesures_externes={**base_ext, "gain_un_jeton": {"gain_un_jeton_eur": -50.0}})
        x = r["controles"]["gain_un_jeton"]
        ok("L4b VERDICT-1 : gain en un jeton mesuré négatif → affiché BLOQUE, ne retient pas le verdict",
           x["etat"] == "BLOQUE" and r["verdict"] == VALIDEE, (x["etat"], r["verdict"]))
        ctl = {c: dict(etat="PASSE", role="CONDITION", valeur=None, seuil=None, raison="", detail={})
               for c in C.CONTROLES_DU_VERDICT}
        ctl["kelly"] = dict(ctl["kelly"], etat="SANS_OBJET", role="AFFICHAGE")
        ok("L4c VERDICT-1 : un SANS_OBJET hors de HORS_DU_VERDICT (kelly) empêche toujours la validation",
           J.verdict_par_inclusion(ctl, list(C.CONTROLES_DU_VERDICT), "1") == "kelly")
    essai("L4", l4)

    def l5():   # AFF-EPOQUES-GAGNANTES (A-1096) — MODULE_JUGEMENT.controle_des_epoques, appelé par la grille
        # +300 / −305 alternés partout : aucune époque gagnante, aucune perdante « à coup sûr » (perte de 15 € en moyenne, écart-type ~315 €)
        ops = [dict(o, net=(300.0 if i % 2 == 0 else -330.0), net_glissement_paye=(300.0 if i % 2 == 0 else -330.0)) for i, o in enumerate(bonnes)]
        x = g(ops=ops, hasard=[hasard(sum(o["net"] for o in ops))])["controles"]["epoques"]
        d = x["detail"]
        ok("L5 AFF-EPOQUES-GAGNANTES : moins d'époques gagnantes que le minimum, aucune perdante → PASSE, minimum affiché",
           x["etat"] == "PASSE" and d.get("epoques_gagnantes", 99) < d.get("minimum_d_epoques_gagnantes", -1),
           (x["etat"], d.get("epoques_gagnantes"), d.get("minimum_d_epoques_gagnantes"), x["raison"][:80]))
    essai("L5", l5)

    def l6():   # VERDICT-DONNEES-DE-CHOIX
        r = g(seances_hors_examen=3)
        ok("L6 VERDICT-DONNEES-DE-CHOIX : 3 séances hors des années d'examen → NON TRANCHÉE (DONNÉES DE CHOIX)",
           r["verdict"] == NON_TRANCHEE and r["motif"] == "DONNÉES DE CHOIX"
           and r["premier_controle_bloquant"] == "annees_d_examen", (r["verdict"], r["motif"]))
    essai("L6", l6)

    def l7():   # VERDICT-4 et E1-DECLARATION
        r = g(declaration_manquants=["raison"])
        ok("L7 VERDICT-4 / E1-DECLARATION : déclaration sans « raison » → NON JUGEABLE, motif = le champ",
           r["verdict"] == NON_JUGEABLE and r["motif"] == "raison", (r["verdict"], r["motif"]))
    essai("L7", l7)

    def l8():   # E5-REGARD-UNIQUE
        r = g(regards_anterieurs=["2030-regard-precedent"])
        ok("L8 E5-REGARD-UNIQUE : années déjà regardées pour cette fiche → BLOQUE, DONNÉES DE CHOIX",
           r["controles"]["regard_unique"]["etat"] == "BLOQUE" and r["verdict"] == NON_TRANCHEE
           and r["premier_controle_bloquant"] == "regard_unique", (r["verdict"], r["premier_controle_bloquant"]))
    essai("L8", l8)

    def l9():   # E5-6
        r = g(mesures_externes={**base_ext, "kelly": {"kelly": 0.01, "gain_moyen_net_eur": 500.0}})
        ok("L9 E5-6 : Kelly 0,01 sous le kelly_minimum LU à la table (0,05) → NON TRANCHÉE (KELLY)",
           r["motif"] == "KELLY" and abs(r["controles"]["kelly"]["seuil"] - 0.05) < 1e-12,
           (r["motif"], r["controles"]["kelly"]["seuil"]))
    essai("L9", l9)

    def l10():  # VERDICT-PREMIER-BLOQUANT
        r = g(hasard=None)
        ok("L10 VERDICT-PREMIER-BLOQUANT : hasard non mesuré → INCONNU, NON TRANCHÉE nommant le contrôle",
           r["verdict"] == NON_TRANCHEE and r["premier_controle_bloquant"] == "bat_le_hasard"
           and r["motif"] == "MESURE MANQUANTE bat_le_hasard", (r["verdict"], r["motif"]))
    essai("L10", l10)

    def l11():  # VERDICT-3
        r = g(hasard=[hasard(sum(gains), 2000, 1000)])
        ok("L11 VERDICT-3 : le hasard fait aussi bien une fois sur deux → NON TRANCHÉE suivie de son motif",
           r["verdict"] == NON_TRANCHEE and r["motif"] == "NE BAT PAS LE HASARD", (r["verdict"], r["motif"]))
    essai("L11", l11)

    def l12():  # P-CAS-1
        r1, r2 = g(), g(cas="2", mesures_externes=base_ext)
        ok("L12 P-CAS-1 : cas 1 → surapprentissage et Sharpe dégonflé SANS_OBJET ; cas 2 → INCONNU sans mesure",
           r1["controles"]["surapprentissage"]["etat"] == "SANS_OBJET"
           and r1["controles"]["sharpe_degonfle"]["etat"] == "SANS_OBJET"
           and r2["controles"]["surapprentissage"]["etat"] == "INCONNU" and r2["verdict"] != VALIDEE,
           (r1["controles"]["surapprentissage"]["etat"], r2["controles"]["surapprentissage"]["etat"]))
    essai("L12", l12)

    def l13():  # aucune clé du contrat n'est sans rôle
        roles = {c: J.role_du_controle(table, c)[0] for c in C.CONTROLES_DU_VERDICT}
        ok("L13 chaque contrôle du contrat a un rôle lu dans la loi ou la table (aucun None)",
           all(v in ("CONDITION", "AFFICHAGE") for v in roles.values()), {c: v for c, v in roles.items() if v is None})
    essai("L13", l13)

    print("ROUGES : %d %s" % (len(rouges), " ".join(rouges)))
    return len(rouges)


def main():
    """Z0, puis les sabotages avec --saboter. ① RÔLE — l'épreuve entière. ② CONTEXTE D'APPEL — la ligne de commande.
    ③ ENTRÉE — argv. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — le code de sortie (voir l'en-tête). [rend: 0]
    ⑥ TRAITEMENT — « --cas D » : les cas ; sinon Z0 puis chaque sabotage, qui doit rendre 1 (un rouge).
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche. ⑪ TERMINAISON — sort. [sort: oui]"""
    a = sys.argv[1:]
    if a[:1] == ["--un-cas"]:
        # PROTOCOLE_D_UN_CAS (CONTRATS_DES_FICHIERS) : 0 vert · 1 rouge · 2 le cas n'a pas pu se jouer
        if len(a) != 3:
            print("UN CAS : arguments faux : %s" % a[1:])
            sys.exit(2)
        UN_CAS["nom"] = a[1]
        try:
            cas(a[2])
        except Exception as ex:
            print("UN CAS : LE CAS N'A PAS PU SE JOUER : %s: %s" % (type(ex).__name__, ex))
            sys.exit(2)
        if not UN_CAS["joue"]:
            print("UN CAS : cas inconnu : %s" % a[1])
            sys.exit(2)
        sys.exit(1 if UN_CAS["rouge"] else 0)
    if a[:1] == ["--cas"]:
        try:
            sys.exit(1 if cas(a[1]) else 0)
        except Exception as ex:
            print("LE CONTRÔLE N'A PAS PU TOURNER : %s: %s" % (type(ex).__name__, ex))
            sys.exit(2)
    if not a:
        print("usage : <racine> [--saboter]")
        sys.exit(2)
    racine = a[0]
    code, sortie = lancer(racine, None)
    print(sortie.rstrip())
    print("Z0 : code %d" % code)
    if code != 0:
        sys.exit(2 if code == 2 else 1)
    if "--saboter" not in a:
        sys.exit(0)
    muets, introuvables = [], []
    for nom in SABOTAGES:
        c, s = lancer(racine, nom)
        rouges = [l for l in s.splitlines() if l.startswith("ROUGE")]
        print("%s %s : code %d, %d rouge(s) %s" % ("MORD " if c == 1 else ("CIBLE" if c == 2 else "MUET "), nom, c,
                                                  len(rouges), " | ".join(r[:70] for r in rouges[:2])))
        (introuvables if c == 2 else muets if c != 1 else []).append(nom)
    print("VERDICT : %s — %d sabotage(s), %d muet(s), %d introuvable(s)"
          % ("conforme" if not muets and not introuvables else "NON CONFORME", len(SABOTAGES), len(muets),
             len(introuvables)))
    sys.exit(2 if introuvables else (1 if muets else 0))


if __name__ == "__main__":
    main()
