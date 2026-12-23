#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_PASSAGE_COMPLET — Mer 23-12-2026 (Paris). Simulation uniquement.

① RÔLE — Prouver que la certification de la semaine ne laisse au passage complet du week-end que ce que la règle permet,
  que rien ne s'y perd en silence, et que le radar crie quand ce passage manque ou échoue.
② CONTEXTE D'APPEL — Chaque nuit par programmes/CERTIFIER_LA_VERSION.py ; à la main avant toute livraison qui touche ce
  programme, le gabarit CERTIFICATION de programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py programmes/JUGER_LES_REPORTES.py ou les maillons 21 et 22 du radar :
  python3 tests/EPREUVES_DU_PASSAGE_COMPLET_Mer_23-12-2026.py <racine> [--saboter]
③ ENTRÉE — La racine du dépôt.
④ CONDITIONS D'ENTRÉE — PyYAML et coverage installés, bash et GNU date présents ; sinon code 2.
⑤ SORTIE — Le code de sortie : 0 si les cas P1 à P8 sont justes et, avec --saboter, si chaque sabotage fait échouer le cas
  qu'il vise ; 1 sinon ; 2 si un sabotage ne s'applique plus ou si un outil manque.
  [rend: 1]
⑥ TRAITEMENT — P1 la règle de sortie sur une table écrite à la main (seuil, durée inconnue, sans code, autres arguments,
  famille, morceau) · P2 une VRAIE ligne de journal (passage 51212669335 du 23-12-2026) : cinq passages de semaine plus
  tard, le lancement garde sa durée et reste reporté, avec les journaux puis avec les seules durées publiées · P3 sur un
  petit dépôt d'essai : les tranches puis la réunion, en semaine et au complet ; partiel manquant, modes mêlés, report
  sans droit · P4 `comparer` : ce qui se juge en semaine et ce qui attend · P5 `juger_le_passage_complet` · P6 les maillons
  21 et 22 du radar · P8 programmes/JUGER_LES_REPORTES.py sur un petit dépôt git · P7 le circuit fabriqué : le jour décidé, joué par bash à des heures choisies.
⑦ UNITÉ — Des secondes (durées), des jours (âge du passage).
⑧ POURQUOI — Décision de Jean-Luc du 23-12-2026 à 14h09 (« je suis OK pour A1 ») : les tests de nuit de 40 minutes ou plus
  qui ont déjà leur code d'épreuve longue sortent de la certification de la semaine ; passage complet chaque week-end ;
  alerte du radar s'il n'a pas eu lieu ou a échoué.
⑨ CE QUI CLOCHE — GitHub n'est pas joué : le réveil, « needs » et les sorties d'un job sont lus dans le YAML. Le radar
  entier n'est pas lancé : ses maillons 21 et 22 sont exécutés seuls, tirés du fichier.
⑩ EFFET — Écrit dans des dossiers jetables, effacés à la fin.
⑪ TERMINAISON — Rend la main ; chaque lancement est borné ; sort par sys.exit.
  [sort: oui]
"""
import ast
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

try:
    import yaml
    import coverage  # noqa: F401  (le certificateur le demande pour jouer une tranche)
except ImportError as e:
    print(f"ARRÊT : module manquant ({e.name})")
    sys.exit(2)

_args = [a for a in sys.argv[1:] if not a.startswith("--")]
DEPOT = os.path.abspath(_args[0] if _args else ".")
CERTIF, FAB, RADAR = "CERTIFIER_LA_VERSION.py", "FABRIQUER_LE_CIRCUIT_PUBLIC.py", "audit_ecosysteme.py"
REPORTES, LECTURE = "JUGER_LES_REPORTES.py", "RESULTATS_DES_EPREUVES_LONGUES.py"
PARIS = ZoneInfo("Europe/Paris")
# recopiée telle quelle du journal du passage 51212669335 (nuit du 22 au 23-12-2026)
VRAIE_LIGNE = "  ROUGE tests/EPREUVES_D_VERITE_CONNUE_DU_JUGE_Mar_10-11-2026.py --saboter · code 124 · 5400 s\n"
VRAIE_CLE = "tests/EPREUVES_D_VERITE_CONNUE_DU_JUGE_Mar_10-11-2026.py --saboter"
ENTETE = "===== étape certifier — %s (Paris) =====\n"      # la forme de programmes/ETAPE_MUETTE.py, relevée le 23-12-2026
PROGRAMME = "def a():\n    return 1\n\n\ndef b():\n    return 2\n\n\ndef c():\n    return 3\n"
EPREUVE = ("import os, subprocess, sys\nracine = sys.argv[1]\n"
           "r = subprocess.run([sys.executable, '-E', '-c', 'import sys; sys.path.insert(0, %r); import P; "
           "sys.exit(0 if P.{f}() else 1)' % os.path.join(racine, 'programmes')])\nsys.exit(r.returncode)\n")

# nom : (fichier, texte d'origine, texte saboté, cas visé)
SABOTAGES = {
    "S1_seuil_strict": (CERTIF, "0) >= SEUIL_DU_REPORT and", "0) > SEUIL_DU_REPORT and", "P1"),
    "S2_duree_inconnue_reportee": (CERTIF, "if durees.get(cle_de(l[0], l[2]), 0) >= SEUIL",
                                   "if durees.setdefault(cle_de(l[0], l[2]), 9999) >= SEUIL", "P1"),
    "S3_code_2_reporte": (CERTIF, "all(p and p[0] != 2 for p in propres)", "all(p for p in propres)", "P1"),
    "S3b_resultat_absent_reporte": (CERTIF, "all(p and p[0] != 2 for p in propres)", "all(not p or p[0] != 2 for p in propres)", "P1"),
    "S3c_une_tranche_suffit": (CERTIF, "        if not all(p and p[0] != 2 for p in propres):", "        if not any(p and p[0] != 2 for p in propres):", "P1"),
    "S3d_resultats_sans_instant": (CERTIF, "avant + 1) <= avant]", "avant + 1) <= avant + 10**9]", "P8"),
    "S3e_illisible_saute": (CERTIF, "               if dates.get(", "               if res and dates.get(", "P8"),
    "S3f_rouge_reporte": (CERTIF, "        if code == 0 or (code == 124 and", "        if True or (code == 124 and", "P1"),
    "S3g_coupure_reportee": (CERTIF, "        if code == 0 or (code == 124 and", "        if code in (0, 124) or (code == 124 and", "P3"),
    "S3h_vert_plus_vieux_accepte": (CERTIF, " and p[1] > instant for p in propres)", " for p in propres)", "P1"),
    "S3i_rouge_propre_accepte": (CERTIF, "all(p[2] and p[1] is not None", "all(p[1] is not None", "P1"),
    "S3j_coupure_jamais_levee": (CERTIF, "(code == 124 and instant is not None and", "(False and", "P3"),
    "S3k_seuls_les_reportes_demandes": (REPORTES, "faits_du_report(racine)[3].values()", "codes_des_reportes(racine).values()", "P8"),
    "S4_chemin_seul": (CERTIF, """{cle_de(l[0], l[2]): couverts[(l[0], tuple(l[2]))] for l in lancements
            if durees.get(cle_de(l[0], l[2]), 0) >= SEUIL_DU_REPORT and (l[0], tuple(l[2])) in couverts}""",
                       """{cle_de(l[0], l[2]): next(v for (c, _), v in couverts.items() if c == l[0]) for l in lancements
            if durees.get(cle_de(l[0], l[2]), 0) >= SEUIL_DU_REPORT and l[0] in {c for c, _ in couverts}}""", "P1"),
    "S5_famille_non_reconnue": (CERTIF, "                if arguments[i:i + n] == TRANCHE_D_UNE_FAMILLE:\n", "                if False:\n", "P1"),
    "S6_derniers_passages_de_tous": (CERTIF, "        derniers = sorted({p for p, _ in v})[-PASSAGES_RETENUS:]\n",
                                     "        derniers = sorted({p for w in par_cle.values() for p, _ in w})[-PASSAGES_RETENUS:]\n"
                                     "        if not any(p in derniers for p, _ in v):\n            continue\n", "P2"),
    "S7_option_ignoree": (CERTIF, '"mode": SEMAINE if OPTION_DE_SEMAINE in sys.argv else COMPLET}', '"mode": COMPLET}', "P3"),
    "S8_toujours_en_semaine": (CERTIF, '"mode": SEMAINE if OPTION_DE_SEMAINE in sys.argv else COMPLET}', '"mode": SEMAINE}', "P3"),
    "S9_report_non_verifie": (CERTIF, "        if justes is not None and justes != listes[0]:\n", "        if False:\n", "P3"),
    "S10_modes_meles_acceptes": (CERTIF, "    if not fautes and (mode == INCONNU or any(x != listes[0] for x in listes)):\n",
                                 "    if False:\n", "P3"),
    "S11_reports_non_dits": (CERTIF, "    if reportes:\n        notes.append(", "    if False:\n        notes.append(", "P3"),
    "S12_reunion_sans_ligne": (CERTIF, "        print(ligne_du_passage(mode, maintenant, code, len(hors_semaine), rouges_du_report, coupes))\n",
                               "", "P3"),
    "S13_rouge_du_report_non_compte": (CERTIF, "if r[2] not in (0, 124) and cle_de(r[0], r[1]) in hors_semaine)", "if False)", "P3"),
    "S13b_coupure_du_report_rouge": (CERTIF, "not (code == 124 and cle_de(c, ar) in coupures_dites)]", "True]", "P3"),
    "S13c_coupure_non_dite": (CERTIF, "    if coupees:\n", "    if False:\n", "P3"),
    "S13d_toute_coupure_admise": (CERTIF, "not (code == 124 and cle_de(c, ar) in coupures_dites)]", "code != 124]", "P3"),
    "S13e_reculs_non_nommes": (CERTIF, '            notes += ["ÉCARTÉ EN SEMAINE : " + m for m in ecartes]\n', "", "P3"),
    "S13f_nombre_des_reculs_tu": (CERTIF, '            notes.append(f"couverture non jugée en semaine : {len(ecartes)}', '            str(f"couverture non jugée en semaine : {len(ecartes)}', "P3"),
    "S13g_verdict_sans_ce_qu_il_ne_juge_pas": (CERTIF, "        if reportes:     # I4", "        if False:     # I4", "P3"),
    "S13h_franchissement_non_nomme": (CERTIF, "                  or (r[2] != 0 and r[3] >= SEUIL_DU_REPORT >", "                  or (False and r[3] >= SEUIL_DU_REPORT >", "P3"),
    "S14_semaine_sans_tranche": (CERTIF, "    if OPTION_DE_SEMAINE in argv and tranche is None:\n", "    if False:\n", "P3"),
    "S15_couverture_jugee_en_semaine": (CERTIF, "            if pires and not reportes:\n", "            if pires:\n", "P4"),
    "S16_ligne_supprimee_tue_en_semaine": (CERTIF, "        if otees:\n", "        if otees and not reportes:\n", "P4"),
    "S17_samedi_non_exige": (CERTIF, "    recents = [p for p in vus if p[\"quand\"] >= attendu and", "    recents = [p for p in vus if", "P5"),
    "S17b_mode_inconnu_accepte": (CERTIF, "            if l.group(1) in (COMPLET, INCONNU):\n", "            if l.group(1) == COMPLET:\n", "P5"),
    "S18_semaine_prise_pour_complet": (CERTIF, "            if l.group(1) in (COMPLET, INCONNU):\n", "            if True:\n", "P5"),
    "S19_rouges_non_bloquants": (CERTIF, "    if p[\"nommes\"]:\n        return False, True,", "    if p[\"nommes\"]:\n        return False, False,", "P5"),
    "S20_impossible_accepte": (CERTIF, "    if code not in (0, 1):\n", "    if False:\n", "P5"),
    "S21_le_plus_ancien": (CERTIF, "    p = recents[-1]\n", "    p = recents[0]\n", "P5"),
    "S22_radar_sans_maillon": (RADAR, "\n_maillon_du_passage_complet()\n", "\n", "P6"),
    "S23_radar_jamais_bloquant": (RADAR, "bon, texte, texte, critique=bloquant)", "bon, texte, texte)", "P6"),
    "S24_radar_muet_si_illisible": (RADAR, "        bon, bloquant = False, True\n", "        bon, bloquant = True, False\n", "P6"),
    "S30_radar_sans_maillon_22": (RADAR, "\n_maillon_des_reportes()\n", "\n", "P6"),
    "S31_maillon_22_muet_si_illisible": (RADAR, '        bon, texte = False, "CONTRÔLE IMPOSSIBLE (R-734) — épreuves reportées',
                                         '        bon, texte = True, "CONTRÔLE IMPOSSIBLE (R-734) — épreuves reportées', "P6"),
    "S32_rouge_propre_accepte": (REPORTES, "    if res.get(\"code_de_sortie\") != 0 and not", "    if False and not", "P8"),
    "S33_tolerance_oubliee": (REPORTES, " and not I.code_1_tolere(racine, entree, code, passage, res):", ":", "P8"),
    "S34_age_non_juge": (REPORTES, " if age > CV.AGE_MAX_D_UN_RESULTAT else None", " if False else None", "P8"),
    "S35_vert_d_une_autre_version": (REPORTES, '"HEAD").returncode == 0]', '"HEAD").returncode in (0, 1)]', "P8"),
    "S36_clone_superficiel_accepte": (REPORTES, '.stdout.strip() != "false":', '.stdout.strip() == "jamais":', "P8"),
    "S37_limite_non_dite": (REPORTES, '                       + " — " + LIMITE_DITE)', "                       )", "P8"),
    "S38_sans_instant_commun": (FAB, " --resultats-avant=$(date -u +%%s)", "", "P7"),
    "S25_reveil_sans_samedi": (FAB, '    - cron: "0 21 * * 1-6"\n', '    - cron: "0 21 * * 1-5"\n', "P7"),
    "S26_jour_sans_le_retard": (FAB, "date -u -d '21 hours ago' +%%u", "date -u -d '0 hours ago' +%%u", "P7"),
    "S27_mode_non_passe": (FAB, "/%(nombre)d ${{ needs.preparer.outputs.mode }}\n", "/%(nombre)d\n", "P7"),
    "S28_bouton_ignore": (FAB, ' || [ "$VOULU" = "oui" ]', "", "P7"),
    "S28b_oui_majuscule_refuse": (FAB, "            oui|Oui|OUI)", "            oui)", "P7"),
    "S28c_valeur_inconnue_acceptee": (FAB, "entree complet refusee : oui ou non\"; exit 1 ;;", "entree complet refusee : oui ou non\"; VOULU=non ;;", "P7"),
    "S28d_relance_en_semaine": (FAB, ' || [ "${GITHUB_RUN_ATTEMPT:-1}" != "1" ]', "", "P7"),
    "S29_dimanche": (FAB, "JOUR_DU_PASSAGE_COMPLET = 6 ", "JOUR_DU_PASSAGE_COMPLET = 7 ", "P7"),
}


def charger(chemin):
    """Charge un module depuis son fichier et le rend.

    ① RÔLE — Appeler les fonctions de la copie, sabotée ou non. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — `chemin`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Exécute le module. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    sp = importlib.util.spec_from_file_location("M_%d" % abs(hash(chemin)), chemin)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def ecrire(racine, chemin, texte):
    """Écrit un fichier sous une racine jetable, dossiers compris.

    ① RÔLE — Bâtir les dépôts d'essai. ② CONTEXTE D'APPEL — Tous les cas. ③ ENTRÉE — `racine`, `chemin`, `texte`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — makedirs, open. ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit un fichier. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    f = os.path.join(racine, chemin)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf-8") as s:
        s.write(texte)


def p1(C, faux):
    """P1 — la règle de sortie, sur une table et des durées écrites à la main.

    ① RÔLE — Dire exactement qui sort. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — `C` : le certificateur · `faux`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien ; complète `faux`. [rend: rien]
    ⑥ TRAITEMENT — dix-huit lancements, dont quatre seulement doivent sortir : au seuil, au-dessus, celui d'une famille,
      et celui qui fut coupé la nuit mais que son code propre a rendu vert depuis.
    ⑦ UNITÉ — Des secondes. ⑧ POURQUOI — Décision du 23-12-2026 : durée ET code. ⑨ CE QUI CLOCHE — — ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    S = ["{copie}", "--saboter"]
    table = {"epreuves_longues": {
        **{c: {"chemin": f"tests/{c}.py", "arguments": S} for c in ("seuil", "dessus", "dessous", "inconnue", "autre", "morceau",
                                                                         "deux", "muet")},
        "moitie": {"chemin": "tests/moitie.py", "arguments": S + ["--tranche", "{k}", "{n}"], "tranches": 2},
        "famille": {"chemin": "tests/famille.py", "arguments": S + ["--tranche", "{k}", "{n}"], "tranches": 3},
        "rang": {"chemin": "tests/rang.py", "arguments": ["{copie}", "--saboter-rang", "{k}", "{n}"], "tranches": 3},
        "attente": {"chemin": "tests/attente.py", "arguments": ["{copie}", "--loi"] + S[1:]}}}
    lancements = [[f"tests/{c}.py", ".", list(S)] for c in ("seuil", "dessus", "dessous", "inconnue", "famille", "rang",
                                                            "attente", "sanscode", "deux", "muet", "moitie")]
    lancements += [["tests/autre.py", ".", ["{copie}"]],
                   ["tests/morceau.py", ".", S + ["--morceau=1/3", "--seulement=S1"]]]
    durees = {C.cle_de(l[0], l[2]): 5000 for l in lancements if "inconnue" not in l[0]}
    durees["tests/seuil.py --saboter"], durees["tests/dessous.py --saboter"] = 2400, 2399
    # « deux » : Comblement, dont le code propre rend 2 ; « muet » : aucun résultat ; « moitie » : une tranche sur deux
    # « rouge1 » : vraie panne la dernière nuit ; « coupe_avant » et « coupe_apres » : coupées la nuit, code propre vert plus
    # vieux ou plus récent ; « coupe_rouge » : code propre rouge, plus récent ; « sans_nuit » : aucune nuit au journal (B1)
    for c in ("rouge1", "coupe_avant", "coupe_apres", "coupe_rouge", "sans_nuit"):
        table["epreuves_longues"][c] = {"chemin": f"tests/{c}.py", "arguments": S}
        lancements.append([f"tests/{c}.py", ".", list(S)])
        durees[f"tests/{c}.py --saboter"] = 4500
    nuits = {C.cle_de(l[0], l[2]): [0, 1000] for l in lancements if "sans_nuit" not in l[0]}
    nuits["tests/rouge1.py --saboter"] = [1, 1000]
    nuits.update({f"tests/coupe_{c}.py --saboter": [124, 1000] for c in ("avant", "apres", "rouge")})
    sorties = dict.fromkeys(("seuil", "dessus", "dessous", "inconnue", "autre", "morceau", "attente", "familleT0", "familleT1",
                             "moitieT0", "rouge1", "coupe_apres", "sans_nuit"), [0, 2000, True])
    sorties.update(deux=[2, 2000, False], muet=None, moitieT1=[2, 2000, False], familleT2=[1, 2000, False],
                   coupe_avant=[0, 999, True], coupe_rouge=[1, 2000, False])
    rendu = C.a_reporter_au_passage_complet(lancements, durees, table, sorties, nuits)
    voulu = {"tests/seuil.py --saboter": 2400, "tests/dessus.py --saboter": 5000, "tests/famille.py --saboter": 5000,
             "tests/coupe_apres.py --saboter": 4500}
    if rendu != voulu:
        faux.append(f"P1 reportés {sorted(rendu)}, attendu {sorted(voulu)}")


def p2(C, faux):
    """P2 — un lancement reporté garde sa durée connue, semaine après semaine (cas tiré d'un vrai journal, R-732).

    ① RÔLE — Prouver qu'il ne revient pas en semaine par oubli. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — `C`, `faux`.
    ④ CONDITIONS D'ENTRÉE — La vraie table du dépôt porte encore le code « VeriteJuge » de ce lancement.
    ⑤ SORTIE — Rien ; complète `faux`. [rend: rien]
    ⑥ TRAITEMENT — ① un journal de passage complet portant VRAIE_LIGNE, puis cinq passages de semaine sans elle · ② la durée
      relevée vaut 5 400 s et la VRAIE table du dépôt le reporte · ③ publier les durées, effacer les journaux : idem.
    ⑦ UNITÉ — Des secondes. ⑧ POURQUOI — PASSAGES_RETENUS vaut 3 : si l'on gardait les trois derniers passages et non les
      trois derniers QUI L'ONT JOUÉ, il serait inconnu dès le jeudi, donc rejoué. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit une racine jetable. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    d = tempfile.mkdtemp(prefix="passage_p2_")
    try:
        nom = os.path.join(C.JOURNAUX, "circuit_%d_1_certifier_tranche_1.log")
        ecrire(d, nom % 100, "===== étape certifier =====\n" + VRAIE_LIGNE)
        for i in range(101, 106):
            ecrire(d, nom % i, C.ligne_du_journal("tests/T.py", ["{copie}"], 0, 60) + "\n")
        table = json.load(open(os.path.join(DEPOT, C.LANCEMENT), encoding="utf-8"))
        lanc = [[VRAIE_CLE.split()[0], ".", ["{copie}", "--saboter"]], ["tests/T.py", ".", ["{copie}"]]]
        for quand in ("avec les journaux", "avec les durées publiées"):
            rendu = C.a_reporter_au_passage_complet(lanc, C.durees_relevees(d), table, {"VeriteJuge": [0, 2, True]},
                                                    {VRAIE_CLE: [124, 1]})
            if rendu != {VRAIE_CLE: 5400}:
                faux.append(f"P2 {quand} : reportés {rendu}, attendu {{{VRAIE_CLE!r}: 5400}}")
            if quand == "avec les journaux":
                C.publier_les_durees(d)
                shutil.rmtree(os.path.join(d, C.JOURNAUX))
    finally:
        shutil.rmtree(d, ignore_errors=True)


def p3(C, prog, faux):
    """P3 — les tranches et la réunion jouées pour de bon sur un petit dépôt, en semaine et au complet.

    ① RÔLE — Prouver que le reporté n'est ni joué, ni « disparu », ni tu, et que la réunion refuse un report sans droit.
    ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — `C` · `prog` : le dossier des programmes éprouvés · `faux`.
    ④ CONDITIONS D'ENTRÉE — coverage. ⑤ SORTIE — Rien ; complète `faux`. [rend: rien]
    ⑥ TRAITEMENT — trois épreuves Ta, Tb, Tc ; Tc a un code d'épreuve longue et 2 500 s au journal, Tb 2 500 s sans code ;
      référence écrite ; deux tranches et la réunion, dans chaque mode ; puis les partiels abîmés.
    ⑦ UNITÉ — — ⑧ POURQUOI — Voir la fiche en tête. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit un dépôt jetable, lance le
      certificateur. ⑪ TERMINAISON — Chaque lancement est borné à 300 s. [sort: non]
    """
    d = tempfile.mkdtemp(prefix="passage_p3_")
    try:
        for f in (CERTIF, FAB, LECTURE):
            ecrire(d, "programmes/" + f, open(os.path.join(prog, f), encoding="utf-8").read())
        ecrire(d, "programmes/P.py", PROGRAMME)
        ecrire(d, C.LANCEMENT, json.dumps({"epreuves": {}, "epreuves_longues": {
            "Tc": {"chemin": "tests/Tc.py", "arguments": ["{copie}"]}}}))
        for f in "abc":
            ecrire(d, f"tests/T{f}.py", EPREUVE.replace("{f}", f))
        os.makedirs(os.path.join(d, "gouvernance"))
        ecrire(d, os.path.join(C.JOURNAUX, "circuit_5_1_certifier_tranche_1.log"), ENTETE % "01-12-2026 02h00:00" + "".join(
            C.ligne_du_journal(f"tests/T{f}.py", ["{copie}"], 0, s) + "\n" for f, s in (("a", 9), ("b", 2500), ("c", 2500))))

        for a in (["init", "-q", "-b", "main"], ["add", "-A"], ["commit", "-q", "-m", "essai"]):
            git(d, *a)
        rendre(d, 50, "Tc", 0, 1, git(d, "rev-parse", "HEAD"))

        def lancer(*options, passage="777"):
            r = subprocess.run([sys.executable, "-B", os.path.join(d, "programmes", CERTIF), d] + list(options),
                               capture_output=True, text=True, timeout=300, env=dict(os.environ, GITHUB_RUN_ID=passage))
            rap = os.path.join(d, C.RAPPORT)
            return r.returncode, r.stdout, open(rap, encoding="utf-8").read() if os.path.isfile(rap) else ""

        c, o, _ = lancer("--ecrire-la-reference")
        if c:
            faux.append(f"P3 référence d'essai non écrite : {o[-200:]}")
            return
        if lancer("--tranche", "1/2", "--resultats-avant=hier")[0] != 2:
            faux.append("P3 « --resultats-avant=hier » accepté")
        if lancer("--en-semaine")[0] != 2 or lancer("--reunir", "2", "--en-semaine")[0] != 2:
            faux.append("P3 « --en-semaine » accepté sans « --tranche »")
        gardes = {}
        for mode, options, joues, ligne in (
                ("semaine", ["--en-semaine"], ["a", "b"], "PASSAGE DE SEMAINE — "), ("complet", [], ["a", "b", "c"], "PASSAGE COMPLET — ")):
            for i in (1, 2):
                c, o, _ = lancer("--tranche", f"{i}/2", *options)
                if c:
                    faux.append(f"P3 {mode} : tranche {i} rend {c} : {o[-200:]}")
            gardes[mode] = [json.load(open(os.path.join(d, C.PARTIELS, f"TRANCHE_{i}.json"), encoding="utf-8")) for i in (1, 2)]
            vus = sorted(l[0][7] for p in gardes[mode] for l in p["joues"])
            if vus != joues:
                faux.append(f"P3 {mode} : épreuves jouées {vus}, attendu {joues}")
            c, o, t = lancer("--reunir", "2")
            if c != 0 or "disparue" in t or "DÉRIVE" in t:
                faux.append(f"P3 {mode} : réunion code {c} : {o.strip()[-300:]}")
            if ("REPORTÉ(S)" in t and "tests/Tc.py" in t.split("REPORTÉ(S)")[1].split("\n")[0]) != (mode == "semaine"):
                faux.append(f"P3 {mode} : le certificat ne dit pas justement ce qui est reporté")
            verdict = next(l for l in t.splitlines() if l.startswith("**"))
            if ("NON JUGÉS ICI" in verdict and "1 épreuve(s) longue(s) et la couverture" in verdict
                    and "rien ne recule" not in verdict) != (mode == "semaine"):
                faux.append(f"P3 {mode} : le verdict ne dit pas ce qu'il ne juge pas : {verdict}")
            if ("couverture non jugée en semaine : 2 recul(s)" in t) != (mode == "semaine"):
                faux.append(f"P3 {mode} : le nombre des reculs écartés n'est pas dit : {[l for l in t.splitlines() if 'couverture' in l]}")
            if ("ÉCARTÉ EN SEMAINE : programmes/P.py" in t) != (mode == "semaine"):
                faux.append(f"P3 {mode} : le recul de couverture dû à Tc n'est pas nommé, ou l'est à tort")
            if not any(l.startswith(ligne) and "code 0 · 1 lancement(s)" in l for l in o.splitlines()):
                faux.append(f"P3 {mode} : ligne « {ligne}… » absente ou fausse : {o.strip()[-200:]}")

        def abimer(quoi, p1_, p2_, dit):
            for i, p in ((1, p1_), (2, p2_)):
                f = os.path.join(d, C.PARTIELS, f"TRANCHE_{i}.json")
                if p is None:
                    os.remove(f)
                else:
                    ecrire(d, os.path.join(C.PARTIELS, f"TRANCHE_{i}.json"), json.dumps(p))
            c, o, _ = lancer("--reunir", "2")
            if c != dit[0] or dit[1] not in o:
                faux.append(f"P3 {quoi} : code {c}, attendu {dit[0]} et « {dit[1]} » : {o.strip()[-250:]}")
        S, K = gardes["semaine"], gardes["complet"]
        abimer("complet, partiel manquant", K[0], None, (2, "PASSAGE COMPLET — "))
        abimer("modes mêlés", S[0], dict(S[1], mode="COMPLET"), (2, "PASSAGE DE MODE INCONNU — "))
        abimer("listes différentes", S[0], dict(S[1], a_reporter={}), (2, "la même liste de lancements reportés"))
        # Ta (9 s, sans code) retirée des joués et déclarée reportée : la règle ne le permet pas
        sans = [dict(p, joues=[l for l in p["joues"] if l[0] != "tests/Ta.py"],
                     a_reporter=dict(p["a_reporter"], **{"tests/Ta.py": 9000})) for p in S]
        abimer("report sans droit", sans[0], sans[1], (2, "sans remplir la règle"))
        rouge = [dict(p, resultats=[r[:3] + ([1] if r[0] == "tests/Tc.py" else [r[3]]) + r[4:] for r in p["resultats"]]) for p in K]
        abimer("complet, reporté rouge", rouge[0], rouge[1], (1, "dont 1 rouge(s) et 0 coupé(s)"))
        # Ta (9 s la veille) passe à 4 500 s et rougit au passage complet : elle est nommée (B1, « même trou le samedi »)
        lente = [dict(p, resultats=[r[:3] + ([124, 4500] if r[0] == "tests/Ta.py" else r[3:5]) + r[5:] for r in p["resultats"]]) for p in K]
        abimer("complet, Ta franchit le seuil", lente[0], lente[1], (1, "ROUGE À NOMMER : tests/Ta.py (code 124, 4500 s)"))
        abimer("semaine rouge", *[dict(p, resultats=[r[:3] + [1] + r[4:] for r in p["resultats"]]) for p in S],
               (1, "NON JUGÉS ICI, jugés le week-end : 1 épreuve(s)"))
        # l'essai du relecteur neuf du 23-12-2026 : passage 11, Tc se casse en dépassant son délai (124) ; passage 12 : elle
        # doit être rejouée. Puis son code propre rend un vert après cette nuit : elle peut sortir
        ecrire(d, os.path.join(C.JOURNAUX, "circuit_11_1_certifier_tranche_1.log"), ENTETE % f"{datetime.now(PARIS) - timedelta(hours=12):%d-%m-%Y %Hh%M:%S}"
               + C.ligne_du_journal("tests/Tc.py", ["{copie}"], 124, 4500) + "\n")
        for quand, voulu in (("avant tout vert", True), ("après un vert plus récent", False)):
            joues = set()
            for i in (1, 2):
                lancer("--tranche", f"{i}/2", "--en-semaine", passage="12")
                joues |= {l[0] for l in json.load(open(os.path.join(d, C.PARTIELS, f"TRANCHE_{i}.json"), encoding="utf-8"))["joues"]}
            if ("tests/Tc.py" in joues) != voulu:
                faux.append(f"P3 coupée au passage 11, passage 12 {quand} : jouées {sorted(joues)}")
            rendre(d, 51, "Tc", 0, 0.1, git(d, "rev-parse", "HEAD"))
        for qui, dit in (("tests/Tc.py", (0, "dont 0 rouge(s) et 1 coupé(s)")), ("tests/Tb.py", (1, "dont 0 rouge(s) et 0 coupé(s)"))):
            coupe = [dict(p, resultats=[r[:3] + ([124] if r[0] == qui else [r[3]]) + r[4:] for r in p["resultats"]]) for p in K]
            abimer(f"complet, {qui} coupée", coupe[0], coupe[1], dit)
            if qui == "tests/Tc.py" and "COUPÉ(S) sous la mesure" not in open(os.path.join(d, C.RAPPORT), encoding="utf-8").read():
                faux.append("P3 la coupure d'un reporté n'est pas dite au certificat")
    finally:
        shutil.rmtree(d, ignore_errors=True)


def p4(C, faux):
    """P4 — `comparer` en semaine : la couverture attend, ce qui se lit sur le disque se juge.

    ① RÔLE — Garder les deux moitiés de la règle. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — `C`, `faux`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien ; complète `faux`. [rend: rien]
    ⑥ TRAITEMENT — une référence où « x = 1 » est examinée et « y = 2 » ne l'est pas ; la version perd l'examen de la
      première et supprime la seconde ; une épreuve de la référence n'est plus dans la version.
    ⑦ UNITÉ — Des reculs. ⑧ POURQUOI — Une ligne supprimée sans épreuve ne dépend pas de ce qui est joué : la taire toute la
      semaine serait un trou. ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    vide = {"lignes_non_examinees": {}, "branches_non_examinees": {}, "fonctions_non_examinees": []}
    ref = {"epreuves": [["t.py", ".", []], ["u.py", ".", []]], "programmes": {"p.py": dict(vide, lignes_non_examinees={"y = 2": 1})}}
    tab = {"p.py": dict(vide, lignes_non_examinees={"x = 1": 1}, fonctions_non_examinees=["f"], instructions_non_examinees=1),
           "neuf.py": dict(vide, instructions_non_examinees=3)}
    src = {"p.py": {"x = 1": 1, "y = 2": 0}, "neuf.py": {}}
    for reportes, voulu in (((), 4), (("t.py",), 1)):
        mesure, disparues = C.comparer(tab, [["t.py", ".", []]], ref, src, reportes)
        if len(mesure) != voulu or not any("supprimée(s)" in m for m in mesure) or len(disparues) != 1:
            faux.append(f"P4 reportés {reportes} : {len(mesure)} recul(s) {mesure}, {disparues} ; attendu {voulu}, dont la "
                        "ligne supprimée, et u.py disparue")


def journal(C, d, passage, mode, quand, code, total, rouges, coupes=0, nommes=()):
    """Écrit le journal d'une tâche finale, avec sa ligne de passage, dans une racine jetable.

    ① RÔLE — Donner au radar ce que la réunion écrit. ② CONTEXTE D'APPEL — `p5`, `p6`. ③ ENTRÉE — `C`, `d`, le passage et
    les champs de `ligne_du_passage`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — composer,
    écrire. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit un fichier. ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    ecrire(d, os.path.join(C.JOURNAUX, f"circuit_{passage}_1_reunir.log"), "===== étape certifier =====\nVERSION\n"
           + C.ligne_du_passage(mode, quand, code, total, rouges, coupes) + "".join("\n" + C.ROUGE_A_NOMMER + n for n in nommes) + "\n===== fin =====\n")


LUNDI = datetime(2026, 12, 28, 22, 25, tzinfo=PARIS)      # le radar du lundi soir
DIMANCHE = datetime(2026, 12, 27, 3, 10, tzinfo=PARIS)    # la fin du passage complet de la veille


def p5(C, faux):
    """P5 — l'alerte : absent, vieux, impossible, rouge, non certifié, bon.

    ① RÔLE — Éprouver chaque réponse de `juger_le_passage_complet`. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — `C`, `faux`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien ; complète `faux`. [rend: rien]
    ⑥ TRAITEMENT — par cas, une racine neuve et ses journaux ; comparer (bon, bloquant) et un mot de la phrase.
    ⑦ UNITÉ — Des jours. ⑧ POURQUOI — Décision du 23-12-2026 : « pas eu lieu ou échoué ». ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit des racines jetables. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    ancien = DIMANCHE - timedelta(days=7)
    for nom, journaux, voulu in (
            ("aucun", [], (False, True, "aucun au journal")),
            ("semaine seulement", [(7, C.SEMAINE, DIMANCHE, 0, 5, 0)], (False, True, "aucun au journal")),
            ("bon", [(7, C.COMPLET, DIMANCHE, 0, 5, 0), (8, C.SEMAINE, LUNDI, 1, 5, 0)], (True, False, "certifiée")),
            ("complet lancé à la main le mercredi, samedi manqué", [(7, C.COMPLET, DIMANCHE - timedelta(days=4), 0, 5, 0)],
             (False, True, "aucun depuis le samedi 26-12-2026 à 21h UTC")),
            ("samedi manqué, relancé le lundi", [(7, C.COMPLET, LUNDI - timedelta(hours=3), 0, 5, 0)], (True, False, "certifiée")),
            ("samedi de mode inconnu", [(6, C.COMPLET, DIMANCHE - timedelta(days=2), 0, 5, 0), (7, C.INCONNU, DIMANCHE, 2, 0, 0)],
             (False, True, "MODE INCONNU")),
            ("mode inconnu le lundi soir, samedi bon", [(7, C.COMPLET, DIMANCHE, 0, 5, 0), (8, C.INCONNU, LUNDI, 2, 0, 0)],
             (True, False, "certifiée")),
            ("samedi manqué", [(7, C.COMPLET, ancien, 0, 5, 0)], (False, True, "MANQUANT")),
            ("impossible", [(6, C.COMPLET, ancien, 0, 5, 0), (7, C.COMPLET, DIMANCHE, 2, 0, 0)], (False, True, "IMPOSSIBLE")),
            ("reporté rouge", [(7, C.COMPLET, DIMANCHE, 1, 5, 1, 0, ("tests/Tc.py (code 1, 9 s)",))],
             (False, True, "rouge(s) : tests/Tc.py (code 1, 9 s)")),
            ("reportés coupés", [(7, C.COMPLET, DIMANCHE, 0, 5, 0, 3)], (True, False, "3 reporté(s) coupé(s)")),
            ("autres rouges", [(7, C.COMPLET, DIMANCHE, 1, 5, 0)], (False, False, "NON CERTIFIÉ")),
            ("le dernier l'emporte", [(7, C.COMPLET, DIMANCHE - timedelta(hours=2), 1, 5, 1, 0, ("t",)), (8, C.COMPLET, DIMANCHE, 0, 5, 0)],
             (True, False, "certifiée"))):
        d = tempfile.mkdtemp(prefix="passage_p5_")
        try:
            for j in journaux:
                journal(C, d, *j)
            bon, bloquant, texte = C.juger_le_passage_complet(d, LUNDI)
            if (bon, bloquant) != voulu[:2] or voulu[2] not in texte:
                faux.append(f"P5 {nom} : {(bon, bloquant, texte)}, attendu {voulu}")
        finally:
            shutil.rmtree(d, ignore_errors=True)


def p6(C, prog, faux):
    """P6 — le maillon 21 du radar, tiré du fichier et exécuté seul : il appelle la règle et range le constat.

    ① RÔLE — Prouver le branchement au radar. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — `C`, `prog`, `faux`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien ; complète `faux`. [rend: rien]
    ⑥ TRAITEMENT — le programme appelle la fonction une fois au premier niveau ; la fonction, exécutée avec un `check`
      témoin, sur une racine sans journal (alerte bloquante), avec un bon passage daté d'hier (vert), et avec un
      certificateur introuvable (contrôle impossible, bloquant).
    ⑦ UNITÉ — — ⑧ POURQUOI — Lancer le radar entier demande tout le dépôt. ⑨ CE QUI CLOCHE — `check` est un témoin.
    ⑩ EFFET — Écrit des racines jetables. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    arbre = ast.parse(open(os.path.join(prog, RADAR), encoding="utf-8").read())
    for nom, cas_du_maillon in (("_maillon_du_passage_complet", (
            ("sans passage", CERTIF, False, (False, True, "aucun au journal")),
            ("passage du jour", CERTIF, True, (True, False, "certifiée")),
            ("certificateur absent", "ABSENT.py", True, (False, True, "CONTRÔLE IMPOSSIBLE")))), ("_maillon_des_reportes", (
            ("racine sans git", REPORTES, False, (False, True, "CONTRÔLE IMPOSSIBLE")),))):
        jouer_un_maillon(C, prog, arbre, nom, cas_du_maillon, faux)


def jouer_un_maillon(C, prog, arbre, nom, cas_du_maillon, faux):
    """Exécute un maillon du radar tiré de l'arbre du fichier, sur chaque cas donné.

    ① RÔLE — Une rédaction pour les deux maillons (R-708). ② CONTEXTE D'APPEL — `p6`. ③ ENTRÉE — `arbre` : le radar lu ·
    `nom` : la fonction · `cas_du_maillon` : (cas, programme chargé, un bon passage au journal ?, constat voulu) · le reste
    comme `p6`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien ; complète `faux`. [rend: rien] ⑥ TRAITEMENT — voir `p6`.
    ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit des racines jetables. ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    fonction = [n for n in arbre.body if isinstance(n, ast.FunctionDef) and n.name == nom]
    appels = [n for n in arbre.body if isinstance(n, ast.Expr) and isinstance(n.value, ast.Call)
              and getattr(n.value.func, "id", "") == nom]
    if len(fonction) != 1 or len(appels) != 1:
        faux.append(f"P6 {nom} : le radar définit {len(fonction)} fois et appelle {len(appels)} fois le maillon, attendu 1 et 1")
        return
    for cas, chemin, bon_passage, voulu in cas_du_maillon:
        d, vus = tempfile.mkdtemp(prefix="passage_p6_"), []
        try:
            if bon_passage:
                journal(C, d, 7, C.COMPLET, datetime.now(PARIS), 0, 5, 0)
            monde = {"chemin_du_code": lambda n, c=chemin: os.path.join(prog, c), "PROJ": d, "datetime": datetime, "ZoneInfo": ZoneInfo,
                     "check": lambda m, cond, ok, ko, critique=False: vus.append((bool(cond), critique, ok if cond else ko))}
            exec(compile(ast.Module(body=fonction, type_ignores=[]), RADAR, "exec"), monde)
            monde[nom]()
            if len(vus) != 1 or vus[0][:2] != voulu[:2] or voulu[2] not in vus[0][2]:
                faux.append(f"P6 {cas} : constat {vus}, attendu {voulu}")
        finally:
            shutil.rmtree(d, ignore_errors=True)


def p7(prog, faux):
    """P7 — le circuit fabriqué : un départ le samedi, un mode décidé une fois, et passé à chaque tranche.

    ① RÔLE — Prouver que le passage complet partira, et au bon moment. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — `prog`, `faux`.
    ④ CONDITIONS D'ENTRÉE — bash, GNU date. ⑤ SORTIE — Rien ; complète `faux`. [rend: rien]
    ⑥ TRAITEMENT — lire le gabarit CERTIFICATION en YAML ; le réveil couvre le samedi à 21h UTC ; le pas « mode » est joué par
      bash, « date » étant remplacée par un programme qui part d'une heure choisie ; la tranche reçoit la sortie du job.
    ⑦ UNITÉ — Heures en temps universel. ⑧ POURQUOI — GitHub retarde un réveil de plusieurs heures : un départ du vendredi
      arrivé le samedi matin ne doit pas devenir complet. ⑨ CE QUI CLOCHE — GitHub n'est pas joué.
    ⑩ EFFET — Écrit un dossier jetable. ⑪ TERMINAISON — Chaque lancement est borné à 30 s. [sort: non]
    """
    y = yaml.safe_load(charger(os.path.join(prog, FAB)).CERTIFICATION)
    crons = [c["cron"] for c in y[True]["schedule"]]
    if crons != ["0 21 * * 1-6"]:
        faux.append(f"P7 réveils {crons}, attendu un seul, « 0 21 * * 1-6 » : du lundi au samedi à 21h UTC")
    prep, tranche = y["jobs"]["preparer"], y["jobs"]["certifier"]
    pas = next((p for p in prep["steps"] if p.get("id") == "mode"), {})
    run_t = next(p["run"] for p in tranche["steps"] if p.get("id") == "certifier")
    if prep["outputs"].get("mode") != "${{ steps.mode.outputs.mode }}" or not run_t.rstrip().endswith("${{ needs.preparer.outputs.mode }}"):
        faux.append(f"P7 le mode n'est pas passé du job « preparer » à la tranche : {run_t.strip().splitlines()[-1]!r}")
    if (pas.get("env") or {}).get("COMPLET") != "${{ inputs.complet }}" or "complet" not in y[True]["workflow_dispatch"]["inputs"]:
        faux.append("P7 l'entrée « complet » du bouton n'arrive pas au pas « mode »")
    if "nom_du_mode" not in tranche.get("name", "") or "inputs.complet" not in y["run-name"] or not y["run-name"].endswith(" places 1+18"):
        faux.append(f"P7 le mode n'est pas dans les titres, ou le relais n'y lit plus les places : {y['run-name']!r}, {tranche.get('name')!r}")
    d = tempfile.mkdtemp(prefix="passage_p7_")
    try:
        # le faux « date » : reçoit « -u -d "<n> hours ago" +%u » et part de $INSTANT au lieu de maintenant
        ecrire(d, "date", '#!/bin/bash\n[ "$#" = 4 ] || { echo 1700000000; exit 0; }\nn="${3% hours ago}"\nPATH="${PATH#*:}" exec date -u -d "@$(( INSTANT - n * 3600 ))" "$4"\n')
        os.chmod(os.path.join(d, "date"), 0o755)
        for quand, bouton, voulu in (("2026-12-24 21:00", "", "--en-semaine"), ("2026-12-25 21:05", "", "--en-semaine"),
                                     ("2026-12-26 04:30", "", "--en-semaine"), ("2026-12-26 20:59", "non", "--en-semaine"),
                                     ("2026-12-26 21:00", "", ""), ("2026-12-27 06:00", "", ""), ("2026-12-27 20:59", "", ""),
                                     ("2026-12-27 21:00", "", "--en-semaine"), ("2026-12-29 10:00", "oui", ""),
                                     ("2026-12-29 10:00", "Oui", ""), ("2026-12-29 10:00", "OUI", ""), ("2026-12-29 10:00", "Non", "--en-semaine"),
                                     ("2026-12-29 10:00", "yes", None), ("2026-12-28 09:00", "", "relance")):
            sortie = os.path.join(d, "sortie")
            open(sortie, "w").close()
            instant = int(datetime.strptime(quand, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo("UTC")).timestamp())
            r = subprocess.run(["bash", "-e", "-c", pas.get("run", "exit 9")], capture_output=True, text=True, timeout=30,
                               env=dict(os.environ, PATH=d + os.pathsep + os.environ["PATH"], INSTANT=str(instant),
                                        COMPLET=bouton, GITHUB_OUTPUT=sortie,
                                        GITHUB_RUN_ATTEMPT="2" if voulu == "relance" else "1"))
            voulu = "" if voulu == "relance" else voulu     # une relance entière, le lundi, reste complète (I3)
            lu = open(sortie, encoding="utf-8").read()
            if voulu is None:
                if r.returncode == 0 or lu:
                    faux.append(f"P7 bouton « {bouton} » accepté : code {r.returncode}, {lu!r}")
            elif r.returncode or lu != f"nom={'semaine' if voulu else 'complet'}\nmode={voulu} --resultats-avant=1700000000\n":
                faux.append(f"P7 le {quand} UTC, bouton « {bouton} » : code {r.returncode}, {lu!r}, attendu « mode={voulu} »")
    finally:
        shutil.rmtree(d, ignore_errors=True)


def git(depot, *arguments):
    """Lance git dans un dépôt d'essai et rend sa sortie, sans fin de ligne ; lève s'il échoue.

    ① RÔLE — Bâtir les dépôts de P3 et P8. ② CONTEXTE D'APPEL — `p3`, `p8`, `rendre`. ③ ENTRÉE — `depot`, `arguments`.
    ④ CONDITIONS D'ENTRÉE — git présent. ⑤ SORTIE — UNE valeur : le texte. [rend: 1] ⑥ TRAITEMENT — subprocess, identité posée.
    ⑦ UNITÉ — — ⑧ POURQUOI — Un montage faux doit tomber (R-734). ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit le dépôt d'essai.
    ⑪ TERMINAISON — Borné à 60 s. [sort: non]
    """
    return subprocess.run(["git", "-c", "user.name=essai", "-c", "user.email=essai@invalid", "-C", depot] + list(arguments),
                          capture_output=True, text=True, check=True, timeout=60).stdout.strip()


def rendre(depot, passage, code, sortie, jours, pointe, texte="", commit_dans=0):
    """Pose, dans un dépôt d'essai, la branche de résultat qu'un passage des épreuves longues aurait déposée.

    ① RÔLE — Imiter le circuit des épreuves longues. ② CONTEXTE D'APPEL — `p3`, `p8`.
    ③ ENTRÉE — `passage` · `code` · `sortie` : le code rendu, ou None pour une branche sans RESULTAT.json · `jours` : l'âge ·
    `pointe` : le commit joué · `texte` : SORTIE.txt · `commit_dans` : secondes ajoutées à la date du commit.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien]
    ⑥ TRAITEMENT — index à part, write-tree, commit-tree, référence refs/remotes/origin/epreuves-longues/<passage>/<code>.
    ⑦ UNITÉ — Jours, secondes. ⑧ POURQUOI — La forme lue par RESULTATS_DES_EPREUVES_LONGUES, relevée sur le passage réel
    51244619148 (champs pointe_jouee, fin, code_de_sortie). ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit dans le dépôt d'essai.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    fin = datetime.now(PARIS) - timedelta(days=jours)
    fichiers = {"SORTIE.txt": texte}
    if sortie is not None:
        fichiers["RESULTAT.json"] = json.dumps({"code_de_sortie": sortie, "pointe_jouee": pointe, "fin": f"{fin:%Y-%m-%d %H:%M:%S}"})
    date = f"{int(fin.timestamp()) + commit_dans} +0000"
    env = dict(os.environ, GIT_INDEX_FILE=os.path.join(depot, ".git", "index_essai"), GIT_AUTHOR_NAME="e", GIT_AUTHOR_EMAIL="e@invalid",
               GIT_COMMITTER_NAME="e", GIT_COMMITTER_EMAIL="e@invalid", GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)

    def g(*a, entree=None):
        return subprocess.run(["git", "-C", depot] + list(a), input=entree, capture_output=True, text=True, check=True, env=env,
                              timeout=60).stdout.strip()
    g("read-tree", "--empty")
    for nom, t in fichiers.items():
        g("update-index", "--add", "--cacheinfo", "100644," + g("hash-object", "-w", "--stdin", entree=t)
          + f",rapports/epreuves_longues/{passage}/{code}/{nom}")
    g("update-ref", f"refs/remotes/origin/epreuves-longues/{passage}/{code}", g("commit-tree", g("write-tree"), "-m", "resultat"))


def p8(C, prog, faux):
    """P8 — JUGER_LES_REPORTES et la lecture des résultats, sur un petit dépôt git.

    ① RÔLE — Prouver que chaque épreuve reportée exige un vert récent de son code propre, sur main. ② CONTEXTE D'APPEL — `tour`.
    ③ ENTRÉE — `C`, `prog`, `faux`. ④ CONDITIONS D'ENTRÉE — git. ⑤ SORTIE — Rien ; complète `faux`. [rend: rien]
    ⑥ TRAITEMENT — trois lancements longs : Tc (code simple), Td (famille de deux tranches), Te (code 1 admis si la sortie le
      dit) ; un résultat posé par cas ; le programme lancé à la main ; code et phrase comparés. Puis la lecture seule :
      l'instant commun, et une dernière branche sans RESULTAT.json (cas réel : NuitDecoupee, passage 51324924179).
    ⑦ UNITÉ — Des jours. ⑧ POURQUOI — Superviseur R-759 du 23-12-2026. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit un dépôt jetable. ⑪ TERMINAISON — Chaque lancement est borné à 120 s. [sort: non]
    """
    d = tempfile.mkdtemp(prefix="passage_p8_")
    try:
        longues = {"Tc": {"chemin": "tests/Tc.py", "arguments": ["{copie}"]},
                   "Td": {"chemin": "tests/Td.py", "arguments": ["{copie}", "--tranche", "{k}", "{n}"], "tranches": 2},
                   "Te": {"chemin": "tests/Te.py", "arguments": ["{copie}"], "code_1_tolere_si_la_sortie_porte": "^BILAN : 0 REFUSÉE$",
                          "code_1_tolere_ligne_jugee": "BILAN"}}
        ecrire(d, C.LANCEMENT, json.dumps({"epreuves": {}, "epreuves_longues": longues}))
        ecrire(d, "programmes/P.py", PROGRAMME)
        for f in "cde":
            ecrire(d, f"tests/T{f}.py", "X = 1\n")
        ecrire(d, os.path.join(C.JOURNAUX, "circuit_5_1_certifier_tranche_1.log"),
               ENTETE % "01-12-2026 02h00:00" + "".join(C.ligne_du_journal(f"tests/T{f}.py", ["{copie}"], 0, 3000) + "\n" for f in "cde"))
        git(d, "init", "-q", "-b", "main")
        git(d, "add", "-A")
        git(d, "commit", "-q", "-m", "un")
        pointe = git(d, "rev-parse", "HEAD")
        ailleurs = git(d, "commit-tree", git(d, "write-tree"), "-p", pointe, "-m", "version en attente jamais installee")
        git(d, "commit", "-q", "--allow-empty", "-m", "deux")

        def juger(cas, voulu, contient, absent="\0"):
            r = subprocess.run([sys.executable, "-B", os.path.join(prog, REPORTES), d], capture_output=True, text=True, timeout=120)
            if r.returncode != voulu or contient not in r.stdout or absent in r.stdout or (voulu < 2 and "8 jours ; l'inst" not in r.stdout):
                faux.append(f"P8 {cas} : code {r.returncode}, attendu {voulu} et « {contient} » : {(r.stdout + r.stderr).strip()[-300:]}")

        def poser(*defauts):
            """Remet les quatre résultats verts d'il y a un jour, puis pose les défauts du cas, au passage suivant."""
            for ref in git(d, "for-each-ref", "--format=%(refname)", "refs/remotes/origin").split():
                git(d, "update-ref", "-d", ref)
            for code in ("Tc", "TdT0", "TdT1", "Te"):
                rendre(d, 60, code, 0, 2, pointe)
            for code, sortie, jours, p, texte in defauts:
                rendre(d, 61, code, sortie, jours, p, texte)
        poser()
        juger("tout est vert", 0, "3 épreuve(s) reportée(s)")
        poser(("Tc", 1, 1, pointe, "BILAN : 0 REFUSÉE\n"))
        juger("rouge, sans tolérance déclarée", 1, "— 1 : Tc (code 1")
        poser(("TdT1", 124, 1, pointe, ""))
        juger("une tranche rouge", 1, "TdT1 (code 124", "TdT0")
        poser(("Te", 1, 1, pointe, "BILAN : 0 REFUSÉE\n"))
        juger("code 1 admis comme à l'installation", 0, "3 épreuve(s)")
        poser(("Te", 1, 1, pointe, "BILAN : 2 REFUSÉE\n"))
        juger("code 1 non admis", 1, "Te (code 1")
        poser()
        rendre(d, 60, "Tc", 0, 9, pointe)
        juger("neuf jours", 1, "Tc (vieux de 9 jours)")
        rendre(d, 60, "Tc", 0, 1, ailleurs)
        juger("vert d'une version jamais installée", 1, "Tc (aucun résultat sur main)")
        poser(("Tc", 2, 1, pointe, ""))
        juger("code 2 : l'épreuve revient en semaine", 0, "2 épreuve(s) reportée(s)")
        poser(("Tc", None, 1, pointe, ""))
        juger("dernier résultat illisible : elle revient en semaine", 0, "2 épreuve(s) reportée(s)")
        poser()
        rendre(d, 62, "Tc", 2, 0, pointe, commit_dans=-60)
        maintenant = int(datetime.now().timestamp())
        table = json.load(open(os.path.join(d, C.LANCEMENT), encoding="utf-8"))
        lus = [C.derniers_resultats_propres(d, ["Tc", "Rien"], maintenant - recul, table) for recul in (0, 3600)]
        if [(x["Tc"][0], x["Rien"]) for x in lus] != [(2, None), (0, None)]:
            faux.append(f"P8 résultat arrivé après l'instant commun : {lus}")
        # la demande du dimanche porte aussi l'épreuve que son état retient en semaine : sinon elle n'en sortirait jamais
        r = subprocess.run([sys.executable, "-B", "-c", "import sys; sys.path.insert(0, sys.argv[1]); import JUGER_LES_REPORTES as J; "
                            "print(J.codes_a_rejouer(sys.argv[2]))", prog, d], capture_output=True, text=True, timeout=120)
        if r.stdout.strip() != "['Tc', 'TdT0', 'TdT1', 'Te']":
            faux.append(f"P8 codes du dimanche : {(r.stdout + r.stderr).strip()[-200:]}")
        # la tolérance du code 1 vaut aussi pour sortir de la semaine après une coupure
        rendre(d, 63, "Te", 1, 0, pointe, "BILAN : 0 REFUSÉE\n", commit_dans=-60)
        vert = C.derniers_resultats_propres(d, ["Te"], maintenant, table)["Te"]
        if vert[0] != 1 or vert[2] is not True:
            faux.append(f"P8 code 1 admis non tenu pour vert : {vert}")
        open(os.path.join(d, ".git", "shallow"), "w").write(git(d, "rev-parse", "HEAD") + "\n")
        juger("clone superficiel", 2, "IMPOSSIBLE")
    finally:
        shutil.rmtree(d, ignore_errors=True)


def tour(prog, cas=""):
    """Joue les cas P1 à P8, ou un seul, sur un dossier de programmes, et rend les fautes.

    ① RÔLE — Un tour d'épreuves. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `prog` : le dossier · `cas` : « P3 », ou vide pour
    tous. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste des fautes. [rend: 1] ⑥ TRAITEMENT — appeler chaque
    cas ; une exception est une faute. ⑦ UNITÉ — — ⑧ POURQUOI — Un sabotage ne joue que le cas qu'il vise : P3 lance neuf
    fois le certificateur. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Ceux des cas. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    faux, C = [], charger(os.path.join(prog, CERTIF))
    for nom, f in (("P1", lambda: p1(C, faux)), ("P2", lambda: p2(C, faux)), ("P3", lambda: p3(C, prog, faux)),
                   ("P4", lambda: p4(C, faux)), ("P5", lambda: p5(C, faux)), ("P6", lambda: p6(C, prog, faux)),
                   ("P7", lambda: p7(prog, faux)), ("P8", lambda: p8(C, prog, faux))):
        if cas in ("", nom):
            try:
                f()
            except Exception as e:   # noqa: BLE001 — un cas qui tombe est un cas faux, nommé
                faux.append(f"{nom} tombé : {type(e).__name__} : {e}")
    return faux


def main():
    """Joue tout tel quel (Z0), puis, avec --saboter, chaque sabotage sur le cas qu'il vise.

    ① RÔLE — Le programme entier. ② CONTEXTE D'APPEL — La ligne de commande. ③ ENTRÉE — Voir la fiche en tête.
    ④ CONDITIONS D'ENTRÉE — Voir la fiche en tête. ⑤ SORTIE — Le code de sortie (0, 1, 2). [rend: 1]
    ⑥ TRAITEMENT — copier les programmes dans un dossier jetable ; appliquer le sabotage (son texte y est une fois) ; tour.
    ⑦ UNITÉ — — ⑧ POURQUOI — Une épreuve qui reste verte quand on retire ce qu'elle teste n'est pas une preuve (R-731).
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit des dossiers jetables. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    code = 0
    for nom in ["Z0"] + (list(SABOTAGES) if "--saboter" in sys.argv else []):
        d = tempfile.mkdtemp(prefix="passage_copie_")
        try:
            prog = os.path.join(d, "programmes")
            shutil.copytree(os.path.join(DEPOT, "programmes"), prog, ignore=shutil.ignore_patterns("__pycache__"))
            fichier, avant, apres, cas = SABOTAGES.get(nom, ("", "", "", ""))
            if fichier:
                texte = open(os.path.join(prog, fichier), encoding="utf-8").read()
                if texte.count(avant) != 1:
                    print(f"{nom} NE S'APPLIQUE PLUS : texte trouvé {texte.count(avant)} fois dans {fichier}")
                    code = 2
                    continue
                open(os.path.join(prog, fichier), "w", encoding="utf-8").write(texte.replace(avant, apres))
            faux = tour(prog, cas)
            if nom == "Z0":
                print("Z0 " + ("vert : P1 à P8" if not faux else "ROUGE : " + " | ".join(faux)))
                code = max(code, 1 if faux else 0)
            else:
                mord = any(f.startswith(cas) for f in faux)
                print(f"{nom} " + ("mord : " + faux[0][:170] if mord else "NE MORD PAS"))
                code = max(code, 0 if mord else 1)
        finally:
            shutil.rmtree(d, ignore_errors=True)
    return code


if __name__ == "__main__":
    sys.exit(main())
