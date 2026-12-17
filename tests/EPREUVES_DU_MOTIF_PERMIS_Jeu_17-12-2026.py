"""ÉPREUVES DU MOTIF PERMIS — le tirage du motif décalé pioche parmi les valeurs PERMISES (superviseur R-759, 17-12-2026).

SIMULATION UNIQUEMENT — aucun ordre réel.

LE SENS : le hasard du contrôle 2 (`MODULE_JUGEMENT._tirer_le_motif_decale`, A-1471) piochait ses actions parmi toutes
les valeurs qui ont une série (environ 73) puis rejetait l'essai si l'une n'était pas permise ce jour-là (dans l'indice :
environ 40). Avec k étiquettes, un essai réussissait avec la probabilité C(40,k) ÷ C(73,k) ; après 1 000 essais la grappe
partait au compteur de la fin des données (A-1128) : 26 % des grappes de 10 étiquettes, 97 % de celles de 15 (calcul du
superviseur R-759 du 17-12-2026). Aucune des 3 150 versions d'IND-001-RETEST n'avait de p_hasard_70. Réparation (verdict
DE FOND sous trois amendements, délégation de Jean-Luc du 16-12-2026 à 07h22 : « Tu as délégation pour terminer tout les
traitements selon les avis de l'expert ») : A1 piocher dans U = les valeurs permises à AU MOINS UN jour de la grappe pour
ce départ ; A2 un compteur distinct qui rend INCONNU ; A3 ces épreuves.

LES ÉPREUVES, dans l'ordre :
  EC-PLACEMENT (secondes) — dans un monde de 73 séries dont environ 40 dans l'indice, avec entrées et sorties datées au
    milieu des grappes : une stratégie par forme d'achats ; AUCUNE grappe non placée (la case du contrat
    CASE_SANS_ACTIONS_PERMISES vaut 0). Rougit si la pioche revient à tout l'univers (sabotage i).
  EC-ATTEIGNABLE (secondes) — VRAIE LIGNE (R-732) : ACCOR est rentré dans le CAC 40 le 18-03-2024
    (donnees/sources_indice/PASSAGES_DANS_LE_CAC40.csv, avis officiel) ; une grappe réelle (cours de
    donnees/cours_maitre.csv) achète AIR LIQUIDE le 14-03-2024 puis ACCOR le 18-03-2024 : à son propre départ, la
    population doit contenir les deux. Rougit si la réunion devient l'intersection sur toute la grappe (sabotage ii).
  EC-SILENCE (secondes) — un monde où, sauf un jour, trop peu de valeurs sont permises pour une grappe de 15
    étiquettes : le compteur doit être non nul ET `mesurer_le_hasard` doit rendre INCONNU avec la raison dite. Rougit
    si la grappe est retirée en silence (sabotage iii) ou si la garde du contrôle 2 est supprimée (sabotage iv).
  EC-MEMOIRE (secondes) — VRAIE LIGNE (R-732, la même : ACCOR entre au CAC 40 le 18-03-2024). La population est gardée
    en mémoire par couple (départ, jours de la grappe). Deux grappes réelles (cours de donnees/cours_maitre.csv) se
    partagent les mêmes départs : A achète AIR LIQUIDE seule (jours (0,)), B achète AIR LIQUIDE puis ACCOR la séance
    suivante (jours (0, 1)). Départs possibles : signaux du 14-03 et du 15-03-2024 seulement. Au départ du 14-03, la
    population de A vaut [AIR LIQUIDE] (ACCOR n'est pas permise : achat le 15-03, avant son entrée) et celle de B
    [AIR LIQUIDE, ACCOR] (ACCOR permise au signal du 15-03, achat le 18-03) ; au 15-03, celle de A vaut [ACCOR]
    (AIR LIQUIDE n'y est pas permise, règle fictive) : aucune population de A ne peut se confondre avec celle de B. Toutes les populations réellement piochées
    (`random.Random.sample`, observé) sont relevées par taille de grappe : A ne doit JAMAIS piocher dans une population
    qui contient ACCOR au 14-03, B jamais dans une population sans ACCOR ; et B doit être placée (aucune grappe non
    placée). Rougit si la clé de la mémoire se réduit au départ seul (sabotage v, IN-2 / MP-1 de Cowork, 17-12-2026) :
    la grappe tirée la seconde reçoit la population de la première.
  E1-COMPOSITION (minutes ; avec --seule=E1C) — la TAILLE du test au seuil 0,05 dans le monde à composition, formes en
    jetons illimités jusqu'à k = 15 : la part rejetée doit tomber dans [BORNE_BASSE ; BORNE_HAUTE], les bornes d'E1
    (tests/EPREUVES_DU_MOTIF_DECALE_Dim_13-12-2026.py), sans aucun INCONNU.
LES CINQ SABOTAGES se jouent par remplacement de texte sur une COPIE de programmes/ (jamais sur le dépôt), chacun
relance l'épreuve qu'il vise et doit la faire rougir (code de sortie non nul, ligne ROUGE nommée).

① RÔLE — Prouver la réparation A1/A2 et que chaque propriété réparée est tenue par une épreuve qui rougit sans elle.
② CONTEXTE D'APPEL — à la main ; la nuit (sans option : les épreuves rapides et les sabotages) ; E1-COMPOSITION à part.
③ ENTRÉE — `<racine>` du dépôt · `--seule=EC-PLACEMENT|EC-ATTEIGNABLE|EC-SILENCE|EC-MEMOIRE|E1C` · `--sans-sabotage` ·
  `--tranche <k> 5` (E1C sur la forme FORMES[k] ; prévu pour une famille « MotifPermis » de
  tests/LANCEMENT_DES_EPREUVES.json, NON INSCRITE le 17-12-2026 : la table est pleine, 98 épreuves longues au plus,
  `FABRIQUER_LE_CIRCUIT_PUBLIC.EPREUVES_AU_PLUS`) ·
  `--longue` (E1C : 1 000 stratégies au lieu de 300, 999 tirages au lieu de 199) · `--cas=<forme>` (E1C, une forme).
④ CONDITIONS D'ENTRÉE — numpy ; donnees/cours_maitre.csv et donnees/sources_indice/PASSAGES_DANS_LE_CAC40.csv.
⑤ SORTIE — UNE valeur : le code de sortie, 0 tout vert, 1 un rouge, 2 usage ou contrôle qui n'a pas pu tourner (R-734).
  [rend: 1]
⑥ TRAITEMENT — les épreuves dans l'ordre, chacune suivie de ses sabotages.
⑦ UNITÉ — Parts (fractions) ; euros pour 100 000 €.
⑧ POURQUOI — Superviseur R-759 du 17-12-2026, A3 ; R-731 (épreuves avec sabotages) ; R-732 (une vraie ligne) ;
  R-734 (un contrôle qui n'a pas pu tourner rend un code non nul).
⑨ CE QUI CLOCHE — ① Monde gaussien, composition FICTIVE (35 valeurs fixes, 38 qui entrent et sortent par blocs) : seules
  EC-ATTEIGNABLE et EC-MEMOIRE portent une vraie ligne. ② E1-COMPOSITION à 300 stratégies : écart-type ≈ 0,013 autour de 0,05.
⑩ EFFET — Écrit sur la sortie standard ; crée et supprime des copies temporaires de programmes/.
⑪ TERMINAISON — Bornée ; aucun réseau ; les sous-processus des sabotages sont bornés à 600 s.
  [sort: non]
"""
import csv
import os
import shutil
import subprocess
import sys
import tempfile
import types as _types

VALEURS = 73            # séries de l'univers (comme IND-001-RETEST, environ 73)
FIXES = 35              # toujours dans l'indice
T = 1336                # séances (celles du monde d'E1)
H = 10                  # horizon des achats fictifs, en séances
FRAIS = 0.0045          # fraction, monde FICTIF (pas un tarif) — celle du monde d'E1
FORMES = ("meme_jour_5", "meme_jour_15", "grappe_indep_5", "grappe_indep_15", "grappe_meme_5")
ACHATS = 45             # achats par stratégie (multiple de 5 et de 15)


def monde(rng):
    """Fabrique un monde : types de marché, log-cours de 73 valeurs, composition de l'indice par séance.

    ① RÔLE — Le monde d'E1-COMPOSITION et d'EC-PLACEMENT. ② CONTEXTE D'APPEL — `une_strategie`.
    ③ ENTRÉE — `rng` : numpy Generator. ④ CONDITIONS D'ENTRÉE — numpy.
    ⑤ SORTIE — TROIS valeurs : types (0/1 par séance), log-cours cumulés (T+1 × 73), dedans (T+1 × 73 booléens).
      [rend: 3]
    ⑥ TRAITEMENT — types et cours comme `BANC_DES_TRICHEURS.monde_en_grappes` (calme → agité 1 %, agité → calme 4 %) ;
      35 valeurs toujours dedans ; 38 qui alternent des blocs dedans (moyenne 60 séances) et dehors (moyenne 400) :
      environ 35 + 38 × 60 ÷ 460 ≈ 40 dedans par séance, une entrée ou sortie toutes les 6 séances en moyenne.
    ⑦ UNITÉ — Séances. ⑧ POURQUOI — Le monde du superviseur : « environ 40 permises sur 73, entrées et sorties au
      milieu des grappes ». ⑨ CE QUI CLOCHE — composition fictive. ⑩ EFFET — avance `rng`.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    import numpy as np
    reg = np.zeros(T, int)
    r = 0
    for t in range(T):
        if r == 0 and rng.random() < 0.01:
            r = 1
        elif r == 1 and rng.random() < 0.04:
            r = 0
        reg[t] = r
    mm = np.where(reg == 0, rng.normal(0.0003, 0.008, T), rng.normal(-0.0009, 0.020, T))
    ret = mm[:, None] + rng.normal(0, 0.012, (T, VALEURS))
    cum = np.vstack([np.zeros(VALEURS), np.cumsum(np.log1p(ret), axis=0)])
    dedans = np.zeros((T + 1, VALEURS), bool)
    dedans[:, :FIXES] = True
    for s in range(FIXES, VALEURS):
        t, etat = 0, rng.random() < 60 / 460
        while t <= T:
            long_ = int(rng.geometric(1 / (60 if etat else 400)))
            dedans[t:t + long_, s] = etat
            t += long_
            etat = not etat
    return reg, cum, dedans


def une_strategie(forme, rng, talent_nul=True):
    """Fabrique UNE stratégie sans talent dans un monde neuf, et tout ce qu'il faut pour la juger.

    ① RÔLE — Les achats réels d'une forme. ② CONTEXTE D'APPEL — EC-PLACEMENT, E1-COMPOSITION.
    ③ ENTRÉE — `forme` (FORMES) · `rng`. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — CINQ valeurs : ops, cours, entree, admis, découpage. [rend: 5]
    ⑥ TRAITEMENT — meme_jour_m : 45 ÷ m jours, m valeurs DEDANS le jour d'achat ; grappe_indep_L : 45 ÷ L grappes de
      L jours consécutifs, une valeur dedans neuve chaque jour (k = L étiquettes) ; grappe_meme_L : la même valeur,
      dedans les L jours d'achat. Achat à j = signal + 1, sortie à j + H.
    ⑦ UNITÉ — Séances ; euros. ⑧ POURQUOI — Les formes en jetons illimités jusqu'à k = 15 (superviseur, A3).
    ⑨ CE QUI CLOCHE — les jours de départ des grappes sont tirés séparés de L + H séances (comme E1).
    ⑩ EFFET — avance `rng`. ⑪ TERMINAISON — au plus 10 000 tours, puis ValueError. [sort: non]
    """
    import numpy as np
    reg, cum, dedans = monde(rng)
    dates = ["D%05d" % i for i in range(T + 1)]
    noms = ["V%02d" % s for s in range(VALEURS)]
    cours = {v: [{"date": dates[i]} for i in range(T + 1)] for v in noms}

    def entree(v, j):
        """Achat fictif à j, sortie à j + H. ①-⑪ : voir `une_strategie` ; None au-delà du monde. [rend: 1] [sort: non]"""
        if j + H > T:
            return None
        s = int(v[1:])
        g = float(np.expm1(cum[j + H, s] - cum[j, s]) - FRAIS)
        return {"net": 100000 * g, "date_sortie": dates[j + H], "motif": "HORIZON"}

    def admis(v, j):
        """La règle d'achat : la valeur est dans l'indice le jour de l'ACHAT j (comme `achat_admis`). [rend: 1] [sort: non]"""
        return bool(dedans[j, int(v[1:])])
    if forme.startswith("meme_jour"):
        m, L = int(forme.split("_")[2]), 1
    else:
        m, L = 1, int(forme.split("_")[2])
    n_g = ACHATS // (m * L)
    for _ in range(10000):
        deb = np.sort(rng.choice(np.arange(1, T - L - H - 2), n_g, replace=False))
        if n_g == 1 or np.all(np.diff(deb) > L + H):
            break
    else:
        raise ValueError("pas de grappes séparées (%s)" % forme)
    achats = []
    for d in deb:
        d = int(d)
        if forme.startswith("grappe_meme"):
            ok = [s for s in range(VALEURS) if all(dedans[d + i + 1, s] for i in range(L))]
            s0 = ok[rng.integers(len(ok))]
            achats += [(d + i, s0) for i in range(L)]
            continue
        pris = []
        for i in range(L):
            for _k in range(m):
                ok = [s for s in range(VALEURS) if dedans[d + i + 1, s] and s not in pris]
                s = ok[rng.integers(len(ok))]
                pris.append(s)
                achats.append((d + i, s))
    ops = []
    for d, s in achats:
        o = entree(noms[s], d + 1)
        o.update({"date_signal": dates[d], "valeur": noms[s]})
        ops.append(o)
    dec = _types.SimpleNamespace(jour_meme=True, nom="fictif",
                                 types={dates[i]: ("CALME" if reg[i] == 0 else "AGITE") for i in range(T)})
    return ops, cours, entree, admis, dec


def principal(argv):
    """Joue les épreuves ; rend le code de sortie.

    ① RÔLE — Point d'entrée. ② CONTEXTE D'APPEL — `__main__`. ③ ENTRÉE — `argv` (③ de l'en-tête).
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1]
    ⑥ TRAITEMENT — lire la ligne de commande ; importer les modules de <racine>/programmes ; jouer.
    ⑦ UNITÉ — —. ⑧ POURQUOI — l'en-tête. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — sortie standard.
    ⑪ TERMINAISON — Bornée. [sort: non]
    """
    argv = list(argv)
    if "--tranche" in argv:
        # « --tranche k 5 » = E1C sur la forme FORMES[k] (famille « MotifPermis » prévue, non inscrite : table pleine)
        i = argv.index("--tranche")
        try:
            k, n = int(argv[i + 1]), int(argv[i + 2])
        except (IndexError, ValueError):
            print("usage : --tranche <k> <n>")
            return 2
        if n != len(FORMES) or not 0 <= k < n:
            print("--tranche : n doit valoir %d (une forme par tranche) ; reçu %d %d" % (len(FORMES), k, n))
            return 2
        del argv[i:i + 3]
        argv += ["--seule=E1C", "--cas=" + FORMES[k]]
    pos = [a for a in argv if not a.startswith("--")]
    opts = [a for a in argv if a.startswith("--")]
    if len(pos) != 1 or any(o not in ("--sans-sabotage", "--longue") and not o.startswith(("--seule=", "--cas="))
                            for o in opts):
        print("usage : <racine> [--seule=EC-PLACEMENT|EC-ATTEIGNABLE|EC-SILENCE|EC-MEMOIRE|E1C] [--sans-sabotage] [--longue] "
              "[--cas=<forme>]")
        return 2
    racine = os.path.abspath(pos[0])
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import numpy as np
    import MODULE_JUGEMENT as J
    import MODULE_CONTROLE_2_DU_HASARD as C2
    import CONTRATS_DES_FICHIERS as CT
    seule = next((o.split("=", 1)[1] for o in opts if o.startswith("--seule=")), None)
    un_cas = next((o.split("=", 1)[1] for o in opts if o.startswith("--cas=")), None)
    saboter = "--sans-sabotage" not in opts and seule is None
    case = CT.CASE_SANS_ACTIONS_PERMISES
    rouges = []

    def dire(ok, texte):
        print(("VERT  " if ok else "ROUGE ") + texte, flush=True)
        if not ok:
            rouges.append(texte)

    def a_jouer(e):
        return seule == e if seule else e != "E1C"

    def juger(ops, cours, entree, admis, dec, n_tirages, graine):
        r = J.etalon_hasard(ops, cours, list(cours), None, None, None, None, mode="meme_type", n_tirages=n_tirages,
                            graine=graine, entree=entree, admis=admis, decoupage=dec)
        return r, C2.mesurer_le_hasard(ops, r)

    # ───────────── EC-PLACEMENT
    if a_jouer("EC-PLACEMENT"):
        print("== EC-PLACEMENT — 73 séries, environ 40 dans l'indice : aucune grappe non placée", flush=True)
        for i, forme in enumerate(FORMES):
            rng = np.random.default_rng(20261217 + i)
            ops, cours, entree, admis, dec = une_strategie(forme, rng)
            r, m = juger(ops, cours, entree, admis, dec, 19, 9)
            k_max = max(len({o["valeur"] for o in ops if o["date_signal"] == d}) for d in {o["date_signal"] for o in ops})
            dire(r.get(case) == 0 and r.get("operations_sans_achat_termine") == 0 and m["valeur"] is not None,
                 "EC-PLACEMENT %-15s %s=%s sans_achat_termine=%s p=%s (k max par jour %d)" % (
                     forme, case, r.get(case), r.get("operations_sans_achat_termine"), m["valeur"], k_max))
    # ───────────── EC-ATTEIGNABLE (vraie ligne, R-732)
    if a_jouer("EC-ATTEIGNABLE"):
        print("== EC-ATTEIGNABLE — vraie ligne : ACCOR rentre dans le CAC 40 le 18-03-2024", flush=True)
        entree_accor = None
        with open(os.path.join(racine, "donnees", "sources_indice", "PASSAGES_DANS_LE_CAC40.csv"), encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row["libelle_bnains"] == "ACCOR" and row["premiere_seance"] == "2024-03-18":
                    entree_accor = row
        if entree_accor is None:
            print("ROUGE EC-ATTEIGNABLE : la vraie ligne ACCOR 2024-03-18 est absente du fichier des passages")
            return 2
        print("      ligne lue : %s" % ",".join(entree_accor[c] for c in ("libelle_bnains", "premiere_seance",
                                                                         "derniere_seance")))
        cours = {"AIR LIQUIDE": [], "ACCOR": []}
        with open(os.path.join(racine, "donnees", "cours_maitre.csv"), encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row["valeur"] in cours and "2024-03-01" <= row["date"] <= "2024-04-30":
                    cours[row["valeur"]].append({"date": row["date"]})
        cal = sorted({s["date"] for v in cours for s in cours[v]})
        # achats permis : AIR LIQUIDE toujours (dans l'indice depuis 2000) ; ACCOR à partir du 18-03-2024 (vraie ligne)
        permis = {}
        for v, s in cours.items():
            for j in range(1, len(s)):
                if v == "AIR LIQUIDE" or s[j]["date"] >= entree_accor["premiere_seance"]:
                    permis[(v, s[j - 1]["date"])] = j
        # la grappe réelle : signal AIR LIQUIDE le 13-03 (achat le 14-03), signal ACCOR le 15-03 (achat le 18-03)
        p0 = cal.index("2024-03-13")
        jours = (0, cal.index("2024-03-15") - p0)
        u = J.actions_permises_au_depart(list(cours), permis, cal, p0, jours)
        dire(("ACCOR", "2024-03-15") in permis and ("ACCOR", "2024-03-13") not in permis
             and u == ["AIR LIQUIDE", "ACCOR"],
             "EC-ATTEIGNABLE : population au vrai départ = %s (attendu AIR LIQUIDE et ACCOR : ACCOR, entré le "
             "18-03-2024 au milieu de la grappe, reste valide pour son étiquette)" % (u,))
    # ───────────── EC-SILENCE
    if a_jouer("EC-SILENCE"):
        print("== EC-SILENCE — trop peu de valeurs permises : compteur non nul, contrôle 2 INCONNU", flush=True)
        n_val, n_j = 20, 2000
        dates = ["D%05d" % i for i in range(n_j + 1)]
        noms = ["V%02d" % s for s in range(n_val)]
        cours = {v: [{"date": d} for d in dates] for v in noms}

        def admis(v, j):
            """Le jour d'achat 101 : les 20 permises ; ailleurs les 5 premières seulement. [rend: 1] [sort: non]"""
            return j == 101 or int(v[1:]) < 5

        def entree(v, j):
            """Achat fictif, gain nul + petit écart par valeur. [rend: 1] [sort: non]"""
            if j + H > n_j:
                return None
            return {"net": 10.0 * (int(v[1:]) - 7), "date_sortie": dates[j + H], "motif": "HORIZON"}
        ops = []
        for s in range(15):
            o = entree(noms[s], 101)
            o.update({"date_signal": dates[100], "valeur": noms[s]})
            ops.append(o)
        dec = _types.SimpleNamespace(jour_meme=True, nom="fictif", types={d: "CALME" for d in dates[:n_j]})
        r, m = juger(ops, cours, entree, admis, dec, 19, 9)
        dire((r.get(case) or 0) > 0 and m["valeur"] is None and "faute d'actions permises" in m["raison"]
             and m["cases"].get(case) == r.get(case),
             "EC-SILENCE : %s=%s, mesure=%s, raison=%r" % (case, r.get(case), m["valeur"], m["raison"][:90]))
    # ───────────── EC-MEMOIRE (vraie ligne, R-732 ; IN-2 / MP-1 de Cowork, 17-12-2026)
    if a_jouer("EC-MEMOIRE"):
        print("== EC-MEMOIRE — deux grappes au même départ, jours différents : chacune sa population", flush=True)
        debut = None
        with open(os.path.join(racine, "donnees", "sources_indice", "PASSAGES_DANS_LE_CAC40.csv"), encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row["libelle_bnains"] == "ACCOR" and row["premiere_seance"] == "2024-03-18":
                    debut = row["premiere_seance"]
        if debut is None:
            print("ROUGE EC-MEMOIRE : la vraie ligne ACCOR 2024-03-18 est absente du fichier des passages")
            return 2
        cours = {"AIR LIQUIDE": [], "ACCOR": []}
        with open(os.path.join(racine, "donnees", "cours_maitre.csv"), encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row["valeur"] in cours and "2024-02-01" <= row["date"] <= "2024-04-30":
                    cours[row["valeur"]].append({"date": row["date"]})
        for v in cours:
            cours[v].sort(key=lambda s: s["date"])
        if [s["date"] for s in cours["ACCOR"]] != [s["date"] for s in cours["AIR LIQUIDE"]]:
            print("ROUGE EC-MEMOIRE : calendriers ACCOR et AIR LIQUIDE différents sur la fenêtre")
            return 2
        cal = [s["date"] for s in cours["ACCOR"]]
        rg = {d: i for i, d in enumerate(cal)}

        def entree(v, j):
            """Achat à la séance j, sortie 3 séances plus tard ; net fictif. [rend: 1] [sort: non]"""
            if j + 3 >= len(cal):
                return None
            return {"net": 100.0, "date_sortie": cal[j + 3], "motif": "HORIZON"}
        # achats permis (la règle d'achat, fictive hors ACCOR) : signaux du 14-03 et du 15-03 seulement (les deux
        # départs) ; AIR LIQUIDE au 14-03 seulement ; ACCOR seulement quand la séance d'achat est dans l'indice (vraie
        # ligne : à partir du 18-03-2024, donc au signal du 15-03). Ainsi les quatre populations diffèrent :
        # A au 14-03 [AIR LIQUIDE] · A au 15-03 [ACCOR] · B au 14-03 [AIR LIQUIDE, ACCOR] · B au 15-03 [ACCOR] (< k)
        par_date = {}
        for d in ("2024-03-14", "2024-03-15"):
            for v in ("AIR LIQUIDE", "ACCOR"):
                j = rg[d] + 1
                if (v == "AIR LIQUIDE" and d == "2024-03-14") or (v == "ACCOR" and cal[j] >= debut):
                    par_date.setdefault(d, []).append((v, j))
        ops = []
        for v, d in (("AIR LIQUIDE", "2024-02-05"),                                 # grappe A, jours (0,)
                     ("AIR LIQUIDE", "2024-04-02"), ("ACCOR", "2024-04-03")):      # grappe B, jours (0, 1)
            o = entree(v, rg[d] + 1)
            o.update({"date_signal": d, "valeur": v})
            ops.append(o)
        types_du_jour = {d: "CALME" for d in cal}
        par_type = {"CALME": [a for d in sorted(par_date) for a in par_date[d]]}
        vues = {}

        class Relevant(J.random.Random):
            """Le générateur du tirage, qui relève chaque population piochée par taille. [rend: 1] [sort: non]"""
            def sample(self, population, k, **kw):
                vues.setdefault(k, set()).add(tuple(population))
                return super().sample(population, k, **kw)
        vrai_random = J.random
        J.random = _types.SimpleNamespace(Random=Relevant)
        try:
            r = J._tirer_le_motif_decale(ops, cours, list(cours), par_date, par_type, types_du_jour, entree, 49, 9)
        finally:
            J.random = vrai_random
        a_14, a_15, b_14 = ("AIR LIQUIDE",), ("ACCOR",), ("AIR LIQUIDE", "ACCOR")
        pop_a, pop_b = vues.get(1, set()), vues.get(2, set())
        dire(r["grappes"] == 2 and r["sans_actions_permises"] == 0 and a_14 in pop_a and pop_a <= {a_14, a_15}
             and pop_b == {b_14},
             "EC-MEMOIRE : grappes=%s sans_actions_permises=%s populations piochées A (k=1)=%s B (k=2)=%s "
             "(attendu : A dans {[AIR LIQUIDE], [ACCOR]} dont [AIR LIQUIDE] ; B seulement [AIR LIQUIDE, ACCOR])" % (
                 r["grappes"], r["sans_actions_permises"], sorted(pop_a), sorted(pop_b)))
    # ───────────── E1-COMPOSITION (long)
    if a_jouer("E1C"):
        sys.path.insert(0, os.path.join(racine, "tests"))
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "E1", os.path.join(racine, "tests", "EPREUVES_DU_MOTIF_DECALE_Dim_13-12-2026.py"))
        E1 = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(E1)
        N, B = (1000, 999) if "--longue" in opts else (300, 199)
        print("== E1-COMPOSITION — taille du test (%d stratégies sans talent par forme, %d tirages), bornes d'E1 "
              "[%.2f ; %.2f]" % (N, B, E1.BORNE_BASSE, E1.BORNE_HAUTE), flush=True)
        for i, forme in enumerate(FORMES):
            if un_cas and forme != un_cas:
                continue
            rng = np.random.default_rng(20261217 + 100 * i)
            rej, n, inconnus = 0, 0, {}
            for kk in range(N):
                ops, cours, entree, admis, dec = une_strategie(forme, rng)
                r, m = juger(ops, cours, entree, admis, dec, B, 1000 + kk)
                if m["valeur"] is None:
                    inconnus[m["raison"][:60]] = inconnus.get(m["raison"][:60], 0) + 1
                    continue
                n += 1
                rej += m["valeur"] < 0.05
            part = rej / n if n else None
            dire(part is not None and E1.BORNE_BASSE <= part <= E1.BORNE_HAUTE and not inconnus,
                 "E1C %-15s rejet@0,05=%s n=%d inconnus=%s" % (forme, "—" if part is None else "%.3f" % part, n,
                                                               inconnus))
    # ───────────── LES CINQ SABOTAGES (sur une copie)
    if saboter:
        print("== SABOTAGES — chacun doit faire rougir l'épreuve qu'il vise", flush=True)
        for nom, fichier, avant, apres, visee in SABOTAGES:
            code, rouges_s = _saboter_une_copie(racine, fichier, avant, apres, visee)
            dire(code == 1 and rouges_s, "SABOTAGE %s MORD sur %s : code %s, %s" % (
                nom, visee, code, (rouges_s or ["aucun rouge"])[0][:100]))
    return 1 if rouges else 0


SABOTAGES = [
    ("(i) retour à tout l'univers", "MODULE_JUGEMENT.py",
     'deja_u[cle_u] = actions_permises_au_depart(dispo, permis, cal, p, gr["jours"])',
     'deja_u[cle_u] = list(dispo)', "EC-PLACEMENT"),
    ("(ii) intersection sur toute la grappe", "MODULE_JUGEMENT.py",
     "return [v for v in dispo if any((v, d) in permis for d in dates)]",
     "return [v for v in dispo if all((v, d) in permis for d in dates)]", "EC-ATTEIGNABLE"),
    ("(iii) grappe retirée en silence", "MODULE_JUGEMENT.py",
     'sans_actions_permises += gr["n"]', "pass", "EC-SILENCE"),
    ("(iv) garde du contrôle 2 supprimée", "MODULE_CONTROLE_2_DU_HASARD.py",
     "if rendu.get(CT.CASE_SANS_ACTIONS_PERMISES):", "if False:", "EC-SILENCE"),
    ("(v) mémoire de la population par départ seul (IN-2)", "MODULE_JUGEMENT.py",
     'cle_u = (p, gr["jours"])', "cle_u = p", "EC-MEMOIRE"),
]


def _saboter_une_copie(racine, fichier, avant, apres, visee):
    """Copie programmes/, tests/ et donnees/ utiles, remplace UNE fois `avant` par `apres`, relance l'épreuve visée.

    ① RÔLE — Les sabotages. ② CONTEXTE D'APPEL — `principal`. ③ ENTRÉE — racine, fichier, textes, épreuve visée.
    ④ CONDITIONS D'ENTRÉE — `avant` figure UNE fois dans le fichier (sinon code 2 : le sabotage n'a pas pu se faire).
    ⑤ SORTIE — DEUX valeurs : le code de sortie du sous-processus et ses lignes ROUGE. [rend: 2]
    ⑥ TRAITEMENT — copie dans un dossier temporaire ; remplacement ; `--seule=<visée>` ; suppression de la copie.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731 ; le dépôt n'est jamais modifié. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — dossier temporaire créé puis supprimé. ⑪ TERMINAISON — sous-processus borné à 600 s. [sort: non]
    """
    tmp = tempfile.mkdtemp(prefix="sabot_motif_")
    try:
        shutil.copytree(os.path.join(racine, "programmes"), os.path.join(tmp, "programmes"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        os.makedirs(os.path.join(tmp, "donnees", "sources_indice"))
        for rel in (("donnees", "cours_maitre.csv"), ("donnees", "sources_indice", "PASSAGES_DANS_LE_CAC40.csv")):
            shutil.copy(os.path.join(racine, *rel), os.path.join(tmp, *rel))
        chemin = os.path.join(tmp, "programmes", fichier)
        with open(chemin, encoding="utf-8") as f:
            texte = f.read()
        if texte.count(avant) != 1:
            return 2, ["le texte à saboter figure %d fois dans %s" % (texte.count(avant), fichier)]
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(texte.replace(avant, apres))
        p = subprocess.run([sys.executable, os.path.abspath(__file__), tmp, "--seule=" + visee], capture_output=True,
                           text=True, timeout=600)
        return p.returncode, [ligne for ligne in p.stdout.splitlines() if ligne.startswith("ROUGE")]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
