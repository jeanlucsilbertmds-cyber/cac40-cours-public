#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_PAS_D_ALLONGEMENT_DE_L_INDICE_Mer_02-12-2026.py — Mer 02-12-2026 (Paris), étape INDICE2 du plan R505.
Simulation uniquement : aucun ordre réel, aucune stratégie jouée.

LE SENS EN TÊTE — Le pas « Allonger l indice CAC 40 » du circuit du soir (.github/workflows/collecte_abc.yml, BACKLOG
A-1138, décision de Jean-Luc du 29-11-2026 à 15h35) lance programmes/ALLONGER_L_INDICE_CAC40.py pour que
donnees/sources_indice/INDICE_CAC40.csv ne reprenne pas de retard (sinon le contrôle 2 de R-505 rend INCONNU, A-1118).
Ces épreuves jouent le TEXTE MÊME du pas, lu dans le fichier du circuit, et vérifient ses propriétés : il ne masque
pas son échec ; l'indice et le registre de provenance partent ensemble ou pas du tout (défaut IND-10 d'A-1042) ; une
réponse de Yahoo non inscrite n'est jamais laissée à enregistrer (défaut IND-11) ; une réponse inscrite est gardée ; le
pas est à sa place et le pas qui commite ajoute l'indice et le registre.

① RÔLE — Les épreuves du pas (cas P1 à P7) et leurs sabotages.
② CONTEXTE D'APPEL — À la main ou par la certification de la nuit, qui lance tout tests/*.py depuis la racine :
  `python3 -B tests/EPREUVES_DU_PAS_D_ALLONGEMENT_DE_L_INDICE_Mer_02-12-2026.py <racine> [--saboter]`.
③ ENTRÉE — La racine d'un dépôt : .github/workflows/collecte_abc.yml, programmes/*.py, donnees/sources_indice/
  INDICE_CAC40.csv et la réponse de Yahoo rangée le 28-11-2026 (BRUT), donnees/indice_cac40_quotidien.csv,
  donnees/CALENDRIER_EURONEXT.csv, donnees/PROVENANCE_DES_FICHIERS.csv.
④ CONDITIONS D'ENTRÉE — Ces fichiers existent ; git, bash et le module yaml sont installés ; aucune connexion réseau
  n'est faite (P1 lit la réponse de Yahoo rangée au dépôt ; P2 à P6 remplacent le programme par un faux).
⑤ SORTIE — Le code de sortie : 0 tout vert (et, avec --saboter, chaque sabotage mord) ; 1 sinon ; 2 si l'épreuve n'a
  pas pu tourner ou si une cible de sabotage est introuvable (R-734).
  [rend: 1]
⑥ TRAITEMENT — Pour chaque cas, une copie git jetable ; le texte « run » du pas y est joué par `bash -e` (la commande
  qu'ETAPE_MUETTE.py emploie) ; on relève le code, la sortie, l'état de l'indice, du registre et des fichiers non
  suivis. Avec --saboter, le texte du pas (ou le fichier du circuit) est faussé, les cas sont rejoués, au moins un
  doit rougir.
⑦ UNITÉ — —
⑧ POURQUOI — R-731 : tout code est éprouvé, sabotages compris ; le texte d'un pas du circuit est du code. R-732 : P1
  porte sur les VRAIES lignes de l'indice (jusqu'au 2026-11-27) et la vraie réponse de Yahoo du 28-11-2026.
⑨ CE QUI CLOCHE — ① Le pas n'est pas joué par ETAPE_MUETTE.py ni sur une machine de GitHub : le réseau vers Yahoo
  depuis GitHub n'est PAS éprouvé ici (THÉORIQUE jusqu'au premier soir). ② Les faux programmes de P2 à P6 imitent
  des issues du vrai (code 2 après écriture, code 3, code 0 sans écriture) ; ils ne prouvent pas que le vrai les
  produit. ③ P1 suppose que la ligne de la réponse du 28-11-2026 reste au registre.
⑩ EFFET — Crée puis efface des dossiers temporaires ; n'écrit rien sous la racine reçue.
⑪ TERMINAISON — Sort par sys.exit depuis le bloc final. Un de mes appels peut-il ne pas revenir ? Non : chaque
  lancement de bash ou de git est borné à DELAI secondes.
  [sort: non]
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

import yaml

sys.dont_write_bytecode = True
SOIR = os.path.join(".github", "workflows", "collecte_abc.yml")
INDICE = "donnees/sources_indice/INDICE_CAC40.csv"
REGISTRE = "donnees/PROVENANCE_DES_FICHIERS.csv"
BRUT = "donnees/sources_indice/bruts_yahoo_28-11-2026/FCHI_2026-08-18_2026-11-28.json"
DONNEES = (INDICE, REGISTRE, BRUT, "donnees/indice_cac40_quotidien.csv", "donnees/CALENDRIER_EURONEXT.csv")
PAS, METEO, COMMIT = "allonger_l_indice", "meteo", "commiter_mesures_pilote_et_rapport_du_"
DELAI = 120
COUPE = "2026-11-20"      # P1 : l'indice de la copie est coupé après cette séance (vraies lignes)
FIN_REELLE = "2026-11-27"  # P1 : la réponse du 28-11-2026 rend les séances jusqu'à celle-ci

# Les faux programmes : chacun imite une issue du vrai. {ICI} = la racine de la copie.
FAUX = {
    "rien": "import os\nos.makedirs('donnees/sources_indice/bruts_yahoo_X', exist_ok=True)\n"
            "open('donnees/sources_indice/bruts_yahoo_X/r.json','w').write('{}')\nprint('rien à ajouter')\n",
    "coupe": "open('donnees/sources_indice/INDICE_CAC40.csv','a').write('2099-01-02,,1.0\\n')\n"
             "raise SystemExit(2)\n",
    "seul": "open('donnees/sources_indice/INDICE_CAC40.csv','a').write('2099-01-02,,1.0\\n')\n",
    "refus": "import os\nos.makedirs('donnees/sources_indice/bruts_yahoo_X', exist_ok=True)\n"
             "open('donnees/sources_indice/bruts_yahoo_X/r.json','w').write('{}')\nraise SystemExit(3)\n",
    "ecrit": "import os\nos.makedirs('donnees/sources_indice/bruts_yahoo_X', exist_ok=True)\n"
             "open('donnees/sources_indice/bruts_yahoo_X/r.json','w').write('{}')\n"
             "open('donnees/sources_indice/INDICE_CAC40.csv','a').write('2099-01-02,,1.0\\n')\n"
             "open('donnees/PROVENANCE_DES_FICHIERS.csv','a').write('donnees/sources_indice/bruts_yahoo_X/r.json\\n')\n",
}

# Le vrai programme, appelé avec la réponse rangée et une heure fixée (P1).
VRAI = ("import sys, os, datetime\nfrom zoneinfo import ZoneInfo\n"
        "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
        "import VRAI_ALLONGER as A\n"
        "sys.exit(A.main([sys.argv[1], '--brut', os.path.join(sys.argv[1], '" + BRUT + "')],\n"
        "    maintenant=datetime.datetime(2026, 11, 28, 18, 0, tzinfo=ZoneInfo('Europe/Paris'))))\n")


def lancer(cmd, ou, env=None):
    """Lance une commande bornée et rend son code et sa sortie.

    ① RÔLE — Point unique de lancement des sous-processus. ② CONTEXTE D'APPEL — `copie`, `jouer_le_pas`.
    ③ ENTRÉE — `cmd` : liste d'arguments · `ou` : dossier · `env` : environnement ou None. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le code de sortie, la sortie (standard et erreurs mêlées). [rend: 2]
    ⑥ TRAITEMENT — subprocess.run borné à DELAI secondes. ⑦ UNITÉ — Secondes pour la borne.
    ⑧ POURQUOI — Un lancement qui ne revient pas bloquerait la certification. ⑨ CE QUI CLOCHE — Un dépassement lève
    TimeoutExpired, rattrapé par `main` (code 2). ⑩ EFFET — Lance un processus. ⑪ TERMINAISON — Bornée. [sort: non]
    """
    r = subprocess.run(cmd, cwd=ou, env=env, capture_output=True, text=True, timeout=DELAI)
    return r.returncode, r.stdout + r.stderr


def lire_le_pas(texte_du_circuit, nom):
    """Rend le pas d'id `nom` du fichier du circuit, et la liste des ids dans l'ordre.

    ① RÔLE — Lire le pas tel que le circuit le porte (jamais une copie écrite ici). ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — le texte YAML du circuit ; un id. ④ CONDITIONS D'ENTRÉE — un seul job `collecte`.
    ⑤ SORTIE — DEUX valeurs : le dictionnaire du pas (None s'il manque ou s'il y en a plusieurs) ; la liste des ids.
    [rend: 2] ⑥ TRAITEMENT — yaml.safe_load, filtre par id. ⑦ UNITÉ — —
    ⑧ POURQUOI — Éprouver le texte qui tournera, et rien d'autre (R-708). ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — — ⑪ TERMINAISON — Finie. [sort: non]
    """
    pas = yaml.safe_load(texte_du_circuit)["jobs"]["collecte"]["steps"]
    trouves = [p for p in pas if p.get("id") == nom]
    return (trouves[0] if len(trouves) == 1 else None), [p.get("id") for p in pas]


def copie(racine, programme):
    """Fabrique une copie git jetable : données utiles, programmes, et le programme du pas remplacé si demandé.

    ① RÔLE — Donner à chaque cas un dépôt neuf, commité, où `git diff` et `git clean` ont un sens.
    ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — `racine` ; `programme` : None (vrai programme coupé, P1) ou une clé de
    FAUX. ④ CONDITIONS D'ENTRÉE — Les fichiers de DONNEES existent sous la racine (sinon OSError → code 2).
    ⑤ SORTIE — UNE valeur : le chemin de la copie. [rend: 1]
    ⑥ TRAITEMENT — copier programmes/*.py et DONNEES ; P1 : couper l'indice après COUPE et inscrire au registre de la
    copie l'empreinte de l'indice coupé (l'état précédent doit être inscrit, A-1139) ; poser le programme ; git init,
    commit. ⑦ UNITÉ — —
    ⑧ POURQUOI — Le pas raisonne sur l'écart au dernier commit : il faut un dépôt. ⑨ CE QUI CLOCHE — P1 réécrit la
    ligne du registre de la copie à la main (empreinte de l'indice coupé) : c'est la mise en place, pas l'épreuve.
    ⑩ EFFET — Crée un dossier temporaire. ⑪ TERMINAISON — Bornée par `lancer`. [sort: non]
    """
    d = tempfile.mkdtemp(prefix="pas_indice_")
    os.makedirs(os.path.join(d, "programmes"))
    for f in os.listdir(os.path.join(racine, "programmes")):
        if f.endswith(".py"):
            shutil.copy(os.path.join(racine, "programmes", f), os.path.join(d, "programmes", f))
    for f in DONNEES:
        os.makedirs(os.path.dirname(os.path.join(d, f)), exist_ok=True)
        shutil.copy(os.path.join(racine, f), os.path.join(d, f))
    cible = os.path.join(d, "programmes", "ALLONGER_L_INDICE_CAC40.py")
    if programme is None:
        os.replace(cible, os.path.join(d, "programmes", "VRAI_ALLONGER.py"))
        open(cible, "w", encoding="utf-8").write(VRAI)
        lignes = open(os.path.join(d, INDICE), encoding="utf-8").read().splitlines(True)
        coupe = lignes[:1] + [l for l in lignes[1:] if not l[:10] > COUPE]   # l'en-tête reste
        open(os.path.join(d, INDICE), "w", encoding="utf-8", newline="").write("".join(coupe))
        empreinte = hashlib.sha256("".join(coupe).encode("utf-8")).hexdigest()
        import csv, io
        brut = open(os.path.join(d, REGISTRE), encoding="utf-8", newline="").read()
        reg = list(csv.reader(io.StringIO(brut)))
        i, s = reg[0].index("fichier"), reg[0].index("sha256")
        for l in reg[1:]:
            if l and l[i] == INDICE:
                l[s] = empreinte
        sortie = io.StringIO()
        csv.writer(sortie, lineterminator="\r\n" if "\r\n" in brut else "\n").writerows(reg)
        open(os.path.join(d, REGISTRE), "w", encoding="utf-8", newline="").write(sortie.getvalue())
    else:
        open(cible, "w", encoding="utf-8").write(FAUX[programme])
    for cmd in (["git", "init", "-q"], ["git", "add", "-A"],
                ["git", "-c", "user.name=e", "-c", "user.email=e@e", "commit", "-qm", "base"]):
        code, sortie = lancer(cmd, d)
        if code:
            raise OSError(f"{' '.join(cmd)} : {sortie}")
    return d


def jouer_le_pas(d, texte):
    """Joue le texte « run » du pas dans la copie `d`, comme ETAPE_MUETTE.py (bash -e), et relève l'état.

    ① RÔLE — Une exécution du pas et ses traces. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la copie ; le texte du pas.
    ④ CONDITIONS D'ENTRÉE — la copie est un dépôt git commité. ⑤ SORTIE — UNE valeur : {code, sortie, indice_change,
    registre_change, non_suivis}. [rend: 1] ⑥ TRAITEMENT — écrire le texte dans un fichier, `bash -e`, puis git diff
    et git ls-files --others. ⑦ UNITÉ — — ⑧ POURQUOI — Ce qui partirait au dépôt se lit dans git. ⑨ CE QUI CLOCHE —
    les fichiers compilés de Python sont écartés du relevé (le circuit ne les ajoute pas). ⑩ EFFET — Lance bash dans
    la copie. ⑪ TERMINAISON — Bornée par `lancer`. [sort: non]
    """
    f = os.path.join(d, "..", os.path.basename(d) + "_pas.sh")
    open(f, "w", encoding="utf-8").write(texte)
    env = dict(os.environ, GITHUB_WORKSPACE=d, PYTHONDONTWRITEBYTECODE="1")
    code, sortie = lancer(["bash", "-e", f], d, env)
    os.remove(f)
    ci, _ = lancer(["git", "diff", "--quiet", "--", INDICE], d)
    cr, _ = lancer(["git", "diff", "--quiet", "--", REGISTRE], d)
    _, autres = lancer(["git", "ls-files", "--others", "--exclude-standard"], d)
    autres = [x for x in autres.split() if "__pycache__" not in x]
    return {"code": code, "sortie": sortie, "indice": ci != 0, "registre": cr != 0, "autres": autres}


def jouer(racine, texte_du_circuit=None):
    """Joue les cas P1 à P7 ; rend la liste des cas rouges.

    ① RÔLE — Le jeu d'épreuves. ② CONTEXTE D'APPEL — `main`, `saboter`. ③ ENTRÉE — la racine ; le texte du circuit
    (None = celui de la racine). ④ CONDITIONS D'ENTRÉE — celles de l'en-tête. ⑤ SORTIE — UNE valeur : la liste des
    noms de cas rouges. [rend: 1]
    ⑥ TRAITEMENT — P1 vrai programme, vraies lignes : code 0, indice = vraies lignes jusqu'au FIN_REELLE, registre
    changé ; P2 rien à ajouter : code 0, la réponse non inscrite effacée ; P3 arrêt après écriture (IND-10) : code 1,
    ::error::, indice et registre remis ; P4 indice changé sans registre : code 1, remis ; P5 code 3 : code 1, réponse
    effacée ; P6 écrit et inscrit : code 0, la réponse gardée ; P7 place du pas et ajout au commit.
    ⑦ UNITÉ — — ⑧ POURQUOI — une propriété par cas (préambule §3). ⑨ CE QUI CLOCHE — voir l'en-tête.
    ⑩ EFFET — Affiche OK ou ROUGE par cas ; dossiers temporaires effacés. ⑪ TERMINAISON — Finie. [sort: non]
    """
    texte_du_circuit = texte_du_circuit or open(os.path.join(racine, SOIR), encoding="utf-8").read()
    pas, ids = lire_le_pas(texte_du_circuit, PAS)
    rouges = []

    def ok(nom, cond, detail=""):
        print(f"{'OK   ' if cond else 'ROUGE'} {nom} {'' if cond else detail}")
        if not cond:
            rouges.append(nom)

    if pas is None or not isinstance(pas.get("run"), str):
        ok("P0 le pas existe une fois avec un texte", False, f"ids : {ids}")
        return rouges
    texte = pas["run"]
    cas = [("P1", None), ("P2", "rien"), ("P3", "coupe"), ("P4", "seul"), ("P5", "refus"), ("P6", "ecrit")]
    for nom, prog in cas:
        d = copie(racine, prog)
        try:
            r = jouer_le_pas(d, texte)
            err = "::error::" in r["sortie"]
            vu = f"code {r['code']}, indice {r['indice']}, registre {r['registre']}, non suivis {r['autres']}"
            if nom == "P1":
                toutes = open(os.path.join(racine, INDICE), encoding="utf-8").read().splitlines(True)
                vraies = toutes[:1] + [l for l in toutes[1:] if not l[:10] > FIN_REELLE]
                obtenu = open(os.path.join(d, INDICE), encoding="utf-8").read()
                ok("P1 vraies lignes : allongé jusqu'au " + FIN_REELLE + ", identique au dépôt, registre réinscrit",
                   r["code"] == 0 and not err and obtenu == "".join(vraies) and r["registre"] and not r["autres"],
                   vu + " | " + r["sortie"][-400:])
            elif nom == "P2":
                ok("P2 rien à ajouter : vert, la réponse non inscrite est effacée (IND-11)",
                   r["code"] == 0 and not r["indice"] and not r["registre"] and not r["autres"], vu)
            elif nom == "P3":
                ok("P3 arrêt après l'écriture de l'indice (IND-10) : rouge dit, indice et registre remis",
                   r["code"] != 0 and err and not r["indice"] and not r["registre"], vu)
            elif nom == "P4":
                ok("P4 indice changé sans registre, code 0 : rouge dit, indice remis",
                   r["code"] != 0 and err and not r["indice"] and not r["registre"], vu)
            elif nom == "P5":
                ok("P5 refus (code 3) : rouge dit, réponse non inscrite effacée",
                   r["code"] != 0 and err and not r["indice"] and not r["autres"], vu)
            elif nom == "P6":
                ok("P6 écrit et inscrit : vert, indice, registre ET réponse gardés",
                   r["code"] == 0 and not err and r["indice"] and r["registre"] and r["autres"], vu)
        finally:
            shutil.rmtree(d, ignore_errors=True)
    commit, _ = lire_le_pas(texte_du_circuit, COMMIT)
    run_commit = (commit or {}).get("run", "")
    ajout = run_commit.split("git add", 1)[1].split("||", 1)[0] if "git add" in run_commit else ""
    place = PAS in ids and METEO in ids and COMMIT in ids and ids.index(METEO) < ids.index(PAS) < ids.index(COMMIT)
    ok("P7 après la météo, avant le commit, non bloquant ; le commit ajoute l'indice, ses réponses et le registre",
       place and pas.get("continue-on-error") is True and "donnees/sources_indice/" in ajout.split()
       and REGISTRE in ajout.split(), f"ids {ids} ; ajout {ajout.split()}")
    return rouges


# Chaque sabotage : (texte à remplacer dans le texte du circuit, remplaçant). Il doit faire rougir au moins un cas.
SABOTAGES = {
    "S1 la remise de l'indice et du registre retirée": (
        '            git checkout -- "$INDICE" "$REGISTRE" || MOTIF="$MOTIF ; ET la remise de l indice et du registre A ECHOUE"\n', ""),
    "S2 le contrôle « ensemble ou pas du tout » retiré": (
        '          if [ -z "$MOTIF" ] && [ "$INDICE_CHANGE" -ne "$REGISTRE_CHANGE" ]', '          if false'),
    "S3 l'effacement des réponses non inscrites retiré": (
        '            git clean -fq -- donnees/sources_indice/ || MOTIF="$MOTIF ; ET l effacement des reponses non inscrites A ECHOUE"\n', ""),
    "S4 la sortie en échec retirée": (
        '(A-1118)"\n            exit 1\n', '(A-1118)"\n'),
    "S5 le nettoyage quand rien ne change retiré": (
        ' || [ "$INDICE_CHANGE" -eq 0 ]; then', '; then'),
    "S6 nettoyage et remise toujours faits": (
        'if [ -n "$MOTIF" ] || [ "$INDICE_CHANGE" -eq 0 ]; then', 'if true; then'),
    "S7 le registre retiré de l'ajout au commit": (
        "donnees/sources_indice/ donnees/PROVENANCE_DES_FICHIERS.csv \\\n", "donnees/sources_indice/ \\\n"),
    "S8 le pas rendu silencieux (code masqué)": (
        "          CODE=$?\n          echo \"allongement", "          CODE=0\n          echo \"allongement"),
}


def saboter(racine):
    """Rejoue les cas sur le texte du circuit faussé, sabotage par sabotage ; rend les sabotages restés verts.

    ① RÔLE — Montrer que chaque cas rougit quand on retire ce qu'il teste. ② CONTEXTE D'APPEL — `main` (--saboter).
    ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — chaque texte à remplacer est présent EXACTEMENT une fois (sinon
    ValueError → code 2). ⑤ SORTIE — UNE valeur : la liste des sabotages restés verts. [rend: 1]
    ⑥ TRAITEMENT — pour chaque sabotage : remplacer dans le texte, `jouer`, exiger au moins un rouge.
    ⑦ UNITÉ — — ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — les sabotages visent le texte du circuit, pas le vrai programme
    (éprouvé par ses propres épreuves). ⑩ EFFET — Affiche. ⑪ TERMINAISON — Finie. [sort: non]
    """
    texte = open(os.path.join(racine, SOIR), encoding="utf-8").read()
    verts = []
    for nom, (avant, apres) in SABOTAGES.items():
        if texte.count(avant) != 1:
            raise ValueError(f"{nom} : cible trouvée {texte.count(avant)} fois au lieu d'une")
        print(f"--- {nom}")
        rouges = jouer(racine, texte.replace(avant, apres))
        print(f"    {'mord' if rouges else 'RESTÉ VERT'} : {rouges}")
        if not rouges:
            verts.append(nom)
    return verts


def main(argv):
    """Point d'entrée.

    ① RÔLE — Lancer les épreuves, puis les sabotages si demandé. ② CONTEXTE D'APPEL — Le bloc final.
    ③ ENTRÉE — la racine, puis « --saboter » éventuellement. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2 (voir l'en-tête). [rend: 1] ⑥ TRAITEMENT — jouer ; saboter si demandé.
    ⑦ UNITÉ — — ⑧ POURQUOI — R-734 : un contrôle qui n'a pas pu tourner ne rend pas 0. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Affiche. ⑪ TERMINAISON — Rend un code. [sort: non]
    """
    if not argv or not os.path.isdir(argv[0]):
        print("USAGE : EPREUVES_DU_PAS_D_ALLONGEMENT_DE_L_INDICE_Mer_02-12-2026.py <racine> [--saboter]")
        return 2
    try:
        rouges = jouer(argv[0])
        print(f"VERDICT des cas : {len(rouges)} rouge(s) {rouges}")
        if rouges:
            return 1
        if "--saboter" in argv[1:]:
            verts = saboter(argv[0])
            print(f"VERDICT des sabotages : {len(verts)} sabotage(s) restés verts sur {len(SABOTAGES)} {verts}")
            return 1 if verts else 0
        return 0
    except (OSError, ValueError, KeyError, subprocess.TimeoutExpired, yaml.YAMLError) as e:
        print(f"L'ÉPREUVE N'A PAS PU TOURNER — {type(e).__name__} : {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
