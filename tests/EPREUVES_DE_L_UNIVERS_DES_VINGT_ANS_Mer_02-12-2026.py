#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Épreuves du versement des 19 sociétés sorties (B1) et de l'acceptation de la garde M (lot UNIVERS, 02-12-2026).

① RÔLE — Prouver, sur les VRAIES données, que : le témoin des 20 ans re-figé le 02-12-2026 à 18h50 est l'ancien plus
  les seules barres N3 gardées des 19 sociétés sorties à clé de lecture SORTIE<numéro>, rien d'autre ; chaque clé est
  posée sur la bonne société de la table des identités ; la moulinette lit ce témoin, déclaré au contrat ; et la garde M
  du juge ACCEPTE l'univers « composition du jour » d'IND-001-RETEST sur 2000-2023 en DISANT le manque restant et sa
  part — et seulement tant que ce manque est inclus dans le manque figé commun (A-1382 ; A-1387 : plus de dérogation
  par fiche). Chaque geste mord quand on le retire.
② CONTEXTE D'APPEL — À la main, ou par le relecteur : `python3 -I -B tests/EPREUVES_DE_L_UNIVERS_DES_VINGT_ANS_Mer_02-12-2026.py
  <racine> [--saboter[=T1,T2,...]]`. Sans --saboter : Z0 seul. Avec : Z0, puis chaque sabotage, chacun dans une racine
  de travail et un processus neufs.
③ ENTRÉE — `<racine>` : la racine d'un dépôt (un clone) qui porte programmes/, donnees/, temoins/, etudes/.
④ CONDITIONS D'ENTRÉE — La racine porte la vraie ligne d'IND-001-RETEST au registre, les deux témoins des 20 ans
  (l'ancien du 13-11-2026 et le nouveau du 02-12-2026) et les barres N3 proposées (BARRES_SOCIETES_SORTIES_PROPOSITION).
  Rien n'est écrit dans la racine : programmes/ est copié, le reste relié entrée par entrée ; un sabotage de donnée
  remplace le lien par une copie.
⑤ SORTIE — Un code de sortie : 0 si Z0 est vert et que chaque sabotage demandé rougit au moins un cas ; 1 sinon ; 2 si
  l'épreuve n'a pas pu tourner (racine sans programmes, cible de sabotage introuvable, fils sans verdict) — R-734.
  [rend: rien]
⑥ TRAITEMENT — ① préparer la racine de travail ; ② appliquer le sabotage (un texte présent UNE fois, sinon code 2) ;
  ③ jouer U1 à U8 dans un processus neuf (`--cas`) ; ④ relever les rouges ; ⑤ dire les cas que chaque sabotage mord.
⑦ UNITÉ — Des lignes de cours, des séances × sociétés (garde M).
⑧ POURQUOI — R-731 (épreuves avec sabotages, clone neuf, vraies données) ; R-732 : U1 part d'une VRAIE ligne
  (Lagardère, société sortie 54, le 2000-01-03, lue dans le témoin ET dans les barres N3). A-780 (Jean-Luc, 14-11-2026
  à 16h29) : la composition réelle à chaque date ; A-829 B1 : verser les barres gardées des sociétés sans mnémonique.
⑨ CE QUI CLOCHE — REGARD UNIQUE : aucune stratégie n'est jouée ; seule la garde est appelée (U4, U5, U6), jamais
  `jouer` ni le juge de bout en bout sur le nouveau témoin (la garde M y accepte : seul le registre des essais
  l'arrêterait). La valeur du M figé n'est jamais recopiée ici : elle est lue au contrat (R-708). U2 ne recompte pas
  les barres versées depuis N3 (doublons, jours douteux, trous déclarés : la règle de l'assembleur) : il vérifie que
  RIEN d'autre que des lignes SORTIE<n> n'est entré, et que rien n'est sorti sauf les lignes écartées sur décision.
⑩ EFFET — Écrit dans un dossier temporaire, effacé à la fin. Lit la racine.
⑪ TERMINAISON — Sort par sys.exit. Chaque processus fils a un délai de 900 s ; au-delà : code 2.
  [sort: oui]
"""
import csv
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

FICHE = "IND-001-RETEST"
REGARD = ("2000-01-03", "2023-12-29")
ANCIEN = "archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Ven_13-11-2026_10h59_REMPLACE_PAR_LE_TEMOIN_DU_02-12-2026_UNIVERS_B1.csv"
# 10-12-2026, FINS DE SÉRIES (A-1377 ①) : le témoin de B1 (02-12) est passé en archives/ sous un nom qui dit pourquoi ;
# U2 compare l'ancien du 13-11 à LUI (le versement de B1), et non plus au témoin vivant, qui porte en plus les fins de
# séries d'Edenred et de Valeo (épreuve propre : tests/EPREUVES_DES_FINS_DE_SERIES_Jeu_10-12-2026.py).
NOUVEAU = "archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Mer_02-12-2026_18h50_REMPLACE_PAR_LE_TEMOIN_DU_10-12-2026_FINS_DE_SERIES.csv"
VIVANT = "temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv"   # lu par la moulinette
N3 = "etudes/brouillons_chat/NUIT_DES_20_ANS_Mer_21-10-2026/N3_societes_sorties/BARRES_SOCIETES_SORTIES_PROPOSITION.csv.gz"
IDENT = "donnees/sources_indice/IDENTITES_DES_SOCIETES.csv"
CONTRAT = "programmes/CONTRATS_DES_FICHIERS.py"
JUGE = "programmes/JUGE_DES_STRATEGIES.py"
PREPARER = "programmes/PREPARER_LA_MOULINETTE_D_ESSAI.py"
# la VRAIE ligne de R-732, telle qu'écrite dans le nouveau témoin (Lagardère, société sortie 54)
VRAIE_LIGNE = "SORTIE54,2000-01-03,53.0,55.0,52.85,53.5,233256,bnains archives (société sortie 54)"
CLE = re.compile(r"SORTIE([0-9]+)")
SABOTAGES = {
    # nom : (fichier, texte visé, remplacement, ce que le sabotage retire)
    "T1": (IDENT, "Lagardère,SORTIE54,", "Lagardère,non trouvé,",
           "la clé de Lagardère est retirée de la table des identités (B1 défait pour une société)"),
    # T2 RECALÉ LE 10-12-2026 (A-1387, décision de Jean-Luc de 23h21 : la dérogation d'IND-001-RETEST est supprimée) :
    # il retirait la ligne propre d'IND-001 ; la ligne n'existe plus. Il retire désormais la DÉCLARATION du manque
    # figé commun au contrat : la garde ne peut plus rien accepter (mordu par U4).
    "T2": (CONTRAT, "MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR = {\n", "MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR = None\n_X = {\n",
           "la déclaration du manque figé commun est retirée du contrat"),
    # T3 RECALÉ DEUX FOIS. Le 10-12-2026 (A-1382, épreuve longue 48607466569 : T3 ne mordait plus) : il écrivait 12871
    # au lieu de 12872, un CHIFFRE, puis visait « le M figé de la ligne propre = manque mesuré − 1 ». Le 10-12-2026 à
    # 23h21 (A-1387) la ligne propre est supprimée : T3 vise la PROPRIÉTÉ COMMUNE — le manque figé commun perd la
    # DERNIÈRE séance de chaque société (T8 en ôte la première), il est donc plus petit que le manque mesuré, quel
    # qu'il soit : la garde doit refuser (mordu par U4).
    "T3": (JUGE, "    permis = {s[\"cle\"]: set(s[\"seances\"]) for s in fige[\"societes\"]}\n",
           "    permis = {s[\"cle\"]: set(s[\"seances\"][:-1]) for s in fige[\"societes\"]}\n",
           "le manque figé commun est plus petit (une séance de moins par société, la dernière) que le manque mesuré"),
    "T4": (PREPARER, "COURS_DES_VINGT_ANS = \"" + VIVANT + "\"", "COURS_DES_VINGT_ANS = \"" + ANCIEN + "\"",
           "la moulinette relit l'ancien témoin"),
    # T5 RECALÉ LE 10-12-2026 (même passage : T5 ne mordait plus) : il visait NOUVEAU, le témoin de B1, passé en
    # archives/ le 10-12-2026 et lu par U2 seul, où la ligne retirée n'est qu'une entrée de moins. Recalé sur la
    # PROPRIÉTÉ : le témoin QUE LIT LA MOULINETTE (VIVANT, celui de PREPARER.COURS_DES_VINGT_ANS, que T4 vise aussi).
    "T5": (VIVANT, VRAIE_LIGNE + "\n", "",
           "une barre versée est retirée du témoin que lit la moulinette (empreinte et versement)"),
    "T6": (NOUVEAU, VRAIE_LIGNE + "\n", VRAIE_LIGNE + "\nSORTIE54,2000-01-03,1,1,1,1,1,bnains archives (société sortie 41)\n",
           "une ligne étrangère entre au témoin sous une clé qui ne dit pas sa société"),
    "T7": (IDENT, "Dexia (Ex-Dexia Belgium),SORTIE41,", "Dexia (Ex-Dexia Belgium),SORTIE54,",
           "deux sociétés portent la même clé"),
    # T8 (10-12-2026, A-1382) : le manque figé commun perd une séance par société — le manque mesuré le dépasse
    "T8": (JUGE, "    permis = {s[\"cle\"]: set(s[\"seances\"]) for s in fige[\"societes\"]}\n",
           "    permis = {s[\"cle\"]: set(s[\"seances\"][1:]) for s in fige[\"societes\"]}\n",
           "le manque figé commun (A-1382) est plus petit que le manque mesuré"),
}
NOMS_DES_CAS = 8


def materialiser(dossier, rel):
    """Remplace, dans la racine de travail, les liens qui mènent à `rel` par des copies, pour l'écrire sans toucher la racine.

    ① RÔLE — Permettre un sabotage de DONNÉE sans écrire dans le dépôt éprouvé.
    ② CONTEXTE D'APPEL — `preparer`, une fois par sabotage.
    ③ ENTRÉE — `dossier` : la racine de travail · `rel` : le chemin relatif du fichier à saboter.
    ④ CONDITIONS D'ENTRÉE — Chaque morceau de `rel` existe sous `dossier` (lien ou vrai fichier).
    ⑤ SORTIE — UNE valeur : le chemin absolu du fichier, désormais une vraie copie. [rend: 1]
    ⑥ TRAITEMENT — Pour chaque dossier du chemin : s'il est un lien, le remplacer par un vrai dossier dont chaque entrée
      est un lien vers l'original ; enfin, le fichier lui-même : lien remplacé par une copie.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `os.walk` ne suit pas un dossier lié (`trouver`) ; écrire à travers un lien écrirait le dépôt.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `dossier`.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    courant = dossier
    morceaux = rel.split("/")
    for m in morceaux[:-1]:
        courant = os.path.join(courant, m)
        if os.path.islink(courant):
            cible = os.path.realpath(courant)
            os.unlink(courant)
            os.makedirs(courant)
            for e in os.listdir(cible):
                os.symlink(os.path.join(cible, e), os.path.join(courant, e))
    f = os.path.join(courant, morceaux[-1])
    if os.path.islink(f):
        cible = os.path.realpath(f)
        os.unlink(f)
        shutil.copyfile(cible, f)
    return f


def preparer(racine, dossier, sabotage):
    """Fabrique la racine de travail d'un passage et applique son sabotage.

    ① RÔLE — Isoler chaque passage du dépôt éprouvé.
    ② CONTEXTE D'APPEL — `passage`, une fois par passage.
    ③ ENTRÉE — `racine` : le dépôt · `dossier` : un dossier vide · `sabotage` : un nom de SABOTAGES, ou None.
    ④ CONDITIONS D'ENTRÉE — racine/programmes existe.
    ⑤ SORTIE — UNE valeur : None, ou le motif d'échec (texte). [rend: 1]
    ⑥ TRAITEMENT — copier programmes/ ; relier chaque entrée de donnees/, temoins/, etudes/, gouvernance/ ; matérialiser
      le fichier visé et y remplacer le texte s'il figure exactement une fois.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731 : un sabotage ne touche jamais le dépôt ; un texte visé deux fois ou zéro fois rendrait le
      sabotage muet (code 2, R-734).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `dossier`.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(dossier, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    for d in ("donnees", "temoins", "etudes", "gouvernance"):
        if os.path.isdir(os.path.join(racine, d)):
            os.makedirs(os.path.join(dossier, d))
            for e in os.listdir(os.path.join(racine, d)):
                os.symlink(os.path.join(racine, d, e), os.path.join(dossier, d, e))
    # LOT M2 (03-12-2026) : l'ancien témoin est passé en archives/ (E3-TEMOIN-20-ANS) ; il est RECOPIÉ, en vrai fichier
    # (jamais un lien : incident du lot M), seul de ce dossier, pour que U2 et U5 le relisent.
    os.makedirs(os.path.join(dossier, os.path.dirname(ANCIEN)), exist_ok=True)
    shutil.copyfile(os.path.join(racine, ANCIEN), os.path.join(dossier, ANCIEN))
    # 10-12-2026 (A-1377 ①) : le témoin de B1 est passé à son tour en archives/ ; recopié de même, pour U2, T5 et T6.
    shutil.copyfile(os.path.join(racine, NOUVEAU), os.path.join(dossier, NOUVEAU))
    if sabotage:
        rel, a, b, _ = SABOTAGES[sabotage]
        p = materialiser(dossier, rel)
        t = open(p, encoding="utf-8", newline="").read()
        if t.count(a) != 1:
            return "cible du sabotage %s trouvée %d fois (une attendue)" % (sabotage, t.count(a))
        open(p, "w", encoding="utf-8", newline="").write(t.replace(a, b))
    return None


def cas(dossier):
    """Joue les cas U1 à U8 dans ce processus ; imprime une ligne par cas.

    ① RÔLE — Le corps des épreuves.
    ② CONTEXTE D'APPEL — `main`, dans un processus fils (`--cas`).
    ③ ENTRÉE — `dossier` : la racine de travail.
    ④ CONDITIONS D'ENTRÉE — Celles du programme.
    ⑤ SORTIE — Rien ; imprime « VERT |ROUGE <cas> — <détail> ». [rend: rien]
    ⑥ TRAITEMENT — Charger le juge, le contrat et la moulinette de `dossier` ; jouer U1 à U8, chacun protégé (une
      exception rougit le cas sans arrêter les autres).
    ⑦ UNITÉ — Des lignes, des séances × sociétés.
    ⑧ POURQUOI — Un processus neuf par passage : les modules ne se mélangent pas entre sabotages.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit des fichiers ; aucune écriture.
    ⑪ TERMINAISON — Rend la main ; aucun appel ne peut ne pas revenir (lectures de fichiers finis).
      [sort: non]
    """
    sys.path.insert(0, os.path.join(dossier, "programmes"))
    import JUGE_DES_STRATEGIES as J
    import CONTRATS_DES_FICHIERS as C
    import PREPARER_LA_MOULINETTE_D_ESSAI as P
    fiche = C.fiches_du_registre(J.trouver(dossier, C.NOM_DU_REGISTRE_DES_STRATEGIES))[FICHE]
    compo = dict(fiche, univers=C.UNIVERS_COMPOSITION_DU_JOUR)   # la VRAIE ligne (R-732), univers de la décision A-780
    mnemo = J.table_mnemoniques(J.trouver(dossier, "REFERENTIEL_VALEURS"))
    etat = {}

    def un(nom, f):
        """Joue un cas et imprime son verdict

        ① RÔLE — Joue un cas et imprime son verdict
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — `nom` : l'intitulé du cas · `f` : la fonction du cas, sans argument.
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — Rien ; imprime « VERT |ROUGE <nom> — <détail> ». [rend: rien]
        ⑥ TRAITEMENT — appeler `f` ; une exception devient un rouge avec son type et son texte.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — R-734 : une exception ne doit jamais passer pour un vert ni arrêter les autres cas.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Imprime.
        ⑪ TERMINAISON — Rend la main ; `f` lit des fichiers finis.
          [sort: non]
        """
        try:
            ok, detail = f()
        except Exception as e:   # une exception est un rouge, jamais un arrêt de l'épreuve
            ok, detail = False, "%s : %s" % (type(e).__name__, e)
        print("%s %s — %s" % ("VERT " if ok else "ROUGE", nom, detail), flush=True)

    def lignes(rel):
        """Rend les lignes d'un fichier de cours sans l'en-tête, lues une fois

        ① RÔLE — Rend les lignes d'un fichier de cours sans l'en-tête, lues une fois
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — `rel` : le chemin relatif du fichier sous la racine de travail.
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — UNE valeur : la liste des lignes, sans fin de ligne. [rend: 1]
        ⑥ TRAITEMENT — lire le fichier UTF-8, couper aux fins de ligne, retirer la première ; mémoriser dans `etat`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Les témoins font 23 et 27 Mo : les lire une fois par passage.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit un fichier ; écrit dans `etat`.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        if rel not in etat:
            with open(os.path.join(dossier, rel), encoding="utf-8") as h:
                etat[rel] = h.read().splitlines()[1:]
        return etat[rel]

    def identites():
        """Rend les lignes de la table des identités

        ① RÔLE — Rend les lignes de la table des identités
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — UNE valeur : la liste des dictionnaires du module csv. [rend: 1]
        ⑥ TRAITEMENT — lire donnees/sources_indice/IDENTITES_DES_SOCIETES.csv (BOM toléré) par csv.DictReader.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — U1 et U3 lisent la table sabotée de la racine de travail, jamais celle du dépôt.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit un fichier.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        with open(os.path.join(dossier, IDENT), encoding="utf-8-sig") as h:
            return list(csv.DictReader(h))

    def lecture(rel):
        """Rend la lecture d'un témoin par le juge, faite une fois

        ① RÔLE — Rend la lecture d'un témoin par le juge, faite une fois
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — `rel` : le chemin relatif du témoin.
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : les cours et la lecture rendus par `lire_par_le_lecteur`. [rend: 2]
        ⑥ TRAITEMENT — appeler `J.lire_par_le_lecteur(dossier, rel, mnemo)` ; mémoriser dans `etat`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Le chemin du calcul réel (piège R-755 ③) : la garde reçoit ce que `main` lui passe ; une lecture prend environ 20 s.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers ; écrit dans `etat`.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        if ("l", rel) not in etat:
            etat[("l", rel)] = J.lire_par_le_lecteur(dossier, rel, mnemo)
        return etat[("l", rel)]

    def u1():
        """U1 — la vraie ligne de Lagardère est dans le témoin lu par la moulinette, aux nombres de sa barre N3 GARDEE

        ① RÔLE — la vraie ligne de Lagardère est dans le témoin lu par la moulinette, aux nombres de sa barre N3 GARDEE
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — ISIN de la société 54 lu dans la table ; barres N3 de cet ISIN au 2000-01-03, statut GARDEE ; comparer les cinq nombres à VRAIE_LIGNE.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — R-732 : un cas au moins vient d'une vraie ligne du fichier.
        ⑨ CE QUI CLOCHE — Une seule ligne : U2 couvre l'ensemble.
        ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        # R-732 : une VRAIE ligne, lue dans le témoin et dans la barre N3 gardée de son code ISIN (Lagardère, 54)
        isin = {r["numero"]: r["isin"] for r in identites()}["54"]
        with gzip.open(os.path.join(dossier, N3), "rt", encoding="utf-8") as h:
            n3 = [r for r in csv.DictReader(h) if r["isin_passage"] == isin and r["date"] == "2000-01-03"
                  and r["statut"] == "GARDEE"]
        t = VRAIE_LIGNE.split(",")
        ok = (VRAIE_LIGNE in set(lignes(P.COURS_DES_VINGT_ANS)) and len(n3) == 1
              and [float(x) for x in t[2:7]] == [float(n3[0][k]) for k in ("open", "high", "low", "close", "volume")])
        return ok, "témoin : %s · N3 : %d ligne(s) GARDEE de %s" % ("présente" if VRAIE_LIGNE in set(
            lignes(P.COURS_DES_VINGT_ANS)) else "ABSENTE", len(n3), isin)

    def u2():
        """U2 — le nouveau témoin est l'ancien plus des lignes SORTIE<n> de leur propre société

        ① RÔLE — le nouveau témoin est l'ancien plus des lignes SORTIE<n> de leur propre société
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — différences d'ensembles des lignes ; perdues ⊆ écartées sur décision ; chaque entrée a une clé SORTIE<n> et la source « (société sortie n) » ; 19 clés.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — B1 ne doit verser que les barres N3 des 19 sociétés : rien d'autre n'entre, rien ne sort.
        ⑨ CE QUI CLOCHE — Ne recompte pas chaque barre depuis N3 (règle de l'assembleur).
        ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        ancien, nouveau = set(lignes(ANCIEN)), set(lignes(NOUVEAU))   # 10-12-2026 : le témoin de B1, archivé
        ecartees = {e["ligne"] for e in C.LIGNES_ECARTEES_SUR_DECISION.get(ANCIEN, [])}
        perdues = ancien - nouveau
        entrees = nouveau - ancien
        etrangeres = [l for l in entrees if not (CLE.fullmatch(l.split(",")[0])
                      and l.endswith("(société sortie %s)" % CLE.fullmatch(l.split(",")[0]).group(1)))]
        cles = {l.split(",")[0] for l in entrees}
        ok = perdues <= ecartees and not etrangeres and len(cles) == 19 and len(entrees) > 0
        return ok, "%d lignes entrées sous %d clés · %d perdue(s) (écartées sur décision : %d) · étrangères %d %s" % (
            len(entrees), len(cles), len(perdues), len(perdues & ecartees), len(etrangeres), etrangeres[:1])

    def u3():
        """U3 — dix-neuf clés, chacune sur une ligne fermée de SA société, sans collision

        ① RÔLE — dix-neuf clés, chacune sur une ligne fermée de SA société, sans collision
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — relever chaque mnémonique SORTIE<n> ; exiger n = numéro, une fin écrite, société sans ligne ouverte, une seule société par clé, aucune clé dans la table des mnémoniques.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — D-U1 : une clé de substitution ne doit désigner qu'une société sortie, jamais une valeur d'aujourd'hui.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit un fichier.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        ident = identites()
        ouvertes = {r["numero"] for r in ident if not r["fin"]}
        porteurs = {}
        fautes = []
        for r in ident:
            m = CLE.fullmatch(r["mnemonique"].strip())
            if not m:
                continue
            porteurs.setdefault(r["mnemonique"].strip(), set()).add(r["numero"])
            if m.group(1) != r["numero"] or r["numero"] in ouvertes or not r["fin"]:
                fautes.append(r["numero"])
        doubles = [k for k, v in porteurs.items() if len(v) != 1]
        ref = set(mnemo) | set(mnemo.values())
        collisions = [k for k in porteurs if k in ref]
        ok = len(porteurs) == 19 and not fautes and not doubles and not collisions
        return ok, "%d clés · mal posées %s · partagées %s · collisions avec le référentiel %s" % (
            len(porteurs), fautes, doubles, collisions)

    def u4():
        """U4 — la garde M accepte la composition du jour d'IND-001-RETEST sur 2000-2023 avec le nouveau témoin

        ① RÔLE — la garde M accepte la composition du jour d'IND-001-RETEST sur 2000-2023 avec le nouveau témoin
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — M par `composition_sans_cours` ; refus par `garde_composition` ; taille du manque figé commun
          dans la fenêtre, LUE dans le figé déclaré au contrat ; exiger refus vide, 0 < M ≤ figé, et « INCLUS dans le
          manque figé » dans la ligne (A-1382 ; A-1387 : plus de ligne propre pour IND-001-RETEST).
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Le but du lot (A-780) ; R-708 : le figé n'est jamais recopié ici.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        cours, lec = lecture(P.COURS_DES_VINGT_ANS)
        decl = C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR   # A-1387 : le seul seuil est le figé commun (lu, R-708)
        fige = sum(1 for x in json.load(open(os.path.join(dossier, decl["chemin"]), encoding="utf-8"))["societes"]
                   for d in x["seances"] if REGARD[0] <= d <= REGARD[1]) if decl else None
        r = J.composition_sans_cours(dossier, cours, lec, mnemo, *REGARD)
        ligne, refus = J.garde_composition(dossier, compo, REGARD, None, cours, mnemo, lec)
        # A-1382 (10-12-2026) : l'acceptation vient du manque figé commun ; la ligne doit le dire (« INCLUS »)
        ok = (refus == "" and fige is not None and 0 < r[1] <= fige and ("M = %d " % r[0]) in ligne
              and "INCLUS dans le manque figé" in ligne)
        return ok, "nouveau témoin : M = %d dans la fenêtre, figé %s · refus %r · inclus %s" % (
            r[1], fige, refus[:120], "INCLUS dans le manque figé" in ligne)

    def u5():
        """U5 — sur l'ancien témoin, la garde refuse encore

        ① RÔLE — sur l'ancien témoin, la garde refuse encore
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si le refus est dit ; le détail. [rend: 2]
        ⑥ TRAITEMENT — `garde_composition` sur la lecture de l'ancien témoin ; exiger un refus « HORS DU MANQUE FIGE »
          (le figé vaut pour un autre témoin : TEMOIN DIFFERENT).
        ⑦ UNITÉ — —
        ⑧ POURQUOI — D-U2 : un manque plus grand que le figé doit être refusé.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        cours, lec = lecture(ANCIEN)
        ligne, refus = J.garde_composition(dossier, compo, REGARD, None, cours, mnemo, lec)
        return "HORS DU MANQUE FIGE" in refus and "TEMOIN DIFFERENT" in refus, "ancien témoin : %r" % refus[-150:]

    def u6():
        """U6 — le manque restant est dit société par société, avec sa part

        ① RÔLE — le manque restant est dit société par société, avec sa part
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — détail de `composition_sans_cours` ; motifs de Suez Lyonnaise, TechnipFMC ; ArcelorMittal HORS du détail et dite « écartée (A-410) » dans la ligne (A-1383, 10-12-2026) ; part calculée présente dans la ligne de la garde ; Lagardère, Dexia, AGF plus « aucun mnémonique ».
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Mission UNIVERS : une société sans données doit être DITE avec la part manquante.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit des fichiers.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        cours, lec = lecture(P.COURS_DES_VINGT_ANS)
        r = J.composition_sans_cours(dossier, cours, lec, mnemo, *REGARD)
        ligne = J.garde_composition(dossier, compo, REGARD, None, cours, mnemo, lec)[0]
        dits = {x[1]: x[5] for x in r[5]}
        part = "%.2f %%" % (100.0 * r[0] / r[3])
        ok = (dits.get("Suez Lyonnaise des Eaux") == "aucun mnémonique" and dits.get("TechnipFMC") == "aucun mnémonique"
              and "ArcelorMittal" not in dits and "ArcelorMittal écartée (A-410)" in ligne and part in ligne
              and "aucun mnémonique" not in {dits.get(x) for x in ("Lagardère", "Dexia (Ex-Dexia Belgium)", "AGF")})
        return ok, "part %s · %d sociétés · Suez Lyonnaise %s · TechnipFMC %s · Lagardère %s · ArcelorMittal %s" % (
            part, r[2], dits.get("Suez Lyonnaise des Eaux"), dits.get("TechnipFMC"), dits.get("Lagardère", "complète"),
            "écartée et dite" if "ArcelorMittal écartée (A-410)" in ligne and "ArcelorMittal" not in dits else
            "MAL DITE")

    def u7():
        """U7 — la moulinette lit le nouveau témoin, déclaré au contrat avec son empreinte

        ① RÔLE — la moulinette lit le nouveau témoin, déclaré au contrat avec son empreinte
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — sha256 du fichier de COURS_DES_VINGT_ANS ; exiger sa présence dans les trois déclarations du contrat et l'empreinte déclarée ; refuser l'ancien.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Un témoin non déclaré ne serait pas lu comme porteur des sociétés sorties ni au cours brut.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit un fichier.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        rel = P.COURS_DES_VINGT_ANS
        with open(os.path.join(dossier, rel), "rb") as h:
            sha = hashlib.sha256(h.read()).hexdigest()
        ok = (rel in C.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES and rel in C.FICHIERS_DE_COURS_AU_COURS_BRUT
              and C.FICHIERS_DE_COURS_FIGES.get(rel, {}).get("sha256") == sha and rel != ANCIEN)
        return ok, "%s · empreinte %s" % (rel.split("/")[-1], "conforme" if C.FICHIERS_DE_COURS_FIGES.get(
            rel, {}).get("sha256") == sha else "DIFFÉRENTE")

    def u8():
        """U8 — sans le manque figé commun, IND-001-RETEST est REFUSÉE comme une fiche neuve (A-1387)

        ① RÔLE — Prouver qu'aucune voie d'acceptation par fiche ne reste : sans figé commun, la vraie ligne
          d'IND-001-RETEST et la même ligne sous un identifiant neuf reçoivent le même refus.
        ② CONTEXTE D'APPEL — `cas`, dans le processus fils.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Celles de `cas`.
        ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — retirer EN MÉMOIRE la déclaration du manque figé commun ; garde sur IND-001-RETEST et sur la
          même ligne sous un identifiant neuf ; exiger deux refus « MANQUE FIGE NON DECLARE » ; rétablir.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — A-1387 (Jean-Luc, 10-12-2026 à 23h21, « 1 » à « On supprime l'exception, pour qu'IND-001 suive la
          même règle que les autres ? ») : avant, U8 prouvait l'inverse (la ligne propre acceptait encore).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Change le contrat chargé en mémoire, puis le rétablit.
        ⑪ TERMINAISON — Rend la main ou lève ; aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        cours, lec = lecture(P.COURS_DES_VINGT_ANS)
        garde_fige = C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR
        C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR = None
        try:
            r_ind = J.garde_composition(dossier, compo, REGARD, None, cours, mnemo, lec)[1]
            r_neuve = J.garde_composition(dossier, dict(compo, id=FICHE + "-NEUVE"), REGARD, None, cours, mnemo, lec)[1]
        finally:
            C.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR = garde_fige
        ok = compo.get("id") == FICHE and all("MANQUE FIGE NON DECLARE" in r for r in (r_ind, r_neuve))
        return ok, "IND-001-RETEST %r · neuve %r" % (r_ind[-90:], r_neuve[-90:])

    for nom, f in (("U1 une vraie ligne de Lagardère : témoin = barre N3 gardée", u1),
                   ("U2 le nouveau témoin = l'ancien + des lignes SORTIE<n> de leur société", u2),
                   ("U3 dix-neuf clés, chacune sur sa société sortie, sans collision", u3),
                   ("U4 la garde M accepte la composition du jour d'IND-001-RETEST, M dans le figé", u4),
                   ("U5 sur l'ancien témoin, la garde refuse encore", u5),
                   ("U6 le manque restant est DIT, société par société, avec sa part", u6),
                   ("U7 la moulinette lit le nouveau témoin, déclaré et d'empreinte conforme", u7),
                   ("U8 sans le figé commun, IND-001-RETEST est refusée comme une neuve (A-1387)", u8)):
        un(nom, f)


def passage(racine, sabotage):
    """Un passage : racine de travail, sabotage, cas dans un processus neuf ; rend les rouges.

    ① RÔLE — Isoler chaque passage.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` · `sabotage` : nom ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des cas rouges, ou None si le passage n'a pas pu tourner ; le texte du fils.
      [rend: 2]
    ⑥ TRAITEMENT — `preparer`, puis le fils `--cas`, délai 900 s ; il doit imprimer les sept cas.
    ⑦ UNITÉ — Des secondes (délai).
    ⑧ POURQUOI — R-734 : un passage qui n'a pas tourné ne passe jamais pour vert.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit puis efface un dossier temporaire.
    ⑪ TERMINAISON — Rend la main ; le fils peut être arrêté au délai (rendu None).
      [sort: non]
    """
    d = tempfile.mkdtemp(prefix="univers20_")
    try:
        motif = preparer(racine, d, sabotage)
        if motif:
            return None, motif
        try:
            p = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), "--cas", d],
                               capture_output=True, text=True, timeout=900)
        except subprocess.TimeoutExpired:
            return None, "délai dépassé"
        sortie = [l for l in p.stdout.splitlines() if l.startswith(("VERT ", "ROUGE"))]
        if len(sortie) != NOMS_DES_CAS:
            return None, p.stdout + p.stderr
        return [l for l in sortie if l.startswith("ROUGE")], p.stdout
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main(argv):
    """Lit la ligne de commande, joue Z0 et les sabotages, rend le code.

    ① RÔLE — Le chef d'orchestre.
    ② CONTEXTE D'APPEL — Le shell.
    ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — Une racine qui porte programmes/.
    ⑤ SORTIE — UNE valeur : le code 0, 1 ou 2. [rend: 1]
    ⑥ TRAITEMENT — Z0 ; puis chaque sabotage demandé ; un sabotage sans rouge est un défaut de l'épreuve.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une épreuve qui reste verte quand on retire ce qu'elle teste n'est pas une preuve.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Imprime.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if len(argv) >= 3 and argv[1] == "--cas":
        cas(argv[2])
        return 0
    args = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(args) != 1 or not os.path.isdir(os.path.join(args[0], "programmes")):
        print("usage : EPREUVES_DE_L_UNIVERS_DES_VINGT_ANS <racine> [--saboter[=T1,...]] — racine sans programmes/")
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
