#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_TRANSPORT_DE_LA_MOULINETTE_Ven_27-11-2026.py — Ven 27-11-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Éprouve le TRANSPORT de la moulinette (lot TRANSPORT du plan R505, A-965) : les familles de tranches
de la table des épreuves longues (programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py), leur lecture par le joueur
(tests/outils/jouer_une_epreuve_longue.py) et par l'envoi (programmes/ENVOYER_LES_EPREUVES_SUR_GITHUB.py), et le
centre (programmes/TRANSPORTER_LA_MOULINETTE.py recevoir) de bout en bout : trois machines jouent trois tranches par le
VRAI DECOUPER et le VRAI enchaîneur sur des copies FABRIQUÉES (tests/EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py,
`fabriquer` ; machines et centre de tests/EPREUVES_DE_DECOUPER_LA_MOULINETTE_Ven_27-11-2026.py, importés, R-708 :
fiche factice, cours fabriqués de 2024, doublure de JOUER) ; leurs sorties sont posées sur des branches
epreuves-longues/<passage>/<code> d'un dépôt git LOCAL, comme le circuit les pose au dépôt privé ; le centre les
rapatrie par le VRAI rapatrieur et les reçoit par le VRAI `rassembler`. Aucun cours réel, aucune date d'avant 2024.
Puis des SABOTAGES : chacun doit faire tomber au moins un cas.

USAGE
    python3 -B tests/EPREUVES_DU_TRANSPORT_DE_LA_MOULINETTE_Ven_27-11-2026.py <source> [--sans-sabotages] [--seulement=S1,S2]

① RÔLE — Prouver : une famille se déplie en ses tranches, hors de « toutes » ; une famille mal formée est refusée ; le
  joueur et l'envoi connaissent les tranches et pas la famille ; le centre reçoit les tranches de code 0, écarte une
  tranche TOMBÉE, dit « À REJOUER » avec la ligne d'envoi, termine à 0 avec un second passage, refuse un bloc d'une
  autre chaîne, refuse une copie avec .git et des passages illisibles. Depuis le 19-12-2026 (lot B, A-1559) : G4 la
  famille générique (« tranche-generique ») reçue avec le n de STRATEGIE_A_JOUER.json et non la capacité de la table ;
  G5 seules les tranches finies sur LA pointe envoyée sont comptées ; G6 l'attente bornée finit en ÉCHEC, jamais en vert.
  Depuis le 20-12-2026 (B2, puis N1 et N2 du superviseur R-759) : G5c, G5d et G6d, un envoi n'attend que des passages
  NOUVEAUX — absents de l'ensemble `deja` relevé avant l'envoi, sans rien supposer de l'ordre des numéros. Depuis le
  20-12-2026 au soir (A-1583) : G7 les résultats présents avec leur code de sortie, G8 les passages vivants par un
  faux gh (LIVRER_GH) et leur attente bornée, un relevé raté remontant aussitôt. A-1584 : G9 la largeur des paquets
  lue dans le fabricant, leur borne de taille, leur répartition sur plusieurs branches.
② CONTEXTE D'APPEL — À la main, ou sur GitHub (épreuve longue « TransportMoul »).
③ ENTRÉE — `<source>` : racine d'une copie du dépôt ; `--sans-sabotages` : les cas seulement ; `--seulement=<noms>` :
  les seuls sabotages nommés (séparés par des virgules ; un nom inconnu → 2), pour ménager la mémoire partagée.
④ CONDITIONS D'ENTRÉE — git installé ; les programmes nommés existent dans la source.
⑤ SORTIE — UNE valeur : 0 tout tient · 1 un cas tombe ou un sabotage ne mord pas · 2 l'épreuve n'a pas pu tourner.
⑥ TRAITEMENT — ① cas T1 à T5, puis G4 à G6 (`cas_generiques`), sur la source · ② chaque sabotage : une source faite de liens, le fichier saboté
  réécrit, cas rejoués, au moins un doit tomber · ③ ménage.
⑦ UNITÉ — —
⑧ POURQUOI — R-731, R-732 : T1 lit la VRAIE table (famille MoulEssai) ; T5 joue le vrai DECOUPER.
⑨ CE QUI CLOCHE — Le circuit de GitHub lui-même (relais, matrice, dépôt sur les branches) n'est pas rejoué ici : il
  l'est par le passage réel de la famille MoulEssai (preuve du lot TRANSPORT). La chaîne d'essai (tranche-essai) joue
  la vraie moulinette (environ 60 s) : elle n'est pas rejouée ici, elle l'est sur GitHub.
⑩ EFFET — Écrit sous un dossier de travail, effacé.
⑪ TERMINAISON — Chaque lancement est borné (120 s ; git 60 s). [sort: oui]
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
FAB = "programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py"
JOUEUR = "tests/outils/jouer_une_epreuve_longue.py"
RAPATRIEUR = "tests/outils/rapatrier_les_epreuves_longues.py"
TRANSPORT = "programmes/TRANSPORTER_LA_MOULINETTE.py"
ENVOI = "programmes/ENVOYER_LES_EPREUVES_SUR_GITHUB.py"
W2F = "tests/EPREUVES_DE_DECOUPER_LA_MOULINETTE_Ven_27-11-2026.py"
LANCEUR = "tests/EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py"
FAM = "Fx"


def charger(chemin, nom):
    """Charge un fichier Python comme module ; rend le module.

    ① RÔLE — Lire les programmes éprouvés par leur chemin. ② CONTEXTE D'APPEL — Les cas. ③ ENTRÉE — `chemin`, `nom`.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe. ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT — importlib.
    ⑦ UNITÉ — — ⑧ POURQUOI — Le fichier de la source (ou de la source sabotée), jamais un module d'ailleurs.
    ⑨ CE QUI CLOCHE — Le code de tête s'exécute. ⑩ EFFET — Exécute le fichier. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def git(d, *args):
    """Lance git dans `d` ; rend le code. Borné à 60 s.

    ① RÔLE — Fabriquer le dépôt local des sorties. ② CONTEXTE D'APPEL — `deposer`, `racine_git`. ③ ENTRÉE — `d`, les
    arguments. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — subprocess, identité
    fixe, sans signature. ⑦ UNITÉ — — ⑧ POURQUOI — Le rapatrieur lit des branches git. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit dans `d`. ⑪ TERMINAISON — Borné. [sort: non]
    """
    return subprocess.run(["git", "-c", "user.name=epreuve", "-c", "user.email=e@x", "-c", "commit.gpgsign=false"]
                          + list(args), cwd=d, capture_output=True, timeout=60).returncode


def table_avec(source, dest, famille):
    """Écrit dans `dest` la table de la source où les épreuves longues sont remplacées par la seule `famille` (code FAM).

    ① RÔLE — Une table de copie qui porte une famille de l'épreuve. ② CONTEXTE D'APPEL — `les_cas`. ③ ENTRÉE — `source`,
    `dest` (racines), `famille` (dict). ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — JSON lu,
    entrée ajoutée, écrit. ⑦ UNITÉ — — ⑧ POURQUOI — La vraie table, plus une famille de la chaîne factice. ⑨ CE QUI
    CLOCHE — — ⑩ EFFET — Écrit un fichier. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    t = json.load(open(os.path.join(source, "tests/LANCEMENT_DES_EPREUVES.json"), encoding="utf-8"))
    t["epreuves_longues"] = {FAM: famille}   # seule : un refus ne peut venir que d'elle (pas du compte de la table)
    os.makedirs(os.path.join(dest, "tests"), exist_ok=True)
    with open(os.path.join(dest, "tests/LANCEMENT_DES_EPREUVES.json"), "w", encoding="utf-8") as fh:
        json.dump(t, fh, ensure_ascii=False)


def deposer(nu, passage, code, sortie, cs, demande, pointe="a" * 40):
    """Pose une sortie de tranche sur la branche epreuves-longues/<passage>/<code> du dépôt nu `nu`.

    ① RÔLE — Imiter le dépôt du circuit (pas « deposer » du gabarit EPREUVES). ② CONTEXTE D'APPEL — `les_cas`.
    ③ ENTRÉE — `nu` : dépôt nu ; `passage`, `code` ; `sortie` : texte de SORTIE.txt ; `cs` : code de sortie ;
    `demande` : la liste des codes du passage ; `pointe` : la pointe jouée écrite dans RESULTAT.json, comme le
    circuit (lot I1FIX3, N-T1). ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT —
    un dépôt jetable, les trois fichiers sous rapports/epreuves_longues/<passage>/<code>/, poussé. ⑦ UNITÉ — —
    ⑧ POURQUOI — Les noms sont ceux que le rapatrieur lit. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit au dépôt nu.
    ⑪ TERMINAISON — Borné. [sort: non]
    """
    d = tempfile.mkdtemp(prefix="dep_")
    git(d, "init", "-q")
    rel = os.path.join(d, "rapports/epreuves_longues", passage, code)
    os.makedirs(rel)
    open(os.path.join(rel, "SORTIE.txt"), "w", encoding="utf-8").write(sortie)
    json.dump({"code_de_sortie": cs, "chemin": "programmes/DECOUPER_LA_MOULINETTE.py", "arguments": [],
               "pointe_jouee": pointe},
              open(os.path.join(rel, "RESULTAT.json"), "w", encoding="utf-8"))
    json.dump([{"code": c} for c in demande], open(os.path.join(rel, "DEMANDE.json"), "w", encoding="utf-8"))
    git(d, "add", "-A")
    git(d, "commit", "-qm", "sortie")
    git(d, "push", "-q", nu, "HEAD:refs/heads/epreuves-longues/%s/%s" % (passage, code))
    shutil.rmtree(d, ignore_errors=True)


def recevoir(source, prive, copie, passages, nu):
    """Lance TRANSPORTER recevoir ; rend (code, sortie). Borné à 120 s.

    ① RÔLE — Le centre, lancé comme à la main. ② CONTEXTE D'APPEL — `les_cas`. ③ ENTRÉE — `source` (programmes
    éprouvés), `prive` (racine git), `copie`, `passages`, `nu`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs.
    [rend: 2] ⑥ TRAITEMENT — subprocess, PRIVE posé. ⑦ UNITÉ — — ⑧ POURQUOI — Son `main` est éprouvé. ⑨ CE QUI CLOCHE —
    — ⑩ EFFET — Celui du centre. ⑪ TERMINAISON — Borné. [sort: non]
    """
    p = subprocess.run([sys.executable, "-B", os.path.join(source, TRANSPORT), "recevoir", copie, FAM] + passages
                       + ["--depuis=" + nu, "--branche=travail-x"], capture_output=True, text=True, timeout=120,
                       env=dict(os.environ, PRIVE=prive))
    return p.returncode, p.stdout + p.stderr


def les_cas(source, travail):
    """Joue T1 à T5 sur la source ; rend [(nom, vrai si tenu, détail)].

    ① RÔLE — Les propriétés du sens en tête. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `source`, `travail`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE liste. [rend: 1] ⑥ TRAITEMENT — Voir chaque cas. ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — En-tête ⑨. ⑩ EFFET — Écrit sous `travail`. ⑪ TERMINAISON — Borné. [sort: non]
    """
    os.makedirs(travail, exist_ok=True)
    r = []
    F = charger(os.path.join(source, FAB), "FAB_T")
    # T1 — la VRAIE table : MoulEssai se déplie en 3, hors de « toutes », et le relais connaît ses tranches
    tr = F.tranches_du_circuit(source)
    simples = [c for c, _, _ in F.epreuves_du_circuit(source)]
    ok = ([t[0] for t in tr if t[3] == "MoulEssai"] == ["MoulEssaiT0", "MoulEssaiT1", "MoulEssaiT2"]
          and [t[2] for t in tr if t[0] == "MoulEssaiT1"] == [["tranche-essai", "{copie}", "1", "3"]]
          and not any(c.startswith("MoulEssai") for c in simples) and "MoulEssaiT2" in F.RELAIS)
    r.append(("T1 famille réelle dépliée, hors de toutes, connue du relais", ok, "%d tranches" % len(tr)))
    # T2 — familles mal formées refusées
    base = {"chemin": "programmes/DECOUPER_LA_MOULINETTE.py", "pourquoi": "épreuve"}
    mauvaises = {"tranches=1": dict(base, arguments=["t", "{copie}", "{k}", "{n}"], tranches=1),
                 "tranches booléen": dict(base, arguments=["t", "{copie}", "{k}", "{n}"], tranches=True),
                 "{n} absent": dict(base, arguments=["t", "{copie}", "{k}"], tranches=3),
                 "{k} sans famille": dict(base, arguments=["t", "{copie}", "{k}"])}
    refus = []
    for nom, e in mauvaises.items():
        d = os.path.join(travail, "t2_" + str(len(refus)))
        table_avec(source, d, e)
        try:
            F.tranches_du_circuit(d)
            refus.append("%s ACCEPTÉE" % nom)
        except ValueError:
            pass
    d = os.path.join(travail, "t2_collision")
    table_avec(source, d, dict(base, arguments=["t", "{copie}", "{k}", "{n}"], tranches=3))
    t = json.load(open(os.path.join(d, "tests/LANCEMENT_DES_EPREUVES.json"), encoding="utf-8"))
    t["epreuves_longues"]["fxt1"] = dict(base, arguments=["{copie}"])
    json.dump(t, open(os.path.join(d, "tests/LANCEMENT_DES_EPREUVES.json"), "w", encoding="utf-8"))
    try:
        F.tranches_du_circuit(d)
        refus.append("collision ACCEPTÉE")
    except ValueError:
        pass
    r.append(("T2 familles mal formées refusées", not refus, " · ".join(refus) or "5 refus"))
    # T3 — le joueur : tranches connues, famille inconnue, « toutes » = les simples
    J = charger(os.path.join(source, JOUEUR), "JOUEUR_T")
    try:
        m = [x["code"] for x in J.lire_la_liste(source, "MoulEssaiT0,MoulEssaiT2")]
        toutes = len(J.lire_la_liste(source, "toutes"))
        try:
            J.lire_la_liste(source, "MoulEssai")
            fam = "ACCEPTÉE"
        except ValueError:
            fam = "refusée"
        ok = m == ["MoulEssaiT0", "MoulEssaiT2"] and toutes == len(simples) and fam == "refusée"
        r.append(("T3 joueur", ok, "%s · toutes %d · famille %s" % (m, toutes, fam)))
    except Exception as e:   # noqa: BLE001
        r.append(("T3 joueur", False, "%s : %s" % (type(e).__name__, e)))
    # T4 — l'envoi : codes de tranche connus, famille et tranche hors découpage inconnues
    try:
        ENV = charger(os.path.join(source, ENVOI), "ENVOI_T")
        inc = ENV.codes_inconnus(source, ["MoulEssaiT1", "MoulEssaiT3", "MoulEssai", "ChronoEssai"])
        r.append(("T4 envoi", inc == ["MoulEssaiT3", "MoulEssai"], "inconnus %s" % inc))
    except Exception as e:   # noqa: BLE001
        r.append(("T4 envoi", False, "%s : %s" % (type(e).__name__, e)))
    # T5 — le centre de bout en bout
    W = charger(os.path.join(source, W2F), "W2F_T")
    W.L = charger(os.path.join(source, LANCEUR), "LANCEUR_T")
    pd = os.path.join(source, "programmes")
    W.L.SOURCE_DES_PROGRAMMES = pd
    fam = dict(base, arguments=["tranche", "{copie}", W.L.SID, W.L.ESSAI, "{k}", "{n}"], tranches=3)

    def centre(nom):
        c = W.centre(pd, travail, nom)
        os.makedirs(os.path.join(c, "programmes"), exist_ok=True)
        for f in ("FABRIQUER_LE_CIRCUIT_PUBLIC.py", "FORME_D_UN_JETON.py"):
            shutil.copyfile(os.path.join(source, "programmes", f), os.path.join(c, "programmes", f))
        table_avec(source, c, fam)
        return c
    prive = os.path.join(travail, "prive")
    os.makedirs(os.path.join(prive, "tests/outils"))
    os.makedirs(os.path.join(prive, "programmes"))
    for f in (RAPATRIEUR, FAB, "programmes/FORME_D_UN_JETON.py"):
        shutil.copyfile(os.path.join(source, f), os.path.join(prive, f))
    table_avec(source, prive, fam)
    git(prive, "init", "-q")
    nu = os.path.join(travail, "nu.git")
    git(travail, "init", "-q", "--bare", nu)
    codes = ["FxT0", "FxT1", "FxT2"]
    sorties = {}
    for k in range(3):
        code, chemin = W.machine(pd, travail, "m%d" % k, k)
        sorties[k] = open(chemin, encoding="utf-8").read() if code == 0 else ""
    deposer(nu, "101", "FxT0", sorties[0], 0, codes[:3])
    deposer(nu, "101", "FxT1", sorties[1], 124, codes[:3])          # TOMBÉE : bloc présent, code 124
    deposer(nu, "101", "FxT2", sorties[2], 0, codes[:3])
    deposer(nu, "102", "FxT1", sorties[1], 0, ["FxT1"])
    c1 = centre("c1")
    code, out = recevoir(source, prive, c1, ["101"], nu)
    r.append(("T5a une tombée → À REJOUER 1, code 3", code == 3 and "TOMBÉE : FxT1" in out and "À REJOUER : 1 " in out
              and "envoyer travail-x Fx 1" in out, "code %d" % code))
    code, out = recevoir(source, prive, c1, ["102"], nu)
    r.append(("T5b reprise par un second passage → code 0", code == 0 and "TOUTES LES TRANCHES" in out, "code %d" % code))
    c2 = centre("c2")
    code, out = recevoir(source, prive, c2, ["101", "102"], nu)
    r.append(("T5c deux passages d'un coup → code 0", code == 0, "code %d" % code))
    autre = os.path.join(travail, "m0.txt")   # la sortie VRAIE de la tranche 0, dont un témoin est changé
    # une autre chaîne : témoin des réglages changé dans le bloc
    W.changer_un_bloc(autre, autre + ".x", lambda b: b["temoins"].__setitem__("0-variables-validees", "0" * 64))
    deposer(nu, "103", "FxT0", open(autre + ".x", encoding="utf-8").read(), 0, ["FxT0"])
    c3 = centre("c3")
    code, out = recevoir(source, prive, c3, ["103"], nu)
    r.append(("T5d bloc d'une autre chaîne refusé, rien écrit", code == 1 and "autre chaîne" in out
              and not os.path.exists(os.path.join(c3, W.L.CH, "e2", "tranche_0.csv")), "code %d" % code))
    code, out = recevoir(source, prive, c3, ["999"], nu)
    r.append(("T5e passage illisible → 2", code == 2, "code %d" % code))
    # T5g — N-T1 (Cowork ; lot I1FIX3) : la tranche 1 rejouée par une AUTRE pointe que les tranches 0 et 2 du passage
    # 101 : le centre refuse d'assembler (code 2), rien n'est rassemblé
    deposer(nu, "104", "FxT1", sorties[1], 0, ["FxT1"], pointe="b" * 40)
    c4 = centre("c4")
    code, out = recevoir(source, prive, c4, ["101", "104"], nu)
    r.append(("T5g tranches de deux pointes refusées (N-T1) → 2", code == 2 and "pointes différentes" in out,
              "code %d" % code))
    os.makedirs(os.path.join(c3, ".git"))
    code, out = recevoir(source, prive, c3, ["101"], nu)
    r.append(("T5f copie avec .git → 2", code == 2, "code %d" % code))
    r += cas_generiques(source, travail, W, prive, nu, sorties)
    return r


# LES BOUCHONS (lot B du 19-12-2026, A-1559) : `lire_la_strategie_a_jouer` et `chaine_de_la_commande(arguments,
# racine=None)` sont écrits par un AUTRE lot, en parallèle, dans programmes/DECOUPER_LA_MOULINETTE.py. Tant que la
# source ne les porte pas, les cas G4 les posent dans une source faite de liens (jamais dans la source), avec le
# contrat annoncé : un dict {"strategie", "essai", "tranches", "cours_du_maitre"} lu dans
# donnees/combinatoires/STRATEGIE_A_JOUER.json, ValueError sinon. Dès que la source les porte, les vrais servent.
ANCRE_DU_BOUCHON = "def chaine_de_la_commande(arguments):"
BOUCHON = '''def lire_la_strategie_a_jouer(racine):
    """BOUCHON des épreuves du transport (lot B, 19-12-2026) : le contrat du lot A, rien de plus. [rend: 1]"""
    import json as _json
    try:
        with open(os.path.join(racine, "donnees", "combinatoires", "STRATEGIE_A_JOUER.json"), encoding="utf-8") as fh:
            f = _json.load(fh)
    except (OSError, ValueError) as e:
        raise ValueError("STRATEGIE_A_JOUER.json illisible : %s" % e)
    if not isinstance(f, dict) or set(f) != {"strategie", "essai", "tranches", "cours_du_maitre"}:
        raise ValueError("STRATEGIE_A_JOUER.json : champs %r" % sorted(f) if isinstance(f, dict) else "pas un dict")
    return f


def chaine_de_la_commande(arguments, racine=None):
    """BOUCHON des épreuves du transport (lot B, 19-12-2026) : la forme générique, puis l'ancienne. [rend: 2]"""
    a = list(arguments)
    if len(a) == 4 and a[0] == "tranche-generique":
        f = lire_la_strategie_a_jouer(racine)
        return f["strategie"], f["essai"]
    return _chaine_de_la_commande_d_avant(a)


def _chaine_de_la_commande_d_avant(arguments):'''


def source_generique(source, dest):
    """Rend une source où DECOUPER porte la commande générique : la source si elle la porte, sinon une source bouchonnée.

    ① RÔLE — Éprouver TRANSPORTER sur la forme générique avant que l'autre lot soit fusionné.
    ② CONTEXTE D'APPEL — `cas_generiques`.
    ③ ENTRÉE — `source` (racine éprouvée) ; `dest` : le dossier de la source bouchonnée.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la racine à employer ; « vrais » ou « bouchons ».
    [rend: 2]
    ⑥ TRAITEMENT — « def lire_la_strategie_a_jouer » dans DECOUPER → la source ; sinon `source_sabotee` avec
      ANCRE_DU_BOUCHON remplacée par BOUCHON (l'ancienne fonction renommée, appelée par le bouchon).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le mandat du lot B : bouchons dans la copie de travail de l'épreuve, jamais dans la source.
    ⑨ CE QUI CLOCHE — Le bouchon n'éprouve pas le vrai lecteur du lot A : seul le contrat annoncé est imité.
    ⑩ EFFET — Écrit sous `dest`.
    ⑪ TERMINAISON — Rend la main, ou lève RuntimeError (ancre absente).
    [sort: non]
    """
    fichier = "programmes/DECOUPER_LA_MOULINETTE.py"
    if "def lire_la_strategie_a_jouer(" in open(os.path.join(source, fichier), encoding="utf-8").read():
        return source, "vrais"
    if source_sabotee(source, dest, fichier, ANCRE_DU_BOUCHON, BOUCHON) is None:
        raise RuntimeError("ancre du bouchon absente de DECOUPER : %s" % ANCRE_DU_BOUCHON)
    return dest, "bouchons"


class HorlogeSimulee:
    """Une horloge qui n'attend pas : time() rend le temps simulé, sleep(s) l'avance de s.

    ① RÔLE — Éprouver `attendre` sans attendre. ② CONTEXTE D'APPEL — G6. ③ ENTRÉE — `crochet` : None ou une fonction
    appelée avec le numéro du sommeil ; `au_plus` : le nombre de sommeils permis. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — — ⑥ TRAITEMENT — Voir `sleep`. ⑦ UNITÉ — Secondes simulées. ⑧ POURQUOI — Le sabotage « boucle sans
    borne » doit faire FINIR l'épreuve : au-delà de `au_plus` sommeils, l'horloge lève. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — — ⑪ TERMINAISON — —
    """

    def __init__(self, crochet=None, au_plus=50):
        """Range l'état. ① RÔLE — Construire. ② CONTEXTE D'APPEL — G6. ③ ENTRÉE — `crochet`, `au_plus`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — Trois attributs. ⑦ UNITÉ — Secondes.
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        self.t, self.sommeils, self.crochet, self.au_plus = 1000.0, 0, crochet, au_plus

    def time(self):
        """Rend le temps simulé. ① RÔLE — L'horloge. ② CONTEXTE D'APPEL — `attendre`. ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — —. ⑦ UNITÉ — Secondes.
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        return self.t

    def sleep(self, s):
        """Avance de `s` ; lève RuntimeError au-delà de `au_plus` sommeils.

        ① RÔLE — Le sommeil simulé. ② CONTEXTE D'APPEL — `attendre`. ③ ENTRÉE — `s` secondes. ④ CONDITIONS D'ENTRÉE —
        — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — compte, borne, crochet, avance. ⑦ UNITÉ — Secondes.
        ⑧ POURQUOI — Classe. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Le crochet. ⑪ TERMINAISON — Rend la main ou lève.
        [sort: non]
        """
        self.sommeils += 1
        if self.sommeils > self.au_plus:
            raise RuntimeError("horloge épuisée : %d sommeils — l'attente ne se borne pas" % self.sommeils)
        if self.crochet is not None:
            self.crochet(self.sommeils)
        self.t += s


def cas_generiques(source, travail, W, prive, nu, sorties):
    """Joue G4, G5 et G6 (lot B du 19-12-2026, A-1559) ; rend [(nom, vrai si tenu, détail)].

    ① RÔLE — Éprouver la commande générique au centre (G4), le relevé des tranches finies sur LA pointe (G5) et
      l'attente bornée (G6).
    ② CONTEXTE D'APPEL — `les_cas`, après T5.
    ③ ENTRÉE — `source` ; `travail` ; `W` : l'épreuve de DECOUPER chargée par `les_cas` ; `prive` : la racine git du
      centre ; `nu` : le dépôt nu des sorties de T5 ; `sorties` : {k : texte de la sortie VRAIE de la tranche k/3}.
    ④ CONDITIONS D'ENTRÉE — T5 a tourné (machines jouées, `prive` et `nu` faits).
    ⑤ SORTIE — UNE liste.
    [rend: 1]
    ⑥ TRAITEMENT — G4 : une famille générique Fx de CAPACITÉ 4 dans la table du centre, STRATEGIE_A_JOUER.json à 3
      tranches (la chaîne factice SID/ESSAI de l'épreuve), les trois vraies sorties k/3 posées au passage 201 →
      `recevoir` doit rendre 0 ; 5 tranches au fichier (au-delà de la capacité) → 2 ; fichier absent → 2.
      G5 : un dépôt nu NEUF, un clone ; FxT0 et FxT1 jouées sur la pointe P (passage 301), FxT2 sur une AUTRE pointe Q
      (302), FyT0 et FxT0x sur P (codes hors liste) → `passages_de_la_pointe` rend exactement (301, FxT0), (301, FxT1) ;
      puis FxT2 sur P (304) → trois.
      G6 : FxT3 jamais rendue → `attendre` (3 600 s, pas 300 s, horloge simulée) lève AttenteDepassee avec FxT3
      manquante après 12 sommeils ; FxT3 posée au 2e sommeil → rend ["301", "304", "305"] ; origin injoignable →
      AttenteDepassee qui nomme le relevé raté.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731 ; conception du 19-12-2026, §4.3 G4-G6.
    ⑨ CE QUI CLOCHE — G4 reçoit les sorties de « tranche SID ESSAI k 3 » : la machine qui joue « tranche-generique »
      (lot A) n'est pas jouée ici ; un bloc qu'elle écrirait autrement n'est pas éprouvé.
    ⑩ EFFET — Écrit sous `travail`.
    ⑪ TERMINAISON — Borné (subprocess 120 s ; git 60 s ; G6 par l'horloge simulée).
    [sort: non]
    """
    r = []
    base = {"chemin": "programmes/DECOUPER_LA_MOULINETTE.py", "pourquoi": "épreuve"}
    # G4 — recevoir prend n du fichier, pas la capacité de la table
    src_g, sorte = source_generique(source, os.path.join(travail, "src_generique"))
    pd_g = os.path.join(src_g, "programmes")
    gen = dict(base, arguments=["tranche-generique", "{copie}", "{k}", "{n}"], tranches=4)
    for k in range(3):
        deposer(nu, "201", "FxT%d" % k, sorties[k], 0, ["FxT0", "FxT1", "FxT2"])

    def centre_g(nom, fichier):
        c = W.centre(pd_g, travail, nom)
        os.makedirs(os.path.join(c, "programmes"), exist_ok=True)
        for f in ("FABRIQUER_LE_CIRCUIT_PUBLIC.py", "FORME_D_UN_JETON.py"):
            shutil.copyfile(os.path.join(source, "programmes", f), os.path.join(c, "programmes", f))
        table_avec(source, c, gen)
        if fichier is not None:
            os.makedirs(os.path.join(c, "donnees", "combinatoires"), exist_ok=True)
            with open(os.path.join(c, "donnees", "combinatoires", "STRATEGIE_A_JOUER.json"), "w") as fh:
                json.dump(fichier, fh)
        return c
    a_jouer = {"strategie": W.L.SID, "essai": W.L.ESSAI, "tranches": 3, "cours_du_maitre": False}
    code, out = recevoir(src_g, prive, centre_g("g4a", a_jouer), ["201"], nu)
    r.append(("G4a générique : n du fichier (3), pas de la table (4) → 0", code == 0 and "TOUTES LES TRANCHES" in out,
              "code %d (%s) %s" % (code, sorte, out.strip().splitlines()[-1][:120] if out.strip() else "")))
    code, out = recevoir(src_g, prive, centre_g("g4b", dict(a_jouer, tranches=5)), ["201"], nu)
    r.append(("G4b générique : 5 tranches au fichier > capacité 4 → 2", code == 2 and "capacité" in out,
              "code %d" % code))
    code, out = recevoir(src_g, prive, centre_g("g4c", None), ["201"], nu)
    r.append(("G4c générique : fichier absent → 2", code == 2, "code %d" % code))
    # G5 — le relevé des tranches finies : seules celles de LA pointe envoyée
    T = charger(os.path.join(source, TRANSPORT), "TRANSPORT_G")
    nu5 = os.path.join(travail, "nu5.git")
    git(travail, "init", "-q", "--bare", nu5)
    P, Q = "c" * 40, "d" * 40
    demande = ["FxT0", "FxT1", "FxT2", "FxT3"]
    deposer(nu5, "301", "FxT0", "s", 0, demande, pointe=P)
    deposer(nu5, "301", "FxT1", "s", 124, demande, pointe=P)     # tombée : finie quand même (recevoir la dit TOMBÉE)
    deposer(nu5, "302", "FxT2", "s", 0, demande, pointe=Q)       # une AUTRE pointe : jamais comptée
    deposer(nu5, "303", "FyT0", "s", 0, ["FyT0"], pointe=P)      # une autre famille
    deposer(nu5, "303", "FxT0x", "s", 0, ["FxT0x"], pointe=P)    # pris par le motif « FxT* », hors de la liste
    clone = os.path.join(travail, "clone5")
    git(travail, "clone", "-q", nu5, clone)
    try:
        vu = T.passages_de_la_pointe(clone, "Fx", demande, P)
        attendu = [("301", "FxT0"), ("301", "FxT1")]
        r.append(("G5a une tranche finie sur une autre pointe est ignorée", sorted(vu) == attendu, "rendu %s" % vu))
        deposer(nu5, "304", "FxT2", "s", 0, ["FxT2"], pointe=P)
        vu = T.passages_de_la_pointe(clone, "Fx", demande, P)
        r.append(("G5b la même tranche rejouée sur la pointe est comptée", sorted(vu) == attendu + [("304", "FxT2")],
                  "rendu %s" % vu))
        # G5c — N1 du superviseur R-759 du 20-12-2026 : `deja` écarte les passages présents avant l'envoi (301)
        vu = T.passages_de_la_pointe(clone, "Fx", demande, P, deja={"301"})
        r.append(("G5c deja={301} : 301 écarté, 304 compté", sorted(vu) == [("304", "FxT2")], "rendu %s" % vu))
        # G5d — N1 : aucun ordre supposé ; deja={304} écarte 304 SEUL et garde 301, pourtant de numéro plus petit
        vu = T.passages_de_la_pointe(clone, "Fx", demande, P, deja={"304"})
        r.append(("G5d deja={304} : 304 seul écarté, 301 (plus petit) gardé", sorted(vu) == attendu, "rendu %s" % vu))
    except Exception as e:   # noqa: BLE001
        r.append(("G5 relevé", False, "%s : %s" % (type(e).__name__, e)))
    # G6 — l'attente est bornée : délai dépassé → ÉCHEC, jamais un vert
    def g6(nom, cl, crochet, attendu):
        h = HorlogeSimulee(crochet)
        try:
            rendu = T.attendre(cl, "Fx", demande, P, 3600, 300, horloge=h)
            ok = attendu == ("rendu", rendu, h.sommeils)
            r.append((nom, ok, "rendu %s après %d sommeils" % (rendu, h.sommeils)))
        except T.AttenteDepassee as e:
            ok = attendu[0] == "échec" and e.manquent == attendu[1] and h.sommeils == attendu[2] and \
                str(e).startswith("ÉCHEC — attente dépassée") and (len(attendu) < 4 or attendu[3] in str(e))
            r.append((nom, ok, "%s ; %d sommeils" % (str(e)[:110], h.sommeils)))
        except Exception as e:   # noqa: BLE001 — l'horloge épuisée : l'attente ne s'est pas bornée
            r.append((nom, False, "%s : %s" % (type(e).__name__, e)))
    g6("G6a FxT3 jamais rendue → ÉCHEC attente dépassée (12 relevés)", clone, None, ("échec", ["FxT3"], 12))
    g6("G6b FxT3 rendue au 2e sommeil → les passages", clone,
       lambda i: i == 2 and deposer(nu5, "305", "FxT3", "s", 0, ["FxT3"], pointe=P), ("rendu", ["301", "304", "305"], 2))
    sourd = os.path.join(travail, "clone_sourd")
    git(travail, "clone", "-q", nu5, sourd)
    git(sourd, "remote", "set-url", "origin", os.path.join(travail, "absent.git"))
    g6("G6c origin injoignable → ÉCHEC qui nomme le relevé raté", sourd, None,
       ("échec", demande, 12, "dernier relevé raté"))
    # G6d — B2 du superviseur R-759 du 20-12-2026 : le RENVOI de FxT0, déjà finie au passage 301 sur la même pointe.
    # Avec deja = les passages présents avant le renvoi (301, 304, 305), l'attente ne rend que le passage NOUVEAU (306,
    # posé au 2e sommeil) ; sans le filtre, elle rendait aussitôt ["301"], sans dormir.
    h = HorlogeSimulee(lambda i: i == 2 and deposer(nu5, "306", "FxT0", "s", 0, ["FxT0"], pointe=P))
    try:
        rendu = T.attendre(clone, "Fx", ["FxT0"], P, 3600, 300, horloge=h, deja=["301", "304", "305"])
        r.append(("G6d renvoi : seul le passage nouveau est attendu (306 après 2 sommeils)",
                  rendu == ["306"] and h.sommeils == 2, "rendu %s après %d sommeils" % (rendu, h.sommeils)))
    except Exception as e:   # noqa: BLE001
        r.append(("G6d renvoi", False, "%s : %s" % (type(e).__name__, e)))
    r += cas_de_la_reprise(source, travail, T, clone, demande, P)
    r += cas_des_paquets(source, T)
    return r


def cas_des_paquets(source, T):
    """Joue G9 (A-1584, 20-12-2026) ; rend [(nom, vrai si tenu, détail)].

    ① RÔLE — Éprouver la largeur des paquets lue dans le fabricant, leur borne de taille, et leur répartition sur
      plusieurs branches au même commit, par le VRAI `envoyer`.
    ② CONTEXTE D'APPEL — `cas_generiques`, en dernier.
    ③ ENTRÉE — `source` (son fabricant) ; `T` : TRANSPORTER chargé de la source.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE liste.
    [rend: 1]
    ⑥ TRAITEMENT — G9a : T.PLACES_DE_LA_MOULINETTE égale PLACES_LONGUES du fabricant de la source (chargé à part) et
      vaut plus que les 8 d'avant. G9d (A-1619, 22-12-2026) : sans rien changer à T, 63 tranches (le cas réel de C-53)
      partent en UNE demande sur UNE branche, dans l'ordre. G9b, paquets ramenés à W codes le temps du cas : `envoyer` sur trois branches, 40 tranches → paquets de W, W et 40 − 2W (W la
      largeur lue), chacun sur sa branche, dans l'ordre, code 0 ; sur deux branches, le troisième paquet revient sur la
      première. G9c : une fabrique de demande qui refuse au-delà de 5 codes → paquets de 5 au plus, aucun refus. Pour
      G9b et G9c, `famille`, LIVRER.constantes_du_fabricant, LIVRER.git et ENV.envoyer_une_branche sont remplacés le
      temps du cas (le dernier RELÈVE l'entrée « branche|codes » au lieu de publier), puis remis.
    ⑦ UNITÉ — Codes.
    ⑧ POURQUOI — R-731 ; A-1584 : la moulinette n'utilisait que 8 machines.
    ⑨ CE QUI CLOCHE — La publication et le dépôt réels (ENVOYER) ne sont pas joués ici : ils le sont par les épreuves
      d'ENVOYER ; le relais et GitHub, par un passage réel.
    ⑩ EFFET — Remplace puis remet quatre attributs de modules chargés.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    r = []
    F = charger(os.path.join(source, FAB), "FAB_PAQUETS")
    W = T.PLACES_DE_LA_MOULINETTE
    r.append(("G9a largeur des paquets = PLACES_LONGUES du fabricant, lue et non écrite (A-1584)",
              W == F.PLACES_LONGUES and W > 8, "T %r, fabricant %r" % (W, F.PLACES_LONGUES)))
    codes = ["MoulGenT%d" % k for k in range(63)]
    taille = T.CODES_D_UN_PAQUET
    garde = (T.famille, T.LIVRER.constantes_du_fabricant, T.LIVRER.git, T.ENV.envoyer_une_branche)
    recus = []

    def faux_envoi(racine, item, k):
        """Relève l'entrée « branche|codes » au lieu de publier ; rend ce qu'ENV.envoyer_une_branche rendrait.
        ① RÔLE — Remplacer la publication (G9b, G9c). ② CONTEXTE D'APPEL — T.envoyer. ③ ENTRÉE — `racine`, `item`, `k`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — TROIS valeurs : branche, pointe factice, codes. [rend: 3]
        ⑥ TRAITEMENT — ajout à `recus`, découpe. ⑦ UNITÉ — — ⑧ POURQUOI — Le vrai envoi est éprouvé ailleurs.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Ajoute à `recus`. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        recus.append(item)
        b, _, cs = item.partition("|")
        return b, "f" * 40, cs.split(",")

    def jouer(branches, fabrique):
        """Lance le VRAI T.envoyer avec ses quatre voisins remplacés ; rend (code, entrées relevées).
        ① RÔLE — Un envoi sans réseau. ② CONTEXTE D'APPEL — G9b, G9c. ③ ENTRÉE — `branches` ; `fabrique` : la fabrique
        de demande (celle du fabricant, ou une plus étroite). ④ CONDITIONS D'ENTRÉE — Le `finally` de l'appelant remet
        les voisins. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — remplacements, T.envoyer(« toutes »).
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Remplace des attributs de modules.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        del recus[:]
        T.famille = lambda racine, nom: (len(codes), ["tranche-generique"], list(codes))
        T.LIVRER.constantes_du_fabricant = lambda racine: {"texte_de_demande": fabrique}
        T.LIVRER.git = lambda *a, **kw: subprocess.CompletedProcess(a, 0, "", "")
        T.ENV.envoyer_une_branche = faux_envoi
        return T.envoyer("/nulle/part", branches, "Fx", "toutes"), list(recus)
    try:
        code, vus = jouer(["b1"], F.texte_de_la_demande)
        r.append(("G9d 63 tranches → UNE demande, une préparation, une branche (A-1619)",
                  code == 0 and vus == ["b1|" + ",".join(codes)] and len(T.paquets(codes)) == 1,
                  "code %s, %d demande(s), %d paquet(s)" % (code, len(vus), len(T.paquets(codes)))))
        codes[:] = ["FxT%d" % k for k in range(40)]
        T.CODES_D_UN_PAQUET = W
        code, vus = jouer(["b1", "b2", "b3"], F.texte_de_la_demande)
        attendu = ["b1|" + ",".join(codes[:W]), "b2|" + ",".join(codes[W:2 * W]), "b3|" + ",".join(codes[2 * W:])]
        code2, vus2 = jouer(["b1", "b2"], F.texte_de_la_demande)
        attendu2 = [attendu[0], attendu[1], "b1|" + ",".join(codes[2 * W:])]
        r.append(("G9b 40 tranches sur 3 branches → un paquet par branche ; sur 2, le 3e revient sur la 1re (A-1584)",
                  code == 0 and vus == attendu and code2 == 0 and vus2 == attendu2,
                  "codes %s %s ; envois %s | %s" % (code, code2, [v[:24] for v in vus], [v[:24] for v in vus2])))

        def etroite(cs, pointe):
            """Fabrique de demande qui refuse au-delà de 5 codes, sinon celle du fabricant. ① RÔLE — G9c.
            ② CONTEXTE D'APPEL — `paquets` (par T._tient). ③ ENTRÉE — `cs`, `pointe`. ④ CONDITIONS D'ENTRÉE — —
            ⑤ SORTIE — UNE valeur : le texte. [rend: 1] ⑥ TRAITEMENT — compte, puis F.texte_de_la_demande.
            ⑦ UNITÉ — Codes. ⑧ POURQUOI — Une borne de taille qui morde à 18 codes. ⑨ CE QUI CLOCHE — —
            ⑩ EFFET — — ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]"""
            if len(cs) > 5:
                raise ValueError("demande trop longue (épreuve G9c)")
            return F.texte_de_la_demande(cs, pointe)
        code, vus = jouer(["b1"], etroite)
        tailles = [len(v.partition("|")[2].split(",")) for v in vus]
        r.append(("G9c une demande trop longue est coupée : paquets de 5 au plus, rien de refusé (A-1584)",
                  code == 0 and tailles == [5] * 8 and ",".join(v.partition("|")[2] for v in vus) == ",".join(codes),
                  "code %s, tailles %s" % (code, tailles)))
    except Exception as e:   # noqa: BLE001
        r.append(("G9 paquets", False, "%s : %s" % (type(e).__name__, e)))
    finally:
        T.famille, T.LIVRER.constantes_du_fabricant, T.LIVRER.git, T.ENV.envoyer_une_branche = garde
        T.CODES_D_UN_PAQUET = taille
    return r


FAUX_GH = r'''#!/usr/bin/env python3
import json, os, sys
chemin = os.environ["FAUX_GH_VIVANTS"]
d = json.load(open(chemin, encoding="utf-8"))
d["appels"].append(sys.argv[1:])
circuit = sys.argv[sys.argv.index("--workflow") + 1] if "--workflow" in sys.argv else "?"
liste = d["reponses"].get(circuit, ["ECHEC"])
d["n"][circuit] = d["n"].get(circuit, 0) + 1
reponse = liste[min(d["n"][circuit], len(liste)) - 1]
json.dump(d, open(chemin, "w", encoding="utf-8"))
if reponse == "ECHEC":
    sys.stderr.write("gh: authentification refusee (faux gh)\\n")
    sys.exit(4)
if reponse == "ILLISIBLE":
    print("pas du json")
    sys.exit(0)
print(json.dumps(reponse))
'''


def cas_de_la_reprise(source, travail, T, clone, demande, P):
    """Joue G7 et G8 (A-1583, 20-12-2026) ; rend [(nom, vrai si tenu, détail)].

    ① RÔLE — Éprouver les VRAIES fonctions dont la reprise du lanceur dépend : `resultats_de_la_pointe` (le code de
      sortie de chaque résultat présent), `passages_vivants` et `attendre_les_vivants` (gh, par un faux gh).
    ② CONTEXTE D'APPEL — `cas_generiques`, après G6 (le dépôt de G5 et G6 porte alors 301, 304, 305, 306 sur P).
    ③ ENTRÉE — `source` (son fabricant donne le nom du circuit) ; `travail` ; `T` : TRANSPORTER chargé ; `clone` : le
      clone de G5 ; `demande` : FxT0 à FxT3 ; `P` : la pointe de G5.
    ④ CONDITIONS D'ENTRÉE — G5 et G6 ont tourné.
    ⑤ SORTIE — UNE liste.
    [rend: 1]
    ⑥ TRAITEMENT — G7 : `resultats_de_la_pointe` rend exactement (301, FxT0, 0), (306, FxT0, 0), (301, FxT1, 124),
      (304, FxT2, 0), (305, FxT3, 0), et `passages_de_la_pointe` en est la projection. G8 : un faux gh (FAUX_GH, par
      LIVRER_GH, réponses écrites dans un fichier) — G8a passages completed / queued / in_progress → les deux vivants,
      et l'appel porte --repo, --workflow epreuves_longues.yml (lu dans le fabricant), --branch ; G8b gh en échec et
      G8c réponse illisible → ReleveImpossible ; G8d vivants deux fois puis aucun → `attendre_les_vivants` rend après
      2 sommeils ; G8e toujours vivant → AttenteDepassee après 12 sommeils (3 600 s, pas 300 s) ; G8f gh en échec →
      ReleveImpossible AUSSITÔT, 0 sommeil. Les variables LIVRER_GH, LIVRER_REPO_PUBLIC et FAUX_GH_VIVANTS sont
      posées pour ces cas puis remises comme avant.
    ⑦ UNITÉ — Secondes simulées (G8d, G8e).
    ⑧ POURQUOI — R-731 ; A-1583 : la reprise du 20-12-2026 a renvoyé 63 tranches toutes vertes sur la pointe.
    ⑨ CE QUI CLOCHE — Le vrai gh n'est pas joué : la forme de sa réponse (« databaseId », « status ») est celle que
      LIVRER.passages_occupes lit déjà.
    ⑩ EFFET — Écrit sous `travail` ; change puis rétablit trois variables d'environnement du processus.
    ⑪ TERMINAISON — Rend la main ; borné par l'horloge simulée.
    [sort: non]
    """
    r = []
    try:
        vu = sorted(T.resultats_de_la_pointe(clone, "Fx", demande, P))
        attendu = sorted([("301", "FxT0", 0), ("306", "FxT0", 0), ("301", "FxT1", 124), ("304", "FxT2", 0),
                          ("305", "FxT3", 0)])
        projection = sorted(T.passages_de_la_pointe(clone, "Fx", demande, P))
        r.append(("G7 les résultats présents sur la pointe, avec leur code de sortie (A-1583)",
                  vu == attendu and projection == [(p, c) for p, c, _ in attendu], "rendu %s ; projection %s"
                  % (vu, projection)))
    except Exception as e:   # noqa: BLE001
        r.append(("G7 résultats présents", False, "%s : %s" % (type(e).__name__, e)))
    gh = os.path.join(travail, "faux_gh_vivants.py")
    with open(gh, "w", encoding="utf-8") as fh:
        fh.write(FAUX_GH)
    os.chmod(gh, 0o755)
    reponses_f = os.path.join(travail, "faux_gh_vivants.json")
    avant = {k: os.environ.get(k) for k in ("LIVRER_GH", "LIVRER_REPO_PUBLIC", "FAUX_GH_VIVANTS")}
    os.environ.update(LIVRER_GH=gh, LIVRER_REPO_PUBLIC="faux/public", FAUX_GH_VIVANTS=reponses_f)
    b = "travail-jouer-X-E01-tranches"
    vivant = [{"databaseId": 7001, "status": "queued"}]

    def regler(reponses, relais=None):
        """Écrit les réponses que le faux gh rendra, appel après appel, et vide la liste des appels. ① RÔLE — Régler
        G8. ② CONTEXTE D'APPEL — Chaque cas G8. ③ ENTRÉE — `reponses` : les réponses au circuit des épreuves, une liste
        (liste de passages, « ECHEC » ou « ILLISIBLE ») dont la dernière se répète ; `relais` : la même chose pour le
        relais (D1 du superviseur R-759 du 20-12-2026), None = aucun relais vivant ; chaque circuit a son compte d'appels,
        reconnu par « --workflow » ; un circuit inconnu répond « ECHEC ». ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien]
        ⑥ TRAITEMENT — json.dump. ⑦ UNITÉ — — ⑧ POURQUOI — Un faux gh sans réseau. ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit le fichier des réponses. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        with open(reponses_f, "w", encoding="utf-8") as fh:
            json.dump({"appels": [], "n": {}, "reponses": {"epreuves_longues.yml": reponses,
                                                          "demande_de_serie.yml": relais or [[]]}}, fh)

    def appels():
        """Rend la liste des appels reçus par le faux gh. ① RÔLE — Lire la forme de l'appel (G8a). ② CONTEXTE D'APPEL —
        G8a. ③ ENTRÉE — — ④ CONDITIONS D'ENTRÉE — `regler` fait. ⑤ SORTIE — UNE valeur : la liste. [rend: 1]
        ⑥ TRAITEMENT — json.load. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        return json.load(open(reponses_f, encoding="utf-8"))["appels"]
    try:
        regler([[{"databaseId": 1, "status": "completed"}, {"databaseId": 2, "status": "queued"},
                 {"databaseId": 3, "status": "in_progress"}]])
        try:
            vu = T.passages_vivants(source, [b])
            a = [" ".join(x) for x in appels()]
            forme = all(any(all(y in x for y in ("--repo faux/public", "--workflow " + w, "--branch " + b, "run list"))
                            for x in a) for w in ("epreuves_longues.yml", "demande_de_serie.yml"))
            r.append(("G8a passages vivants : en file et en cours gardés, finis écartés, appel bien formé",
                      vu == [(b, 2, "queued"), (b, 3, "in_progress")] and forme, "rendu %s ; appel %s" % (vu, a)))
        except Exception as e:   # noqa: BLE001
            r.append(("G8a passages vivants", False, "%s : %s" % (type(e).__name__, e)))
        for nom, rep in (("G8b gh en échec → ReleveImpossible", "ECHEC"),
                         ("G8c réponse illisible → ReleveImpossible", "ILLISIBLE")):
            regler([rep])
            try:
                vu = T.passages_vivants(source, [b])
                r.append((nom, False, "rendu %s au lieu d'un relevé impossible" % (vu,)))
            except T.ReleveImpossible as e:
                r.append((nom, True, str(e)[:100]))
            except Exception as e:   # noqa: BLE001
                r.append((nom, False, "%s : %s" % (type(e).__name__, e)))
        for nom, rep, attendu in (("G8d vivants deux fois puis aucun → rend après 2 sommeils", [vivant, vivant, []],
                                   ("rendu", 2)),
                                  ("G8e toujours vivant → ÉCHEC attente dépassée (12 sommeils)", [vivant], ("échec", 12)),
                                  ("G8f gh en échec → relevé impossible AUSSITÔT (0 sommeil)", ["ECHEC"],
                                   ("impossible", 0))):
            regler(rep)
            h = HorlogeSimulee()
            try:
                rendu = T.attendre_les_vivants(source, [b], 3600, 300, horloge=h)
                vu = ("rendu", h.sommeils)
                ok = rendu is None and vu == attendu
            except T.AttenteDepassee as e:
                vu = ("échec", h.sommeils)
                ok = vu == attendu and str(e).startswith("ÉCHEC — attente dépassée") and e.manquent == ["7001"]
            except T.ReleveImpossible:
                vu = ("impossible", h.sommeils)
                ok = vu == attendu
            except Exception as e:   # noqa: BLE001 — l'horloge épuisée : l'attente ne s'est pas bornée
                vu, ok = ("%s : %s" % (type(e).__name__, e), h.sommeils), False
            r.append((nom, ok, "vu %s" % (vu,)))
        # G8g — D1 du superviseur R-759 du 20-12-2026 : une demande poussée dont le relais vit encore (en file dans
        # « demande-de-serie ») et dont le passage d'épreuves n'existe PAS encore : elle est vivante ; l'attente (donc
        # tout envoi du lanceur, qui ne vient qu'après elle) dure tant que le relais vit, et finit quand il a fini.
        relais = [{"databaseId": 8101, "status": "queued"}]
        regler([[]], relais=[relais, relais, []])
        h = HorlogeSimulee()
        try:
            vu = T.passages_vivants(source, [b])
            regler([[]], relais=[relais, relais, []])   # l'attente repart des mêmes réponses : 2 relevés vivants
            T.attendre_les_vivants(source, [b], 3600, 300, horloge=h)
            r.append(("G8g relais vivant sans passage d'épreuves → vivant ; l'attente dure tant qu'il vit (D1)",
                      vu == [(b, 8101, "queued")] and h.sommeils == 2, "rendu %s ; %d sommeils" % (vu, h.sommeils)))
        except Exception as e:   # noqa: BLE001
            r.append(("G8g relais vivant", False, "%s : %s" % (type(e).__name__, e)))
    finally:
        for k, v in avant.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    return r


# (nom, fichier, texte, remplacement) : chaque sabotage retire une propriété éprouvée
SABOTAGES = [
    ("S1_tombee_acceptee", TRANSPORT, "if cs == 0 and os.path", "if os.path"),
    ("S2_sans_ligne_de_reprise", TRANSPORT, "if code == 3:\n        print(\"POUR", "if False:\n        print(\"POUR"),
    ("S3_passage_illisible_tu", TRANSPORT, "    if not lus:\n", "    if False:\n"),
    ("S4_famille_comme_simple", FAB, "        if tranches is None:\n            rendu.append",
     "        if True:\n            rendu.append"),
    ("S5_n_non_exige", FAB, 'or arguments.count("{n}") != 1', 'or False'),
    ("S6_joueur_sans_tranches", JOUEUR, "    table = F.epreuves_jouables(racine)\n",
     "    table = {c: (ch, a) for c, ch, a in F.epreuves_du_circuit(racine)}\n"),
    ("S7_envoi_sans_tranches", ENVOI, 'if hasattr(F, "epreuves_jouables"):', 'if False:'),
    ("S8_chaine_inversee", "programmes/DECOUPER_LA_MOULINETTE.py", "return a[2], a[3]", "return a[3], a[2]"),
    ("S9_collision_permise", FAB, "            if t.lower() in vus:\n", "            if False:\n"),
    ("S10_pointes_melees_admises", TRANSPORT, "    if len(differentes) > 1 or any(", "    if False and any("),
    # lot B du 19-12-2026 (A-1559) : G4, G5, G6
    ("S11_n_de_la_table", TRANSPORT, "            n, codes = n_fichier, codes[:n_fichier]\n", "            pass\n"),
    ("S12_pointe_non_comparee", TRANSPORT, '            if meme_pointe(clone, resultat.get("pointe_jouee"), pointe):\n',
     "            if True:\n"),
    ("S13_attente_sans_borne", TRANSPORT,
     "        if ecoule >= delai_s:\n            raise AttenteDepassee(\"ÉCHEC — attente dépassée : %d s, %d tranche(s)",
     "        if False:\n            raise AttenteDepassee(\"ÉCHEC — attente dépassée : %d s, %d tranche(s)"),
    # B2, N1 du superviseur R-759 du 20-12-2026 : G5c, G6d
    ("S14_renvoi_rend_les_anciens", TRANSPORT, "                (not deja or morceaux[0] not in deja):",
     "                True:"),
    # N1 : le filtre redevient « numéro plus grand que le plus grand déjà vu » — G5d doit tomber
    ("S15_filtre_par_ordre", TRANSPORT, "                (not deja or morceaux[0] not in deja):",
     "                (not deja or int(morceaux[0]) > max(int(x) for x in deja)):"),
    # A-1583 (20-12-2026) : G7, G8
    ("S16_code_de_sortie_perdu", TRANSPORT, 'finies.append((str(passage), code, resultat.get("code_de_sortie")))',
     "finies.append((str(passage), code, 0))"),
    ("S17_vivants_sans_statut", TRANSPORT, ' for x in lus if x.get("status") != "completed"]', " for x in lus]"),
    # un gh en échec lu comme « rien ne vit » (le contrôle de forme seul l'attraperait encore sur une sortie vide :
    # le sabotage rend la liste vide, comme un relevé qui se tairait)
    ("S18_gh_en_echec_tu", TRANSPORT, '        if r.returncode != 0:\n            raise ReleveImpossible("gh run list',
     '        if r.returncode != 0:\n            return []\n            raise ReleveImpossible("gh run list'),
    # A-1584 (20-12-2026) : G9
    ("S20_largeur_ecrite", TRANSPORT, "PLACES_DE_LA_MOULINETTE = _FABRICANT_DES_PLACES.PLACES_LONGUES",
     "PLACES_DE_LA_MOULINETTE = 8"),
    # A-1619 (22-12-2026) : G9d — des paquets de la largeur du réservoir refont quatre demandes
    ("S24_paquets_de_la_largeur", TRANSPORT, "CODES_D_UN_PAQUET = _FABRICANT_DES_PLACES.TRANCHES_AU_PLUS",
     "CODES_D_UN_PAQUET = _FABRICANT_DES_PLACES.PLACES_LONGUES"),
    ("S21_une_seule_branche", TRANSPORT, "    return [(branches[i % len(branches)], p) for i, p in enumerate(paquets_)]",
     "    return [(branches[0], p) for i, p in enumerate(paquets_)]"),
    ("S22_taille_ignoree", TRANSPORT, "        envois = repartir(paquets(voulus, tient=lambda p: _tient(k_fab, p)), branches)",
     "        envois = repartir(paquets(voulus), branches)"),
    # D1 du superviseur R-759 du 20-12-2026 : le relais retiré du relevé des vivants
    ("S23_relais_ignore", TRANSPORT, '        circuits = (k_fab["relais"], k_fab["epreuves"])',
     '        circuits = (k_fab["epreuves"],)'),
    ("S19_vivants_sans_borne", TRANSPORT,
     "        if ecoule >= delai_s:\n            raise AttenteDepassee(\"ÉCHEC — attente dépassée : %d s, %d passage(s)",
     "        if False:\n            raise AttenteDepassee(\"ÉCHEC — attente dépassée : %d s, %d passage(s)"),
]


def source_sabotee(source, dest, fichier, avant, apres):
    """Fabrique une source faite de liens, où `fichier` est remplacé par son texte saboté ; rend `dest` ou None.

    ① RÔLE — Rejouer les cas sur un programme privé d'une propriété. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `source`,
    `dest`, `fichier` (relatif), `avant`, `apres`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : `dest`, ou None si
    l'ancre n'est pas trouvée exactement une fois. [rend: 1] ⑥ TRAITEMENT — liens pour chaque entrée de la racine,
    copies des fichiers de programmes/, tests/ et tests/outils/ (le joueur refuse un lien) ; le fichier saboté écrit. ⑦ UNITÉ — — ⑧ POURQUOI — La source n'est jamais
    modifiée. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit sous `dest`. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    texte = open(os.path.join(source, fichier), encoding="utf-8").read()
    if texte.count(avant) != 1:
        return None
    reels = {"", "programmes", "tests", "tests/outils"}
    for d in sorted(reels):
        os.makedirs(os.path.join(dest, d), exist_ok=True)
        for f in os.listdir(os.path.join(source, d)):
            rel = os.path.join(d, f) if d else f
            if rel in reels or rel == fichier:
                continue
            if d and os.path.isfile(os.path.join(source, rel)):   # le joueur refuse un programme lancé qui est un lien
                shutil.copyfile(os.path.join(source, rel), os.path.join(dest, rel))
            else:
                os.symlink(os.path.join(source, rel), os.path.join(dest, rel))
    with open(os.path.join(dest, fichier), "w", encoding="utf-8") as fh:
        fh.write(texte.replace(avant, apres))
    return dest


def main(argv):
    """La ligne de commande ; rend le code de sortie.

    ① RÔLE — En-tête. ② CONTEXTE D'APPEL — `__main__`. ③ ENTRÉE — `argv`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE
    valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — cas ; sabotages ; ménage. ⑦ UNITÉ — — ⑧ POURQUOI — R-731, R-734.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Dossier de travail effacé. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    pos = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    seulement = [o[len("--seulement="):].split(",") for o in opts if o.startswith("--seulement=")]
    opts = [o for o in opts if not o.startswith("--seulement=")]
    if len(pos) != 1 or set(opts) - {"--sans-sabotages"} or len(seulement) > 1:
        print("usage : %s <source> [--sans-sabotages] [--seulement=S1,S2]" % argv[0])
        return 2
    source = os.path.abspath(pos[0])
    if not all(os.path.isfile(os.path.join(source, f)) for f in (FAB, JOUEUR, RAPATRIEUR, TRANSPORT, ENVOI, W2F, LANCEUR)):
        print("❌ IMPOSSIBLE — un programme éprouvé manque dans %s" % source)
        return 2
    travail = tempfile.mkdtemp(prefix="transport_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    rouge = False
    try:
        try:
            cas = les_cas(source, os.path.join(travail, "vrai"))
        except Exception as e:   # noqa: BLE001
            print("❌ IMPOSSIBLE — les cas n'ont pas pu tourner : %s : %s" % (type(e).__name__, e))
            return 2
        for nom, ok, detail in cas:
            print("%s %s : %s" % ("✅" if ok else "❌", nom, detail))
            rouge |= not ok
        if "--sans-sabotages" in opts:
            return 1 if rouge else 0
        choisis = [x for x in SABOTAGES if not seulement or x[0] in seulement[0]]
        if seulement and len(choisis) != len(set(seulement[0])):
            print("❌ IMPOSSIBLE — sabotage(s) inconnu(s) : %s" % ", ".join(set(seulement[0]) - {x[0] for x in choisis}))
            return 2
        for nom, fichier, avant, apres in choisis:
            sab = source_sabotee(source, os.path.join(travail, "src_" + nom), fichier, avant, apres)
            if sab is None:
                print("❌ IMPOSSIBLE — ancre du sabotage %s absente ou multiple" % nom)
                return 2
            try:
                tombes = [c for c, ok, _ in les_cas(sab, os.path.join(travail, nom)) if not ok]
            except Exception as e:   # noqa: BLE001 — un sabotage qui fait planter l'épreuve la fait tomber
                tombes = ["plantage %s" % type(e).__name__]
            print("%s %s → %s" % ("✅" if tombes else "❌", nom,
                                  ("tombe(nt) : " + " · ".join(c.split()[0] for c in tombes)) if tombes
                                  else "AUCUN CAS NE TOMBE"))
            rouge |= not tombes
            shutil.rmtree(os.path.join(travail, nom), ignore_errors=True)
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
