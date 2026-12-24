#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Épreuves du test « en supposant le pire » (A-1382 ③, défini par A-1388), avec sabotages. Simulation uniquement.

① RÔLE — Prouver, sur de VRAIES barres du témoin des 20 ans (Alstom, ALO), que `JUGE_DES_STRATEGIES.jouer_en_supposant_le_pire`
  ① vend au stop une position détenue quand le cours disparaît, dès la première séance manquante, y compris une
  position encore ouverte à la fin des données, au stop rendu par `MODULE_POSITIONS.vendre` et chiffré par
  `chiffrer_la_vente` (glissement, gain glissement payé et dividende remis à jour, R-708) ; ② compte un achat prévu un
  jour sans cours pour min(gain net, 0) : gagnante retirée, perdante gardée avec sa perte ; ③ n'invente aucun cours
  et n'améliore jamais une opération NI LE TOTAL (P8 : total du pire ≤ total réel, sur de vraies barres et sur des
  cas fabriqués ; P9 : le cas ALO du superviseur R-759 du 11-12-2026) ; que `regle_du_pire` lit la règle dans SEUILS
  et refuse une valeur non admise ; que `ligne_du_pire` dit quand le verdict change ; et que chaque geste mord quand
  on le retire.
② CONTEXTE D'APPEL — `python3 -I -B tests/EPREUVES_DU_TEST_DU_PIRE_Ven_11-12-2026.py <racine> [--saboter]`.
③ ENTRÉE — `<racine>` : un dépôt (clone) avec programmes/, donnees/, temoins/.
④ CONDITIONS D'ENTRÉE — Le témoin en vigueur (dernier de CONTRATS.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES)
  porte ALO, avec ses trous du 2016-01-20 au 2016-01-22 (non versés exprès, R-116 ⑤) et sa dernière barre le
  2023-03-03 (mesuré le 10-12-2026 : B4 de l'enquête).
⑤ SORTIE — Code 0 si Z0 est vert et chaque sabotage fait rougir au moins un cas ; 1 sinon ; 2 si l'épreuve n'a pas
  pu tourner (R-734). [rend: rien]
⑥ TRAITEMENT — copier programmes/, relier donnees/ et temoins/ ; appliquer un sabotage (texte présent UNE fois) ;
  jouer P1 à P9 dans un processus neuf ; relever ce que chaque sabotage mord.
⑦ UNITÉ — Euros (100 000 € par opération), séances.
⑧ POURQUOI — R-731 et R-732 (vraies lignes) ; A-1388 (Jean-Luc, 10-12-2026 à 23h26, « 1 mais documente en auto
  portant ») : sabotages demandés — « pire » qui améliore le résultat, position gardée après un cours manquant. Son
  CRITÈRE, « le pire ne peut que dégrader le résultat, jamais l'améliorer, sans inventer de cours », se vérifie sur le
  TOTAL (P8) depuis le défaut chiffré par le superviseur R-759 du 11-12-2026 : sur de vraies barres d'ALO, un achat
  perdant de −2 500 € signalé le 2016-01-19 (séance d'achat sans cours) était RETIRÉ, et un total réel de −2 200 €
  devenait +300 €, « LE VERDICT CHANGE : perdante → gagnante » (P9). Sabotage X7 : retirer le min fait rougir P8 et P9.
⑨ CE QUI CLOCHE — REGARD UNIQUE : aucune stratégie n'est jouée sur 2000-2023 ; les opérations sont FABRIQUÉES sur de
  vraies barres (prix d'entrée = vraie ouverture), jamais produites par un signal. Le branchement dans `main` (la
  ligne du verdict) n'est éprouvé que par lecture du code (une fiche « composition du jour » jouée de bout en bout
  consommerait le regard unique).
⑩ EFFET — Écrit puis efface un dossier temporaire. ⑪ TERMINAISON — sys.exit ; chaque fils a 600 s.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

JUGE = os.path.join("programmes", "JUGE_DES_STRATEGIES.py")
SABOTAGES = {
    "X1": (JUGE, "        if gain_juge_de(c) < gain_juge_de(o):", "        if True:",
           "le pire peut AMÉLIORER une opération (le stop remplace un réel plus mauvais)"),
    "X2": (JUGE, "            if d not in d_v:\n                manque = d", "            if False:\n                manque = d",
           "une position est GARDÉE après un cours manquant"),
    "X3": (JUGE, "        if k < len(cal) and cal[k] not in d_v:\n            # ②",
           "        if False:\n            # ②", "un achat est permis un jour sans cours"),
    "X4": (JUGE, "    if v not in _C.PIRE_COURS_MANQUANT_ADMIS:\n", "    if False:\n",
           "la règle lue dans SEUILS n'est plus contrôlée"),
    "X5": (JUGE, "        if manque is None and not str(o[\"motif\"]).startswith((\"SL\", \"TP\")) and dates.get(o[\"valeur\"]) \\\n",
           "        if False and dates.get(o[\"valeur\"]) \\\n",
           "une position ouverte quand la série s'arrête n'est plus vendue au stop"),
    # 11-12-2026, PB-1 de Cowork : le test ne regarde plus que le motif FIN_DES_DONNEES (l'état d'avant) → P5b rougit
    "X11": (JUGE, "        if manque is None and not str(o[\"motif\"]).startswith((\"SL\", \"TP\")) and dates.get(o[\"valeur\"]) \\\n",
            "        if manque is None and o[\"motif\"] == MOTIF_FIN_DES_DONNEES and dates.get(o[\"valeur\"]) \\\n",
            "seul le motif FIN_DES_DONNEES est cherché après la dernière barre (fiche à horizon chiffré oubliée)"),
    # 11-12-2026 : la question « encore détenue ? » ne passe plus par `vendre` → P5c (vendue à l'échéance) rougit
    # 11-12-2026, PB-3 de Cowork : « NON FAIT » ne compte plus en échec → P10 rougit ; l'exception sort de la fonction
    # (le `try` retiré) → P11 rougit
    "X13": (JUGE, "        return \"    TEST EN SUPPOSANT LE PIRE (A-1388) : NON FAIT — \" + motif, True",
            "        return \"    TEST EN SUPPOSANT LE PIRE (A-1388) : NON FAIT — \" + motif, False",
            "un test du pire NON FAIT laisse le juge en code 0"),
    "X14": (JUGE, "    except Exception as e:   # noqa: BLE001 — R-734 : dit, compté en échec, les autres fiches continuent",
            "    except ZeroDivisionError as e:   # SABOTAGE",
            "une exception du test du pire arrête toutes les fiches"),
    # 11-12-2026, A-1394 : l'examen final n'appelle plus le test du pire → P12 rougit
    "X15": (os.path.join("programmes", "JUGER_UNE_FICHE.py"),
            "    if JS.est_la_composition_du_jour(fiche.get(\"univers\", \"\")) and ops:\n        ligne_p, echec_p",
            "    if False:\n        ligne_p, echec_p",
            "l'examen final ne joue pas le test du pire"),
    # 11-12-2026, superviseur R-759 sur PB-3 : l'ajout à la liste des fiches en échec retiré → P13 rougit
    "X16": (JUGE, "    if echec and fiche[\"id\"] not in en_echec:   # PB-3", "    if False:   # PB-3",
            "un test du pire qui n'a pas tourné ne compte plus la fiche en échec"),
    # 11-12-2026, superviseur R-759 sur A-1394 (BLOQUANT) : chacun des trois défauts a son sabotage
    "X17": (os.path.join("programmes", "AFFICHER_LE_VERDICT.py"),
            "               \"lignes_de_la_composition\": list(rendu.get(\"lignes_de_la_composition\") or []),",
            "               \"lignes_de_la_composition\": [],",
            "la ligne du pire et celle de la garde M absentes du verdict inscrit"),
    "X18": (os.path.join("programmes", "JUGER_UNE_FICHE.py"),
            "MOTIF_PIRE_NON_FAIT = \"MESURE MANQUANTE pire (test en supposant le pire non fait, A-1394, A-1388, R-734)\"",
            "MOTIF_PIRE_NON_FAIT = \"TEST EN SUPPOSANT LE PIRE NON FAIT (A-1394, A-1388, R-734)\"",
            "le motif d'un pire non fait hors du contrat MOTIFS_DE_NON_TRANCHEE"),
    "X19": (os.path.join("programmes", "JUGER_UNE_FICHE.py"),
            "    if JS.est_la_composition_du_jour(fiche.get(\"univers\", \"\")) and regle_lue[0] is None:",
            "    if False:", "une règle du pire illisible découverte après le regard"),
    # 11-12-2026, A-1396 (Jean-Luc, 13h10) corrigé par A-1400 (16h30) : une série coupée le dernier jour d'un passage
    # dans l'indice (sur le témoin des 20 ans : 4 absorptions) est vendue au dernier vrai cours
    "X20": (JUGE, "                if absorptions_au_dernier_cours and absorption_ou_sortie_le_dernier_jour(", "                if False and absorption_ou_sortie_le_dernier_jour(",
            "une absorption (série coupée le dernier jour d'un passage) traitée au stop"),
    "X21": (JUGE, "    return any(s is not None and str(s) == str(date) for _e, s in", "    return True or any(s is not None and str(s) == str(date) for _e, s in",
            "une vraie disparition (série coupée un autre jour que le dernier d'un passage) traitée au dernier cours"),
    "X22": (JUGE, "                    absorptions.append(o)\n                    out.append(o)",
            "                    absorptions.append(o)\n                    out.append(dict(o, net=o[\"net\"] - 1.0))",
            "le prix du dernier cours recalculé (le gain de la sortie n'est plus le gain réel)"),
    "X23": (JUGE, "                          len(det_p[\"absorptions_ou_sorties_le_dernier_jour\"]),", "                          len(det_p[\"absorptions_ou_sorties_le_dernier_jour\"]) + 1,",
            "le compte N des absorptions faux"),
    # superviseur R-759 du 11-12-2026 vers 16h25 : ses deux sabotages de la ligne qui NE MORDAIENT PAS (A-1400) ;
    # P18 vérifie désormais la ligne exacte, P18b le cas « inchange » ; M3 éprouve P18b
    "M1": (JUGE, "                      \"sinon, A-1388)\").format(b, a) % (",
           "                      \"sinon, A-1388)\").format(a, b) % (",
           "les deux totaux de la ligne A-1396 inversés"),
    "M2": (JUGE, "                          \"inchange\" if (a > 0) == (b > 0) else \"CHANGE\")",
           "                          \"inchange\" if True else \"CHANGE\")",
           "la ligne A-1396 dit toujours « verdict inchange »"),
    "M3": (JUGE, "                          \"inchange\" if (a > 0) == (b > 0) else \"CHANGE\")",
           "                          \"inchange\" if False else \"CHANGE\")",
           "la ligne A-1396 dit toujours « verdict CHANGE »"),
    # superviseur R-759 du 11-12-2026 sur ba5b6a4e3 : ses trois sabotages, et celui de la décision du Chat de 13h55
    "S1sup": (os.path.join("programmes", "JUGER_UNE_FICHE.py"),
              "    r[\"lignes_de_la_composition\"] = [x for x in (jeu.get(\"ligne_m\", \"\"), jeu.get(\"ligne_du_pire\", \"\")) if x]",
              "    r[\"lignes_de_la_composition\"] = []", "_rendre ne porte plus les lignes"),
    "S2sup": (os.path.join("programmes", "JUGER_UNE_FICHE.py"),
              "    if jeu.get(\"echec_du_pire\") and r.get(\"verdict\") == C.MOTS_DU_VERDICT[0]:",
              "    if False:", "_rendre ignore un pire non fait"),
    "S3sup": (os.path.join("programmes", "JUGER_UNE_FICHE.py"),
              "    _refus_p = refus_du_pire_avant_le_regard(fiche, _regle_du_pire)",
              "    _refus_p = \"\"", "_preparer_le_jeu n'appelle plus le refus du pire"),
    "X24": (os.path.join("programmes", "JUGER_UNE_FICHE.py"),
            "    if jeu.get(\"echec_du_pire\") and r.get(\"verdict\") == C.MOTS_DU_VERDICT[0]:",
            "    if jeu.get(\"echec_du_pire\"):", "une RÉFUTÉE devient NON TRANCHÉE quand le pire n'a pas tourné"),
    "X12": (JUGE, "    return v is None\n", "    return True\n",
            "une position vendue à son échéance le jour de la dernière barre est dite encore détenue"),
    "X6": (JUGE, "                \"VERDICT INCHANGE (%s)\" % va if va == vb", "                \"VERDICT INCHANGE (%s)\" % va if True",
           "un verdict qui change n'est plus signalé"),
    # 11-12-2026, superviseur R-759 : le défaut bloquant et ce qui l'accompagne
    "X7": (JUGE, "            if gain_juge_de(o) < 0:\n                perdantes.append(o)",
           "            if False:\n                perdantes.append(o)",
           "le min est retiré : un achat impossible PERDANT est retiré, le total s'améliore"),
    # X8 recalé à la fusion finale (11-12-2026) : le retour « non fait » de P-2 s'intercale avant le retour final
    "X8": (JUGE, "        else:\n            out.append(o)\n    if sans_stop_detenues:",
           "        else:\n            au_stop.append(o)\n            out.append(o)\n    if sans_stop_detenues:",
           "le compte « ramenée(s) au stop » compte une opération non changée"),
    "X9": (JUGE, "\"px\": v0[\"stop\"], \"motif\": \"SL\"", "\"px\": v0[\"pe\"] * (1.0 - sl), \"motif\": \"SL\"",
           "le prix du stop est recalculé à côté de `vendre` (sans l'arrondi n°311), R-708"),
    "X10": (JUGE, "            c.update(motif=MOTIF_DU_PIRE,", "            c.update(glissement=o.get(\"glissement\", 0.0), "
            "net_glissement_paye=o.get(\"net_glissement_paye\", c[\"net\"]), motif=MOTIF_DU_PIRE,",
            "le glissement et le gain glissement payé de l'opération réelle restent (champs faux)"),
    # FUSION FINALE (11-12-2026), relu préparatoire 4 de Cowork : P-1, P-2, T-2 (= P-4), T-3
    "Y1": (JUGE, "    return float(sum(gain_juge_de(o) for o in ops))", "    return float(sum(o[\"net\"] for o in ops))",
           "P-1 : le pire juge sur le `net` et non sur le gain jugé de la porte (CLE_DU_GAIN_JUGE)"),
    "Y2": (JUGE, "        if sans_stop:                               # P-2", "        if False:                               # P-2",
           "P-2 : une position sans stop détenue quand le cours disparaît n'est plus « non faite »"),
    "Y3": (JUGE, "    sans_stop = not isinstance(sl, float)\n",
           "    sans_stop = not isinstance(sl, float)\n    if sans_stop:\n        return None, {\"retirees\": [], "
           "\"perdantes_gardees\": [], \"au_stop\": [], \"absorptions_ou_sorties_le_dernier_jour\": [], \"motif\": \"NON DEFINI\"}\n",
           "P-2 : la règle ② (jour sans cours, pas d'achat) est sautée pour une fiche sans stop (l'état d'avant)"),
    "Y4": (JUGE, "            return ligne, True                     # P-2", "            return ligne, False                    # P-2",
           "P-2 : le test « non fait » d'une fiche sans stop n'est plus compté en échec"),
    "Y5": (JUGE, "    fin_recue = max((str(s_[-1][\"date\"]) for s_ in cours.values() if s_), default=\"\")",
           "    fin_recue = \"9999\"", "T-2 : le calendrier n'est plus coupé à la dernière barre reçue (fin_recue = 9999)"),
    "Y6": (JUGE, "    cal = sorted(d for d in (lecture or {}).get(\"seances\") or () if d <= fin_recue)",
           "    cal = sorted(d for d in (lecture or {}).get(\"seances\") or ())",
           "T-2 : le filtre d <= fin_recue est retiré"),
    "Y7": (JUGE, "    if est_la_composition_du_jour(fiche[\"univers\"]) and ops:   # A-1388",
           "    if False:   # A-1388", "T-3 : le test du pire n'est plus joué pour une composition du jour (if False)"),
    "Y8": (JUGE, "        _ligne_signal += ligne_du_pire_pour_main(base, f, ops, _cours_joues, lecture, mod_pos, en_echec)",
           "        pass", "T-3 : l'appel du test du pire est retiré de `main`"),
    # RELU PRÉPARATOIRE 5 DE COWORK (12-12-2026) : P5-3/T5-3, ses quatre sabotages qui ne mordaient pas (Y9 à Y12)
    "Y9": (JUGE, "    if est_la_composition_du_jour(fiche[\"univers\"]) and ops:   # A-1388",
           "    if est_la_composition_du_jour(fiche[\"univers\"]) and ops and False:   # A-1388",
           "P5-3 : « … and False » ajouté à la condition"),
    "Y10": (JUGE, "    if est_la_composition_du_jour(fiche[\"univers\"]) and ops:   # A-1388",
            "    if not est_la_composition_du_jour(fiche[\"univers\"]) and ops:   # A-1388",
            "P5-3 : la condition inversée (not est_la_composition_du_jour)"),
    "Y11": (JUGE, "        _ligne_signal += ligne_du_pire_pour_main(base, f, ops, _cours_joues, lecture, mod_pos, en_echec)",
            "        ligne_du_pire_pour_main(base, f, ops, _cours_joues, lecture, mod_pos, en_echec)",
            "P5-3 : l'appel gardé dans `main`, son résultat jeté"),
    "Y12": (JUGE, "        _ligne_signal += ligne_du_pire_pour_main(base, f, ops, _cours_joues, lecture, mod_pos, en_echec)",
            "        _ligne_signal += ligne_du_pire_pour_main(base, f, ops, _cours_joues, lecture, mod_pos, [])",
            "P5-3 : `en_echec` remplacé par [] dans `main`"),
    # P5-1 : Z1 et Z2 de Cowork (reconstitués sur leur description : le choix redevient le `net`), et l'invariant
    "Z1": (JUGE, "            if gain_juge_de(o) < 0:\n                perdantes.append(o)",
           "            if o[\"net\"] < 0:\n                perdantes.append(o)",
           "P5-1 : la règle ② choisit sur le `net` (cas ALO de Cowork : −50 € → +150 €)"),
    "Z2": (JUGE, "        if gain_juge_de(c) < gain_juge_de(o):", "        if c[\"net\"] < o[\"net\"]:",
           "P5-1 : le remplacement au stop choisit sur le `net`"),
    "INV": (JUGE, "    if tb > ta + 1e-6:\n", "    if False:\n",
            "P5-1 : invariant retiré (un pire qui améliore est accepté)"),
    "INVA": (JUGE, "    refus = refus_de_l_invariant_du_pire(ops, out)\n", "    refus = \"\"\n",
             "P5-1 : l'invariant n'est plus appelé par le test du pire"),
    "NAN": (JUGE, "    if not (math.isfinite(ta) and math.isfinite(tb)):\n", "    if False:\n",
            "P5-4 : NaN accepté (un total illisible passe pour un test fait)"),
    "NANB": (JUGE, "    except ValueError:\n        return float(\"nan\")\n", "    except ValueError:\n        return float(o[_MJ.CLE_DU_GAIN_JUGE])\n",
             "P5-4 : un gain illisible (True) est lu comme un nombre (+1 €)"),
    # 12-12-2026, Q6-1 du relu préparatoire 6 de Cowork : la garde « gains jugés finis » retirée → P26 rougit
    "QSTOPNAN1": (JUGE, "        if not (math.isfinite(g_stop) and math.isfinite(g_reel)):   # Q6-1\n",
                  "        if False:   # Q6-1\n",
                  "Q6-1 : un gain jugé NaN de la vente au stop garde l'opération réelle sans le dire"),
}
NB_CAS = 30


def cas(d):
    """① Joue P1-P7. ② `main` (fils). ③ `d` : racine de travail. ④ — ⑤ Rien ; imprime VERT|ROUGE. [rend: rien]
    ⑥ lire le témoin par le lecteur ; fabriquer des opérations sur de vraies barres ; appeler les fonctions.
    ⑦ Euros. ⑧ R-732. ⑨ — ⑩ Lit. ⑪ Rend la main."""
    sys.path.insert(0, os.path.join(d, "programmes"))
    os.chdir(d)
    import CONTRATS_DES_FICHIERS as C
    import JUGE_DES_STRATEGIES as J
    import MODULE_POSITIONS as MP
    mnemo = J.table_mnemoniques(J.trouver(d, "REFERENTIEL_VALEURS"))
    cours, lec = J.lire_par_le_lecteur(d, C.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES[-1], mnemo)
    alo = {b["date"]: b for b in cours["ALO"]}
    fiche = {"id": "EPREUVE-PIRE", "tp": "+4.0%", "sl": "-2.5%", "horizon": "20"}

    def op(sig, ent, sor, net, motif="HORIZON"):
        return {"valeur": "ALO", "date_signal": sig, "date_entree": ent, "date_sortie": sor, "pe": alo[ent]["open"],
                "px": alo[sor]["close"], "net": net, "motif": motif, "frais": 0.0,
                "glissement": 0.0, "net_glissement_paye": net}   # P-1 : le gain jugé (glissement nul dans ce monde fabriqué)

    def un(nom, f):
        try:
            ok, det = f()
        except Exception as e:   # noqa: BLE001 — une exception rougit le cas
            ok, det = False, "%s : %s" % (type(e).__name__, e)
        print("%s %s — %s" % ("VERT " if ok else "ROUGE", nom, det), flush=True)

    def p1():   # ① détenue du 2016-01-15 au 2016-01-27 : cours manquant le 2016-01-20 → stop ce jour-là
        o = op("2016-01-14", "2016-01-15", "2016-01-27", 999.0)
        r, dt = J.jouer_en_supposant_le_pire(fiche, [o], cours, lec, MP, "stop")
        x = r[0]
        stop = MP.seuils_de_vente(o["pe"], 0.04, 0.025)[1]   # le seul calcul des seuils, arrondi n°311
        att = 100000.0 / o["pe"] * (stop - o["pe"])
        champs = (x["glissement"] > 0 and abs(x["net_glissement_paye"] - (x["net"] - x["glissement"])) < 1e-6
                  and x["dividende"] == 0.0 and x["frais"] > 0 and "glissement_sensibilite" in x)
        return (x["date_sortie"] == "2016-01-20" and x["motif"] == J.MOTIF_DU_PIRE and x["net"] < att < 0
                and x["px"] == stop and champs and len(dt["au_stop"]) == 1), (
                    "sortie %s px %s (stop %s) net %.2f (brut %.2f) glissement %.2f net glissement payé %.2f" % (
                        x["date_sortie"], x["px"], stop, x["net"], att, x["glissement"], x["net_glissement_paye"]))

    def p2():   # ② signal le 2016-01-19 : la séance d'achat 2016-01-20 n'a pas de cours → retirée
        o = op("2016-01-19", "2016-01-25", "2016-01-28", 500.0)
        r, dt = J.jouer_en_supposant_le_pire(fiche, [o], cours, lec, MP, "stop")
        o2 = op("2016-01-19", "2016-01-25", "2016-01-28", -500.0)
        r2, dt2 = J.jouer_en_supposant_le_pire(fiche, [o2], cours, lec, MP, "stop")
        return (r == [] and len(dt["retirees"]) == 1 and r2 == [o2] and len(dt2["perdantes_gardees"]) == 1
                and not dt2["retirees"]), "gagnante : rendu %d, retirées %d · perdante : rendu %d, gardées %d" % (
                    len(r), len(dt["retirees"]), len(r2), len(dt2["perdantes_gardees"]))

    def p3():   # rien ne manque : l'opération reste identique
        o = op("2016-01-25", "2016-01-26", "2016-01-28", 123.0)
        r, dt = J.jouer_en_supposant_le_pire(fiche, [o], cours, lec, MP, "stop")
        return r == [o] and not dt["au_stop"] and not dt["retirees"], "inchangée %s" % (r == [o])

    def p4():   # jamais mieux que le réel : un réel à −50 000 € qui traverse le trou reste −50 000 €
        o = op("2016-01-14", "2016-01-15", "2016-01-27", -50000.0)
        r, dt = J.jouer_en_supposant_le_pire(fiche, [o], cours, lec, MP, "stop")
        return r[0]["net"] == -50000.0 and not dt["au_stop"] and r == [o], "net %.2f, ramenées au stop %d" % (
            r[0]["net"], len(dt["au_stop"]))

    def p5():   # fin des données : dernière barre ALO 2023-03-03, séance suivante sans cours → stop le 2023-03-06
        fin = max(alo)
        o = op("2023-02-27", "2023-02-28", fin, 800.0, motif=J.MOTIF_FIN_DES_DONNEES)
        r, _ = J.jouer_en_supposant_le_pire(fiche, [o], cours, lec, MP, "stop")
        return (fin == "2023-03-03" and r[0]["date_sortie"] == "2023-03-06" and r[0]["net"] < 0), "dernière barre %s → %s %.2f" % (
            fin, r[0]["date_sortie"], r[0]["net"])

    def p5b():   # PB-1 de Cowork : la VRAIE mécanique (vendre, horizon 20, calendrier) rend HORIZON à la dernière barre
        fin = max(alo)
        serie = cours["ALO"]
        ds = [str(b["date"]) for b in serie]
        j = ds.index("2023-02-28")
        div = MP.dividendes_de_la_position("ALO", "2023-02-28")
        v = MP.vendre(serie, j, {"tp": 0.04, "sl": 0.025, "horizon": 20}, "vendre", seances=lec["seances"],
                      dividendes=div["detachements"])
        o = op("2023-02-27", "2023-02-28", v["date_sortie"], 800.0, motif=v["motif"])
        r, dt = J.jouer_en_supposant_le_pire(fiche, [o], cours, lec, MP, "stop")
        return (v["motif"] == "HORIZON" and v["date_sortie"] == fin and r[0]["date_sortie"] == "2023-03-06"
                and r[0]["motif"] == J.MOTIF_DU_PIRE and len(dt["au_stop"]) == 1), (
                    "vendre : %s le %s (dernière barre %s) → pire : %s le %s, ramenées au stop %d" % (
                        v["motif"], v["date_sortie"], fin, r[0]["motif"], r[0]["date_sortie"], len(dt["au_stop"])))

    def p5c():   # témoin : l'échéance tombe EXACTEMENT sur la dernière barre → vendue à l'échéance, pas au stop
        fin = max(alo)
        serie = cours["ALO"]
        ds = [str(b["date"]) for b in serie]
        j = ds.index("2023-02-28")
        h = len([x for x in lec["seances"] if "2023-02-28" < x <= fin])   # l'échéance comptée sur le calendrier
        f2 = dict(fiche, horizon=str(h))
        div = MP.dividendes_de_la_position("ALO", "2023-02-28")
        v = MP.vendre(serie, j, {"tp": 0.04, "sl": 0.025, "horizon": h}, "garder", seances=lec["seances"],
                      dividendes=div["detachements"])
        o = op("2023-02-27", "2023-02-28", fin, 800.0, motif="HORIZON")
        r, dt = J.jouer_en_supposant_le_pire(f2, [o], cours, lec, MP, "stop")
        return (v is not None and v["date_sortie"] == fin and r == [o] and not dt["au_stop"]), (
            "horizon %d : vendre « garder » rend %s ; pire : inchangée %s" % (
                h, v and (v["motif"], v["date_sortie"]), r == [o]))

    def p10():   # PB-3 : la règle non lue → « NON FAIT », compté en échec (R-734)
        o = op("2016-01-25", "2016-01-26", "2016-01-28", 123.0)
        l, e = J.test_du_pire_de_la_fiche(fiche, [o], cours, lec, MP, (None, "clé absente de SEUILS (épreuve)"))
        return e is True and "NON FAIT" in l, "échec %s · %s" % (e, l.strip()[:90])

    def p11():   # PB-3 : une exception du test (date d'entrée absente de la série) est dite, en échec, sans sortir
        o = op("2016-01-14", "2016-01-15", "2016-01-27", 999.0)
        o = dict(o, date_entree="2016-01-20")          # le 2016-01-20 n'a pas de cours ALO (trou réel)
        l, e = J.test_du_pire_de_la_fiche(dict(fiche, tp="+50.0%", sl="-40.0%"), [o], cours, lec, MP, ("stop", ""))
        return e is True and "EN ÉCHEC" in l, "échec %s · %s" % (e, l.strip()[:110])

    def p12():   # A-1394 : l'examen final (JUGER_UNE_FICHE._jouer_les_annees_d_examen) joue le test du pire ; `jouer` y
        # est remplacé par l'opération RÉELLE de P5b (vendre, horizon 20, ALO, série coupée le 2023-03-03), le reste est
        # le vrai chemin de la porte
        import JUGER_UNE_FICHE as JF
        serie = cours["ALO"]
        ds = [str(b["date"]) for b in serie]
        j = ds.index("2023-02-28")
        div = MP.dividendes_de_la_position("ALO", "2023-02-28")
        v = MP.vendre(serie, j, {"tp": 0.04, "sl": 0.025, "horizon": 20}, "vendre", seances=lec["seances"],
                      dividendes=div["detachements"])
        o = op("2023-02-27", "2023-02-28", v["date_sortie"], 800.0, motif=v["motif"])
        compo = dict(fiche, univers=C.UNIVERS_COMPOSITION_DU_JOUR)
        # `annees_d_examen` : posée par `_preparer_le_jeu` en production, exigée depuis le D2 du superviseur R-759 du
        # 18-12-2026 (`positions_soldees_a_la_fin_de_l_examen` lève sans elle, au lieu d'un None qui taisait le verdict)
        prep = {"cours": cours, "mnemo": mnemo, "signal": None, "mod_pos": MP, "periode": ("2018-10-15", "2023-12-29"),
                "annees_d_examen": ("2018-10-15", "2023-12-29"), "lecture": lec, "types_de_marche": None, "tp": 0.04,
                "sl": 0.025, "h": 20, "univ": ["ALO"],
                "couverture": {"seances_d_examen_lues": 1}, "ligne_m": "    COMPOSITION DU JOUR (garde M) : épreuve",
                "regle_du_pire": J.regle_du_pire(d)}
        vrai_jouer = JF.JS.jouer
        JF.JS.jouer = lambda *a, **k: ([o], [])
        try:
            jeu, raison = JF._jouer_les_annees_d_examen(compo, prep, ("racine", "regard"))
        finally:
            JF.JS.jouer = vrai_jouer
        lp = (jeu or {}).get("ligne_du_pire", "")
        return ("TEST EN SUPPOSANT LE PIRE" in lp and "1 ramenee(s) au stop" in lp and jeu["echec_du_pire"] is False
                and jeu["ligne_m"]), "raison %r · ligne %s" % (raison, lp.strip()[:140])

    def p13():   # PB-3 (superviseur) : la règle ILLISIBLE (racine sans fichier des seuils) n'arrête pas `main`, la fiche
        # est comptée en échec
        o = op("2016-01-25", "2016-01-26", "2016-01-28", 123.0)
        en_echec = []
        l = J.test_du_pire_dans_main(os.path.join(d, "RACINE_SANS_SEUILS"), fiche, [o], cours, lec, MP, en_echec)
        return en_echec == [fiche["id"]] and "NON FAIT" in l, "en échec %s · %s" % (en_echec, l.strip()[:110])

    def verdict_inscrit(base_verdict, echec):
        """Le VRAI chemin du verdict de l'examen final (superviseur R-759 du 11-12-2026) : `JUGER_UNE_FICHE._rendre`,
        puis `donnees_du_verdict`, puis `TENIR_LE_REGISTRE_DES_ESSAIS.inscrire_un_verdict` dans le dépôt jetable de
        l'épreuve de la réunion 3 (ses outils `_depot_jetable`, `_table`, `_ops`), et le JSON RELU sur la branche des
        regards. `base_verdict` : None (le verdict de la grille tel quel) ou un mot posé par-dessus le rendu de la grille,
        pour éprouver la règle de `_rendre` sur un verdict VALIDÉ ou RÉFUTÉ. Rend (rendu, objet relu ou texte d'erreur)."""
        import importlib.util as _iu
        import subprocess as _sp
        import tempfile as _tf
        import JUGER_UNE_FICHE as JF
        import TENIR_LE_REGISTRE_DES_ESSAIS as TR
        s = _iu.spec_from_file_location("reunion3_pour_le_pire", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                                             "EPREUVES_DE_LA_REUNION_3_Jeu_03-12-2026.py"))
        R3 = _iu.module_from_spec(s)
        s.loader.exec_module(R3)
        etat = {"table": R3._table(d), "lu": {"fiche_id": "PIRE", "cas_declare": "1", "k": {"k": 7}}, "fiche": {},
                "jeu": {"ligne_m": "    COMPOSITION DU JOUR (garde M) : ArcelorMittal écartée (A-410)",
                        "ligne_du_pire": "    TEST EN SUPPOSANT LE PIRE (A-1388) : LE VERDICT CHANGE : gagnante → perdante",
                        "echec_du_pire": echec}}
        vraie = JF.J.grille_de_validation
        if base_verdict is not None:
            JF.J.grille_de_validation = lambda *a, **k: dict(vraie(*a, **k), verdict=base_verdict, motif="",
                                                              premier_controle_bloquant="")
        try:
            r = JF._rendre(etat, {"cas": "1", "k": 7, "ops": R3._ops([900.0] * 20 + [-300.0] * 10),
                                  "point_mort_pct": 40.0})
        finally:
            JF.J.grille_de_validation = vraie
        v = JF.donnees_du_verdict(d, etat, r, "2030-02-01T20:00:00+01:00")
        dep = _tf.mkdtemp(prefix="pire_verdict_")
        try:
            R3._depot_jetable(d, dep)
            try:
                n = TR.inscrire_un_verdict(dep, v)
            except Exception as e:   # noqa: BLE001 — un verdict refusé à l'inscription : le regard serait dépensé
                return r, "INSCRIPTION REFUSÉE %s : %s" % (type(e).__name__, e)
            som, _r = TR._sommet_distant(dep)
            txt = _sp.run(["git", "-C", dep, "show", "%s:%s%s.json" % (som, TR.DOSSIER_DES_VERDICTS, n)],
                          capture_output=True, text=True).stdout
            return r, json.loads(txt)
        finally:
            shutil.rmtree(dep, ignore_errors=True)

    def p14():   # A-1394 : la ligne de la garde M et celle du pire arrivent dans le VERDICT INSCRIT, relu
        r, v = verdict_inscrit(None, False)
        ok = isinstance(v, dict) and v.get("lignes_de_la_composition") == [
            "    COMPOSITION DU JOUR (garde M) : ArcelorMittal écartée (A-410)",
            "    TEST EN SUPPOSANT LE PIRE (A-1388) : LE VERDICT CHANGE : gagnante → perdante"]
        return ok, "relu : %s" % (v.get("lignes_de_la_composition") if isinstance(v, dict) else v)

    def p15():   # A-1394 : pire non fait sur un verdict VALIDÉ → NON TRANCHÉE « MESURE MANQUANTE pire », INSCRIT (au contrat)
        r, v = verdict_inscrit(C.MOTS_DU_VERDICT[0], True)
        ok = isinstance(v, dict) and v["verdict"] == C.MOTS_DU_VERDICT[2] and v["motif"].startswith("MESURE MANQUANTE pire")
        return ok, "relu : %s" % (((v["verdict"], v["motif"][:40]) if isinstance(v, dict) else v),)

    def p15b():   # décision du Chat du 11-12-2026, 13h55, à confirmer par Jean-Luc : une RÉFUTÉE le reste
        r, v = verdict_inscrit(C.MOTS_DU_VERDICT[1], True)
        ok = isinstance(v, dict) and v["verdict"] == C.MOTS_DU_VERDICT[1]
        return ok, "relu : %s" % (((v["verdict"], v["motif"][:40]) if isinstance(v, dict) else v),)

    def p16():   # A-1394 : règle du pire illisible → `_preparer_le_jeu` refuse EN PREMIER, avant le regard
        import JUGER_UNE_FICHE as JF
        import tempfile as _tf
        mini = _tf.mkdtemp(prefix="pire_seuils_")
        try:
            rel = C.SEUILS_EN_ATTENTE_DU_REGISTRE
            os.makedirs(os.path.join(mini, os.path.dirname(rel)))
            lignes = open(os.path.join(d, rel), encoding="utf-8").read().splitlines(True)
            open(os.path.join(mini, rel), "w", encoding="utf-8").writelines(
                [x for x in lignes if not x.startswith("pire_cours_manquant,")])
            compo = dict(fiche, univers=C.UNIVERS_COMPOSITION_DU_JOUR)
            import datetime as _dt
            prep, raison = JF._preparer_le_jeu(mini, compo, (_dt.date(2018, 10, 15), _dt.date(2023, 12, 29)))
        finally:
            shutil.rmtree(mini, ignore_errors=True)
        return prep is None and "RÈGLE DU PIRE ILLISIBLE AVANT LE REGARD" in raison, "rendu %s · %s" % (
            prep is None, raison[:120])

    def sortie_reelle(net=800.0):   # A-1396, A-1400 : la VRAIE série coupée le dernier jour d'un passage dans l'indice
        # (SORTIE65 = Mittal Steel, ABSORBÉE : dernier passage du 2006-09-18 au 2007-08-31, ArcelorMittal entre le
        # 2007-09-03), achat 3 séances avant, vente réelle par `vendre` (horizon 20) ; `net` : gain fabriqué
        v = "SORTIE65"
        serie = cours[v]
        ds = [str(b["date"]) for b in serie]
        fin = ds[-1]
        j = len(ds) - 3
        div = MP.dividendes_de_la_position(v, ds[j])
        # seuils larges (+50 % / −40 %) : aucun seuil touché en trois séances, la position est DÉTENUE à la sortie
        vv = MP.vendre(serie, j, {"tp": 0.5, "sl": 0.4, "horizon": 20}, "vendre", seances=lec["seances"],
                       dividendes=div["detachements"])
        o = {"valeur": v, "date_signal": ds[j - 1], "date_entree": ds[j], "date_sortie": vv["date_sortie"],
             "pe": serie[j]["open"], "px": vv["px"], "net": net, "motif": vv["motif"], "frais": 0.0,
             "glissement": 0.0, "net_glissement_paye": net}   # P-1 : le gain jugé, glissement nul (fabriqué)
        return v, fin, vv, o

    def p17():   # A-1396, A-1400 : absorption → vente réelle au dernier cours ; l'ancienne règle → stop
        v, fin, vv, o = sortie_reelle()
        fl = dict(fiche, tp="+50.0%", sl="-40.0%")
        r, dt = J.jouer_en_supposant_le_pire(fl, [o], cours, lec, MP, "stop")
        r2, dt2 = J.jouer_en_supposant_le_pire(fl, [o], cours, lec, MP, "stop", absorptions_au_dernier_cours=False)
        return (vv["date_sortie"] == fin == "2007-08-31" and J.absorption_ou_sortie_le_dernier_jour(v, fin, lec) and r == [o]
                and len(dt["absorptions_ou_sorties_le_dernier_jour"]) == 1 and not dt["au_stop"] and r2[0]["motif"] == J.MOTIF_DU_PIRE
                and len(dt2["au_stop"]) == 1), (
                    "%s vendue %s le %s (dernière barre %s, dernier jour d'un passage %s) → A-1396 : inchangée %s, "
                    "absorptions %d · "
                    "ancienne règle : %s le %s" % (v, vv["motif"], vv["date_sortie"], fin, J.absorption_ou_sortie_le_dernier_jour(v, fin, lec),
                                                   r == [o], len(dt["absorptions_ou_sorties_le_dernier_jour"]), r2[0]["motif"], r2[0]["date_sortie"]))

    def p18():   # A-1396, A-1400 : la ligne EXACTE (éléments pour détricoter) ; « verdict » = signe du total (A-1388)
        v, fin, vv, o = sortie_reelle()
        l, e = J.test_du_pire_de_la_fiche(dict(fiche, tp="+50.0%", sl="-40.0%"), [o], cours, lec, MP, ("stop", ""))
        attendu = ("dont 1 position(s) absorbee(s) ou sortie(s) de l'indice le jour ou la serie s'arrete, vendue(s) au "
                   "dernier cours (A-1396, A-1400) ; avec l'ancienne regle (stop) : total -40,972.15 EUR au lieu de "
                   "+800.00 EUR, verdict CHANGE (verdict = signe du total : gagnante si > 0, perdante sinon, A-1388)")
        return (not e and l.endswith(attendu)), l.strip()[-260:]

    def p18b():   # A-1400 : le cas « inchange » — perdante (−800 €) des deux côtés (−40 240 € au stop)
        v, fin, vv, o = sortie_reelle(-800.0)
        l, e = J.test_du_pire_de_la_fiche(dict(fiche, tp="+50.0%", sl="-40.0%"), [o], cours, lec, MP, ("stop", ""))
        attendu = ("avec l'ancienne regle (stop) : total -40,972.15 EUR au lieu de -800.00 EUR, verdict inchange "
                   "(verdict = signe du total : gagnante si > 0, perdante sinon, A-1388)")
        return (not e and l.endswith(attendu)), l.strip()[-200:]

    def p6():   # la règle se lit dans SEUILS ; une valeur non admise est refusée, dite
        bon = J.regle_du_pire(d)
        src = os.path.join(d, C.SEUILS_EN_ATTENTE_DU_REGISTRE)
        t = open(src, encoding="utf-8").read()
        os.remove(src)   # un lien vers le dépôt : remplacé par une copie altérée, jamais écrit dans le dépôt
        open(src, "w", encoding="utf-8").write(t.replace("pire_cours_manquant,stop,", "pire_cours_manquant,rien,"))
        mauvais = J.regle_du_pire(d)
        # P-2 (11-12-2026) : sans stop et sans opération, le test se fait (liste vide), il n'est plus « NON DEFINI »
        sans = J.jouer_en_supposant_le_pire(dict(fiche, sl="sans stop"), [], cours, lec, MP, "stop")
        return (bon == ("stop", "") and mauvais[0] is None and "non admise" in mauvais[1] and sans[0] == []
                and not sans[1].get("non_fait")), "lu %r · altéré %r · sans stop %r" % (bon, mauvais[1][:40], sans[0])

    def p7():   # le verdict change (gagnante → perdante) : la ligne le dit ; inchangé : la ligne le dit aussi
        o = op("2016-01-14", "2016-01-15", "2016-01-27", 100.0)
        r, dt = J.jouer_en_supposant_le_pire(fiche, [o], cours, lec, MP, "stop")
        l1 = J.ligne_du_pire([o], r, dt)
        o2 = op("2016-01-25", "2016-01-26", "2016-01-28", 100.0)
        r2, dt2 = J.jouer_en_supposant_le_pire(fiche, [o2], cours, lec, MP, "stop")
        l2 = J.ligne_du_pire([o2], r2, dt2)
        return ("LE VERDICT CHANGE : gagnante → perdante" in l1 and "VERDICT INCHANGE (gagnante)" in l2), l1[-60:]

    def p8():   # le TOTAL du pire n'est jamais meilleur : vraies barres, puis cas fabriqués (toutes les sous-listes)
        reel = [op("2016-01-19", "2016-01-25", "2016-01-28", -2500.0), op("2016-01-19", "2016-01-25", "2016-01-28", 700.0),
                op("2016-01-14", "2016-01-15", "2016-01-27", 999.0), op("2016-01-14", "2016-01-15", "2016-01-27", -50000.0),
                op("2016-01-25", "2016-01-26", "2016-01-28", 300.0),
                op("2023-02-27", "2023-02-28", max(alo), 800.0, motif=J.MOTIF_FIN_DES_DONNEES)]
        jours = ["2016-03-%02d" % x for x in (1, 2, 3, 4, 7, 8, 9, 10, 11, 14)]
        faux_cours = {"ALO": [{"date": x, "open": 100.0, "high": 100.0, "low": 100.0, "close": 100.0, "volume": 1.0}
                              for x in jours if x != "2016-03-07"]}
        faux_lec = {"seances": jours}

        def fo(sig, ent, sor, net):
            return {"valeur": "ALO", "date_signal": sig, "date_entree": ent, "date_sortie": sor, "pe": 100.0,
                    "px": 100.0, "net": net, "motif": "HORIZON", "frais": 0.0, "glissement": 0.0,
                    "net_glissement_paye": net}
        fab = [fo("2016-03-04", "2016-03-08", "2016-03-10", 1000.0), fo("2016-03-04", "2016-03-08", "2016-03-10", -700.0),
               fo("2016-03-01", "2016-03-02", "2016-03-10", 500.0), fo("2016-03-01", "2016-03-02", "2016-03-10", -9000.0),
               fo("2016-03-07", "2016-03-08", "2016-03-10", 200.0)]
        faux = []
        for nom_, liste, crs, lc in (("vraies barres", reel, cours, lec), ("fabriqués", fab, faux_cours, faux_lec)):
            for m in range(1, 2 ** len(liste)):
                sous = [x for i, x in enumerate(liste) if m >> i & 1]
                r, _ = J.jouer_en_supposant_le_pire(fiche, sous, crs, lc, MP, "stop")
                a, b = sum(x["net"] for x in sous), sum(x["net"] for x in r)
                ra, rb = J.resumer(sous)["net"], (J.resumer(r)["net"] if r else 0.0)   # liste vide : aucun gain
                if b > a + 1e-9 or rb > ra + 1e-9:
                    faux.append("%s %s : %.2f → %.2f (résumé %.2f → %.2f)" % (nom_, m, a, b, ra, rb))
        r, _ = J.jouer_en_supposant_le_pire(fiche, reel, cours, lec, MP, "stop")
        return not faux, ("total réel %.2f → du pire %.2f ; %d + %d sous-listes ; " % (
            sum(x["net"] for x in reel), sum(x["net"] for x in r), 2 ** len(reel) - 1, 2 ** len(fab) - 1)
            + (" · ".join(faux[:3]) if faux else "aucune ne s'améliore"))

    def p9():   # le cas ALO du superviseur R-759 (11-12-2026) : −2 200 € ne devient plus +300 €
        ops_ = [op("2016-01-19", "2016-01-25", "2016-01-28", -2500.0), op("2016-01-25", "2016-01-26", "2016-01-28", 300.0)]
        r, dt = J.jouer_en_supposant_le_pire(fiche, ops_, cours, lec, MP, "stop")
        ligne = J.ligne_du_pire(ops_, r, dt)
        return ("-2,200.00 EUR → -2,200.00 EUR (gain juge, glissement paye) . VERDICT INCHANGE (perdante)" in ligne), \
            ligne.strip()[-130:]

    # (P18 et P18b, fusion finale du 11-12-2026) le total au stop est celui du GAIN JUGÉ (P-1) : −40 538,15 € (le
    # glissement de la vente au stop compris), et non plus le `net` −40 240 €.
    # DEPUIS LE 24-12-2026 (A-1645) : −40 972,15 €. L'opération est d'août 2007, l'impôt de bourse d'alors est compté :
    # achat de 100 000 € : 300 − 23 = 277 € ; vente de 60 000 € : 180 − 23 = 157 € ; 277 + 157 = 434,00 € de plus.
    # Les titres de P18 et P18b, « −40 240 € », gardent le `net` d'origine.

    def p19():   # P-1 (relu préparatoire 4) : le verdict du pire se lit sur le gain JUGÉ, jamais sur le `net`
        o = dict(op("2016-01-25", "2016-01-26", "2016-01-28", 100.0), glissement=300.0, net_glissement_paye=-200.0)
        r, dt = J.jouer_en_supposant_le_pire(fiche, [o], cours, lec, MP, "stop")
        l = J.ligne_du_pire([o], r, dt)
        return ("-200.00 EUR → -200.00 EUR (gain juge, glissement paye) . VERDICT INCHANGE (perdante)" in l), l.strip()[-100:]

    def p20():   # P-2 : sans stop, la règle ② s'applique ; une position détenue quand le cours disparaît → NON FAIT, en échec
        fs = dict(fiche, sl="sans stop")
        g = op("2016-01-19", "2016-01-25", "2016-01-28", 300.0)      # achat le 2016-01-20, sans cours → retirée
        r, dt = J.jouer_en_supposant_le_pire(fs, [g], cours, lec, MP, "stop")
        h = op("2016-01-14", "2016-01-15", "2016-01-27", 999.0)      # détenue le 2016-01-20, sans cours → non fait
        r2, dt2 = J.jouer_en_supposant_le_pire(fs, [h], cours, lec, MP, "stop")
        l3, e3 = J.test_du_pire_de_la_fiche(fs, [h], cours, lec, MP, ("stop", ""))
        return (r == [] and len(dt["retirees"]) == 1 and r2 is None and dt2.get("non_fait") is True
                and e3 is True and "NON FAIT" in l3), "② : rendu %r, retirées %d · ① : %r non_fait %r · échec %r %s" % (
                    r, len(dt["retirees"]), r2, dt2.get("non_fait"), e3, l3.strip()[:80])

    def p21():   # T-2 (= P-4) : le calendrier est coupé à la dernière barre REÇUE ; les séances d'après ne manquent pas
        jours = ["2016-03-%02d" % x for x in (1, 2, 3, 4, 7, 8, 9, 10, 11, 14, 15, 16, 17, 18)]
        recus = jours[:10]                                           # cours reçus jusqu'au 2016-03-14 (partie coupée)
        fc = {"ALO": [{"date": x, "open": 100.0, "high": 100.0, "low": 100.0, "close": 100.0, "volume": 1.0}
                      for x in recus]}
        o = {"valeur": "ALO", "date_signal": "2016-03-08", "date_entree": "2016-03-09", "date_sortie": "2016-03-14",
             "pe": 100.0, "px": 100.0, "net": 0.0, "glissement": 0.0, "net_glissement_paye": 0.0,
             "motif": J.MOTIF_FIN_DES_DONNEES, "frais": 0.0}
        r, dt = J.jouer_en_supposant_le_pire(dict(fiche, horizon="20"), [o], fc, {"seances": jours}, MP, "stop")
        return (r == [o] and not dt["au_stop"]), "rendu inchangé %r · au stop %d" % (r == [o], len(dt["au_stop"]))

    def p22():   # T-3, P5-3 (relu préparatoire 5) : la décision est JOUÉE (`ligne_du_pire_pour_main`), et `main` ne garde
        # qu'une affectation, dans le même bloc que la ligne du signal (lecture de l'arbre syntaxique de `main`)
        import ast
        import inspect
        import textwrap
        o = op("2016-01-25", "2016-01-26", "2016-01-28", 123.0)
        compo = dict(fiche, univers=C.UNIVERS_COMPOSITION_DU_JOUR)
        e1 = []
        l1 = J.ligne_du_pire_pour_main(d, compo, [o], cours, lec, MP, e1)
        e2 = []
        l2 = J.ligne_du_pire_pour_main(d, dict(fiche, univers="CAC40 FIXE"), [o], cours, lec, MP, e2)
        l3 = J.ligne_du_pire_pour_main(d, compo, [], cours, lec, MP, [])
        e4 = []
        l4 = J.ligne_du_pire_pour_main(os.path.join(d, "RACINE_SANS_SEUILS"), compo, [o], cours, lec, MP, e4)
        # P6 a remplacé la règle de SEUILS par une valeur non admise dans cette racine de travail : le test est alors
        # « NON FAIT » et la fiche passe en échec ; l'attendu suit l'état réel de la règle, lu par la fonction du juge
        e1_att = [fiche["id"]] if J.regle_du_pire(d)[0] is None else []
        joue = (l1.startswith("\n    TEST EN SUPPOSANT LE PIRE (A-1388) : ") and e1 == e1_att and l2 == "" and l3 == ""
                and "NON FAIT" in l4 and e4 == [fiche["id"]])
        arbre = ast.parse(textwrap.dedent(inspect.getsource(J.main)))
        bon = []
        for n in ast.walk(arbre):
            for champ in ("body", "orelse", "finalbody"):
                bloc = getattr(n, champ, None)
                if not isinstance(bloc, list):
                    continue
                a_signal = any(isinstance(s, ast.Assign) and any(getattr(x, "id", "") == "_ligne_signal" for x in s.targets)
                               for s in bloc)
                for s in bloc:
                    if (isinstance(s, ast.AugAssign) and getattr(s.target, "id", "") == "_ligne_signal"
                            and isinstance(s.value, ast.Call) and getattr(s.value.func, "id", "") == "ligne_du_pire_pour_main"):
                        bon.append(a_signal and getattr(s.value.args[-1], "id", "") == "en_echec")
        appels = [c for c in ast.walk(arbre) if isinstance(c, ast.Call) and getattr(c.func, "id", "") in (
            "ligne_du_pire_pour_main", "test_du_pire_dans_main")]
        return (joue and bon == [True] and len(appels) == 1), "joué %r (compo %r, autre %r, sans op %r, en échec %r) · main %r, appels %d" % (
            joue, l1.strip()[:50], l2, l3, e4, bon, len(appels))

    def p23():   # P5-1, cas ALO de Cowork : net +100 et gain jugé −200, achat le 2016-01-20 sans cours ; +150 € ailleurs
        a_ = dict(op("2016-01-19", "2016-01-25", "2016-01-28", 100.0), glissement=300.0, net_glissement_paye=-200.0)
        b_ = op("2016-01-25", "2016-01-26", "2016-01-28", 150.0)
        r, dt = J.jouer_en_supposant_le_pire(fiche, [a_, b_], cours, lec, MP, "stop")
        ligne = J.ligne_du_pire([a_, b_], r, dt)
        refus = J.refus_de_l_invariant_du_pire([a_, b_], [b_])   # la liste que le choix sur le `net` rendait
        return (r is not None and "-50.00 EUR → -50.00 EUR (gain juge, glissement paye) . VERDICT INCHANGE (perdante)" in ligne
                and refus.startswith("NON FAIT") and "-50.00 EUR" in refus and "+150.00 EUR" in refus), \
            "%s · invariant sur −50 → +150 : %s" % (ligne.strip()[-90:], refus[:110])

    def p24():   # P5-1 : net +999 mais gain jugé −60 000 € ; la vente au stop (gain jugé ≈ −2 600 €) n'est PAS meilleure
        o = dict(op("2016-01-14", "2016-01-15", "2016-01-27", 999.0), glissement=60999.0, net_glissement_paye=-60000.0)
        r, dt = J.jouer_en_supposant_le_pire(fiche, [o], cours, lec, MP, "stop")
        return (r == [o] and not dt["au_stop"]), "rendu inchangé %r · au stop %s · %s" % (
            r == [o], dt.get("au_stop") and len(dt["au_stop"]), dt.get("motif", "")[:120])

    def p25():   # P5-4 : un gain jugé NaN, ou True, rend le test NON FAIT (les deux totaux dits), compté en échec
        res = []
        for v_ in (float("nan"), True):
            o = dict(op("2016-01-25", "2016-01-26", "2016-01-28", 123.0), net_glissement_paye=v_)
            r, dt = J.jouer_en_supposant_le_pire(fiche, [o], cours, lec, MP, "stop")
            l, e = J.test_du_pire_de_la_fiche(fiche, [o], cours, lec, MP, ("stop", ""))
            res.append((r is None and dt.get("non_fait") is True and e is True and "NON FAIT" in l and "total" in l, l.strip()[:120]))
        return all(x[0] for x in res), " · ".join(x[1] for x in res)

    def p26():   # Q6-1 (Cowork, 12-12-2026) : UNE SEULE opération dont la vente au stop a un gain jugé NaN, l'autre
        # intacte → ValueError ; la ligne dit « EN ÉCHEC », le test compte en échec (vrai) ; l'examen final porte
        # « echec_du_pire » vrai, que `JUGER_UNE_FICHE._rendre` change en NON TRANCHÉE pour une VALIDÉE (P15)
        import JUGER_UNE_FICHE as JF
        a_ = op("2016-01-14", "2016-01-15", "2016-01-27", 999.0)   # détenue au trou du 2016-01-20 : vendue au stop
        b_ = op("2016-01-25", "2016-01-26", "2016-01-28", 123.0)   # rien ne manque
        vrai_chiffrage = J.chiffrer_la_vente

        def chiffrage_nan(*a, **k):   # le seul chiffrage du test du pire, au gain jugé illisible
            c = vrai_chiffrage(*a, **k)
            c["net_glissement_paye"] = float("nan")
            return c
        J.chiffrer_la_vente = chiffrage_nan
        try:
            try:
                J.jouer_en_supposant_le_pire(fiche, [a_, b_], cours, lec, MP, "stop")
                leve = "aucune exception"
            except ValueError as e:
                leve = str(e)
            l, e = J.test_du_pire_de_la_fiche(fiche, [a_, b_], cours, lec, MP, ("stop", ""))
            compo = dict(fiche, univers=C.UNIVERS_COMPOSITION_DU_JOUR)
            prep = {"cours": cours, "mnemo": mnemo, "signal": None, "mod_pos": MP,
                    "periode": ("2015-01-02", "2016-12-30"), "lecture": lec,
                    "annees_d_examen": ("2015-01-02", "2016-12-30"),   # exigée depuis le D2 du superviseur (18-12)
                    "types_de_marche": None, "tp": 0.04,
                    "sl": 0.025, "h": 20, "univ": ["ALO"], "couverture": {"seances_d_examen_lues": 1},
                    "ligne_m": "    COMPOSITION DU JOUR (garde M) : épreuve",
                    "regle_du_pire": ("stop", "")}   # la règle donnée lue : P6 altère SEUILS dans ce dossier avant P26
            vrai_jouer = JF.JS.jouer
            JF.JS.jouer = lambda *a, **k: ([a_, b_], [])
            try:
                jeu, _raison = JF._jouer_les_annees_d_examen(compo, prep, ("racine", "regard"))
            finally:
                JF.JS.jouer = vrai_jouer
        finally:
            J.chiffrer_la_vente = vrai_chiffrage
        return (leve.startswith("test du pire :") and "Q6-1" in leve and e is True and "EN ÉCHEC" in l
                and "Q6-1" in l and (jeu or {}).get("echec_du_pire") is True
                and "Q6-1" in (jeu or {}).get("ligne_du_pire", "")), "levé : %s · ligne : %s · examen : échec %r %s" % (
                    leve[:70], l.strip()[:90], (jeu or {}).get("echec_du_pire"),
                    (jeu or {}).get("ligne_du_pire", "").strip()[-40:])

    for nom, f in (("P1 détenue quand le cours disparaît : vendue au stop, première séance manquante", p1),
                   ("P2 achat un jour sans cours : retiré", p2), ("P3 rien ne manque : inchangée", p3),
                   ("P4 le pire n'améliore jamais une opération", p4),
                   ("P5 position ouverte quand la série s'arrête : stop à la séance suivante", p5),
                   ("P5b PB-1 : horizon chiffré, vraie mécanique, série coupée avant l'échéance : stop", p5b),
                   ("P5c échéance le jour de la dernière barre : vendue à l'échéance, pas au stop", p5c),
                   ("P12 A-1394 : l'examen final joue le test du pire", p12),
                   ("P17 A-1396/A-1400 : absorption (série coupée le dernier jour d'un passage) → dernier vrai cours ; ancienne règle → stop", p17),
                   ("P18 A-1396/A-1400 : la ligne exacte, -40 240 € au lieu de +800 €, verdict CHANGE", p18),
                   ("P18b A-1400 : la ligne exacte, -40 240 € au lieu de -800 €, verdict inchange", p18b),
                   ("P14 A-1394 : la ligne arrive dans le verdict inscrit", p14),
                   ("P15 A-1394 : pire non fait sur une VALIDÉE → NON TRANCHÉE, inscrite au contrat", p15),
                   ("P15b décision du Chat (13h55) : pire non fait sur une RÉFUTÉE → reste RÉFUTÉE", p15b),
                   ("P16 A-1394 : règle illisible refusée avant le regard", p16),
                   ("P10 PB-3 : règle non lue → NON FAIT, compté en échec", p10),
                   ("P13 PB-3 : règle illisible, main continue, fiche en échec", p13),
                   ("P11 PB-3 : une exception du test est dite, en échec, sans arrêter le juge", p11),
                   ("P6 règle lue dans SEUILS, valeur non admise refusée ; sans stop sans opération : test fait (P-2)", p6),
                   ("P7 la ligne dit si le verdict change", p7),
                   ("P8 total du pire ≤ total réel (vraies barres, cas fabriqués, toutes les sous-listes)", p8),
                   ("P9 cas ALO du superviseur : −2 200 € reste −2 200 €, verdict inchangé", p9),
                   ("P19 P-1 : net +100, gain jugé −200 → perdante (CLE_DU_GAIN_JUGE)", p19),
                   ("P20 P-2 : sans stop, règle ② appliquée ; détenue quand le cours disparaît → NON FAIT, en échec", p20),
                   ("P21 T-2 : séances après la dernière barre reçue jamais « manquantes » (coupe fin_recue)", p21),
                   ("P22 T-3/P5-3 : le test du pire joué pour une composition du jour, et `main` en garde la ligne", p22),
                   ("P23 P5-1 : cas ALO de Cowork (net +100, gain jugé −200, achat sans cours) : jamais −50 € → +150 €", p23),
                   ("P24 P5-1 : le remplacement au stop choisit sur le gain jugé, jamais sur le `net`", p24),
                   ("P25 P5-4 : gain jugé NaN ou booléen → test NON FAIT, compté en échec (NON TRANCHÉE)", p25),
                   ("P26 Q6-1 : une seule vente au stop au gain jugé NaN → test refusé, en échec (NON TRANCHÉE)", p26)):
        un(nom, f)


def passage(racine, sab):
    """① Un passage. ② `main`. ③ racine, sabotage ou None. ④ — ⑤ (lignes, motif). [rend: 2]
    ⑥ copie, sabotage, fils. ⑦ — ⑧ R-752 : jamais dans le dépôt. ⑨ — ⑩ dossier temporaire. ⑪ fils 600 s."""
    d = tempfile.mkdtemp(prefix="pire_")
    try:
        shutil.copytree(os.path.join(racine, "programmes"), os.path.join(d, "programmes"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        for x in ("donnees", "temoins", "gouvernance"):   # gouvernance : la table de la loi de `_rendre` (P14, P15)
            os.makedirs(os.path.join(d, x))
            for e in os.listdir(os.path.join(racine, x)):
                os.symlink(os.path.join(racine, x, e), os.path.join(d, x, e))
        if sab:
            f, a, b, _ = SABOTAGES[sab]
            p = os.path.join(d, f)
            t = open(p, encoding="utf-8").read()
            if t.count(a) != 1:
                return None, "cible de %s trouvée %d fois" % (sab, t.count(a))
            open(p, "w", encoding="utf-8").write(t.replace(a, b))
        try:
            p = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), d, "--cas"],
                               capture_output=True, text=True, timeout=600)
        except subprocess.TimeoutExpired:
            return None, "fils au-delà de 600 s"
        lignes = [l for l in p.stdout.splitlines() if l.startswith(("VERT", "ROUGE"))]
        if len(lignes) != NB_CAS:
            return None, "fils sans ses %d verdicts : %s" % (NB_CAS, p.stderr[-400:])
        return lignes, None
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main():
    """① Le programme. ② ligne de commande. ③ argv. ④ — ⑤ code. [rend: rien] ⑥ Z0 puis sabotages. ⑦ — ⑧ R-731, R-734.
    ⑨ — ⑩ Imprime. ⑪ sys.exit."""
    if len(sys.argv) > 2 and sys.argv[2] == "--cas":
        cas(sys.argv[1])
        return
    racine = os.path.abspath(sys.argv[1])
    code = 0
    z0, motif = passage(racine, None)
    if z0 is None:
        print("NON FAIT : " + motif)
        sys.exit(2)
    print("== Z0 (tel quel)")
    print("\n".join(z0))
    if any(l.startswith("ROUGE") for l in z0):
        code = 1
    # « --saboter » joue tous les sabotages (48 au 12-12-2026, relu préparatoire 5) ; « --saboter=X17,X24 » ne joue que ceux nommés (pendant une itération :
    # la preuve R-731 reste la sortie de « --saboter » entier). Un nom inconnu est refusé (code 2), jamais ignoré.
    choix = [a[len("--saboter="):].split(",") for a in sys.argv if a.startswith("--saboter=")]
    inconnus = [s for c in choix for s in c if s not in SABOTAGES]
    if inconnus:
        print("NON FAIT : sabotage(s) inconnu(s) " + ", ".join(inconnus))
        sys.exit(2)
    if "--saboter" in sys.argv or choix:
        for s in SABOTAGES:
            if choix and s not in choix[0]:
                continue
            l, motif = passage(racine, s)
            if l is None:
                print("== %s IMPOSSIBLE : %s" % (s, motif))
                code = max(code, 2)
                continue
            mord = [x[6:].split(" — ")[0] for x in l if x.startswith("ROUGE")]
            print("== %s (%s) : %s" % (s, SABOTAGES[s][3], ("MORD : " + " | ".join(mord)) if mord else "NE MORD PAS"))
            if not mord:
                code = max(code, 1)
    print("VERDICT :", "VERT" if code == 0 else "ROUGE" if code == 1 else "NON FAIT")
    sys.exit(code)


if __name__ == "__main__":
    main()
