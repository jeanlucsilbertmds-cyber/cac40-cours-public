#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""COMBLER_LES_FINS_DE_SERIES.py — Jeu 10-12-2026 (Paris), BACKLOG A-1377 ①. Simulation uniquement.

① RÔLE — Compléter les FINS DE SÉRIES des sociétés sorties du CAC 40 dans le fichier des 20 ans (le témoin), par la
  méthode du comblement déjà fait : les cours Yahoo ramenés au cours brut de Paris palier par palier, chaque palier
  fondé sur des points de Paris (bnains jusqu'au 2017-02-28, cours des copies Boursorama archivées ensuite), la source
  écrite sur chaque ligne. Deux temps : « preparer » choisit les lignes à verser et écrit la liste montrée à Jean-Luc ;
  « mesurer », après le nouvel assemblage, mesure ce qui manque encore et écrit les envois qui restent à faire.
② CONTEXTE D'APPEL — À la main, par le Chat ou un agent, dans cet ordre :
  1. python3 etudes/VINGT_ANS_PAR_YAHOO_Dim_08-11-2026/programmes/reconstruire_les_sorties.py <racine> <étude>
     (la reconstruction du 08-11, appelée telle quelle : elle écrit <étude>/sorties/SERIES_RECONSTRUITES.csv) ;
  2. python3 programmes/COMBLER_LES_FINS_DE_SERIES.py <racine> preparer [--etude=<étude>] [--ecrire] ;
  3. python3 programmes/ASSEMBLER_LES_VINGT_ANS.py <racine> --coupure=<fin du témoin> --ecrire (nouveau témoin) ;
  4. python3 programmes/COMBLER_LES_FINS_DE_SERIES.py <racine> mesurer [--etude=<étude>] [--temoin=<nouveau>] [--ecrire].
  Son épreuve : tests/EPREUVES_DES_FINS_DE_SERIES_Jeu_10-12-2026.py.
③ ENTRÉE — La ligne de commande : la racine, le mot « preparer » ou « mesurer », et en option `--etude=` (dossier de
  l'étude, relatif à la racine ; par défaut ETUDE), `--temoin=` (le témoin lu ; par défaut le témoin des 20 ans de la
  moulinette, PREPARER_LA_MOULINETTE_D_ESSAI.COURS_DES_VINGT_ANS), `--ecrire`. Les fichiers : <étude>/yahoo/LISTE.csv
  (valeur, symbole, ISIN), <étude>/sorties/SERIES_RECONSTRUITES.csv, le témoin, la table des identités et celle des
  passages dans le CAC 40 (donnees/sources_indice/), le calendrier des séances.
④ CONDITIONS D'ENTRÉE — La reconstruction de l'étape 1 a tourné sur la même racine. « mesurer » : le témoin est déclaré
  au contrat des fichiers de cours figés (le juge refuse sinon).
⑤ SORTIE — UNE valeur : le code de sortie — 0 fait ; 1 refusé par un de ses contrôles (un raccord hors tolérance, une
  ligne sans facteur, une clé déjà au témoin), rien n'est écrit ; 2 n'a pas pu tourner (R-734). Avec --ecrire :
  « preparer » écrit <étude>/sorties/A_VERSER.csv et <étude>/COURS_VERSES_POUR_JEAN_LUC.md ; « mesurer » écrit
  <étude>/RESTE_A_COMBLER.csv et <étude>/ENVOIS_ABC_A_FAIRE_PAR_JEAN_LUC.csv.
  [rend: 1]
⑥ TRAITEMENT — `choisir` (lignes reconstruites ⇒ séances de présence dans l'indice absentes du témoin) · `raccorder`
  (continuité avec la veille et le lendemain du témoin) · `ecrire_la_preparation` · `mesurer` (le juge, sur le témoin
  donné) · `envois_abc` (ce qui reste, en envois de deux ans au plus) · `ecrire_la_mesure`.
⑦ UNITÉ — Euros par titre ; titres échangés (volume de Yahoo, PAS celui de Paris, écrit dans la source) ; séances ×
  sociétés pour les mesures.
⑧ POURQUOI — DÉCISION DE JEAN-LUC du Jeu 10-12-2026 à 17h33 (BACKLOG A-1377 ①), « 1 » à « je suis mes recommandations
  1 à 3 ? » : « les cours manquants des 8 sociétés sont complétés par la méthode du comblement déjà fait (source écrite
  pour chaque cours) ». Mesure qui l'a motivée (le Chat, 10-12-2026 vers 13h50) : 3 657 séances × sociétés de la
  composition du CAC 40 sans cours dans la fenêtre du regard unique (2018-10-15 → 2023-12-29), dont 1 336 ArcelorMittal
  (hors univers par décision A-410) ; tant qu'elles manquent, la garde M refuse tout verdict « composition du jour ».
  R-109 : combler un trou est une décision de Jean-Luc ; cette décision vaut accord pour la méthode, et la liste des
  cours versés lui est montrée (COURS_VERSES_POUR_JEAN_LUC.md). R-708 (deux implémentations d'une même chose divergent
  toujours) : la reconstruction, la présence dans l'indice, la clé d'une société sortie et la mesure sont APPELÉES,
  jamais réécrites. RAISON MESURÉE DE LA RÈGLE « RIEN APRÈS LE DERNIER POINT DE PARIS » : Yahoo applique des
  ajustements cachés (Vivendi : facteur 0,4013 jusqu'au 2021-05-14, 1,0000 dès le 2021-10-29 — la distribution
  d'Universal Music ; Atos 56,51 → 74,29 en 2019) ; prolonger un palier au-delà de son dernier point peut écrire des
  cours faux de 60 %.
⑨ CE QUI CLOCHE — Le contrôle des paliers est CIRCULAIRE après 2017 (limite écrite au PROVENANCE du 08-11) : un palier
  fondé sur un seul point Boursorama (Valeo 2016-06-01 → 2019-03-21 : un point, le 2019-03-21) repose sur ce point.
  Les VOLUMES sont ceux de Yahoo. Le raccord ne se mesure que là où le témoin a une barre la veille ou le lendemain ;
  ailleurs il est dit « non mesurable ». Peugeot (UG.PA) et TechnipFMC (FTI.PA) n'ont plus de série chez Yahoo
  (404 le 10-12-2026) : ils restent entiers dans RESTE_A_COMBLER. Les envois ABC sont à faire par Jean-Luc lui-même
  (conditions d'ABC, annexe n°43 : aucun téléchargement automatique) ; leur versement n'est pas encore écrit (BACKLOG).
⑩ EFFET — Lit des fichiers. Avec --ecrire, écrit les deux fichiers du temps choisi, dans l'étude seulement : jamais
  le témoin, jamais le fichier maître.
⑪ TERMINAISON — Rend la main : lectures de fichiers finis, aucun appel réseau. Aucun de mes appels ne peut ne pas
  revenir.

⑫ DÉFINITIONS —
  le témoin : le fichier des 20 ans figé sous temoins/, lu par le juge avec --cours=.
  une séance de présence : une séance du calendrier où un code ISIN de la société a un passage dans le CAC 40
    (table PASSAGES_DANS_LE_CAC40.csv).
  un palier : une période où le rapport « clôture Yahoo ÷ clôture de Paris » est constant, mesuré sur des points de
    Paris ; seules ses séances entre son premier et son dernier point sont reconstruites.
  le raccord : la barre reconstruite d'une séance où le témoin a déjà une barre de Paris, comparée à celle-ci.
"""
import csv
import datetime
import os
import re
import sys
from collections import defaultdict
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.dont_write_bytecode = True

ETUDE = os.path.join("etudes", "FINS_DE_SERIES_PAR_YAHOO_Jeu_10-12-2026")
DEBUT_DES_VINGT_ANS = "2000-01-03"
ENTETE_A_VERSER = ["valeur", "date", "open", "high", "low", "close", "volume", "source"]
MOTIF_FACTEUR = re.compile(r"facteur (\d+\.\d+)")
DEUX_ANS = 730          # jours de calendrier : un envoi ABC couvre deux ans au plus (Unibail, A-658, 31-10-2026)
PARIS = ZoneInfo("Europe/Paris")
# OÙ JEAN-LUC DÉPOSE LES FICHIERS ABC, au nom du précédent d'Unibail (donnees/sources_abc/bruts_abc_31-10-2026/,
# « abc_<ISIN>_<du>_<au>.csv », A-658) : un dossier par jour de téléchargement, fichiers gardés tels que téléchargés.
DEPOT_ABC = "donnees/sources_abc/bruts_abc_10-12-2026"


def module(nom):
    """Charge un programme du dossier programmes/ par son nom.

    ① RÔLE — Appeler les fonctions des autres programmes au lieu de les réécrire (R-708).
    ② CONTEXTE D'APPEL — Toutes les fonctions de ce programme.
    ③ ENTRÉE — `nom` : le nom du fichier sans « .py ».
    ④ CONDITIONS D'ENTRÉE — Le fichier existe à côté de ce programme.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — `importlib.import_module` (le dossier est au chemin de recherche).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un seul chargement par processus : les modules se partagent entre appels.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute les déclarations du module.
    ⑪ TERMINAISON — Rend la main ou lève ImportError.
      [sort: non]
    """
    import importlib
    return importlib.import_module(nom)


def lire_csv(chemin):
    """Lit un fichier CSV en dictionnaires.

    ① RÔLE — Lire une table, BOM toléré.
    ② CONTEXTE D'APPEL — `choisir`, `mesurer`.
    ③ ENTRÉE — `chemin` : le fichier.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe, en UTF-8.
    ⑤ SORTIE — UNE valeur : la liste des lignes, chacune un dictionnaire.
      [rend: 1]
    ⑥ TRAITEMENT — csv.DictReader.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def lire_le_temoin(chemin):
    """Range les barres du témoin par clé de lecture.

    ① RÔLE — Savoir quelles séances le témoin porte déjà, et leur clôture, pour chaque clé.
    ② CONTEXTE D'APPEL — `choisir`.
    ③ ENTRÉE — `chemin` : le témoin.
    ④ CONDITIONS D'ENTRÉE — L'en-tête du fichier maître (valeur, date, …, close en sixième colonne).
    ⑤ SORTIE — UNE valeur : {clé : {date : clôture}}.
      [rend: 1]
    ⑥ TRAITEMENT — Un passage sur le fichier.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — Une clé (valeur, date) déjà au témoin n'est jamais réécrite (l'assemblage le refuserait).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit un fichier de 27 Mo.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    out = defaultdict(dict)
    for r in lire_csv(chemin):
        out[r["valeur"]][r["date"]] = float(r["close"])
    return out


def facteur(source):
    """Lit le facteur écrit dans la source d'une ligne reconstruite.

    ① RÔLE — Rendre le facteur « clôture Yahoo ÷ clôture de Paris » de la ligne.
    ② CONTEXTE D'APPEL — `choisir`.
    ③ ENTRÉE — `source` : la colonne 8, « yahoo_reconstruit palier N facteur F ; fondé sur … ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : F, ou None si la source n'en porte pas.
      [rend: 1]
    ⑥ TRAITEMENT — Expression régulière MOTIF_FACTEUR.
    ⑦ UNITÉ — Un rapport.
    ⑧ POURQUOI — Une ligne sans facteur lisible n'a pas de provenance vérifiable : elle est refusée par `choisir`.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    m = MOTIF_FACTEUR.search(source)
    return float(m.group(1)) if m else None


def choisir(racine, etude, temoin):
    """Choisit, parmi les lignes reconstruites, celles qui comblent une séance de présence absente du témoin.

    ① RÔLE — Le cœur de « preparer ».
    ② CONTEXTE D'APPEL — `main` (preparer) ; l'épreuve.
    ③ ENTRÉE — `racine` · `etude` : le dossier de l'étude, relatif à la racine · `temoin` : le témoin, relatif.
    ④ CONDITIONS D'ENTRÉE — Celles du ④ du programme.
    ⑤ SORTIE — TROIS valeurs : les lignes à verser (listes de huit textes, ordre ENTETE_A_VERSER) ; les raccords
      (listes [valeur, clé, date du raccord, côté, clôture du témoin, clôture reconstruite, écart, verdict]) ; les refus
      (textes). Exemple mesuré le 10-12-2026 sur le témoin du 02-12 : 1 351 lignes (Edenred 628, Valeo 723, dont 249
      dans les années d'examen), 7 raccords « ok », 0 refus.
      [rend: 3]
    ⑥ TRAITEMENT — ① LISTE : valeur → ISIN · ② identités (`ASSEMBLER.identites`) ; clé et numéro d'une barre par
      `ASSEMBLER.cle_d_une_societe_sortie` (la règle de l'assemblage) · ③ présence par numéro
      (`JUGE.presence_des_societes`, 2000-01-03 → dernière date du témoin) · ④ une ligne est retenue si sa date est
      une séance de présence de sa société et que (clé, date) n'est pas au témoin ; une ligne sans facteur lisible est
      un refus ; une ligne que l'étude du 08-11 a reconstruite SANS la verser (A.YAHOO_SORTIES et sa
      SERIES_RECONSTRUITES.csv) n'est pas retenue · ⑤ `raccorder`.
    ⑦ UNITÉ — Des lignes ; des euros.
    ⑧ POURQUOI — Le ⑧ du programme ; l'ancien A_VERSER (08-11) ne versait déjà que des jours-membres manquants.
    ⑨ CE QUI CLOCHE — Une société sans ligne d'identité pour son ISIN, ou au mnémonique « non trouvé », n'est pas
      versée, sans refus ni message (TechnipFMC ne passe pas par ici : aucune série Yahoo). Des séances isolées absentes
      des archives bnains au milieu d'une période de présence sont comblées aussi (Valeo 2000-10-13, 2015-03-30,
      2015-03-31, 2016-02-11, mesuré le 10-12-2026, raccords à 0,0000 des deux côtés).
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ou lève OSError / ValueError.
      [sort: non]
    """
    A = module("ASSEMBLER_LES_VINGT_ANS")
    J = module("JUGE_DES_STRATEGIES")
    os.chdir(racine)
    isin_de = {r["valeur"]: r["isin"] for r in lire_csv(os.path.join(etude, "yahoo", "LISTE.csv"))}
    par_isin, ouverts = A.identites(A.lire_csv(A.IDENTITES))
    barres = lire_le_temoin(temoin)
    fin = max(d for s in barres.values() for d in s)
    presence = J.presence_des_societes(racine, DEBUT_DES_VINGT_ANS, fin)
    # CE QUE L'ÉTUDE DU 08-11 A RECONSTRUIT SANS LE VERSER RESTE NON VERSÉ : son recomptage l'a écarté exprès (Alstom
    # 20, 21, 22-01-2016, « identité à trancher », co-cotation N3 — PROVENANCE du 08-11). Une propriété, pas une liste.
    ancienne = os.path.dirname(A.YAHOO_SORTIES)
    versees_avant = {(r["valeur"], r["date"]) for r in lire_csv(A.YAHOO_SORTIES)}
    ecartees_avant = {(r["valeur"], r["date"]) for r in lire_csv(os.path.join(ancienne, "SERIES_RECONSTRUITES.csv"))
                      } - versees_avant
    reco = defaultdict(dict)
    retenues, refus = [], []
    for r in lire_csv(os.path.join(etude, "sorties", "SERIES_RECONSTRUITES.csv")):
        isin = isin_de.get(r["valeur"])
        if isin is None:
            refus.append("%s : valeur absente de LISTE.csv" % r["valeur"])
            continue
        m, n = A.cle_d_une_societe_sortie(par_isin, ouverts, isin, r["date"])
        if m is None:
            continue
        reco[m][r["date"]] = (r, n)
        if r["date"] > fin or r["date"] not in presence.get(n, {}).get("jours", ()) or r["date"] in barres.get(m, {}):
            continue
        if (r["valeur"], r["date"]) in ecartees_avant:
            continue
        if facteur(r["source"]) is None:
            refus.append("%s %s : source sans facteur lisible" % (r["valeur"], r["date"]))
            continue
        retenues.append([r[c] for c in ENTETE_A_VERSER])
    cle_de = {}
    for v, d, *_ in retenues:
        cle_de[v] = A.cle_d_une_societe_sortie(par_isin, ouverts, isin_de[v], d)[0]
    raccords = raccorder(retenues, cle_de, reco, barres, A.R.TOLERANCE)
    refus += ["raccord hors tolérance : %s %s %s le %s (témoin %s, reconstruit %s, écart %s)"
              % (x[0], x[1], x[3], x[2], x[4], x[5], x[6]) for x in raccords if x[7] == "HORS TOLÉRANCE"]
    return retenues, raccords, refus


def raccorder(retenues, cle_de, reco, barres, tolerance):
    """Contrôle la continuité de chaque plage versée avec la veille et le lendemain du témoin.

    ① RÔLE — Mesurer, aux deux bords de chaque plage versée, que le facteur appliqué rend la barre de Paris déjà au
      témoin : la reconstruction de la veille (ou du lendemain) doit retrouver sa clôture.
    ② CONTEXTE D'APPEL — `choisir`.
    ③ ENTRÉE — `retenues` : les lignes choisies · `cle_de` : valeur → clé de lecture · `reco` : {clé : {date : (ligne
      reconstruite, numéro)}} · `barres` : le témoin rangé · `tolerance` : l'écart admis (RECONSTRUIRE.TOLERANCE).
    ④ CONDITIONS D'ENTRÉE — Clôtures positives.
    ⑤ SORTIE — UNE valeur : la liste des raccords [valeur, clé, date du raccord, côté (« veille » / « lendemain »),
      clôture du témoin, clôture reconstruite, écart signé (fraction), verdict « ok » / « HORS TOLÉRANCE » /
      « non mesurable »]. Exemple mesuré le 10-12-2026 : Valeo veille 2016-05-31 « ok » ; Edenred veille
      « non mesurable » (aucune barre au témoin le 2023-06-16, Edenred hors de l'indice).
      [rend: 1]
    ⑥ TRAITEMENT — ① plages : dates retenues consécutives dans la série reconstruite de la clé · ② veille : la date de la
      série reconstruite juste avant la plage ; lendemain : juste après · ③ si le témoin a une barre ce jour-là :
      écart = reconstruite ÷ témoin − 1, comparé à `tolerance` ; sinon « non mesurable ».
    ⑦ UNITÉ — Euros ; fractions.
    ⑧ POURQUOI — Consigne du Chat d'orchestration du 10-12-2026 (« continuité avec la veille et le lendemain ») ; c'est
      le contrôle du 08-11 (`R.reconstruire` séance par séance, seuil `R.TOLERANCE`) appliqué au bord du versement :
      un facteur faux (une division oubliée, un ajustement caché) y donne un écart franc (Vivendi : × 2,49).
    ⑨ CE QUI CLOCHE — La veille d'une plage qui commence à une ENTRÉE dans l'indice n'a pas de barre au témoin :
      non mesurable, le palier repose alors sur ses points de Paris seulement.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    par_cle = defaultdict(list)
    for x in retenues:
        par_cle[(x[0], cle_de[x[0]])].append(x[1])
    out = []
    for (v, k), dates in sorted(par_cle.items()):
        serie = sorted(reco[k])
        ix = {d: i for i, d in enumerate(serie)}
        plages = []
        for d in sorted(dates):
            if plages and ix[d] == ix[plages[-1][1]] + 1:
                plages[-1][1] = d
            else:
                plages.append([d, d])
        for debut, fin in plages:
            for cote, i in (("veille", ix[debut] - 1), ("lendemain", ix[fin] + 1)):
                if i < 0 or i >= len(serie):
                    out.append([v, k, "", cote, "", "", "", "non mesurable"])
                    continue
                d = serie[i]
                t = barres.get(k, {}).get(d)
                if t is None:
                    out.append([v, k, d, cote, "", "", "", "non mesurable"])
                    continue
                c = float(reco[k][d][0]["close"])
                e = c / t - 1
                out.append([v, k, d, cote, "%.4f" % t, "%.4f" % c, "%+.6f" % e,
                            "ok" if abs(e) <= tolerance else "HORS TOLÉRANCE"])
    return out


def plages(dates):
    """Groupe une liste de dates de séances consécutives (dans l'ordre donné) en plages.

    ① RÔLE — Dire « du … au … » au lieu d'une liste de séances.
    ② CONTEXTE D'APPEL — `ecrire_la_preparation`.
    ③ ENTRÉE — `dates` : les dates d'une même clé, triées.
    ④ CONDITIONS D'ENTRÉE — Dates AAAA-MM-JJ triées.
    ⑤ SORTIE — UNE valeur : liste de [première, dernière, nombre].
      [rend: 1]
    ⑥ TRAITEMENT — Un passage ; une plage est coupée quand deux dates sont à plus de 5 jours de calendrier.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Une fin de semaine ou un jour férié ne coupe pas une plage (5 jours au plus).
    ⑨ CE QUI CLOCHE — Un trou de moins de 5 jours de calendrier est absorbé dans la plage (le nombre reste juste).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    out = []
    for d in dates:
        j = datetime.date.fromisoformat(d)
        if out and (j - datetime.date.fromisoformat(out[-1][1])).days <= 5:
            out[-1][1] = d
            out[-1][2] += 1
        else:
            out.append([d, d, 1])
    return out


def ecrire_la_preparation(racine, etude, retenues, raccords, temoin):
    """Écrit le fichier à verser et la liste des cours versés pour Jean-Luc (R-109).

    ① RÔLE — Produire l'entrée ⑤ de l'assemblage et le texte que Jean-Luc lit.
    ② CONTEXTE D'APPEL — `main` (preparer --ecrire).
    ③ ENTRÉE — `racine`, `etude` · `retenues`, `raccords` (rendus par `choisir`) · `temoin` : le témoin lu.
    ④ CONDITIONS D'ENTRÉE — Aucun refus (vérifié par `main`).
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — A_VERSER.csv trié par valeur puis date ; COURS_VERSES_POUR_JEAN_LUC.md : une plage par ligne
      (société, du, au, séances, source de la première ligne), puis les raccords.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-109 (décision de Jean-Luc du 10-10-2026 : « tu ne fais pas de modification sans mon accord ») et
      A-1377 ① : « la liste des cours versés lui est montrée ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit deux fichiers dans l'étude ; lit l'horloge (Europe/Paris) pour l'en-tête.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    retenues = sorted(retenues, key=lambda x: (x[0], x[1]))
    with open(os.path.join(racine, etude, "sorties", "A_VERSER.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(ENTETE_A_VERSER)
        w.writerows(retenues)
    par_v = defaultdict(list)
    for x in retenues:
        par_v[x[0]].append(x)
    quand = datetime.datetime.now(PARIS).strftime("%a %d-%m-%Y %Hh%M")
    t = ["# COURS VERSÉS AU FICHIER DES 20 ANS — FINS DE SÉRIES (A-1377 ①) — %s (Paris)" % quand, "",
         "Simulation uniquement. Écrit par programmes/COMBLER_LES_FINS_DE_SERIES.py (preparer). R-109 : la liste des "
         "cours versés est montrée à Jean-Luc ; sa décision du 10-12-2026 à 17h33 vaut accord pour la méthode.", "",
         "Témoin lu : `%s`. Fichier versé : `%s/sorties/A_VERSER.csv` (%d lignes, une par séance, la source écrite "
         "sur chaque ligne). Les volumes sont ceux de Yahoo, pas ceux de Paris." % (temoin, etude, len(retenues)), "",
         "| société | du | au | séances | source de la première ligne |", "|---|---|---|---|---|"]
    for v in sorted(par_v):
        for a, b, n in plages([x[1] for x in par_v[v]]):
            src = next(x[7] for x in par_v[v] if x[1] == a)
            t.append("| %s | %s | %s | %d | %s |" % (v, a, b, n, src))
    t += ["", "## Raccords avec le témoin (veille et lendemain de chaque plage)", "",
          "| société | clé | date | côté | clôture du témoin | clôture reconstruite | écart | verdict |",
          "|---|---|---|---|---|---|---|---|"]
    t += ["| %s |" % " | ".join(x) for x in raccords]
    with open(os.path.join(racine, etude, "COURS_VERSES_POUR_JEAN_LUC.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(t) + "\n")


def mesurer(racine, temoin, periodes):
    """Mesure, par le juge, les séances × sociétés de la composition sans cours sur une ou plusieurs périodes.

    ① RÔLE — LA mesure d'avant et d'après : `JUGE_DES_STRATEGIES.composition_sans_cours`, appelée telle quelle.
    ② CONTEXTE D'APPEL — `main` (mesurer) ; l'épreuve.
    ③ ENTRÉE — `racine` · `temoin` : relatif à la racine · `periodes` : liste de (début, fin), AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — Le témoin est déclaré au contrat (sinon le lecteur le refuse) ; chaque période est dans le
      calendrier des séances.
    ⑤ SORTIE — UNE valeur : la liste, dans l'ordre des périodes, des six valeurs de `composition_sans_cours` (M,
      M dans la fenêtre du regard unique, sociétés, total, total dans la fenêtre, détail par société). Exemple mesuré
      le 10-12-2026 sur le témoin du 02-12 et 2018-10-15 → 2023-12-29 : M = 3 657, dont ArcelorMittal 1 336.
      [rend: 1]
    ⑥ TRAITEMENT — table des mnémoniques, UNE lecture par le lecteur unique (`lire_par_le_lecteur`), une mesure par
      période.
    ⑦ UNITÉ — Séances × sociétés.
    ⑧ POURQUOI — R-708 : la mesure que la garde M applique, pas une recopie. Une lecture pour toutes les périodes :
      environ 10 s chacune.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ou lève l'erreur du lecteur.
      [sort: non]
    """
    J = module("JUGE_DES_STRATEGIES")
    os.chdir(racine)
    mnemo = J.table_mnemoniques(J.trouver(racine, "REFERENTIEL_VALEURS"))
    cours, lec = J.lire_par_le_lecteur(racine, temoin, mnemo)
    return [J.composition_sans_cours(racine, cours, lec, mnemo, d, f) for d, f in periodes]


def envois_abc(details_par_annee, detail_examen):
    """Rend ce qui reste à combler et les envois ABC qui le couvrent, pour les sociétés qui manquent dans les années
    d'examen.

    ① RÔLE — Préparer exactement ce que Jean-Luc télécharge lui-même chez ABC Bourse.
    ② CONTEXTE D'APPEL — `main` (mesurer).
    ③ ENTRÉE — `details_par_annee` : liste de (année, détail de `mesurer` sur cette année civile) · `detail_examen` :
      le détail sur les années d'examen (FRONTIERE_70_30_DECIDEE → fin de la fenêtre du regard unique).
    ④ CONDITIONS D'ENTRÉE — Lignes de détail (séances, société, clé, première, dernière, motif).
    ⑤ SORTIE — DEUX valeurs : le reste [société, clé, motif, année, séances manquantes, première, dernière,
      séances manquantes dans les années d'examen] ; les envois [société, clé, du, au].
      [rend: 2]
    ⑥ TRAITEMENT — ① sociétés de `detail_examen` hors motif « hors univers par décision » (une propriété : « manque
      dans les années d'examen », jamais une liste de noms) · ② pour chacune, ses lignes année par année · ③ envois :
      les années consécutives fusionnées en une période première → dernière manquante, coupée en DEUX_ANS jours au
      plus.
    ⑦ UNITÉ — Séances ; jours de calendrier pour les envois.
    ⑧ POURQUOI — Annexe n°43 (conditions d'ABC : aucune récupération automatique) : « la liste exacte (valeur, ISIN,
      dates) est préparée pour un téléchargement fait par Jean-Luc lui-même ». Deux ans par envoi : limite relevée
      pour Unibail (A-658, 31-10-2026). Par année : un envoi couvre la fin de série, pas vingt ans de séances déjà là.
    ⑨ CE QUI CLOCHE — Dans une année, l'envoi couvre première → dernière manquante : il peut reprendre des séances
      déjà au témoin (elles servent alors de points de Paris). Les manques anciens d'une même société (Alstom
      2000-2002, Peugeot 2000) y figurent aussi : le reste dit tout ce que la société n'a pas.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    examen = {x[2]: x for x in detail_examen if x[5] != "hors univers par décision"}
    reste, blocs = [], defaultdict(list)
    for annee, detail in details_par_annee:
        for x in detail:
            if x[2] in examen:
                reste.append([x[1], x[2], x[5], annee, x[0], x[3], x[4], examen[x[2]][0]])
                b = blocs[(x[1], x[2])]
                if b and int(b[-1][2][:4]) == annee - 1:
                    b[-1][2] = x[4]
                else:
                    b.append([annee, x[3], x[4]])
    envois = []
    for (societe, cle), b in sorted(blocs.items()):
        for _, du, au in b:
            a, z = datetime.date.fromisoformat(du), datetime.date.fromisoformat(au)
            while a <= z:
                y = min(z, a + datetime.timedelta(days=DEUX_ANS - 1))
                envois.append([societe, cle, a.isoformat(), y.isoformat()])
                a = y + datetime.timedelta(days=1)
    return reste, envois


def ecrire_la_mesure(racine, etude, reste, envois, isin_de_cle):
    """Écrit le reste à combler et les envois ABC.

    ① RÔLE — Laisser au dépôt, à un seul endroit, ce que Jean-Luc doit télécharger.
    ② CONTEXTE D'APPEL — `main` (mesurer --ecrire).
    ③ ENTRÉE — `racine`, `etude` · `reste`, `envois` (rendus par `envois_abc`) · `isin_de_cle` : numéro de société →
      liste de (début, fin, code ISIN) de la table des identités.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — Deux CSV dans l'étude ; pour chaque envoi, le code ISIN valable, le nombre de séances du calendrier
      officiel entre ses bornes (les lignes qu'un fichier complet doit porter), le nom du fichier à déposer sous
      DEPOT_ABC et la consigne en une ligne.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le ⑧ de `envois_abc`.
    ⑨ CE QUI CLOCHE — Un envoi à cheval sur deux codes ISIN les porte tous deux, séparés par « ; ». Les dates des
      lignes d'identité d'une société sortie sont celles de ses passages dans l'indice (table des identités, ⑧).
    ⑩ EFFET — Écrit deux fichiers.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    with open(os.path.join(racine, etude, "RESTE_A_COMBLER.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["societe", "cle", "motif", "annee", "seances_manquantes", "premiere", "derniere",
                    "seances_manquantes_dans_les_annees_d_examen"])
        w.writerows(reste)
    with open(os.path.join(racine, etude, "ENVOIS_ABC_A_FAIRE_PAR_JEAN_LUC.csv"), "w", encoding="utf-8",
              newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["societe", "cle", "isin", "du", "au", "seances_attendues", "fichier_a_deposer", "ce_que_fait_jean_luc"])
        cal = module("LIRE_LES_COURS").CAL
        sc = cal.lire_les_seances(racine)
        for s, k, a, b in envois:
            # le code ISIN de la société VALABLE pendant l'envoi (Alstom : FR0000120198 jusqu'au 2002-04-02, puis
            # FR0010220475) ; à défaut, tous ses codes
            lignes = isin_de_cle.get(k, [])
            valables = sorted({i for d, f, i in lignes if d <= b and a <= f}) or sorted({i for _, _, i in lignes})
            isin = ";".join(valables) or "aucun code ISIN à la table des identités"
            # les séances du calendrier officiel de l'envoi : le nombre de lignes qu'un fichier complet doit porter
            n = len(list(cal.seances_entre(cal._date_stricte(a), cal._date_stricte(b), sc)))
            nom = "%s/abc_%s_%s_%s.csv" % (DEPOT_ABC, valables[0] if len(valables) == 1 else "ISIN", a, b)
            w.writerow([s, k, isin, a, b, n, nom,
                        "abcbourse.com, page « Télécharger les historiques » : une seule valeur, code ISIN %s, du %s au "
                        "%s, même format que pour Unibail le 31-10-2026 ; enregistrer le fichier tel quel sous %s"
                        % (isin, a, b, nom)])


def main(argv):
    """Lance « preparer » ou « mesurer ».

    ① RÔLE — Le point d'entrée.
    ② CONTEXTE D'APPEL — La ligne de commande.
    ③ ENTRÉE — `argv` : le ③ du programme.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le code de sortie (⑤ du programme).
      [rend: 1]
    ⑥ TRAITEMENT — Lire les options ; preparer : `choisir`, afficher, refuser (code 1) s'il y a un refus, écrire avec
      --ecrire ; mesurer : `mesurer` sur les années d'examen (CONTRATS.FRONTIERE_70_30_DECIDEE → fin de
      CONTRATS.fenetre_du_regard_unique) et sur 20 ans, `envois_abc`, afficher, écrire avec
      --ecrire.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un programme qui n'a pas pu tourner rend un code non nul.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Affiche ; écrit avec --ecrire.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    pos = [a for a in argv if not a.startswith("--")]
    opt = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "") for a in argv if a.startswith("--"))
    if len(pos) != 2 or pos[1] not in ("preparer", "mesurer"):
        print("USAGE : COMBLER_LES_FINS_DE_SERIES.py <racine> preparer|mesurer [--etude=…] [--temoin=…] [--ecrire]")
        return 2
    racine = os.path.abspath(pos[0])
    etude = opt.get("etude", ETUDE)
    temoin = opt.get("temoin") or module("PREPARER_LA_MOULINETTE_D_ESSAI").COURS_DES_VINGT_ANS
    ecrire = "ecrire" in opt
    if pos[1] == "preparer":
        retenues, raccords, refus = choisir(racine, etude, temoin)
        par_v = defaultdict(int)
        for x in retenues:
            par_v[x[0]] += 1
        print("témoin %s · lignes à verser %d · %s" % (temoin, len(retenues), dict(sorted(par_v.items()))))
        for x in raccords:
            print("  raccord", " · ".join(x))
        if refus:
            print("REFUS (%d) — rien n'est écrit :" % len(refus))
            for r in refus[:20]:
                print("  ", r)
            return 1
        if ecrire:
            ecrire_la_preparation(racine, etude, retenues, raccords, temoin)
            print("écrit : %s/sorties/A_VERSER.csv · %s/COURS_VERSES_POUR_JEAN_LUC.md" % (etude, etude))
        return 0
    C = module("CONTRATS_DES_FICHIERS")
    # LES ANNÉES D'EXAMEN : de la frontière 70/30 décidée (2018-10-15, A-1197) à la fin de la fenêtre du regard unique
    # (2023-12-31) — la fenêtre de la mesure d'A-1377 (« 2018-10-15 → 2023-12-29 », dernière séance de 2023). LUES.
    debut, fin = C.FRONTIERE_70_30_DECIDEE, C.fenetre_du_regard_unique()[1]
    with open(os.path.join(racine, temoin), encoding="utf-8") as f:
        derniere = max(l.split(",", 2)[1] for l in f.read().splitlines()[1:])
    annees = list(range(int(DEBUT_DES_VINGT_ANS[:4]), int(derniere[:4]) + 1))
    periodes = [(debut, fin)] + [(max(DEBUT_DES_VINGT_ANS, "%d-01-01" % a), min(derniere, "%d-12-31" % a))
                                 for a in annees]
    mesures = mesurer(racine, temoin, periodes)
    r_fen = mesures[0]
    print("MESURE composition_sans_cours · %s · années d'examen %s → %s : M = %d sur %d" % (temoin, debut, fin, r_fen[0],
                                                                                              r_fen[3]))
    for x in r_fen[5]:
        print("  %5d  %-28s %-10s %s → %s  %s" % x)
    reste, envois = envois_abc(list(zip(annees, (m[5] for m in mesures[1:]))), r_fen[5])
    A = module("ASSEMBLER_LES_VINGT_ANS")
    isin_de_cle = defaultdict(list)
    for r in A.lire_csv(os.path.join(racine, A.IDENTITES)):
        isin_de_cle[r["numero"]].append((r["debut"] or DEBUT_DES_VINGT_ANS, r["fin"] or "9999-12-31", r["isin"]))
    print("RESTE (%d lignes société × année, %d envois ABC de deux ans au plus)" % (len(reste), len(envois)))
    for x in envois:
        print("   envoi", " · ".join(x))
    if ecrire:
        ecrire_la_mesure(racine, etude, reste, envois, isin_de_cle)
        print("écrit : %s/RESTE_A_COMBLER.csv · %s/ENVOIS_ABC_A_FAIRE_PAR_JEAN_LUC.csv" % (etude, etude))
    return 0


if __name__ == "__main__":
    try:
        code = main(sys.argv[1:])
    except Exception as e:   # R-734 : un programme qui n'a pas pu tourner ne rend jamais 0
        import traceback
        traceback.print_exc()
        code = 2
    sys.exit(code)
