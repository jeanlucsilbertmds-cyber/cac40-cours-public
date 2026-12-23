#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_D_ALIMENTER_GITHUB_Sam_28-11-2026.py — Sam 28-11-2026 (Paris). Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. « Ces épreuves montrent que programmes/ALIMENTER_GITHUB.py envoie seul une pointe neuve, ne renvoie
jamais une pointe déjà jouée, ne dépasse jamais les places libres et laisse le reste au passage suivant ; et que
chacune ROUGIT quand on retire ce qu'elle teste. » Elles tournent hors réseau : deux dépôts nus locaux (un « privé »,
un « public »), un faux fabricant de main (il copie la branche et pousse, comme --publier), un faux gh (il dit combien
de places sont occupées). Le geste réel (publier, demander) est celui de PUBLIER_LES_VERSIONS_EN_ATTENTE.py, appelé
tel quel par le programme éprouvé.

① RÔLE — Une épreuve par propriété de la consigne du 28-11-2026 (22h44), plus les sabotages.
② CONTEXTE D'APPEL — À la main ou par le Chat :
    python3 -B tests/EPREUVES_D_ALIMENTER_GITHUB_Sam_28-11-2026.py [<racine>] [--programmes=<dossier>] [--sabotages]
  <racine> : la racine d'une copie du dépôt (sur GitHub, « {copie} ») ;
  --programmes : le dossier où lire ALIMENTER_GITHUB.py et ses deux voisins (par défaut ../programmes) ;
  --circuit : le circuit à lire (par défaut ../circuits_publics_a_installer/alimenter_github.yml) ;
  --sabotages : rejoue toutes les épreuves contre chaque copie sabotée et exige qu'elles rougissent.
③ ENTRÉE — Les trois programmes ; git.
④ CONDITIONS D'ENTRÉE — git ≥ 2.20 ; un dossier temporaire inscriptible.
⑤ SORTIE — Une ligne VERT/ROUGE par épreuve, puis un bilan. Code : 0 toutes vertes (ou, avec --sabotages, chaque
  sabotage a rougi au moins une épreuve) · 1 au moins une rouge (ou un sabotage resté vert) · 2 le montage n'a pas pu
  se faire (R-734 : un contrôle qui n'a pas tourné ne rend jamais 0).
⑥ TRAITEMENT — Y1 (la garde de branche du circuit), `monter` puis les épreuves E1 à E22, W1 à W6 (épreuves reportées, 23-12-2026) et U1 à U3, dans l'ordre (chacune part de l'état laissé par la
  précédente, comme des passages successifs) ; `saboter` pour les sabotages.
⑦ UNITÉ — Places ; nombre de demandes.
⑧ POURQUOI — R-731 : épreuves à la main avec sabotages ; R-732 : U1 lit une VRAIE demande du dépôt public
  (demandes/DEMANDE_2026-11-28_22h42.txt de travail-r505-I1FIX2, commit 822f5a8) ; E19 et E21 lisent la VRAIE section
  de la note de travail-tranches-grille (pointe 77dfad0e5 du 09-12-2026), branche que le programme ne voyait pas
  avant l'élargissement du 09-12-2026 (demande de Jean-Luc à 16h08).
⑨ CE QUI CLOCHE — Le faux gh ne connaît que « run list », « workflow list » et « run view » ; le faux fabricant ne
  vérifie rien de ce que vérifie le vrai (refus de données, provenance), et il RETIRE demandes/ de l'arbre publié
  (le vrai les garde : 32 fichiers sur travail-r505-I1FIX2 le 28-11-2026) parce que les passages du banc tombent dans
  la même minute et que deux demandes de même minute sur une branche se refusent (ATTENTE de
  PUBLIER_LES_VERSIONS_EN_ATTENTE) ; au cron de 15 minutes, ce cas n'arrive pas : ces refus sont ceux de
  PUBLIER_LES_VERSIONS_EN_ATTENTE, éprouvés ailleurs (tests/EPREUVES_DE_LA_PUBLICATION_AUTOMATIQUE_Mer_25-11-2026.py).
  Le vrai GitHub (cron, relais, circuit des épreuves) n'est PAS éprouvé ici : voir la mesure réelle de la preuve.
⑩ EFFET — Crée puis efface un dossier temporaire.
⑪ TERMINAISON — Sort par sys.exit ; chaque passage est borné à 300 s.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
# identité des commits du banc, par l'environnement (jamais « git config ») : les dépôts du banc sont jetables
for _k, _v in (("GIT_AUTHOR_NAME", "banc"), ("GIT_AUTHOR_EMAIL", "banc@invalid"), ("GIT_COMMITTER_NAME", "banc"),
               ("GIT_COMMITTER_EMAIL", "banc@invalid")):
    os.environ.setdefault(_k, _v)
# les programmes copiés pour un sabotage : les trois d'origine, plus LIVRER (codes_a_jouer, 09-12-2026) et le module
# qu'il charge
TROIS = ("ALIMENTER_GITHUB.py", "PUBLIER_LES_VERSIONS_EN_ATTENTE.py", "ETAT_DES_TRAVAUX.py", "LIVRER.py",
         "CONTRATS_DES_FICHIERS.py")
# R-732 : la section VRAIE de la note de travail-tranches-grille (pointe 77dfad0e5, 09-12-2026 15h57), copiée octet pour
# octet ; sur cette branche, GrilleR505Sabot est une famille de 6 tranches (tests/LANCEMENT_DES_EPREUVES.json)
VRAIE_NOTE_TRANCHES = ("## ÉPREUVES LONGUES A JOUER SUR GITHUB\n- GrilleR505SabotT0\n- GrilleR505SabotT1\n"
                       "- GrilleR505SabotT2\n- GrilleR505SabotT3\n- GrilleR505SabotT4\n- GrilleR505SabotT5\n")
VRAIE_DEMANDE = ("circuit=epreuve\n"
                 "epreuves=ChaineC5,Enchainer,Bloc5A,ContratNuit,ContratSabot,EnvoiEpreuves,JugeLecteur,Lanceur,"
                 "Moulinette,MoulinetteEssai,PorteEntree,ProprietesChaine,PublicationAuto,PublicationAutoSabot,Tri,"
                 "VeriteJuge\n"
                 "pointe=0d0df83dd51d05e61ffeb625eae1595baa381901\n")
FAUX_FABRICANT = r'''import json, os, shutil, subprocess, sys
TACHES_EN_MEME_TEMPS_DU_COMPTE = 20
LARGEUR_DES_CIRCUITS_LONGS = 18
PLACES_LONGUES = LARGEUR_DES_CIRCUITS_LONGS
CIRCUITS_DU_GROUPE_LONG = ("series_longues.yml", "epreuves_longues.yml", "certifier_la_version.yml")
CIRCUIT_PUBLIC = os.path.join(".github", "workflows", "circuit_du_soir.yml")
CIRCUIT_CERTIFICATION = os.path.join(".github", "workflows", "certifier_la_version.yml")
ERREUR_DE_LA_TABLE = None
FORME_D_UNE_TRANCHE = "%sT%d"
try:
    _t = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tests",
                                     "LANCEMENT_DES_EPREUVES.json")))
    EPREUVES_DU_CIRCUIT = [(c, "x", []) for c, e in _t["epreuves_longues"].items() if not e.get("tranches")]
    TRANCHES_DU_CIRCUIT = [(FORME_D_UNE_TRANCHE % (c, k), "x", [], c, k, e["tranches"])
                           for c, e in _t["epreuves_longues"].items() if e.get("tranches") for k in range(e["tranches"])]
except Exception as e:
    EPREUVES_DU_CIRCUIT, TRANCHES_DU_CIRCUIT, ERREUR_DE_LA_TABLE = [], [], str(e)
TAILLE_DE_DEMANDE = 1000
def texte_de_la_demande(codes, pointe):   # comme le vrai (20-12-2026) : PUBLIER lui demande le texte et sa borne
    t = "circuit=epreuve\nepreuves=" + ",".join(codes) + "\npointe=" + pointe + "\n"
    if len(t.encode("ascii")) > TAILLE_DE_DEMANDE:
        raise ValueError("demande de %d octets : le relais refuse au-delà de %d" % (len(t.encode("ascii")), TAILLE_DE_DEMANDE))
    return t
def main():
    prive, public = sys.argv[1], sys.argv[2]
    # les passages du banc tombent dans la même minute : le faux retire demandes/ de l'arbre (l'historique les garde)
    shutil.rmtree(os.path.join(public, "demandes"), ignore_errors=True)
    for n in os.listdir(prive):
        if n == ".git":
            continue
        s, d = os.path.join(prive, n), os.path.join(public, n)
        shutil.rmtree(d, ignore_errors=True) if os.path.isdir(d) else None
        shutil.copytree(s, d) if os.path.isdir(s) else shutil.copy(s, d)
    if "--publier" in sys.argv:
        b = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=public, capture_output=True, text=True).stdout.strip()
        subprocess.run(["git", "add", "-A"], cwd=public, check=True)
        subprocess.run(["git", "commit", "-q", "--allow-empty", "-m", "publication"], cwd=public, check=True)
        sys.exit(subprocess.run(["git", "push", "-q", "origin", "HEAD:refs/heads/" + b], cwd=public).returncode)
if __name__ == "__main__":
    main()
'''
FAUX_GH = r'''#!/usr/bin/env python3
import json, os, sys
n = os.environ.get("FAUX_GH_OCCUPEES", "0")
if n == "panne":
    sys.exit(1)
a = sys.argv[1:]
prioritaire = os.environ.get("FAUX_GH_PRIORITAIRE", "")
if a[:2] == ["run", "list"] and "--workflow" in a and a[a.index("--workflow") + 1] in ("circuit_du_soir.yml",
                                                                                     "certifier_la_version.yml"):
    vivant = a[a.index("--workflow") + 1] == prioritaire
    print(json.dumps([{"databaseId": 2, "workflowName": "prioritaire", "status": "queued" if vivant else "completed",
                       "headBranch": "main", "createdAt": "", "displayTitle": "prioritaire"}]))
elif a[:2] == ["run", "list"] and "--workflow" not in a:
    print(json.dumps([]))   # D4 : sans --workflow, le passage long est sorti des 100 derniers (cas mesuré à craindre)
elif a[:2] == ["run", "list"] and a[a.index("--workflow") + 1] != "epreuves_longues.yml":
    print(json.dumps([]))
elif a[:2] == ["run", "list"]:
    print(json.dumps([] if n == "0" else [{"databaseId": 1, "workflowName": "Epreuves longues", "status": "in_progress",
                      "headBranch": os.environ.get("FAUX_GH_BRANCHE", "x"), "createdAt": "",
                      "displayTitle": "Epreuves longues d'un tenant places 1+" + n}]))
elif a[:2] == ["workflow", "list"]:
    print(json.dumps([{"name": "Epreuves longues", "path": ".github/workflows/epreuves_longues.yml"}]))
else:
    print(json.dumps({"jobs": []}))
'''


def git(*arguments, dossier=None):
    """Lance git et rend sa sortie ; lève sur un échec.

    ① RÔLE — Les gestes git du montage. ② CONTEXTE D'APPEL — Tout ce fichier. ③ ENTRÉE — les arguments, le dossier.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la sortie (texte). [rend: 1] ⑥ TRAITEMENT — subprocess.run,
    check. ⑦ UNITÉ — — ⑧ POURQUOI — Un montage faux doit tomber, jamais passer (R-734). ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance git. ⑪ TERMINAISON — Borné à 120 s. [sort: non]
    """
    return subprocess.run(["git"] + list(arguments), cwd=dossier, capture_output=True, text=True, check=True,
                          timeout=120).stdout


class Banc:
    """Le montage : dépôts nus, copie de travail, fabricant de main, faux gh, et le lanceur de passages.

    ① RÔLE — Porter l'état des épreuves successives. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — `programmes` : le
    dossier des trois programmes éprouvés. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — ⑥ TRAITEMENT — `monter`,
    `branche`, `commit`, `resultat`, `passage`, `demandes`. ⑦ UNITÉ — — ⑧ POURQUOI — Des passages successifs sur le
    même état, comme le cron. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit sous un dossier temporaire. ⑪ TERMINAISON — —
    """

    def __init__(self, programmes):
        """Crée le dossier temporaire et retient le dossier des programmes.

        ① RÔLE — Début du montage. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — `programmes`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — — [rend: rien] ⑥ TRAITEMENT — mkdtemp. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Crée un dossier. ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        self.t = tempfile.mkdtemp(prefix="alimenter_")
        self.programmes = programmes
        self.n_resultat = 100

    def monter(self):
        """Monte privé, public, fabricant de main et faux gh.

        ① RÔLE — L'état de départ. ② CONTEXTE D'APPEL — `epreuves`, une fois. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — — [rend: rien] ⑥ TRAITEMENT — init des dépôts nus ; main du privé porte le faux fabricant, le
        module du jeton et une table de 3 codes ; main du public porte un fichier. ⑦ UNITÉ — — ⑧ POURQUOI — Le
        programme exige que la branche porte le fabricant et le module de main (A-543). ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit sous le dossier temporaire. ⑪ TERMINAISON — Rend la main ou lève. [sort: non]
        """
        t = self.t
        for nom in ("prive.git", "public.git"):
            git("init", "-q", "--bare", "-b", "main", os.path.join(t, nom))
        self.w = os.path.join(t, "w")
        git("clone", "-q", os.path.join(t, "prive.git"), self.w)
        git("checkout", "-q", "-b", "main", dossier=self.w)
        self.ecrire("programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py", FAUX_FABRICANT)
        self.ecrire("programmes/FORME_D_UN_JETON.py", "MOTIF = 1\n")
        self.table(["A", "B", "C"])
        self.racine = self.commit("main", "départ")
        self.main = os.path.join(t, "main")
        os.makedirs(os.path.join(self.main, "programmes"))
        os.makedirs(os.path.join(self.main, "tests"))
        for f in ("programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py", "programmes/FORME_D_UN_JETON.py",
                  "tests/LANCEMENT_DES_EPREUVES.json"):
            shutil.copy(os.path.join(self.w, f), os.path.join(self.main, f))
        pw = os.path.join(t, "pw")
        git("clone", "-q", os.path.join(t, "public.git"), pw)
        git("checkout", "-q", "-b", "main", dossier=pw)
        open(os.path.join(pw, "LISEZMOI"), "w").write("public\n")
        git("add", "-A", dossier=pw)
        git("commit", "-q", "-m", "public", dossier=pw)
        git("push", "-q", "origin", "main", dossier=pw)
        self.gh = os.path.join(t, "faux_gh")
        open(self.gh, "w").write(FAUX_GH)
        os.chmod(self.gh, 0o755)
        self.prive = os.path.join(t, "prive_clone")
        git("clone", "-q", os.path.join(t, "prive.git"), self.prive)

    def ecrire(self, chemin, texte):
        """Écrit un fichier de la copie de travail. ① RÔLE — Préparer un commit. ② CONTEXTE D'APPEL — le banc.
        ③ ENTRÉE — chemin relatif, texte. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — [rend: rien] ⑥ TRAITEMENT — open.
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit. ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        c = os.path.join(self.w, chemin)
        os.makedirs(os.path.dirname(c), exist_ok=True)
        open(c, "w").write(texte)

    def table(self, codes, familles=None):
        """Écrit la table des épreuves longues avec ces codes. ① RÔLE — La « liste » d'une branche. ② CONTEXTE
        D'APPEL — le banc. ③ ENTRÉE — codes. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — [rend: rien] ⑥ TRAITEMENT — JSON.
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit. ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        t = {c: {"chemin": "x", "arguments": []} for c in codes}
        t.update({c: {"chemin": "x", "arguments": [], "tranches": n} for c, n in (familles or {}).items()})
        self.ecrire("tests/LANCEMENT_DES_EPREUVES.json", json.dumps({"epreuves_longues": t}))

    def branche(self, nom, depuis="main"):
        """Crée une branche locale. ① RÔLE — Une version en attente. ② CONTEXTE D'APPEL — les épreuves.
        ③ ENTRÉE — nom, départ. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — [rend: rien] ⑥ TRAITEMENT — checkout -B.
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — git. ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        git("checkout", "-q", "-B", nom, depuis, dossier=self.w)

    def commit(self, nom, message):
        """Commite tout et pousse la branche ; rend la pointe.

        ① RÔLE — Une poussée. ② CONTEXTE D'APPEL — les épreuves. ③ ENTRÉE — branche, message. ④ CONDITIONS D'ENTRÉE —
        la copie est sur la branche. ⑤ SORTIE — UNE valeur : la pointe. [rend: 1] ⑥ TRAITEMENT — add, commit, push.
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — Les dates de commit d'une même seconde sont égales : l'ordre
        « plus récente d'abord » se départage alors par le nom. ⑩ EFFET — git. ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        git("add", "-A", dossier=self.w)
        git("commit", "-q", "--allow-empty", "-m", message, dossier=self.w)
        git("push", "-q", "-f", "origin", nom, dossier=self.w)
        return git("rev-parse", "HEAD", dossier=self.w).strip()

    def resultat(self, pointe, codes):
        """Dépose au privé une branche de résultat par code, comme le circuit des épreuves.

        ① RÔLE — Simuler un passage fini. ② CONTEXTE D'APPEL — les épreuves. ③ ENTRÉE — pointe jouée, codes.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — [rend: rien] ⑥ TRAITEMENT — commit orphelin portant
        rapports/epreuves_longues/<passage>/<code>/RESULTAT.json (pointe_jouee), poussé sur
        epreuves-longues/<passage>/<code>. ⑦ UNITÉ — — ⑧ POURQUOI — Forme lue par ETAT_DES_TRAVAUX.resultats_github.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — git. ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        self.n_resultat += 1
        r = os.path.join(self.t, f"res_{self.n_resultat}")
        git("init", "-q", "-b", "r", r)
        for c in codes:
            d = os.path.join(r, "rapports", "epreuves_longues", str(self.n_resultat), c)
            os.makedirs(d)
            open(os.path.join(d, "RESULTAT.json"), "w").write(json.dumps({"code_de_sortie": 0, "pointe_jouee": pointe}))
        git("add", "-A", dossier=r)
        git("commit", "-q", "-m", "resultat", dossier=r)
        for c in codes:
            git("push", "-q", os.path.join(self.t, "prive.git"), f"r:refs/heads/epreuves-longues/{self.n_resultat}/{c}",
                dossier=r)

    def passage(self, occupees="0", extra=(), heure="12:00", prioritaire="", branche_vivante="x",
                jour="2026-12-23"):   # un mercredi : les épreuves reportées ne partent que le dimanche et le lundi
        """Lance un passage du programme éprouvé ; rend (code de sortie, sortie).

        ① RÔLE — Un tour du cron. ② CONTEXTE D'APPEL — les épreuves. ③ ENTRÉE — places occupées dites par le faux gh,
        options en plus. ④ CONDITIONS D'ENTRÉE — monté. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — python3 -B
        ALIMENTER_GITHUB.py avec --ranger. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse aux dépôts
        nus. ⑪ TERMINAISON — Borné à 300 s. [sort: non]
        """
        env = dict(os.environ, FAUX_GH_OCCUPEES=occupees, FAUX_GH_PRIORITAIRE=prioritaire,
                   FAUX_GH_BRANCHE=branche_vivante)
        r = subprocess.run([sys.executable, "-B", os.path.join(self.programmes, "ALIMENTER_GITHUB.py"),
                            "--prive=" + self.prive, "--travail=" + os.path.join(self.t, "travail"),
                            "--public=essai/public", "--depot-public=" + os.path.join(self.t, "public.git"),
                            "--gh=" + self.gh, "--fabricant-main=" + os.path.join(self.main, "programmes",
                                                                                   "FABRIQUER_LE_CIRCUIT_PUBLIC.py"),
                            "--commit-file-2=" + self.racine, "--journal=" + os.path.join(self.t, "journal.log"),
                            "--journal-court=" + os.path.join(self.t, "court.txt"), "--ranger",
                            "--heure=" + heure, "--jour=" + jour] + list(extra),
                           capture_output=True, text=True, env=env, timeout=300)
        return r.returncode, r.stdout + r.stderr

    def demande_a_la_main(self, branche, texte):
        """Dépose au public, sur la branche, une demande écrite à la main (comme le Chat la déposerait).

        ① RÔLE — Simuler un envoi fait hors du programme. ② CONTEXTE D'APPEL — E13. ③ ENTRÉE — branche, texte.
        ④ CONDITIONS D'ENTRÉE — la branche existe au public. ⑤ SORTIE — — [rend: rien] ⑥ TRAITEMENT — clone, fichier
        sous demandes/, commit, push. ⑦ UNITÉ — — ⑧ POURQUOI — D6 de la relecture neuve : « toutes » n'était gardé
        par aucune épreuve. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse au public du banc. ⑪ TERMINAISON — Rend la main.
        [sort: non]
        """
        c = os.path.join(self.t, "main_" + branche)
        shutil.rmtree(c, ignore_errors=True)
        git("clone", "-q", "-b", branche, os.path.join(self.t, "public.git"), c)
        os.makedirs(os.path.join(c, "demandes"), exist_ok=True)
        # un nom qu'aucun passage du banc ne prend (ceux-ci sont à la minute courante) : un fichier MODIFIÉ ne serait pas
        # une demande (le relais n'accepte qu'un ajout), et le passage de 23h59 l'aurait pris
        open(os.path.join(c, "demandes", "DEMANDE_2000-01-01_00h00.txt"), "w").write(texte)
        git("add", "-A", dossier=c)
        git("commit", "-q", "-m", "demande a la main", dossier=c)
        git("push", "-q", "origin", branche, dossier=c)

    def demandes(self, branche):
        """Rend les demandes déposées au public sur la branche : [(pointe, [codes])], de la plus ancienne.

        ① RÔLE — Compter ce qui est parti. ② CONTEXTE D'APPEL — les épreuves. ③ ENTRÉE — branche. ④ CONDITIONS
        D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — log --diff-filter=A des demandes/, lecture.
        ⑦ UNITÉ — — ⑧ POURQUOI — La demande au public est ce que le relais lit. ⑨ CE QUI CLOCHE — — ⑩ EFFET — git.
        ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        pub = os.path.join(self.t, "public.git")
        try:
            sortie = git("--git-dir=" + pub, "log", "--reverse", "--format=@%H", "--diff-filter=A", "--name-only",
                         branche, "--", "demandes/")
        except subprocess.CalledProcessError:
            return []
        rendu, commit = [], None
        for ligne in sortie.splitlines():
            if ligne.startswith("@"):
                commit = ligne[1:]
            elif ligne.strip():
                cles = dict(l.split("=", 1) for l in git("--git-dir=" + pub, "show", f"{commit}:{ligne}").splitlines())
                rendu.append((cles["pointe"], cles["epreuves"].split(",")))
        return rendu


CIRCUIT = os.path.join(ICI, "..", "circuits_publics_a_installer", "alimenter_github.yml")
GARDE_DE_BRANCHE = "    if: github.ref == 'refs/heads/main'"


def garde_du_job(texte):
    """Dit si le job « alimenter » du circuit porte la garde de branche, avant ses pas.

    ① RÔLE — L'épreuve Y1 (D2 de la relecture neuve). ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — le texte du
    circuit. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai ou faux. [rend: 1] ⑥ TRAITEMENT — les lignes du job
    entre « alimenter: » et « steps: » contiennent GARDE_DE_BRANCHE. ⑦ UNITÉ — — ⑧ POURQUOI — Sans elle, un lancement
    à la main sur une branche exécute le programme de la branche avec le jeton (A-543). ⑨ CE QUI CLOCHE — Lu au
    texte : ne prouve pas ce que GitHub en fait (non éprouvé sur GitHub). ⑩ EFFET — — ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    lignes = texte.splitlines()
    if "  alimenter:" not in lignes:
        return False
    k = lignes.index("  alimenter:")
    bloc = []
    for l in lignes[k + 1:]:
        if l.strip() == "steps:":
            break
        bloc.append(l)
    return GARDE_DE_BRANCHE in bloc


def epreuves(programmes, circuit=CIRCUIT):
    """Joue toutes les épreuves ; rend (nombre de rouges, lignes).

    ① RÔLE — Le corps du fichier. ② CONTEXTE D'APPEL — `main`, et `saboter` (par sous-processus). ③ ENTRÉE — le dossier
    des programmes. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : rouges (entier), lignes. [rend: 2]
    ⑥ TRAITEMENT — U1-U3 (fonctions pures), puis E1-E10 (passages). ⑦ UNITÉ — — ⑧ POURQUOI — En-tête.
    ⑨ CE QUI CLOCHE — Les épreuves E s'enchaînent : une rouge tôt peut en rougir d'autres. ⑩ EFFET — Montage temporaire,
    effacé. ⑪ TERMINAISON — Rend la main ; lève si le montage tombe (le code 2 de `main`). [sort: non]
    """
    lignes, rouges = [], 0

    def verdict(nom, vrai, detail=""):
        nonlocal rouges
        rouges += 0 if vrai else 1
        lignes.append(f"{'VERT ' if vrai else 'ROUGE'} {nom}{' — ' + detail if detail else ''}")

    sys.path.insert(0, programmes)
    import importlib.util
    spec = importlib.util.spec_from_file_location("alimenter_eprouve", os.path.join(programmes, "ALIMENTER_GITHUB.py"))
    A = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(A)
    verdict("Y1 le job du circuit ne tourne que sur main du public (D2)", garde_du_job(open(circuit).read()), circuit)
    # U4 (A-1559, 19-12-2026) : le motif des branches de jeu, calibré sur un cas qui doit être écarté et sur des cas
    # qui doivent rester (dont une VRAIE branche finissant par « -tranches », travail-shb1-tranches du 12-12-2026)
    ecartees = [n for n in ("travail-jouer-IND-001-RETEST-E01-tranches", "travail-temoin-2", "travail-shb1-tranches",
                            "travail-tranches-grille", "travail-jouer-x") if A.branche_de_jeu(n)]
    verdict("U4 branche de jeu du lanceur écartée ; travail-temoin-2, travail-shb1-tranches, travail-tranches-grille "
            "gardées", ecartees == ["travail-jouer-IND-001-RETEST-E01-tranches"], str(ecartees))
    lue = A.lire_une_demande(VRAIE_DEMANDE)
    verdict("U1 une vraie demande du public se lit (sa pointe, les 16 codes que porte le fichier) ; a_blanc=oui n'est "
            "pas une demande",
            lue is not None and lue[0].startswith("0d0df83dd") and len(lue[1]) == 16
            and A.lire_une_demande(VRAIE_DEMANDE + "a_blanc=oui\n") is None, str(lue and len(lue[1])))
    cand = [{"branche": "travail-r505-vieux", "pointe": "a" * 40, "heure": 100, "codes": ["X1", "X2"]},
            {"branche": "travail-r505-neuf", "pointe": "b" * 40, "heure": 200, "codes": [f"C{i}" for i in range(20)]}]
    n = 18   # le plafond du fabricant de main (PLACES_LONGUES, A-896) ; choisir() reçoit les places libres
    envois, reste = A.choisir(cand, n)
    verdict(f"U2 plus de {n} demandées → {n} parties, la plus récente d'abord, le reste compté",
            [(e[0], len(e[2])) for e in envois] == [("travail-r505-neuf", n)]
            and reste == {"travail-r505-neuf": 20 - n, "travail-r505-vieux": 2},
            f"{[(e[0], len(e[2])) for e in envois]} {reste}")
    envois, reste = A.choisir(cand, -3)
    verdict("U3 places négatives (plus d'occupées que le plafond) → rien ne part", envois == [], str(envois))

    b = Banc(programmes)
    try:
        b.monter()
        b.branche("travail-r505-essai")
        b.ecrire("programmes/x.py", "x = 1\n")
        p1 = b.commit("travail-r505-essai", "code")
        code, sortie = b.passage()
        d = b.demandes("travail-r505-essai")
        verdict("E1 pointe neuve → envoyée seule au passage suivant (A,B,C sur sa pointe)",
                code == 0 and d == [(p1, ["A", "B", "C"])], f"code {code} demandes {d} {sortie[-300:]}")
        code, sortie = b.passage()
        d = b.demandes("travail-r505-essai")
        verdict("E2 pointe déjà demandée → rien ne repart", code == 0 and len(d) == 1, f"{len(d)} demande(s)")
        b.ecrire("echanges/A_RELIRE.md", "note\n")
        p2 = b.commit("travail-r505-essai", "note")
        code, sortie = b.passage()
        d = b.demandes("travail-r505-essai")
        verdict("E3 note poussée après l'envoi, sans résultat → la nouvelle pointe est prise au passage suivant",
                code == 0 and len(d) == 2 and d[-1] == (p2, ["A", "B", "C"]), f"{d[-1:]}")
        b.resultat(p2, ["A", "B", "C"])
        b.ecrire("echanges/A_RELIRE.md", "note 2\n")
        b.commit("travail-r505-essai", "note 2")
        code, sortie = b.passage()
        d = b.demandes("travail-r505-essai")
        verdict("E4 résultats rendus sur un ancêtre de même code → une note ne relance rien",
                code == 0 and len(d) == 2, f"{len(d)} demande(s)")
        b.ecrire("programmes/x.py", "x = 2\n")
        p4 = b.commit("travail-r505-essai", "code 2")
        code, sortie = b.passage(occupees="16")
        d = b.demandes("travail-r505-essai")
        verdict("E5 16 places occupées sur 18 (A-896), listées par fiche → 2 parties, 1 laissée", code == 0 and d[-1] == (p4, ["A", "B"]),
                f"{d[-1:]}")
        code, sortie = b.passage(occupees="18")
        d2 = b.demandes("travail-r505-essai")
        verdict("E6 aucune place libre → rien ne part", code == 0 and len(d2) == len(d), f"{len(d2)} contre {len(d)}")
        code, sortie = b.passage(occupees="0")
        d = b.demandes("travail-r505-essai")
        verdict("E7 place libérée → le reste part (C seul), sans renvoyer A et B", code == 0 and d[-1] == (p4, ["C"]),
                f"{d[-1:]}")
        b.ecrire("programmes/x.py", "x = 3\n")
        p5 = b.commit("travail-r505-essai", "code 3")
        b.demande_a_la_main("travail-r505-essai", f"circuit=epreuve\nepreuves=toutes\npointe={p5}\n")
        code, sortie = b.passage()
        d = b.demandes("travail-r505-essai")
        verdict("E13 une demande « toutes » déjà déposée à la main pour la pointe → rien ne repart (D6)",
                code == 0 and [x for x in d if x[0] == p5] == [(p5, ["toutes"])], f"{[x for x in d if x[0] == p5]}")
        b.branche("travail-r505-gros")
        b.table([f"G{i}" for i in range(20)])
        pg = b.commit("travail-r505-gros", "gros")
        code, sortie = b.passage()
        dg = b.demandes("travail-r505-gros")
        verdict("E8 vingt épreuves → dix-huit au premier passage", code == 0 and len(dg) == 1 and len(dg[0][1]) == 18
                and dg[0][0] == pg, f"{[(x[0][:7], len(x[1])) for x in dg]}")
        code, sortie = b.passage()
        dg = b.demandes("travail-r505-gros")
        verdict("E9 les deux dernières au passage suivant, jamais les dix-huit déjà parties",
                code == 0 and len(dg) == 2 and dg[1][1] == ["G18", "G19"], f"{dg[1:]}")
        b.branche("travail-r505-fab")
        b.ecrire("programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py", FAUX_FABRICANT + "# modifié\n")
        b.commit("travail-r505-fab", "fabricant modifié")
        code, sortie = b.passage()
        court = open(os.path.join(b.t, "court.txt")).read()
        verdict("E10 branche qui modifie le fabricant → ATTEND L'INSTALLATION, rien ne part (A-543)",
                b.demandes("travail-r505-fab") == [] and "travail-r505-fab" in court
                and "ATTEND L'INSTALLATION" in court.split("travail-r505-fab")[-1].splitlines()[0], "")
        verdict("E15 l'écran PUBLIC ne nomme pas une branche absente du public (D7), il nomme les publiques",
                "travail-r505-fab" not in sortie and "travail-r505-essai" in sortie, sortie[-200:])
        journal = git("--git-dir=" + os.path.join(b.t, "prive.git"), "show", "alimenter/journal:JOURNAL_COURT.txt")
        verdict("E11 journal court rangé au privé : heure, pointe, épreuves envoyées, places libres",
                "ENVOYÉ" in journal and "libres" in journal and p1[:9] in journal, f"{len(journal.splitlines())} lignes")
        b.branche("travail-r505-essai", "travail-r505-essai")
        b.ecrire("programmes/x.py", "x = 4\n")
        p6 = b.commit("travail-r505-essai", "code 4")
        code, sortie = b.passage(heure="18:00")
        sans = [x for x in b.demandes("travail-r505-essai") if x[0] == p6]
        code3, sortie3 = b.passage(heure="12:00", prioritaire="circuit_du_soir.yml")
        sans_soir = [x for x in b.demandes("travail-r505-essai") if x[0] == p6]
        code4, sortie4 = b.passage(heure="12:00", prioritaire="certifier_la_version.yml")
        sans_certif = [x for x in b.demandes("travail-r505-essai") if x[0] == p6]
        code2, sortie2 = b.passage(heure="18:50")
        avec = [x for x in b.demandes("travail-r505-essai") if x[0] == p6]
        verdict("E14 de 17h50 à 18h50 (Paris) rien n'est envoyé ; à 18h50 la pointe part (A1)",
                code == 0 and sans == [] and "PAUSE DU SOIR" in sortie and code2 == 0 and len(avec) == 1,
                f"{sans} {avec}")
        verdict("E16 un passage du circuit du soir en file → rien n'est envoyé, sortie 0 (A1)",
                code3 == 0 and sans_soir == [] and "circuit_du_soir.yml" in sortie3, sortie3[-160:])
        verdict("E17 un passage de la certification en file → rien n'est envoyé, sortie 0 (A1)",
                code4 == 0 and sans_certif == [] and "certifier_la_version.yml" in sortie4, sortie4[-160:])
        b.ecrire("programmes/x.py", "x = 5\n")
        p7 = b.commit("travail-r505-essai", "code 5")
        b.branche("travail-r505-gros", "travail-r505-gros")
        b.ecrire("programmes/y.py", "y = 1\n")
        pg2 = b.commit("travail-r505-gros", "gros 2")
        code5, sortie5 = b.passage(heure="12:00,12:00,18:00", extra=("--places=40",))
        court = open(os.path.join(b.t, "court.txt")).read().splitlines()[-4:]
        # l'ordre entre les deux dépend de la seconde des commits (même seconde : le nom départage) : on exige UNE
        # partie et l'AUTRE arrêtée par la pause, quel que soit l'ordre
        parties = [n for n, pt in (("travail-r505-gros", pg2), ("travail-r505-essai", p7))
                   if [x for x in b.demandes(n) if x[0] == pt]]
        arretees = [l for l in court if "PAUSE DU SOIR" in l and ("travail-r505-gros" in l or "travail-r505-essai" in l)]
        verdict("E18 l'heure est relue avant chaque publication : la 1re part à 12h00, la 2de s'arrête à 18h00 (A2)",
                code5 == 0 and len(parties) == 1 and len(arretees) == 1 and parties[0] not in arretees[0],
                f"parties {parties} ; arrêtées {[l[:40] for l in arretees]}")
        # 09-12-2026 (demande de Jean-Luc à 16h08) : toute travail-* qui porte une note demandant des épreuves
        b.branche("travail-tranches-grille")
        b.table(["A", "B", "C"], {"GrilleR505Sabot": 6})
        b.ecrire("echanges/A_RELIRE.md", "# note\n\n" + VRAIE_NOTE_TRANCHES + "\n## suite\n- `A` hors section\n")
        pt = b.commit("travail-tranches-grille", "tranches")
        # E23 (A-1559) : une branche de jeu du lanceur, tirée d'une branche dont la note demande 6 tranches, en hérite
        # la note ; ALIMENTER ne doit rien y envoyer
        jeu = "travail-jouer-IND-001-RETEST-E01-tranches"
        b.branche(jeu, "travail-tranches-grille")
        b.ecrire("donnees/combinatoires/STRATEGIE_A_JOUER.json", '{"strategie": "IND-001-RETEST"}\n')
        b.commit(jeu, "branche de jeu")
        b.branche("travail-sans-section")
        b.ecrire("echanges/A_RELIRE.md", "# note sans section d'épreuves longues\n- `A`\n")
        b.commit("travail-sans-section", "sans section")
        code, sortie = b.passage(extra=("--places=40",))
        verdict("E23 branche de jeu du lanceur (travail-jouer-…-tranches) à note héritée → rien n'y part, et elle "
                "n'est pas au journal court", b.demandes(jeu) == [] and
                jeu not in open(os.path.join(b.t, "court.txt")).read(), str(b.demandes(jeu)))
        dt = b.demandes("travail-tranches-grille")
        verdict("E19 travail-* hors R505, VRAIE note de travail-tranches-grille → ses 6 tranches partent, et elles seules "
                "(ni la table, ni « A » hors section)",
                code == 0 and dt == [(pt, [f"GrilleR505SabotT{k}" for k in range(6)])], f"code {code} {dt} {sortie[-200:]}")
        court = open(os.path.join(b.t, "court.txt")).read()
        verdict("E20 travail-* dont la note ne demande rien → rien ne part, absente du journal court",
                b.demandes("travail-sans-section") == [] and "travail-sans-section" not in court, "")
        b.branche("travail-tranches-grille", "travail-tranches-grille")
        b.ecrire("echanges/A_RELIRE.md", "# note\n\n" + VRAIE_NOTE_TRANCHES + "\n## suite (note relue)\n")
        pt2 = b.commit("travail-tranches-grille", "note poussée après l'envoi")
        code, sortie = b.passage(occupees="6", branche_vivante="travail-tranches-grille")
        vivant = [x for x in b.demandes("travail-tranches-grille") if x[0] == pt2]
        code2, sortie2 = b.passage(occupees="6", branche_vivante="autre")
        fini = [x for x in b.demandes("travail-tranches-grille") if x[0] == pt2]
        verdict("E21 note poussée juste après l'envoi : passage de la branche vivant → rien ne repart ; passage fini sans "
                "résultat (refusé) → la nouvelle pointe part",
                code == 0 and vivant == [] and code2 == 0 and fini == [(pt2, [f"GrilleR505SabotT{k}" for k in range(6)])],
                f"{vivant} {fini}")
        b.branche("travail-r505-note", "main")
        b.table(["A", "B", "C"], {"Fam": 2})
        b.ecrire("echanges/A_RELIRE.md", "## ÉPREUVES LONGUES A JOUER SUR GITHUB\n- `FamT1`\n- `B`\n- `Fam`\n- `Inconnue`\n")
        pn = b.commit("travail-r505-note", "r505 avec note")
        code, sortie = b.passage(extra=("--places=40",))
        dn = b.demandes("travail-r505-note")
        court = open(os.path.join(b.t, "court.txt")).read().split("travail-r505-note")[-1].splitlines()[0]
        verdict("E22 travail-r505-* avec note → sa table (A,B,C) plus la tranche de la note ; une famille nommée seule (que le "
                "relais ne joue pas) et un nom inconnu ne partent pas "
                "ni ne prend de place, et est dit HORS DU RELAIS", code == 0 and dn == [(pn, ["A", "B", "C", "FamT1"])]
                and "HORS DU RELAIS : Fam,Inconnue" in court and "A,B,C,FamT1 (4)" in court, f"{dn} {court}")
        # W1 à W6 (23-12-2026, point ④ d'A-1370) : la demande des épreuves reportées, sur main. La règle est remplacée par
        # une liste témoin (la vraie est éprouvée par tests/EPREUVES_DU_PASSAGE_COMPLET_Mer_23-12-2026.py, P8)
        from datetime import datetime, timedelta
        import types
        temoin = os.path.join(b.t, "temoin")
        os.makedirs(temoin)
        open(os.path.join(temoin, "JUGER_LES_REPORTES.py"), "w").write(
            "def codes_a_rejouer(racine):\n    return ['A', 'B', 'C']\n")
        garde, A.ICI = A.ICI, temoin
        dim = datetime.now(A.P.PARIS)
        dim = (dim - timedelta(days=(dim.weekday() - 6) % 7)).replace(hour=12)   # le dernier dimanche, ou aujourd'hui
        trav = os.path.join(b.t, "travail_w")
        base = os.path.join(trav, "base")
        def reportes(blanc=False, vivante=False):
            git("fetch", "-q", "origin", dossier=b.prive)
            shutil.rmtree(base, ignore_errors=True)
            git("clone", "-q", "--no-checkout", os.path.join(b.t, "public.git"), base)
            o = types.SimpleNamespace(prive=b.prive, travail=trav, a_blanc=blanc,
                                      fabricant_main=os.path.join(b.main, "programmes", "FABRIQUER_LE_CIRCUIT_PUBLIC.py"))
            return A.demander_les_reportes(o, base, A.E.resultats_github(b.prive)[0], vivante, dim,
                                           A.P.Journal(os.path.join(b.t, "w.log")))
        try:
            os.makedirs(trav)
            pm = git("rev-parse", "main", dossier=b.w).strip()
            blanc = reportes(blanc=True)
            verdict("W1 à blanc → rien n'est déposé sur main, la demande est dite",
                    blanc[0] == A.P.A_BLANC and "A,B,C" in blanc[1] and b.demandes("main") == [], str(blanc))
            b.resultat(pm, ["B"])          # rendu maintenant, donc depuis samedi : B n'est pas redemandé
            un = reportes()
            verdict("W2 le week-end → UNE demande sur main, pointe de main, tous les codes reportés sauf celui déjà rendu",
                    un[0] == A.P.FAITE and un[2] == 2 and b.demandes("main") == [(pm, ["A", "C"])], f"{un} {b.demandes('main')}")
            deux = reportes()
            verdict("W3 passage suivant → jamais deux fois ; les codes sans résultat sont nommés",
                    deux[0] == A.RIEN_A_JOUER and "A,C" in deux[1] and len(b.demandes("main")) == 1, str(deux))
            A.ICI = os.path.join(b.t, "absent")
            try:
                reportes()
                leve = False
            except OSError:
                leve = True
            verdict("W4 règle illisible → l'erreur remonte, jamais une liste vide", leve)
        finally:
            A.ICI = garde
        b.branche("travail-r505-dimanche", "main")
        b.ecrire("programmes/Z.py", "Z = 1\n")
        pz = b.commit("travail-r505-dimanche", "branche du dimanche")
        # la vraie règle, sur ce dépôt du banc dont la table n'a pas la forme attendue : elle tombe, le programme le DIT, finit
        # rouge, et sert quand même la branche en attente
        code, sortie = b.passage(jour="2026-12-27", extra=("--places=40",))
        court = open(os.path.join(b.t, "court.txt")).read().splitlines()
        verdict("W5 dimanche, règle qui tombe → code 1, ligne « main, épreuves reportées : ÉCHEC », la branche en attente part",
                code == 1 and "main, épreuves reportées : ÉCHEC" in court[-1]
                and [p for p, _ in b.demandes("travail-r505-dimanche")][-1:] == [pz], f"code {code} {court[-1]} {[p[:9] for p, _ in b.demandes('travail-r505-dimanche')]} {pz[:9]} "
                + " ".join(l for l in court if "dimanche" in l)[:300])
        code, sortie = b.passage(jour="2026-12-26")
        court = open(os.path.join(b.t, "court.txt")).read().splitlines()
        code2, _ = b.passage(jour="2026-12-27", prioritaire="certifier_la_version.yml")
        court2 = open(os.path.join(b.t, "court.txt")).read().splitlines()
        verdict("W6 samedi → rien ; dimanche, certification en cours → rien, elle passe d'abord",
                code == 0 and "reportées" not in court[-1] and code2 == 0 and "reportées" not in court2[-1]
                and "ATTENTE" in court2[-1], f"{court[-1]} / {court2[-1]}")
        avant = len(b.demandes("travail-r505-gros"))
        code, sortie = b.passage(occupees="panne")
        verdict("E12 gh illisible → IMPOSSIBLE (code 2), rien n'est envoyé",
                code == 2 and len(b.demandes("travail-r505-gros")) == avant, f"code {code}")
    finally:
        shutil.rmtree(b.t, ignore_errors=True)
    return rouges, lignes


SABOTAGES = (
    ("S1 contrôle « déjà joué » retiré", "ALIMENTER_GITHUB.py",
     "def deja_joue(code, pointe, pointes_du_meme_code, resultats, demandes, simples):",
     "def deja_joue(code, pointe, pointes_du_meme_code, resultats, demandes, simples):\n    return False"),
    ("S2 plafond des places retiré", "ALIMENTER_GITHUB.py", "pris = c[\"codes\"][:restant]", "pris = c[\"codes\"]"),
    ("S3 « même code » des ancêtres retiré", "ALIMENTER_GITHUB.py",
     "memes = [q for q in resultats if q in ancetres and E.meme_code(prive, q, pointe)]", "memes = [pointe]"),
    ("S4 ordre « la plus récente d'abord » inversé", "ALIMENTER_GITHUB.py",
     "key=lambda x: (-x[\"heure\"], x[\"branche\"])", "key=lambda x: (x[\"heure\"], x[\"branche\"])"),
    ("S5 les demandes publiques ne sont plus lues", "ALIMENTER_GITHUB.py",
     "demandes = demandes_publiques(base, [b[\"branche\"] for b in branches], journal)", "demandes = {}"),
    ("S6 « toutes » n'est plus lu (sabotage du relecteur)", "ALIMENTER_GITHUB.py",
     "return code in demande or (\"toutes\" in demande and code in simples)", "return code in demande"),
    ("S7 pause du soir retirée", "ALIMENTER_GITHUB.py",
     "if PAUSE_DU_SOIR[0] <= hh * 60 + mm < PAUSE_DU_SOIR[1]:", "if False:"),
    ("S8 l'écran public nomme toutes les branches", "ALIMENTER_GITHUB.py", "if branche in publiques:", "if True:"),
    ("S9 places lues sur les 100 derniers passages de tous les circuits", "ALIMENTER_GITHUB.py",
     "fiches_longues, par_fiche=True)", "fiches_longues)"),
    ("S10 garde de branche retirée du circuit", "alimenter_github.yml", GARDE_DE_BRANCHE + "\n", ""),
    ("S11 le circuit du soir n'est plus regardé", "ALIMENTER_GITHUB.py",
     "prioritaires = (os.path.basename(fabricant.CIRCUIT_PUBLIC), os.path.basename(fabricant.CIRCUIT_CERTIFICATION))",
     "prioritaires = (os.path.basename(fabricant.CIRCUIT_CERTIFICATION),)"),
    ("S12 la certification n'est plus regardée", "ALIMENTER_GITHUB.py",
     "prioritaires = (os.path.basename(fabricant.CIRCUIT_PUBLIC), os.path.basename(fabricant.CIRCUIT_CERTIFICATION))",
     "prioritaires = (os.path.basename(fabricant.CIRCUIT_PUBLIC),)"),
    ("S13 l'heure n'est plus relue avant chaque publication", "ALIMENTER_GITHUB.py",
     "arret = arret or garde_du_soir(horloge, a.gh, a.public, prioritaires)", "arret = arret"),
    ("S14 la note n'est plus lue (09-12-2026)", "ALIMENTER_GITHUB.py",
     "codes, sans, _ = L.codes_a_jouer(note, table if isinstance(table, dict) else {}, fabricant)",
     "codes, sans = [], []"),
    ("S15 les tranches ne sont plus admises au relais publié", "PUBLIER_LES_VERSIONS_EN_ATTENTE.py",
     "connus = connus + tranches_du_relais(fabricant, journal)", "connus = connus"),
    ("S16 un passage vivant de la branche n'est plus regardé", "ALIMENTER_GITHUB.py",
     "vivante=branche in branches_vivantes)", "vivante=False)"),
    ("S17 seules les travail-r505-* sont examinées", "ALIMENTER_GITHUB.py",
     "elif maintenant - int(date) <= P.FRAICHEUR_S:", "elif False:"),
    ("S18 la table entière se joue sur toute travail-*", "ALIMENTER_GITHUB.py",
     "codes = list(simples) if b[\"table\"] else []", "codes = list(simples)"),
    ("S20 les branches de jeu du lanceur ne sont plus écartées (A-1559)", "ALIMENTER_GITHUB.py",
     "    return CONTRAT.branche_de_jeu(nom)", "    return False"),
    # 20-12-2026 : la forme vit dans CONTRATS_DES_FICHIERS (ETAT_DES_TRAVAUX, lu par le juge, ne charge plus ALIMENTER)
    ("S21 suffixe « -tranches » seul : une vraie version en attente écartée (A-1559)", "CONTRATS_DES_FICHIERS.py",
     'MOTIF_DES_BRANCHES_DE_JEU = _re.compile(r"^travail-jouer-[A-Za-z0-9._-]+-tranches$")',
     'MOTIF_DES_BRANCHES_DE_JEU = _re.compile(r"-tranches$")'),
    ("S22 les épreuves reportées partent tous les jours", "ALIMENTER_GITHUB.py",
     "JOURS_DES_REPORTES = (6, 0) ", "JOURS_DES_REPORTES = (0, 1, 2, 3, 4, 5, 6) "),
    ("S23 les demandes déjà déposées sur main ne sont plus lues", "ALIMENTER_GITHUB.py",
     'recents, demandes_publiques(base, ["main"], journal)', "recents, {}"),
    ("S24 les résultats du week-end ne sont plus lus", "ALIMENTER_GITHUB.py",
     "    recents = {p: v for p, v in recents.items() if v}\n", "    recents = {}\n"),
    ("S25 règle illisible tue sans rien dire", "ALIMENTER_GITHUB.py",
     'P.ECHEC, f"épreuves reportées illisibles', 'RIEN_A_JOUER, f"épreuves reportées illisibles'),
    ("S19 un nom de la note hors du relais part quand même", "ALIMENTER_GITHUB.py",
     "if c not in codes and (c in simples or c in tranches)]", "if c not in codes]"),
)


def saboter(programmes, circuit=CIRCUIT):
    """Rejoue les épreuves contre chaque copie sabotée ; rend le nombre de sabotages restés verts.

    ① RÔLE — Montrer que chaque épreuve mord (une épreuve verte quand on retire ce qu'elle teste est une décoration).
    ② CONTEXTE D'APPEL — `main`, avec --sabotages. ③ ENTRÉE — le dossier des programmes. ④ CONDITIONS D'ENTRÉE — Chaque
    texte saboté est présent UNE fois (sinon le sabotage est compté comme non posé, donc vert : rouge du bilan).
    ⑤ SORTIE — UNE valeur : le nombre de sabotages non mordus. [rend: 1] ⑥ TRAITEMENT — copie des trois programmes,
    remplacement, sous-processus de ce fichier avec --programmes. ⑦ UNITÉ — — ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Dossiers temporaires, effacés. ⑪ TERMINAISON — Rend la main ; chaque sous-processus borné à 900 s.
    [sort: non]
    """
    verts = 0
    for nom, fichier, avant, apres in SABOTAGES:
        d = tempfile.mkdtemp(prefix="sabot_alim_")
        try:
            for f in TROIS:
                shutil.copy(os.path.join(programmes, f), os.path.join(d, f))
            shutil.copy(circuit, os.path.join(d, "alimenter_github.yml"))
            c = os.path.join(d, fichier)
            texte = open(c).read()
            if texte.count(avant) != 1:
                print(f"NON POSÉ {nom} (texte trouvé {texte.count(avant)} fois)")
                verts += 1
                continue
            open(c, "w").write(texte.replace(avant, apres))
            r = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--programmes=" + d,
                                "--circuit=" + os.path.join(d, "alimenter_github.yml")],
                               capture_output=True, text=True, timeout=900)
            rougies = [l for l in r.stdout.splitlines() if l.startswith("ROUGE")]
            mord = r.returncode == 1 and rougies
            verts += 0 if mord else 1
            print(f"{'MORD   ' if mord else 'VERT !!'} {nom} → {len(rougies)} rouge(s) : "
                  + " | ".join(l[6:40] for l in rougies[:4]))
        finally:
            shutil.rmtree(d, ignore_errors=True)
    return verts


def main():
    """Lit les options, joue, sort.

    ① RÔLE — En-tête. ② CONTEXTE D'APPEL — La ligne de commande. ③ ENTRÉE — --programmes, --sabotages.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien : sort par 0, 1 ou 2. [rend: rien] ⑥ TRAITEMENT — `epreuves` ou
    `saboter`. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — sys.exit. [sort: oui]
    """
    programmes = os.path.join(ICI, "..", "programmes")
    circuit = CIRCUIT
    for a in sys.argv[1:]:
        if not a.startswith("--"):   # la racine d'une copie (« {copie} » de tests/LANCEMENT_DES_EPREUVES.json)
            programmes = os.path.join(a, "programmes")
            circuit = os.path.join(a, "circuits_publics_a_installer", "alimenter_github.yml")
        if a.startswith("--programmes="):
            programmes = a.split("=", 1)[1]
        if a.startswith("--circuit="):
            circuit = a.split("=", 1)[1]
    programmes = os.path.abspath(programmes)
    if "--sabotages" in sys.argv[1:]:
        verts = saboter(programmes, circuit)
        print(f"BILAN SABOTAGES : {len(SABOTAGES) - verts}/{len(SABOTAGES)} mordus")
        sys.exit(1 if verts else 0)
    try:
        rouges, lignes = epreuves(programmes, circuit)
    except Exception as e:  # le montage ou un geste du banc est tombé : jamais un vert (R-734)
        print(f"MONTAGE IMPOSSIBLE : {type(e).__name__} : {str(e)[:300]}")
        sys.exit(2)
    print("\n".join(lignes))
    print(f"BILAN : {len(lignes) - rouges}/{len(lignes)} vertes")
    sys.exit(1 if rouges else 0)


if __name__ == "__main__":
    main()
