#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Épreuves du manque figé de la composition du jour et de la garde M qui le lit (A-1382 ①②, 10-12-2026).

Simulation uniquement, jamais d'ordre réel.

① RÔLE — Prouver que le figé est fabriqué par la fonction de la garde, sur le témoin des 20 ans en vigueur ; que la
  garde M accepte le manque d'une fiche « composition du jour » NEUVE s'il est inclus dans le figé ; qu'elle refuse,
  avec un motif nommé, une séance ou une société hors du figé, un figé modifié, un figé d'un autre témoin ; que la
  vraie ligne d'IND-001-RETEST suit la règle commune, sans dérogation (A-1387) ; qu'ArcelorMittal est écartée et dite (A-1383) ; que le programme qui refait le figé REFUSE un nouveau figé non inclus dans l'ancien, sauf décision écrite au BACKLOG (F12, A-1382 ② : le manque « ne fait que diminuer ») ; et que chaque geste mord quand on le retire (sabotages).
② CONTEXTE D'APPEL — À la main, ou par le relecteur :
  `python3 -I -B tests/EPREUVES_DU_MANQUE_FIGE_Jeu_10-12-2026.py <racine> [--saboter[=SA,SB,...]]`. Sans --saboter :
  le programme tel quel (Z0). Avec --saboter : Z0, puis chaque sabotage, chacun dans une copie et un processus neufs.
③ ENTRÉE — `<racine>` : la racine d'un dépôt (un clone) qui porte programmes/, donnees/, temoins/ et gouvernance/.
④ CONDITIONS D'ENTRÉE — La racine porte la VRAIE ligne d'IND-001-RETEST au registre, le témoin des 20 ans en vigueur
  (le dernier de CONTRATS.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES) et le figé déclaré au contrat. Rien
  n'est écrit dans la racine : programmes/ est copié, donnees/, temoins/ et gouvernance/ reliés entrée par entrée.
⑤ SORTIE — Un code de sortie : 0 si Z0 est vert et que chaque sabotage demandé fait rougir au moins un cas ; 1 sinon ;
  2 si l'épreuve n'a pas pu tourner (racine sans programmes, sabotage introuvable, processus fils sans verdict) — R-734.
  [rend: rien]
⑥ TRAITEMENT — ① copier, relier ; ② appliquer le sabotage (un texte présent UNE fois, sinon code 2) ; ③ lancer les cas
  F1 à F13 dans un processus neuf (`--cas`) ; ④ relever les rouges ; ⑤ dire, pour chaque sabotage, les cas qui mordent.
⑦ UNITÉ — Des séances × sociétés.
⑧ POURQUOI — R-731 : tout code écrit passe des épreuves avec sabotages, sur de vraies données ; R-732 : un cas au moins
  vient d'une vraie ligne (F1 : la ligne d'IND-001-RETEST au registre, univers « composition du jour », sous un
  identifiant NEUF, celui d'une fiche factice du test d'arrivée). A-1382 ② (décision de Jean-Luc du 10-12-2026 à
  19h07) : une seule tolérance, figée, pour toutes les stratégies ; si le manque grandit, refus. A-1383 (décision de
  Jean-Luc du 10-12-2026 à 19h17) : ArcelorMittal (A-410) est une exclusion décidée, hors du manque, dite au verdict.
⑨ CE QUI CLOCHE — REGARD UNIQUE : seule la garde est appelée (aucune stratégie jouée sur 2000-2023). Les figés
  altérés de F3 à F6 sont posés dans le contrat CHARGÉ en mémoire (chemin et empreinte), jamais dans le fichier du
  contrat. Le juge de bout en bout et la moulinette ne sont pas lancés ici (test d'arrivée : épreuve longue, à part).
⑩ EFFET — Écrit dans un dossier temporaire, effacé à la fin. Lit la racine.
⑪ TERMINAISON — Sort par sys.exit. Chaque processus fils a un délai de 900 s ; au-delà : code 2.
  [sort: oui]
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

JUGE = os.path.join("programmes", "JUGE_DES_STRATEGIES.py")
FIGER = os.path.join("programmes", "FIGER_LE_MANQUE_DE_LA_COMPOSITION.py")
FICHE = "IND-001-RETEST"
NEUVE = "ARRIVEE-FACTICE-COMPO-E01-0001"
REGLAGE = ("2000-01-03", "2018-09-13")      # la fenêtre du test d'arrivée (ANALYSE_GARDE_M, § 3)
REGARD = ("2000-01-03", "2023-12-29")
APRES = ("2024-01-02", "2026-11-11")
SABOTAGES = {
    # nom : (fichier, texte visé, remplacement, ce que le sabotage retire)
    "SA": (JUGE, "        hors = [d for d in dans if d not in permis[k]]\n", "        hors = []\n",
           "une séance hors du figé n'est plus vue"),
    "SB": (JUGE, "        if k not in permis:\n", "        if k not in permis:\n            continue\n",
           "une société hors du figé n'est plus vue"),
    "SC": (JUGE, "    if not lu or lu != fige[\"sha256_du_temoin\"]:\n", "    if False:\n",
           "l'empreinte du témoin lu n'est plus confrontée au figé"),
    "SD": (JUGE, "    if _hl.sha256(octets).hexdigest() != decl[\"sha256\"]:\n", "    if False:\n",
           "l'empreinte du figé n'est plus confrontée au contrat"),
    "SE": (JUGE, "        if not hors_fige:\n            return ligne + \" — \" + dit_fige, \"\"\n",
           "        if False:\n            return ligne + \" — \" + dit_fige, \"\"\n",
           "la garde ne lit plus le figé (retour à une ligne par fiche)"),
    "SF": (FIGER, "\"seances\": s[\"manque\"]}", "\"seances\": s[\"manque\"][1:]}",
           "le programme du figé perd une séance par société"),
    "SH": (JUGE, "        ecartee = bool(toutes & hors_decision and not cles)\n", "        ecartee = False\n",
           "ArcelorMittal redevient une donnée manquante (A-1383 défait)"),
    "SI": (JUGE, "        return ligne, (\"    REFUSEE (garde M, composition du jour, regard unique) : %d seance(s) x societe(s) de la \"\n                       \"composition sans cours dans la fenetre du regard unique (%.2f %% de %d), HORS DU MANQUE \"\n",
           "        if fiche.get(\"id\") == \"IND-001-RETEST\":\n            return ligne, \"\"\n        return ligne, (\"    REFUSEE (garde M, composition du jour, regard unique) : %d seance(s) x societe(s) de la \"\n                       \"composition sans cours dans la fenetre du regard unique (%.2f %% de %d), HORS DU MANQUE \"\n",
           "la dérogation d'IND-001-RETEST revient (A-1387 défait)"),
    "SJ": (JUGE, "        causes = {d: next((natures[(m, d)] for m in sorted(s[\"mnemoniques\"]) if (m, d) in natures), NON_CLASSE)\n",
           "        causes = {d: NON_CLASSE\n",
           "la garde ne lit plus la table des causes : tout est « non classé »"),
    "SK": (JUGE, "                   \"natures\": {(m.upper(), iso(d)): n for (m, d), (n, _) in c[\"natures\"].items()}}",
           "                   \"natures\": {}}",
           "la lecture ne transmet plus les natures du lecteur à la garde"),
    # 11-12-2026, superviseur R-759, non bloquant n°1 : le figé refait ne fait que diminuer (A-1382 ②)
    "SL": (FIGER, "    if ajouts:\n", "    if False:\n",
           "le programme du figé écrit un figé plus grand que l'ancien sans rien dire"),
    "SM": (FIGER, "                    if (s[\"cle\"], d) not in ancien)", "                    if False)",
           "la confrontation à l'ancien figé ne voit plus aucun ajout"),
    "SN": (FIGER, "        if not decision_ecrite(racine, decision):\n", "        if False:\n",
           "une décision nommée sans ligne au BACKLOG suffit à agrandir"),
    # P5-2 (relu préparatoire 5, 12-12-2026) : la forme explicite en TÊTE de case, et non n'importe où ; l'ancienne
    # condition lâche (P-3) remise
    "SP3A": (FIGER, "                       and re.match(FORME_DE_LA_DECISION_D_AGRANDIR, ligne[len(debut):]) is not None   # P5-2",
             "                       and re.search(FORME_DE_LA_DECISION_D_AGRANDIR, ligne) is not None   # P5-2",
             "la forme de la décision cherchée n'importe où dans la ligne (P5-2)"),
    "SP3B": (FIGER, "                       and re.match(FORME_DE_LA_DECISION_D_AGRANDIR, ligne[len(debut):]) is not None   # P5-2",
             "                       and (\"manque figé\" in ligne or \"R-519\" in ligne) and re.search(r\"Jean-Luc[^|«»]{0,120}«[^»]+»\", ligne) is not None",
             "l'ancienne condition lâche de P-3 (« R-519 » et « Jean-Luc « … » » n'importe où) : A-1394, A-1396, A-1400 acceptées (P5-2)"),
    "SG": (JUGE, "                   \"fichier\": chemin, \"sha256\": empreinte,\n",
           "                   \"fichier\": chemin, \"sha256\": None,\n",
           "la lecture ne dit plus l'empreinte du fichier lu"),
}


def preparer(racine, dossier, sabotage):
    """Copie les programmes, relie les données, applique un sabotage.

    ① RÔLE — Fabriquer la racine de travail d'un passage. ② CONTEXTE D'APPEL — `main`, une fois par passage.
    ③ ENTRÉE — `racine` : le dépôt · `dossier` : un dossier vide · `sabotage` : un nom de SABOTAGES, ou None.
    ④ CONDITIONS D'ENTRÉE — racine/programmes existe.
    ⑤ SORTIE — UNE valeur : None, ou le motif d'échec (texte). [rend: 1]
    ⑥ TRAITEMENT — copier programmes/ ; créer donnees/, temoins/, gouvernance/ et y lier chaque entrée ; remplacer le
      texte visé s'il figure exactement une fois.
    ⑦ UNITÉ — — ⑧ POURQUOI — Ne jamais écrire dans le dépôt éprouvé (R-752 : relancer sur une copie).
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit sous `dossier`. ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(dossier, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    # F13 (P5-2, R-732) : le VRAI BACKLOG, relié sous une racine à part (F12 écrit son BACKLOG d'épreuve à la racine)
    os.makedirs(os.path.join(dossier, "BACKLOG_REEL"))
    os.symlink(os.path.join(racine, "BACKLOG_DECISIONS.md"), os.path.join(dossier, "BACKLOG_REEL", "BACKLOG_DECISIONS.md"))
    for d in ("donnees", "temoins", "gouvernance"):
        if os.path.isdir(os.path.join(racine, d)):
            os.makedirs(os.path.join(dossier, d))
            for e in os.listdir(os.path.join(racine, d)):
                os.symlink(os.path.join(racine, d, e), os.path.join(dossier, d, e))
    if sabotage:
        f, a, b, _ = SABOTAGES[sabotage]
        p = os.path.join(dossier, f)
        t = open(p, encoding="utf-8").read()
        if t.count(a) != 1:
            return "cible du sabotage %s trouvée %d fois (une attendue)" % (sabotage, t.count(a))
        open(p, "w", encoding="utf-8").write(t.replace(a, b))
    return None


def poser_un_fige(C, dossier, contenu, nom, empreinte=None):
    """Écrit un figé d'épreuve sous `dossier` et le déclare dans le contrat CHARGÉ.

    ① RÔLE — Donner à F3-F6 un figé altéré sans toucher au fichier du contrat.
    ② CONTEXTE D'APPEL — Les cas F3 à F6.
    ③ ENTRÉE — `C` : le contrat chargé · `dossier` : la racine de travail · `contenu` : le dictionnaire du figé ·
      `nom` : le nom du fichier · `empreinte` : l'empreinte à déclarer, ou None pour celle des octets écrits.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien. [rend: rien]
    ⑥ TRAITEMENT — écrire le JSON sous dossier/epreuve_fige/ ; poser C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR.
    ⑦ UNITÉ — — ⑧ POURQUOI — Un figé altéré doit passer le contrôle d'empreinte pour éprouver l'inclusion (F3, F4, F5),
      et ne pas le passer pour éprouver l'empreinte (F6).
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit un fichier ; change le contrat en mémoire.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    os.makedirs(os.path.join(dossier, "epreuve_fige"), exist_ok=True)
    rel = "epreuve_fige/" + nom
    octets = (json.dumps(contenu, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode("utf-8")
    open(os.path.join(dossier, rel), "wb").write(octets)
    C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR = {"chemin": rel,
                                               "sha256": empreinte or hashlib.sha256(octets).hexdigest()}


def cas(dossier):
    """Joue les cas F1 à F13 dans ce processus ; imprime une ligne par cas.

    ① RÔLE — Le corps des épreuves. ② CONTEXTE D'APPEL — `main`, dans un processus fils (`--cas`).
    ③ ENTRÉE — `dossier` : la racine de travail. ④ CONDITIONS D'ENTRÉE — Celles du programme.
    ⑤ SORTIE — Rien ; imprime « VERT|ROUGE <cas> — <détail> ». [rend: rien]
    ⑥ TRAITEMENT — Charger le juge, le contrat et le programme du figé de `dossier`, lire le témoin, jouer les huit
      cas, chacun protégé (une exception rougit le cas sans arrêter les autres) ; rétablir la déclaration après chacun.
    ⑦ UNITÉ — Des séances × sociétés. ⑧ POURQUOI — Un processus neuf par passage : les modules ne se mélangent pas.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit des figés d'épreuve sous `dossier`.
    ⑪ TERMINAISON — Rend la main ; aucun appel ne peut ne pas revenir.
      [sort: non]
    """
    sys.path.insert(0, os.path.join(dossier, "programmes"))
    os.chdir(dossier)
    import CONTRATS_DES_FICHIERS as C
    import JUGE_DES_STRATEGIES as J
    import importlib.util
    sp = importlib.util.spec_from_file_location("figer_epreuve", os.path.join(dossier, FIGER))
    F = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(F)
    vraie = C.fiches_du_registre(J.trouver(dossier, C.NOM_DU_REGISTRE_DES_STRATEGIES))[FICHE]
    neuve = dict(vraie, id=NEUVE, univers=C.UNIVERS_COMPOSITION_DU_JOUR)   # VRAIE ligne (R-732), identifiant neuf
    ind = dict(vraie, univers=C.UNIVERS_COMPOSITION_DU_JOUR)
    temoin = C.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES[-1]
    mnemo = J.table_mnemoniques(J.trouver(dossier, "REFERENTIEL_VALEURS"))
    cours, lec = J.lire_par_le_lecteur(dossier, temoin, mnemo)
    decl = dict(C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR)
    reel = json.loads(open(os.path.join(dossier, decl["chemin"]), encoding="utf-8").read())
    garde = lambda f, per, l=lec: J.garde_composition(dossier, f, per, None, cours, mnemo, l)

    def un(nom, f):
        try:
            ok, detail = f()
        except Exception as e:   # une exception est un rouge, jamais un arrêt de l'épreuve
            ok, detail = False, "%s : %s" % (type(e).__name__, e)
        finally:
            C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR = dict(decl)
        print("%s %s — %s" % ("VERT " if ok else "ROUGE", nom, detail), flush=True)

    def sans(f, cle, n=None):
        """Rend une copie du figé réel où la société `cle` perd sa première séance de la fenêtre, ou toutes (n=None).

        ① RÔLE — Fabriquer le figé altéré de F3 et F4. ② CONTEXTE D'APPEL — F3, F4. ③ ENTRÉE — `f` : le figé ·
        `cle` : la clé visée · `n` : 1 pour une séance, None pour la société. ④ CONDITIONS D'ENTRÉE — `cle` est au figé.
        ⑤ SORTIE — UNE valeur : le figé altéré. [rend: 1] ⑥ TRAITEMENT — copie profonde par JSON ; retrait.
        ⑦ UNITÉ — — ⑧ POURQUOI — Un manque qui grandit d'UNE séance doit être refusé (A-1382 ②). ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main ; lève StopIteration si la clé est absente.
          [sort: non]
        """
        g = json.loads(json.dumps(f))
        s = next(x for x in g["societes"] if x["cle"] == cle)
        if n is None:
            g["societes"].remove(s)
        else:
            d = next(d for d in s["seances"] if REGLAGE[0] <= d <= REGLAGE[1])
            s["seances"].remove(d)
        return g

    def f1():
        """F1 — la vraie ligne, identifiant neuf : la garde accepte un manque inclus, sans ligne pour la fiche

        ① RÔLE — F1. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — garde sur la partie de réglage et sur 2000-2023 ; exiger refus vide, « INCLUS », M > 0, et la
          table des dérogations par fiche absente du contrat (A-1387).
        ⑦ UNITÉ — Des séances × sociétés. ⑧ POURQUOI — A-1382 ② ; R-732. ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        dits = []
        for per in (REGLAGE, REGARD):
            m = J.composition_sans_cours(dossier, cours, lec, mnemo, *per)[1]
            ligne, refus = garde(neuve, per)
            dits.append((m, refus, "INCLUS dans le manque figé" in ligne))
        ok = (not hasattr(C, "COMPOSITIONS_DU_JOUR_ACCEPTEES_SUR_LE_REGARD_UNIQUE")   # A-1387 : plus de table
              and all(m > 0 and r == "" and inc for m, r, inc in dits))
        return ok, " · ".join("M %d, refus %r, inclus %s" % (m, r[:80], inc) for m, r, inc in dits)

    def f2():
        """F2 — le figé du dépôt est celui que le programme fabrique, sur le témoin en vigueur

        ① RÔLE — F2. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — `fabriquer` (sans horodatage) = le figé déclaré (sans horodatage) ; empreinte du fichier = celle
          du contrat ; empreinte du témoin = celle de CONTRATS.FICHIERS_DE_COURS_FIGES ; total = M de
          `composition_sans_cours` sur la période du figé.
        ⑦ UNITÉ — Des séances × sociétés. ⑧ POURQUOI — R-728 : le figé est fabriqué, jamais écrit à la main.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        neuf = F.fabriquer(dossier, temoin)
        r = {k: v for k, v in reel.items() if k != "horodatage"}
        octets = open(os.path.join(dossier, decl["chemin"]), "rb").read()
        m = J.composition_sans_cours(dossier, cours, lec, mnemo, *reel["periode"])[0]
        ok = (neuf == r and hashlib.sha256(octets).hexdigest() == decl["sha256"]
              and reel["sha256_du_temoin"] == C.FICHIERS_DE_COURS_FIGES[temoin]["sha256"]
              and reel["total"] == m == sum(len(s["seances"]) for s in reel["societes"]) > 0)
        return ok, "fabriqué %s le figé · total %d · M %d · %d sociétés" % (
            "=" if neuf == r else "≠", reel["total"], m, len(reel["societes"]))

    def f3():
        """F3 — une séance de Suez retirée du figé : refus SEANCE HORS DU FIGE, pour la fiche neuve ET pour IND-001

        ① RÔLE — F3. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — figé sans la première séance de Suez (clé 43) de la partie de réglage ; garde sur la fiche
          neuve puis sur IND-001-RETEST : les deux refusées, avec le même motif nommé (A-1387 : plus de ligne propre).
        ⑦ UNITÉ — Des séances × sociétés. ⑧ POURQUOI — A-1382 ② : une séance de plus, refus ; A-1387 (Jean-Luc,
          10-12-2026 à 23h21) : IND-001-RETEST suit la règle commune. ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit un figé d'épreuve. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        poser_un_fige(C, dossier, sans(reel, "43", 1), "f3.json")
        r_neuve = garde(neuve, REGLAGE)[1]
        r_ind = garde(ind, REGLAGE)[1]
        ok = all("SEANCE HORS DU FIGE : Suez" in r and "A-1387" in r and "REFUSEE (garde M, composition du jour" in r
                 for r in (r_neuve, r_ind))
        return ok, "neuve : %r · IND-001-RETEST : %r" % (r_neuve[-120:], r_ind[-120:])

    def f4():
        """F4 — Peugeot S.A. retirée du figé : refus SOCIETE HORS DU FIGE

        ① RÔLE — F4. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — figé sans la société 48 (Peugeot S.A.) ; garde sur la fiche neuve.
        ⑦ UNITÉ — Des séances × sociétés. ⑧ POURQUOI — A-1382 ② : une société de plus, refus.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit un figé d'épreuve. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        poser_un_fige(C, dossier, sans(reel, "48"), "f4.json")
        r = garde(neuve, REGLAGE)[1]
        return ("SOCIETE HORS DU FIGE : Peugeot" in r), "%r" % r[-150:]

    def f5():
        """F5 — un figé d'un autre témoin (empreinte changée) : refus TEMOIN DIFFERENT

        ① RÔLE — F5. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — figé réel dont « sha256_du_temoin » est celle de l'ancien témoin (archives, 02-12-2026) ; garde.
        ⑦ UNITÉ — —. ⑧ POURQUOI — A-1382 : le figé vaut pour UN témoin ; consigne : refus si l'empreinte diffère.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit un figé d'épreuve. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        autre = next(v["sha256"] for k, v in C.FICHIERS_DE_COURS_FIGES.items()
                     if k in C.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES and k != temoin)
        poser_un_fige(C, dossier, dict(reel, sha256_du_temoin=autre), "f5.json")
        r = garde(neuve, REGLAGE)[1]
        return ("TEMOIN DIFFERENT" in r), "%r" % r[-200:]

    def f6():
        """F6 — un figé élargi sans changer le contrat : refus MANQUE FIGE MODIFIE

        ① RÔLE — F6. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — figé réel plus une société inventée, déclaré avec l'empreinte du VRAI figé ; garde.
        ⑦ UNITÉ — —. ⑧ POURQUOI — B9 d'A-829 : une exemption doit figer M ; un figé élargi à la main ne passe pas.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit un figé d'épreuve. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        g = json.loads(json.dumps(reel))
        g["societes"].append({"cle": "999", "societe": "Épreuve", "motif": "pas de barre", "seances": ["2001-01-02"]})
        poser_un_fige(C, dossier, g, "f6.json", empreinte=decl["sha256"])
        r = garde(neuve, REGLAGE)[1]
        return ("MANQUE FIGE MODIFIE" in r), "%r" % r[-200:]

    def f7():
        """F7 — un fichier lu sans empreinte figée : refus TEMOIN DIFFERENT

        ① RÔLE — F7. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — la lecture du témoin, « sha256 » mis à None (ce que rend un fichier non figé) ; et la VRAIE
          lecture doit porter l'empreinte déclarée du témoin.
        ⑦ UNITÉ — —. ⑧ POURQUOI — Un fichier non figé n'a pas de manque figé : le manque ne peut pas y être toléré.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        r = garde(neuve, REGLAGE, dict(lec, sha256=None))[1]
        ok = "TEMOIN DIFFERENT" in r and lec.get("sha256") == C.FICHIERS_DE_COURS_FIGES[temoin]["sha256"]
        return ok, "%r · lecture réelle : %s" % (r[-120:], (lec.get("sha256") or "AUCUNE")[:16])

    def f8():
        """F8 — hors de la fenêtre du regard unique, rien ne change (M fenêtre = 0 : ni refus, ni « INCLUS »)

        ① RÔLE — F8. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — garde sur 2024-01-02 → 2026-11-11 ; déclaration du figé RETIRÉE du contrat chargé ; la ligne
          peut porter la mention d'A-1383, jamais « INCLUS ».
        ⑦ UNITÉ — —. ⑧ POURQUOI — Le circuit du soir (2024 et après) ne doit pas dépendre du figé.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Change le contrat en mémoire (rétabli par `un`).
        ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR = None
        ligne, r = garde(neuve, APRES)
        return (r == "" and "INCLUS" not in ligne), "refus %r · ligne %r" % (r, ligne[:70])

    def f9():
        """F9 — A-1383 : ArcelorMittal hors du manque et du figé, et DITE « écartée (A-410) » dans la ligne

        ① RÔLE — F9. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — la société écartée (propriété « ecartee » de `manques_de_la_composition`) ; exiger : au moins
          une, ArcelorMittal parmi elles, aucune dans le détail de `composition_sans_cours` ni dans le figé, et la
          mention « ArcelorMittal écartée (A-410) » dans la ligne de la garde (partie de réglage).
        ⑦ UNITÉ — —. ⑧ POURQUOI — A-1383 (Jean-Luc, 10-12-2026 à 19h17) : exclusion décidée, pas donnée manquante ;
          chaque verdict le dit. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        mq = J.manques_de_la_composition(dossier, cours, lec, mnemo, *REGLAGE)
        ec = {k: s["societe"] for k, s in mq.items() if s["ecartee"]}
        det = {x[2] for x in J.composition_sans_cours(dossier, cours, lec, mnemo, *REGLAGE)[5]}
        dans_fige = {s["cle"] for s in reel["societes"]}
        ligne = garde(neuve, REGLAGE)[0]
        ok = ("ArcelorMittal" in ec.values() and not (set(ec) & det) and not (set(ec) & dans_fige)
              and "ArcelorMittal écartée (A-410)" in ligne)
        return ok, "écartées %s · dans le détail %s · dans le figé %s · mention %s" % (
            sorted(ec.values()), sorted(set(ec) & det), sorted(set(ec) & dans_fige),
            "dite" if "ArcelorMittal écartée (A-410)" in ligne else "ABSENTE")

    def f10():
        """F10 — A-1387 : la VRAIE ligne d'IND-001-RETEST est acceptée par la règle commune, refusée si son manque grandit

        ① RÔLE — F10. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — ① garde sur la vraie ligne (son identifiant, R-732) sur la partie de réglage et sur 2000-2023 :
          refus vide, « INCLUS » · ② les mêmes cours moins 800 barres de TotalEnergies dans la partie de réglage (le
          défaut mesuré par le superviseur : 800, 4 000 ou 5 700 barres passaient) : refus « SEANCE HORS DU FIGE :
          TotalEnergies ».
        ⑦ UNITÉ — Des séances × sociétés. ⑧ POURQUOI — A-1387 (Jean-Luc, 10-12-2026 à 23h21, « 1 ») : IND-001 ne perd
          rien sous la règle commune, et ne passe plus un manque qui grandit. ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        acc = [garde(ind, per) for per in (REGLAGE, REGARD)]
        tte = [b for b in cours["TOTALENERGIES"] if REGLAGE[0] <= str(b["date"]) <= REGLAGE[1]][:800]
        moins = dict(cours, TOTALENERGIES=[b for b in cours["TOTALENERGIES"] if b not in tte])
        r = J.garde_composition(dossier, ind, REGLAGE, None, moins, mnemo, lec)[1]
        ok = (ind["id"] == FICHE and all(x[1] == "" and "INCLUS dans le manque figé" in x[0] for x in acc)
              and len(tte) == 800 and "SEANCE HORS DU FIGE : TotalEnergies" in r)
        return ok, "acceptée %s · moins 800 barres TTE : %r" % (
            [x[1] == "" and "INCLUS" in x[0] for x in acc], r[-140:])

    def f11():
        """F11 — A-1386 ② : la garde dit la cause de chaque séance manquante, ou « non classé »

        ① RÔLE — F11. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas` ; la table
          unique donnees/NATURE_DES_TROUS.csv porte les 32 séances transférées le 10-12-2026.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — `manques_de_la_composition` sur toute la durée du témoin : chaque séance manquante a une cause ;
          AXA (cas RÉEL, R-732 : 16 séances « source perdue » de la table de la règle n°48) → DONNEE_PERDUE 16 ;
          Schneider 2001-01-15 → SUSPENSION ; Suez → « non classé » 2 183 ; total classé = 32 ; la ligne de la garde
          sur 2000-2023 dit « causes : DONNEE_PERDUE 16 » pour AXA.
        ⑦ UNITÉ — Des séances × sociétés. ⑧ POURQUOI — A-1386 ② (Jean-Luc, 10-12-2026 à 23h17) : la garde lit la
          table des trous ; un trou accepté doit être un trou expliqué, ou dit « non classé ».
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit des fichiers. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        mq = J.manques_de_la_composition(dossier, cours, lec, mnemo, lec["seances"][0], lec["seances"][-1])
        par = {s["societe"]: s for s in mq.values()}
        tout = [c for s in mq.values() for c in s["causes"].values()]
        n = lambda soc, c: sum(1 for x in par[soc]["causes"].values() if x == c)
        ligne = garde(neuve, REGARD)[0]
        ok = (len(tout) == sum(len(s["manque"]) for s in mq.values()) and n("AXA", "DONNEE_PERDUE") == 16
              and par["Schneider Electric"]["causes"].get("2001-01-15") == "SUSPENSION"
              and n("Suez Lyonnaise des Eaux", J.NON_CLASSE) == 2183
              and sum(1 for c in tout if c != J.NON_CLASSE) == 32 and "causes : DONNEE_PERDUE 16" in ligne)
        return ok, "classées %d sur %d · AXA DONNEE_PERDUE %d · Suez non classé %d · ligne AXA %s" % (
            sum(1 for c in tout if c != J.NON_CLASSE), len(tout), n("AXA", "DONNEE_PERDUE"),
            n("Suez Lyonnaise des Eaux", J.NON_CLASSE), "dite" if "causes : DONNEE_PERDUE 16" in ligne else "ABSENTE")

    def f12():
        """F12 — le programme qui refait le figé refuse un figé plus grand que l'ancien, sauf décision écrite

        ① RÔLE — F12. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — Celles de `cas` ; l'ancien figé
          est celui que déclare le contrat (le VRAI figé du dépôt, R-732).
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — ① `ajouts_hors_de_l_ancien` : le figé réel → 0 ajout ; le figé réel moins une séance (un
          comblement) → 0 ; le figé réel plus UNE séance pour sa première société → 1 ; ② `main`, `fabriquer`
          remplacé par le figé voulu, sortie sous epreuve_fige/ : plus grand sans décision → code 1, « REFUS », rien
          d'écrit ; plus grand avec --decision A-1382 (ligne présente au BACKLOG d'épreuve) → code 0, écrit, « SUR
          DÉCISION ÉCRITE » ; plus grand avec --decision A-999999 (absente) → code 2, rien d'écrit ; diminué sans
          décision → code 0, écrit.
        ⑦ UNITÉ — Des séances × sociétés. ⑧ POURQUOI — A-1382 ② (Jean-Luc, 10-12-2026 à 19h07) : le manque « ne fait
          que diminuer ». Superviseur R-759 du 11-12-2026, non bloquant n°1.
        ⑨ CE QUI CLOCHE — Le BACKLOG d'épreuve est écrit dans la racine de TRAVAIL (une copie), jamais dans le dépôt.
        ⑩ EFFET — Écrit des figés et un BACKLOG d'épreuve sous `dossier`. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        import contextlib
        import io
        plus = json.loads(json.dumps(reel))
        plus["societes"][0]["seances"] = sorted(plus["societes"][0]["seances"] + ["1999-12-30"])
        moins = sans(reel, reel["societes"][0]["cle"], 1)
        a0 = F.ajouts_hors_de_l_ancien(dossier, json.loads(json.dumps(reel)))[1]
        a1 = F.ajouts_hors_de_l_ancien(dossier, moins)[1]
        a2 = F.ajouts_hors_de_l_ancien(dossier, plus)[1]
        bl = os.path.join(dossier, "BACKLOG_DECISIONS.md")
        if not os.path.exists(bl):
            # P-3 (11-12-2026) : la ligne doit parler du manque figé ET porter une décision de Jean-Luc ; A-1393 en
            # parle sans décision de Jean-Luc, A-1394 porte une décision de Jean-Luc sur un autre sujet : refusées
            # P5-2 (12-12-2026) : seule la forme FIGER.FORME_DE_LA_DECISION_D_AGRANDIR, en tête de la deuxième case,
            # vaut décision ; A-1393 d'épreuve la cite AU MILIEU, A-1394 d'épreuve a l'ancienne forme lâche (R-519 et
            # Jean-Luc « … »), A-1399 d'épreuve éprouve l'ancrage du numéro (« A-13 » ne la désigne pas)
            open(bl, "w", encoding="utf-8").write(
                "| A-1382 | **AGRANDIR LE MANQUE FIGÉ — DÉCISION DE JEAN-LUC DU 10-12-2026 À 23h17** : « 1 » — "
                "BACKLOG d'épreuve (copie de travail) |\n"
                "| A-1393 | BACKLOG d'épreuve : le manque figé, proposé par le Chat, citant **AGRANDIR LE MANQUE FIGÉ — "
                "DÉCISION DE JEAN-LUC DU 10-12-2026 À 23h17** : « 1 » au milieu de la case |\n"
                "| A-1394 | BACKLOG d'épreuve : le manque figé (R-519), décision de Jean-Luc du 11-12-2026, « 1 » |\n"
                "| A-1399 | **AGRANDIR LE MANQUE FIGÉ — DÉCISION DE JEAN-LUC DU 10-12-2026 À 23h17** : « 1 » |\n")
        vrai_fabriquer = F.fabriquer

        def lancer(contenu, nom, *extra):
            F.fabriquer = lambda r, tm: json.loads(json.dumps(contenu))
            sys.argv = [FIGER, dossier, temoin, "--sortie", "epreuve_fige/" + nom] + list(extra)
            out = io.StringIO()
            try:
                with contextlib.redirect_stdout(out):
                    F.main()
                code_ = 0
            except SystemExit as e:
                code_ = e.code
            finally:
                F.fabriquer = vrai_fabriquer
            return code_, out.getvalue(), os.path.exists(os.path.join(dossier, "epreuve_fige", nom))
        os.makedirs(os.path.join(dossier, "epreuve_fige"), exist_ok=True)
        r1 = lancer(plus, "plus_sans_decision.json")
        r2 = lancer(plus, "plus_avec_decision.json", "--decision", "A-1382")
        r3 = lancer(plus, "plus_decision_absente.json", "--decision", "A-999999")
        r4 = lancer(moins, "moins.json")
        r5 = lancer(plus, "plus_sans_le_mot.json", "--decision", "A-1394")       # P-3 : décision, mais pas du manque
        r6 = lancer(plus, "plus_sans_jean_luc.json", "--decision", "A-1393")     # P5-2 : la forme au milieu
        r7 = lancer(plus, "plus_prefixe.json", "--decision", "A-13")             # P5-2 : préfixe d'A-1399
        ok = (r5[0] == 2 and not r5[2] and r6[0] == 2 and not r6[2] and r7[0] == 2 and not r7[2]
              and a0 == [] and a1 == [] and len(a2) == 1 and a2[0][2] == "1999-12-30"
              and r1[0] == 1 and "REFUS" in r1[1] and not r1[2]
              and r2[0] == 0 and "SUR DÉCISION ÉCRITE A-1382" in r2[1] and r2[2]
              and r3[0] == 2 and not r3[2] and r4[0] == 0 and r4[2])
        return ok, "ajouts : réel %d, diminué %d, agrandi %d · codes : sans décision %s, A-1382 %s, A-999999 %s, " \
                   "diminué %s, A-1394 %s, A-1393 %s · %s" % (len(a0), len(a1), len(a2), r1[0], r2[0], r3[0], r4[0],
                                                             r5[0], r6[0], r1[1].strip()[:110])

    def f13():
        """F13 — P5-2 : sur le VRAI BACKLOG (R-732), aucune ligne ne vaut décision d'agrandir le figé.

        ① RÔLE — F13. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — dossier/BACKLOG_REEL relie le
          vrai BACKLOG (`preparer`).
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — `decision_ecrite` sur chaque numéro du vrai BACKLOG ; A-1382, A-1394, A-1396, A-1400 nommés.
        ⑦ UNITÉ — — ⑧ POURQUOI — P5-2 du relu préparatoire 5 de Cowork (12-12-2026) : l'ancienne condition acceptait
          A-1394, A-1396 et A-1400. Au 12-12-2026, aucun agrandissement n'est décidé ; le jour où Jean-Luc en décide un
          (ligne à la forme FORME_DE_LA_DECISION_D_AGRANDIR), ce cas le nommera, et l'attendu se met à jour avec elle.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        import re as _re
        reel = os.path.join(dossier, "BACKLOG_REEL")
        nums = sorted(set(_re.findall(r"^\| (A-[0-9]+) \|", open(os.path.join(reel, "BACKLOG_DECISIONS.md"),
                                                                    encoding="utf-8").read(), _re.M)))
        acceptes = [n for n in nums if F.decision_ecrite(reel, n)]
        nommes = {n: F.decision_ecrite(reel, n) for n in ("A-1382", "A-1394", "A-1396", "A-1400")}
        return (len(nums) > 1000 and acceptes == [] and not any(nommes.values())), \
            "%d numéros du vrai BACKLOG ; acceptés %r ; %r" % (len(nums), acceptes[:5], nommes)

    for nom, f in (("F1 vraie ligne, identifiant neuf : manque inclus, accepté", f1),
                   ("F2 le figé du dépôt = la fabrication par la fonction de la garde", f2),
                   ("F3 une séance hors du figé : refus nommé, IND-001 compris (A-1387)", f3),
                   ("F4 une société hors du figé : refus nommé", f4),
                   ("F5 figé d'un autre témoin : refus", f5),
                   ("F6 figé modifié sans le contrat : refus", f6),
                   ("F7 fichier lu non figé : refus", f7),
                   ("F8 hors de la fenêtre : rien ne change", f8),
                   ("F9 ArcelorMittal écartée (A-1383) : hors du manque, dite", f9),
                   ("F10 IND-001-RETEST vraie ligne : acceptée, refusée si son manque grandit (A-1387)", f10),
                   ("F11 la garde dit la cause de chaque manque, ou « non classé » (A-1386 ②)", f11),
                   ("F12 figé refait plus grand que l'ancien : refusé, sauf décision écrite (A-1382 ②)", f12),
                   ("F13 P5-2 : VRAI BACKLOG, aucune ligne ne vaut décision d'agrandir (A-1382, A-1394, A-1396, A-1400 refusées)", f13)):
        un(nom, f)


def passage(racine, sabotage):
    """Un passage : copie, sabotage, cas dans un processus neuf.

    ① RÔLE — Rendre les lignes d'un passage. ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` · `sabotage` : un nom, ou None. ④ CONDITIONS D'ENTRÉE — Celles de `preparer`.
    ⑤ SORTIE — DEUX valeurs : la liste des lignes « VERT|ROUGE … », ou None ; le motif d'échec, ou None. [rend: 2]
    ⑥ TRAITEMENT — dossier temporaire ; `preparer` ; ce programme avec `--cas` ; effacer le dossier.
    ⑦ UNITÉ — — ⑧ POURQUOI — Chaque sabotage dans un processus neuf. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit puis efface un dossier temporaire. ⑪ TERMINAISON — Rend la main ; le fils a 900 s.
      [sort: non]
    """
    d = tempfile.mkdtemp(prefix="manque_fige_")
    try:
        motif = preparer(racine, d, sabotage)
        if motif:
            return None, motif
        try:
            p = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), d, "--cas"],
                               capture_output=True, text=True, timeout=900)
        except subprocess.TimeoutExpired:
            return None, "processus fils au-delà de 900 s"
        lignes = [l for l in p.stdout.splitlines() if l.startswith(("VERT", "ROUGE"))]
        if len(lignes) != 13:
            return None, "processus fils sans les 13 verdicts (code %d) : %s" % (p.returncode, p.stderr[-400:])
        return lignes, None
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main():
    """Lance Z0 et les sabotages demandés ; rend le code de sortie.

    ① RÔLE — Le programme. ② CONTEXTE D'APPEL — La ligne de commande. ③ ENTRÉE — sys.argv.
    ④ CONDITIONS D'ENTRÉE — Celles du programme. ⑤ SORTIE — Rien ; le code (⑤ du programme). [rend: rien]
    ⑥ TRAITEMENT — `--cas` : `cas` ; sinon Z0 puis chaque sabotage ; imprimer les rouges et ce qui mord.
    ⑦ UNITÉ — — ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Imprime.
    ⑪ TERMINAISON — sys.exit(0, 1 ou 2).
      [sort: oui]
    """
    args = sys.argv[1:]
    if len(args) == 2 and args[1] == "--cas":
        cas(os.path.abspath(args[0]))
        return
    if not args or not os.path.isdir(os.path.join(args[0], "programmes")):
        print("usage : EPREUVES_DU_MANQUE_FIGE_Jeu_10-12-2026.py <racine> [--saboter[=SA,SB,...]]")
        sys.exit(2)
    racine = os.path.abspath(args[0])
    demandes = []
    for a in args[1:]:
        if a == "--saboter":
            demandes = list(SABOTAGES)
        elif a.startswith("--saboter="):
            demandes = a.split("=", 1)[1].split(",")
    inconnus = [s for s in demandes if s not in SABOTAGES]
    if inconnus:
        print("sabotage(s) inconnu(s) : %s" % inconnus)
        sys.exit(2)
    lignes, motif = passage(racine, None)
    if lignes is None:
        print("Z0 IMPOSSIBLE : %s" % motif)
        sys.exit(2)
    print("== Z0 (tel quel)")
    print("\n".join(lignes))
    code = 0 if all(l.startswith("VERT") for l in lignes) else 1
    for s in demandes:
        lignes, motif = passage(racine, s)
        if lignes is None:
            print("== %s IMPOSSIBLE : %s" % (s, motif))
            sys.exit(2)
        rouges = [l.split(" — ")[0].replace("ROUGE ", "").strip() for l in lignes if l.startswith("ROUGE")]
        print("== %s (%s) : %s" % (s, SABOTAGES[s][3], ("MORD : " + " | ".join(rouges)) if rouges else "NE MORD PAS"))
        if not rouges:
            code = 1
    print("VERDICT : %s" % ("VERT" if code == 0 else "ROUGE"))
    sys.exit(code)


if __name__ == "__main__":
    main()
