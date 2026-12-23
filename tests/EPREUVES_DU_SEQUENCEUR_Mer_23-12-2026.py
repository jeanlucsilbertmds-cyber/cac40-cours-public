#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SEQUENCEUR_Mer_23-12-2026.py — Mer 23-12-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Éprouve programmes/ENCHAINER_LES_STRATEGIES.py (A-1494). Rien ne touche GitHub : le dépôt privé est un dépôt git local jetable, gh est un faux, le lanceur est une
doublure qui tient son fichier d'état comme le vrai, l'heure est imposée. Chaque appel du séquenceur part d'un clone NEUF :
une machine neuve à chaque fois. Puis des SABOTAGES : chacun change une ligne du programme et doit faire tomber le cas nommé.

USAGE
    python3 -B tests/EPREUVES_DU_SEQUENCEUR_Mer_23-12-2026.py <source> [--sans-sabotages] [--seulement=C1,S5]

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main, par la certification, ou sur GitHub (code « Sequenceur »).
③ ENTRÉE — `<source>` : la racine éprouvée. VRAIES lignes (R-732) : la fiche et le tableau de réglages d'IND-003-RETEST,
  IND-001-RETEST et FORCE-REL-252, pris dans <source>/donnees ; le vrai lanceur, pour C3 et C10.
④ CONDITIONS D'ENTRÉE — git.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 un cas tombe, ou un sabotage ne mord pas · 2 rien n'a pu être éprouvé.
⑥ TRAITEMENT — les cas ; puis, par sabotage, les seuls cas qu'il doit faire tomber, dans un autre processus.
⑦ UNITÉ — minutes simulées.
⑧ POURQUOI — R-731, R-732.
⑨ CE QUI CLOCHE — Le vrai GitHub, un vrai réseau et le vrai lanceur de bout en bout ne sont pas joués.
⑩ EFFET — Un dossier temporaire, effacé.
⑪ TERMINAISON — Les lanceurs en doublure dorment 60 secondes au plus ; chaque sabotage à 600 s. [sort: oui — code]
"""
import datetime
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import traceback

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
ADRESSE = "https://epreuve.invalid/sequenceur"
A, B, D = "IND-003-RETEST", "IND-001-RETEST", "FORCE-REL-252"
ACCORD = "Jean-Luc le 23-12-2026|A-1624"   # A-1624 : vraie ligne du BACKLOG (R-732)
CODES = ["MoulGenT%d" % k for k in range(3)]

DOUBLURE = r'''
import csv, io, json, os, signal, subprocess, sys, time
F, racine, sid, essai = os.environ["FAUX_LANCEUR"], sys.argv[1], sys.argv[2], sys.argv[3]
clone = [a for a in sys.argv if a.startswith("--sur-github=")][0].split("=", 1)[1]
def git(*a, **k): return subprocess.run(["git", "-C", clone, "-c", "user.name=e", "-c", "user.email=e@e", *a], capture_output=True, text=True, check=True, **k).stdout.strip()
git("fetch", "-q", "origin")
base = git("rev-parse", "refs/remotes/origin/main")
def noter(quoi): open(F + "/appels.jsonl", "a").write(json.dumps({"sid": sid, "quoi": quoi, "base": base, "args": sys.argv[4:], "git": os.path.exists(racine + "/.git"), "la": os.path.exists(racine + "/donnees")}) + "\n")
modes = json.load(open(F + "/modes.json")); mode = modes.get(sid, "normal")
ch = "%s/CHAINE_%s_%s" % (racine, sid, essai); os.makedirs(ch)
etat = {"tranches": 3}
def ecrire(statut, message):
    etat.update(statut=statut, message=message)
    open(ch + "/x.tmp", "w").write(json.dumps(etat)); os.replace(ch + "/x.tmp", ch + "/ETAT_DU_LANCEUR.json")
CARNET = "refs/heads/carnet/resultats-des-strategies"
git("fetch", "-q", "origin", "+%s:refs/lus/carnet" % CARNET)
index = git("show", "refs/lus/carnet:INDEX_DU_CARNET.csv")
def ranger(resultat, retenues, fiche):
    champs = index.splitlines()[0].split(","); s = io.StringIO()
    ident = "%s_%d" % (sid, time.time_ns())
    csv.writer(s, lineterminator="\n").writerow([{"id_lancement": ident, "strategie": sid, "essai": essai, "resultat": resultat, "retenues_par_le_tri": retenues, "commit_du_code": base}.get(c, "") for c in champs])
    o = git("hash-object", "-w", "--stdin", input=index + "\n" + s.getvalue())
    d = git("mktree", input="100644 blob %s\t%s\n" % (o, "FICHE_X.csv" if fiche else "TRI.csv"))
    reste = [l for l in git("ls-tree", "refs/lus/carnet").splitlines() if not l.endswith("\tINDEX_DU_CARNET.csv")]
    a = git("mktree", input="\n".join(reste + ["100644 blob %s\tINDEX_DU_CARNET.csv" % o, "040000 tree %s\t%s" % (d, ident)]) + "\n")
    if mode != "non_range": git("push", "-q", "origin", "%s:%s" % (git("commit-tree", a, "-p", "refs/lus/carnet", "-m", "r"), CARNET))
    etat["carnet"] = {"id_lancement": ident, "empreintes": {"cours_joues": "donnees/COURS_FACTICES.csv", "detail": [["code", "programmes/JOUER_LES_VERSIONS.py", "x"], ["lecture", "note.txt", "x"]]}}
if mode == "lent": noter("lent"); time.sleep(4)
if mode == "tue": noter(mode); os.kill(os.getpid(), signal.SIGKILL)
if mode in ("panne", "impossible", "menteur"):
    noter(mode); ecrire("ÉCHEC", "panne voulue " + mode); sys.exit({"panne": 1, "impossible": 2, "menteur": 0}[mode])
if any(l["strategie"] == sid and l["commit_du_code"] == base for l in csv.DictReader(io.StringIO(index))) and not any(a.startswith("--rejeu-voulu=") for a in sys.argv):
    noter("refus du carnet"); ecrire("ÉCHEC", "REFUS : TRANCHES DÉJÀ JOUÉES"); sys.exit(1)
branche = "travail-jouer-%s-%s-tranches" % (sid, essai)
la = git("ls-remote", "origin", "refs/heads/" + branche).split()
if la:
    git("fetch", "-q", "origin", "+refs/heads/%s:refs/remotes/origin/%s" % (branche, branche))
    if git("merge-base", base, la[0]) != base: noter("MAIN A AVANCÉ"); sys.exit(1)
    pointe = la[0]
else:
    o = git("hash-object", "-w", "--stdin", input=json.dumps({"strategie": sid, "essai": essai}))
    git("read-tree", base); git("update-index", "--add", "--cacheinfo", "100644,%s,donnees/combinatoires/STRATEGIE_A_JOUER.json" % o)
    pointe = git("commit-tree", git("write-tree"), "-p", base, "-m", "jeu " + sid)
    git("push", "-q", "origin", pointe + ":refs/heads/" + branche)
etat["branche_de_jeu"] = {"branche": branche, "pointe": pointe}
verts = {}
for l in git("ls-remote", "origin", "refs/heads/epreuves-longues/*").splitlines():
    ref = l.split("\t")[1]; git("fetch", "-q", "origin", "+%s:refs/lus/x" % ref); passage, code = ref.split("/")[-2:]
    r = json.loads(git("show", "refs/lus/x:rapports/epreuves_longues/%s/%s/RESULTAT.json" % (passage, code)))
    if r["pointe_jouee"] == pointe and r["code_de_sortie"] == 0: verts[code] = 1
if len(verts) < 3 and la and json.load(open(F + "/vivants.json")):
    noter("attend les vivants"); ecrire("EN COURS", "② sur GitHub, reprise : attente de la fin des passages vivants sur x"); time.sleep(60)
if len(verts) < 3:
    noter("envoi de %d" % (3 - len(verts))); ecrire("EN COURS", "② sur GitHub, tour 1 : attente des tranches 0,1,2, relevé 1"); time.sleep(60)
noter("rassemble")
if mode == "vide":
    ranger(os.environ["AUCUNE_OPERATION"], "", True); ecrire("ÉCHEC", "aucune opération"); sys.exit(1)
ranger("VERSIONS JOUÉES", modes.get("retenues", 0), mode != "sans_fiche")
if mode == "juge_en_panne": ecrire("ÉCHEC", "étape juger : code 1"); sys.exit(1)
etat["examen_final"] = "EN ATTENTE"
if mode == "sans_fiche": ecrire("CONTRÔLE IMPOSSIBLE", "TERMINÉ ; FICHE COMPLÈTE NON FAITE"); sys.exit(2)
ecrire("TERMINÉ", "TERMINÉ")
'''
FAUX_GH = '#!/bin/sh\ncase "$*" in *epreuves_longues*) cat "$FAUX_LANCEUR/vivants.json";; *) echo "[]";; esac\n'


def charger(chemin, nom):
    """Charge un programme par son chemin. [rend: 1] ①–⑪ : outil ; exécute son code de tête. [sort: non]"""
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def git(d, *a, entree=None):
    """git dans `d` ; rend sa sortie, lève s'il échoue. [rend: 1] ①–⑪ : outil, borné à 120 s. [sort: non]"""
    return subprocess.run(["git", "-C", d, "-c", "user.name=e", "-c", "user.email=e@e", *a], capture_output=True, text=True,
                          check=True, timeout=120, input=entree).stdout.strip()


class Monde:
    """Un dépôt privé jetable, son faux GitHub et une horloge. ①–⑪ : outil des cas. [rend: rien] [sort: non]"""

    def __init__(self, S, EL, source, d):
        """Fabrique le dépôt : vrais programmes sauf le lanceur, vraies fiches, vrais réglages, carnet qui connaît A, B et D.
        [rend: rien] ①–⑪ : écrit sous `d` ; remplace l'heure du programme par la sienne. [sort: non]"""
        self.S, self.d, self.n, self.minute = S, d, 0, 0
        self.distant, self.faux = os.path.join(d, "distant.git"), os.path.join(d, "faux")
        atelier = os.path.join(d, "atelier")
        os.makedirs(self.faux)
        os.makedirs(atelier)
        git(d, "init", "-q", "--bare", "-b", "main", self.distant)
        premier = EL.poser_le_premier_commit(self.distant)
        git(atelier, "init", "-q", "-b", "main")
        shutil.copytree(os.path.join(source, "programmes"), os.path.join(atelier, "programmes"),
                        ignore=lambda _d, noms: [n for n in noms if not n.endswith(".py")])
        for rel in ["tests/LANCEMENT_DES_EPREUVES.json", S.L.C.REGISTRE_DES_STRATEGIES] + [
                S.L.TABLEAU_VALIDE % (s, "E01") for s in (A, B, D)]:
            os.makedirs(os.path.dirname(os.path.join(atelier, rel)), exist_ok=True)
            shutil.copyfile(os.path.join(source, rel), os.path.join(atelier, rel))
        with open(os.path.join(atelier, "programmes", "LANCER_UNE_STRATEGIE.py"), "w", encoding="utf-8") as fh:
            fh.write(DOUBLURE)
        with open(os.path.join(atelier, "donnees", "REGLAGES_DU_REGISTRE_DES_ESSAIS.csv"), "w", encoding="utf-8") as fh:
            fh.write(EL.reglages_du_carnet().replace(EL.ADRESSE_DU_CARNET, ADRESSE))
        with open(os.path.join(source, "BACKLOG_DECISIONS.md"), encoding="utf-8") as fh, \
                open(os.path.join(atelier, "BACKLOG_DECISIONS.md"), "w", encoding="utf-8") as sortie:
            sortie.writelines(l for l in fh if l.startswith("| A-1624 |"))
        assert premier in EL.reglages_du_carnet()
        self.atelier = atelier
        git(atelier, "remote", "add", "origin", self.distant)
        self.depart = self.pousser_main("départ")
        self.au_carnet(A, B, D)
        gh = os.path.join(d, "gh")
        with open(gh, "w", encoding="utf-8") as fh:
            fh.write(FAUX_GH)
        os.chmod(gh, 0o755)
        os.environ.update(LIVRER_GH=gh, FAUX_LANCEUR=self.faux, AUCUNE_OPERATION=S.L.C.RESULTAT_AUCUNE_OPERATION)
        self.modes()
        self.vivants(0)
        S.maintenant, S.PAS_S, S.REGLAGES = self.heure, 0.1, os.path.join(d, "reglages.csv")
        with open(os.path.join(source, "donnees", "REGLAGES_DU_SEQUENCEUR.csv"), encoding="utf-8") as fh:
            self.reglages = fh.read()
        self.place("0.1")

    def place(self, go):
        """Règle la place libre exigée. [rend: rien] ①–⑪ : réécrit les réglages de ce monde. [sort: non]"""
        with open(self.S.REGLAGES, "w", encoding="utf-8") as fh:
            fh.write(self.reglages.replace("place_libre_go,4,", "place_libre_go,%s," % go))

    def pousser_main(self, texte):
        """Fait avancer main. [rend: 1] ①–⑪ : une note neuve, poussée ; rend le commit. [sort: non]"""
        with open(os.path.join(self.atelier, "note.txt"), "a", encoding="utf-8") as fh:
            fh.write(texte + "\n")
        git(self.atelier, "add", "-A")
        git(self.atelier, "commit", "-q", "-m", texte)
        git(self.atelier, "push", "-q", "origin", "main")
        return git(self.atelier, "rev-parse", "HEAD")

    def au_carnet(self, *sids, fiche=True, commit=None):
        """Refait le carnet : une ligne et un dossier par stratégie. [rend: rien] ①–⑪ : `fiche` : le dossier porte la fiche
        complète ; `commit` : le code du lancement (le départ, par défaut). [sort: non]"""
        C, ref = self.S.L.C, "refs/heads/" + self.S.L.C.BRANCHE_DU_CARNET
        lignes = [dict(dict.fromkeys(C.CARNET_DES_RESULTATS, ""), id_lancement=s, strategie=s, essai="E01",
                       resultat=C.CARNET_VERSIONS_JOUEES, commit_du_code=commit or self.depart) for s in sids]
        objet = git(self.distant, "hash-object", "-w", "--stdin",
                    entree=self.S.K.ecrire_table(lignes, C.CARNET_DES_RESULTATS).decode())
        dossier = git(self.distant, "mktree", entree="100644 blob %s\t%s\n" % (objet, "FICHE_X.csv" if fiche else "TRI.csv"))
        arbre = git(self.distant, "mktree", entree="100644 blob %s\t%s\n" % (objet, C.INDEX_DU_CARNET) + "".join(
            "040000 tree %s\t%s\n" % (dossier, s) for s in sids))
        git(self.distant, "update-ref", ref, git(self.distant, "commit-tree", arbre, "-p", ref, "-m", "carnet"))

    def modes(self, **m):
        """Dit à la doublure comment se conduire, par stratégie. [rend: rien] ①–⑪ : écrit. [sort: non]"""
        with open(os.path.join(self.faux, "modes.json"), "w", encoding="utf-8") as fh:
            json.dump({k.replace("_", "-"): v for k, v in m.items()}, fh)

    def vivants(self, n):
        """Dit au faux gh combien de passages vivent. [rend: rien] ①–⑪ : écrit. [sort: non]"""
        with open(os.path.join(self.faux, "vivants.json"), "w", encoding="utf-8") as fh:
            json.dump([{"databaseId": i, "status": "in_progress"} for i in range(n)], fh)

    def machine(self):
        """Rend un clone neuf du dépôt privé. [rend: 1] ①–⑪ : une machine neuve. [sort: non]"""
        self.n += 1
        c = os.path.join(self.d, "machine%d" % self.n)
        git(self.d, "clone", "-q", self.distant, c)
        git(c, "remote", "set-url", "origin", ADRESSE)
        git(c, "config", "url.%s.insteadOf" % self.distant, ADRESSE)
        git(c, "config", "user.name", "e")
        git(c, "config", "user.email", "e@e")
        return c

    def heure(self):
        """L'heure simulée. [rend: 1] ①–⑪ : 23-12-2026 à 21h00, plus self.minute. [sort: non]"""
        return datetime.datetime(2026, 12, 23, 21, tzinfo=self.S.K.PARIS) + datetime.timedelta(minutes=self.minute)

    def passer(self, minutes=0):
        """Avance l'horloge, puis un appel du séquenceur sur une machine neuve ; rend (texte, code). [rend: 2]
        ①–⑪ : vérifie aussi que le dossier de travail est rendu vide. [sort: non]"""
        self.minute += minutes
        c = self.machine()
        travail = os.path.join(self.d, "travail")
        lignes, code = self.S.passer(c, travail)
        assert not os.path.isdir(travail) or not os.listdir(travail), "le dossier de travail n'est pas effacé"
        shutil.rmtree(c)
        return "\n".join(lignes), code

    def tomber(self, minutes=0):
        """Un appel dont la machine tombe juste avant d'écrire la fin d'ENVOYER ; bail non rendu. [rend: rien]
        ①–⑪ : `passer`, avec un `noter` qui lève comme une coupure. [sort: non]"""
        vrai = self.S.noter

        def noter(depot, appel, l):
            """Laisse passer AUTORISER, puis coupe ; le bail reste pris. [rend: rien] ①–⑪ : [sort: non]"""
            if l["etat"] != "BAIL RENDU":
                if l["etape"] != "AUTORISER":
                    raise KeyboardInterrupt
                vrai(depot, appel, l)
        self.S.noter = noter
        try:
            self.passer(minutes)
        except KeyboardInterrupt:
            pass
        finally:
            self.S.noter = vrai

    def geste(self, option, valeur, entier=False):
        """Un geste à la main ; rend la demande, ou toute la phrase. [rend: 1] ①–⑪ : avance d'une minute. [sort: non]"""
        self.minute += 1
        dit = self.S.geste(self.machine(), option, valeur)
        return dit if entier else dit.split()[-1]

    def ajouter(self, sid, accord=ACCORD):
        """Met une stratégie en file. [rend: 1] ①–⑪ : `geste`. [sort: non]"""
        return self.geste("--ajouter", "%s|E01|%s" % (sid, accord))

    def github(self, sid, sorties=(0, 0, 0), passage=9001):
        """Le faux GitHub rend les morceaux d'une stratégie. [rend: rien] ①–⑪ : une branche de résultat par morceau, sur la
        pointe de sa branche de jeu ; None : pas de résultat. [sort: non]"""
        pointe = git(self.distant, "rev-parse", "refs/heads/travail-jouer-%s-E01-tranches" % sid)
        for code, sortie in zip(CODES, sorties):
            if sortie is None:
                continue
            arbre = "100644 blob %s\tRESULTAT.json\n" % git(self.distant, "hash-object", "-w", "--stdin", entree=json.dumps(
                {"pointe_jouee": pointe, "code_de_sortie": sortie}))
            for nom in (code, str(passage), "epreuves_longues", "rapports"):
                arbre = "040000 tree %s\t%s\n" % (git(self.distant, "mktree", entree=arbre), nom)
            git(self.distant, "update-ref", "refs/heads/epreuves-longues/%d/%s" % (passage, code),
                git(self.distant, "commit-tree", git(self.distant, "mktree", entree=arbre), "-m", "r"))

    def appels(self, sid=None):
        """Les appels reçus par la doublure. [rend: 1] ①–⑪ : lit. [sort: non]"""
        chemin = os.path.join(self.faux, "appels.jsonl")
        if not os.path.exists(chemin):
            return []
        with open(chemin, encoding="utf-8") as fh:
            return [a for a in map(json.loads, fh) if sid in (None, a["sid"])]

    def quoi(self, sid=None):
        """Ce que la doublure a fait, dans l'ordre. [rend: 1] ①–⑪ : `appels`. [sort: non]"""
        return [a["quoi"] for a in self.appels(sid)]

    def changer(self, chemin, fonction):
        """Change un fichier de main. [rend: 1] ①–⑪ : `fonction` du texte ; pousse. [sort: non]"""
        plein = os.path.join(self.atelier, chemin)
        texte = ""
        if os.path.exists(plein):
            with open(plein, encoding="utf-8") as fh:
                texte = fh.read()
        with open(plein, "w", encoding="utf-8") as fh:
            fh.write(fonction(texte))
        return self.pousser_main("change " + chemin)

    def journal(self, demande, baux=False):
        """Les (étape, état) d'une demande, lus au dépôt distant. [rend: 1] ①–⑪ : lit ; les baux si demandés. [sort: non]"""
        return [(l["etape"], l["etat"]) for l in self.S.lire_la_branche(self.machine())[2]
                if l["demande"] == demande and (baux or not l["etat"].startswith("BAIL"))]


def exiger(vrai, quoi):
    """Lève si la condition est fausse. [rend: rien] ①–⑪ : outil. [sort: non]"""
    if not vrai:
        raise AssertionError(quoi)


def c1(M):
    """D'un bout à l'autre, deux stratégies, une machine neuve à chaque appel ; bail pris et rendu. [rend: rien] ①–⑪ : cas.
    [sort: non]"""
    m = M()
    a, b = m.ajouter(A), m.ajouter(B)
    t, code = m.passer()
    exiger(code == 0 and m.quoi() == ["envoi de 3"] and t.splitlines()[:2] == [
        "EN COURS : %s E01, calcul sur GitHub — 0 morceaux finis sur 3, 0 série(s) en cours, envoyés il y a 0 min ; fin prévue : non connue" % A,
        "ENSUITE : %s E01" % B], (t, code, m.quoi()))
    t, code = m.passer(5)
    exiger(code == 0 and "0 morceaux finis sur 3" in t and len(m.quoi()) == 1, (t, code, m.quoi()))
    m.github(A)
    t, code = m.passer(60)
    exiger(m.quoi() == ["envoi de 3", "rassemble", "envoi de 3"] and m.quoi(B) == ["envoi de 3"], (t, m.quoi()))
    # la première attente a duré 65 min (21h02 → 22h07) : la fin de la seconde est prévue 65 min après son envoi
    exiger(t.splitlines()[0].endswith("fin prévue : vers 23h12") and t.splitlines()[1] == "ENSUITE : rien d'autre dans la file", t)
    exiger(m.journal(a) == [(e, "LIVRÉ") for e in m.S.ETAPES] and "aucune version retenue" in t, (t, m.journal(a)))
    m.github(B, passage=9002)
    t, code = m.passer(60)
    exiger(code == 0 and "file finie" in t and m.journal(b)[-1] == ("JUGER", "LIVRÉ") and "DÉCISION" not in t, (t, code))
    exiger(m.S.bail_de(m.S.lire_la_branche(m.machine())[2]) is None, "bail non rendu")
    for x in m.appels():
        exiger(x["la"] and not x["git"] and not any("--depot" in o for o in x["args"]), x)
        exiger("--rejeu-voulu=Jean-Luc le 23-12-2026, A-1624" in x["args"], x)


def c2(M):
    """main avance entre l'envoi et le rassemblement : même version du code, rien n'est rejoué. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a = m.ajouter(A)
    m.passer()
    neuf = m.pousser_main("circuit du soir")
    m.github(A)
    t, _ = m.passer(60)
    bases = {x["base"] for x in m.appels()}
    exiger(m.quoi() == ["envoi de 3", "rassemble"] and len(bases) == 1 and neuf not in bases, (t, m.appels()))
    exiger(m.journal(a)[-1] == ("JUGER", "LIVRÉ"), t)


def c3(M):
    """Le VRAI poser_la_branche_de_jeu, dans deux clones figés, main ayant avancé : la branche est REPRISE ; dans un clone
    ordinaire, le même geste ouvre une autre branche. [rend: rien] ①–⑪ : cas ; montre que le gel est nécessaire. [sort: non]"""
    m = M()
    base = git(m.distant, "rev-parse", "main")

    def poser(version, dossier):
        """Gèle puis pose. [rend: 1] ①–⑪ : le vrai geste du lanceur. [sort: non]"""
        depot = m.machine()
        clone, copie = m.S.geler(depot, version, os.path.join(m.d, dossier))
        with open(os.path.join(copie, m.S.L.FICHIER_A_JOUER), "w", encoding="utf-8") as fh:
            fh.write('{"strategie": "%s"}\n' % A)
        return m.S.L.poser_la_branche_de_jeu(clone, copie, A, "E01", {})
    un = poser(base, "g1")
    neuf = m.pousser_main("circuit du soir")
    deux, trois = poser(base, "g2"), poser(neuf, "g3")
    exiger(not un[3] and deux[3] and deux[:2] == un[:2], (un, deux))
    exiger(trois[0] != un[0] and not trois[3], trois)


def c4(M):
    """Défauts 4 et 13 : le bail est pris AVANT AUTORISER et avant le gel ; un second appel sort en le disant ; deux prises
    simultanées, une seule passe ; un bail périmé se reprend. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a = m.ajouter(A)
    vus, vrai_a, vrai_g = [], m.S.autoriser, m.S.geler

    def second():
        """Un second appel, pendant le premier. [rend: rien] ①–⑪ : sur une autre machine. [sort: non]"""
        vus.append(m.S.passer(m.machine(), os.path.join(m.d, "travail2")))
    m.S.autoriser = lambda p: (second(), vrai_a(p))[1]
    m.S.geler = lambda *x: (second(), vrai_g(*x))[1]
    try:
        m.passer()
    finally:
        m.S.autoriser, m.S.geler = vrai_a, vrai_g
    exiger(len(vus) == 2 and all(c == 3 and "UN AUTRE APPEL TRAVAILLE" in "\n".join(l) for l, c in vus), vus)
    exiger("vérification, par un autre appel" in vus[0][0][0] and "envoi sur GitHub, par un autre appel" in vus[1][0][0] and m.quoi() == ["envoi de 3"], (vus, m.quoi()))
    vraie, autre = m.S.lire_la_branche, m.machine()

    def en_retard(depot):
        """Lit, puis laisse l'autre appel prendre le bail le premier. [rend: 1] ①–⑪ : la course. [sort: non]"""
        lu = vraie(depot)
        m.S.lire_la_branche = vraie
        m.S.tenir(autre, "autre", a, "JUGER", nouveau=True)
        return lu
    m.S.lire_la_branche = en_retard
    t, code = m.passer(1)
    exiger(code == 3 and "UN AUTRE APPEL" in t, (t, code))
    m.vivants(1)
    exiger(m.passer(18)[1] == 3 and m.passer(3)[1] == 0, "bail périmé non repris")


def c5(M):
    """La machine tombe juste après l'envoi, avant d'écrire au journal ; GitHub finit seul : rien n'est renvoyé. Une NOUVELLE, sans
    accord, coupée ENCORE après le rangement au carnet : la reprise dit que c'en est une, et le carnet ne la refuse pas.
    [rend: rien] ①–⑪ : cas de la panne du 23-12-2026 vers 18h05. [sort: non]"""
    m = M()
    m.au_carnet(B)
    a = m.ajouter(A, "|")
    m.tomber()
    exiger(m.journal(a, baux=True)[-1] == ("ENVOYER", "BAIL PRIS") and m.quoi() == ["envoi de 3"], m.journal(a, baux=True))
    m.github(A)
    m.tomber(21)
    exiger(m.quoi() == ["envoi de 3", "rassemble"] and m.journal(a) == [("AUTORISER", "LIVRÉ")], (m.quoi(), m.journal(a)))
    t, code = m.passer(21)
    exiger(code == 0 and m.journal(a)[-1] == ("JUGER", "LIVRÉ") and m.quoi()[-1] == "rassemble", (t, m.quoi()))
    exiger(["--rejeu-voulu" in " ".join(x["args"]) for x in m.appels()] == [False, True, True], m.appels())


def c6(M):
    """LE VERROU : chaque refus est dit, rien n'est lancé pour elle, et la suivante part. Défaut 2 : seul un accord daté, réel, passé,
    et renvoyant à une action qui existe est accepté, pour la famille aussi. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    refusees = {}
    for x, mots in (
        ("|", "un rejeu exige un accord"), ("REFUSÉ par Jean-Luc le 23-12-2026|A-1624", "n'est pas « Jean-Luc le"),
        ("Jean-Luc le 45-13-2026|A-1624", "réelle et passée"), ("Jean-Luc le 24-12-2026|A-1624", "réelle et passée"),
        ("Jean-Luc le 3-12-2026|A-1624", "JJ-MM-AAAA"),
        ("Jean-Luc le 23-12-2026|A-9999", "n'est pas une action du BACKLOG"), ("Jean-Luc le 23-12-2026|", "n'est pas une action"),
        (ACCORD + "|le Chat|A-1624", "« le Chat » n'est pas")):
        refusees[m.ajouter(B, x)] = mots
        m.passer()
    absente = m.ajouter("INCONNUE-V1")
    m.ajouter(D, ACCORD + "|Jean-Luc le 23-12-2026|A-1624|un commentaire | libre")
    t, code = m.passer()
    exiger(code == 4 and m.quoi() == ["envoi de 3"] and m.quoi(D) and "absente du registre" in t, (t, code, m.quoi()))
    exiger("--famille-deja-jouee-declaree=Jean-Luc le 23-12-2026, A-1624" in m.appels()[0]["args"], m.appels())
    for d, mots in list(refusees.items()) + [(absente, "absente du registre")]:
        l = [json.loads(l["detail"]) for l in m.S.lire_la_branche(m.machine())[2] if l["demande"] == d and l["etat"] == "REFUSÉE"]
        exiger(len(l) == 1 and mots in l[0]["message"], (d, mots, l))
    m.changer(m.S.L.TABLEAU_VALIDE % (B, "E01"), lambda x: x.replace("Jean-Luc le 04-12-2026", "le Chat"))
    m.github(D)
    d = m.ajouter(B)
    t, code = m.passer(60)
    exiger(m.journal(d) == [("AUTORISER", "REFUSÉE")] and "valide_par" in t and not m.quoi(B), t)


def c7(M):
    """Une NOUVELLE ne part que si une fiche complète a déjà été rangée au carnet par une version ancêtre ; un mot dans le code n'y
    suffit pas ; jugée sans SA fiche, elle n'a pas de verdict ; un rejeu l'a, « FICHE ABSENTE ». [rend: rien] ①–⑪ : cas. [sort: non]"""
    for fiche, commit, attendu in ((True, None, 1), (False, None, 0), (True, "f" * 40, 0)):
        m = M()
        m.au_carnet(B, fiche=fiche, commit=commit)
        m.changer("programmes/LANCER_UNE_STRATEGIE.py", lambda x: x + "# FAIRE_LA_FICHE_COMPLETE FICHE_\n")
        m.ajouter(A, "|")
        t, _ = m.passer()
        exiger(len(m.quoi()) == attendu and (attendu or "aucune fiche complète" in t), (fiche, commit, t))
        exiger(not any("--rejeu-voulu" in o for x in m.appels() for o in x["args"]), m.appels())
    for connues, attendu in (((B,), "INCONNU"), ((A, B), "LIVRÉ")):
        m = M()
        m.au_carnet(*connues)
        m.modes(IND_003_RETEST="sans_fiche")
        a = m.ajouter(A)
        m.passer()
        m.github(A)
        t, _ = m.passer(60)
        exiger(m.journal(a)[-1] == ("JUGER", attendu) and "FICHE ABSENTE" in t, (connues, t))


def c8(M):
    """Second relecteur, défauts 1, 2, 7 et 8. Le lanceur rend 1 pour une panne, est tué (-9), rend 2, ou rend 0 sans rien au
    carnet : INCONNU, l'appel s'arrête, la suivante ne part PAS ; au troisième, la FILE est arrêtée et le dit. --abandonner est la
    sortie, déclarée au carnet ; l'accord n'a pas servi, la nouvelle demande prend le code du jour. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a, b = m.ajouter(A), m.ajouter(B)
    for fois, mode in enumerate(("panne", "tue", "impossible")):
        m.modes(IND_003_RETEST=mode)
        t, code = m.passer(1)
        exiger(code == 4 and m.quoi()[-1] == mode and m.journal(a)[-1] == ("ENVOYER", "INCONNU") and not m.quoi(B), (mode, t, code))
        exiger(("FILE ARRÊTÉE" in t) == (fois == 2) and t.count(A + " E01") == 1, (fois, t))
    m.modes()
    t, code = m.passer(60)
    exiger(code == 4 and len(m.quoi()) == 3 and "À REGARDER, JEAN-LUC" in t and "--abandonner=" + a in t, (t, code))
    neuf = m.pousser_main("code corrigé")
    m.geste("--abandonner", a)
    t, code = m.passer(1)
    exiger(code == 0 and m.quoi()[-1] == "envoi de 3" and m.quoi(B) and A not in t, (t, code))
    exiger("déclaré au carnet" in m.geste("--abandonner", b, entier=True), "abandon après l'envoi non déclaré")
    index = m.S.K.lire_l_index(m.machine())
    exiger([(l["strategie"], l["resultat"]) for l in index if l["resultat"] == "ABANDONNÉ"] == [(B, "ABANDONNÉ")], index)
    m.ajouter(A)
    t, code = m.passer(1)
    exiger(m.quoi(A)[-1] == "envoi de 3" and m.appels(A)[-1]["base"] == neuf, (t, m.appels(A)))
    for mode in ("menteur", "non_range", "juge_en_panne"):   # rien de fait ; TERMINÉ mais rien au carnet ; au carnet, sans juge
        m = M()
        a = m.ajouter(A)
        m.passer()
        m.github(A)
        m.modes(IND_003_RETEST=mode)
        t, code = m.passer(60)
        exiger(code == 4 and m.journal(a)[-1] == ("JUGER", "INCONNU"), (mode, t, code))


def c9(M):
    """Second relecteur, défauts 3 et 5 : une lecture ratée une fois (ls-remote, gh) se refait et ne change rien ; le renouvellement
    du bail impossible pendant un jugement ne le tue pas. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a = m.ajouter(A)
    m.passer()
    R, T = m.S.K.REGISTRE, m.S.L.T
    vrai_git, vrai_gh, rates = R.lancer_git, T.passages_vivants, {}

    def une_fois(quoi, faire, rate):
        """Rate la première fois. [rend: 1] ①–⑪ : [sort: non]"""
        rates[quoi] = rates.get(quoi, 0) + 1
        return rate() if rates[quoi] == 1 else faire()
    R.lancer_git = lambda d, args, *x, **k: une_fois(args[-1], lambda: vrai_git(d, args, *x, **k), lambda: (128, b"", "coupure")) \
        if args[0] == "ls-remote" else vrai_git(d, args, *x, **k)
    T.passages_vivants = lambda d, b: une_fois(b[0], lambda: vrai_gh(d, b), lambda: (_ for _ in ()).throw(T.ReleveImpossible("coupure")))
    try:
        t, code = m.passer(1)
    finally:
        R.lancer_git, T.passages_vivants = vrai_git, vrai_gh
    exiger(code == 0 and "0 morceaux finis sur 3" in t and min(rates.values()) >= 2 and len(rates) >= 3, (t, code, rates))
    m.github(A)
    m.modes(IND_003_RETEST="lent")
    vrai, m.S.RENOUVELER_S, essais = m.S.tenir, 0.3, []

    def tenir(*x, **k):
        """Impossible tant que le lanceur travaille. [rend: rien] ①–⑪ : [sort: non]"""
        if m.quoi()[-1] == "lent":
            essais.append(1)
            raise m.S.L.V.Impossible("coupure")
        vrai(*x, **k)
    m.S.tenir = tenir
    try:
        t, code = m.passer(60)
    finally:
        m.S.tenir, m.S.RENOUVELER_S = vrai, 300
    exiger(essais and m.journal(a)[-1] == ("JUGER", "LIVRÉ"), (essais, t))


def c10(M):
    """Doublons du 23-12-2026 : tout vert, chaque morceau joué deux fois, un passage encore vivant → on juge, et 3 sur 3, pas 6. Des
    morceaux tombés ou jamais partis : attendre la fin des vivants, renvoyer ce qui manque, trois fois au plus, puis arrêter la file.
    [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a = m.ajouter(A)
    m.passer()
    m.github(A)
    m.github(A, passage=9002)
    m.vivants(1)
    t, code = m.passer(60)
    exiger(code == 0 and m.quoi()[-1] == "rassemble" and m.journal(a)[-1] == ("JUGER", "LIVRÉ"), (t, code))
    m = M()
    a = m.ajouter(A)
    m.tomber()                  # coupée entre deux paquets : la reprise attend le paquet vivant
    m.vivants(1)
    t, code = m.passer(21)
    exiger(code == 0 and m.quoi() == ["envoi de 3", "attend les vivants"], (t, m.quoi()))
    m.github(A, (0, 1, None))
    m.github(A, (0, None, None), passage=9002)
    t, code = m.passer(241)
    exiger(code == 4 and "À REGARDER" in t and "1 morceaux finis sur 3" in t and len(m.quoi()) == 2, (t, code))
    m.vivants(0)
    for fois in range(3):
        t, code = m.passer(16)
        exiger(m.quoi()[2:] == ["envoi de 2"] * (fois + 1) and code == 4 and m.journal(a)[-1] == ("JUGER", "INCONNU"), (fois, t))
        exiger("0 morceaux" not in m.passer(1)[0] and len(m.quoi()) == fois + 3, "envoi tout frais refait")
    exiger("FILE ARRÊTÉE" in m.passer(60)[0] and len(m.quoi()) == 5, m.quoi())
    exiger(all('PHRASES_D_ATTENTE[%d] + "' % k in open(m.S.L.__file__, encoding="utf-8").read() for k in (0, 1)),
           "le vrai lanceur n'écrit plus ses phrases d'attente")


def c11(M):
    """Des versions retenues : la question à Jean-Luc est en tête à chaque appel jusqu'à sa réponse, avec la version du code et ce
    qui a changé depuis ; l'examen n'est jamais ouvert. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    m.modes(retenues=2)
    a = m.ajouter(A)
    m.passer()
    m.github(A)
    base = git(m.distant, "rev-parse", "main")
    for chemin, mots in (("autre.txt", "ni le calcul ni les cours n'ont changé"),   # change aussi note.txt, « lecture »
                         ("programmes/JOUER_LES_VERSIONS.py", "1 fichier(s) du calcul ou des cours ONT CHANGÉ : programmes/JOUER"),
                         ("donnees/COURS_FACTICES.csv", "2 fichier(s)")):
        m.changer(chemin, lambda x: x + "# x\n")
        t, code = m.passer(60 * 24 * 5)
        exiger(t.startswith("DÉCISION POUR JEAN-LUC : %s E01 a 2 version(s) retenue(s)" % A) and t.count("DÉCISION") == 1, t)
        exiger(base[:9] in t.splitlines()[0] and mots in t.splitlines()[0], t)
    exiger(code == 3 and not any("--depot" in o for x in m.appels() for o in x["args"]), m.appels())
    m.geste("--tranchee", a)
    exiger("DÉCISION" not in m.passer(1)[0], "la question est redite après la réponse")


def c12(M):
    """Défaut 1 : une machine qui ne peut pas travailler (clone superficiel, disque, gh, dépôt injoignable) arrête l'APPEL et n'écrit
    rien contre une stratégie. Jamais de vert si rien n'a tourné. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()

    def leve(mots, *depot):
        """L'appel lève, en disant pourquoi. [rend: rien] ①–⑪ : outil. [sort: non]"""
        try:
            t = m.S.passer(*(depot or (m.machine(),)), os.path.join(m.d, "travail"))
        except Exception as e:  # noqa: BLE001 — la raison est vérifiée
            exiger(mots in str(e), e)
        else:
            exiger(False, (mots, t))
    leve("--ajouter la crée")
    m.ajouter(A)
    m.ajouter(B)
    avant = git(m.distant, "rev-parse", m.S.BRANCHE)
    coupe = os.path.join(m.d, "coupe")
    git(m.d, "clone", "-q", "--depth=1", "file://" + m.distant, coupe)
    leve("--unshallow", coupe)
    m.place("9999999")
    leve("Go libres")
    m.place("0.1")
    os.environ["LIVRER_GH"] = "/bin/false"
    leve("gh run list")
    os.environ["LIVRER_GH"] = os.path.join(m.d, "gh")
    exiger(git(m.distant, "rev-parse", m.S.BRANCHE) == avant and not m.quoi(), "une panne de machine a écrit au journal")
    c = m.machine()
    os.rename(m.distant, m.distant + "x")
    p = subprocess.run([sys.executable, "-B", m.S.__file__, c], capture_output=True, text=True, timeout=300)
    exiger(p.returncode == 2 and "rien n'est conclu" in p.stdout, p.stdout + p.stderr)
    m = M()
    m.ajouter(A, "|")
    m.passer()
    t, code = m.passer(5)
    exiger(code == 3 and "rien n'a tourné" in t, (t, code))


def c13(M):
    """La file refuse un doublon, un nom mal formé, une demande inconnue. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    m.ajouter(A)
    for option, valeur in (("--ajouter", A + "|E01"), ("--ajouter", "../x|E01"), ("--ajouter", A), ("--abandonner", "RIEN"),
                           ("--tranchee", "RIEN")):
        try:
            m.geste(option, valeur)
        except ValueError:
            continue
        exiger(False, "%s %s accepté" % (option, valeur))
    exiger(len(m.S.lire_la_branche(m.machine())[1]) == 1, "la file a grandi")


def c14(M):
    """La ligne de la file est changée après l'autorisation : c'est l'autorisée qui continue. Un accord sert quand le carnet porte un
    résultat de la demande qui l'a présenté ; celui de la famille aussi (défaut 11 du second relecteur). [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a = m.ajouter(A, ACCORD.replace("23-12", "22-12") + "|" + ACCORD)
    m.passer()
    vraie = m.S.lire_la_branche
    m.S.lire_la_branche = lambda depot: (lambda h, f, j: (h, [dict(x, strategie=D) for x in f], j))(*vraie(depot))
    m.github(A)
    try:
        t, _ = m.passer(60)
    finally:
        m.S.lire_la_branche = vraie
    exiger(not m.quoi(D) and m.quoi(A) == ["envoi de 3", "rassemble"] and m.journal(a)[-1] == ("JUGER", "LIVRÉ"), (t, m.appels()))
    for accord in (ACCORD.replace("23-12", "22-12"), ACCORD.replace("23-12", "21-12") + "|" + ACCORD):
        b = m.ajouter(A, accord)
        t, _ = m.passer(1)
        exiger(m.journal(b) == [("AUTORISER", "REFUSÉE")] and "a servi : %s" % a in t, (accord, t))


def c15(M):
    """REJEU = même fiche, mêmes réglages, même code de signal, module importé compris (défaut 6 du second relecteur) ; un texte
    explicatif changé ne compte pas ; version inconnue → NOUVELLE. [rend: rien] ①–⑪ : cas, sur IND-001, dont le signal en importe
    un autre. [sort: non]"""
    signal, importe = "programmes/MODULE_SIGNAL_RSI_REBOND.py", "programmes/MODULE_SIGNAL_RSI2_CONNORS.py"
    for chemin, change, attendu in (
            (None, None, "REJEU"), (signal, lambda x: x + "# texte\n", "REJEU"), (signal, lambda x: x + "x_neuf = 1\n", "NOUVELLE"),
            (importe, lambda x: x + "x_neuf = 1\n", "NOUVELLE"), ("REGLAGES", lambda x: x.replace(";", ";1;", 1), "NOUVELLE"),
            ("REGISTRE", lambda x: x.replace("\n%s," % B, "\n%s,autre nom " % B), "NOUVELLE"), ("commit", None, "NOUVELLE")):
        m = M()
        if chemin == "commit":
            m.au_carnet(B, commit="INCONNU")
        elif chemin:
            m.changer({"REGLAGES": m.S.L.TABLEAU_VALIDE % (B, "E01"), "REGISTRE": m.S.L.C.REGISTRE_DES_STRATEGIES}.get(chemin, chemin), change)
        a = m.ajouter(B, "|")   # sans accord : un REJEU est refusé pour cela
        m.passer()
        l = [l for l in m.S.lire_la_branche(m.machine())[2] if (l["demande"], l["etape"]) == (a, "AUTORISER") and "BAIL" not in l["etat"]]
        exiger(("un rejeu exige un accord" in l[0]["detail"]) == (attendu == "REJEU"), (chemin, attendu, l))


def c16(M):
    """Défaut 7 : un jugement long n'est pas coupé ; son bail est renouvelé ; un second appel dit depuis quand et alerte au-delà du
    seuil. Bail perdu : le lanceur est tué et rien n'est écrit. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a = m.ajouter(A)
    m.passer()
    m.github(A)
    m.modes(IND_003_RETEST="lent")
    vus, vrai, m.S.RENOUVELER_S = [], m.S.tenir, 0.3

    def tenir(depot, appel, demande, etape, nouveau=False):
        """Renouvelle, et laisse passer 50 minutes pendant le jugement ; un second appel regarde. [rend: rien] ①–⑪ : [sort: non]"""
        vrai(depot, appel, demande, etape, nouveau)
        if etape == "JUGER" and m.quoi()[-1] == "lent" and len(vus) < 4:
            m.minute += 15
            m.S.tenir = vrai
            vus.append(m.S.passer(m.machine(), os.path.join(m.d, "travail2")))
            m.minute += 235 if len(vus) == 3 else 0
            m.S.tenir = tenir
    m.S.tenir = tenir
    try:
        t, code = m.passer(60)
        exiger(m.journal(a)[-1] == ("JUGER", "LIVRÉ"), (t, code))
        exiger(all("puis jugement, par un autre appel depuis" in "\n".join(l) for l, _c in vus) and vus[0][1] == 3, vus)
        exiger(vus[-1][1] == 4 and "À REGARDER" in "\n".join(vus[-1][0]), vus)
        m = M()
        a = m.ajouter(A)
        m.passer()
        m.github(A)
        m.modes(IND_003_RETEST="lent")

        def vole(depot, appel, demande, etape, nouveau=False):
            """Un autre appel prend le bail pendant le jugement. [rend: rien] ①–⑪ : [sort: non]"""
            if etape == "JUGER" and m.quoi()[-1] == "lent":
                m.minute += 21
                vrai(depot, "autre", demande, etape, nouveau=True)
            vrai(depot, appel, demande, etape, nouveau)
        m.S.tenir = vole
        t, code = m.passer(60)
        exiger("n'écrit plus rien" in t and m.quoi()[-1] == "lent" and not any(e == "JUGER" for e, _ in m.journal(a)), (t, m.journal(a)))
    finally:
        m.S.tenir, m.S.RENOUVELER_S = vrai, 300


def c17(M):
    """Un appel endormi plus longtemps que son bail se réveille après qu'un autre l'a repris : il n'écrit pas son résultat. Même chose
    pendant l'attente de GitHub (défaut 9 du second relecteur) : pas d'exception, le bail de l'autre est intact.
    [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a = m.ajouter(A)
    vrai = m.S.autoriser

    def endormi(p):
        """AUTORISER dort 21 minutes ; un autre appel prend le bail. [rend: 1] ①–⑪ : [sort: non]"""
        detail = vrai(p)
        m.minute += 21
        m.S.tenir(m.machine(), "autre", a, "AUTORISER", nouveau=True)
        return detail
    m.S.autoriser = endormi
    try:
        t, code = m.passer()
    finally:
        m.S.autoriser = vrai
    exiger(not m.journal(a) and not m.quoi() and "n'écrit plus rien" in t, (t, code, m.journal(a)))
    m = M()
    a = m.ajouter(A)
    m.passer()
    vrai = m.S.juger

    def vole(p):
        """Pendant l'attente de GitHub, un autre appel prend le bail. [rend: 2] ①–⑪ : [sort: non]"""
        rendu = vrai(p)
        m.minute += 21
        m.S.tenir(m.machine(), "autre", a, "JUGER", nouveau=True)
        return rendu
    m.S.juger = vole
    try:
        t, code = m.passer(1)
    finally:
        m.S.juger = vrai
    exiger("par un autre appel" in t and m.S.bail_de(m.S.lire_la_branche(m.machine())[2])["appel"] == "autre", (t, code))


def c18(M):
    """« Aucune opération », rangée au carnet, est un VERDICT, bien que le lanceur dise ÉCHEC et rende 1. Défaut 4 du second
    relecteur : un verdict sans version retenue est redit sept jours, ou jusqu'à --tranchee ; un refus aussi. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    m.modes(IND_003_RETEST="vide")
    a, b = m.ajouter(A), m.ajouter(B)
    m.passer()
    m.github(A)
    t, code = m.passer(60)
    exiger(m.journal(a)[-1] == ("JUGER", "LIVRÉ") and m.quoi(B) == ["envoi de 3"], (t, code))
    m.github(B, passage=9002)
    m.passer(60)
    r = m.ajouter("INCONNUE-V1")
    t, _ = m.passer(1)
    for minutes in (1, 60 * 24 * 6):
        t, _ = m.passer(minutes)
        exiger("%s E01 — aucune opération ; fiche complète au carnet ; version du code" % A in t, t)
        exiger("%s E01 — aucune version retenue" % B in t and "REFUSÉE PAR LE VERROU : INCONNUE-V1" in t, t)
    m.geste("--tranchee", a)
    m.geste("--tranchee", r)
    t, _ = m.passer(1)
    exiger(A not in t and "INCONNUE" not in t and B in t, t)
    exiger(B not in m.passer(60 * 24)[0], "verdict encore affiché après sept jours")


CAS = {"C%d" % (i + 1): f for i, f in enumerate((c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18))}
# nom : (texte à remplacer, remplaçant, cas qui doit tomber)
SABOTAGES = {
    "S1 clone non figé": ('"+refs/heads/travail-*:refs/remotes/origin/travail-*"', '"+refs/heads/*:refs/remotes/origin/*"', "C2"),
    "S2 départ relu à chaque fois": ('geler(p["depot"], p["base"], dossier)', 'geler(p["depot"], K.git(p["depot"], "rev-parse", MAIN).decode().strip(), dossier)', "C2"),
    "S3 clone superficiel admis": ('if K.git(depot, "rev-parse", "--is-shallow-repository").strip() != b"false":', "if False:", "C12"),
    "S4 gh non contrôlé": ("    insister(L.T.passages_vivants, depot, [BRANCHE])", "    pass", "C12"),
    "S5 disque non contrôlé": ('if shutil.disk_usage(travail).free < ', 'if 0 > ', "C12"),
    "S6 forme de l'accord": (" or not L.DECLINER.VALIDATION.fullmatch(par)", "", "C6"),
    "S7 date future": (" or jour > maintenant().date()", "", "C6"),
    "S8 action inconnue": (' or "\\n| %s |" % action not in "\\n" + backlog', "", "C6"),
    "S9 famille non contrôlée": ("for m in (refus, refus_2) if m", "for m in (refus,) if m", "C6"),
    "S10 file relue après l'accord": ('p.update(json.loads(l["detail"]), envoye_le=l["heure"])', 'p.update(json.loads(l["detail"]), envoye_le=l["heure"], strategie=d["strategie"])', "C14"),
    "S11 accord réutilisé": ("        if servi and (d[", "        if False and (d[", "C14"),
    "S12 accord de famille réutilisé": ('{d.get("accord"), d.get("famille")}', '{d.get("accord")}', "C14"),
    "S13 accord consommé sans résultat": ('x["commit_du_code"] == d["base"] and x["id_lancement"] not in d["deja_au_carnet"]', "True", "C8"),
    "S13bis résultat d'avant la demande compté": (' and x["id_lancement"] not in d["deja_au_carnet"]', "", "C8"),
    "S14 aucun bail à la prise": ('            tenir(depot, appel, pris["demande"], "AUTORISER", nouveau=True)\n', "            pass\n", "C4"),
    "S15 bail non relu à la prise": ("            raise BailTenu\n        meme", "            print(b)\n        meme", "C4"),
    "S16 bail éternel": ('appel and depuis(b["jusqu_a"]) < 0', 'appel and depuis(b["jusqu_a"]) < 999', "C4"),
    "S17 bail non renommé": ('        tenir(depot, appel, d["demande"], etape)\n', "", "C4"),
    "S18 reprise tue au carnet": (' if p["deja_tente"] else "")', ' if False else "")', "C5"),
    "S19 validation non lue": ("motifs += L.reglages_non_valides(fh.name) if reglages", "motifs += [] if reglages", "C6"),
    "S20 rejeu sans accord": ("    if rejeu and not accorde:", "    if False:", "C6"),
    "S21 fiche non exigée": ("    if not rejeu and not any(", "    if not rejeu and not True and not any(", "C7"),
    "S22 fiche d'une version non ancêtre": ("base])[0] == 0", "base])[0] >= 0", "C7"),
    "S23 fiche de la stratégie non exigée": (' or not (fiche or p["nature"] == "REJEU"):', ":", "C7"),
    "S24 fiche d'un rejeu exigée": ('not (fiche or p["nature"] == "REJEU")', "not fiche", "C7"),
    "S25 verdict sans carnet": ('if l["id_lancement"] == carnet.get("id_lancement")), None)', "), None)", "C8"),
    "S26 juge en panne compté verdict": ('(vide or "examen_final" in etat)', "True", "C8"),
    "S27 un INCONNU et la suivante part": ("            if etat in (ATTEND, INCONNU):", "            if etat == ATTEND or etat == INCONNU and len(dites) > 9:", "C8"),
    "S28 file jamais arrêtée": ("return (None if arretee else d), journal", "return d, journal", "C8"),
    "S29 abandon non déclaré au carnet": ("        K.abandonner(depot, pointes[-1]", "        print(pointes[-1]", "C8"),
    "S30 une seule lecture": ("    for essai in range(3):", "    for essai in (2,):", "C9"),
    "S31 renouvellement raté mortel": ("                    except L.V.Impossible:\n                        pass", "                    except L.V.Impossible:\n                        raise", "C9"),
    "S32 passage vivant ignoré": ("and (vivants or depuis(", "and (depuis(", "C10"),
    "S33 envoi tout frais ignoré": (' or depuis(p["dernier_geste"]) < SILENCE_DU_DEPART', "", "C1"),
    "S34 morceau rouge compté vert": (" if s == 0}", "}", "C10"),
    "S35 doublons vivants attendus": ("if len(verts) < len(codes) and (vivants or", "if vivants or len(verts) < len(codes) and (", "C10"),
    "S36 doublons comptés deux fois": ("verts = {c for _p, c, s in resultats if s == 0}", "verts = [c for _p, c, s in resultats if s == 0]", "C10"),
    "S37 examen ouvert": ("p[\"essai\"], L.SUR_GITHUB + clone]", "p[\"essai\"], L.SUR_GITHUB + clone, L.DEPOT + clone]", "C11"),
    "S38 question tue": ('        if detail["retenues"]:', "        if False:", "C11"),
    "S39 changement sur main tu": ('*fichiers).decode()', '*fichiers).decode()[:0]', "C11"),
    "S40 vert quand rien ne tourne": ("dites, code, appel, attente = [], 3,", "dites, code, appel, attente = [], 0,", "C12"),
    "S41 branche absente lue vide": ("        if not haut:\n            raise", "        if False:\n            raise", "C12"),
    "S42 doublon admis": ('== tuple(m[:2]) and not close(', '== () and not close(', "C13"),
    "S43 dossier de travail laissé": ("    finally:\n        shutil.rmtree(dossier, ignore_errors=True)", "    finally:\n        pass", "C1"),
    "S44 bail non rendu": ("        if pris:\n            with", "        if False:\n            with", "C1"),
    "S45 fin prévue inventée": (' if fin else "non connue"', ' if fin else "vers 22h46"', "C1"),
    "S46 suivantes tues": ("for _d, nom, _l in restent[1:]", "for _d, nom, _l in []", "C1"),
    "S47 signal non comparé": ("return fiche, au_commit(commit, L.TABLEAU_VALIDE % (sid, essai)), modules", "return fiche, au_commit(commit, L.TABLEAU_VALIDE % (sid, essai)), 0", "C15"),
    "S48 signal importé non suivi": ('                a_lire += [', '                0 and [', "C15"),
    "S49 texte du signal compté": ("K.LIRE_LE_CODE.empreinte_du_code(texte)", "texte", "C15"),
    "S50 bail non renouvelé": ("if time.monotonic() - renouvele > RENOUVELER_S:", "if False:", "C16"),
    "S51 attente trop longue tue": ("if minutes > seuil else []", "if False else []", "C16"),
    "S52 bail non vérifié avant d'écrire": ('        if (bail_de(journal) or {}).get("appel") != appel:', "        if False:", "C17"),
    "S53 aucune opération prise pour une panne": ('vide = rangee and rangee["resultat"]', 'vide = False and rangee["resultat"]', "C18"),
    "S54 verdict tu": ('            finies.append("VERDICT du', '            0 and finies.append("VERDICT du', "C18"),
    "S55 verdict affiché sans fin": ('elif depuis(fin["heure"]) < 1440', 'elif 0 < 1440', "C18"),
}


def jouer(source, noms):
    """Joue des cas ; rend les noms de ceux qui tombent. [rend: 1] ①–⑪ : un dossier jetable par cas ; affiche. [sort: non]"""
    sys.path.insert(0, os.path.join(source, "programmes"))
    import ENCHAINER_LES_STRATEGIES as S
    S.K.ATTENTE_ENTRE_POUSSEES = 0
    EL = charger(os.path.join(ICI, "EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py"), "epreuve_du_lanceur")
    tombes = []
    for nom in noms:
        with tempfile.TemporaryDirectory(prefix="epreuve_sequenceur_") as d:
            compte = []

            def monde():
                """Un monde neuf dans le dossier du cas. [rend: 1] ①–⑪ : outil. [sort: non]"""
                compte.append(1)
                sous = os.path.join(d, "m%d" % len(compte))
                os.makedirs(sous)
                return Monde(S, EL, source, sous)
            try:
                CAS[nom](monde)
                print("OK    %s %s" % (nom, CAS[nom].__doc__.split("[rend")[0].split(". ①")[0].replace("\n   ", "").strip()), flush=True)
            except Exception:  # noqa: BLE001 — un cas qui plante est un cas qui tombe
                tombes.append(nom)
                print("ÉCHEC %s\n%s" % (nom, traceback.format_exc()[-1800:]), flush=True)
    return tombes


def saboter(source, seuls=()):
    """Joue chaque sabotage (ou ceux dont le nom commence par un mot de `seuls`) ; rend les noms de ceux qui ne mordent pas. [rend: 1] ①–⑪ : une source faite de liens, le programme
    changé, le seul cas visé, dans un autre processus ; texte introuvable → lève. [sort: non]"""
    muets = []
    with open(os.path.join(source, "programmes", "ENCHAINER_LES_STRATEGIES.py"), encoding="utf-8") as fh:
        texte = fh.read()
    for nom, (avant, apres, cas) in SABOTAGES.items():
        if seuls and nom.split()[0] not in seuls:
            continue
        if texte.count(avant) != 1:
            raise ValueError("%s : texte trouvé %d fois" % (nom, texte.count(avant)))
        with tempfile.TemporaryDirectory(prefix="sabotage_sequenceur_") as d:
            os.makedirs(os.path.join(d, "programmes"))
            for f in os.listdir(os.path.join(source, "programmes")):
                if f.endswith(".py") and f != "ENCHAINER_LES_STRATEGIES.py":
                    os.symlink(os.path.join(source, "programmes", f), os.path.join(d, "programmes", f))
            for autre in ("donnees", "tests", "gouvernance", "emp.py", "BACKLOG_DECISIONS.md"):
                os.symlink(os.path.join(source, autre), os.path.join(d, autre))
            with open(os.path.join(d, "programmes", "ENCHAINER_LES_STRATEGIES.py"), "w", encoding="utf-8") as fh:
                fh.write(texte.replace(avant, apres))
            p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), d, "--sans-sabotages", "--seulement=" + cas],
                               capture_output=True, text=True, timeout=600)
            mord = p.returncode == 1 and "ÉCHEC " + cas in p.stdout
            raison = next((l for l in reversed(p.stdout.splitlines()) if "Error" in l or "Impossible" in l), p.stderr[-200:])
            print("%s %s → %s : %s" % ("MORD " if mord else "MUET ", nom, cas, raison[:150]), flush=True)
            if not mord:
                muets.append(nom)
    return muets


def main(argv):
    """La ligne de commande. [rend: 1] ①–⑪ : voir USAGE et ⑤ de l'en-tête. [sort: non]"""
    pos = [a for a in argv[1:] if not a.startswith("--")]
    seuls = [a.split("=", 1)[1].split(",") for a in argv[1:] if a.startswith("--seulement=")]
    voulus = seuls[0] if seuls else list(CAS)
    if len(pos) != 1 or set(voulus) - set(CAS) - {n.split()[0] for n in SABOTAGES}:
        print(__doc__)
        return 2
    source = os.path.abspath(pos[0])
    tombes = jouer(source, [n for n in voulus if n in CAS])
    muets = [] if "--sans-sabotages" in argv else saboter(source, [n for n in voulus if n not in CAS] if seuls else ())
    print("BILAN : %d cas tombé(s) %s ; %d sabotage(s) muet(s) %s" % (len(tombes), tombes, len(muets), muets))
    return 1 if tombes or muets else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
