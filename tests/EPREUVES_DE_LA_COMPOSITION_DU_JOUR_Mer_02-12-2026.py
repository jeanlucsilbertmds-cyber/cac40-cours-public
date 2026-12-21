#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Épreuves de l'univers « composition du jour » du juge et de sa garde M (lot UNIVERS du plan R505, 02-12-2026).

① RÔLE — Prouver que le mot CONTRATS.UNIVERS_COMPOSITION_DU_JOUR, écrit seul dans la case « univers » d'une fiche,
  est joué sur la composition réelle du CAC 40 de chaque séance (achat seulement dans l'indice, ArcelorMittal écartée
  par décision), et que la garde M DIT, avec sa part, ce qui manque — séances × sociétés dans l'indice sans cours
  jouable — sans le taire ni l'inventer ; et que chaque geste mord quand on le retire (sabotages).
② CONTEXTE D'APPEL — À la main, ou par le relecteur : `python3 -I -B tests/EPREUVES_DE_LA_COMPOSITION_DU_JOUR_Mer_02-12-2026.py
  <racine> [--saboter[=S1,S2,...]]`. Sans --saboter : le programme tel quel (Z0). Avec --saboter : Z0, puis chaque
  sabotage, chacun dans une copie et un processus neufs.
③ ENTRÉE — `<racine>` : la racine d'un dépôt (un clone) qui porte programmes/, donnees/ et temoins/.
④ CONDITIONS D'ENTRÉE — La racine porte la VRAIE ligne d'IND-001-RETEST au registre, le témoin des 20 ans déclaré
  porter les sociétés sorties (CONTRATS.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES) et le fichier maître.
  Rien n'est écrit dans la racine : programmes/ et tests/ sont copiés, donnees/ et temoins/ reliés entrée par entrée ;
  seul le registre des stratégies est recopié (C7 y remplace l'univers d'IND-001-RETEST par le mot).
⑤ SORTIE — Un code de sortie : 0 si Z0 est vert et que chaque sabotage demandé fait rougir au moins un cas ; 1 sinon ;
  2 si l'épreuve n'a pas pu tourner (racine sans programmes, sabotage introuvable, processus fils sans verdict) — R-734.
  [rend: rien]
⑥ TRAITEMENT — ① copier, relier ; ② appliquer le sabotage (un texte présent UNE fois, sinon code 2) ; ③ lancer les cas
  C1 à C8 dans un processus neuf (`--cas`) ; ④ relever les rouges ; ⑤ dire, pour chaque sabotage, les cas qui mordent.
⑦ UNITÉ — Des séances × sociétés (garde M), des clés de valeurs, des opérations.
⑧ POURQUOI — R-731 : tout code écrit passe des épreuves avec sabotages, sur de vraies données ; R-732 : un cas au moins
  vient d'une vraie ligne (C1, C7 : la ligne d'IND-001-RETEST ; C6 : le vrai maître, entrée d'Eiffage le 2025-12-22).
  A-780 (décision de Jean-Luc du 14-11-2026 à 16h29) : la composition réelle à chaque date, sociétés sorties comprises.
⑨ CE QUI CLOCHE — REGARD UNIQUE : aucune stratégie n'est jouée sur 2000-2023. Sur le témoin, seule la garde est
  appelée (C1, C2, C4, C8), et le juge de bout en bout (C7) doit S'ARRÊTER à la garde M avant `jouer` ; s'il ne s'y
  arrêtait pas, la garde du regard unique (aucun reçu) l'arrêterait avant toute opération. C6 joue un signal FABRIQUÉ
  (une séance sur sept), jamais le RSI d'IND-001-RETEST, sur le maître (2024 et après), sous un autre identifiant et
  une période 2024-2026, pour ne pas toucher les 30 % d'IND-001-RETEST. Le compte indépendant (`compte_
  independant`) est une seconde écriture VOULUE de la mesure, pour la confronter. Le jeton d'essai (A-863) n'est pas
  éprouvé ici (il l'est par tests/EPREUVES_DE_L_ESSAI_SANS_REGARD_Lun_16-11-2026.py pour l'univers écrit).
⑩ EFFET — Écrit dans un dossier temporaire, effacé à la fin. Lit la racine.
⑪ TERMINAISON — Sort par sys.exit. Chaque processus fils a un délai de 900 s ; au-delà : code 2.
  [sort: oui]
"""
import csv
import os
import shutil
import subprocess
import sys
import tempfile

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

JUGE = os.path.join("programmes", "JUGE_DES_STRATEGIES.py")
FICHE = "IND-001-RETEST"
REGARD = ("2000-01-03", "2023-12-29")
SABOTAGES = {
    # nom : (fichier, texte visé, remplacement, ce que le sabotage retire)
    "S1": (JUGE, "if p and v in cours and v not in exclues)", "if p and v in cours)",
           "les valeurs hors univers par décision ne sont plus écartées (ArcelorMittal jouée)"),
    "S2": (JUGE, "    if est_la_composition_du_jour(fiche[\"univers\"]):\n        if cours is None or mnemo is None",
           "    if False:\n        if cours is None or mnemo is None",
           "la garde M n'a plus de branche « composition du jour »"),
    "S3": (JUGE, "        manque = sorted(d for d in s[\"jours\"] if not any(d in dates[v] for v in cles))\n",
           "        manque = sorted(s[\"jours\"]) if not s[\"mnemoniques\"] else []\n",
           "M ne compte plus que les sociétés sans mnémonique (défaut D-1 de Cowork)"),
    "S4": (JUGE, "        cles = toutes & joues\n",
           "        cles = toutes & joues\n        if toutes & hors_decision:\n            continue\n",
           "ArcelorMittal n'est plus DITE « écartée (A-410) » (A-1383 ; avant le 10-12-2026 : défaut D-2 de Cowork)"),
    "S5": (JUGE, "        if not (lecture and lecture.get(\"composition\")) or \"hors_univers_par_decision\" not in lecture:\n",
           "        if False:\n",
           "la composition du jour est acceptée sans la lecture du lecteur unique"),
    "S6": (JUGE, "    if lecture is None or not lecture.get(\"composition\"):\n        return True\n",
           "    if True:\n        return True\n",
           "l'achat n'est plus limité aux valeurs dans l'indice ce jour-là"),
    # S7 RECALÉ LE 10-12-2026 (A-1387 : la ligne propre d'IND-001-RETEST et sa comparaison de compte sont supprimées) :
    # la PROPRIÉTÉ visée reste « un manque hors de ce qui est accepté passe » — le refus hors du figé commun est ôté.
    "S7": (JUGE, "        return ligne, (\"    REFUSEE (garde M, composition du jour, regard unique) : %d seance(s)",
           "        return ligne, \"\"\n        return ligne, (\"    REFUSEE (garde M, composition du jour, regard unique) : %d seance(s)",
           "un manque hors du figé commun n'est plus refusé (un manque qui grandit passerait)"),
    "S8": (JUGE, "garde_composition(base, f, _per, jeton, _cours_joues, mnemo, lecture)",
           "garde_composition(base, f, _per, jeton)", "`main` ne passe plus les cours à la garde"),
    "S9": (JUGE, "        if s[\"sortie\"] is not True or s[\"mnemoniques\"] & univers:\n",
           "        if s[\"sortie\"] is not True:\n",
           "la garde d'un univers ÉCRIT ne retire plus les sociétés écrites (non-régression)"),
}
NOMS_DES_CAS = 8


def preparer(racine, dossier, sabotage):
    """Copie les programmes, relie les données, applique un sabotage.

    ① RÔLE — Fabriquer la racine de travail d'un passage. ② CONTEXTE D'APPEL — `passage`, une fois par passage.
    ③ ENTRÉE — `racine` : le dépôt · `dossier` : un dossier vide · `sabotage` : un nom de SABOTAGES, ou None.
    ④ CONDITIONS D'ENTRÉE — racine/programmes existe.
    ⑤ SORTIE — UNE valeur : None, ou le motif d'échec (texte). [rend: 1]
    ⑥ TRAITEMENT — copier programmes/ ; créer donnees/ et temoins/ et y lier chaque entrée ; lier les seuls témoins
      des 20 ans d'archives/ (10-12-2026) ; recopier le registre des
      stratégies (C7 l'écrit) ; remplacer le texte visé s'il figure exactement une fois.
    ⑦ UNITÉ — — ⑧ POURQUOI — Ne jamais écrire dans le dépôt éprouvé ; `trouver` (os.walk) ne suit pas un dossier lié.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit sous `dossier`. ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(dossier, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    for d in ("donnees", "temoins", "gouvernance"):
        if os.path.isdir(os.path.join(racine, d)):
            os.makedirs(os.path.join(dossier, d))
            for e in os.listdir(os.path.join(racine, d)):
                if d + "/" + e == REGISTRE_DES_STRATEGIES:
                    shutil.copyfile(os.path.join(racine, d, e), os.path.join(dossier, d, e))
                else:
                    os.symlink(os.path.join(racine, d, e), os.path.join(dossier, d, e))
    # 10-12-2026 (A-1382) : le témoin que lit C1 (le premier de CONTRATS.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_
    # SORTIES) est en archives/ depuis le lot M2 (03-12-2026) ; sans lui, C1 à C5, C7 et C8 rougissaient par
    # FileNotFoundError, avant toute garde. Seuls les témoins des 20 ans archivés sont reliés, fichier par fichier :
    # relier tout archives/ donnerait à `trouver` (os.walk) d'anciens REFERENTIEL_VALEURS ou registres.
    if os.path.isdir(os.path.join(racine, "archives")):
        os.makedirs(os.path.join(dossier, "archives"), exist_ok=True)
        for e in os.listdir(os.path.join(racine, "archives")):
            if e.startswith("TEMOIN_VINGT_ANS_"):
                os.symlink(os.path.join(racine, "archives", e), os.path.join(dossier, "archives", e))
    if sabotage:
        f, a, b, _ = SABOTAGES[sabotage]
        p = os.path.join(dossier, f)
        t = open(p, encoding="utf-8").read()
        if t.count(a) != 1:
            return "cible du sabotage %s trouvée %d fois (une attendue)" % (sabotage, t.count(a))
        open(p, "w", encoding="utf-8").write(t.replace(a, b))
    return None


def univers_ecrit_d_avant(racine, J, fiche):
    """Rend la fiche avec un univers ÉCRIT : elle-même, ou, si elle porte « COMPOSITION DU JOUR », les valeurs d'aujourd'hui.

    ① RÔLE — Garder à C8 son sujet (la garde d'un univers ÉCRIT, sur la vraie ligne d'IND-001-RETEST) depuis que la
      fiche porte le mot (lot UNIVERS2, 02-12-2026, A-780 ; permis par A-776).
    ② CONTEXTE D'APPEL — C8 de `cas`.
    ③ ENTRÉE — `racine` : la racine de travail · `J` : le juge chargé · `fiche` : la dernière ligne d'IND-001-RETEST.
    ④ CONDITIONS D'ENTRÉE — Un référentiel des valeurs trouvé par `J.trouver(racine, "REFERENTIEL_VALEURS")`.
    ⑤ SORTIE — UNE valeur : `fiche` telle quelle si son univers est écrit ; sinon une copie dont l'univers est la liste
      des mnémoniques du référentiel non marqués hors univers, dans son ordre — ce que la fiche portait avant le
      02-12-2026 (39 codes, identiques au caractère près, mesuré le 02-12-2026).
      [rend: 1]
    ⑥ TRAITEMENT — `J.est_la_composition_du_jour` (R-708) ; lecture du référentiel.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — C8 compare M à un compte indépendant pour un univers écrit ; le mot y est refusé (c'est le sujet du
      dernier geste de C8).
    ⑨ CE QUI CLOCHE — Même geste que tests/EPREUVES_DU_JUGE_PAR_LE_LECTEUR_Mar_27-10-2026.py (épreuves autonomes, pas
      de module commun).
    ⑩ EFFET — Lit le référentiel.
    ⑪ TERMINAISON — Rend la main, ou lève (référentiel introuvable).
      [sort: non]
    """
    if not J.est_la_composition_du_jour(fiche["univers"]):
        return fiche
    f_ref = J.trouver(racine, "REFERENTIEL_VALEURS")
    lignes = [l for l in open(f_ref, encoding="utf-8-sig") if not l.startswith("#")]
    codes = [(r.get("mnemonique") or "").strip() for r in csv.DictReader(lignes)
             if (r.get("mnemonique") or "").strip() and not (r.get("hors_univers") or "").strip()]
    return dict(fiche, univers=",".join(codes))


def compte_independant(dossier, univers_ecrit=None):
    """Recompte M sans le juge : la seconde écriture, voulue, qui confronte la garde.

    ① RÔLE — La valeur attendue de C1 (composition du jour) et de C8 (univers écrit).
    ② CONTEXTE D'APPEL — `cas`.
    ③ ENTRÉE — `dossier` : la racine de travail · `univers_ecrit` : None pour la composition du jour, sinon l'ensemble
      des mnémoniques écrits d'une fiche.
    ④ CONDITIONS D'ENTRÉE — Les tables d'identité et de passages, le calendrier, le témoin des 20 ans sous `dossier`.
    ⑤ SORTIE — DEUX valeurs : M sur REGARD ; le total des séances × sociétés de la composition sur REGARD. [rend: 2]
    ⑥ TRAITEMENT — Tables lues par le module csv ; séances par le calendrier ; barres par `LIRE_LES_COURS.lire` BRUT
      (mnémonique → dates, sans la courbe ni la table des mnémoniques du juge). Composition du jour : une séance de
      présence manque si aucun mnémonique de la société n'a de barre ce jour ; une société qui a un mnémonique hors
      univers pour un autre motif qu'une sortie et aucun autre mnémonique avec une barre (ArcelorMittal : MT ; LOR et MTP
      sans barre) est ÉCARTÉE du manque — depuis le 10-12-2026,
      A-1383, décision de Jean-Luc de 19h17 : exclusion décidée (A-410), pas donnée manquante — mais reste au total. Univers écrit : M = présence des sociétés sorties dont aucun
      mnémonique n'est écrit.
    ⑦ UNITÉ — Des séances × sociétés. ⑧ POURQUOI — R-708 vaut pour le code livré, pas pour la preuve.
    ⑨ CE QUI CLOCHE — Le calendrier est celui du lecteur : une faute du calendrier serait commune aux deux comptes.
    ⑩ EFFET — Lit des fichiers. ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    sys.path.insert(0, os.path.join(dossier, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    import importlib.util
    sp = importlib.util.spec_from_file_location("lec_indep", os.path.join(dossier, "programmes", "LIRE_LES_COURS.py"))
    lec = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(lec)
    si = os.path.join(dossier, "donnees", "sources_indice")
    ident = list(csv.DictReader(open(os.path.join(si, "IDENTITES_DES_SOCIETES.csv"), encoding="utf-8-sig")))
    pas = list(csv.DictReader(open(os.path.join(si, "PASSAGES_DANS_LE_CAC40.csv"), encoding="utf-8-sig")))
    sc = lec.CAL.lire_les_seances(dossier)
    seances = [d.isoformat() for d, _ in lec.CAL.seances_entre(lec.CAL._date_stricte(REGARD[0]),
                                                                lec.CAL._date_stricte(REGARD[1]), sc)]
    c = lec.lire(dossier, C.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES[0])
    barres = {m.upper(): {d.isoformat() for d in b} for m, b in c["barres"].items()}
    decision = {m.upper() for m, motif in c["hors_univers"].items() if motif and m not in c.get("sorties", ())}
    numeros = {}
    for r in ident:
        s = numeros.setdefault(r["numero"], {"isin": set(), "mn": set(), "ouverte": False})
        s["isin"].add(r["isin"])
        s["ouverte"] |= not r["fin"]
        if r["mnemonique"].strip() and r["mnemonique"].strip() != "non trouvé":
            s["mn"].add(r["mnemonique"].strip().upper())
    m_total = total = 0
    for s in numeros.values():
        jours = {d for p in pas if p["isin_bnains"] in s["isin"] for d in seances
                 if p["premiere_seance"] <= d <= (p["derniere_seance"] or "9999")}
        total += len(jours)
        if univers_ecrit is None:
            jouables = s["mn"] - decision
            # A-1383 (10-12-2026) : écartée par décision (A-410), hors du manque — la société a un mnémonique hors
            # univers par décision (MT) et aucun autre qui ait une barre dans le témoin (LOR, MTP : aucune). Écrit
            # sans le juge ; mesuré le 10-12-2026, ancien témoin, fenêtre 2000-2023 : 30 396 − 4 842 = 25 554.
            if s["mn"] & decision and not any(barres.get(m) for m in jouables):
                continue
            m_total += sum(1 for d in jours if not any(d in barres.get(m, ()) for m in jouables))
        elif not s["ouverte"] and not (s["mn"] & univers_ecrit):
            m_total += len(jours)
    return m_total, total


def cas(dossier):
    """Joue les cas C1 à C8 dans ce processus ; imprime une ligne par cas.

    ① RÔLE — Le corps des épreuves. ② CONTEXTE D'APPEL — `main`, dans un processus fils (`--cas`).
    ③ ENTRÉE — `dossier` : la racine de travail. ④ CONDITIONS D'ENTRÉE — Celles du programme.
    ⑤ SORTIE — Rien ; imprime « VERT|ROUGE <cas> — <détail> ». [rend: rien]
    ⑥ TRAITEMENT — Charger le juge et le contrat de `dossier`, lire le témoin et le maître, jouer les huit cas, chacun
      protégé (une exception rougit le cas sans arrêter les autres).
    ⑦ UNITÉ — — ⑧ POURQUOI — Un processus neuf par passage : les modules ne se mélangent pas entre sabotages.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — C7 écrit le registre recopié et la fin du contrat copié sous `dossier`, et lance
      le juge.
    ⑪ TERMINAISON — Rend la main ; C7 attend le juge au plus 600 s.
      [sort: non]
    """
    sys.path.insert(0, os.path.join(dossier, "programmes"))
    import JUGE_DES_STRATEGIES as J
    import CONTRATS_DES_FICHIERS as C
    fiche = C.fiches_du_registre(J.trouver(dossier, C.NOM_DU_REGISTRE_DES_STRATEGIES))[FICHE]
    compo = dict(fiche, univers=" Composition du jour ")      # la VRAIE ligne (R-732), univers changé, casse mêlée
    mnemo = J.table_mnemoniques(J.trouver(dossier, "REFERENTIEL_VALEURS"))
    temoin = C.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES[0]
    etat = {}

    def un(nom, f):
        try:
            ok, detail = f()
        except Exception as e:   # une exception est un rouge, jamais un arrêt de l'épreuve
            ok, detail = False, "%s : %s" % (type(e).__name__, e)
        print("%s %s — %s" % ("VERT " if ok else "ROUGE", nom, detail), flush=True)

    def lecture_temoin():
        if "t" not in etat:
            etat["t"] = J.lire_par_le_lecteur(dossier, temoin, mnemo)
        return etat["t"]

    def c1():
        """C1 — la vraie ligne d'IND-001-RETEST, composition du jour : la garde dit M et sa part

        ① RÔLE — C1 — la vraie ligne d'IND-001-RETEST, composition du jour : la garde dit M et sa part
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — garde et mesure sur le témoin [0] ; confronter au compte indépendant ; exiger le refus et la part dans la ligne.
        ⑦ UNITÉ — Des séances × sociétés, des clés de valeurs.
        ⑧ POURQUOI — R-732 et A-780 : M dit, jamais tu ni inventé.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        cours, lec = lecture_temoin()
        att, tot = compte_independant(dossier)
        ligne, refus = J.garde_composition(dossier, compo, REGARD, None, cours, mnemo, lec)
        r = J.composition_sans_cours(dossier, cours, lec, mnemo, *REGARD)
        ok = (r[0] == att > 0 and r[3] == tot and r[1] == r[0] and "REFUSEE (garde M, composition du jour" in refus
              and ("M = %d " % att) in ligne and "Dexia" in ligne and "ArcelorMittal écartée (A-410)" in ligne
              and ("%.2f %%" % (100.0 * att / tot)) in ligne)
        return ok, "garde M = %d sur %d (%.2f %%) · compte indépendant %d sur %d · refus %s" % (
            r[0], r[3], 100.0 * r[0] / r[3], att, tot, "dit" if refus else "ABSENT")

    def c2():
        """C2 — sans les cours, la garde refuse au lieu de deviner

        ① RÔLE — C2 — sans les cours, la garde refuse au lieu de deviner
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — appeler la garde sans cours ; exiger un refus « ne se mesure pas ».
        ⑦ UNITÉ — Des séances × sociétés, des clés de valeurs.
        ⑧ POURQUOI — R-734 : ce qui ne se mesure pas refuse.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        cours, lec = lecture_temoin()
        l1, r1 = J.garde_composition(dossier, compo, REGARD)        # sans les cours : la garde ne devine pas
        return (l1 == "" and "ne se mesure pas" in r1), "sans cours : %r" % r1[:90]

    def c3():
        """C3 — valeurs jouées : la lecture exigée, ArcelorMittal écartée, le mot seul

        ① RÔLE — C3 — valeurs jouées : la lecture exigée, ArcelorMittal écartée, le mot seul
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — `valeurs_jouees` avec et sans lecture ; mot mêlé ; univers écrit.
        ⑦ UNITÉ — Des séances × sociétés, des clés de valeurs.
        ⑧ POURQUOI — A-410 et B3 : la liste vient de la lecture du fichier jugé.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        cours, lec = lecture_temoin()
        u, inc = J.valeurs_jouees(compo, cours, mnemo, lec)
        dits = []
        for lecture in (None, {"composition": True, "passages": {}, "trous": {}}):
            try:
                J.valeurs_jouees(compo, cours, mnemo, lecture)
                dits.append("accepté")
            except ValueError:
                dits.append("refusé")
        try:
            J.est_la_composition_du_jour(C.UNIVERS_COMPOSITION_DU_JOUR + ",UG")
            dits.append("mêlé accepté")
        except ValueError:
            dits.append("mêlé refusé")
        ecrit = J.valeurs_jouees(dict(fiche, univers="TTE,ZZZ"), cours, mnemo, lec)
        ok = (not inc and "ARCELORMITTAL" not in u and len(u) > 39 and all(lec["passages"][v] for v in u)
              and dits == ["refusé", "refusé", "mêlé refusé"] and ecrit == (["TOTALENERGIES"], ["ZZZ"]))
        return ok, "%d valeurs jouées, ArcelorMittal %s · %s · écrit %s" % (
            len(u), "absente" if "ARCELORMITTAL" not in u else "PRÉSENTE", dits, ecrit)

    def c4():
        """C4 — aucune voie par fiche (A-1387) : sans figé commun, IND-001-RETEST est refusée, même « dérogée » en mémoire

        ① RÔLE — Prouver qu'aucune dérogation par fiche n'est lue : la table supprimée, remise en mémoire avec un M
          immense pour IND-001-RETEST, ne change rien ; avec le figé commun, la vraie ligne est acceptée (« INCLUS »).
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — ① sur le témoin en vigueur, garde avec le figé déclaré : refus vide, « INCLUS » · ② déclaration retirée EN MÉMOIRE et
          ancienne table remise EN MÉMOIRE ({IND-001-RETEST : (texte, 10**9)}) : refus « MANQUE FIGE NON DECLARE » ·
          ③ rétablir.
        ⑦ UNITÉ — Des séances × sociétés.
        ⑧ POURQUOI — A-1387 (Jean-Luc, 10-12-2026 à 23h21, « 1 » à « On supprime l'exception, pour qu'IND-001 suive
          la même règle que les autres ? ») : une règle avec une exception n'est plus une règle (R-708 : deux voies
          d'acceptation divergent). Avant, C4 éprouvait les formes de la dérogation.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Modifie le contrat chargé en mémoire, puis le rétablit.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        # le témoin EN VIGUEUR (le dernier déclaré), celui du figé commun ; `lecture_temoin` lit le premier, exprès
        cours, lec = J.lire_par_le_lecteur(dossier, C.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES[-1], mnemo)
        ligne, accepte = J.garde_composition(dossier, compo, REGARD, None, cours, mnemo, lec)
        decl = C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR
        C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR = None
        C.COMPOSITIONS_DU_JOUR_ACCEPTEES_SUR_LE_REGARD_UNIQUE = {FICHE: ("épreuve, pas une décision", 10 ** 9)}
        try:
            refus = J.garde_composition(dossier, compo, REGARD, None, cours, mnemo, lec)[1]
        finally:
            C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR = decl
            del C.COMPOSITIONS_DU_JOUR_ACCEPTEES_SUR_LE_REGARD_UNIQUE
        ok = (compo["id"] == FICHE and accepte == "" and "INCLUS dans le manque figé" in ligne
              and "MANQUE FIGE NON DECLARE" in refus and "A-1387" in refus)
        return ok, "figé déclaré : %s · sans figé, dérogation en mémoire : %r" % (
            "accepté, INCLUS" if accepte == "" and "INCLUS" in ligne else repr(accepte[-60:]), refus[-90:])

    def c5():
        """C5 — les trous non expliqués se lisent sur les valeurs de la composition

        ① RÔLE — C5 — les trous non expliqués se lisent sur les valeurs de la composition
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — `trous_non_expliques` sur la fiche composition ; ses clés ⊆ valeurs jouées.
        ⑦ UNITÉ — Des séances × sociétés, des clés de valeurs.
        ⑧ POURQUOI — R-111 : chaque trou est signalé sur ce qui est joué.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        cours, lec = lecture_temoin()
        nx = J.trous_non_expliques(compo, lec, mnemo, REGARD)
        cles = {x[0] for x in nx}
        return (cles <= set(J.valeurs_jouees(compo, cours, mnemo, lec)[0]) and len(cles) > 0), \
            "trous non expliqués sur %d valeurs jouées, toutes de la composition" % len(cles)

    def c6():
        """C6 — vrai maître, signal fabriqué : aucun achat hors de l'indice

        ① RÔLE — C6 — vrai maître, signal fabriqué : aucun achat hors de l'indice
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — jouer une fiche d'épreuve (autre identifiant, 2024-2026) avec un signal une séance sur sept ; aucun achat hors de l'indice, ni ArcelorMittal.
        ⑦ UNITÉ — Des séances × sociétés, des clés de valeurs.
        ⑧ POURQUOI — A-780 : acheter seulement dans l'indice ; regard unique : hors de la fenêtre.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        # le VRAI maître (2024 et après, hors de la fenêtre) ; signal FABRIQUÉ, une séance sur sept — jamais le RSI
        cours, lec = J.lire_par_le_lecteur(dossier, os.path.join("donnees", "cours_maitre.csv"), mnemo)
        pos = J.charger_module(os.path.join(dossier, "programmes", "MODULE_POSITIONS.py"), "pos_compo")
        sig = J.SignalNomme(lambda s: [{"i": k} for k in range(0, len(s), 7)], {}, "épreuve : une séance sur sept")
        # une fiche d'ÉPREUVE (autre identifiant, période 2024-2026 hors de la fenêtre) : les 30 % d'IND-001-RETEST ne
        # sont pas touchés ; seuils et durée de la vraie ligne
        f6 = dict(compo, id="EPREUVE-COMPOSITION-DU-JOUR", periode="2024-01-02 -> 2026-10-30", quand_jouer="")
        ops, inc = J.jouer(f6, cours, mnemo, sig, pos, periode=("2024-01-02", "2026-10-30"), lecture=lec)
        hors = [(o["valeur"], o["date_entree"]) for o in ops if not J.dans_l_indice(lec["passages"][o["valeur"]],
                                                                                    o["date_entree"])]
        mt = [o for o in ops if o["valeur"] == "ARCELORMITTAL"]
        eif = sorted(o["date_entree"] for o in ops if o["valeur"] == "EIFFAGE")
        ok = ops and not inc and not hors and not mt and (not eif or eif[0] >= "2025-12-22")
        return ok, "%d opérations · achats hors de l'indice %d %s · ArcelorMittal %d · Eiffage première entrée %s" % (
            len(ops), len(hors), hors[:2], len(mt), eif[0] if eif else "aucune")

    def c7():
        """C7 — le juge de bout en bout s'arrête à la garde M, avant tout jeu

        ① RÔLE — C7 — le juge de bout en bout s'arrête à la garde M, avant tout jeu
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — recopier le registre avec le mot ; retirer la décision qui fige M de la copie du contrat ; lancer le juge sur le témoin [0] ; exiger code 1 et le refus de la garde M.
        ⑦ UNITÉ — Des séances × sociétés, des clés de valeurs.
        ⑧ POURQUOI — Regard unique : le juge ne doit jamais dépasser la garde M ici (lot UNIVERS, 02-12-2026 : sous S7, il la dépassait).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit le registre et la fin du contrat de la copie ; lance un processus.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        reg = os.path.join(dossier, *REGISTRE_DES_STRATEGIES.split("/"))
        with open(reg, encoding="utf-8", newline="") as h:
            texte = h.read()
        entete = [l for l in texte.splitlines() if l.startswith("#")]
        lignes = list(csv.DictReader([l for l in texte.splitlines(True) if not l.startswith("#")]))
        champs = list(lignes[0].keys())
        for r in lignes:
            if r["id"] == FICHE:
                r["univers"] = C.UNIVERS_COMPOSITION_DU_JOUR
        with open(reg, "w", encoding="utf-8", newline="") as h:
            for l in entete:
                h.write(l + "\n")
            w = csv.DictWriter(h, fieldnames=champs, lineterminator="\n")
            w.writeheader()
            w.writerows(lignes)
        # REGARD UNIQUE (lot UNIVERS, 02-12-2026 ; recalé le 10-12-2026, A-1387) : le manque d'IND-001-RETEST est
        # INCLUS dans le figé commun, la garde l'accepterait et le juge irait jusqu'au registre des essais. La
        # DÉCLARATION du figé est donc RETIRÉE de la copie avant de lancer le juge : C7 éprouve l'arrêt à la garde M
        # (« MANQUE FIGE NON DECLARE »), jamais un jeu. (Avant A-1387 : la ligne propre d'IND-001 était retirée.)
        with open(os.path.join(dossier, "programmes", "CONTRATS_DES_FICHIERS.py"), "a", encoding="utf-8") as h:
            h.write("\nMANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR = None\n")
        p = subprocess.run([sys.executable, "-I", "-B", os.path.join(dossier, JUGE), dossier, FICHE,
                            "--cours=" + temoin], capture_output=True, text=True, timeout=600)
        out = p.stdout + p.stderr
        att, tot = compte_independant(dossier)
        # le juge garde toute la période de la fiche (jusqu'au 2026-10-30) : la part de la FENÊTRE est confrontée
        ok = (p.returncode == 1 and "COMPOSITION DU JOUR (garde M) : M = " in out and ("dont %d sur %d " % (att, tot)) in out
              and "REFUSEE (garde M, composition du jour" in out and "RegardNonInscrit" not in out
              and " operations . " not in out.split("=== " + FICHE)[-1])
        bout = [l.strip()[:110] for l in out.splitlines() if "garde M" in l or "ARRET" in l]
        return ok, "juge de bout en bout : code %d · %s" % (p.returncode, " | ".join(bout)[:300])

    def c8():
        """C8 — univers écrit : la garde d'avant, inchangée

        ① RÔLE — C8 — univers écrit : la garde d'avant, inchangée
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — `composition_hors_univers` avec et sans UG ; le mot refusé.
        ⑦ UNITÉ — Des séances × sociétés, des clés de valeurs.
        ⑧ POURQUOI — Non-régression de la garde d'un univers écrit.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        # (lot UNIVERS2, 02-12-2026) la vraie fiche porte désormais le mot : l'univers ÉCRIT est celui qu'elle portait
        ecrit = univers_ecrit_d_avant(dossier, J, fiche)
        r = J.composition_hors_univers(dossier, ecrit, *REGARD)
        att, _ = compte_independant(dossier, set(J.mnemoniques_de_l_univers(ecrit["univers"])))
        avec_ug = dict(ecrit, univers=ecrit["univers"] + ",UG")        # Peugeot S.A., sortie, écrite dans l'univers
        r2 = J.composition_hors_univers(dossier, avec_ug, *REGARD)
        att2, _ = compte_independant(dossier, set(J.mnemoniques_de_l_univers(avec_ug["univers"])))
        try:
            J.composition_hors_univers(dossier, compo, *REGARD)
            mot = "accepté"
        except ValueError:
            mot = "refusé"
        return (r[0] == att > r2[0] == att2 > 0 and mot == "refusé"), \
            "univers écrit : M = %d (indépendant %d) · avec UG : %d (indépendant %d) · mot %s" % (r[0], att, r2[0], att2, mot)

    for nom, f in (("C1 la vraie ligne d'IND-001-RETEST, composition du jour : la garde dit M et sa part", c1),
                   ("C2 sans les cours, la garde refuse au lieu de deviner", c2),
                   ("C3 valeurs jouées : la lecture exigée, ArcelorMittal écartée, le mot seul", c3),
                   ("C4 aucune voie par fiche : sans figé commun, IND-001 refusée (A-1387)", c4),
                   ("C5 les trous non expliqués se lisent sur les valeurs de la composition", c5),
                   ("C6 vrai maître, signal fabriqué : aucun achat hors de l'indice", c6),
                   ("C7 le juge de bout en bout s'arrête à la garde M, avant tout jeu", c7),
                   ("C8 univers écrit : la garde d'avant, inchangée", c8)):
        un(nom, f)


def passage(racine, sabotage):
    """Un passage : racine de travail, sabotage, cas dans un processus neuf ; rend les rouges.

    ① RÔLE — Isoler chaque passage. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `racine`, `sabotage` (nom ou None).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des cas rouges, ou None si le passage n'a pas pu tourner ; le texte du fils.
      [rend: 2]
    ⑥ TRAITEMENT — `preparer`, puis le fils `--cas`, délai 900 s ; il doit imprimer les huit cas.
    ⑦ UNITÉ — Des secondes (délai). ⑧ POURQUOI — R-734 : un passage qui n'a pas tourné ne passe jamais pour vert.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit puis efface un dossier temporaire.
    ⑪ TERMINAISON — Rend la main ; le fils peut être arrêté au délai (rendu None).
      [sort: non]
    """
    d = tempfile.mkdtemp(prefix="univers_")
    try:
        motif = preparer(racine, d, sabotage)
        if motif:
            return None, motif
        try:
            p = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), "--cas", d],
                               capture_output=True, text=True, timeout=900)
        except subprocess.TimeoutExpired:
            return None, "délai dépassé"
        lignes = [l for l in p.stdout.splitlines() if l.startswith(("VERT ", "ROUGE"))]
        if len(lignes) != NOMS_DES_CAS:
            return None, p.stdout + p.stderr
        return [l for l in lignes if l.startswith("ROUGE")], p.stdout
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main(argv):
    """Lit la ligne de commande, joue Z0 et les sabotages, rend le code.

    ① RÔLE — Le chef d'orchestre. ② CONTEXTE D'APPEL — Le shell. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — Une racine qui porte programmes/.
    ⑤ SORTIE — UNE valeur : le code 0, 1 ou 2. [rend: 1]
    ⑥ TRAITEMENT — Z0 ; puis chaque sabotage demandé ; un sabotage sans rouge est un défaut de l'épreuve.
    ⑦ UNITÉ — — ⑧ POURQUOI — Une épreuve qui reste verte quand on retire ce qu'elle teste n'est pas une preuve.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Imprime. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if len(argv) >= 3 and argv[1] == "--cas":
        cas(argv[2])
        return 0
    args = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(args) != 1 or not os.path.isdir(os.path.join(args[0], "programmes")):
        print("usage : EPREUVES_DE_LA_COMPOSITION_DU_JOUR <racine> [--saboter[=S1,...]] — racine sans programmes/")
        return 2
    racine = os.path.abspath(args[0])
    voulus = []
    for o in opts:
        if o == "--saboter":
            voulus = sorted(SABOTAGES)
        elif o.startswith("--saboter="):
            voulus = [x for x in o.split("=", 1)[1].split(",") if x]
            if any(x not in SABOTAGES for x in voulus):
                print("sabotage inconnu : %s" % voulus)
                return 2
        else:
            print("option inconnue : %s" % o)
            return 2
    rouges, texte = passage(racine, None)
    if rouges is None:
        print("Z0 N'A PAS PU TOURNER :\n" + texte[-3000:])
        return 2
    print("== Z0 programme tel quel : %d cas rouge(s)" % len(rouges))
    print("\n".join("   " + l for l in texte.splitlines() if l.startswith(("VERT ", "ROUGE"))))
    code = 1 if rouges else 0
    sans_effet = []
    for s in voulus:
        r, texte = passage(racine, s)
        if r is None:
            print("== %s N'A PAS PU TOURNER : %s" % (s, texte[-800:]))
            return 2
        print("== %s %s : %d cas rouge(s) %s" % (s, SABOTAGES[s][3], len(r), [x.split(" — ")[0][6:9] for x in r]),
              flush=True)
        if not r:
            sans_effet.append(s)
    if voulus:
        print("sabotages sans effet : %s" % sans_effet)
    code = 1 if (code or sans_effet) else 0
    print("VERDICT : %s" % ("tout est conforme" if code == 0 else "NON CONFORME"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
