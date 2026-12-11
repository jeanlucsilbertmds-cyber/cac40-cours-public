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
import os
import shutil
import subprocess
import sys
import tempfile

JUGE = os.path.join("programmes", "JUGE_DES_STRATEGIES.py")
SABOTAGES = {
    "X1": (JUGE, "        if c[\"net\"] < o[\"net\"]:", "        if True:",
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
    "X12": (JUGE, "    return v is None\n", "    return True\n",
            "une position vendue à son échéance le jour de la dernière barre est dite encore détenue"),
    "X6": (JUGE, "                \"VERDICT INCHANGE (%s)\" % va if va == vb", "                \"VERDICT INCHANGE (%s)\" % va if True",
           "un verdict qui change n'est plus signalé"),
    # 11-12-2026, superviseur R-759 : le défaut bloquant et ce qui l'accompagne
    "X7": (JUGE, "            if o[\"net\"] < 0:\n                perdantes.append(o)",
           "            if False:\n                perdantes.append(o)",
           "le min est retiré : un achat impossible PERDANT est retiré, le total s'améliore"),
    "X8": (JUGE, "        else:\n            out.append(o)\n    return out, {\"retirees\"",
           "        else:\n            au_stop.append(o)\n            out.append(o)\n    return out, {\"retirees\"",
           "le compte « ramenée(s) au stop » compte une opération non changée"),
    "X9": (JUGE, "\"px\": v0[\"stop\"], \"motif\": \"SL\"", "\"px\": v0[\"pe\"] * (1.0 - sl), \"motif\": \"SL\"",
           "le prix du stop est recalculé à côté de `vendre` (sans l'arrondi n°311), R-708"),
    "X10": (JUGE, "            c.update(motif=MOTIF_DU_PIRE,", "            c.update(glissement=o.get(\"glissement\", 0.0), "
            "net_glissement_paye=o.get(\"net_glissement_paye\", c[\"net\"]), motif=MOTIF_DU_PIRE,",
            "le glissement et le gain glissement payé de l'opération réelle restent (champs faux)"),
}
NB_CAS = 15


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
                "px": alo[sor]["close"], "net": net, "motif": motif, "frais": 0.0}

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
        l, e = J.test_du_pire_de_la_fiche(fiche, [o], cours, lec, MP, ("stop", ""))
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
        prep = {"cours": cours, "mnemo": mnemo, "signal": None, "mod_pos": MP, "periode": ("2018-10-15", "2023-12-29"),
                "lecture": lec, "types_de_marche": None, "tp": 0.04, "sl": 0.025, "h": 20, "univ": ["ALO"],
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

    def p6():   # la règle se lit dans SEUILS ; une valeur non admise est refusée, dite
        bon = J.regle_du_pire(d)
        src = os.path.join(d, C.SEUILS_EN_ATTENTE_DU_REGISTRE)
        t = open(src, encoding="utf-8").read()
        os.remove(src)   # un lien vers le dépôt : remplacé par une copie altérée, jamais écrit dans le dépôt
        open(src, "w", encoding="utf-8").write(t.replace("pire_cours_manquant,stop,", "pire_cours_manquant,rien,"))
        mauvais = J.regle_du_pire(d)
        sans = J.jouer_en_supposant_le_pire(dict(fiche, sl="sans stop"), [], cours, lec, MP, "stop")
        return (bon == ("stop", "") and mauvais[0] is None and "non admise" in mauvais[1] and sans[0] is None
                and "NON DEFINI" in sans[1]["motif"]), "lu %r · altéré %r · sans stop %r" % (bon, mauvais[1][:40], sans[1]["motif"][:30])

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
                    "px": 100.0, "net": net, "motif": "HORIZON", "frais": 0.0}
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
        return ("-2,200.00 EUR → -2,200.00 EUR . VERDICT INCHANGE (perdante)" in ligne), ligne.strip()[-110:]

    for nom, f in (("P1 détenue quand le cours disparaît : vendue au stop, première séance manquante", p1),
                   ("P2 achat un jour sans cours : retiré", p2), ("P3 rien ne manque : inchangée", p3),
                   ("P4 le pire n'améliore jamais une opération", p4),
                   ("P5 position ouverte quand la série s'arrête : stop à la séance suivante", p5),
                   ("P5b PB-1 : horizon chiffré, vraie mécanique, série coupée avant l'échéance : stop", p5b),
                   ("P5c échéance le jour de la dernière barre : vendue à l'échéance, pas au stop", p5c),
                   ("P12 A-1394 : l'examen final joue le test du pire", p12),
                   ("P10 PB-3 : règle non lue → NON FAIT, compté en échec", p10),
                   ("P13 PB-3 : règle illisible, main continue, fiche en échec", p13),
                   ("P11 PB-3 : une exception du test est dite, en échec, sans arrêter le juge", p11),
                   ("P6 règle lue dans SEUILS, valeur non admise refusée ; sans stop : non défini", p6),
                   ("P7 la ligne dit si le verdict change", p7),
                   ("P8 total du pire ≤ total réel (vraies barres, cas fabriqués, toutes les sous-listes)", p8),
                   ("P9 cas ALO du superviseur : −2 200 € reste −2 200 €, verdict inchangé", p9)):
        un(nom, f)


def passage(racine, sab):
    """① Un passage. ② `main`. ③ racine, sabotage ou None. ④ — ⑤ (lignes, motif). [rend: 2]
    ⑥ copie, sabotage, fils. ⑦ — ⑧ R-752 : jamais dans le dépôt. ⑨ — ⑩ dossier temporaire. ⑪ fils 600 s."""
    d = tempfile.mkdtemp(prefix="pire_")
    try:
        shutil.copytree(os.path.join(racine, "programmes"), os.path.join(d, "programmes"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        for x in ("donnees", "temoins"):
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
    if "--saboter" in sys.argv:
        for s in SABOTAGES:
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
