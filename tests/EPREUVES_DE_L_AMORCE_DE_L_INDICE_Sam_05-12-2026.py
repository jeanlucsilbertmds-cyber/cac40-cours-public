"""EPREUVES_DE_L_AMORCE_DE_L_INDICE_Sam_05-12-2026.py — Sam 05-12-2026 (Paris) — épreuves de l'amorce du découpage (A-1346).

À QUOI ELLES SERVENT : programmes/DATER_LES_TYPES_DE_MARCHE.py date les époques de hausse et de baisse de l'indice
CAC 40 (méthode de Pagan et Sossounov, fenêtre de 8 mois). L'indice du dépôt commence le 2000-01-03 : le sommet de 2000
n'était pas reconnu et l'époque 1 (2000-01-03 au 2003-03-31, 824 séances) restait « non terminée », donc exclue du
contrôle « aucune époque perdante à coup sûr » du juge (A-1232). Décision de Jean-Luc du 05-12-2026 à 20h15 (A-1346,
moyen ① de la réserve R1 de l'expert) : dater sur un indice commencé en 1990 (l'AMORCE, relevé brut de Yahoo déposé
par Cowork), puis couper au 2000-01-03. Ces épreuves vérifient les cinq propriétés qui rendent ce changement sûr :
  A1 sans amorce, le découpage est celui d'avant (aucun lecteur existant ne voit de différence) ;
  A2 avec amorce, les séances rendues sont exactement celles de l'indice, et la volatilité, l'agitation, le seuil et
     les types sont identiques à ceux sans amorce (l'amorce ne sert qu'à dater les retournements) ;
  A3 avec amorce, plus aucune séance de 2000-2023 n'est « non terminée », l'époque 1 est la hausse terminée au
     2000-08-31, les époques sont numérotées à partir de 1 ;
  A4 une amorce changée (empreinte), en désaccord avec l'indice sur une séance commune, ou sans séance commune est
     REFUSÉE (ValueError) ;
  A5 `figer --amorce` inscrit l'amorce et son empreinte dans la fiche du figé, et la sensibilité date ses variantes
     AVEC l'amorce (la variante « fenêtre 21 séances », celle du réglage, change 0 séance).
COMMENT S'EN SERVIR : python3 -I tests/EPREUVES_DE_L_AMORCE_DE_L_INDICE_Sam_05-12-2026.py <racine> [--saboter]
  Sans option : les épreuves sur une COPIE de la racine (le figeage écrit). Code 0 si tout passe, 1 sinon.
  --saboter : chaque sabotage de SABOTAGES est posé dans une copie du programme ; chaque sabotage doit faire rougir au
  moins une épreuve. Code 0 si tous rougissent, 1 sinon. Un sabotage dont le texte n'est plus trouvé compte comme un
  échec (le jeu d'épreuves ne prouve plus rien sur lui).
DURÉE MESURÉE le 05-12-2026 sur la machine du Chat : quelques secondes ; la sortie ne porte aucune durée, pour qu'une
  relance rende le même texte.
Simulation uniquement — aucun ordre réel, jamais.
"""
import copy, hashlib, importlib.util, json, os, shutil, subprocess, sys, tempfile, time

PROG = os.path.join("programmes", "DATER_LES_TYPES_DE_MARCHE.py")
AMORCE = os.path.join("donnees", "sources_indice", "bruts_yahoo_05-12-2026", "FCHI_1990_2000.json")
EMPREINTE = "db738fb4ae576dee"
JUSQU_AU = "2023-12-29"   # dernière séance de la période des 20 ans jugée pour C5 (cas 1, A-1340)
A_COPIER = ("programmes", os.path.join("donnees", "sources_indice"), os.path.join("donnees", "CALENDRIER_EURONEXT.csv"),
            os.path.join("donnees", "REGLAGES_DES_TYPES_DE_MARCHE.csv"))

# (nom, texte exact du programme, texte saboté) — chaque sabotage retire ce qu'une épreuve doit garder
SABOTAGES = [
    ("S1 raccord non vérifié", "    if ecarts:\n        raise ValueError(", "    if False:\n        raise ValueError("),
    ("S2 empreinte non vérifiée", "    if not vraie.startswith(empreinte):", "    if False:"),
    ("S3 aucune séance commune admise", "    if not communes:\n        raise", "    if False:\n        raise"),
    ("S4 la volatilité voit l'amorce", 'vols = [None] * na + volatilites(prix, int(reglages["fenetre_de_volatilite"]))',
     'vols = volatilites(pa + prix, int(reglages["fenetre_de_volatilite"]))'),
    ("S5 l'amorce n'est pas coupée", "range(max(bornes[e] + 1, na), bornes[e + 1] + 1)",
     "range(bornes[e] + 1, bornes[e + 1] + 1)"),
    ("S6 époques non renumérotées", '"epoque": e - premiere_epoque + 1,', '"epoque": e + 1,'),
    ("S7 la sensibilité oublie l'amorce", "dict(surcharge, **(amorce or {}))", "dict(surcharge)"),
    ("S8 l'amorce n'est pas lue", 'da, pa = ([], []) if not reglages.get("amorce") else',
     'da, pa = ([], []) if True else'),
]


def charger(racine):
    """Charge le programme de découpage de `racine` sous un nom neuf (rend le module)."""
    sys.path.insert(0, os.path.join(racine, "programmes"))
    spec = importlib.util.spec_from_file_location("DATER_%d" % time.time_ns(), os.path.join(racine, PROG))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def copier(racine, dest):
    """Copie dans `dest` ce que lit le découpage (programmes, indice, calendrier, réglages)."""
    for rel in A_COPIER:
        src, dst = os.path.join(racine, rel), os.path.join(dest, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        (shutil.copytree if os.path.isdir(src) else shutil.copy2)(src, dst)


def amorce_modifiee(racine, dest, change):
    """Écrit dans `dest` une copie du JSON brut passée par `change` ; rend (chemin relatif, empreinte)."""
    with open(os.path.join(racine, AMORCE), encoding="utf-8") as f:
        j = json.load(f)
    change(j["chart"]["result"][0])
    rel = os.path.join("donnees", "sources_indice", "amorce_modifiee_%d.json" % time.time_ns())
    brut = json.dumps(j).encode("utf-8")
    with open(os.path.join(dest, rel), "wb") as f:
        f.write(brut)
    return rel, hashlib.sha256(brut).hexdigest()[:16]


def epreuves(racine):
    """Joue A1 à A5 sur une copie ; rend la liste des (nom, vrai/faux, détail)."""
    out = []
    def note(nom, ok, detail=""):
        out.append((nom, bool(ok), detail)); print(("  OK   " if ok else "  ÉCHEC ") + nom + ("" if ok else " — " + str(detail)))
    t = tempfile.mkdtemp(prefix="amorce_")
    try:
        copier(racine, t)
        m = charger(t)
        am = {"amorce": AMORCE, "empreinte_amorce": EMPREINTE}
        sans, csans = m.dater(t, jusqu_au=JUSQU_AU)
        avec, cavec = m.dater(t, am, jusqu_au=JUSQU_AU)
        # A1 — sans amorce : aucune séance d'amorce, la première époque est non terminée (l'état d'avant, mesuré le
        # 05-12-2026 : époque 1 BAISSE du 2000-01-03 au 2003-03-31, 824 séances)
        e1 = [l for l in sans if l["epoque"] == 1]
        note("A1 sans amorce : découpage d'avant", csans["seances_d_amorce"] == 0 and e1[0]["phase_terminee"] == 0
             and e1[-1]["date"] == "2003-03-31" and len(e1) == 824, (csans["seances_d_amorce"], len(e1), e1[-1]["date"]))
        # A2 — mêmes séances ; volatilité, agitation, type à sens égal et seuil identiques
        memes = [l["date"] for l in sans] == [l["date"] for l in avec]
        agit = all(a["volatilite"] == b["volatilite"] and a["agitation"] == b["agitation"] for a, b in zip(sans, avec))
        note("A2 l'amorce ne change que les sens", memes and agit and csans["seuil_d_agitation"] == cavec["seuil_d_agitation"]
             and cavec["seances_d_amorce"] > 0 and avec[0]["date"] == sans[0]["date"],
             (memes, agit, csans["seuil_d_agitation"], cavec["seuil_d_agitation"], cavec["seances_d_amorce"]))
        # A3 — 0 séance non terminée de 2000 à JUSQU_AU sauf la dernière époque ; époque 1 = hausse close au 2000-08-31
        derniere = avec[-1]["epoque"]
        nt = [l for l in avec if l["phase_terminee"] == 0 and l["epoque"] != derniere]
        a1 = [l for l in avec if l["epoque"] == 1]
        note("A3 époques datées depuis 1990", bool(a1) and not nt and avec[0]["epoque"] == 1
             and a1[0]["sens"] == "HAUSSE" and a1[-1]["date"] == "2000-08-31" and a1[0]["phase_terminee"] == 1,
             (len(nt), avec[0]["epoque"], len(a1), a1 and (a1[0]["sens"], a1[-1]["date"])))
        # A4 — trois amorces refusées
        def refuse(surch):
            try:
                m.dater(t, surch, jusqu_au=JUSQU_AU); return False
            except ValueError:
                return True
        def fausse_cloture(r):      # une clôture de janvier 2000 changée de 10 points
            k = len(r["timestamp"]) - 3; r["indicators"]["quote"][0]["close"][k] += 10
        def sans_commun(r):         # coupée au 1998 : aucune séance commune avec l'indice
            n = len(r["timestamp"]) - 600
            r["timestamp"] = r["timestamp"][:n]; r["indicators"]["quote"][0]["close"] = r["indicators"]["quote"][0]["close"][:n]
        rel1, e1_ = amorce_modifiee(t, t, fausse_cloture)
        rel2, e2_ = amorce_modifiee(t, t, sans_commun)
        r_emp = refuse({"amorce": AMORCE, "empreinte_amorce": "0" * 16})
        r_rac = refuse({"amorce": rel1, "empreinte_amorce": e1_})
        r_com = refuse({"amorce": rel2, "empreinte_amorce": e2_})
        note("A4 amorces fausses refusées", r_emp and r_rac and r_com, (r_emp, r_rac, r_com))
        # A5 — figer avec amorce, sur une période courte pour la durée : fiche et sensibilité
        chemin = os.path.join(t, "fige_essai.csv")
        fiche = m.figer(t, "2004-12-31", chemin, am)
        relu, _ = m.lire_le_fige(chemin, t)
        import csv
        with open(chemin + m.SUFFIXE_SENSIBILITE, encoding="utf-8") as f:
            sens = list(csv.DictReader(f))
        f21 = [l for l in sens if l["parametre"] == "fenetre_de_volatilite" and float(l["valeur"]) == 21]
        ok5 = (fiche["reglages"].get("amorce") == AMORCE and fiche["reglages"].get("empreinte_amorce") == EMPREINTE
               and relu[0]["epoque"] == "1" and relu[0]["phase_terminee"] == "1" and len(f21) == 1
               and f21[0]["sens_changes"] == "0" and f21[0]["types_changes"] == "0")
        note("A5 figer et sensibilité avec amorce", ok5,
             (fiche["reglages"].get("amorce"), relu[0]["epoque"], relu[0]["phase_terminee"], f21))
    except Exception as e:
        note("PLANTAGE", False, "%s : %s" % (type(e).__name__, e))
    finally:
        shutil.rmtree(t, ignore_errors=True)
    return out


def saboter(racine):
    """Pose chaque sabotage dans une copie et rejoue les épreuves dans un processus neuf ; rend le code de sortie."""
    rates = []
    for nom, avant, apres in SABOTAGES:
        t = tempfile.mkdtemp(prefix="sabot_amorce_")
        try:
            copier(racine, t)
            os.makedirs(os.path.join(t, "tests"), exist_ok=True)
            shutil.copy2(os.path.abspath(__file__), os.path.join(t, "tests", os.path.basename(__file__)))
            p = os.path.join(t, PROG)
            s = open(p, encoding="utf-8").read()
            if s.count(avant) != 1:
                print("  ÉCHEC %s : texte à saboter trouvé %d fois" % (nom, s.count(avant))); rates.append(nom); continue
            open(p, "w", encoding="utf-8").write(s.replace(avant, apres))
            r = subprocess.run([sys.executable, "-I", os.path.join(t, "tests", os.path.basename(__file__)), t],
                               capture_output=True, text=True, timeout=3600)
            rouges = [l.strip() for l in r.stdout.splitlines() if l.strip().startswith("ÉCHEC")]
            if r.returncode != 0 and rouges:
                print("  ROUGIT %s → %s" % (nom, rouges[0][:110]))
            else:
                print("  RESTE VERT %s (code %d)" % (nom, r.returncode)); rates.append(nom)
        finally:
            shutil.rmtree(t, ignore_errors=True)
    print("SABOTAGES : %d sur %d rougissent" % (len(SABOTAGES) - len(rates), len(SABOTAGES)))
    return 1 if rates else 0


def main(argv):
    """Point d'entrée : épreuves, ou sabotages avec --saboter ; rend le code de sortie."""
    if len(argv) < 2:
        print(__doc__.split("\n")[0]); return 2
    racine = os.path.abspath(argv[1])
    if "--saboter" in argv:
        code = saboter(racine)
    else:
        res = epreuves(racine)
        n_ok = sum(ok for _, ok, _ in res)
        print("ÉPREUVES DE L'AMORCE : %d sur %d passent" % (n_ok, len(res)))
        code = 0 if res and n_ok == len(res) else 1
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
