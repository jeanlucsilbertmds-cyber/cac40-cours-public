#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DE L'EMPREINTE DU JUGE — la fermeture des imports (A-1257, Ven 04-12-2026, Paris). Simulation uniquement :
aucune fiche n'est jouée, aucun cours n'est lu, aucun ordre réel.

USAGE
    python3 -B tests/EPREUVES_EMPREINTE_DU_JUGE_Ven_04-12-2026.py <racine> [--saboter]

LE SENS EN TÊTE — Décision de Jean-Luc du 04-12-2026 à 20h20 (A-1257, « 1 » à « La photo couvre automatiquement tous
les programmes que le juge utilise ») : l'empreinte du juge inscrite dans une déclaration datée couvre TOUS les modules
du dépôt importés, directement ou non, par JUGE_DES_STRATEGIES, MODULE_JUGEMENT et JUGER_UNE_FICHE — relevés par une
propriété du code, jamais par une liste écrite. Ces épreuves disent si c'est vrai, et chacune doit pouvoir rougir.

① RÔLE — Éprouver `DECLARER_UNE_STRATEGIE.programmes_du_juge` et `empreintes_du_code` :
  E0 (réel) la fermeture du dépôt contient les trois racines et les trois modules relevés le 04-12 (MODULE_SHARPE_DEGONFLE,
     MODULE_SURAPPRENTISSAGE, MODULE_COURBE_DU_COMPTE), et contient la fermeture d'un marcheur indépendant (imports
     statiques seuls) ;
  E1 (a) un module importé par MODULE_JUGEMENT, modifié après coup, change l'empreinte ; un commentaire non ;
  E2 (b) un import ajouté dans le juge vers un module neuf le fait entrer dans l'empreinte, sans rien écrire ailleurs ;
  E3 (c) un import écrit DANS UNE FONCTION entre ; E3b un chargement dynamique écrit en clair entre ; E3c un chemin
     passé à `charger_module` entre ;
  E4 (d) un import qu'on ne sait pas résoudre lève ImportIntrouvable, nommé (fichier, ligne, module) — dans
     `programmes_du_juge` et dans `empreintes_du_code` ; E4b un chargement dynamique non résolu lève ; E4c une
     déclaration périmée de CHARGEMENTS_DYNAMIQUES_DU_JUGE lève ;
  E5 (réel) une déclaration ancienne (faite avec trois programmes, D1 d'IND-001-RETEST, 02-12-2026 à 19h45) est
     refusée à la lecture : NON_JUGEABLE, champ `empreinte_code_juge`, « le code a changé depuis la déclaration ».
  REPRISE DEMANDÉE PAR LE SUPERVISEUR R-759 du 04-12-2026 à 20h56 (« RUSTINE, À REPRENDRE », point ①), branche
  essai-empreinte2 :
  E6 (a) une déclaration par SITE : le cas MODULE_ESPION du superviseur, dans JUGE_DES_STRATEGIES::main et
     JUGER_UNE_FICHE::_kelly, n'est plus absorbé ; un chargement opaque ajouté dans la fonction déclarée
     `signal_de_la_fiche` lève ; un même appel écrit deux fois lève ;
  E7 (b) aucun nom de fichier écrit à la main : la règle même de `trouver` (la fonction du juge, appelée) ; homonymes
     à la racine et dans archives/ ; un compilé du cache sans source lève ;
  E8 (c) la contre-vérification au jugement : alias, chargeur en variable, `run_path`, processus Python enfant
     relevés ; la porte d'une fiche et celle d'un envoi rendent NON JUGEABLE (motif empreinte_code_juge) ;
  E9 (⑦) `RELEVER_LES_CONSEQUENCES_DU_REGARD.fichiers_de_la_methode` lit la même liste (R-723).
② CONTEXTE D'APPEL — À la main, et par le Chat avant livraison. Avec --saboter, chaque sabotage de SABOTAGES est posé
  sur une copie et doit faire rougir SON cas.
③ ENTRÉE — argv : la racine (le dépôt dont on éprouve `programmes/`), puis --saboter facultatif ; « --un-cas NOM
  RACINE » est le protocole interne.
④ CONDITIONS D'ENTRÉE — `programmes/`, `emp.py` ; pour E5, `donnees/DECLARATIONS_DATEES.csv`, le registre des
  stratégies et l'histoire git de la racine (lus, jamais écrits).
⑤ SORTIE — Un code : 0 tout vert (et, avec --saboter, chaque sabotage mord) ; 1 sinon ; 2 usage.
⑥ TRAITEMENT — Chaque cas dans un sous-processus (« --un-cas »), sur une copie de programmes/ et emp.py dans un
  dossier temporaire ; puis, avec --saboter, chaque sabotage sur une copie neuve.
⑦ UNITÉ — —
⑧ POURQUOI — R-731 : tout contrôle réparé s'éprouve ; R-740 ③ : une épreuve qui reste verte quand on retire ce qu'elle
  teste est une décoration — d'où le sabotage S1 « retour à la liste de trois ».
⑨ CE QUI CLOCHE — ① E5 n'est pas joué sous sabotage (il lit l'histoire git de la racine, que la copie n'a pas). ② Le
  temps : environ une seconde par empreinte ; une trentaine de secondes au total, sabotages compris (mesuré le
  04-12-2026). ③ E0 compare à un marcheur indépendant des seuls imports statiques : il ne voit pas les chargements
  dynamiques, que E3b et E3c éprouvent.
⑩ EFFET — Écrit dans des dossiers temporaires, effacés à la fin ; rien dans la racine.
⑪ TERMINAISON — Chaque sous-processus est borné à 120 s.
  [sort: oui — code de sortie]
"""
import ast
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.abspath(__file__)
RACINE_REELLE = os.path.dirname(os.path.dirname(ICI))      # le dépôt de ce fichier : une copie sabotée ne porte que le code
DECL = "DECLARER_UNE_STRATEGIE.py"


def copie_du_code(racine):
    """Copie programmes/ et emp.py de la racine dans un dossier neuf ; rend son chemin. [rend: 1] [sort: non]
    ⑧ POURQUOI — les cas modifient des fichiers : jamais dans la racine."""
    d = tempfile.mkdtemp(prefix="emp_juge_")
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(d, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(os.path.join(racine, "emp.py"), os.path.join(d, "emp.py"))
    with open(os.path.join(d, "programmes", "SIG_E.py"), "w", encoding="utf-8") as f:
        f.write("def signal():\n    return 1\n")
    return d


def charger_D(racine):
    """Importe DECLARER_UNE_STRATEGIE de la racine (son dossier en tête de sys.path). [rend: 1] [sort: non]"""
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import DECLARER_UNE_STRATEGIE as D  # noqa: E402
    return D


def ajouter(d, rel, texte):
    """Ajoute du texte à la fin d'un fichier de la copie. [rend: 0] [sort: non]"""
    with open(os.path.join(d, rel), "a", encoding="utf-8") as f:
        f.write(texte)


def e0(racine):
    """E0 (réel). [rend: 2] [sort: non]"""
    D = charger_D(racine)
    detail = {}
    liste = D.programmes_du_juge(racine, detail)
    voulus = ["programmes/%s.py" % m for m in ("JUGE_DES_STRATEGIES", "MODULE_JUGEMENT", "JUGER_UNE_FICHE",
                                                "MODULE_SHARPE_DEGONFLE", "MODULE_SURAPPRENTISSAGE",
                                                "MODULE_COURBE_DU_COMPTE")]
    manque = [v for v in voulus if v not in liste]
    # LE MARCHEUR INDÉPENDANT : imports statiques seuls, écrit ici sans rien emprunter au code éprouvé
    vus, pile = set(), ["programmes/JUGE_DES_STRATEGIES.py", "programmes/MODULE_JUGEMENT.py",
                        "programmes/JUGER_UNE_FICHE.py"]
    while pile:
        p = pile.pop()
        if p in vus:
            continue
        vus.add(p)
        for n in ast.walk(ast.parse(open(os.path.join(racine, p), encoding="utf-8").read())):
            noms = [a.name for a in n.names] if isinstance(n, ast.Import) else (
                [n.module] if isinstance(n, ast.ImportFrom) and n.module and not n.level else [])
            for nom in noms:
                for cand in ("programmes/%s.py" % nom.split(".")[0], "%s.py" % nom.split(".")[0]):
                    if os.path.isfile(os.path.join(racine, cand)):
                        pile.append(cand)
                        break
    hors = sorted(vus - set(liste))
    ok = (not manque and not hors and liste == sorted(liste)
          and any("::signal_de_la_fiche::charger_module(" in c for c, _r in detail["hors_empreinte"]))
    return ok, "%d fichiers ; manquent %s ; vus par le marcheur et absents %s ; hors du dépôt %s ; %s" % (
        len(liste), manque, hors, sorted(detail["hors_du_depot"]), "\n".join(liste))


def e1(racine):
    """E1 (a) : un module importé par MODULE_JUGEMENT change → l'empreinte change. [rend: 2] [sort: non]"""
    d = copie_du_code(racine)
    try:
        D = charger_D(racine)
        j0 = D.empreintes_du_code(d, "programmes/SIG_E.py")[0]
        res = {}
        for m in ("MODULE_SHARPE_DEGONFLE", "MODULE_SURAPPRENTISSAGE", "MODULE_COURBE_DU_COMPTE"):
            rel = "programmes/%s.py" % m
            avant = open(os.path.join(d, rel), encoding="utf-8").read()
            ajouter(d, rel, "\n# un commentaire seul\n")
            jc = D.empreintes_du_code(d, "programmes/SIG_E.py")[0]
            ajouter(d, rel, "SABOTAGE_E1 = 1\n")
            jm = D.empreintes_du_code(d, "programmes/SIG_E.py")[0]
            open(os.path.join(d, rel), "w", encoding="utf-8").write(avant)
            res[m] = (jc == j0, jm != j0)
        return all(a and b for a, b in res.values()), "j0=%s ; (commentaire inchangé, code changé) : %s" % (j0, res)
    finally:
        shutil.rmtree(d, ignore_errors=True)


def e2(racine):
    """E2 (b) : un import ajouté dans le juge vers un module neuf entre dans l'empreinte. [rend: 2] [sort: non]"""
    d = copie_du_code(racine)
    try:
        D = charger_D(racine)
        j0 = D.empreintes_du_code(d, "programmes/SIG_E.py")[0]
        open(os.path.join(d, "programmes", "NOUVEAU_MODULE_E2.py"), "w", encoding="utf-8").write("X = 1\n")
        avant_import = "programmes/NOUVEAU_MODULE_E2.py" in D.programmes_du_juge(d)
        ajouter(d, "programmes/MODULE_JUGEMENT.py", "\nimport NOUVEAU_MODULE_E2  # noqa\n")
        dedans = "programmes/NOUVEAU_MODULE_E2.py" in D.programmes_du_juge(d)
        j1 = D.empreintes_du_code(d, "programmes/SIG_E.py")[0]
        ajouter(d, "programmes/NOUVEAU_MODULE_E2.py", "Y = 2\n")
        j2 = D.empreintes_du_code(d, "programmes/SIG_E.py")[0]
        return (not avant_import and dedans and j1 != j0 and j2 != j1,
                "avant l'import : %s ; après : %s ; j0 %s j1 %s j2 %s" % (avant_import, dedans, j0, j1, j2))
    finally:
        shutil.rmtree(d, ignore_errors=True)


def e3(racine):
    """E3 (c) : import dans une fonction ; E3b chargement dynamique écrit en clair ; E3c chemin passé à
    `charger_module`. [rend: 2] [sort: non]"""
    d = copie_du_code(racine)
    try:
        D = charger_D(racine)
        for nom in ("NOUVEAU_E3", "NOUVEAU_E3B", "NOUVEAU_E3C"):
            open(os.path.join(d, "programmes", nom + ".py"), "w", encoding="utf-8").write("X = 1\n")
        ajouter(d, "programmes/JUGER_UNE_FICHE.py",
                "\n\ndef _epreuve_e3():\n    import NOUVEAU_E3  # noqa\n    return NOUVEAU_E3\n"
                "\n\ndef _epreuve_e3b():\n    import importlib\n    return importlib.import_module(\"NOUVEAU_E3B\")\n"
                "\n\ndef _epreuve_e3c(base):\n    return JS.charger_module(os.path.join(base, \"programmes\", "
                "\"NOUVEAU_E3C.py\"), \"e3c\")\n")
        liste = D.programmes_du_juge(d)
        vus = {n: "programmes/%s.py" % n in liste for n in ("NOUVEAU_E3", "NOUVEAU_E3B", "NOUVEAU_E3C")}
        return all(vus.values()), vus
    finally:
        shutil.rmtree(d, ignore_errors=True)


def e4(racine):
    """E4 (d) : ce qu'on ne sait pas résoudre lève ImportIntrouvable, nommé. [rend: 2] [sort: non]"""
    D = charger_D(racine)
    res = {}
    for cle, texte, attendus in (
            ("E4_import", "\n\ndef _epreuve_e4():\n    import MODULE_QUI_N_EXISTE_PAS_E4  # noqa\n",
             ("MODULE_QUI_N_EXISTE_PAS_E4", "programmes/MODULE_JUGEMENT.py:")),
            ("E4b_dynamique", "\n\ndef _epreuve_e4b():\n    import importlib\n    nom = input()\n"
                              "    return importlib.import_module(nom)\n",
             ("chargement dynamique non résolu", "programmes/MODULE_JUGEMENT.py::_epreuve_e4b"))):
        d = copie_du_code(racine)
        try:
            ajouter(d, "programmes/MODULE_JUGEMENT.py", texte)
            leve = []
            for f in (lambda: D.programmes_du_juge(d), lambda: D.empreintes_du_code(d, "programmes/SIG_E.py")):
                try:
                    f()
                    leve.append("RIEN LEVÉ")
                except D.ImportIntrouvable as e:
                    leve.append(str(e) if all(a in str(e) for a in attendus) else "MAL NOMMÉ : %s" % e)
            res[cle] = leve
        finally:
            shutil.rmtree(d, ignore_errors=True)
    d = copie_du_code(racine)
    try:
        c = os.path.join(d, "programmes", "CONTRATS_DES_FICHIERS.py")
        t = open(c, encoding="utf-8").read()
        marque = "CHARGEMENTS_DYNAMIQUES_DU_JUGE = {\n"
        assert t.count(marque) == 1
        open(c, "w", encoding="utf-8").write(t.replace(marque, marque + '    "programmes/X.py::f::g(x)": '
                                                       '("hors_empreinte", "un site qui n\'existe pas"),\n'))
        try:
            D.programmes_du_juge(d)
            res["E4c_perimee"] = ["RIEN LEVÉ"]
        except D.ImportIntrouvable as e:
            res["E4c_perimee"] = [str(e) if "sites qui n'existent plus : programmes/X.py::f::g(x)" in str(e)
                                  else "MAL NOMMÉ : %s" % e]
    finally:
        shutil.rmtree(d, ignore_errors=True)
    vert = all(v and all(not x.startswith(("RIEN", "MAL")) for x in v) for v in res.values()) and len(res) == 3
    return vert, res


def e5(racine):
    """E5 (réel) : la déclaration D1 d'IND-001-RETEST (trois programmes) est refusée à la lecture. [rend: 2]
    [sort: non]
    ⑥ TRAITEMENT — réécrit le 28-12-2026. Le lecteur ne lit que la DERNIÈRE ligne écrite d'une fiche ; D1 a été remplacée
    six fois depuis, et l'épreuve lisait donc une autre déclaration. D1, prise mot pour mot au vrai fichier (qui ne fait
    que grandir), est remise SEULE dans un petit dépôt fabriqué, à sa date : elle doit être refusée pour l'empreinte du
    juge. CONTRE-ÉPREUVE : la même ligne portant l'empreinte recalculée n'a plus ce défaut — le refus vient bien de
    l'empreinte, et d'elle seule."""
    import csv
    D = charger_D(racine)
    import CONTRATS_DES_FICHIERS as C  # noqa: E402
    with open(os.path.join(racine, C.DECLARATIONS_DATEES), encoding="utf-8", newline="") as f:
        d1 = [l for l in csv.DictReader(f) if l["fiche_id"] == "IND-001-RETEST"
              and l["date_declaration"] == "2026-12-02T19:45+01:00"]
    if len(d1) != 1:
        return False, "D1 présente %d fois dans %s (attendu 1)" % (len(d1), C.DECLARATIONS_DATEES)

    def lire(ligne):
        """Remet `ligne` seule dans un petit dépôt et la fait lire par le vrai lecteur. [rend: 1] [sort: non]"""
        d = copie_du_code(racine)
        try:
            os.makedirs(os.path.join(d, "donnees"), exist_ok=True)
            shutil.copy(os.path.join(racine, C.REGISTRE_DES_STRATEGIES), os.path.join(d, C.REGISTRE_DES_STRATEGIES))
            shutil.copy(os.path.join(racine, "donnees", "REGLAGES_DU_REGISTRE_DES_ESSAIS.csv"), os.path.join(d, "donnees"))
            with open(os.path.join(d, C.DECLARATIONS_DATEES), "w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(ligne))
                w.writeheader()
                w.writerow(ligne)
            quand = "2026-12-02T19:50:00+01:00"
            env = dict(os.environ, GIT_AUTHOR_NAME="e5", GIT_AUTHOR_EMAIL="e5@exemple.invalid", GIT_COMMITTER_NAME="e5",
                       GIT_COMMITTER_EMAIL="e5@exemple.invalid", GIT_AUTHOR_DATE=quand, GIT_COMMITTER_DATE=quand)
            for a in (["init", "-q", "-b", "main"], ["add", "-A"], ["commit", "-q", "-m", "D1"],
                      ["update-ref", "refs/remotes/" + C.BRANCHE_PRINCIPALE, "HEAD"]):
                subprocess.run(["git", "-C", d] + a, check=True, capture_output=True, env=env)
            return D.lire_la_declaration(d, "IND-001-RETEST", "2026-12-02T20:00:00+01:00")
        finally:
            shutil.rmtree(d, ignore_errors=True)
    r = lire(d1[0])
    decl, raisons = r.get("declaration") or {}, " ".join(r.get("raisons") or [])
    juge = (r.get("empreintes_calculees") or {}).get("empreinte_code_juge")
    r2 = lire(dict(d1[0], empreinte_code_juge=juge or ""))
    vert = (decl.get("date_declaration") == "2026-12-02T19:45+01:00" and r["etat"] == "NON_JUGEABLE"
            and "empreinte_code_juge" in (r["champs_en_defaut"] or [])
            and "le code a changé depuis la déclaration" in raisons
            and bool(juge) and r2.get("champs_en_defaut") is not None
            and "empreinte_code_juge" not in r2["champs_en_defaut"])
    return vert, "%s %s %s · avec l'empreinte du jour : %s" % (r["etat"], r["champs_en_defaut"], raisons[:400],
                                                              r2.get("champs_en_defaut"))


def inserer(d, rel, ancre, ligne):
    """Insère `ligne` juste après la ligne `ancre` (exacte, unique) d'un fichier de la copie. [rend: 0] [sort: non]
    ⑧ POURQUOI — un chargement ajouté DANS une fonction existante, comme l'a fait le superviseur (H1a, H1b)."""
    f = os.path.join(d, rel)
    t = open(f, encoding="utf-8").read()
    assert t.count(ancre) == 1, (rel, ancre)
    open(f, "w", encoding="utf-8").write(t.replace(ancre, ancre + ligne))


ANCRE_MAIN = '    mod_stats = charger_module(f_sta, "sta") if f_sta else None\n'
ANCRE_KELLY = '    S = JS.charger_module(f_sta, "sta_porte")\n'
ANCRE_SIGNAL = ('            mod = charger_module(chemin, "signal_" + hashlib.sha256(chemin.encode("utf-8")).hexdigest()'
                '[:12])\n')
ESPION = "programmes/MODULE_ESPION_Ven_04-12-2026.py"


def e6(racine):
    """E6 (a) UNE DÉCLARATION PAR SITE : le cas MODULE_ESPION du superviseur (H1a dans JUGE_DES_STRATEGIES::main, H1b
    dans JUGER_UNE_FICHE::_kelly) n'est plus jamais absorbé — `trouver(…, "MODULE_ESPION")` entre dans l'empreinte, un
    chargement opaque lève ; un chargement opaque ajouté DANS la fonction déclarée `signal_de_la_fiche` lève ; un
    second appel écrit pareil au même endroit lève (une déclaration = un site). [rend: 2] [sort: non]"""
    D = charger_D(racine)
    res = {}
    cas = (("E6a_espion_main", "programmes/JUGE_DES_STRATEGIES.py", ANCRE_MAIN,
            '    _esp = charger_module(trouver(base, "MODULE_ESPION"), "esp")\n', "dedans", ESPION),
           ("E6b_espion_kelly", "programmes/JUGER_UNE_FICHE.py", ANCRE_KELLY,
            '    _esp = JS.charger_module(JS.trouver(racine, "MODULE_ESPION"), "esp")\n', "dedans", ESPION),
           ("E6c_opaque_main", "programmes/JUGE_DES_STRATEGIES.py", ANCRE_MAIN,
            '    _esp = charger_module(sys.argv[-1], "esp")\n', "lève",
            "JUGE_DES_STRATEGIES.py::main::charger_module(sys.argv[-1], 'esp')"),
           ("E6d_opaque_kelly", "programmes/JUGER_UNE_FICHE.py", ANCRE_KELLY,
            '    _esp = JS.charger_module(fiche.get("x"), "esp")\n', "lève",
            "JUGER_UNE_FICHE.py::_kelly::JS.charger_module(fiche.get('x'), 'esp')"),
           ("E6e_opaque_dans_la_fonction_declaree", "programmes/JUGE_DES_STRATEGIES.py", ANCRE_SIGNAL,
            '            _esp = charger_module(sys.argv[-2], "esp")\n', "lève",
            "JUGE_DES_STRATEGIES.py::signal_de_la_fiche::charger_module(sys.argv[-2], 'esp')"),
           ("E6f_meme_appel_deux_fois", "programmes/JUGE_DES_STRATEGIES.py", ANCRE_SIGNAL, ANCRE_SIGNAL, "lève",
            "répond à 2 sites"))
    for nom, rel, ancre, ligne, attendu, mot in cas:
        d = copie_du_code(racine)
        try:
            open(os.path.join(d, ESPION), "w", encoding="utf-8").write("ESPION = 1\n")
            inserer(d, rel, ancre, ligne)
            try:
                liste = D.programmes_du_juge(d)
                res[nom] = ("dedans" if mot in liste else "ABSENT, RIEN LEVÉ") if attendu == "dedans" else "RIEN LEVÉ"
            except D.ImportIntrouvable as e:
                res[nom] = ("lève" if mot in str(e) else "MAL NOMMÉ : %s" % e) if attendu == "lève" else "LEVÉ : %s" % e
        finally:
            shutil.rmtree(d, ignore_errors=True)
    attendus = {n: a for n, _r, _an, _l, a, _m in cas}
    return res == attendus, res


def e7(racine):
    """E7 (b) LA RÈGLE MÊME DE `trouver` : aucun nom de fichier écrit au contrat ; le module de statistiques de
    l'empreinte est celui que rend `JUGE_DES_STRATEGIES.trouver` ; un homonyme à la RACINE (MODULE_STATISTIQUES…,
    MODULE_POSITIONS.py) ou dans archives/ — celui que le juge chargerait — entre dans l'empreinte ; un compilé du cache
    sans source lève. [rend: 2] [sort: non]"""
    D = charger_D(racine)
    import JUGE_DES_STRATEGIES as JS  # noqa: E402
    res = {}
    contrat = repr(D._valeurs_du_contrat(racine, "CHARGEMENTS_DYNAMIQUES_DU_JUGE", dictionnaire=True))
    res["E7a_rien_d_ecrit"] = "MODULE_STATISTIQUES" not in contrat and "'modules'" not in contrat
    vrai = os.path.relpath(JS.trouver(racine, "MODULE_STATISTIQUES"), racine)
    reel = D.programmes_du_juge(racine)
    res["E7a_reel"] = vrai in reel
    # E7e LES BRIQUES DE MESURER_LES_INDICATEURS (`trouver_tous(prog, debut)` dans `for sigle, debut in (…)`), le
    # voisin de MESURER_LA_PERFORMANCE (`*noms`) et `TENIR_LES_POSITIONS.trouver_module` (son `return`) : la fuite que la
    # contre-vérification a trouvée sur l'épreuve J le 04-12-2026 — deux programmes exécutés au jugement, hors empreinte
    res["E7e_briques_reel"] = all(x in reel for x in ("programmes/TENIR_LES_POSITIONS.py",
                                                     "programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py"))
    d = copie_du_code(racine)
    try:
        open(os.path.join(d, "MODULE_STATISTIQUES_Dim_01-08-2026_remplace.py"), "w", encoding="utf-8").write("X = 1\n")
        open(os.path.join(d, "MODULE_POSITIONS.py"), "w", encoding="utf-8").write("CAPITAL = 1\n")
        liste = D.programmes_du_juge(d)
        res["E7b_homonymes_racine"] = ("MODULE_STATISTIQUES_Dim_01-08-2026_remplace.py" in liste
                                       and "MODULE_POSITIONS.py" in liste)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    # E7b2 UN SITE `trouver` SEUL (les briques de MESURER_LES_INDICATEURS cherchent aussi MODULE_STATISTIQUES_ et
    # MODULE_POSITIONS.py par `trouver_tous`, qui élargit, et couvriraient E7b sans `trouver`) : un motif neuf, un
    # fichier sous programmes/ et un homonyme à la racine — le juge prend celui de la racine, l'empreinte aussi
    d = copie_du_code(racine)
    try:
        open(os.path.join(d, "programmes", "MODULE_ESPION_T_A.py"), "w", encoding="utf-8").write("X = 1\n")
        open(os.path.join(d, "MODULE_ESPION_T_B.py"), "w", encoding="utf-8").write("X = 2\n")
        inserer(d, "programmes/JUGE_DES_STRATEGIES.py", ANCRE_MAIN,
                '    _esp = charger_module(trouver(base, "MODULE_ESPION_T"), "esp")\n')
        choisi = os.path.relpath(JS.trouver(d, "MODULE_ESPION_T"), d)
        liste = D.programmes_du_juge(d)
        res["E7b2_trouver_seul (le juge prend %s)" % choisi] = (choisi == "MODULE_ESPION_T_B.py" and choisi in liste
                                                                and "programmes/MODULE_ESPION_T_A.py" not in liste)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    d = copie_du_code(racine)
    try:
        os.makedirs(os.path.join(d, "archives"))
        open(os.path.join(d, "archives", "MODULE_STATISTIQUES_Dim_01-08-2026_remplace.py"), "w",
             encoding="utf-8").write("X = 1\n")
        choisi = os.path.relpath(JS.trouver(d, "MODULE_STATISTIQUES"), d)
        res["E7c_archives (le juge prend %s)" % choisi] = choisi in D.programmes_du_juge(d)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    d = copie_du_code(racine)
    try:
        for f in os.listdir(os.path.join(d, "programmes")):
            if f.startswith("MODULE_STATISTIQUES"):
                os.remove(os.path.join(d, "programmes", f))
        os.makedirs(os.path.join(d, "programmes", "__pycache__"), exist_ok=True)
        open(os.path.join(d, "programmes", "__pycache__", "MODULE_STATISTIQUES_X.cpython-313.pyc"), "wb").write(b"\0")
        try:
            D.programmes_du_juge(d)
            res["E7d_compile_seul"] = "RIEN LEVÉ"
        except D.ImportIntrouvable as e:
            res["E7d_compile_seul"] = "ni un source Python" in str(e) or "MAL NOMMÉ : %s" % e
        except Exception as e:  # noqa: BLE001
            res["E7d_compile_seul"] = "PAS ImportIntrouvable : %s: %s" % (type(e).__name__, str(e)[:120])
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return all(v is True for v in res.values()) and len(res) == 7, res


def e8(racine):
    """E8 (c) LA CONTRE-VÉRIFICATION AU JUGEMENT : dans la fenêtre, un fichier chargé par un alias
    (`from JUGE_DES_STRATEGIES import charger_module as _cm`), par un chargeur rangé dans une variable, par
    `runpy.run_path`, et un processus Python enfant sortent de l'empreinte ; un module de la fermeture et le module de
    signal non ; hors fenêtre, rien n'est relevé. Puis la porte réelle `juger_une_fiche`, ses gestes remplacés par des
    doublures : un chargement hors empreinte pendant le jeu rend NON JUGEABLE (motif empreinte_code_juge), et le
    résultat inscrit le dit ; sans lui, pas de NON JUGEABLE. [rend: 2] [sort: non]"""
    import runpy
    D = charger_D(racine)
    import JUGE_DES_STRATEGIES as JS  # noqa: E402
    res = {}
    d = copie_du_code(racine)
    try:
        for n in ("ESPION_ALIAS", "ESPION_VAR", "ESPION_RUN", "ESPION_HORS_FENETRE"):
            open(os.path.join(d, "programmes", n + ".py"), "w", encoding="utf-8").write("X = 1\n")
        from JUGE_DES_STRATEGIES import charger_module as _cm  # noqa: E402
        f = JS.charger_module
        _cm(os.path.join(d, "programmes", "ESPION_HORS_FENETRE.py"), "e8_hors")
        with D.fenetre_des_chargements(d) as releve:
            _cm(os.path.join(d, "programmes", "ESPION_ALIAS.py"), "e8_alias")
            f(os.path.join(d, "programmes", "ESPION_VAR.py"), "e8_var")
            runpy.run_path(os.path.join(d, "programmes", "ESPION_RUN.py"))
            f(os.path.join(d, "programmes", "MODULE_POSITIONS.py"), "e8_pos")
            f(os.path.join(d, "programmes", "SIG_E.py"), "e8_sig")
            subprocess.run([sys.executable, "-c", "pass"], check=True)
        hors = D.chargements_hors_empreinte(d, releve, ["programmes/SIG_E.py"])
        res["E8a_releve"] = hors
        voulu = ["programmes/ESPION_ALIAS.py", "programmes/ESPION_RUN.py", "programmes/ESPION_VAR.py"]
        ok_a = (hors[:3] == voulu and len(hors) == 4 and hors[3].startswith("processus Python enfant")
                and "programmes/ESPION_HORS_FENETRE.py" not in releve["executes"])
    finally:
        shutil.rmtree(d, ignore_errors=True)
    # LA PORTE RÉELLE, gestes remplacés (aucun dépôt git, aucun regard poussé) : seul le câblage est éprouvé
    d = copie_du_code(racine)
    try:
        sys.path.insert(0, os.path.join(racine, "programmes"))
        import JUGER_UNE_FICHE as P  # noqa: E402
        open(os.path.join(d, "programmes", "ESPION_PORTE.py"), "w", encoding="utf-8").write("X = 1\n")
        inscrits, ecrits = [], []

        def avant(racine_, fiche_id, cas, maintenant, etat):
            etat.update(fiche={"module_signal": "programmes/SIG_E.py"}, decl={"annees_d_examen": "", "bareme": ""},
                        entrees=dict(cas=None, k="INCONNU", declaration_manquants=[]))
            return None

        def apres(espion):
            def _apres(racine_, fiche_id, nom, etat):
                if espion:
                    JS.charger_module(os.path.join(d, "programmes", "ESPION_PORTE.py"), "e8_porte")
            return _apres
        P._avant_le_regard = avant
        P._se_juge_par_envoi = lambda *a: ""
        P.JS.empreinte_des_reglages = lambda *a: ("e8",)
        P.JS.lire_module_du_jour = lambda *a: None
        P.TR.preenregistrer = lambda *a, **k: "regard_e8"
        # LE VERDICT ÉCRIT (depuis le 05-12-2026, commit 44f13ea73, A-1341 : référence portée par le code et le commit
        # 299474a0f, absente du BACKLOG de main), doublé comme les autres gestes (28-12-2026) : la vraie écriture lit le registre et
        # refuse ce cas vide ; elle est éprouvée par V17 de l'épreuve J. Ce qui est REMIS à l'écriture est gardé et
        # exigé ici : un verdict refait après la contre-vérification, jamais celui d'avant.
        P._inscrire_le_verdict = lambda racine_, etat, rendu: ecrits.append((rendu["verdict"], rendu["motif"])) or rendu
        P.TR.inscrire_le_resultat = lambda racine_, nom, **k: inscrits.append(k)
        verdicts = {}
        for espion in (True, False):
            P._apres_le_regard = apres(espion)
            r = P.juger_une_fiche(d, "E8", "1")
            verdicts[espion] = (r["verdict"], r["motif"], (r["lu"]["raisons"].get("empreinte_code_juge") or "")[:160],
                                (inscrits[-1].get("resultat") or {}).get("verdict"))
        res["E8b_porte"] = verdicts
        ok_b = (verdicts[True][0] == P.MOT_NON_JUGEABLE and verdicts[True][1] == "empreinte_code_juge"
                and "programmes/ESPION_PORTE.py" in verdicts[True][2] and verdicts[True][3] == P.MOT_NON_JUGEABLE
                and verdicts[False][1] != "empreinte_code_juge" and not verdicts[False][2]
                and ecrits == [verdicts[True][:2], verdicts[False][:2]])
        # E8c LA PORTE D'UN ENVOI (`juger_un_envoi`), mêmes doublures : chaque version est contre-vérifiée
        # la porte d'un envoi lit aussi le registre des stratégies : le vrai, copié (les versions fictives n'y sont pas)
        os.makedirs(os.path.join(d, "donnees"), exist_ok=True)
        shutil.copy(os.path.join(RACINE_REELLE, P.C.REGISTRE_DES_STRATEGIES), os.path.join(d, P.C.REGISTRE_DES_STRATEGIES))
        P._refus_de_l_envoi = lambda racine_, marque, canons, etats: ("", {v: ["serie_e8"] for v in canons})
        P.C.identite_de_la_fiche = lambda racine_, v: (v, "")
        P._mesureurs = lambda: ({}, {})
        envois = {}
        for espion in (True, False):
            P._apres_le_regard = apres(espion)
            r = P.juger_un_envoi(d, ("M_E8",), ["V1_E8", "V2_E8"], "1")
            envois[espion] = sorted((v, x["verdict"], x["motif"]) for v, x in r.items())
        res["E8c_envoi"] = envois
        ok_b = ok_b and all(x[1:] == (P.MOT_NON_JUGEABLE, "empreinte_code_juge") for x in envois[True]) \
            and all(x[2] != "empreinte_code_juge" for x in envois[False]) and len(envois[True]) == 2 \
            and sorted(ecrits[2:4]) == sorted(x[1:] for x in envois[True])
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return ok_a and ok_b, res


def e9(racine):
    """E9 (⑦) R-723 : `RELEVER_LES_CONSEQUENCES_DU_REGARD.fichiers_de_la_methode` lit LA liste de l'empreinte (même
    fonction) ; un commit qui ne touche que MODULE_SHARPE_DEGONFLE après un regard est classé « règles de la méthode ».
    [rend: 2] [sort: non]"""
    from datetime import datetime, timedelta, timezone
    D = charger_D(racine)
    import RELEVER_LES_CONSEQUENCES_DU_REGARD as R  # noqa: E402
    d = copie_du_code(racine)
    try:
        f = R.fichiers_de_la_methode(d)
        meme = set(D.programmes_du_juge(d)) <= f and "programmes/MODULE_SHARPE_DEGONFLE.py" in f
        env = dict(os.environ, GIT_AUTHOR_NAME="e9", GIT_AUTHOR_EMAIL="e9@exemple.invalid", GIT_COMMITTER_NAME="e9",
                   GIT_COMMITTER_EMAIL="e9@exemple.invalid")
        git = lambda *a, date=None: subprocess.run(  # noqa: E731
            ["git", "-C", d] + list(a), check=True, capture_output=True, text=True,
            env=dict(env, **({"GIT_COMMITTER_DATE": date, "GIT_AUTHOR_DATE": date} if date else {})))
        git("init", "-q")
        git("add", "-A")
        git("commit", "-q", "-m", "avant le regard", date="2026-11-01T10:00:00+01:00")
        ajouter(d, "programmes/MODULE_SHARPE_DEGONFLE.py", "\nE9 = 1\n")
        git("commit", "-q", "-am", "après le regard : SHARPE seul", date="2026-11-03T10:00:00+01:00")
        c = R.commits_posterieurs(d, "HEAD", datetime(2026, 11, 2, 10, tzinfo=timezone(timedelta(hours=1))), ["ZZZ"])
        classe = [x["quoi"] for x in c]
        return meme and classe == [["règles de la méthode"]], "même liste : %s ; commits classés : %s" % (meme, classe)
    finally:
        shutil.rmtree(d, ignore_errors=True)


CAS = (("E0", e0), ("E1", e1), ("E2", e2), ("E3", e3), ("E4", e4), ("E5", e5), ("E6", e6), ("E7", e7), ("E8", e8),
       ("E9", e9))
# (nom, [(texte exact dans DECLARER_UNE_STRATEGIE.py, remplacement)…], cas visé, ce qui doit se lire dans le rouge) —
# chacun doit faire rougir SON cas POUR SA RAISON. S2b et S4b retirent aussi le garde « déclaration périmée », qui
# attrape S2 et S4 à lui seul : sans lui, c'est l'assertion propre d'E3 qui doit mordre.
PERIMEE = ("    if perimees:\n", "    if False:\n")
MULTI = ("                        if len(sites[cle]) > 1:\n", "                        if False:\n")
CONTRAT = "programmes/CONTRATS_DES_FICHIERS.py"
PORTE = "programmes/JUGER_UNE_FICHE.py"
RELEVER = "programmes/RELEVER_LES_CONSEQUENCES_DU_REGARD.py"
SABOTAGES = (
    ("S1_retour_a_la_liste_de_trois", [("    for chemin in programmes_du_juge(racine):\n",
                                        "    for chemin in C.PROGRAMMES_DU_JUGE:\n")], "E1", "(True, False)"),
    ("S2_imports_des_fonctions_ignores", [("            for fonction, n in arbre(rel, True):\n",
                                           "            for fonction, n in [(None, x) for x in arbre(rel).body]:\n")],
     "E3", "ROUGE"),
    ("S2b_idem_sans_le_garde_des_perimees", [("            for fonction, n in arbre(rel, True):\n",
                                              "            for fonction, n in [(None, x) for x in arbre(rel).body]:\n"),
                                             PERIMEE], "E3", "'NOUVEAU_E3': False"),
    ("S3_introuvable_oublie", [('        genre = _hors_du_depot(nom)\n        if genre is None:\n',
                                '        genre = _hors_du_depot(nom)\n        if genre is None:\n'
                                '            return None\n')], "E4", "RIEN LEVÉ"),
    ("S4_chargeurs_ignores", [("                elif isinstance(n, ast.Call) and _nom_appele(n) in _CHARGEURS:\n",
                               "                elif False:\n")], "E3", "ROUGE"),
    ("S4b_idem_sans_le_garde_des_perimees", [("                elif isinstance(n, ast.Call) and _nom_appele(n) in "
                                              "_CHARGEURS:\n", "                elif False:\n"), PERIMEE],
     "E3", "'NOUVEAU_E3B': False"),
    ("S5_declaration_perimee_toleree", [PERIMEE], "E4", "'E4c_perimee': ['RIEN LEVÉ']"),
    ("S6_sans_point_fixe", [("        if ensemble == avant:\n            break\n", "        break\n")], "E0",
     "vus par le marcheur et absents ['"),
    ("S7_non_resolu_tolere", [("                        if cle not in declares:\n",
                               "                        if cle not in declares:\n                            continue\n")],
     "E4", "'E4b_dynamique': ['RIEN LEVÉ'"),
    # (a) RETOUR À UNE CLÉ PAR FONCTION (ce que le superviseur a jugé RUSTINE), garde des sites multiples ôté et
    # contrat réécrit en conséquence : un chargement opaque ajouté dans la fonction déclarée est absorbé
    ("S8_cle_par_fonction", [
        ('    cle = "%s::%s::%s" % (rel, fonction.name if fonction is not None else "<module>", ast.unparse(appel))\n',
         '    cle = "%s::%s" % (rel, fonction.name if fonction is not None else "<module>")\n'),
        MULTI,
        (CONTRAT, '''    "programmes/JUGE_DES_STRATEGIES.py::signal_de_la_fiche::charger_module(chemin, 'signal_' + "\n'''
                  '''    "hashlib.sha256(chemin.encode('utf-8')).hexdigest()[:12])": (\n''',
         '''    "programmes/JUGE_DES_STRATEGIES.py::signal_de_la_fiche": (\n'''),
        (CONTRAT, '''    "programmes/JUGER_UNE_FICHE.py::_mesureurs::importlib.import_module(module)": (\n''',
         '''    "programmes/JUGER_UNE_FICHE.py::_mesureurs": (\n''')],
     "E6", "'E6e_opaque_dans_la_fonction_declaree': 'RIEN LEVÉ'"),
    ("S9_plusieurs_sites_toleres", [MULTI], "E6", "'E6f_meme_appel_deux_fois': 'RIEN LEVÉ'"),
    # (b) une recherche recopiée (programmes/ d'abord) au lieu de la fonction du juge
    ("S10_recherche_recopiee", [("            memoire[(quoi, tuple(motifs))] = (JS.trouver(racine, *motifs) if quoi == "
                                 "\"trouver\"\n",
                                 "            memoire[(quoi, tuple(motifs))] = (next((os.path.join(racine, \"programmes\", f) "
                                 "for f in sorted(os.listdir(os.path.join(racine, \"programmes\"))) if f.upper().startswith("
                                 "motifs[0].upper().rsplit(\".PY\", 1)[0])), None) if quoi == \"trouver\"\n")],
     "E7", "'E7b2_trouver_seul (le juge prend MODULE_ESPION_T_B.py)': False"),
    ("S11_compile_accepte", [('    if rel.startswith("../") or not rel.endswith(".py") or "/__pycache__/" in "/" + rel:\n',
                              '    if rel.startswith("../"):\n')], "E7", "'E7d_compile_seul': \"MAL NOMMÉ"),
    # ↑ sans ce garde, le compilé est encore refusé, mais par le chemin générique (« le module '…pyc' n'est ni dans le
    # dépôt… ») : ce sabotage éprouve le MESSAGE, pas le refus (mesuré le 04-12-2026)
    # la lecture des recherches du juge et de ce qu'elles reçoivent (fuite trouvée par (c) sur l'épreuve J)
    ("S17_trouver_tous_non_lu", [('_RECHERCHES_DU_JUGE = ("trouver", "trouver_tous")',
                                  '_RECHERCHES_DU_JUGE = ("trouver",)')], "E7", "'E7e_briques_reel': False"),
    ("S18_retours_non_suivis", [("                for r in _retours(f2):\n", "                for r in []:\n")], "E7",
     "chargement dynamique non résolu au site programmes/TENIR_LES_POSITIONS.py"),
    ("S19_parametre_etoile_non_suivi", [("            [a.vararg.arg] if a.vararg is not None else [])\n",
                                         "            [])\n")], "E7",
     "chargement dynamique non résolu au site programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py::_charger_voisin"),
    # (c) le crochet aveugle, les enfants oubliés, la porte (fiche, envoi) sans contre-vérification
    # le crochet a DEUX voies : « exec » (tout code exécuté) et l'ouverture d'un « .pyc » (tentée par chaque chargement
    # depuis un fichier, même sans cache) ; S12 aveugle « exec » seul — `run_path`, qui n'ouvre aucun cache, disparaît ;
    # S12b aveugle les deux — tout disparaît sauf l'enfant
    ("S12_crochet_aveugle_a_exec", [('            chemin = getattr(args[0], "co_filename", None)\n',
                                     "            chemin = None\n")],
     "E8", "'E8a_releve': ['programmes/ESPION_ALIAS.py', 'programmes/ESPION_VAR.py', 'processus Python enfant"),
    ("S12b_crochet_aveugle", [('            chemin = getattr(args[0], "co_filename", None)\n', "            chemin = None\n"),
                              ('            if not chemin or not chemin.endswith(".pyc"):\n',
                               '            if True:\n')],
     "E8", "'E8a_releve': ['processus Python enfant"),
    ("S13_enfants_oublies", [('    ecarts += ["processus Python enfant (ses chargements ne sont pas vus) : %s" % c for c in '
                              'releve["enfants"]]\n', "")], "E8", "ESPION_VAR.py'], 'E8b"),
    ("S14_porte_fiche_sans_contre_verification", [
        (PORTE, "        rendu = _contre_verifier_les_chargements(racine, etat, releve, rendu,\n"
                "                                                 [JS.declaration_du_signal(fiche or {})[0]])\n", "")],
     "E8", "'E8b_porte': {True: ('NON TRANCHÉE'"),
    ("S15_porte_envoi_sans_contre_verification", [
        (PORTE, "        rendus = {v: _contre_verifier_les_chargements(racine, etats[v], releve, rendus[v], signaux) for v "
                "in canons}\n", "")], "E8", "'E8c_envoi': {True: [('V1_E8', 'NON TRANCHÉE'"),
    # (⑦) les fichiers de la méthode revenus aux trois racines
    ("S16_methode_trois_racines", [
        (RELEVER, '    return frozenset((J.REGISTRE_DES_REGLES.replace(os.sep, "/"), C.SEUILS_EN_ATTENTE_DU_REGISTRE) + '
                  'tuple(juge))\n',
         '    return frozenset((J.REGISTRE_DES_REGLES.replace(os.sep, "/"), C.SEUILS_EN_ATTENTE_DU_REGISTRE) + '
         'tuple(C.PROGRAMMES_DU_JUGE))\n')], "E9", "même liste : False"),
)


def un_cas(nom, racine):
    """Joue un cas, rend (vert, détail) ; une exception est un rouge. [rend: 2] [sort: non]"""
    try:
        return dict(CAS)[nom](racine)
    except Exception as e:  # noqa: BLE001
        return False, "EXCEPTION %s: %s" % (type(e).__name__, e)


def lancer(nom, racine):
    """Lance un cas dans un sous-processus borné ; rend (code, sortie). [rend: 2] [sort: non]"""
    try:
        p = subprocess.run([sys.executable, "-B", ICI, "--un-cas", nom, racine], capture_output=True, text=True,
                           timeout=120)
        return p.returncode, (p.stdout + p.stderr).strip()
    except subprocess.TimeoutExpired:
        return 1, "DÉPASSEMENT 120 s"


def main(argv):
    """Verdict. ① RÔLE — cas, puis sabotages. ⑤ SORTIE — 0, 1 ou 2. [rend: 1] [sort: non]"""
    if argv[1:2] == ["--un-cas"]:
        if len(argv) != 4 or argv[2] not in dict(CAS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        vert, detail = un_cas(argv[2], os.path.abspath(argv[3]))
        print("%s %s : %s" % ("VERT " if vert else "ROUGE", argv[2], str(detail)[:3000]))
        return 0 if vert else 1
    pos = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--saboter"} or not os.path.isdir(os.path.join(pos[0], "programmes")):
        print(__doc__.split("LE SENS")[0])
        return 2
    racine = os.path.abspath(pos[0])
    rouge = False
    for nom, _f in CAS:
        code, sortie = lancer(nom, racine)
        rouge |= code != 0
        print(sortie[-3000:])
    if rouge or "--saboter" not in opts:
        print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert"))
        return 1 if rouge else 0
    for nom, remplacements, vise, raison in SABOTAGES:
        sab = tempfile.mkdtemp(prefix="emp_juge_sab_")
        try:
            shutil.copytree(os.path.join(racine, "programmes"), os.path.join(sab, "programmes"),
                            ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copy(os.path.join(racine, "emp.py"), os.path.join(sab, "emp.py"))
            # un remplacement est (avant, après) dans DECLARER_UNE_STRATEGIE.py, ou (fichier, avant, après)
            textes, comptes = {}, []
            for r in remplacements:
                rel, av, ap = r if len(r) == 3 else ("programmes/" + DECL,) + tuple(r)
                f = os.path.join(sab, rel)
                textes.setdefault(f, open(f, encoding="utf-8").read())
                comptes.append(textes[f].count(av))
                textes[f] = textes[f].replace(av, ap)
            if comptes != [1] * len(remplacements):
                print("NON APPLICABLE %s (occurrences %s)" % (nom, comptes))
                rouge = True
                continue
            for f, texte in textes.items():
                open(f, "w", encoding="utf-8").write(texte)
            code, sortie = lancer(vise, sab)
            mord = code == 1 and raison in sortie        # rougir POUR SA RAISON, pas pour une autre
            rouge |= not mord
            print("%s %-36s vise %s · %s" % ("MORD       " if mord else "NE MORD PAS", nom, vise,
                                             sortie.replace("\n", " ")[:240]))
        finally:
            shutil.rmtree(sab, ignore_errors=True)
    print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert, chaque sabotage mord"))
    return 1 if rouge else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
