#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_CONTROLE_AVANT_D_INSTALLER_Sam_19-12-2026.py — Sam 19-12-2026, revu Dim 20-12-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. « Ces épreuves jouent programmes/CONTROLER_AVANT_D_INSTALLER.py sur des dépôts FABRIQUÉS (un distant
nu, un clone, des branches de résultats, un faux gh) : pour chaque contrôle mesuré (C2, C3, C4, C5, C7, C8, C9, C12), un cas VERT, un cas ROUGE, et un
SABOTAGE du programme (la vérification retirée) qui doit faire passer le cas rouge au vert — preuve que l'épreuve
mord ; elles servent à ce que le contrôle d'avant installation (R-775, A-1554) ne soit jamais une décoration. »

① RÔLE — Éprouver les contrôles mesurés et la ligne de commande (codes 0, 3, 4, 2 ; lignes GESTE DU CHAT pour C1 et C10).
② CONTEXTE D'APPEL — À la main : python3 -B tests/EPREUVES_DU_CONTROLE_AVANT_D_INSTALLER_Sam_19-12-2026.py
③ ENTRÉE — —
④ CONDITIONS D'ENTRÉE — git ; programmes/ à côté de tests/.
⑤ SORTIE — Une ligne par épreuve « OK|ÉCHEC <nom> — … », puis « BILAN : n OK, m ÉCHEC ». UNE valeur : le code de
  sortie, 0 si tout est OK, 1 sinon.
⑥ TRAITEMENT — `monde` fabrique un distant et un clone ; `faux_gh` écrit un gh qui rend des réponses fixées ;
  chaque épreuve appelle la fonction du contrôle (module chargé tel quel, ou SABOTÉ par remplacement de texte).
⑦ UNITÉ — —
⑧ POURQUOI — R-731 (tout code passe épreuves et sabotages) ; demande de Jean-Luc du 19-12-2026 à 12h54.
⑨ CE QUI CLOCHE — Le faux gh rend des réponses écrites ici : la forme réelle de l'API (workflow_runs, jobs,
  content en base64) est reprise de ce que gh a rendu le 19-12-2026, pas éprouvée contre GitHub.
⑩ EFFET — Écrit puis efface des dossiers temporaires sous /tmp.
⑪ TERMINAISON — Chaque appel git est borné par LIVRER.lancer ; revient toujours.
"""
import base64
import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROG = os.path.join(RACINE, "programmes", "CONTROLER_AVANT_D_INSTALLER.py")
sys.path.insert(0, os.path.join(RACINE, "programmes"))
import CONTRATS_DES_FICHIERS  # noqa: E402
K = CONTRATS_DES_FICHIERS.CODE_DU_CALIBRAGE_DE_K   # l'épreuve du calibrage de k (C12, A-1560), lue au contrat (R-708)
BILAN = {"OK": 0, "ÉCHEC": 0}
PUBLIC = "faux/public"
LIGNE_DE_DONNEES = "ACCOR,2026-12-18,41.12,41.80,40.95,41.60,812345,ABC"
C8_APPEL = '        refus = F.refus_avant_publication(racine, chemins, source=tmp, main=d["main"], pointe=d["pointe"])\n'   # saboté


def charger(remplacements=()):
    """Charger le programme sous épreuve, tel quel ou SABOTÉ.

    ① RÔLE — Charger le programme sous épreuve, tel quel ou SABOTÉ.
    ② CONTEXTE D'APPEL — `epreuve`, `main`.
    ③ ENTRÉE — `remplacements` : liste de (ancien, nouveau).
    ④ CONDITIONS D'ENTRÉE — Chaque ancien figure UNE fois dans le programme (assert).
    ⑤ SORTIE — UNE valeur : le module.
    ⑥ TRAITEMENT — Lecture du texte, remplacements, exec dans un module neuf dont __file__ est le vrai chemin (ICI reste juste).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731 : un sabotage qui ne s'applique pas serait une décoration.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le programme comme module (aucun effet à l'import).
    ⑪ TERMINAISON — Rend la main.
    """
    src = open(PROG, encoding="utf-8").read()
    for ancien, nouveau in remplacements:
        assert src.count(ancien) == 1, f"sabotage introuvable ou ambigu : {ancien[:60]}"
        src = src.replace(ancien, nouveau)
    m = types.ModuleType("controle_sous_epreuve")
    m.__file__ = PROG
    exec(compile(src, PROG, "exec"), m.__dict__)
    return m


def g(d, *args):
    """Lancer git dans un dossier fabriqué.

    ① RÔLE — Lancer git dans un dossier fabriqué.
    ② CONTEXTE D'APPEL — `monde`.
    ③ ENTRÉE — `d` : dossier · `args` : arguments.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la sortie, sans blancs de bord.
    ⑥ TRAITEMENT — subprocess ; code non nul → RuntimeError.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un geste raté dans la fabrique doit arrêter l'épreuve, jamais la fausser.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de git.
    ⑪ TERMINAISON — Rend la main (git local).
    """
    p = subprocess.run(["git", "-C", d] + list(args), capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"git {args} : {p.stderr}")
    return p.stdout.strip()


def ecrire(d, chemin, texte):
    """Écrire un fichier, dossiers créés.

    ① RÔLE — Écrire un fichier, dossiers créés.
    ② CONTEXTE D'APPEL — `monde`.
    ③ ENTRÉE — `d`, `chemin`, `texte`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — makedirs puis écriture UTF-8.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit un fichier.
    ⑪ TERMINAISON — Rend la main.
    """
    p = os.path.join(d, chemin)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(texte)


def faux_gh(tmp, reponses):
    """Remplacer gh par un faux sans réseau.

    ① RÔLE — Remplacer gh par un faux sans réseau.
    ② CONTEXTE D'APPEL — `calme`.
    ③ ENTRÉE — `tmp` : dossier · `reponses` : dict préfixe de chemin d'API → réponse JSON.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — Écrit reponses.json et un script gh (plus long préfixe de sys.argv[2], code 1 sinon) ; pose LIVRER_GH et LIVRER_REPO_PUBLIC.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — LIVRER.gh lit LIVRER_GH : les épreuves tournent sans réseau.
    ⑨ CE QUI CLOCHE — Seuls les champs lus par le programme sont fournis (⑨ du module).
    ⑩ EFFET — Écrit deux fichiers ; change l'environnement du processus.
    ⑪ TERMINAISON — Rend la main.
    """
    f = os.path.join(tmp, "reponses.json")
    json.dump(reponses, open(f, "w"))
    gh = os.path.join(tmp, "gh")
    open(gh, "w").write(f"""#!{sys.executable}
import json, sys
r = json.load(open({f!r}))
cle = max((k for k in r if len(sys.argv) > 2 and sys.argv[2].startswith(k)), key=len, default=None)
if cle is None:
    sys.exit(1)
print(json.dumps(r[cle]))
""")
    os.chmod(gh, 0o755)
    os.environ["LIVRER_GH"] = gh
    os.environ["LIVRER_REPO_PUBLIC"] = PUBLIC


def reponses_calmes(branche="travail-x", vivants=(), jobs=None, crons=("0 21 * * 1-5",), passages_circuit=()):
    """Fabriquer les réponses du faux gh.

    ① RÔLE — Fabriquer les réponses du faux gh.
    ② CONTEXTE D'APPEL — `calme`, `avec`.
    ③ ENTRÉE — `branche`, `vivants` (passages), `jobs` (id → jobs), `crons`, `passages_circuit`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le dict des réponses.
    ⑥ TRAITEMENT — Passages de la branche, jobs de chacun, fiche (base64) et passages des deux circuits concurrents.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Forme reprise de ce que gh a rendu le 19-12-2026.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
    """
    fiche = "on:\n  schedule:\n" + "".join(f'    - cron: "{c}"\n' for c in crons)
    r = {f"repos/{PUBLIC}/actions/runs?branch={branche}": {"total_count": len(vivants), "workflow_runs": list(vivants)}}
    for v in vivants:
        r[f"repos/{PUBLIC}/actions/runs/{v['id']}/jobs"] = {"jobs": (jobs or {}).get(v["id"], [])}
    for f in ("circuit_du_soir.yml", "certifier_la_version.yml"):
        r[f"repos/{PUBLIC}/contents/.github/workflows/{f}"] = {"content": base64.b64encode(fiche.encode()).decode()}
        r[f"repos/{PUBLIC}/actions/workflows/{f}/runs"] = {"total_count": len(passages_circuit),
                                                            "workflow_runs": list(passages_circuit)}
    return r


def monde(tmp, codes_note=("CodeA", "CodeB"), resultats=None, note_extra="", fichier_change="programmes/OUTIL.py",
          contenu_change="# version 2\n", rapports=None, refs_locales=(), table_extra=None, sans_commit_code=False,
          apres=None, relu=True, note_apres_relu=None, refspec_etroit=False, refs_effacees=(), bruts=None,
          fusion=None, cite_fusion=False):
    """Fabriquer un distant nu, une branche travail-x, ses résultats et un clone.

    ① RÔLE — Fabriquer un distant nu, une branche travail-x, ses résultats et un clone.
    ② CONTEXTE D'APPEL — Les fonctions passées à `epreuve`, et `main`.
    ③ ENTRÉE — Voir les paramètres : codes de la note, résultats (passage, code, « pointe »|« autre »|« main »|
      « tete »|un sha, code de sortie ; « pointe » = la pointe RELUE, le commit de la note ; « main » = la pointe de
      main, ancêtre de la pointe relue, autre code (BQ1 du 20-12-2026) ; « tete » = la pointe de la branche au moment
      de la série, le commit du RELU, notes seules après la pointe relue (BQ2 du 20-12-2026)), texte ajouté à la note, fichier changé, rapports
      ({CODE} = commit de code), références locales, `relu` (un RELU de Cowork « DÉPLOYABLE » sur le commit de la note,
      vrai par défaut depuis le 20-12-2026 : C2 appelle INSTALLER.juger_le_relu), `note_apres_relu` (la note réécrite
      APRÈS la relecture), `refspec_etroit` (le refspec du clone de /tmp/lot-controles), `refs_effacees` (références
      de résultats effacées du clone, le geste que C5 prescrit), `bruts` ({(passage, code): texte} : le RESULTAT.json
      de ce résultat écrit tel quel au lieu du JSON fabriqué — un fichier illisible, N1 et N2 du 20-12-2026),
      `fusion` (None : le commit de code est posé sur travail-x ; « vide » : il est posé sur une branche lot, puis
      fusionné dans travail-x par une fusion qui n'écrit rien ; « reprend-le-lot » : main reçoit une garde après le départ du lot, la fusion reprend programmes/ et tests/ du
      lot et jette la garde — identique au lot sur ces dossiers, git log l'élaguait : défaut 1.4, piège N).
      `cite_fusion` : le rapport cite aussi le sha de la fusion (une fusion doit être citée, tour 3 du superviseur).
    ④ CONDITIONS D'ENTRÉE — git installé.
    ⑤ SORTIE — DEUX valeurs : le clone, la pointe de la branche.
    ⑥ TRAITEMENT — main (fabricant et jeton copiés, table, épreuves, donnees/), branche (code, note, rapports), une branche orpheline par résultat, clone, fetch des références demandées.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Des dépôts fabriqués, pas le vrai : chaque cas ne varie qu'un fait.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `tmp`.
    ⑪ TERMINAISON — Rend la main (git local).
    """
    origine, w = os.path.join(tmp, "origine.git"), os.path.join(tmp, "w")
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", origine], check=True)
    subprocess.run(["git", "init", "-q", "-b", "main", w], check=True)
    for k, v in (("user.email", "e@x"), ("user.name", "épreuve")):
        g(w, "config", k, v)
    os.makedirs(os.path.join(w, "programmes"))
    for f in ("FABRIQUER_LE_CIRCUIT_PUBLIC.py", "FORME_D_UN_JETON.py"):   # lus par LIVRER.constantes_du_fabricant
        shutil.copy(os.path.join(RACINE, "programmes", f), os.path.join(w, "programmes", f))
    table = {"CodeA": {"chemin": "tests/EPREUVE_A.py"}, "CodeB": {"chemin": "tests/EPREUVE_B.py"},
             "CodeC": {"chemin": "tests/EPREUVE_C.py"}}
    table.update(table_extra or {})
    ecrire(w, "tests/LANCEMENT_DES_EPREUVES.json", json.dumps({"epreuves_longues": table}))
    ecrire(w, "tests/EPREUVE_A.py", "import OUTIL\n")
    ecrire(w, "tests/EPREUVE_B.py", "print('B')\n")
    ecrire(w, "tests/EPREUVE_C.py", "import AIDE\n")
    ecrire(w, "programmes/AIDE.py", "import OUTIL\n")
    ecrire(w, "programmes/OUTIL.py", "# version 1\n")
    ecrire(w, "donnees/cours.csv", "valeur,date,o,h,b,c,v,source\n" + LIGNE_DE_DONNEES + "\n")
    g(w, "add", "-A")
    g(w, "commit", "-q", "-m", "main")
    g(w, "remote", "add", "origin", origine)
    g(w, "push", "-q", "origin", "main")
    g(w, "checkout", "-q", "-b", "travail-x")
    code_commit = avance_commit = fusion_commit = ""
    if not sans_commit_code:
        if fusion:   # le code naît sur une branche lot, puis une fusion l'amène (la livraison du 20-12-2026)
            g(w, "checkout", "-q", "-b", "lot", "main")
        if fusion == "reprend-le-lot":   # piège N (1.4) : main reçoit une garde APRÈS le départ du lot
            g(w, "checkout", "-q", "main")
            ecrire(w, "programmes/AIDE.py", "import OUTIL  # garde de main\n")
            g(w, "add", "-A")
            g(w, "commit", "-q", "-m", "main : garde")
            g(w, "push", "-q", "origin", "main")
            g(w, "checkout", "-q", "-B", "travail-x", "main")
            g(w, "checkout", "-q", "lot")
        ecrire(w, fichier_change, contenu_change)
        if fusion and fusion != "reprend-le-lot":   # le lot touche DEUX fichiers (la fusion diffère de ses deux parents)
            ecrire(w, "programmes/AIDE.py", "import OUTIL  # lot\n")
        g(w, "add", "-A")
        g(w, "commit", "-q", "-m", "code")
        code_commit = g(w, "rev-parse", "HEAD")
        if fusion == "reprend-le-lot":   # la fusion prend programmes/ et tests/ du lot : la garde de main est jetée
            g(w, "checkout", "-q", "travail-x")
            g(w, "merge", "-q", "--no-ff", "--no-commit", "lot")
            g(w, "checkout", "lot", "--", "programmes", "tests")
            g(w, "commit", "-q", "-m", "fusion qui reprend le lot")
            fusion_commit = g(w, "rev-parse", "HEAD")
        elif fusion:
            g(w, "checkout", "-q", "travail-x")
            # travail-x avance AUSSI dans le code : la fusion diffère alors de ses deux parents sur programmes/ et
            # tests/, et git log -- tests programmes la montre (sinon git l'élague, et l'épreuve ne mesurerait rien)
            ecrire(w, "tests/EPREUVE_B.py", "print('B2')\n")
            g(w, "add", "-A")
            g(w, "commit", "-q", "-m", "travail-x avance")
            avance_commit = g(w, "rev-parse", "HEAD")
            g(w, "merge", "-q", "--no-ff", "--no-commit", "lot")
            g(w, "commit", "-q", "-m", "fusion")
            fusion_commit = g(w, "rev-parse", "HEAD")
    note = "# Note\n\n## A JOUER SUR GITHUB\n" + "".join(f"- `{c}`\n" for c in codes_note) + "\n## Suite\n" + note_extra
    ecrire(w, "echanges/A_RELIRE.md", note)
    if rapports is None:
        rapports = {"RAPPORT_SUPERVISEUR_X.md": "superviseur R-759 : DE FOND sur {CODE}" + (" et {AVANCE}" if fusion else "")
                    + (" et {FUSION}" if cite_fusion else "") + "\n"}
    for nom, texte in rapports.items():
        ecrire(w, f"echanges/{nom}", texte.replace("{CODE}", code_commit).replace("{AVANCE}", avance_commit)
                                                .replace("{FUSION}", fusion_commit))
    g(w, "add", "-A")
    g(w, "commit", "-q", "-m", "note")
    pointe = g(w, "rev-parse", "HEAD")
    relue = pointe
    if relu:   # le RELU de Cowork, la forme que INSTALLER.juger_le_relu exige
        ecrire(w, "echanges/RELU.md", "RELU PAR : Cowork\nbase relue : %s\n\n## VERDICT : DÉPLOYABLE\n\npointe relue %s\n"
               % (g(w, "rev-parse", "main"), relue))
        g(w, "add", "-A")
        subprocess.run(["git", "-C", w, "-c", "user.name=Cowork", "-c", "user.email=cowork@local", "commit", "-q", "-m",
                        "RELU"], check=True, capture_output=True)
    if note_apres_relu is not None:
        ecrire(w, "echanges/A_RELIRE.md", note_apres_relu)
        g(w, "add", "-A")
        g(w, "commit", "-q", "-m", "note apres la relecture")
    pointe = g(w, "rev-parse", "HEAD")
    g(w, "push", "-q", "origin", "travail-x")
    if resultats is None:
        resultats = [(100, c, "pointe", 0) for c in codes_note]
    for passage, code, quelle, sortie in resultats:
        g(w, "checkout", "-q", "--orphan", f"r{passage}{code}")
        g(w, "rm", "-rq", "--cached", ".")
        jouee = {"pointe": relue, "autre": "0" * 40, "main": g(w, "rev-parse", "main"), "tete": pointe}.get(quelle, quelle)
        res = {"code_epreuve": code, "pointe_jouee": jouee, "code_de_sortie": sortie}
        d = os.path.join(tmp, "res")
        shutil.rmtree(d, ignore_errors=True)
        ecrire(w, f"rapports/epreuves_longues/{passage}/{code}/RESULTAT.json",
               (bruts or {}).get((passage, code), json.dumps(res)))
        g(w, "add", f"rapports/epreuves_longues/{passage}/{code}/RESULTAT.json")
        g(w, "commit", "-q", "-m", "res")
        g(w, "push", "-q", "origin", f"HEAD:refs/heads/epreuves-longues/{passage}/{code}")
        g(w, "checkout", "-q", "-f", "travail-x")
    if apres:   # un commit APRÈS la série (le RELU de Cowork sur travail-temoin, 19-12-2026 : b8114d82a sur 9cabc7eba)
        for chemin, texte in apres.items():
            ecrire(w, chemin, texte)
        g(w, "add", *apres)
        g(w, "commit", "-q", "-m", "apres la serie")
        g(w, "push", "-q", "origin", "travail-x")
        pointe = g(w, "rev-parse", "HEAD")
    clone = os.path.join(tmp, "clone")
    subprocess.run(["git", "clone", "-q", origine, clone], check=True)
    if refspec_etroit:
        g(clone, "config", "remote.origin.fetch", "+refs/heads/main:refs/remotes/origin/main")
    for ref in refs_effacees:
        g(clone, "update-ref", "-d", f"refs/remotes/origin/epreuves-longues/{ref}")
    for ref in refs_locales:
        g(clone, "fetch", "-q", "origin", f"+refs/heads/epreuves-longues/{ref}:refs/remotes/origin/epreuves-longues/{ref}")
    return clone, pointe


def apres_le_clone(tmp, clone, fichiers, resultats=()):
    """Pousser des commits sur travail-x APRÈS la fabrication du clone, puis des résultats joués sur la nouvelle pointe.

    ① RÔLE — Fabriquer les deux faux verts du superviseur R-759 du 19-12-2026 (scénarios /tmp/sup-scripts/scen.py).
    ② CONTEXTE D'APPEL — Les mondes des épreuves de C2 dans `main`.
    ③ ENTRÉE — `tmp` (le dossier de `monde`) · `clone` · `fichiers` : dict chemin → texte, commités en UN commit ·
      `resultats` : (passage, code) joués sur la pointe obtenue, code de sortie 0.
    ④ CONDITIONS D'ENTRÉE — `monde` a tourné dans `tmp`.
    ⑤ SORTIE — UNE valeur : la nouvelle pointe de travail-x.
    ⑥ TRAITEMENT — Commit et poussée dans le dépôt de travail ; pour chaque résultat, une branche orpheline poussée au
      distant, puis récupérée dans le clone AVEC destination (le clone du superviseur l'avait).
    ⑦ UNITÉ — Numéros de passage.
    ⑧ POURQUOI — Cas 1 : série jouée après la pointe relue ; cas 2 : clone au refspec étroit, code poussé après le
      RELU. Le contrôle rendait 0, INSTALLER refusait.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `tmp`.
    ⑪ TERMINAISON — Rend la main (git local).
    """
    w = os.path.join(tmp, "w")
    g(w, "checkout", "-q", "-f", "travail-x")
    for chemin, texte in fichiers.items():
        ecrire(w, chemin, texte)
    g(w, "add", "-A")
    g(w, "commit", "-q", "-m", "apres le clone")
    g(w, "push", "-q", "origin", "travail-x")
    pointe = g(w, "rev-parse", "HEAD")
    for passage, code in resultats:
        g(w, "checkout", "-q", "--orphan", f"r{passage}{code}")
        g(w, "rm", "-rq", "--cached", ".")
        ecrire(w, f"rapports/epreuves_longues/{passage}/{code}/RESULTAT.json",
               json.dumps({"code_epreuve": code, "pointe_jouee": pointe, "code_de_sortie": 0}))
        g(w, "add", f"rapports/epreuves_longues/{passage}/{code}/RESULTAT.json")
        g(w, "commit", "-q", "-m", "res")
        g(w, "push", "-q", "origin", f"HEAD:refs/heads/epreuves-longues/{passage}/{code}")
        g(w, "checkout", "-q", "-f", "travail-x")
        g(clone, "fetch", "-q", "origin", f"+refs/heads/epreuves-longues/{passage}/{code}:"
                                          f"refs/remotes/origin/epreuves-longues/{passage}/{code}")
    return pointe


def cas_1_du_superviseur(tmp):
    """Faux vert n° 1 du superviseur : note retouchée APRÈS le RELU, série 101 jouée sur ce commit.

    ① RÔLE — Monde du cas 1 (/tmp/sup-scripts/scen.py « serie_apres_relue »).
    ② CONTEXTE D'APPEL — `main`, par `avec`.
    ③ ENTRÉE — `tmp`.
    ④ CONDITIONS D'ENTRÉE — Faux gh posé.
    ⑤ SORTIE — DEUX valeurs : le clone, la pointe.
    ⑥ TRAITEMENT — `monde` (série 100 jouée ailleurs, RELU sur la note, refspec étroit, références 100 effacées) ;
      note retouchée et série 101 jouée sur ce commit (`apres_le_clone`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — L'ancien C2 jugeait contre la pointe : VERT ; INSTALLER : « aucune preuve GitHub pour CodeA sur le
      code relu ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `tmp`.
    ⑪ TERMINAISON — Rend la main.
    """
    clone, _ = monde(tmp, resultats=[(100, "CodeA", "autre", 0), (100, "CodeB", "autre", 0)], refspec_etroit=True,
                     refs_effacees=("100/CodeA", "100/CodeB"))
    note = open(os.path.join(tmp, "w", "echanges", "A_RELIRE.md"), encoding="utf-8").read()
    return clone, apres_le_clone(tmp, clone, {"echanges/A_RELIRE.md": note + "\nprécision ajoutée après la relecture\n"},
                                 resultats=((101, "CodeA"), (101, "CodeB")))


def cas_2_du_superviseur(tmp):
    """Faux vert n° 2 du superviseur : clone au refspec étroit, code poussé après le RELU, série 101 rejouée dessus.

    ① RÔLE — Monde du cas 2 (/tmp/sup-scripts/scen.py « refspec_etroit »).
    ② CONTEXTE D'APPEL — `main`, par `avec`.
    ③ ENTRÉE — `tmp`.
    ④ CONDITIONS D'ENTRÉE — Faux gh posé.
    ⑤ SORTIE — DEUX valeurs : le clone, la pointe.
    ⑥ TRAITEMENT — `monde` (série 100 sur la pointe relue, refspec étroit) ; commit de code puis rapport ; série 101
      jouée sur la nouvelle pointe et récupérée ; références 100 effacées.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — origin/travail-x du clone restait à l'ancienne pointe : C11 VERT ; INSTALLER : « 1 fichier(s)
      changé(s) depuis la pointe relue ».
    ⑨ CE QUI CLOCHE — Le code et le rapport sont en UN commit ici (deux chez le superviseur) : le rapport cite le
      commit de code par un sha qui n'existe pas encore, C9 n'est pas joué sur ce monde.
    ⑩ EFFET — Écrit sous `tmp`.
    ⑪ TERMINAISON — Rend la main.
    """
    clone, _ = monde(tmp, refspec_etroit=True)
    pointe = apres_le_clone(tmp, clone, {"programmes/OUTIL.py": "# version 3 apres la relecture\n"},
                            resultats=((101, "CodeA"), (101, "CodeB")))
    for ref in ("100/CodeA", "100/CodeB"):
        g(clone, "update-ref", "-d", f"refs/remotes/origin/epreuves-longues/{ref}")
    return clone, pointe


def refspec_etroit_seul(tmp):
    """Clone au refspec étroit, série sur la pointe relue, puis du code poussé après le clone, sans nouvelle série.

    ① RÔLE — Isoler le défaut de la référence locale non rafraîchie (seul `lire_le_distant` peut le voir).
    ② CONTEXTE D'APPEL — `main`, par `avec`.
    ③ ENTRÉE — `tmp`.
    ④ CONDITIONS D'ENTRÉE — Faux gh posé.
    ⑤ SORTIE — DEUX valeurs : le clone, la pointe.
    ⑥ TRAITEMENT — `monde(refspec_etroit=True)` puis `apres_le_clone` avec un changement de code.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Sans la mise à jour de origin/travail-x, juger_le_relu lit l'ancienne pointe et accepte, et
      prouver_les_epreuves accepte la série jouée sur la pointe relue : le seul rempart est le fetch avec destination.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `tmp`.
    ⑪ TERMINAISON — Rend la main.
    """
    clone, _ = monde(tmp, refspec_etroit=True)
    return clone, apres_le_clone(tmp, clone, {"programmes/OUTIL.py": "# version 3 apres la relecture\n"})


def dire(nom, ok, detail=""):
    """Afficher et compter une épreuve.

    ① RÔLE — Afficher et compter une épreuve.
    ② CONTEXTE D'APPEL — Partout.
    ③ ENTRÉE — `nom`, `ok`, `detail`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — Incrémente BILAN ; imprime.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Imprime.
    ⑪ TERMINAISON — Rend la main.
    """
    BILAN["OK" if ok else "ÉCHEC"] += 1
    print(f"{'OK' if ok else 'ÉCHEC'} {nom} — {detail[:240] if ok else detail[:1800]}")


def jouer_controle(m, nom, clone, branche="travail-x", maintenant=None, fenetre=120):
    """Jouer UN contrôle comme `controler` le ferait.

    ① RÔLE — Jouer UN contrôle comme `controler` le ferait.
    ② CONTEXTE D'APPEL — `epreuve`.
    ③ ENTRÉE — `m` (module), `nom` (« C2 »…), `clone`, `branche`, `maintenant`, `fenetre`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : statut, texte.
    ⑥ TRAITEMENT — lire_le_distant ; C2 d'abord (il remplit la série et les codes) ; puis le contrôle demandé par `jouer`.
    ⑦ UNITÉ — Minutes (fenêtre).
    ⑧ POURQUOI — C5 et C12 dépendent de C2, comme dans le programme.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ceux du contrôle.
    ⑪ TERMINAISON — Rend la main.
    """
    d = m.lire_le_distant(clone, branche)
    s2 = m.jouer("C2", m.serie_retenue, clone, d)
    if nom == "C2":
        return s2[1], s2[2]
    maintenant = maintenant or datetime.datetime(2026, 12, 19, 13, 0, tzinfo=m.PARIS)
    f = {"C3": (m.controle_c3, ()), "C4": (m.controle_c4, (maintenant, fenetre)), "C5": (m.controle_c5, ()),
         "C7": (m.controle_c7, ()), "C8": (m.controle_c8, ()), "C9": (m.controle_c9, ()),
         "C12": (m.controle_c12, ())}[nom]
    _, s, t = m.jouer(nom, f[0], clone, d, *f[1])
    return s, t


def deux_fusions_meme_fichier():
    """C9 — une fusion non citée ne se couvre pas par le patch-id d'une autre fusion citée (cassure 4.1, tour 4).

    ① RÔLE — Garder « pas de patch-id pour une fusion » (patch_id).
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — git installé.
    ⑤ SORTIE — Rien ; lignes OK / ÉCHEC par `dire`.
      [rend: rien]
    ⑥ TRAITEMENT — Un dépôt jetable : deux fusions À CONFLIT sur programmes/L.py ; la seconde ajoute une ligne. Un
      rapport cite tous les commits sauf la seconde fusion. controle_c9 doit rendre ROUGE en la nommant ; sous le
      sabotage qui rend le patch-id aux fusions, il rend VERT (le sabotage mord).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Piège T du superviseur R-759 du 20-12-2026, tour 4 : « pid b5359c06f: eecc1baba9a61b4e / pid
      1f2344055: eecc1baba9a61b4e », C9 vert sur une fusion non citée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Dossier temporaire effacé.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    t = tempfile.mkdtemp(prefix="epreuve_C9_pid_")
    try:
        w = os.path.join(t, "w")
        subprocess.run(["git", "init", "-q", "-b", "main", w], check=True)
        for k, v in (("user.email", "e@x"), ("user.name", "épreuve")):
            g(w, "config", k, v)
        ecrire(w, "programmes/L.py", "x = 0\n")
        g(w, "add", "-A"); g(w, "commit", "-q", "-m", "base")
        base = g(w, "rev-parse", "HEAD")
        cites = []

        def fusion_a_conflit(nom, ajout):
            """Deux côtés changent la même ligne ; la fusion tranche (et ajoute `ajout`). Rend le sha de la fusion."""
            g(w, "checkout", "-q", "-b", nom + "a"); ecrire(w, "programmes/L.py", f"x = '{nom}a'\n")
            g(w, "commit", "-qam", nom + "a"); cites.append(g(w, "rev-parse", "HEAD"))
            g(w, "checkout", "-q", "main"); ecrire(w, "programmes/L.py", f"x = '{nom}b'\n")
            g(w, "commit", "-qam", nom + "b"); cites.append(g(w, "rev-parse", "HEAD"))
            subprocess.run(["git", "-C", w, "merge", "-q", "--no-commit", nom + "a"], capture_output=True)
            ecrire(w, "programmes/L.py", f"x = '{nom}c'\n" + ajout)
            g(w, "add", "-A"); g(w, "commit", "-q", "-m", "fusion " + nom)
            return g(w, "rev-parse", "HEAD")
        m1 = fusion_a_conflit("m1", "")
        m2 = fusion_a_conflit("m2", "import os  # jamais relu\n")
        ecrire(w, "echanges/RAPPORT_SUPERVISEUR_X.md", "DE FOND sur " + " ".join(cites + [m1]) + "\n")
        g(w, "add", "-A"); g(w, "commit", "-q", "-m", "rapport")
        d = {"base": base, "pointe": g(w, "rev-parse", "HEAD")}
        for nom, prog, attendu in (("rouge", charger(), "ROUGE"),
                                   ("sabotage mord", charger([('    if len(git_ok(racine, "rev-list", "--parents", "-n", "1", sha).split()) != 2:',
                                                               '    if False:')]), "VERT")):
            try:
                t_ = prog.controle_c9(w, d)
                rendu = "VERT"
            except prog.Rouge as e:
                rendu, t_ = "ROUGE", str(e)
            dire(f"C9-deux-fusions {nom}", rendu == attendu and (attendu == "VERT" or m2[:9] in str(t_)),
                 f"attendu {attendu}, rendu {rendu} : {t_}")
    except Exception as e:  # noqa: BLE001
        dire("C9-deux-fusions", False, f"{type(e).__name__} {e}")
    finally:
        shutil.rmtree(t, ignore_errors=True)


def epreuve(nom_ctl, vert, rouge, sabotage, sabot_sur="rouge", attendu_rouge="ROUGE", **options):
    """Cas vert, cas rouge, sabotage qui mord, pour un contrôle.

    ① RÔLE — Cas vert, cas rouge, sabotage qui mord, pour un contrôle.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `nom_ctl` (« C2-pointe-exacte » : le contrôle est avant le tiret), `vert`, `rouge` : fonctions (tmp) → clone, `sabotage` : remplacements, `attendu_rouge` : le statut du second cas (« AVERTI » pour ce qui avertit sans refuser, A-1680), `options`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — Trois mondes neufs ; VERT attendu, ROUGE attendu, puis, sous le programme saboté, le cas rouge doit rendre autre chose que ROUGE (`sabot_sur` « rouge ») ou le cas vert autre chose que VERT (`sabot_sur` « vert » : un sabotage qui REMET un faux rouge).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731 : une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Dossiers temporaires effacés.
    ⑪ TERMINAISON — Rend la main.
    """
    m = charger()
    for cas, fabrique, attendu in (("vert", vert, "VERT"), ("rouge", rouge, attendu_rouge)):
        tmp = tempfile.mkdtemp(prefix=f"epreuve_{nom_ctl}_{cas}_")
        try:
            clone = fabrique(tmp)
            s, t = jouer_controle(m, nom_ctl.split("-")[0], clone, **options)
            dire(f"{nom_ctl} {cas}", s == attendu, f"attendu {attendu}, rendu {s} : {t}")
        except Exception as e:  # noqa: BLE001
            dire(f"{nom_ctl} {cas}", False, f"{type(e).__name__} {e}")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    tmp = tempfile.mkdtemp(prefix=f"epreuve_{nom_ctl}_sabot_")
    try:
        ms = charger(sabotage)
        clone = (rouge if sabot_sur == "rouge" else vert)(tmp)
        s, t = jouer_controle(ms, nom_ctl.split("-")[0], clone, **options)
        mord = s != attendu_rouge if sabot_sur == "rouge" else s != "VERT"
        dire(f"{nom_ctl} sabotage mord", mord, f"sous sabotage, le cas {sabot_sur} rend {s} (l'épreuve le verrait) : {t}")
    except Exception as e:  # noqa: BLE001
        dire(f"{nom_ctl} sabotage mord", False, f"{type(e).__name__} {e}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def calme(tmp, **k):
    """Poser un faux gh.

    ① RÔLE — Poser un faux gh.
    ② CONTEXTE D'APPEL — `avec`, `main`.
    ③ ENTRÉE — `tmp`, options de `reponses_calmes`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — faux_gh(reponses_calmes(...)).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Voir `faux_gh`.
    ⑪ TERMINAISON — Rend la main.
    """
    faux_gh(tmp, reponses_calmes(**k))


def avec(fabrique_monde, **gh):
    """Composer faux gh et monde.

    ① RÔLE — Composer faux gh et monde.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `fabrique_monde` : (tmp) → (clone, pointe) · `gh` : options du faux gh.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une fonction (tmp) → clone.
    ⑥ TRAITEMENT — Fermeture.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
    """
    def f(tmp):
        """La fonction rendue par `avec`.

        ① RÔLE — La fonction rendue par `avec`.
        ② CONTEXTE D'APPEL — `epreuve`.
        ③ ENTRÉE — `tmp`.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le clone.
        ⑥ TRAITEMENT — calme puis monde.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit sous tmp.
        ⑪ TERMINAISON — Rend la main.
        """
        calme(tmp, **gh)
        return fabrique_monde(tmp)[0]
    return f


def adaptateur(remplacements=()):
    """Charger l'adaptateur de l'outil de planification, éventuellement saboté, avec ses lectures remplacées.

    ① RÔLE — Charger l'adaptateur de l'outil de planification, éventuellement saboté, avec ses lectures remplacées.
    ② CONTEXTE D'APPEL — `epreuve_du_branchement`.
    ③ ENTRÉE — `remplacements`.
    ④ CONDITIONS D'ENTRÉE — Chaque ancien figure une fois.
    ⑤ SORTIE — UNE valeur : le module.
    ⑥ TRAITEMENT — exec du texte ; roles, existe, marques_en_cours et E remplacés par des réponses fixées.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Éprouver le BRANCHEMENT à l'outil de planification (R-775 ①) sans dépôt ni réseau.
    ⑨ CE QUI CLOCHE — Les lectures de l'adaptateur ne sont pas éprouvées ici (elles le sont par tests/EPREUVES_DU_PROGRAMME_DE_PILOTAGE_Mer_25-11-2026.py).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
    """
    chemin = os.path.join(RACINE, "programmes", "ADAPTATEUR_PILOTAGE_CAC40.py")
    src = open(chemin, encoding="utf-8").read()
    for ancien, nouveau in remplacements:
        assert src.count(ancien) == 1, f"sabotage introuvable ou ambigu : {ancien[:60]}"
        src = src.replace(ancien, nouveau)
    m = types.ModuleType("adaptateur_sous_epreuve")
    m.__file__ = chemin
    exec(compile(src, chemin, "exec"), m.__dict__)
    m.roles = lambda planning: {}
    m.existe = lambda depot, b: True
    m.marques_en_cours = lambda depot, b: []
    m.E = types.SimpleNamespace(resultats_github=lambda depot: ({}, None), faits_d_une_branche=lambda *a: {"pointe": "abc"},
                                git=lambda *a: "", ranger=None, PUBLIC_PAR_DEFAUT=PUBLIC)
    return m


def epreuve_du_branchement():
    """Le contrôle est ajouté à une étape DÉPLOYABLE, pas à une étape À RELIRE ; le sabotage mord.

    ① RÔLE — Le contrôle est ajouté à une étape DÉPLOYABLE, pas à une étape À RELIRE ; le sabotage mord.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — Trois cas sur `adaptateur`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Demande de Jean-Luc du 19-12-2026 à 12h54 : « surtout danl'outil de planification ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Imprime.
    ⑪ TERMINAISON — Rend la main.
    """
    planning = {"etapes": {"INS": {"preuve": "branche:travail-x", "libelle": "installer", "ressource": "agents",
                                   "etat": ""}}}
    for nom, etat, attendu, sabot in (("DÉPLOYABLE → contrôle ajouté", "DÉPLOYABLE", True, ()),
                                      ("À RELIRE → pas de contrôle", "À RELIRE", False, ()),
                                      ("sabotage mord (bloc retiré)", "DÉPLOYABLE", False,
                                       [('        if etat_txt == "DÉPLOYABLE":\n', '        if False:\n')])):
        try:
            m = adaptateur(sabot)
            m.E.ranger = lambda faits, etat=etat: (etat, "action")
            m.observer(planning, "/x", {"depot": "/depot"})
            vus = [c for c in m.CONTROLES_DU_PASSAGE if c[0] == "avant d'installer INS"]
            ok = bool(vus) and vus[0][1][2].endswith("CONTROLER_AVANT_D_INSTALLER.py") and vus[0][1][3:] == [
                "travail-x", "--racine=/depot"]
            dire(f"branchement {nom}", ok == attendu, str(m.CONTROLES_DU_PASSAGE))
        except Exception as e:  # noqa: BLE001
            dire(f"branchement {nom}", False, f"{type(e).__name__} {e}")


def epreuve_avec_l_installeur():
    """Le VRAI INSTALLER lance le VRAI contrôle : installe, avertit, refuse, déroge, et survit à un contrôle cassé.

    ① RÔLE — Prouver que les deux programmes se comprennent (forme des lignes, codes, gestes), sans faux intermédiaire.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien ; lignes OK / ÉCHEC par `dire`.
      [rend: rien]
    ⑥ TRAITEMENT — Par cas, un `monde` où CodeA, CodeB et le calibrage de k sont verts ; le BACKLOG de main porte A-9002, une
      dérogation à la forme exacte pour C9 et travail-x. INSTALLER est lancé dans le clone ; on regarde le code et la pointe de main au distant. Il n'y a
      pas de dépôt public ici : une installation réussie rend donc 4 (« public en retard »), main étant poussée.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décision de Jean-Luc du 28-12-2026 à 23h40 (A-1680). Les gardes d'INSTALLER sont sabotées une par une dans
      tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py (CAa à DEj), avec un faux contrôle ; ici, le dernier cas casse le
      vrai contrôle, puis lance l'INSTALLER d'un dossier où il est réparé : le geste affiché par INSTALLER.
    ⑨ CE QUI CLOCHE — La republication n'est pas jouée ici.
    ⑩ EFFET — Dossiers temporaires effacés ; variables LIVRER_GH et LIVRER_REPO_PUBLIC changées (`faux_gh`).
    ⑪ TERMINAISON — Rend la main ; chaque lancement est borné à 300 s.
      [sort: non]
    """
    prive = dict(LIVRER_REPO_PRIVE="faux/prive", LIVRER_DEPOT_PUBLIC="/nulle/part/public.git", GIT_AUTHOR_NAME="Claude",
                 GIT_AUTHOR_EMAIL="c@x", GIT_COMMITTER_NAME="Claude", GIT_COMMITTER_EMAIL="c@x")   # pour INSTALLER seul :
    # dans l'environnement du processus, ce nom passerait devant « Cowork » pour l'auteur du RELU fabriqué par `monde`
    sans_rapport = {"rapports": {"RAPPORT_SUPERVISEUR_X.md": "rien\n"}}
    anciens = {"resultats": [(90, "CodeA", "autre", 0)] + [(100, c, "pointe", 0) for c in ("CodeA", "CodeB", K)]}
    tourne = [{"id": 1, "status": "in_progress", "event": "schedule", "created_at": "2026-12-19T11:40:00Z"}]
    deroge = ["--derogation=C9:A-9002"]
    cas = (("tout vert → installé", {}, {"crons": ()}, [], 4, "ÉTAPE 0 — contrôle d'avant installation (R-775) : réussi"),
           ("circuit prévu et anciens résultats → averti, installé", anciens, {"crons": ("* * * * *",)}, [], 4,
            "C4, C5 avec AVERTISSEMENT"),
           ("C9 rouge → refusé, geste dit", sans_rapport, {"crons": ()}, [], 1, "À FAIRE : faire juger les commits"),
           ("C9 rouge et dérogation → installé, écrit", sans_rapport, {"crons": ()}, deroge, 4, "DÉROGATION : C9"),
           ("circuit qui tourne → réessayer", {}, {"crons": (), "passages_circuit": tourne}, [], 3, "attendre la fin du circuit"),
           ("GitHub muet pour les passages → réessayer, geste juste", {}, None, [], 3, "À FAIRE : GitHub ne répond pas"),
           ("contrôle cassé → refusé, puis réparé → installé", {}, {"crons": ()}, None, 1, "/tmp/version_relue/programmes"))
    for nom, options, gh, args, attendu, dit in cas:
        tmp = tempfile.mkdtemp(prefix="epreuve_installeur_")
        try:
            reponses = reponses_calmes(**(gh or {})) if gh is not None else {}
            for depot in (PUBLIC, "faux/prive") if gh is not None else ():
                reponses[f"repos/{depot}/actions/runs?status="] = {"total_count": 0, "workflow_runs": []}
            faux_gh(tmp, reponses)
            clone, _ = monde(tmp, codes_note=("CodeA", "CodeB", K), table_extra={K: {"chemin": "tests/EPREUVE_B.py"}}, **options)
            w = os.path.join(tmp, "w")
            g(w, "checkout", "-q", "-f", "main")
            ecrire(w, "BACKLOG_DECISIONS.md", "| A-9002 | **DÉROGATION C9 travail-x** | 28-12-2026 |\n")
            g(w, "add", "BACKLOG_DECISIONS.md")
            g(w, "commit", "-q", "-m", "BACKLOG")
            g(w, "push", "-q", "origin", "main")
            g(clone, "pull", "-q", "--ff-only")
            avant = g(clone, "ls-remote", "origin", "refs/heads/main").split()[0]
            dossier = os.path.join(RACINE, "programmes")
            if args is None:
                dossier = os.path.join(tmp, "casse")
                shutil.copytree(os.path.join(RACINE, "programmes"), dossier, ignore=shutil.ignore_patterns("__pycache__"))
                open(os.path.join(dossier, "CONTROLER_AVANT_D_INSTALLER.py"), "w").write("raise RuntimeError('casse')\n")

            def installer(d):
                """Lance INSTALLER du dossier `d` ; rend (code, sortie, main a bougé). [rend: 3] [sort: non]"""
                p = subprocess.run([sys.executable, "-B", os.path.join(d, "INSTALLER.py"), "travail-x"] + (args or []), cwd=clone,
                                   capture_output=True, text=True, timeout=300, env=dict(os.environ, **prive))
                return p.returncode, p.stdout + p.stderr, g(clone, "ls-remote", "origin", "refs/heads/main").split()[0] != avant
            code, sortie, bouge = installer(dossier)
            ok = code == attendu and dit in sortie and bouge == (attendu == 4)
            if args:
                ok = ok and "DÉROGATION : C9" in g(clone, "log", "-1", "--format=%B", "origin/main")
            if args is None:
                code2, sortie2, bouge2 = installer(os.path.join(RACINE, "programmes"))
                ok = ok and code2 == 4 and bouge2
            dire(f"INSTALLER réel : {nom}", ok, f"code {code}, main {'bougée' if bouge else 'intacte'}" + ("" if ok else sortie[-1500:]))
        except Exception as e:  # noqa: BLE001
            dire(f"INSTALLER réel : {nom}", False, f"{type(e).__name__} {e}")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


def main():
    """Jouer toutes les épreuves et rendre le bilan.

    ① RÔLE — Jouer toutes les épreuves et rendre le bilan.
    ② CONTEXTE D'APPEL — Ligne de commande.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0 si tout est OK, 1 sinon.
    ⑥ TRAITEMENT — C2 (et ses variantes, dont les deux faux verts du superviseur R-759 du 19-12-2026, N1, et
      BQ1 du superviseur du 20-12-2026 : C2-BQ1 ; N1 du 3e tour : C2-N1-illisible), C12 (dont BQ2 du 20-12-2026 :
      C12-BQ2, C12-BQ2-regle-installer ; N2 du 3e tour : C12-N2-sortie-false, C12-N2-illisible),
      C5, C3, C4 (et le retard), C7, C8, C9, la ligne de commande (dont N4), tout vert, le branchement, C4-tourne et C5-disque (A-1680), le vrai INSTALLER
      avec le vrai contrôle (`epreuve_avec_l_installeur`). C6 et C11,
      retirés du programme le 20-12-2026, n'ont plus d'épreuve ; le cas de C11 est rejoué par C2-note-relue.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir le module.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Imprime ; dossiers temporaires.
    ⑪ TERMINAISON — Rend la main.
    """
    # C2 et les deux appels à INSTALLER (superviseur R-759 du 19-12-2026, « ARRÊTER ET SIMPLIFIER ») : chaque monde
    # porte un RELU de Cowork (`monde`, relu=True) ; « pointe » dans un résultat = la pointe RELUE.
    appel_retire = ('        prouves = I.prouver_les_epreuves(racine, relue)\n',
                    '        prouves = [(c, 100) for c in codes]\n')
    contre_la_pointe = ('        prouves = I.prouver_les_epreuves(racine, relue)\n',
                        '        prouves = I.prouver_les_epreuves(racine, d["pointe"])\n')
    fetch_sans_destination = [('f"+refs/heads/{branche}:refs/remotes/origin/{branche}")', 'f"refs/heads/{branche}")'),
                              ("        if lue != distante:\n", "        if False:\n")]
    # C2 — plusieurs envois du MÊME code → VERT (A-1617 : sept envois le 22-12-2026) ; rouge : un seul des envois porte un
    # autre code ; sabotage : la preuve par INSTALLER retirée → faux vert
    deux_envois = [(100, "CodeA", "pointe", 0), (101, "CodeB", "pointe", 0)]
    epreuve("C2", avec(lambda t: monde(t, resultats=deux_envois)),
            avec(lambda t: monde(t, resultats=[(100, "CodeA", "pointe", 0), (101, "CodeB", "autre", 0)])),
            [appel_retire])
    # C2-un-seul-envoi — le cas ordinaire reste VERT, et un envoi refusé (aucun résultat pour CodeB, l'incident du
    # 19-12-2026 à 12h36) reste ROUGE ; même sabotage. Sabotage inverse : la règle « une seule série » remise → le faux
    # rouge du 22-12-2026 revient sur deux envois du même code
    epreuve("C2-un-seul-envoi", avec(lambda t: monde(t)),
            avec(lambda t: monde(t, resultats=[(100, "CodeA", "pointe", 0)])), [appel_retire])
    epreuve("C2-regle-du-compte", avec(lambda t: monde(t, resultats=deux_envois)),
            avec(lambda t: monde(t, resultats=[(100, "CodeA", "pointe", 0), (101, "CodeB", "pointe", 2)])),
            [('    d["series"] = passages\n',
              '    d["series"] = passages\n    if len(passages) > 1:\n        raise Rouge("plusieurs séries")\n')],
            sabot_sur="vert")
    # C2-relu — rouge : aucun RELU (INSTALLER.juger_le_relu refuse) ; sabotage : l'appel à juger_le_relu retiré
    epreuve("C2-relu", avec(lambda t: monde(t)), avec(lambda t: monde(t, relu=False)),
            [('        relue = I.juger_le_relu(racine, d["branche"])\n', '        relue = d["pointe"]\n')])
    # C2-rouge-de-sortie — rouge : une épreuve rouge dans la série ; sabotage : l'appel à prouver_les_epreuves retiré
    epreuve("C2-rouge-de-sortie", avec(lambda t: monde(t)),
            avec(lambda t: monde(t, resultats=[(100, "CodeA", "pointe", 0), (100, "CodeB", "pointe", 2)])),
            [appel_retire])
    # C2-pointe-exacte — rouge : CodeB joué sur une autre pointe ; même sabotage
    epreuve("C2-pointe-exacte", avec(lambda t: monde(t)),
            avec(lambda t: monde(t, resultats=[(100, "CodeA", "pointe", 0), (100, "CodeB", "autre", 0)])),
            [appel_retire])
    # C2-meme-code — le vrai cas du 19-12-2026 à 14h42 : un commit qui ne touche que echanges/ après la relecture →
    # VERT ; rouge : le commit d'après touche du code ; sabotage : les deux appels à INSTALLER retirés
    sans_code = {"echanges/APRES_LA_SERIE.md": "note ajoutée après la série\n"}
    epreuve("C2-meme-code", avec(lambda t: monde(t, apres=sans_code)),
            avec(lambda t: monde(t, apres={"programmes/OUTIL.py": "# version 3\n"})),
            [('        relue = I.juger_le_relu(racine, d["branche"])\n', '        relue = d["pointe"]\n'), appel_retire])
    # C2-note-relue — l'ancien C11 (incident du 19-12-2026, 15h3x) : la note relue nomme CodeA et CodeB, la note de la
    # pointe ne nomme plus que CodeA, seul CodeA a été joué → INSTALLER refuse (il lit la note RELUE) ; sabotage : les
    # épreuves jugées contre la pointe → faux vert
    note_a = "# Note\n\n## A JOUER SUR GITHUB\n- `CodeA`\n\n## Suite\n"
    epreuve("C2-note-relue", avec(lambda t: monde(t, note_apres_relu=note_a)),
            avec(lambda t: monde(t, note_apres_relu=note_a, resultats=[(100, "CodeA", "pointe", 0)])),
            [contre_la_pointe])
    # Faux vert n° 1 du superviseur (cas 1) : série jouée APRÈS la pointe relue ; sabotage : retour au jugement contre
    # la pointe (l'ancien C2, ligne 310 du commit ce2ddbdf3) → le faux vert revient
    epreuve("C2-superviseur-cas-1", avec(lambda t: monde(t)), avec(cas_1_du_superviseur), [contre_la_pointe])
    # Faux vert n° 2 du superviseur (cas 2) : refspec étroit, code poussé après le RELU, série rejouée dessus ;
    # sabotage : fetch sans destination ET jugement contre la pointe (l'ancien C2 et l'ancien C11) → le faux vert revient
    epreuve("C2-superviseur-cas-2", avec(lambda t: monde(t)), avec(cas_2_du_superviseur),
            fetch_sans_destination + [contre_la_pointe])
    # Le défaut du cas 2 isolé : seul le fetch avec destination le voit ; sabotage : fetch sans destination
    epreuve("C2-refspec-etroit", avec(lambda t: monde(t, refspec_etroit=True)), avec(refspec_etroit_seul),
            fetch_sans_destination)
    # C2-clone-en-retard — un passage plus récent (101, CodeB rouge, joué sur la pointe relue) existe au distant et pas
    # dans le clone → ROUGE avec la commande ; sabotage : `manquants_au_clone` retiré → prouver ne voit que 100 → VERT
    epreuve("C2-clone-en-retard", avec(lambda t: monde(t)),
            avec(lambda t: monde(t, resultats=[(100, "CodeA", "pointe", 0), (100, "CodeB", "pointe", 0),
                                               (101, "CodeB", "pointe", 2)], refs_effacees=("101/CodeB",))),
            [("    manquent = manquants_au_clone(racine, d, codes, relue)\n", "    manquent = []\n")])
    # C2-BQ1 (superviseur R-759 du 20-12-2026, /tmp/sup2-scripts/boucle.py) — série 100 verte sur la pointe relue ; un
    # passage 101 de CodeA joué APRÈS, sur main (ancêtre de la pointe relue, autre code), absent du clone. INSTALLER le
    # rejette (meme_code faux) : C2 ne doit pas l'exiger (sinon C2 l'exige, C5 le dit ancien : boucle). Vert attendu ;
    # rouge : le cas C2-clone-en-retard ; sabotage : retour au filtre « ancêtre » → le faux rouge (la boucle) revient.
    bq1 = avec(lambda t: monde(t, resultats=[(100, "CodeA", "pointe", 0), (100, "CodeB", "pointe", 0),
                                            (101, "CodeA", "main", 0)], refs_effacees=("101/CodeA",)))
    epreuve("C2-BQ1", bq1,
            avec(lambda t: monde(t, resultats=[(100, "CodeA", "pointe", 0), (100, "CodeB", "pointe", 0),
                                               (101, "CodeB", "pointe", 2)], refs_effacees=("101/CodeB",))),
            [("I.meme_code(racine, jouee, relue)",
              'L.git(racine, "merge-base", "--is-ancestor", jouee, relue).returncode == 0')], sabot_sur="vert")
    tmp = tempfile.mkdtemp(prefix="epreuve_bq1_c5_")
    try:   # la boucle elle-même : sur le monde BQ1, C2 ET C5 sont verts du premier coup
        clone = bq1(tmp)
        s2, t2 = jouer_controle(charger(), "C2", clone)
        s5, t5 = jouer_controle(charger(), "C5", clone)
        dire("C2-BQ1 pas de boucle : C2 et C5 verts", s2 == "VERT" and s5 == "VERT", f"C2 {s2} {t2} | C5 {s5} {t5}")
    except Exception as e:  # noqa: BLE001
        dire("C2-BQ1 pas de boucle : C2 et C5 verts", False, f"{type(e).__name__} {e}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    # C2-N1-illisible (superviseur R-759 du 20-12-2026, 3e tour, montage boucle_illisible.py) — le monde BQ1, mais le
    # passage 101 de CodeA a un RESULTAT.json illisible (« {pas du json »), absent du clone. INSTALLER ne retient pas
    # un illisible : C2 ne doit pas l'exiger (sinon C2 l'exige, C5 le dit ancien, C2 l'exige : boucle).
    # Vert attendu ; rouge : le cas C2-clone-en-retard ; sabotage : « toujours = True » rétabli → le faux rouge revient.
    n1_illisible = avec(lambda t: monde(t, resultats=[(100, "CodeA", "pointe", 0), (100, "CodeB", "pointe", 0),
                                                      (101, "CodeA", "main", 0)], refs_effacees=("101/CodeA",),
                                        bruts={(101, "CodeA"): "{pas du json"}))
    epreuve("C2-N1-illisible", n1_illisible,
            avec(lambda t: monde(t, resultats=[(100, "CodeA", "pointe", 0), (100, "CodeB", "pointe", 0),
                                               (101, "CodeB", "pointe", 2)], refs_effacees=("101/CodeB",))),
            [("toujours = False   # illisible", "toujours = True   # illisible")], sabot_sur="vert")
    for nom, sabot in (("C2-N1-illisible pas de boucle : C2 et C5 verts", ()),
                       ("C2-N1-illisible sabotage mord (boucle revenue)",
                        [("toujours = False   # illisible", "toujours = True   # illisible")])):
        tmp = tempfile.mkdtemp(prefix="epreuve_n1_illisible_c5_")
        try:   # la boucle elle-même : sans sabotage, C2 ET C5 verts du premier coup ; sous sabotage, C2 rouge
            clone = n1_illisible(tmp)
            s2, t2 = jouer_controle(charger(sabot), "C2", clone)
            s5, t5 = jouer_controle(charger(sabot), "C5", clone)
            ok = (s2 == "VERT" and s5 == "VERT") if not sabot else s2 != "VERT"
            dire(nom, ok, f"C2 {s2} {t2} | C5 {s5} {t5}")
        except Exception as e:  # noqa: BLE001
            dire(nom, False, f"{type(e).__name__} {e}")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    # N1 du superviseur — le fetch de C2 ne crée aucune référence de résultats : un passage plus récent joué ailleurs
    # (101/CodeA, « autre ») est récupéré pour être lu, puis écarté ; sa référence ne doit pas apparaître dans le clone
    for nom, sabot in (("C2-N1 aucune référence créée", ()),
                       ("C2-N1 sabotage mord (--refmap= retiré)", [('"fetch", "-q", "--no-tags", "--refmap=", "origin",\n           *sorted(',
                                                                     '"fetch", "-q", "--no-tags", "origin",\n           *sorted(')])):
        tmp = tempfile.mkdtemp(prefix="epreuve_n1_")
        try:
            calme(tmp)
            clone, _ = monde(tmp, resultats=[(90, "CodeA", "autre", 0), (100, "CodeA", "pointe", 0),
                                             (100, "CodeB", "pointe", 0), (101, "CodeA", "autre", 0)],
                             refs_effacees=("90/CodeA", "101/CodeA"))
            s, t = jouer_controle(charger(sabot), "C2", clone)
            refs = g(clone, "for-each-ref", "--format=%(refname)", "refs/remotes/origin/epreuves-longues/").split()
            cree = any(r.endswith("/101/CodeA") or r.endswith("/90/CodeA") for r in refs)
            dire(nom, (s == "VERT" and not cree) if not sabot else cree, f"C2 {s} ; références : {refs}")
        except Exception as e:  # noqa: BLE001
            dire(nom, False, f"{type(e).__name__} {e}")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    # C12 (A-1560) — vert : la série contient l'épreuve du calibrage de k ; rouge : du code change et elle n'y est pas
    # (la livraison de travail-temoin-2, 19-12-2026 à 23h04) ; sabotage : l'exigence retirée
    avec_k = dict(codes_note=("CodeA", "CodeB", K), table_extra={K: {"chemin": "tests/EPREUVE_B.py"}})
    epreuve("C12", avec(lambda t: monde(t, **avec_k)), avec(lambda t: monde(t)),
            [("    if not retenus:\n", "    if not retenus:\n        return ['saboté']\n")])
    # C12-BQ2 (superviseur R-759 du 20-12-2026, /tmp/sup2-scripts/c12_descendant.py) — EssaisRessemblance rejoué
    # (passage 101) sur la pointe de la branche (commit du RELU, notes seules) APRÈS la série 100 verte ; le clone n'en
    # garde pas la référence (geste de C5). Vert : le 101 rend 0. Rouge : le 101 rend 1 (la porte de main fusionnée
    # refusait, le contrôle disait 0). Sabotages : (a) la pointe de la branche remplacée par la pointe relue ; (b) la
    # règle d'INSTALLER à la place de la sélection de la porte (l'ancien C12) — chacun fait revenir le faux vert.
    def c12_bq2(sortie):
        """Fabrique du monde de BQ2, le passage 101 d'EssaisRessemblance rendant `sortie`.

        ① RÔLE — Fabrique du monde de BQ2 (superviseur R-759 du 20-12-2026).
        ② CONTEXTE D'APPEL — `main`, pour les épreuves C12-BQ2 et C12-BQ2-regle-installer.
        ③ ENTRÉE — `sortie` : le code de sortie du passage 101 (0 : vert, 1 : rouge).
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : une fonction (tmp) → clone, comme `avec`.
        ⑥ TRAITEMENT — `monde` avec CodeA et EssaisRessemblance dans la note, série 100 verte sur la pointe relue,
          101 sur la pointe de la branche (« tete »), référence 101 effacée du clone.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Seul le code de sortie du 101 doit changer l'issue (témoin du superviseur).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main.
        """
        return avec(lambda t: monde(t, codes_note=("CodeA", K), table_extra={K: {"chemin": "tests/EPREUVE_B.py"}},
                                    resultats=[(100, "CodeA", "pointe", 0), (100, K, "pointe", 0),
                                               (101, K, "tete", sortie)], refs_effacees=(f"101/{K}",)))
    epreuve("C12-BQ2", c12_bq2(0), c12_bq2(1), [('    tete = d["pointe"]', '    tete = d["relue"]')])
    epreuve("C12-BQ2-regle-installer", c12_bq2(0), c12_bq2(1),
            [("PO.meme_code_du_calibrage(racine, jouee, tete)", 'I.meme_code(racine, jouee, d["relue"])'),
             ("PO.resultat_qui_fait_foi(racine, retenus, L.git)", "max(retenus, key=lambda x: x[0])")])
    # C12-N2-sortie-false (superviseur R-759 du 20-12-2026, 3e tour, N2 (i), cas [false] de c12_cas.py) — le passage
    # 101 qui fait foi rend « code_de_sortie »: false ; False == 0 en Python : seul `type(sortie) is not int` le
    # refuse, comme la porte (entier 0 exigé). Vert : 101 rend 0 ; rouge : 101 rend false ; sabotage : le test réduit
    # à « sortie != 0 » → le faux vert revient.
    epreuve("C12-N2-sortie-false", c12_bq2(0), c12_bq2(False),
            [("if type(sortie) is not int or sortie != 0:", "if sortie != 0:")])
    # C12-N2-illisible (N2 (ii), cas [illisible] de c12_cas.py) — le passage 101 d'EssaisRessemblance, plus récent que
    # le 100 vert qui serait retenu, a un RESULTAT.json illisible : la porte refuse, C12 doit rougir. Vert : 101 rend 0 ;
    # sabotage : le rouge « plus récent illisible » neutralisé → C12 retient 100 et rend VERT.
    illisible_101 = avec(lambda t: monde(t, codes_note=("CodeA", K), table_extra={K: {"chemin": "tests/EPREUVE_B.py"}},
                                         resultats=[(100, "CodeA", "pointe", 0), (100, K, "pointe", 0),
                                                    (101, K, "tete", 0)], refs_effacees=(f"101/{K}",),
                                         bruts={(101, K): "{pas du json"}))
    epreuve("C12-N2-illisible", c12_bq2(0), illisible_101, [("    if plus_recents:\n", "    if False:\n")])
    tmp = tempfile.mkdtemp(prefix="epreuve_c12_sans_code_")
    try:
        calme(tmp)
        clone, _ = monde(tmp, sans_commit_code=True)
        s, t = jouer_controle(charger(), "C12", clone)
        dire("C12 aucun exécutable changé → VERT sans l'épreuve du calibrage", s == "VERT", t)
    except Exception as e:  # noqa: BLE001
        dire("C12 aucun exécutable changé → VERT sans l'épreuve du calibrage", False, f"{type(e).__name__} {e}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    # C5-serie-retenue — même vrai cas que C2-meme-code : les références de la série retenue ne sont pas « anciennes »
    # → VERT ; rouge : une référence d'un autre passage ; sabotage : la série n'est plus transmise à C5 → faux rouge
    epreuve("C5-serie-retenue", avec(lambda t: monde(t, apres=sans_code, refs_locales=("100/CodeA", "100/CodeB"))),
            avec(lambda t: monde(t, apres=sans_code, resultats=[(90, "CodeA", "autre", 0), (100, "CodeA", "pointe", 0),
                                                                (100, "CodeB", "pointe", 0)],
                                 refs_locales=("90/CodeA", "100/CodeA", "100/CodeB"))),
            [('    d["series"] = passages\n', '    d["series"] = []\n')],
            sabot_sur="vert", attendu_rouge="AVERTI")
    # C5-plusieurs-envois (A-1617) — deux envois retenus, leurs deux références au clone → VERT ; rouge : une référence
    # d'un troisième passage ; sabotage : un seul des envois retenu transmis à C5 → faux rouge
    epreuve("C5-plusieurs-envois", avec(lambda t: monde(t, resultats=deux_envois, refs_locales=("100/CodeA", "101/CodeB"))),
            avec(lambda t: monde(t, resultats=[(90, "CodeA", "autre", 0)] + deux_envois,
                                 refs_locales=("90/CodeA", "100/CodeA", "101/CodeB"))),
            [('    d["series"] = passages\n', '    d["series"] = passages[:1]\n')], sabot_sur="vert", attendu_rouge="AVERTI")
    # C5 sans série retenue : jamais « /None/ » dans la sortie (relevé du Chat, 19-12-2026 à 14h43)
    tmp = tempfile.mkdtemp(prefix="epreuve_c5_none_")
    try:
        calme(tmp)
        clone, _ = monde(tmp, resultats=[(100, "CodeA", "autre", 0), (100, "CodeB", "autre", 0)],
                         refs_locales=("100/CodeA", "100/CodeB"))
        s, t = jouer_controle(charger(), "C5", clone)
        dire("C5 sans série retenue : AVERTI sans « None »", s == "AVERTI" and "None" not in t, t)
    except Exception as e:  # noqa: BLE001
        dire("C5 sans série retenue : AVERTI sans « None »", False, f"{type(e).__name__} {e}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    # C3 — rouge : un passage vivant n'a pas fini « preparer » (incident du 18-12-2026, 50302297659)
    vivant = {"id": 7, "status": "in_progress", "path": ".github/workflows/series_longues.yml"}
    epreuve("C3", avec(lambda t: monde(t), vivants=[vivant], jobs={7: [{"name": "preparer", "status": "completed"}]}),
            avec(lambda t: monde(t), vivants=[vivant], jobs={7: [{"name": "preparer", "status": "in_progress"}]}),
            [("        if not prep or any(j.get(\"status\") != \"completed\" for j in prep):",
              "        if False:")])
    # C3-rejeu-en-cours (D1 du superviseur R-759 du 22-12-2026) — vert : le job encore vivant n'est pas un code de la note ;
    # rouge : CodeA, prouvé au passage 100, est rejoué par un passage vivant ; sabotage : ce regard retiré
    fait = {"name": "preparer", "status": "completed"}
    epreuve("C3-rejeu-en-cours", avec(lambda t: monde(t), vivants=[vivant],
                                      jobs={7: [fait, {"name": "jouer CodeZ", "status": "in_progress"},
                                                {"name": "jouer CodeA", "status": "completed"}]}),
            avec(lambda t: monde(t), vivants=[vivant],
                 jobs={7: [fait, {"name": "jouer CodeA", "status": "queued"}]}),
            [("    if en_rejeu:\n", "    if False:\n")])
    # C4 — samedi 19-12-2026 13h00 Paris = 12h00 UTC ; rouge : un cron à 12h30 UTC tous les jours
    epreuve("C4", avec(lambda t: monde(t), crons=("0 21 * * 1-5",)),
            avec(lambda t: monde(t), crons=("30 12 * * *",)),
            [("        crons = MOTIF_CRON.findall(texte)\n", "        crons = []\n")], attendu_rouge="AVERTI")
    # C4-tourne (A-818, A-1680) — un circuit qui tourne, ou qui attend son tour, REFUSE, même si un départ est aussi prévu
    # (qui, seul, avertit) ; sabotage : ce regard retiré → AVERTI
    for etat in ("in_progress", "queued"):
        epreuve(f"C4-tourne-{etat}", avec(lambda t: monde(t)),
                avec(lambda t: monde(t), crons=("30 12 * * *",), passages_circuit=[{"id": 1, "status": etat, "event": "schedule",
                                                                                   "created_at": "2026-12-19T11:40:00Z"}]),
                [('            if isinstance(p, dict) and p.get("status") != "completed":\n                fautes',
                  '            if False:\n                fautes')])
    # C4 bis — rouge : départ passé il y a 30 min, pas encore lancé par GitHub (retard possible)
    epreuve("C4-retard", avec(lambda t: monde(t), crons=("30 11 * * *",), passages_circuit=[
                {"id": 1, "status": "completed", "event": "schedule", "created_at": "2026-12-19T11:40:00Z"}]),
            avec(lambda t: monde(t), crons=("30 11 * * *",)),
            [("                elif not any(c >= t for c in crees):", "                elif False:")], attendu_rouge="AVERTI")
    # C5 — rouge : une référence ancienne (passage 90) dans le clone (A-1529, 4 773 références)
    epreuve("C5", avec(lambda t: monde(t, refs_locales=("100/CodeA", "100/CodeB"))),
            avec(lambda t: monde(t, resultats=[(90, "CodeA", "autre", 0), (100, "CodeA", "pointe", 0),
                                               (100, "CodeB", "pointe", 0)],
                                 refs_locales=("90/CodeA", "100/CodeA", "100/CodeB"))),
            [("    elif anciennes:\n", "    elif False:\n")], attendu_rouge="AVERTI")
    # C5-disque (A-1680) — le manque de place REFUSE, même avec d'anciennes références qui, seules, avertissent ;
    # sabotage : la mesure de la place retirée → AVERTI
    plus_de_place = ("SEUIL_DISQUE_OCTETS = 2 * 1024 ** 3", "SEUIL_DISQUE_OCTETS = 1024 ** 6")
    for nom, sabot, attendu in (("C5-disque plein → ROUGE", [plus_de_place], "ROUGE"),
                                ("C5-disque sabotage mord", [plus_de_place, ("    if libre < SEUIL_DISQUE_OCTETS:\n", "    if False:\n")],
                                 "AVERTI")):
        tmp = tempfile.mkdtemp(prefix="epreuve_c5_disque_")
        try:
            calme(tmp)
            clone, _ = monde(tmp, resultats=[(90, "CodeA", "autre", 0), (100, "CodeA", "pointe", 0), (100, "CodeB", "pointe", 0)])
            s, t = jouer_controle(charger(sabot), "C5", clone)
            dire(nom, s == attendu and ("disque" in t) == (attendu == "ROUGE"), f"rendu {s} : {t}")
        except Exception as e:  # noqa: BLE001
            dire(nom, False, f"{type(e).__name__} {e}")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    # C6 retiré le 20-12-2026 (couvert par C2, qui appelle INSTALLER.prouver_les_epreuves) : son épreuve aussi.
    # C7 — note : `CodeC` écartée ; CodeC charge AIDE qui charge OUTIL, changé → rouge (incident du 19-12-2026, 12h33)
    epreuve("C7", avec(lambda t: monde(t, note_extra="`CodeC` n'est pas jouée.\n", fichier_change="programmes/AUTRE.py")),
            avec(lambda t: monde(t, note_extra="`CodeC` n'est pas jouée : elle ne lit pas OUTIL.\n")),
            [("        if lus:\n            fautes.append", "        if False:\n            fautes.append")])
    # C7-codes-relus (D4 du superviseur R-759 du 22-12-2026) — la note RELUE joue CodeA et CodeB ; la note d'après n'a plus
    # que CodeA et cite `CodeB` : C7 juge avec les codes prouvés par C2 (la pointe relue) → CodeB n'est pas écartée → VERT ;
    # (le fichier changé est celui de CodeB) ; rouge : CodeC, écartée, lit OUTIL ; sabotage : C2 ne transmet plus les codes → faux rouge sur CodeB
    note_cite_b = "# Note\n\n`CodeB` rejouée hier.\n\n## A JOUER SUR GITHUB\n- `CodeA`\n\n## Suite\n"
    epreuve("C7-codes-relus", avec(lambda t: monde(t, note_apres_relu=note_cite_b, fichier_change="tests/EPREUVE_B.py")),
            avec(lambda t: monde(t, note_extra="`CodeC` n'est pas jouée : elle ne lit pas OUTIL.\n")),
            [('    d["codes"] = [c for c, _ in prouves]   # lus par C7\n', '')], sabot_sur="vert")
    # C8 — rouge : une ligne réelle de donnees/ recopiée dans un fichier de tests/ (incident du 19-12-2026, 11h42)
    epreuve("C8", avec(lambda t: monde(t)),
            avec(lambda t: monde(t, fichier_change="tests/TEMOIN_A.py",
                                 contenu_change=f'LIGNE = """\n{LIGNE_DE_DONNEES}\n"""\n')),
            [(C8_APPEL, "        refus = []\n")])
    # C8-morceau (A-1690, 30-12-2026) — rouge : quatre cellules de cette ligne au milieu d'une phrase ; vert : trois ; sabotage : main
    # n'est plus transmis, les morceaux ne sont plus jugés
    bout = LIGNE_DE_DONNEES.split(",")
    epreuve("C8-morceau", avec(lambda t: monde(t, fichier_change="tests/TEMOIN_A.py",
                                               contenu_change="# la barre « " + ",".join(bout[2:5]) + " » de l'essai\n")),
            avec(lambda t: monde(t, fichier_change="tests/TEMOIN_A.py",
                                 contenu_change="# la barre « " + ",".join(bout[2:6]) + " » de l'essai\n")),
            [(C8_APPEL, C8_APPEL.replace(', main=d["main"]', ""))])
    # C8-pointe (A-1686, 30-12-2026) — la branche ajoute une donnée que main et le disque n'ont pas, et la publie : rouge ; vert : elle ne
    # publie qu'une ligne inventée ; sabotage : la pointe n'est plus transmise
    neuve, inventee = "ACCOR,2026-12-19,42.17,42.93,41.88,42.51,823456,ABC", "INVENTEE,2026-01-01,10.01,10.02,10.03,10.04,100001,XYZ"
    donnees = "valeur,date,o,h,b,c,v,source\n" + LIGNE_DE_DONNEES + "\n" + neuve + "\n"
    epreuve("C8-pointe", avec(lambda t: monde(t, apres={"donnees/cours.csv": donnees, "tests/TEMOIN_A.py": f"# {inventee}\n"})),
            avec(lambda t: monde(t, apres={"donnees/cours.csv": donnees, "tests/TEMOIN_A.py": f"# {neuve}\n"})),
            [(C8_APPEL, C8_APPEL.replace(', pointe=d["pointe"]', ""))])
    # C9 — rouge : aucun rapport ne cite le commit de code (Cowork RC-1, RD-1, 18-12-2026)
    epreuve("C9", avec(lambda t: monde(t)),
            avec(lambda t: monde(t, rapports={"RAPPORT_SUPERVISEUR_X.md": "superviseur sans sha\n"})),
            [("    if nus:\n        raise Rouge", "    if False:\n        raise Rouge")])
    # C9 — fusions (RK-2 du RELU de Cowork, puis ARRÊTER ET SIMPLIFIER du superviseur R-759 du 20-12-2026, tour 3) :
    # une fusion est un commit comme les autres, elle doit être CITÉE ; aucune n'est écartée.
    epreuve("C9-fusion-citee", avec(lambda t: monde(t, fusion="vide", cite_fusion=True)),
            avec(lambda t: monde(t, fusion="vide")),
            [("    nus = [c for c in nus if patch_id(racine, c) not in ids_cites]",
              "    nus = [c for c in nus if patch_id(racine, c) not in ids_cites and patch_id(racine, c) is not None]")])
    deux_fusions_meme_fichier()
    # C9 — une fusion identique au lot qui jette une garde de main (défaut 1.4) : sans --full-history, git log l'élague
    epreuve("C9-fusion-elaguee", avec(lambda t: monde(t, fusion="reprend-le-lot", cite_fusion=True)),
            avec(lambda t: monde(t, fusion="reprend-le-lot")),
            [('"log", "--full-history", "--format=%H"', '"log", "--format=%H"')])
    # Ligne de commande : code 3 (rouge), 2 (appel mal formé), 4 (gh absent → impossible), lignes GESTE DU CHAT
    tmp = tempfile.mkdtemp(prefix="epreuve_cli_")
    try:
        calme(tmp)
        clone, _ = monde(tmp, rapports={"RAPPORT_SUPERVISEUR_X.md": "rien\n"})
        p = subprocess.run([sys.executable, "-B", PROG, "travail-x", f"--racine={clone}",
                            "--maintenant=2026-12-19T13:00"], capture_output=True, text=True)
        dire("CLI rouge → code 3 et C1, C10 imprimés", p.returncode == 3 and "C1 GESTE DU CHAT" in p.stdout
             and "C10 GESTE DU CHAT" in p.stdout and "C9 ROUGE" in p.stdout, f"code {p.returncode}")
        p = subprocess.run([sys.executable, "-B", PROG, "main", f"--racine={clone}"], capture_output=True, text=True)
        dire("CLI branche hors travail- → code 2", p.returncode == 2, f"code {p.returncode}")
        for option in ("--maintenant=19-12-2026", "--fenetre-min=deux"):   # N4 du superviseur du 19-12-2026
            p = subprocess.run([sys.executable, "-B", PROG, "travail-x", f"--racine={clone}", option],
                               capture_output=True, text=True)
            dire(f"CLI {option} mal formé → code 2 sans trace", p.returncode == 2 and "Traceback" not in p.stderr,
                 f"code {p.returncode} : {p.stdout.strip()[:120]}")
        os.environ["LIVRER_GH"] = "/nulle/part/gh"
        clone2 = os.path.join(tmp, "clone")
        p = subprocess.run([sys.executable, "-B", PROG, "travail-x", f"--racine={clone2}",
                            "--maintenant=2026-12-19T13:00"], capture_output=True, text=True)
        dire("CLI gh absent → C3 et C4 IMPOSSIBLE (pas de vert sans mesure)", "C3 IMPOSSIBLE" in p.stdout
             and "C4 IMPOSSIBLE" in p.stdout and p.returncode in (3, 4), f"code {p.returncode}")
        dire("CLI gh absent → geste « GitHub ne répond pas », jamais « attendre le circuit » (D2 du 29-12-2026)",
             all(f"À FAIRE {n} — GitHub ne répond pas" in p.stdout for n in ("C3", "C4")) and "fin du circuit" not in p.stdout,
             p.stdout[:1500])
        calme(tmp)
        p = subprocess.run([sys.executable, "-B", PROG, "travail-absente", f"--racine={clone2}"],
                           capture_output=True, text=True)
        dire("CLI branche absente au distant → ROUGE, code 3, geste sur la branche", p.returncode == 3 and "C2 ROUGE" in p.stdout
             and p.stdout.count("vérifier le nom de la branche") == len(charger().CONTROLES_MESURES), f"code {p.returncode}")
        g(clone2, "remote", "set-url", "origin", os.path.join(tmp, "absent.git"))
        p = subprocess.run([sys.executable, "-B", PROG, "travail-x", f"--racine={clone2}"], capture_output=True, text=True)
        dire("CLI distant illisible → IMPOSSIBLE, code 4, geste GitHub partout", p.returncode == 4 and "C2 IMPOSSIBLE — distant : "
             in p.stdout and p.stdout.count("GitHub ne répond pas") == len(charger().CONTROLES_MESURES), f"code {p.returncode}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    # Tout vert → code 0
    tmp = tempfile.mkdtemp(prefix="epreuve_vert_")
    try:
        calme(tmp)
        # C12 : la livraison change programmes/OUTIL.py, la série contient donc l'épreuve du calibrage de k
        clone, _ = monde(tmp, codes_note=("CodeA", "CodeB", K), table_extra={K: {"chemin": "tests/EPREUVE_B.py"}})
        p = subprocess.run([sys.executable, "-B", PROG, "travail-x", f"--racine={clone}",
                            "--maintenant=2026-12-19T13:00"], capture_output=True, text=True)
        dire("CLI tout vert → code 0", p.returncode == 0 and "VERDICT : C2, C3, C4, C5, C7, C8, C9, C12 VERTS" in p.stdout,
             f"code {p.returncode} : {p.stdout[-400:]}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    epreuve_du_branchement()
    epreuve_avec_l_installeur()
    print(f"BILAN : {BILAN['OK']} OK, {BILAN['ÉCHEC']} ÉCHEC")
    return 0 if BILAN["ÉCHEC"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
