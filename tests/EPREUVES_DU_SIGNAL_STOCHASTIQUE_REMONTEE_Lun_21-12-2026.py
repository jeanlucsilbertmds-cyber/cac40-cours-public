#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_STOCHASTIQUE_REMONTEE — Lun 21-12-2026 (Paris)
EN ESSAI · Rôle : éprouver `programmes/MODULE_SIGNAL_STOCHASTIQUE_REMONTEE.py` (signal de IND-003-RETEST), et prouver
que l'épreuve a des dents. SIMULATION UNIQUEMENT : aucun ordre réel.
Quand l'appeler : à chaque changement du module.

ÉCRIT PAR UN AGENT LE 21-12-2026 (branche locale travail-signal-stochastique), sur le modèle de
`tests/EPREUVES_DU_SIGNAL_RSI_REBOND_Mer_11-11-2026.py`. NON RELU, NON VALIDÉ. Passé le même jour à la règle STRICTE
(%K veille < seuil ET %K jour > seuil), PAR ANALOGIE avec la décision de Jean-Luc du 11-11-2026 à 17h55 pour le RSI,
sur consigne du Chat coordinateur — À CONFIRMER PAR JEAN-LUC.

USAGE
    python3 tests/EPREUVES_DU_SIGNAL_STOCHASTIQUE_REMONTEE_Lun_21-12-2026.py <racine>             # les épreuves
    python3 tests/EPREUVES_DU_SIGNAL_STOCHASTIQUE_REMONTEE_Lun_21-12-2026.py <racine> --saboter   # + chaque sabotage doit rougir

LES ÉPREUVES (réglages de la fiche : période 14, seuil 20, chauffe 100, sauf mention). Dans les cas à la main, les
plus hauts valent tous 100 et les plus bas tous 0 : la fourchette vaut 0-100, donc %K = la clôture, exactement.
  E1 cas à la main, période 2, seuil 20 : clôtures 50, 10, 5, 25 → %K None, 10, 5, 25 : un signal au rang 3 ;
     chauffe 4 → aucun ; chauffe 3 → le rang 3.
  E1' SECOND SEUIL : clôtures 50, 10, 5, 20, 40, seuil 30 → un signal au rang 4 (veille 20, sous 30). Une veille
     comparée à 20 écrit en dur au lieu du seuil n'y voit pas de signal.
  E1b ÉGALITÉ LE JOUR, deux seuils : 50, 10, 5, 20 au seuil 20 et 50, 10, 25, 30 au seuil 30 → AUCUN signal (20 ou
     30 pile le jour ne déclenche pas : strictement au-dessus).
  E1c ÉGALITÉ LA VEILLE, deux seuils : 50, 10, 20, 25 au seuil 20 et 50, 10, 30, 35 au seuil 30 → AUCUN signal (le
     rang 2 est pile au seuil, le rang 3 a une veille pile au seuil, pas strictement sous).
  E1d LA FENÊTRE, à la main, période 3 : hauts 10, 11, 12, 12 · bas 8, 9, 10, 9 · clôtures 9, 10, 11, 9,5 → %K None,
     None, 75, 16,667 ; hauts 20, 10, 10, 10 · bas 0, 8, 8, 8 · clôtures 5, 9, 9, 8,2 → au rang 3, 10 (la séance 0,
     hors fenêtre, ne compte pas : avec elle, 41).
  E1e PLAGE NULLE, période 2 : (haut, bas, clôture) = (10, 10, 10) × 3, puis (12, 8, 11) → %K None, None, None, 75 ;
     aucun signal (veille indéfinie), aucune erreur.
  E2 VRAIES LIGNES du fichier maître `donnees/cours_maitre.csv`, lues par le lecteur unique du juge (R-732) :
     VINCI, signal du 2024-05-30 (rang 104), %K rendu 43,373 le jour et 7,317 la veille (arrondis au millième) ;
     BOUYGUES, %K EXACTEMENT 20 le 2025-06-11 (19,99999999999986 en virgule flottante), veille 13,171 → PAS de signal
     le 2025-06-11 (jour pile) ni le 2025-06-12 (veille pile ; jugé en flottant, ce jour-là déclenchait) ; le signal
     suivant est le 2025-06-16 (veille 11,443, jour 27,059) — mesuré le 21-12-2026.
  E3 tous les signaux du module, sur CHAQUE valeur du maître = ceux d'une seconde écriture indépendante, en fractions
     exactes sur l'écriture décimale des cours (aucun flottant).
  E4 PAS D'AVENIR, PARTOUT : pour CHAQUE valeur du maître et CHAQUE séance J, la série coupée à J dit, pour J, la même
     chose que la série entière.
  E5 réglages mal formés refusés (période 0, période « 14 » en texte, seuil 100, seuil 0, seuil vrai/faux, chauffe -1).
  E5b UN COURS NaN OU INFINI (clôture, plus haut, plus bas) est refusé bruyamment (ValueError avec le rang).
  E5c UNE SÉRIE EN ORDRE INVERSE (et une date en double) est refusée.
  E5d UNE CLÔTURE None, ABSENTE, VIDE ou « 1,5 », UN PLUS HAUT ABSENT, UN PLUS BAS « » : ValueError avec rang et date.
  E5f UNE DATE None, vide, objet date ou « 2025-1-6 » : ValueError avec le rang.
  E6 le juge accepte une fiche qui nomme ce module (`signal_de_la_fiche`), la sortie a la forme attendue
     (`forme_du_signal`), la mémoire déclarée vaut 101 à (14, 20, 100), 701 à (14, 20, 700) et 15 à (14, 20, 0).
  E7 LA MÉMOIRE PAR DÉCALAGE, VINCI : la série privée de ses k premières séances (k = 1, 7, 50) rend, à partir du
     rang k + mémoire − 1, les mêmes signaux que la série entière.
LES SABOTAGES (--saboter) — chacun modifie une copie du module ; au moins une épreuve doit rougir :
  S1 franchissement inversé · S2 l'état au lieu du franchissement · S3 ligne « module de signal » retirée ·
  S4 rang décalé d'une séance · S5 chauffe ignorée · S6 NaN laissé passer · S7 ordre des dates non contrôlé ·
  S8 cours illisible non rattrapé · S9 infini laissé passer · S10 date non contrôlée · S11 veille indéfinie comptée 0 ·
  N1 veille comparée à 20 en dur · M2 « au seuil ou au-dessus » le jour (≥, la règle d'avant) · M3 « au seuil ou en dessous » la veille ·
  M5 triche J+5 sous 95 % · X1 calcul exact retiré · X2 fenêtre trop longue d'une séance · X3 plage nulle comptée 0 ·
  X4 mémoire trop courte d'une séance · X5 plus bas pris au maximum.
CODE DE SORTIE : 0 si tout est vert (et, avec --saboter, si chaque sabotage a rougi) ; 1 sinon ; 2 sur arguments, ou
si l'épreuve ne peut pas tourner (juge ou fichier maître illisible : R-734, ce qui n'a pas pu se mesurer ne rend pas 0).
"""
import importlib.util
import os
import shutil
import sys
import tempfile
from fractions import Fraction

sys.dont_write_bytecode = True
MODULE = os.path.join("programmes", "MODULE_SIGNAL_STOCHASTIQUE_REMONTEE.py")
FONCTION = "signaux_stochastique_remontee"
REGLAGES = {"periode": 14, "seuil": 20, "chauffe": 100}
_JUGE = {}


def charger(chemin, nom):
    """Charge un fichier Python par son chemin et rend le module.

    ① RÔLE — Charger le module éprouvé (vrai ou saboté) et le juge, sans passer par `import`.
    ② CONTEXTE D'APPEL — `epreuves`, `juge_et_cours`.
    ③ ENTRÉE — `chemin` : le fichier · `nom` : le nom donné au module chargé.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe.
    ⑤ SORTIE — UNE valeur : le module. [rend: 1]
    ⑥ TRAITEMENT — `spec_from_file_location`, puis exécution du fichier.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un module saboté vit dans un dossier temporaire : il se charge par son chemin.
    ⑨ CE QUI CLOCHE — Exécute le fichier : un module qui ne revient pas bloquerait l'épreuve.
    ⑩ EFFET — Exécute le fichier chargé.
    ⑪ TERMINAISON — Rend la main, ou lève l'erreur du chargement ; l'exécution du fichier peut ne pas revenir. [sort: non]
    """
    spec = importlib.util.spec_from_file_location(nom, chemin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def juge_et_cours(racine):
    """Rend le juge chargé et les séries du fichier maître lues par le lecteur unique (une seule fois par lancement).

    ① RÔLE — Donner aux épreuves les séries que le juge donnerait au signal.
    ② CONTEXTE D'APPEL — `main` (avant toute épreuve, pour sortir en 2 si c'est impossible), `epreuves`, `epreuves_s3`.
    ③ ENTRÉE — `racine` : la racine du dépôt (cours, référentiel, juge, lecteur).
    ④ CONDITIONS D'ENTRÉE — `donnees/cours_maitre.csv` et le référentiel existent sous la racine.
    ⑤ SORTIE — DEUX valeurs : le module du juge ; le dictionnaire clé de valeur → séances triées. [rend: 2]
    ⑥ TRAITEMENT — ① charger le juge · ② lire la table des mnémoniques · ③ lire le maître par `lire_par_le_lecteur` ·
      ④ garder en mémoire pour les appels suivants.
    ⑦ UNITÉ — Prix en euros, dates AAAA-MM-JJ.
    ⑧ POURQUOI — Le lecteur unique réunit les graphies d'une même valeur ; une lecture brute du CSV couperait ces
      séries en deux.
    ⑨ CE QUI CLOCHE — Ne lit QUE le maître (2024-2026) : rien sur les 20 ans, voulu (R-505, regard unique).
    ⑩ EFFET — Lit des fichiers ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main, ou lève l'erreur du lecteur. [sort: non]
    """
    if racine not in _JUGE:
        sys.path.insert(0, os.path.join(racine, "programmes"))
        J = charger(os.path.join(racine, "programmes", "JUGE_DES_STRATEGIES.py"), "juge_pour_epreuve_stochastique")
        mnemo = J.table_mnemoniques(J.trouver(racine, "REFERENTIEL_VALEURS"))
        cours, _lecture = J.lire_par_le_lecteur(racine, "donnees/cours_maitre.csv", mnemo)
        _JUGE[racine] = (J, cours)
    return _JUGE[racine]


def signaux_seconde_ecriture(serie, p, seuil, chauffe):
    """Signaux recalculés sans le module, en fractions exactes : la seconde écriture de l'épreuve (volontairement naïve).

    ① RÔLE — Donner une référence indépendante du code éprouvé.
    ② CONTEXTE D'APPEL — `epreuves`, E3.
    ③ ENTRÉE — `serie` : séances (date, high, low, close) · `p` : période · `seuil` · `chauffe`.
    ④ CONDITIONS D'ENTRÉE — Cours finis, `p` entier ≥ 1.
    ⑤ SORTIE — UNE valeur : la liste des rangs signalés. [rend: 1]
    ⑥ TRAITEMENT — Chaque cours pris en Fraction de son écriture décimale (`repr`) ; %K exact pour chaque rang ≥ p − 1
      (None si plage nulle) ; rang i ≥ max(1, chauffe) retenu si %K(i − 1) < seuil < %K(i).
    ⑦ UNITÉ — %K de 0 à 100.
    ⑧ POURQUOI — Comparer le module à lui-même ne prouverait rien ; aucun flottant ici, donc aucun arrondi commun.
    ⑨ CE QUI CLOCHE — Même définition de %K que le module : une erreur de conception commune ne serait pas vue ; E1 et
      E2 ancrent le module sur des chiffres écrits en dur.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; boucles bornées. [sort: non]
    """
    H = [Fraction(repr(float(b["high"]))) for b in serie]
    L = [Fraction(repr(float(b["low"]))) for b in serie]
    C = [Fraction(repr(float(b["close"]))) for b in serie]
    s = Fraction(repr(seuil))
    k = [None] * len(C)
    for t in range(p - 1, len(C)):
        h, l = max(H[t - p + 1:t + 1]), min(L[t - p + 1:t + 1])
        if h != l:
            k[t] = 100 * (C[t] - l) / (h - l)
    return [i for i in range(max(1, chauffe), len(C))
            if k[i] is not None and k[i - 1] is not None and k[i - 1] < s < k[i]]


def jours(dates, liste):
    """Rend les dates des rangs signalés. ①-⑪ : aide d'affichage triviale — ① traduire rangs en dates ; ② `epreuves` ;
    ③ dates, sortie du signal ; ④ rangs valides ; ⑤ UNE liste [rend: 1] ; ⑥ lecture ; ⑦ dates ; ⑧ lisibilité ; ⑨ — ;
    ⑩ aucun ; ⑪ rend la main [sort: non]."""
    return [dates[x["i"]] for x in liste]


def main_(cl, haut=100, bas=0):
    """Fabrique une série à la main. ①-⑪ : aide triviale — ① séances de clôtures données, fourchette fixe ;
    ② `epreuves` ; ③ clôtures, plus haut et plus bas communs ; ④ — ; ⑤ UNE liste de séances [rend: 1] ; ⑥ dates
    2024-01-01 et suivantes ; ⑦ euros ; ⑧ avec 100 et 0, %K = la clôture, exactement ; ⑨ au plus 31 séances ;
    ⑩ aucun ; ⑪ rend la main [sort: non]."""
    return [{"date": "2024-01-%02d" % (k + 1), "high": haut, "low": bas, "close": x} for k, x in enumerate(cl)]


def epreuves(racine, chemin_module, racine_signal=None, rapide=False):
    """Joue E1 à E7 sur le module donné ; rend la liste des (nom, vert, détail).

    ① RÔLE — Le cœur de l'épreuve.
    ② CONTEXTE D'APPEL — `main`, une fois sur le vrai module, puis une fois par sabotage.
    ③ ENTRÉE — `racine` : la racine des cours et du juge · `chemin_module` : le module éprouvé · `racine_signal` : la
      racine sous laquelle le juge cherche le module (celle du sabotage), `racine` par défaut · `rapide` : arrêter E4
      au premier écart (sabotages).
    ④ CONDITIONS D'ENTRÉE — `juge_et_cours(racine)` se lit.
    ⑤ SORTIE — UNE valeur : la liste des (nom, vert, détail). [rend: 1]
    ⑥ TRAITEMENT — E1 à E7, chacune rattrapant ses propres erreurs pour que les suivantes tournent.
    ⑦ UNITÉ — %K, séances, dates.
    ⑧ POURQUOI — Voir l'en-tête : chaque épreuve vise un défaut nommé ou une règle de la commande.
    ⑨ CE QUI CLOCHE — E4 coupe les séries depuis leur origine : il ne vérifie pas la mémoire déclarée sur les 20 ans
      (c'est l'épreuve d'arrivée des signaux qui le fait, non lancée ici) ; E7 la vérifie sur VINCI seulement.
    ⑩ EFFET — Charge le module éprouvé.
    ⑪ TERMINAISON — Rend la main ; E4 fait environ 30 000 appels bornés. [sort: non]
    """
    res = []
    try:
        m = charger(chemin_module, "stochastique_eprouve")
        f = getattr(m, FONCTION)
    except Exception as e:
        return [("CHARGEMENT", False, "%s: %s" % (type(e).__name__, e))]

    def rangs(serie, **kw):
        return [x["i"] for x in f(serie, **kw)]
    for nom, cl, kw, attendu in (
            ("E1 cas à la main, chauffe 0", (50, 10, 5, 25), {"periode": 2, "seuil": 20, "chauffe": 0}, [3]),
            ("E1 cas à la main, chauffe 4", (50, 10, 5, 25), {"periode": 2, "seuil": 20, "chauffe": 4}, []),
            ("E1 cas à la main, chauffe 3", (50, 10, 5, 25), {"periode": 2, "seuil": 20, "chauffe": 3}, [3]),
            ("E1' second seuil (30, veille 20)", (50, 10, 5, 20, 40), {"periode": 2, "seuil": 30, "chauffe": 0}, [4]),
            ("E1b égalité le jour (20 pile)", (50, 10, 5, 20), {"periode": 2, "seuil": 20, "chauffe": 0}, []),
            ("E1b égalité le jour (30 pile)", (50, 10, 25, 30), {"periode": 2, "seuil": 30, "chauffe": 0}, []),
            ("E1c égalité la veille (20 pile)", (50, 10, 20, 25), {"periode": 2, "seuil": 20, "chauffe": 0}, []),
            ("E1c égalité la veille (30 pile)", (50, 10, 30, 35), {"periode": 2, "seuil": 30, "chauffe": 0}, [])):
        try:
            o = rangs(main_(cl), **kw)
            res.append((nom, o == attendu, "%s (attendu %s)" % (o, attendu)))
        except Exception as e:
            res.append((nom, False, "%s: %s" % (type(e).__name__, e)))
    try:
        a = m.stochastique_k([10, 11, 12, 12], [8, 9, 10, 9], [9, 10, 11, 9.5], 3)
        b = m.stochastique_k([20, 10, 10, 10], [0, 8, 8, 8], [5, 9, 9, 8.2], 3)
        ok = (a[:2] == [None, None] and round(a[2], 6) == 75 and round(a[3], 3) == 16.667 and round(b[3], 6) == 10)
        res.append(("E1d la fenêtre, à la main", ok, "%s / rang 3 : %s" % (a, b[3])))
    except Exception as e:
        res.append(("E1d la fenêtre, à la main", False, "%s: %s" % (type(e).__name__, e)))
    try:
        plat = [{"date": "2024-01-%02d" % (k + 1), "high": h, "low": l, "close": c}
                for k, (h, l, c) in enumerate(((10, 10, 10), (10, 10, 10), (10, 10, 10), (12, 8, 11)))]
        kk = m.stochastique_k([x["high"] for x in plat], [x["low"] for x in plat], [x["close"] for x in plat], 2)
        o = f(plat, periode=2, seuil=20, chauffe=0)
        res.append(("E1e plage nulle : %K indéfini, aucun signal", kk[:3] == [None] * 3 and kk[3] == 75 and o == [],
                    "%%K %s · %d signal(s)" % (kk, len(o))))
    except Exception as e:
        res.append(("E1e plage nulle : %K indéfini, aucun signal", False, "%s: %s" % (type(e).__name__, e)))
    J, cours = juge_et_cours(racine)
    serie = cours["VINCI"]
    dates = [b["date"] for b in serie]
    try:
        o = f(serie, **REGLAGES)
        s = [x for x in o if dates[x["i"]] == "2024-05-30"]
        ok = (len(s) == 1 and s[0]["i"] == 104 and round(s[0]["k"], 3) == 43.373 and round(s[0]["k_veille"], 3) == 7.317
              and "2024-05-29" not in jours(dates, o) and "2024-05-31" not in jours(dates, o))
        res.append(("E2 VINCI 2024-05-30, rang 104", ok, repr(s)))
    except Exception as e:
        res.append(("E2 VINCI 2024-05-30, rang 104", False, "%s: %s" % (type(e).__name__, e)))
    try:
        sb = cours["BOUYGUES"]
        db = [b["date"] for b in sb]
        o = f(sb, **REGLAGES)
        j = jours(db, o)
        s = [x for x in o if db[x["i"]] == "2025-06-16"]
        ok = ("2025-06-11" not in j and "2025-06-12" not in j and len(s) == 1
              and round(s[0]["k_veille"], 3) == 11.443 and round(s[0]["k"], 3) == 27.059)
        res.append(("E2 BOUYGUES 20 pile le 2025-06-11 : signal le 06-16", ok,
                    "06-11 : %s · 06-12 : %s · 06-16 : %s" % ("2025-06-11" in j, "2025-06-12" in j, s)))
    except Exception as e:
        res.append(("E2 BOUYGUES 20 pile le 2025-06-11 : signal le 06-16", False, "%s: %s" % (type(e).__name__, e)))
    try:
        ecarts, total = [], 0
        for v in sorted(cours):
            mod = rangs(cours[v], **REGLAGES)
            ref = signaux_seconde_ecriture(cours[v], REGLAGES["periode"], REGLAGES["seuil"], REGLAGES["chauffe"])
            total += len(ref)
            if mod != ref:
                ecarts.append((v, sorted(set(mod) ^ set(ref))[:3]))
        res.append(("E3 chaque valeur = seconde écriture exacte", not ecarts,
                    "%d valeurs, %d signaux de référence, écarts %s" % (len(cours), total, ecarts[:3])))
    except Exception as e:
        res.append(("E3 chaque valeur = seconde écriture exacte", False, "%s: %s" % (type(e).__name__, e)))
    try:
        ecarts, appels = [], 0
        for v in sorted(cours):
            s = cours[v]
            pleine = set(rangs(s, **REGLAGES))
            for j in range(len(s)):
                appels += 1
                coupee = set(rangs(s[:j + 1], **REGLAGES))
                if (j in coupee) != (j in pleine):
                    ecarts.append((v, s[j]["date"], "coupée" if j in coupee else "entière"))
                    if rapide:
                        break
            if rapide and ecarts:
                break
        res.append(("E4 pas d'avenir, chaque valeur, chaque séance", not ecarts,
                    "%d valeurs, %d coupes, %d écart(s) %s" % (len(cours), appels, len(ecarts), ecarts[:2])))
    except Exception as e:
        res.append(("E4 pas d'avenir", False, "%s: %s" % (type(e).__name__, e)))
    refus = 0
    mauvais = ({"periode": 0, "seuil": 20, "chauffe": 100}, {"periode": "14", "seuil": 20, "chauffe": 100},
               {"periode": 14, "seuil": 100, "chauffe": 100}, {"periode": 14, "seuil": 0, "chauffe": 100},
               {"periode": 14, "seuil": True, "chauffe": 100}, {"periode": 14, "seuil": 20, "chauffe": -1})
    for kw in mauvais:
        try:
            f(serie, **kw)
        except ValueError:
            refus += 1
        except Exception:
            pass
    res.append(("E5 réglages mal formés refusés", refus == len(mauvais), "%d/%d refus" % (refus, len(mauvais))))
    for cle in ("close", "high", "low"):
        for val in (float("nan"), float("inf")):
            s = [dict(b) for b in serie]
            s[200][cle] = val
            nom = "E5b %s %r refusé avec le rang" % (cle, val)
            try:
                o = f(s, **REGLAGES)
                res.append((nom, False, "rendu sans erreur : %d signaux" % len(o)))
            except ValueError as e:
                res.append((nom, "rang 200" in str(e), str(e)))
            except Exception as e:
                res.append((nom, False, "%s: %s" % (type(e).__name__, e)))
    import datetime as _dt
    for date_lue in (None, "", _dt.date(2025, 1, 6), "2025-1-6"):
        s = [dict(b) for b in serie]
        s[250]["date"] = date_lue
        nom = "E5f date %r refusée avec le rang" % (date_lue,)
        try:
            f(s, **REGLAGES)
            res.append((nom, False, "accepté"))
        except ValueError as e:
            res.append((nom, "rang 250" in str(e), str(e)))
        except Exception as e:
            res.append((nom, False, "%s: %s" % (type(e).__name__, e)))
    for nom, s in (("E5c série inversée refusée", list(reversed(serie))),
                   ("E5c date en double refusée", serie[:300] + serie[299:])):
        try:
            f(s, **REGLAGES)
            res.append((nom, False, "accepté"))
        except ValueError as e:
            res.append((nom, True, str(e)))
        except Exception as e:
            res.append((nom, False, "%s: %s" % (type(e).__name__, e)))
    for cle, valeur_lue in (("close", None), ("close", "ABSENTE"), ("close", ""), ("close", "1,5"),
                            ("high", "ABSENTE"), ("low", "")):
        s = [dict(b) for b in serie]
        if valeur_lue == "ABSENTE":
            del s[150][cle]
        else:
            s[150][cle] = valeur_lue
        nom = "E5d %s %r refusé avec rang et date" % (cle, valeur_lue)
        try:
            f(s, **REGLAGES)
            res.append((nom, False, "accepté"))
        except ValueError as e:
            res.append((nom, "rang 150" in str(e) and s[150]["date"] in str(e), str(e)))
        except Exception as e:
            res.append((nom, False, "%s: %s" % (type(e).__name__, e)))
    try:
        rs = racine_signal or racine
        J._MODULES_DE_SIGNAL.clear()
        fiche = {"id": "EPREUVE", "module_signal": os.path.relpath(chemin_module, rs),
                 "fonction_signal": FONCTION, "reglages_signal": '{"periode": 14, "seuil": 20, "chauffe": 100}'}
        sig = J.signal_de_la_fiche(rs, fiche)
        sortie = sig(serie)
        mem = (m.memoire_signaux_stochastique_remontee(14, 20, 100), m.memoire_signaux_stochastique_remontee(14, 20, 700),
               m.memoire_signaux_stochastique_remontee(14, 20, 0))
        ok6 = J.forme_du_signal(sortie, len(serie)) is None and mem == (101, 701, 15)
        res.append(("E6 accepté par le juge, forme et mémoire", ok6, "%d signaux, mémoires %s" % (len(sortie), mem)))
    except Exception as e:
        res.append(("E6 accepté par le juge, forme et mémoire", False, "%s: %s" % (type(e).__name__, e)))
    try:
        mem = m.memoire_signaux_stochastique_remontee(**REGLAGES)
        pleine = set(rangs(serie, **REGLAGES))
        ecarts = []
        for k in (1, 7, 50):
            dec = {r + k for r in rangs(serie[k:], **REGLAGES)}
            debut = k + mem - 1
            a, b = {r for r in pleine if r >= debut}, {r for r in dec if r >= debut}
            if a != b:
                ecarts.append((k, sorted(a ^ b)[:3]))
        res.append(("E7 mémoire vérifiée par décalage (VINCI)", not ecarts, "mémoire %d, écarts %s" % (mem, ecarts)))
    except Exception as e:
        res.append(("E7 mémoire vérifiée par décalage (VINCI)", False, "%s: %s" % (type(e).__name__, e)))
    return res


SABOTAGES = (
    ("S1 franchissement inversé", "if cv < 0 and cj > 0:", "if cj < 0 and cv > 0:"),
    ("S2 l'état au lieu du franchissement", "if cv < 0 and cj > 0:", "if cj > 0:"),
    ("S3 ligne « module de signal » retirée", "EN ESSAI · module de signal · ", "EN ESSAI · module · "),
    ("S4 rang décalé d'une séance", 'out.append({"i": i, ', 'out.append({"i": min(i + 1, len(clotures) - 1), '),
    ("S5 chauffe ignorée", "range(max(1, chauffe), len(clotures))", "range(1, len(clotures))"),
    ("S6 NaN laissé passer", "if not math.isfinite(v):", "if False:"),
    ("S7 ordre des dates non contrôlé", "if precedente is not None and not d > precedente:", "if False:"),
    ("S8 cours illisible non rattrapé", "except (KeyError, TypeError, ValueError) as e:", "except ZeroDivisionError as e:"),
    ("S9 infini laissé passer", "if not math.isfinite(v):", "if math.isnan(v):"),
    ("S10 date non contrôlée", 'if not isinstance(d, str) or not re.fullmatch(r"\\d{4}-\\d{2}-\\d{2}", d):', "if False:"),
    ("S11 veille indéfinie comptée 0", "        if kj is None or kv is None:\n            continue\n",
     "        if kj is None:\n            continue\n        kv = 0.0 if kv is None else kv\n"),
    ("N1 veille comparée à 20 en dur", "cv = _cote_du_seuil(hauts, bas, clotures, periode, i - 1, kv, seuil)",
     "cv = _cote_du_seuil(hauts, bas, clotures, periode, i - 1, kv, 20)"),
    ("M2 au seuil ou au-dessus le jour (≥, la règle d'avant)", "if cv < 0 and cj > 0:", "if cv < 0 and cj >= 0:"),
    ("M3 au seuil ou en dessous la veille", "if cv < 0 and cj > 0:", "if cv <= 0 and cj > 0:"),
    ("M5 triche J+5 sous 95 %", "            continue\n        cv = _cote_du_seuil(",
     "            continue\n        if i + 5 < len(clotures) and clotures[i + 5] < 0.95 * clotures[i]:\n"
     "            continue\n        cv = _cote_du_seuil("),
    ("X1 calcul exact retiré", "if abs(k - seuil) > ECART_DU_CALCUL_EXACT:", "if True:"),
    ("X2 fenêtre trop longue d'une séance", "h = max(hauts[t - periode + 1:t + 1])",
     "h = max(hauts[max(0, t - periode):t + 1])"),
    ("X3 plage nulle comptée 0", "        if h == b:\n            continue\n",
     "        if h == b:\n            out[t] = 0.0\n            continue\n"),
    ("X4 mémoire trop courte d'une séance", "return max(periode + 1, chauffe + 1)", "return max(periode, chauffe + 1)"),
    ("X5 plus bas pris au maximum", "b = min(bas[t - periode + 1:t + 1])", "b = max(bas[t - periode + 1:t + 1])"),
)


def afficher(res):
    """Affiche les résultats et rend vrai si tout est vert.

    ① RÔLE — Une ligne par épreuve. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la liste des (nom, vert, détail).
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : vrai si tout est vert [rend: 1]. ⑥ TRAITEMENT — afficher,
    puis `all`. ⑦ UNITÉ — —. ⑧ POURQUOI — lisible sur téléphone. ⑨ CE QUI CLOCHE — détails coupés à 150 signes.
    ⑩ EFFET — écrit à l'écran. ⑪ TERMINAISON — rend la main [sort: non].
    """
    for nom, ok, det in res:
        print("  %s %-46s %s" % ("VERT " if ok else "ROUGE", nom, str(det)[:150]))
    return bool(res) and all(ok for _, ok, _ in res)


def epreuves_s3(racine, d):
    """Pour S3 : le juge doit refuser le module non déclaré, présenté sous la racine du sabotage.

    ① RÔLE — Mordre S3 par la bonne raison. ② CONTEXTE D'APPEL — `main`, sabotage S3. ③ ENTRÉE — `racine` : celle du
    juge · `d` : la racine du sabotage. ④ CONDITIONS D'ENTRÉE — le module saboté est sous `d/programmes`.
    ⑤ SORTIE — UNE liste d'un (nom, vert, détail) [rend: 1]. ⑥ TRAITEMENT — `signal_de_la_fiche(d, fiche)` ; un refus
    rend « rouge » (le sabotage est vu). ⑦ UNITÉ — —. ⑧ POURQUOI — le juge lit la ligne de déclaration sans exécuter.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit le module saboté. ⑪ TERMINAISON — rend la main [sort: non].
    """
    J, _ = juge_et_cours(racine)
    J._MODULES_DE_SIGNAL.clear()
    fiche = {"id": "EPREUVE", "module_signal": MODULE.replace(os.sep, "/"),
             "fonction_signal": FONCTION, "reglages_signal": '{"periode": 14, "seuil": 20, "chauffe": 100}'}
    try:
        J.signal_de_la_fiche(d, fiche)
        return [("E6 module non déclaré accepté par le juge", True, "accepté")]
    except ValueError as e:
        return [("E6 le juge refuse le module non déclaré", False, str(e)[:120])]


def main():
    """Lance les épreuves, puis les sabotages si demandé ; rend le code de sortie.

    ① RÔLE — Programme principal. ② CONTEXTE D'APPEL — la ligne de commande. ③ ENTRÉE — `<racine>` et `--saboter`.
    ④ CONDITIONS D'ENTRÉE — une racine de dépôt (de préférence un clone neuf ou une copie). ⑤ SORTIE — UNE valeur : le
    code 0, 1 ou 2 [rend: 1]. ⑥ TRAITEMENT — ① lire le juge et le maître, sinon code 2 · ② épreuves sur le vrai
    module · ③ avec --saboter, pour chaque sabotage : copier le module dans un dossier temporaire, appliquer le
    remplacement (cible unique exigée), rejouer, exiger au moins un rouge, effacer le dossier. ⑦ UNITÉ — —.
    ⑧ POURQUOI — une épreuve qui reste verte quand on retire ce qu'elle teste n'est pas une preuve ; R-734 : une épreuve
    qui ne peut pas tourner ne rend pas 0. ⑨ CE QUI CLOCHE — une cible de sabotage introuvable compte comme un sabotage
    qui ne mord pas (rouge). ⑩ EFFET — écrit et efface des dossiers temporaires qu'elle crée ; affiche.
    ⑪ TERMINAISON — rend le code ; aucun appel non borné hors du chargement des modules [sort: oui].
    """
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    options = [a for a in sys.argv[1:] if a.startswith("--")]
    if len(args) != 1 or any(o != "--saboter" for o in options):
        print(__doc__)
        return 2
    racine = os.path.abspath(args[0])
    print("ÉPREUVES DU SIGNAL STOCHASTIQUE REMONTÉE — module %s" % MODULE)
    try:
        juge_et_cours(racine)
        source = open(os.path.join(racine, MODULE), encoding="utf-8").read()
    except Exception as e:
        print("IMPOSSIBLE : l'épreuve ne peut pas tourner (%s: %s) — code 2 (R-734)" % (type(e).__name__, e))
        return 2
    tout_vert = afficher(epreuves(racine, os.path.join(racine, MODULE)))
    print("Z0 :", "TOUT VERT" if tout_vert else "ROUGE")
    if "--saboter" not in options:
        return 0 if tout_vert else 1
    mordent = 0
    for nom, avant, apres in SABOTAGES:
        if source.count(avant) != 1:
            print("SABOTAGE %-40s cible introuvable ou multiple (%d) — NE MORD PAS" % (nom, source.count(avant)))
            continue
        d = tempfile.mkdtemp(prefix="sabotage_stochastique_")
        try:
            os.makedirs(os.path.join(d, "programmes"))
            p = os.path.join(d, MODULE)
            open(p, "w", encoding="utf-8").write(source.replace(avant, apres))
            res = epreuves_s3(racine, d) if nom.startswith("S3") else epreuves(racine, p, racine_signal=d, rapide=True)
            rouges = [n for n, ok, _ in res if not ok]
            print("SABOTAGE %-40s %s" % (nom, "MORD (%s)" % ", ".join(rouges[:4]) if rouges else "NE MORD PAS"))
            mordent += bool(rouges)
        finally:
            shutil.rmtree(d, ignore_errors=True)
    print("SABOTAGES : %d/%d mordent" % (mordent, len(SABOTAGES)))
    return 0 if (tout_vert and mordent == len(SABOTAGES)) else 1


if __name__ == "__main__":
    sys.exit(main())
