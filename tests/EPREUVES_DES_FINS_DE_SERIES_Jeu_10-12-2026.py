#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Épreuves du comblement des fins de séries des sociétés sorties (A-1377 ①, 10-12-2026). Simulation uniquement.

① RÔLE — Prouver, sur les VRAIES données, que : le témoin des 20 ans re-figé le 10-12-2026 à 17h47 est celui du
  02-12 plus les seules lignes de A_VERSER des fins de séries ; que `COMBLER_LES_FINS_DE_SERIES.choisir` retrouve
  exactement ces lignes sur l'ancien témoin, sans refus, sans reprendre ce que l'étude du 08-11 avait écarté, et avec
  des raccords mesurés justes ; que l'assemblage reproduit le témoin ; que le manque mesuré par le juge baisse
  exactement du nombre de séances versées dans les années d'examen ; que les envois ABC couvrent chaque société qui
  manque encore, ArcelorMittal exclue. Chaque geste mord quand on le retire.
② CONTEXTE D'APPEL — À la main, ou par le relecteur, ou sur GitHub (épreuve longue « FinsDeSeries ») :
  `python3 -I -B tests/EPREUVES_DES_FINS_DE_SERIES_Jeu_10-12-2026.py <racine> [--saboter[=S1,S2,...]]`.
  Sans --saboter : Z0 seul (environ 80 s). Avec : Z0 puis chaque sabotage, chacun dans une racine de travail et un
  processus neufs.
③ ENTRÉE — `<racine>` : un clone qui porte programmes/, donnees/, temoins/, archives/, etudes/.
④ CONDITIONS D'ENTRÉE — Le témoin vivant (PREPARER_LA_MOULINETTE_D_ESSAI.COURS_DES_VINGT_ANS), l'ancien (ANCIEN), l'étude
  du 10-12-2026 (yahoo/, sorties/) et celle du 08-11 sont au dépôt. Rien n'est écrit dans la racine.
⑤ SORTIE — Un code de sortie : 0 si Z0 est vert et que chaque sabotage demandé rougit au moins un cas ; 1 sinon ; 2 si
  l'épreuve n'a pas pu tourner (cible de sabotage introuvable, fils sans verdict) — R-734.
  [rend: rien]
⑥ TRAITEMENT — ① préparer la racine de travail (programmes/ copié, le reste relié entrée par entrée) ; ② appliquer le
  sabotage (un texte présent UNE fois, sinon code 2) ; ③ jouer F1 à F9 dans un processus neuf ; ④ relever les rouges.
⑦ UNITÉ — Des lignes de cours ; des séances × sociétés.
⑧ POURQUOI — R-731 (épreuves avec sabotages, vraies données) ; R-732 : F1 part d'une VRAIE ligne (Edenred, le
  2023-06-19, jour d'entrée dans l'indice, lue dans A_VERSER et dans le témoin). A-1377 ① (décision de Jean-Luc du
  10-12-2026 à 17h33) : compléter les cours manquants par la méthode du comblement déjà fait.
⑨ CE QUI CLOCHE — F4 compte l'écart de mesure à partir des lignes versées : il suppose que chaque ligne versée dans les
  années d'examen comble une séance de présence que la garde comptait (vrai par construction de `choisir`, filtré
  sur les séances de présence). Aucune stratégie n'est jouée (regard unique). Le volume n'est pas éprouvé.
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

ANCIEN = ("archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Mer_02-12-2026_18h50_REMPLACE_PAR_LE_TEMOIN_DU"
          "_10-12-2026_FINS_DE_SERIES.csv")
ETUDE = "etudes/FINS_DE_SERIES_PAR_YAHOO_Jeu_10-12-2026"
A_VERSER = ETUDE + "/sorties/A_VERSER.csv"
SERIES = ETUDE + "/sorties/SERIES_RECONSTRUITES.csv"
PROG = "programmes/COMBLER_LES_FINS_DE_SERIES.py"
ASSEMBLER = "programmes/ASSEMBLER_LES_VINGT_ANS.py"
# la VRAIE ligne de R-732, telle qu'écrite dans A_VERSER (Edenred, jour de son retour dans l'indice)
VRAIE_LIGNE_DEBUT = "EDENRED,2023-06-19,"
SABOTAGES = {
    # nom : (fichier, texte visé, remplacement, ce que le sabotage retire)
    "S1": (PROG, 'or r["date"] not in presence.get(n, {}).get("jours", ())', "",
           "le filtre « séance de présence dans l'indice » est retiré"),
    "S2": (PROG, '        if (r["valeur"], r["date"]) in ecartees_avant:\n            continue\n', "",
           "ce que l'étude du 08-11 avait écarté redevient versable"),
    "S3": (SERIES, "133.8000,135.6500,889632,", "133.8000,136.6500,889632,",
           "la barre reconstruite de la veille de Valeo devient fausse (raccord)"),
    "S4": (ASSEMBLER, '(FINS_DE_SERIES, LISTE_FINS_DE_SERIES, "⑤ A_VERSER fins de séries (A-1377)",\n'
                      '                                          "⑤ FINS DE SÉRIES")', "",
           "l'assemblage ne lit plus la part ⑤"),
    "S5": (A_VERSER, VRAIE_LIGNE_DEBUT, "EDENRED,2023-06-18,",
           "une ligne versée change de date"),
    "S6": (PROG, 'examen = {x[2]: x for x in detail_examen if x[5] != "hors univers par décision"}',
           "examen = {x[2]: x for x in detail_examen}", "les envois reprennent une société hors univers par décision"),
    # S6 VISE F9 depuis le 11-12-2026 : sur les vraies mesures, la ligne ne vient plus (A-1383, voir F9 ⑧)
    "S7": (PROG, "DEUX_ANS = 730", "DEUX_ANS = 7300", "un envoi peut dépasser deux ans"),
}
NOMS_DES_CAS = 9


def relier(racine, dossier, rel_a_saboter):
    """Fabrique la racine de travail : programmes/ copié, le reste relié entrée par entrée, le fichier visé copié.

    ① RÔLE — Isoler chaque passage du dépôt éprouvé.
    ② CONTEXTE D'APPEL — `passage`.
    ③ ENTRÉE — `racine` · `dossier` : vide · `rel_a_saboter` : chemin relatif du fichier à saboter, ou None.
    ④ CONDITIONS D'ENTRÉE — racine/programmes existe.
    ⑤ SORTIE — UNE valeur : le chemin absolu du fichier à saboter (vraie copie), ou None. [rend: 1]
    ⑥ TRAITEMENT — copier programmes/ ; pour donnees, temoins, archives, etudes, gouvernance : un vrai dossier dont
      chaque entrée est un lien ; le chemin du fichier visé : chaque dossier lié devient un vrai dossier de liens, le
      fichier une copie.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `os.walk` ne suit pas un dossier lié (`trouver` du juge) ; écrire à travers un lien écrirait le dépôt.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `dossier`.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(dossier, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    for d in ("donnees", "temoins", "archives", "etudes", "gouvernance"):
        if os.path.isdir(os.path.join(racine, d)):
            os.makedirs(os.path.join(dossier, d))
            for e in os.listdir(os.path.join(racine, d)):
                os.symlink(os.path.join(racine, d, e), os.path.join(dossier, d, e))
    if not rel_a_saboter:
        return None
    courant = dossier
    morceaux = rel_a_saboter.split("/")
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


def cas(dossier):
    """Joue F1 à F9 dans ce processus ; imprime une ligne par cas.

    ① RÔLE — Le corps des épreuves.
    ② CONTEXTE D'APPEL — `main`, dans un processus fils (`--cas`).
    ③ ENTRÉE — `dossier` : la racine de travail.
    ④ CONDITIONS D'ENTRÉE — Celles du programme.
    ⑤ SORTIE — Rien ; imprime « VERT |ROUGE <cas> — <détail> ». [rend: rien]
    ⑥ TRAITEMENT — Charger les programmes de `dossier` ; jouer F1 à F9, chacun protégé (une exception rougit le cas).
    ⑦ UNITÉ — Lignes ; séances × sociétés.
    ⑧ POURQUOI — Un processus neuf par passage : les modules ne se mélangent pas entre sabotages.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit des fichiers ; aucune écriture.
    ⑪ TERMINAISON — Rend la main ; lectures de fichiers finis.
      [sort: non]
    """
    sys.path.insert(0, os.path.join(dossier, "programmes"))
    os.chdir(dossier)
    import COMBLER_LES_FINS_DE_SERIES as F
    import ASSEMBLER_LES_VINGT_ANS as A
    import PREPARER_LA_MOULINETTE_D_ESSAI as P
    import CONTRATS_DES_FICHIERS as C
    vivant = P.COURS_DES_VINGT_ANS
    etat = {}

    def lignes(rel):
        """Rend les lignes d'un fichier CSV sans l'en-tête, lues une fois

        ① RÔLE — Rend les lignes d'un fichier sans l'en-tête, mémorisées.
        ② CONTEXTE D'APPEL — Les cas.
        ③ ENTRÉE — `rel` : chemin relatif à la racine de travail.
        ④ CONDITIONS D'ENTRÉE — Le fichier existe.
        ⑤ SORTIE — UNE valeur : liste de textes. [rend: 1]
        ⑥ TRAITEMENT — lire, couper, retirer l'en-tête.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Les témoins font 27 Mo.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit un fichier.
        ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        if rel not in etat:
            with open(os.path.join(dossier, rel), encoding="utf-8") as h:
                etat[rel] = h.read().splitlines()[1:]
        return etat[rel]

    def cle(ligne):
        """Rend la ligne de A_VERSER écrite sous sa clé de lecture, telle que l'assemblage l'écrit

        ① RÔLE — Traduire « EDENRED,… » en « EDEN,… » par la règle de l'assemblage.
        ② CONTEXTE D'APPEL — F1, F2.
        ③ ENTRÉE — `ligne` : texte CSV de A_VERSER.
        ④ CONDITIONS D'ENTRÉE — Valeur présente dans la LISTE de l'étude.
        ⑤ SORTIE — UNE valeur : le texte CSV sous la clé. [rend: 1]
        ⑥ TRAITEMENT — ISIN par la LISTE ; clé par `A.cle_d_une_societe_sortie`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — R-708 : la clé de l'assemblage, pas une table recopiée.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit deux fichiers (une fois).
        ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        if "ident" not in etat:
            etat["ident"] = A.identites(A.lire_csv(A.IDENTITES))
            etat["isin"] = {r["valeur"]: r["isin"] for r in A.lire_csv(A.LISTE_FINS_DE_SERIES)}
        x = next(csv.reader([ligne]))
        m = A.cle_d_une_societe_sortie(*etat["ident"], etat["isin"][x[0]], x[1])[0]
        return ",".join([m] + x[1:])

    def un(nom, f):
        """Joue un cas et imprime son verdict

        ① RÔLE — Joue un cas et imprime son verdict.
        ② CONTEXTE D'APPEL — `cas`.
        ③ ENTRÉE — `nom` · `f` : fonction sans argument rendant (vrai/faux, détail).
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien. [rend: rien]
        ⑥ TRAITEMENT — appeler `f` ; une exception devient un rouge.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — R-734 : une exception ne passe jamais pour un vert.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Imprime.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        try:
            ok, detail = f()
        except Exception as e:   # une exception est un rouge, jamais un arrêt de l'épreuve
            ok, detail = False, "%s : %s" % (type(e).__name__, e)
        print("%s %s — %s" % ("VERT " if ok else "ROUGE", nom, detail), flush=True)

    def f1():
        """F1 — la vraie ligne d'Edenred du 2023-06-19 est dans A_VERSER, sourcée, et au témoin vivant sous EDEN

        ① RÔLE — R-732 : une vraie ligne, de bout en bout. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : vrai si conforme ; le détail. [rend: 2]
        ⑥ TRAITEMENT — chercher la ligne ; exiger « yahoo_reconstruit palier » et un facteur lisible ; la retrouver,
          traduite, dans le témoin vivant. ⑦ UNITÉ — —. ⑧ POURQUOI — A-1377 ① : « source écrite pour chaque cours ».
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        l = [x for x in lignes(A_VERSER) if x.startswith(VRAIE_LIGNE_DEBUT)]
        ok = (len(l) == 1 and "yahoo_reconstruit palier" in l[0] and F.facteur(l[0]) is not None
              and cle(l[0]) in set(lignes(vivant)))
        return ok, "%d ligne(s) · %s" % (len(l), l[0][:90] if l else "ABSENTE")

    def f2():
        """F2 — le témoin vivant = l'ancien + exactement les lignes de A_VERSER, sous leur clé

        ① RÔLE — Rien d'autre n'est entré, rien n'est sorti. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — différences d'ensembles. ⑦ UNITÉ — Lignes. ⑧ POURQUOI — Jamais d'écrasement silencieux.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        ancien, nouveau = set(lignes(ANCIEN)), set(lignes(vivant))
        verse = {cle(x) for x in lignes(A_VERSER)}
        ok = not (ancien - nouveau) and (nouveau - ancien) == verse and len(verse) > 0
        return ok, "perdues %d · entrées %d · A_VERSER %d" % (len(ancien - nouveau), len(nouveau - ancien), len(verse))

    def f3():
        """F3 — `choisir` sur l'ancien témoin retrouve A_VERSER à l'identique, sans refus

        ① RÔLE — Le fichier versé est bien celui que le programme fabrique. ② CONTEXTE D'APPEL — `cas`.
        ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — `F.choisir(dossier, ETUDE, ANCIEN)` ; comparer aux lignes du fichier.
        ⑦ UNITÉ — Lignes. ⑧ POURQUOI — Ce qu'un programme peut faire, un programme le fait (R-754).
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        if "choix" not in etat:
            etat["choix"] = F.choisir(dossier, ETUDE, ANCIEN)
        retenues, _, refus = etat["choix"]
        fab = {",".join(x) for x in retenues}
        ok = not refus and fab == set(lignes(A_VERSER))
        return ok, "fabriquées %d · fichier %d · refus %d %s" % (len(fab), len(lignes(A_VERSER)), len(refus), refus[:1])

    def f4():
        """F4 — raccords : au moins un mesuré, aucun hors tolérance ; rien de ce que l'étude du 08-11 a écarté

        ① RÔLE — La continuité avec la veille et le lendemain, et le respect des écarts d'hier.
        ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — F3 a tourné ou tourne ici.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — verdicts des raccords ; Alstom 2016-01-20 (« identité à trancher », 08-11) absente de A_VERSER.
        ⑦ UNITÉ — —. ⑧ POURQUOI — PROVENANCE du 08-11 : 3 séances d'Alstom écartées exprès.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        if "choix" not in etat:
            etat["choix"] = F.choisir(dossier, ETUDE, ANCIEN)
        rac = etat["choix"][1]
        oks = sum(1 for x in rac if x[7] == "ok")
        hors = [x for x in rac if x[7] == "HORS TOLÉRANCE"]
        alstom = [x for x in etat["choix"][0] if x[0] == "ALSTOM" and x[1] == "2016-01-20"]
        return oks > 0 and not hors and not alstom, "raccords ok %d · hors %d · Alstom 2016-01-20 %s" % (
            oks, len(hors), "VERSÉE" if alstom else "non versée")

    def f5():
        """F5 — l'assemblage refait le témoin vivant à l'identique

        ① RÔLE — Le témoin vient du chemin prévu, pas d'une écriture à la main. ② CONTEXTE D'APPEL — `cas`.
        ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — `A.assembler(dossier, fin du contrat)` ; comparer les lignes et l'absence de refus.
        ⑦ UNITÉ — Lignes. ⑧ POURQUOI — R-708 ; le versement passe par l'assemblage (A-1377, consigne du 10-12).
        ⑨ CE QUI CLOCHE — Environ 30 s. ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        refait, comptes = A.assembler(dossier, C.FICHIERS_DE_COURS_FIGES[vivant]["fin"])
        os.chdir(dossier)
        ok = not comptes["refus"] and {",".join(x) for x in refait} == set(lignes(vivant))
        return ok, "refait %d · témoin %d · part ⑤ %s · refus %s" % (
            len(refait), len(lignes(vivant)), comptes["par_part"].get("⑤ A_VERSER fins de séries (A-1377)"),
            comptes["refus"])

    def mesures():
        """Rend les mesures du juge sur l'ancien et le vivant, années d'examen, et les détails par année du vivant

        ① RÔLE — Mesurer une fois pour F6 à F8. ② CONTEXTE D'APPEL — F6, F7, F8. ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Les deux témoins déclarés au contrat. ⑤ SORTIE — UNE valeur : dictionnaire. [rend: 1]
        ⑥ TRAITEMENT — `F.mesurer` sur les deux témoins. ⑦ UNITÉ — Séances × sociétés.
        ⑧ POURQUOI — R-708 : la mesure de la garde M. ⑨ CE QUI CLOCHE — Environ 25 s.
        ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        if "mes" not in etat:
            debut, fin = C.FRONTIERE_70_30_DECIDEE, C.fenetre_du_regard_unique()[1]
            annees = [(a, "%d-01-01" % a if a > 2000 else "2000-01-03", "%d-12-31" % a) for a in range(2000, 2024)]
            m_anc = F.mesurer(dossier, ANCIEN, [(debut, fin)])[0]
            m_viv = F.mesurer(dossier, vivant, [(debut, fin)] + [(d, f) for _, d, f in annees])
            etat["mes"] = {"debut": debut, "fin": fin, "ancien": m_anc, "vivant": m_viv[0],
                           "annees": list(zip([a for a, _, _ in annees], (m[5] for m in m_viv[1:])))}
        return etat["mes"]

    def f6():
        """F6 — le manque des années d'examen baisse EXACTEMENT du nombre de séances versées dans ces années

        ① RÔLE — La mesure d'après, rapportée à la mesure d'avant. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — M ancien − M vivant = lignes de A_VERSER datées dans [début, fin] ; ArcelorMittal inchangée.
        ⑦ UNITÉ — Séances × sociétés. ⑧ POURQUOI — Consigne du 10-12-2026 : dire précisément ce qui reste.
        ⑨ CE QUI CLOCHE — Le ⑨ du fichier. ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        m = mesures()
        dans = sum(1 for x in lignes(A_VERSER) if m["debut"] <= x.split(",")[1] <= m["fin"])
        arc = lambda r: sum(x[0] for x in r[5] if x[5] == "hors univers par décision")
        ok = m["ancien"][0] - m["vivant"][0] == dans > 0 and arc(m["ancien"]) == arc(m["vivant"])
        return ok, "avant %d · après %d · versées dans les années d'examen %d · hors univers %d" % (
            m["ancien"][0], m["vivant"][0], dans, arc(m["vivant"]))

    def f7():
        """F7 — chaque société qui manque encore dans les années d'examen a un envoi ABC ; aucune hors univers

        ① RÔLE — La liste pour Jean-Luc est complète et propre. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — `F.envois_abc` sur les mesures ; comparer les clés.
        ⑦ UNITÉ — —. ⑧ POURQUOI — Annexe n°43 : la liste exacte, pour un téléchargement de Jean-Luc.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        m = mesures()
        _, envois = F.envois_abc(m["annees"], m["vivant"][5])
        voulues = {x[2] for x in m["vivant"][5] if x[5] != "hors univers par décision"}
        hors = {x[2] for x in m["vivant"][5] if x[5] == "hors univers par décision"}
        cles = {x[1] for x in envois}
        return cles == voulues and not (cles & hors), "envois %d · sociétés %d (voulues %d) · hors univers %s" % (
            len(envois), len(cles), len(voulues), sorted(cles & hors))

    def f8():
        """F8 — aucun envoi ne dépasse deux ans, et les envois d'une société ne se chevauchent pas

        ① RÔLE — Un envoi ABC tient dans la limite relevée pour Unibail. ② CONTEXTE D'APPEL — `cas`.
        ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — durée de chaque envoi ≤ 730 jours (valeur écrite ICI, pas lue : c'est la limite d'ABC
          relevée le 31-10-2026, A-658, que le programme doit respecter). ⑦ UNITÉ — Jours de calendrier.
        ⑧ POURQUOI — A-658. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        import datetime as dt
        m = mesures()
        _, envois = F.envois_abc(m["annees"], m["vivant"][5])
        longs = [x for x in envois if (dt.date.fromisoformat(x[3]) - dt.date.fromisoformat(x[2])).days + 1 > 730]
        return not longs and envois, "envois %d · plus de deux ans %d %s" % (len(envois), len(longs), longs[:1])

    def f9():
        """F9 — les envois écartent EUX-MÊMES une société hors univers par décision, même si la mesure la leur passait

        ① RÔLE — Éprouver le filtre propre de `envois_abc` (⑥ ①), seul, sur la forme d'une vraie société écartée.
        ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — la garde M rend au moins une société
        « ecartee » (ArcelorMittal, A-410) ; sinon le cas rougit : il n'aurait plus d'objet, et cela se voit.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — ① la société écartée, lue par `JUGE_DES_STRATEGIES.manques_de_la_composition` sur le témoin
          vivant et les années d'examen (R-708, jamais un nom écrit ici) · ② sa ligne de détail écrite dans la forme
          de `resumer_les_manques` — (séances, société, clé, première, dernière, « hors univers par décision ») —,
          celle que la mesure rendait AVANT A-1383 · ③ ajoutée au détail des années d'examen et à celui de son année
          de début · ④ `F.envois_abc` : aucun envoi pour sa clé.
        ⑦ UNITÉ — —.
        ⑧ POURQUOI — Depuis A-1383 (décision de Jean-Luc du 10-12-2026 à 19h17, « 1 » à « Que ferait un expert ? » :
          ArcelorMittal est une EXCLUSION DÉCIDÉE, pas une donnée manquante), la garde M vide le manque d'une société
          écartée (`manques_de_la_composition`, « ecartee ») et `resumer_les_manques` ne la met plus au détail : le
          filtre `x[5] != "hors univers par décision"` de `envois_abc` ne voit plus jamais cette ligne sur les vraies
          mesures. Mesuré au passage 48695727904 (FinsDeSeries) : « S6 … : 0 cas rouge(s) · sabotages sans effet :
          ['S6'] » ; vert au passage 48658236985, avant la fusion d'A-1383. S6 était devenu une décoration (R-731 : une
          épreuve qui reste verte quand on retire ce qu'elle teste n'est pas une preuve). Le filtre reste une seconde
          défense, propre à la liste envoyée à Jean-Luc (annexe n°43) : F9 le juge seul, et S6 vise F9. Le retirer
          serait une suppression, qui demande l'accord de Jean-Luc (R-751 ⑩) : non fait.
        ⑨ CE QUI CLOCHE — La ligne est fabriquée dans la forme d'avant A-1383 à partir des VRAIES séances de la société
          écartée : aucune mesure du circuit ne la produit plus aujourd'hui.
        ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        m = mesures()
        J = F.module("JUGE_DES_STRATEGIES")
        mnemo = J.table_mnemoniques(J.trouver(dossier, "REFERENTIEL_VALEURS"))
        cours, lec = J.lire_par_le_lecteur(dossier, vivant, mnemo)
        man = J.manques_de_la_composition(dossier, cours, lec, mnemo, m["debut"], m["fin"])
        ecartees = sorted((k, s) for k, s in man.items() if s["ecartee"] and s["jours"])
        if not ecartees:
            return False, "aucune société écartée par la garde M : le cas n'a plus d'objet"
        k, s = ecartees[0]
        ligne = (len(s["jours"]), s["societe"], k, s["jours"][0], s["jours"][-1], "hors univers par décision", "")
        annees = m["annees"] + [(int(ligne[3][:4]), [ligne])]
        _, envois = F.envois_abc(annees, m["vivant"][5] + [ligne])
        pris = [x for x in envois if x[1] == k]
        return not pris, "société écartée %s (clé %s, %d séances de présence %s..%s) · envois pour elle %d" % (
            s["societe"], k, ligne[0], ligne[3], ligne[4], len(pris))

    for nom, f in (("F1 une vraie ligne d'Edenred, sourcée, au témoin sous EDEN", f1),
                   ("F2 témoin vivant = ancien + A_VERSER, rien d'autre", f2),
                   ("F3 choisir retrouve A_VERSER à l'identique, sans refus", f3),
                   ("F4 raccords justes ; rien de ce que le 08-11 avait écarté", f4),
                   ("F5 l'assemblage refait le témoin vivant", f5),
                   ("F6 le manque baisse exactement du versé", f6),
                   ("F7 un envoi ABC par société qui manque, aucune hors univers", f7),
                   ("F8 aucun envoi de plus de deux ans", f8),
                   ("F9 les envois écartent eux-mêmes une société hors univers par décision", f9)):
        un(nom, f)


def passage(racine, sabotage):
    """Un passage : racine de travail, sabotage, cas dans un processus neuf ; rend les rouges.

    ① RÔLE — Isoler chaque passage.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` · `sabotage` : nom ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des cas rouges, ou None si le passage n'a pas pu tourner ; le texte du fils.
      [rend: 2]
    ⑥ TRAITEMENT — `relier`, le sabotage, puis le fils `--cas`, délai 900 s ; il doit imprimer les huit cas.
    ⑦ UNITÉ — Des secondes (délai).
    ⑧ POURQUOI — R-734 : un passage qui n'a pas tourné ne passe jamais pour vert ; un texte visé zéro ou deux fois
      rendrait le sabotage muet.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit puis efface un dossier temporaire.
    ⑪ TERMINAISON — Rend la main ; le fils peut être arrêté au délai (rendu None).
      [sort: non]
    """
    d = tempfile.mkdtemp(prefix="fins_de_series_")
    try:
        rel, a, b = (SABOTAGES[sabotage][:3] if sabotage else (None, None, None))
        p = relier(racine, d, rel)
        if sabotage:
            t = open(p, encoding="utf-8", newline="").read()
            if t.count(a) != 1:
                return None, "cible du sabotage %s trouvée %d fois (une attendue)" % (sabotage, t.count(a))
            open(p, "w", encoding="utf-8", newline="").write(t.replace(a, b))
        try:
            r = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), "--cas", d],
                               capture_output=True, text=True, timeout=900)
        except subprocess.TimeoutExpired:
            return None, "délai dépassé"
        sortie = [l for l in r.stdout.splitlines() if l.startswith(("VERT ", "ROUGE"))]
        if len(sortie) != NOMS_DES_CAS:
            return None, r.stdout + r.stderr
        return [l for l in sortie if l.startswith("ROUGE")], r.stdout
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
        print("usage : EPREUVES_DES_FINS_DE_SERIES <racine> [--saboter[=S1,...]] — racine sans programmes/")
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
        print("== %s %s : %d cas rouge(s) %s" % (s, SABOTAGES[s][3], len(r), [x.split(" — ")[0][6:8] for x in r]),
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
