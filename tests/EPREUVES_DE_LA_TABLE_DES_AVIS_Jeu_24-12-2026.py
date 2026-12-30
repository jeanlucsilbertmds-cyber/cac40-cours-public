#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_TABLE_DES_AVIS — Jeu 24-12-2026 (Paris). Simulation uniquement, aucun ordre réel.

① RÔLE — Prouver que donnees/AVIS_DES_BANQUES.csv se refait à l'octet, qu'aucune ligne des sources ne s'y perd sans être
  comptée, qu'aucun avis n'y est connu trop tôt, et que sa lecture ne rend jamais un avis de l'avenir.
② CONTEXTE D'APPEL — À la main, ou par une série d'épreuves :
  python3 -B tests/EPREUVES_DE_LA_TABLE_DES_AVIS_Jeu_24-12-2026.py <racine> [--saboter]
③ ENTRÉE — La racine d'un dépôt ; --saboter.
④ CONDITIONS D'ENTRÉE — La racine porte les deux programmes, la table, ses sources.
⑤ SORTIE — Le code : 0, tout est juste (et chaque sabotage fait tomber l'épreuve qu'il vise) ; 1, une faute ; 2, l'épreuve
  n'a pas pu juger. [rend: 1]
⑥ TRAITEMENT — Chaque épreuve rend la liste de ses fautes. Un sabotage retire une protection du TEXTE du programme, le
  recharge en mémoire, et l'épreuve visée doit alors trouver une faute.
⑦ UNITÉ — —
⑧ POURQUOI — Une épreuve qui reste verte quand on retire ce qu'elle garde ne prouve rien (R-731). T3 et T10 jouent de
  vraies lignes des sources (R-732) ; T2 et T4 recalculent sans appeler le programme.
⑨ CE QUI CLOCHE — Rien ici ne vérifie qu'une banque a vraiment publié ce que la source dit : la source est crue.
⑩ EFFET — Écrit dans un dossier temporaire, effacé à la fin.
⑪ TERMINAISON — Rend la main. [sort: oui]
"""
import bisect
import collections
import csv
import hashlib
import io
import os
import re
import sys
import tempfile
import types
import unicodedata
from contextlib import redirect_stdout

FAB = "programmes/FABRIQUER_LES_AVIS_DES_BANQUES.py"
LEC = "programmes/LIRE_LES_AVIS_DES_BANQUES.py"
REGLE = "la règle de la date"      # écrite dans LEC, sabotée pour la seule fabrication : le lecteur refuserait la vraie table
TABLE = "donnees/AVIS_DES_BANQUES.csv"
CARNET = "donnees/PROVENANCE_DES_FICHIERS.csv"
A521 = "etudes/A521_CHECK_NEWSLETTER_Sam_03-10-2026/"
FICHIERS = ("avis_finanzen.csv", "collecte_10-10_societes_sorties/avis_finanzen.csv", "collecte_04-10/avis_bfm.csv",
            "collecte_10-10_societes_sorties/avis_bfm.csv")


def charger(racine, chemin, avant=None, apres=None):
    """Charge un programme, saboté si on le demande.

    ① RÔLE — Jouer le vrai texte, ou ce texte moins une protection.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine`, `chemin` ; `avant`, `apres` : le morceau de texte à remplacer.
    ④ CONDITIONS D'ENTRÉE — `avant` figure une fois.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — remplacer, compiler, exécuter.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un sabotage qui ne s'applique plus doit se voir : LookupError, donc code 2.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    p = os.path.join(racine, chemin)
    with open(p, encoding="utf-8") as f:
        texte = f.read()
    if avant is not None:
        if texte.count(avant) != 1:
            raise LookupError(f"sabotage inapplicable : {avant!r} trouvé {texte.count(avant)} fois")
        texte = texte.replace(avant, apres)
    m = types.ModuleType("essai_" + os.path.basename(chemin)[:-3])
    m.__file__ = p
    exec(compile(texte, p, "exec"), m.__dict__)
    return m


def avis(source="finanzen", date="2018-01-10", apres="acheter", **k):
    """Fabrique un avis tel que `lire_les_sources` le rend.

    ① RÔLE — Les cas à la main.
    ② CONTEXTE D'APPEL — T5, T6.
    ③ ENTRÉE — les cases à changer.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le dictionnaire.
      [rend: 1]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    a = dict(mnemonique="AC", banque="UBS", date=date, heure="", source=source, lignes=[f"{source}:{date}"], nature="NOTE",
             avant="", apres=apres, sens="", change=False, objectif="", devise="", epoque=0)
    a.update(k)
    return a


PUBLIES = {}         # le relevé de T12, fait une fois : aucun sabotage ne change les fichiers du dépôt


def mots(texte):
    """Rend les mots d'un texte, sans accent, majuscule ni ponctuation. ① RÔLE — comparer des titres. ② CONTEXTE D'APPEL — T12.
    ③ ENTRÉE — `texte`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : un tuple. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
    ⑧ POURQUOI — un titre recopié change souvent de guillemets. ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    return tuple(re.findall(r"[a-z0-9]+", unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode().lower()))


def titres_ecrits(texte, par_longueur):
    """Rend les vrais titres, de quatre mots au moins, écrits dans un texte.

    ① RÔLE — Le contrôle de T12. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — `texte` · `par_longueur` : nombre de mots →
    titres. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste. [rend: 1]
    ⑥ TRAITEMENT — chaque suite de mots, retours à la ligne compris, est cherchée parmi les titres. ⑦ UNITÉ — des mots.
    ⑧ POURQUOI — les titres appartiennent à la presse ; tests/ et programmes/ partent au dépôt public.
    ⑨ CE QUI CLOCHE — un titre plus court que quatre mots n'est pas vu.
    ⑩ EFFET — — ⑪ TERMINAISON — rend la main. [sort: non]"""
    w = mots(texte)
    return [" ".join(w[i:i + n]) for n, titres in par_longueur.items() if n >= 4 for i in range(len(w) - n + 1)
            if w[i:i + n] in titres]


def fichiers_des_avis(racine):
    """Rend les fichiers publiés qui parlent des avis des banques. ① RÔLE — le périmètre de T12. ② CONTEXTE D'APPEL — `epreuves`.
    ③ ENTRÉE — `racine`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : [(chemin, texte)]. [rend: 1]
    ⑥ TRAITEMENT — tout .py ou .json de programmes/ et de tests/ dont le texte dit « avis des banques », avec ou sans soulignés.
    ⑦ UNITÉ — — ⑧ POURQUOI — par ce qu'il contient, pas par son nom : un fichier neuf entre seul. ⑨ CE QUI CLOCHE — un
    fichier qui citerait un titre sans parler des avis des banques échappe. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    out = []
    for d in ("programmes", "tests"):
        for f in sorted(os.listdir(os.path.join(racine, d))):
            if f.endswith((".py", ".json")):
                with open(os.path.join(racine, d, f), encoding="utf-8", errors="replace") as h:
                    t = h.read()
                if "avis des banques" in t.lower().replace("_", " "):
                    out.append((d + "/" + f, t))
    return out


def epreuves(racine, F, L, regle=None):
    """Joue toutes les épreuves.

    ① RÔLE — Une liste unique, jouée juste ou sabotée.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` · `F` : le fabricant · `L` : le lecteur · `regle` : le lecteur dont la fabrication prend la règle de la
      date, `L` si rien n'est dit.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {nom : liste de fautes}.
      [rend: 1]
    ⑥ TRAITEMENT — T1 à T12.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Un dossier temporaire.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    R = collections.defaultdict(list)
    F.LECTEUR = regle or L

    def exiger(nom, vrai, faute):
        """Ajoute une faute si la condition est fausse.

        ① RÔLE — —
        ② CONTEXTE D'APPEL — `epreuves`.
        ③ ENTRÉE — le nom, la condition, le texte.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien.
          [rend: rien]
        ⑥ TRAITEMENT — —
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Remplit R.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        R[nom] += [] if vrai else [faute]

    # la table déposée, lue sans les programmes
    with open(os.path.join(racine, TABLE), encoding="utf-8", newline="") as f:
        depose = f.read()
    T = list(csv.DictReader(io.StringIO(depose)))
    par_ligne = {l: r for r in T for l in r["lignes_d_origine"].split("+")}
    source = {}
    for c in FICHIERS:
        with open(os.path.join(racine, A521 + c), encoding="utf-8", newline="") as f:
            r = csv.reader(f, delimiter=";")
            tete = next(r)
            for l in r:
                source[f"{c}:{r.line_num}"] = dict(zip(tete, l))
    indice = {l.split(",")[0] for l in open(os.path.join(racine, "donnees/sources_indice/INDICE_CAC40.csv"), encoding="utf-8")}
    seances = sorted(d for d in indice if d[:2] == "20")

    # T1 — refaite à l'octet
    lignes, bilan = F.fabriquer(racine)
    b = io.StringIO()
    w = csv.DictWriter(b, F.C.AVIS_DES_BANQUES, lineterminator="\n")
    w.writeheader()
    w.writerows(lignes)
    exiger("T1", b.getvalue() == depose, "la table refaite n'est pas celle du dépôt")

    # T2 — rien ne se perd sans être compté
    for s in ("finanzen", "bfm"):
        lues = sum(k.split(":")[0].endswith(f"avis_{s}.csv") for k in source)
        ecartees = sum(n for k, n in bilan.items() if isinstance(k, tuple) and k[1] == s
                       and k[0] in ("non reliées", "journaux", "banque sur elle-même", "auteur non départagé"))
        dedans = sum(k.split(":")[0].endswith(f"avis_{s}.csv") for r in lignes for k in r["lignes_d_origine"].split("+"))
        exiger("T2", lues == ecartees + dedans, f"{s} : {lues} lignes lues, {ecartees} écartées + {dedans} dans la table")
    toutes = [k for r in lignes for k in r["lignes_d_origine"].split("+")]
    exiger("T2", len(toutes) == len(set(toutes)), "une ligne de source est dans deux avis")
    exiger("T2", set(par_ligne) <= set(source), "une ligne d'origine n'existe pas")

    # T3 — vraies lignes des sources
    par = {l: r for r in lignes for l in r["lignes_d_origine"].split("+")}
    r = par["avis_finanzen.csv:9484"]
    exiger("T3", (r["heure"], r["date_publication"], r["seance_connue"]) == ("20:29", "2026-10-02", "2026-10-05"),
           f"Danone par Jefferies à 20:29 : connu le {r['seance_connue']}")
    r = par["avis_finanzen.csv:9485"]
    exiger("T3", (r["heure"], r["seance_connue"]) == ("07:40", "2026-10-02"), f"Danone à 07:40 : connu le {r['seance_connue']}")
    r = par["collecte_04-10/avis_bfm.csv:9648"]
    exiger("T3", (r["mnemonique"], r["avis_apres"], r["sens"], r["seance_connue"]) == ("UG", "vendre", "abaissé", "2015-02-24"),
           "l'avis de Berenberg du 23-02-2015 n'est pas Peugeot, abaissé à vendre, connu le lendemain")
    melees = [k for k, x in source.items() if k.startswith("avis_finanzen") and x["valeur"] == "STELLANTIS" and x["date"] < "2021-01-18"]
    exiger("T3", len(melees) == 1343 and not set(melees) & set(par), "un avis de la page mêlée Peugeot-Fiat est entré")
    exiger("T3", any(x["valeur"] == "AIR FRANCE-KLM" and par.get(k, {}).get("mnemonique") == "SORTIE67" for k, x in source.items()),
           "Air France-KLM n'est pas sous SORTIE67")

    # T4 — aucun avis connu trop tôt, recalculé sans le programme, sur toute la table
    for r in lignes:
        dates = [source[k]["date"] for k in r["lignes_d_origine"].split("+")]
        exiger("T4", r["date_publication"] == max(dates), f"{r['lignes_d_origine']} : date qui n'est pas la plus tardive")
        i = bisect.bisect_right(seances, max(dates))
        if not r["heure"] and i < len(seances):
            exiger("T4", r["seance_connue"] == seances[i], f"{r['lignes_d_origine']} : connu le {r['seance_connue']}")
    S = ["2018-12-21", "2018-12-24", "2018-12-27", "2018-12-28"]
    for jour, heure, attendu in (("2018-12-21", "", "2018-12-24"), ("2018-12-21", "17:29", "2018-12-21"),
                                 ("2018-12-21", "17:30", "2018-12-24"), ("2018-12-24", "15:00", "2018-12-27"),
                                 ("2018-12-24", "09:00", "2018-12-24"), ("2018-12-23", "09:00", "2018-12-24")):
        exiger("T4", F.LECTEUR.seance_connue(jour, heure, S) == attendu, f"{jour} {heure} : pas {attendu}")

    # T5 — les doublons (10, 11 et 12 janvier 2018 : trois séances de suite)
    def reunis(*a):
        """Réunit des cas.

    ① RÔLE — —
    ② CONTEXTE D'APPEL — T5.
    ③ ENTRÉE — des avis.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste.
      [rend: 1]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
        return F.reunir_les_doublons(list(a), lambda d: bisect.bisect_left(seances, d), collections.Counter())
    u = reunis(avis(date="2018-01-10"), avis("bfm", "2018-01-11"))
    exiger("T5", len(u) == 1 and u[0]["date"] == "2018-01-11", "à une séance d'écart : pas réunis à la date la plus tardive")
    exiger("T5", len(reunis(avis(date="2018-01-10"), avis("bfm", "2018-01-12"))) == 2, "réunis à deux séances d'écart")
    exiger("T5", len(reunis(avis(date="2018-01-10"), avis("bfm", "2018-01-11", "vendre"))) == 2, "deux avis contraires réunis")
    exiger("T5", len(reunis(avis(date="2018-01-10"), avis("bfm", "2018-01-10", banque="Citigroup"))) == 2, "deux banques réunies")
    u = reunis(avis(), avis(apres="vendre"))
    exiger("T5", len(u) == 1 and u[0]["apres"] == "" and u[0]["contraire"], "deux avis contraires le même jour : un est choisi")
    u = reunis(avis("bfm", "2018-01-10"), avis("bfm", "2018-01-11"), avis(date="2018-01-11"))
    exiger("T5", sorted((x["date"], x["source"]) for x in u) == [("2018-01-10", "bfm"), ("2018-01-11", "bfm+finanzen")],
           "la veille a pris la place du même jour")

    # T6 — les suites
    def suite(*a):
        """Déroule des cas.

    ① RÔLE — —
    ② CONTEXTE D'APPEL — T6.
    ③ ENTRÉE — des avis.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : [(avant, sens, origine, âge)].
      [rend: 1]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
        a = [dict(x, contraire=x.get("contraire", False)) for x in a]
        F.derouler_les_suites(a, collections.Counter())
        return [(x["avant"], x["sens"], x["origine"], x["age"]) for x in a]
    exiger("T6", suite(avis()) == [("", "", "", "")], "le premier avis vu passe pour une ouverture ou un changement")
    exiger("T6", suite(avis(apres="conserver"), avis(date="2018-02-10"))[1] == ("conserver", "relevé", "DEDUIT", "31"),
           "conserver puis acheter n'est pas un relèvement déduit, âgé de 31 jours")
    s = suite(avis(), avis("bfm", "2018-02-01", "", sens="abaissé", change=True), avis(date="2018-03-01"))
    exiger("T6", s[2] == ("", "", "", ""), "après un changement sans niveau, la suite n'est pas coupée")
    s = suite(avis(), avis("bfm", "2018-02-01", "acheter", sens="relevé", change=True))
    exiger("T6", s[1] == ("", "relevé", "ECRIT", ""), "un avis d'avant contredit par la source est gardé")
    s = suite(avis(), avis("bfm", "2018-02-01", "", nature="OBJECTIF"), avis(date="2018-02-10"))
    exiger("T6", s[1] == ("", "", "", "") and s[2][:2] == ("acheter", "maintenu"), "un objectif seul change la suite")
    s = suite(avis(), avis("bfm", "2018-02-01", "conserver", change=True))
    exiger("T6", s[1] == ("acheter", "abaissé", "DEDUIT", "22"), "« passe à neutre » après un achat n'est pas un abaissement")
    s = suite(avis(), avis("bfm", "2018-02-01", "", sens="relevé", change=True), avis(date="2018-03-01", apres="vendre"),
              avis("bfm", "2018-04-01", "", sens="abaissé", change=True))
    exiger("T6", (s[1], s[3]) == (("", "relevé", "ECRIT", ""), ("", "abaissé", "ECRIT", "")),
           "un avis relevé depuis acheter, ou abaissé depuis vendre, garde cet avis d'avant impossible")
    # vraie ligne : Goldman Sachs relève Bouygues le 23-01-2014, sans dire vers quoi ; son avis d'avant vu était déjà acheter
    x = [(x["avis_avant"], x["avis_apres"], x["sens"]) for x in lignes
         if (x["mnemonique"], x["banque"], x["date_publication"]) == ("EN", "Goldman Sachs", "2014-01-23")]
    exiger("T6", x == [("", "", "relevé")], f"Goldman Sachs sur Bouygues, 23-01-2014 : {x}")
    # vraies lignes : l'avis d'Exane sur Lafarge (vendre) n'est pas l'avis d'avant de son premier avis sur LafargeHolcim
    lg = [x for x in lignes if (x["mnemonique"], x["banque"]) == ("LG", "Exane BNP Paribas") and x["avis_apres"]]
    veille = [x["avis_apres"] for x in lg if x["date_publication"] < "2015-07-14"][-1:]
    x = [(x["date_publication"], x["avis_apres"], x["avis_avant"], x["sens"]) for x in lg if x["date_publication"] >= "2015-07-14"][:1]
    exiger("T6", veille == ["vendre"] and x == [("2015-07-21", "conserver", "", "")],
           f"Exane : la suite traverse la fusion Lafarge-Holcim, {veille} puis {x}")

    # T7 — les refus : un nom inconnu, une source changée
    with tempfile.TemporaryDirectory() as tmp:
        for quoi, chemin, geste, mot in (
                ("banque inconnue", F.BANQUES, lambda t: t.replace("\nUBS AG,", "\nUBS AG bis,"), "UBS AG"),
                ("société inconnue", F.SOCIETES, lambda t: t.replace(",ACCOR,", ",ACCORD,"), "ACCOR"),
                ("titre qui n'est plus celui de la source", F.TITRES, lambda t: re.sub(r'(avis_bfm\.csv:4106,"?\w)', r"\1x", t), "avis_bfm.csv:4106"),
                ("titre jamais rencontré", F.TITRES, lambda t: t.replace("avis_bfm.csv:4106,", "avis_bfm.csv:999999,"), "999999"),
                ("source changée", F.SOURCES[0][1], lambda t: t.replace(";-1;Sell", ";+1;Sell", 1), "empreinte")):
            bac = os.path.join(tmp, mot.replace(" ", "").replace(":", ""))
            for d, _, fs in os.walk(racine):
                rel = os.path.relpath(d, racine)
                if rel.split(os.sep)[0] in ("donnees", "programmes", "etudes") and (
                        rel in ("donnees", "programmes", "donnees/sources_avis", "donnees/sources_indice") or rel.startswith(A521[:-1])):
                    os.makedirs(os.path.join(bac, rel), exist_ok=True)
                    for f in fs:
                        os.symlink(os.path.abspath(os.path.join(d, f)), os.path.join(bac, rel, f))
            p = os.path.join(bac, chemin)
            neuf = geste(open(p, encoding="utf-8", newline="").read())
            os.remove(p)
            with open(p, "w", encoding="utf-8", newline="") as f:
                f.write(neuf)
            if quoi != "source changée":
                carnet = os.path.join(bac, CARNET)
                t = open(carnet, encoding="utf-8", newline="").read()
                h = [hashlib.sha256(open(x, "rb").read()).hexdigest() for x in (os.path.join(racine, chemin), p)]
                os.remove(carnet)
                with open(carnet, "w", encoding="utf-8", newline="") as f:
                    f.write(t.replace(h[0], h[1]))
            e = io.StringIO()
            with redirect_stdout(e):
                code = F.main(["", bac, os.path.join(bac, "sortie.csv")])
            exiger("T7", code == 1 and mot in e.getvalue() and not os.path.exists(os.path.join(bac, "sortie.csv")),
                   f"{quoi} : code {code}, {e.getvalue()[:120]}")

        # T8 — la lecture ne rend jamais l'avenir, et refuse une table fausse
        lu = L.lire_les_avis(racine, "2015-02-23")
        exiger("T8", max(r["seance_connue"] for x in lu.values() for r in x) <= "2015-02-23", "un avis de l'avenir est rendu")
        exiger("T8", not any("avis_bfm.csv:9648" in r["lignes_d_origine"] for r in lu["UG"]),
               "l'avis du 23-02-2015 est connu le jour même")
        exiger("T8", any("avis_bfm.csv:9648" in r["lignes_d_origine"] for r in L.lire_les_avis(racine, "2015-02-24")["UG"]),
               "l'avis du 23-02-2015 n'est pas connu le 24")
        exiger("T8", sum(map(len, lu.values())) == sum(r["seance_connue"] <= "2015-02-23" for r in T), "des avis connus manquent")
        try:
            L.lire_les_avis(racine)
            R["T8"].append("la date a une valeur par défaut")
        except TypeError:
            pass
        def lire_faux(texte, inscrit=None):
            """Pose une table et son carnet d'essai, puis la fait lire.

            ① RÔLE — Sans carnet à son empreinte, toute table d'essai serait refusée et T8 ne prouverait rien.
            ② CONTEXTE D'APPEL — T8.
            ③ ENTRÉE — le texte de la table ; `inscrit` : le texte dont le carnet porte l'empreinte, le même par défaut.
            ④ CONDITIONS D'ENTRÉE — —
            ⑤ SORTIE — UNE valeur : la faute dite par le lecteur, ou vide.
              [rend: 1]
            ⑥ TRAITEMENT — —
            ⑦ UNITÉ — —
            ⑧ POURQUOI — —
            ⑨ CE QUI CLOCHE — —
            ⑩ EFFET — Deux fichiers temporaires.
            ⑪ TERMINAISON — Rend la main.
              [sort: non]
            """
            for f, corps in ((TABLE, texte), (CARNET, "fichier,sha256,produit_par\n%s,%s,essai\n" % (
                    TABLE, hashlib.sha256((inscrit or texte).encode("utf-8")).hexdigest()))):
                with open(os.path.join(tmp, "t8", f), "w", encoding="utf-8", newline="") as h_:
                    h_.write(corps)
            try:
                L.lire_les_avis(os.path.join(tmp, "t8"), "2020-01-01")
            except (ValueError, L.Refus) as e:
                return str(e) or "refus"
            return ""

        os.makedirs(os.path.join(tmp, "t8", "donnees"))
        for f in ("CALENDRIER_EURONEXT.csv", "sources_indice"):
            os.symlink(os.path.join(racine, "donnees", f), os.path.join(tmp, "t8", "donnees", f))
        psa, soir = "avis_bfm.csv:9648", "avis_finanzen.csv:9484"      # Berenberg sur PSA, sans heure · Danone par Jefferies, 20:29
        vraie = "NOTE,,vendre,abaissé,ECRIT,"
        for quoi, ligne, a, b_ in (
                ("rien de changé", psa, vraie, vraie), ("rien de changé, 20:29", soir, ",20:29,2026-10-05,", ",20:29,2026-10-05,"),
                ("mot inconnu", psa, vraie, "NOTE,,VENDRE,abaissé,ECRIT,"),
                ("connu le jour même", psa, ",2015-02-24," + vraie, ",2015-02-23," + vraie),
                ("sens sans origine", psa, vraie, "NOTE,,vendre,abaissé,,"),
                ("20:29 dit connu le soir même", soir, ",20:29,2026-10-05,", ",20:29,2026-10-02,"),
                ("connu un samedi", soir, ",20:29,2026-10-05,", ",20:29,2026-10-03,"),
                ("connu une séance trop tard", soir, ",20:29,2026-10-05,", ",20:29,2026-10-06,"),
                ("heure 99:99", soir, ",20:29,2026-10-05,", ",99:99,2026-10-05,"),
                ("conserver vers acheter dit maintenu", psa, vraie, "NOTE,conserver,acheter,maintenu,ECRIT,")):
            l = [l for l in depose.splitlines(keepends=True) if l.rstrip().endswith(ligne) or ligne + "+" in l]
            faux = depose.splitlines(keepends=True)[0] + l[0].replace(a, b_)
            exiger("T8", len(l) == 1 and faux.count(b_) == 1, f"le cas « {quoi} » ne s'applique plus")
            dit = lire_faux(faux)
            exiger("T8", bool(dit) != quoi.startswith("rien"), f"« {quoi} » : {dit or 'accepté'}")
            exiger("T8", "empreinte" not in dit, f"« {quoi} » refusé pour l'empreinte : le cas ne prouve rien")
        # une VRAIE ligne changée sans le carnet (R-732) : la première note relevée plus de 100 jours après l'avis d'avant, lue dans la
        # table à l'instant et jamais écrite ici, car ce fichier est PUBLIC (A-1690) ; son délai devient 1 jour. Aucune : rouge
        vraies = depose.splitlines(keepends=True)
        relevee = next((l for l, r in zip(vraies[1:], csv.DictReader(io.StringIO(depose))) if r["sens"] == "relevé"
                        and r["jours_depuis_l_avis_avant"].isdigit() and int(r["jours_depuis_l_avis_avant"]) > 100
                        and l.count("," + r["jours_depuis_l_avis_avant"] + ",") == 1), "")
        exiger("T8", depose.count(relevee) == 1, "aucune note relevée plus de 100 jours après l'avis d'avant dans la table")
        faux = re.sub(r",(relevé,[^,]*),\d+,", r",\1,1,", relevee)
        exiger("T8", faux != relevee, "le cas « délai changé » ne s'applique plus")
        exiger("T8", "empreinte" in lire_faux(depose.replace(relevee, faux), depose), "une table changée sans le carnet est lue")

    # T9 — chaque société est une clé que le lecteur des cours connaît
    _, ident = F.COURS._lire_csv(os.path.join(racine, F.COURS.IDENTITES), None, "identités")
    connus = set(F.COURS.table_des_ecritures(racine)[0].values()) | set(F.COURS.societes_sorties(ident))
    exiger("T9", {r["mnemonique"] for r in lignes} <= connus, f"clés inconnues : {({r['mnemonique'] for r in lignes} - connus)}")
    exiger("T9", list(T[0]) == F.C.AVIS_DES_BANQUES,
           "l'en-tête n'est pas le contrat")

    # T10 — de vrais titres, lus par le chemin du calcul réel : la table des titres lus à la main, puis les motifs. Les titres
    # restent dans la source privée : ce fichier est publié, il n'en donne que la ligne et la forme.
    lus = {k: a for a in F.lire_les_sources(racine, F.lecteur_des_titres(racine), collections.Counter()) for k in a["lignes"]}
    for ligne, attendu in (
            ("collecte_04-10/avis_bfm.csv:228", ("MENTION", "", "", "")),   # un titre qui parle d'acheter sans rien changer
            ("collecte_04-10/avis_bfm.csv:2482", ("NOTE", "", "acheter", "relevé")),   # « relève à » un niveau haut entre guillemets
            ("collecte_04-10/avis_bfm.csv:535", ("NOTE", "", "acheter", "relevé")),   # « passe à » un niveau haut entre guillemets
            ("collecte_10-10_societes_sorties/avis_bfm.csv:1534", ("NOTE", "acheter", "", "abaissé")),   # « n'est plus » à un niveau haut
            ("collecte_10-10_societes_sorties/avis_bfm.csv:3910", ("NOTE", "", "acheter", "relevé")),   # « repasse » à un niveau haut
            ("collecte_04-10/avis_bfm.csv:3481", ("NOTE", "acheter", "", "abaissé")),   # « n'est plus » à un niveau haut entre guillemets
            ("collecte_04-10/avis_bfm.csv:9337", ("MENTION", "", "", "")),   # un avis sur le secteur, titre coupé
            ("collecte_04-10/avis_bfm.csv:4215", ("NOTE", "", "conserver", "maintenu")),   # « reste » à un niveau
            ("collecte_10-10_societes_sorties/avis_bfm.csv:3633", ("NOTE", "", "acheter", "ouverture")),   # « initie » à un niveau haut
            ("collecte_04-10/avis_bfm.csv:7505", ("OBJECTIF", "", "", "")),   # l'objectif seul
            ("collecte_04-10/avis_bfm.csv:164", ("NOTE", "acheter", "", "abaissé")),   # « n'est plus » à un niveau haut, autre mot
            ("collecte_10-10_societes_sorties/avis_bfm.csv:2016", ("NOTE", "", "acheter", "relevé")),   # guillemets doubles après l'apostrophe
            ("collecte_10-10_societes_sorties/avis_bfm.csv:4535", ("NOTE", "", "acheter", "relevé")),   # apostrophe doublée
            ("collecte_04-10/avis_bfm.csv:3029", ("NOTE", "", "acheter", "relevé")),   # apostrophe courbe
            ("collecte_04-10/avis_bfm.csv:522", ("NOTE", "", "acheter", "relevé")),   # double espace
            ("collecte_10-10_societes_sorties/avis_bfm.csv:4594", ("OBJECTIF", "", "", "")),   # « ne passe pas » : seul l'objectif reste
            ("collecte_04-10/avis_bfm.csv:195", ("NOTE", "vendre", "", "relevé")),   # « n'est plus » d'un niveau bas
            ("collecte_04-10/avis_bfm.csv:3464", ("NOTE", "vendre", "", "relevé")),   # « n'est plus » d'un niveau bas, et une réserve
            ("collecte_04-10/avis_bfm.csv:1993", ("NOTE", "", "", "relevé")),   # « double relèvement » sans niveau d'arrivée
            ("collecte_04-10/avis_bfm.csv:9071", ("NOTE", "", "acheter", "relevé")),   # « repasse » à un niveau haut entre guillemets
            ("collecte_04-10/avis_bfm.csv:2973", ("MENTION", "", "", "")),   # une opinion sur un secteur, lue à la main
            ("collecte_04-10/avis_bfm.csv:10045", ("NOTE", "", "acheter", "relevé")),   # « relève sa position »
            ("collecte_04-10/avis_bfm.csv:2267", ("NOTE", "", "conserver", "abaissé")),   # « réduit sa position »
            ("collecte_04-10/avis_bfm.csv:10296", ("MENTION", "", "", "")),   # deux banques dans un titre
            ("collecte_04-10/avis_bfm.csv:3255", ("MENTION", "", "", "")),   # une banque sur une autre société
            ("collecte_10-10_societes_sorties/avis_bfm.csv:4066", ("MENTION", "", "", "")),   # une autre société, sans son nom au début
            ("collecte_10-10_societes_sorties/avis_bfm.csv:4111", ("MENTION", "", "", "")),   # un secteur dégradé
            ("collecte_04-10/avis_bfm.csv:6809", ("MENTION", "", "", "")),   # une recommandation sur un groupe d'actions
            ("collecte_04-10/avis_bfm.csv:5711", ("MENTION", "", "", "")),   # des comptes dégradés
            ("collecte_04-10/avis_bfm.csv:2895", ("MENTION", "", "", "")),   # des prévisions dégradées
            ("collecte_04-10/avis_bfm.csv:3306", ("MENTION", "", "", "")),   # un objectif dégradé
            ("collecte_10-10_societes_sorties/avis_bfm.csv:2305", ("MENTION", "", "", "")),   # des estimations dégradées
            ("collecte_04-10/avis_bfm.csv:7820", ("MENTION", "", "", "")),   # une agence de crédit
            ("collecte_10-10_societes_sorties/avis_bfm.csv:4299", ("MENTION", "", "", "")),   # le mot « dégradation » pour l'activité
            ("collecte_04-10/avis_bfm.csv:8911", ("NOTE", "", "", "relevé")),   # deux verbes contraires, lu à la main
            ("collecte_04-10/avis_bfm.csv:3916", ("NOTE", "", "", "abaissé")),   # une faute de frappe dans la source
            ("collecte_04-10/avis_bfm.csv:2086", ("NOTE", "acheter", "", "abaissé")),   # « ne recommande plus » d'acheter
            ("collecte_04-10/avis_bfm.csv:9648", ("NOTE", "", "vendre", "abaissé")),   # une société sous son ancien nom
            ("collecte_04-10/avis_bfm.csv:7519", ("NOTE", "", "", "abaissé")),   # un verbe seul, avec sa raison
            ("collecte_04-10/avis_bfm.csv:999", ("NOTE", "acheter", "conserver", "abaissé"))):   # « passe à » un niveau « contre » un autre
        x = lus.get(ligne, {})
        exiger("T10", tuple(x.get(c) for c in ("nature", "avant", "apres", "sens")) == attendu, f"{ligne} lu {x}")

    # T11 — l'auteur d'un avis sur une banque, quand la source écrit la banque elle-même : Société Générale sur Natixis, 09-10-2015
    for k in ("collecte_10-10_societes_sorties/avis_bfm.csv:2948", "collecte_10-10_societes_sorties/avis_bfm.csv:2949"):
        l = par.get(k, {})
        exiger("T11", (l.get("banque"), l.get("sens"), l.get("avis_apres")) == ("Société Générale", "relevé", "acheter"), f"{k} : {l}")
    gardees = [source[k]["texte"] for l in lignes for k in l["lignes_d_origine"].split("+") if l["mnemonique"] == "SORTIE71"]
    exiger("T11", not any("oody's" in x or "Un analyste" in x for x in gardees), "une agence, ou un auteur sans nom, est entré")

    # T12 — ce fichier et les programmes sont publiés : aucun vrai titre de presse n'y est écrit
    titres = {mots(y) for x in source.values() if x["texte"] for y in (x["texte"], x["texte"].partition(" : ")[2])}
    par_longueur = collections.defaultdict(set)
    for t in titres:
        par_longueur[len(t)].add(t)
    if racine not in PUBLIES:
        PUBLIES[racine] = [(p, t) for p, texte in fichiers_des_avis(racine) for t in titres_ecrits(texte, par_longueur)]
    exiger("T12", not PUBLIES[racine], f"titres écrits dans des fichiers publiés : {PUBLIES[racine][:3]}")
    un_vrai = next(x["texte"] for k, x in source.items() if k == "collecte_04-10/avis_bfm.csv:9648")
    exiger("T12", bool(titres_ecrits("# exemple : « " + un_vrai + " »", par_longueur)), "un vrai titre posé exprès n'est pas vu")
    return R


SABOTAGES = (   # (nom, programme, texte retiré, texte mis à la place, épreuve qui doit tomber)
    ("S1 connu le jour même sans heure", REGLE, "if heure and heure < cloture:", "if heure < cloture:", "T4"),
    ("S2 clôture ignorée", REGLE, "if heure and heure < cloture:", "if heure:", "T3"),
    ("S3 date la plus ancienne", FAB, "jour = max(a[\"date\"] for a in avis)", "jour = min(a[\"date\"] for a in avis)", "T5"),
    ("S4 deux séances d'écart admises", FAB, "- n) <= 1", "- n) <= 2", "T5"),
    ("S5 avis contraires réunis", FAB, "or f[\"apres\"] == x[\"apres\"])]", "or True)]", "T5"),
    ("S6 suite jamais coupée", FAB, "elif a[\"change\"] or a[\"contraire\"]:", "elif False:", "T6"),
    ("S7 avis d'avant contredit gardé", FAB, "                if accord:", "                if True:", "T6"),
    ("S16 avis sur le secteur gardé", FAB, r"\bsur (?:le|son) secteur|{niveau}", "^$|{niveau}", "T10"),
    ("S9 banque sur elle-même écartée sans compter", FAB, "bilan[\"banque sur elle-même\" if not autres else \"auteur non départagé\", source] += 1", "pass", "T2"),
    ("S10 banque inconnue sautée", FAB, "raise Refus(f\"{ici} : la banque", "continue; (f\"{ici} : la banque", "T7"),
    ("S11 lecteur sans borne", LEC, "if r[\"seance_connue\"] <= borne:", "if True:", "T8"),
    ("S12 lecteur sur la date de publication", LEC, "if r[\"seance_connue\"] <= borne:", "if r[\"date_publication\"] <= borne:", "T8"),
    ("S13 lecteur sans contrôle des valeurs", LEC, "if r[case] not in valeurs:", "if False:", "T8"),
    ("S14 société sortie sans sa clé", FAB, "mnemo = {num: m for", "mnemo = {num: 'X' + m for", "T9"),
    ("S17 lecteur : simple ordre des dates", LEC, "if r[\"seance_connue\"] != juste:", "if r[\"seance_connue\"] < r[\"date_publication\"]:",
     "T8"),
    ("S18 lecteur : heure impossible admise", LEC, "if r[\"heure\"] and not HEURE", "if False and not HEURE", "T8"),
    ("S19 lecteur : sens contraire aux niveaux", LEC, "if ecart and r[\"sens\"]", "if False and r[\"sens\"]", "T8"),
    ("S20 « n'est plus » non lu", FAB, "    if plus and sens in", "    if False and sens in", "T10"),
    ("S21 « double relèvement » non lu", FAB, "elif \"double relèvement\" in bas and", "elif False and", "T10"),
    ("S22 « relève sa position » non lu", FAB, "elif geste and not change:", "elif False:", "T10"),
    ("S23 « repasse à » non lu", FAB, "elif retour and not change:", "elif False:", "T10"),
    ("S32 un groupe d'actions pris pour l'action", FAB, r"|\b{AVIS} sur les ", "", "T10"),
    ("S33 auteur jamais lu dans le titre", FAB, "banque = autres.pop()", "pass", "T11"),
    ("S34 agence prise pour auteur", FAB, "if len(autres) != 1 or re.search(AGENCE, titre.lower()):", "if len(autres) != 1:", "T11"),
    ("S35 suite qui traverse la fusion", FAB, "a[\"epoque\"], a[\"banque\"]].append", "0, a[\"banque\"]].append", "T6"),
    ("S36 changement laissé sans sens", FAB, "(not a[\"change\"] or compare != \"maintenu\")", "not a[\"change\"]", "T6"),
    ("S37 guillemets autour d'« achat »", FAB, "titre = re.sub(r\"\\bl['’]", "_ = re.sub(r\"\\bl['’]", "T10"),
    ("S27 « dégrade son objectif » pris pour l'avis", FAB, "sa |leurs? )objectif", "sa |leurs? )zzz", "T10"),
    ("S39 relevé depuis acheter gardé", FAB, "(a[\"sens\"], dernier) not in ((\"relevé\", \"acheter\"), (\"abaissé\", \"vendre\"))", "True", "T6"),
    ("S40 table des titres ignorée", FAB, "a_la_main.pop(ici, None)", "a_la_main.pop(ici, None) and None", "T10"),
    ("S41 titre changé admis", FAB, "if juste and juste[\"texte\"] != r[\"texte\"]:", "if False:", "T7"),
    ("S42 titre jamais rencontré admis", FAB, "    if a_la_main:\n", "    if False:\n", "T7"),
    ("S43 lecteur sans l'empreinte de la table", LEC, "    CARNET.verifier_au_carnet(racine, TABLE, None)\n", "", "T8"),
    ("S44 source changée admise", FAB, "if hashlib.sha256(octets).hexdigest() != empreinte:", "if False:", "T7"),
    ("S15 la veille avant le même jour", FAB, "f = par_jour.pop(x[\"date\"], None)", "f = None", "T5"),
)


def main(argv):
    """Joue les épreuves, puis les sabotages si on le demande.

    ① RÔLE — La commande.
    ② CONTEXTE D'APPEL — À la main.
    ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le code.
      [rend: 1]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Affiche.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if len(argv) not in (2, 3) or (len(argv) == 3 and argv[2] != "--saboter"):
        print("IMPOSSIBLE : usage — <racine> [--saboter]")
        return 2
    racine, mauvais = os.path.abspath(argv[1]), 0
    sys.path.insert(0, os.path.join(racine, "programmes"))
    try:
        for nom, fautes in epreuves(racine, charger(racine, FAB), charger(racine, LEC)).items():
            print(f"{'OK   ' if not fautes else 'ROUGE'} {nom}" + "".join(f"\n        {x}" for x in fautes[:5]))
            mauvais += bool(fautes)
        for nom, prog, a, b, vise in (SABOTAGES if len(argv) == 3 else ()):
            m = charger(racine, LEC if prog == REGLE else prog, a, b)
            try:
                r = epreuves(racine, m if prog == FAB else charger(racine, FAB), m if prog == LEC else charger(racine, LEC),
                             m if prog == REGLE else None)
                tombe = bool(r[vise])
            except (KeyError, m.__dict__.get("Refus", ValueError)) as e:
                r, tombe = {vise: [repr(e)]}, False
            print(f"{'MORD ' if tombe else 'MUET '} {nom} → {vise} : {(r[vise] or ['rien'])[0][:110]}")
            mauvais += not tombe
    except (OSError, LookupError, ValueError) as e:
        print(f"IMPOSSIBLE : {type(e).__name__} : {e}")
        return 2
    print("VERDICT : " + ("conforme" if not mauvais else f"{mauvais} faute(s)"))
    return 1 if mauvais else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
