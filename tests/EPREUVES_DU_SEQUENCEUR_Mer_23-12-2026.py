#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SEQUENCEUR_Mer_23-12-2026.py — Mer 23-12-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Éprouve programmes/ENCHAINER_LES_STRATEGIES.py (A-1494). Rien ne touche GitHub : le dépôt privé est un dépôt git local jetable, gh est un faux, le lanceur est une
doublure qui tient son fichier d'état comme le vrai, l'heure est imposée. Chaque appel du séquenceur part d'un clone NEUF :
une machine neuve à chaque fois. Puis des SABOTAGES : chacun change une ligne du programme et doit faire tomber le cas nommé.
RETIRÉS LE 24-12-2026, avec les mécanismes qu'ils éprouvaient : le compte des trois INCONNU (C8), le renvoi automatique des
morceaux tombés (C10), la reprise d'un appel coupé sans que personne ne le demande (C5), la reprise d'un bail périmé (C4, C17) ;
sabotages S13bis, S14, S17, S28, S44. À leur place : la coupure à chaque étape (C5), un vrai processus tué (C19), la relance et
l'abandon par quelqu'un (C5, C8, C10), le radar (C20).

USAGE
    python3 -B tests/EPREUVES_DU_SEQUENCEUR_Mer_23-12-2026.py <source> [--sans-sabotages] [--seulement=C1,S5]

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main, par la certification, ou sur GitHub (code « Sequenceur »).
③ ENTRÉE — `<source>` : la racine éprouvée. VRAIES lignes (R-732) : la fiche et le tableau de réglages d'IND-003-RETEST,
  IND-001-RETEST, FORCE-REL-252 et C5E10-OBS-V1, pris dans <source>/donnees ; le vrai lanceur, pour C3 et C10.
④ CONDITIONS D'ENTRÉE — git.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 un cas tombe, ou un sabotage ne mord pas · 2 rien n'a pu être éprouvé.
⑥ TRAITEMENT — les cas ; puis, par sabotage, les seuls cas qu'il doit faire tomber, dans un autre processus.
⑦ UNITÉ — minutes simulées.
⑧ POURQUOI — R-731, R-732.
⑨ CE QUI CLOCHE — Le vrai GitHub, un vrai réseau et le vrai lanceur de bout en bout ne sont pas joués.
⑩ EFFET — Un dossier temporaire, effacé.
⑪ TERMINAISON — Les lanceurs en doublure dorment 60 secondes au plus ; chaque sabotage à 600 s. S15 dépassait ce délai le
  23-12-2026 : le second appel de C4 en lançait un troisième, et ainsi de suite ; il n'en lance plus. [sort: oui — code]
"""
import ast
import contextlib
import csv
import datetime
import importlib.util
import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import traceback

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
ADRESSE = "https://epreuve.invalid/sequenceur"
A, B, D, F = "IND-003-RETEST", "IND-001-RETEST", "FORCE-REL-252", "C5E10-OBS-V1"   # F : famille déjà jouée (A-777)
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
    csv.writer(s, lineterminator="\n").writerow([{"id_lancement": ident, "strategie": sid, "essai": essai, "resultat": resultat, "retenues_par_le_tri": retenues, "commit_du_code": base, "pointe_des_tranches": pointe}.get(c, "") for c in champs])
    o = git("hash-object", "-w", "--stdin", input=index + "\n" + s.getvalue())
    d = git("mktree", input="100644 blob %s\t%s\n" % (o, "FICHE_X.csv" if fiche else "TRI.csv"))
    reste = [l for l in git("ls-tree", "refs/lus/carnet").splitlines() if not l.endswith("\tINDEX_DU_CARNET.csv")]
    a = git("mktree", input="\n".join(reste + ["100644 blob %s\tINDEX_DU_CARNET.csv" % o, "040000 tree %s\t%s" % (d, ident)]) + "\n")
    if mode != "non_range": git("push", "-q", "origin", "%s:%s" % (git("commit-tree", a, "-p", "refs/lus/carnet", "-m", "r"), CARNET))
    etat["carnet"] = {"id_lancement": ident, "empreintes": {"cours_joues": "donnees/COURS_FACTICES.csv", "detail": [["code", "programmes/JOUER_LES_VERSIONS.py", "x"], ["lecture", "note.txt", "x"]]}}
if mode == "lent": noter("lent"); time.sleep(4)
if mode == "long":   # jusqu'à ce que le cas ait vu ce qu'il voulait voir, 60 s au plus : 4 s ne suffisaient pas sur une machine chargée
    noter("lent"); fin = time.time() + 60
    while time.time() < fin and not os.path.exists(F + "/assez"): time.sleep(0.1)
if mode == "tue": noter(mode); os.kill(os.getpid(), signal.SIGKILL)
if mode in ("panne", "impossible", "menteur"):
    noter(mode); ecrire("ÉCHEC", "panne voulue\n" + mode); sys.exit({"panne": 1, "impossible": 2, "menteur": 0}[mode])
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
if mode == "juge_refuse":
    etat["versions_refusees"] = {"V-0002": "NON FAIT — sans stop"}; ecrire("ÉCHEC", "étape juger : 1 version(s) refusée(s) sur 3"); sys.exit(1)
if mode == "juge_en_panne": ecrire("ÉCHEC", "étape juger : code 1"); sys.exit(1)
etat["examen_final"] = "EN ATTENTE"
if mode == "sans_fiche": ecrire("CONTRÔLE IMPOSSIBLE", "TERMINÉ ; FICHE COMPLÈTE NON FAITE"); sys.exit(2)
ecrire("TERMINÉ", "TERMINÉ")
'''
FAUX_GH = '#!/bin/sh\ncase "$*" in *epreuves_longues*) cat "$FAUX_LANCEUR/vivants.json";; *) echo "[]";; esac\n'


EPREUVE_D_ARRIVEE = "tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py"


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
        for rel in ["tests/LANCEMENT_DES_EPREUVES.json", EPREUVE_D_ARRIVEE, S.L.C.REGISTRE_DES_STRATEGIES] + [
                S.L.TABLEAU_VALIDE % (s, "E01") for s in (A, B, D, F)]:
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
        self.eprouver()
        S.maintenant, S.PAS_S, S.REGLAGES = self.heure, 0.1, os.path.join(d, "reglages.csv")
        with open(os.path.join(source, "donnees", "REGLAGES_DU_SEQUENCEUR.csv"), encoding="utf-8") as fh:
            self.reglages = fh.read()
        self.place("0.1")

    def place(self, go, premiere=None):
        """Règle la place libre exigée, et la première stratégie (B par défaut). [rend: rien] ①–⑪ : réécrit les réglages. [sort: non]"""
        with open(self.S.REGLAGES, "w", encoding="utf-8") as fh:
            fh.write(re.sub("(?m)^premiere_strategie,[^,]*", "premiere_strategie," + (premiere or B), self.reglages.replace(
                "place_libre_go,4,", "place_libre_go,%s," % go)))

    def pousser_main(self, texte):
        """Fait avancer main. [rend: 1] ①–⑪ : une note neuve, poussée ; rend le commit. [sort: non]"""
        with open(os.path.join(self.atelier, "note.txt"), "a", encoding="utf-8") as fh:
            fh.write(texte + "\n")
        git(self.atelier, "add", "-A")
        git(self.atelier, "commit", "-q", "-m", texte)
        git(self.atelier, "push", "-q", "origin", "main")
        return git(self.atelier, "rev-parse", "HEAD")

    def au_carnet(self, *sids, fiche=True, commit=None, **une):
        """Refait le carnet : une ligne et un dossier par stratégie. [rend: rien] ①–⑪ : `fiche` : la clé d'un tableau de FICHES
        (vrai : complète), faux : pas de fiche, ou le fichier de ce nom ; `commit` : le code du lancement (le départ, par défaut) ;
        `une` : {rang de la stratégie, « _0 », « _1 »… : ce qui change pour elle, colonnes de l'index comprises}. [sort: non]"""
        C, ref = self.S.L.C, "refs/heads/" + self.S.L.C.BRANCHE_DU_CARNET
        lignes, dossiers = [], ""
        for k, s in enumerate(sids):
            v = dict({"id_lancement": s, "fiche": fiche, "commit_du_code": commit or self.depart}, **une.get("_%d" % k, {}))
            f = v.pop("fiche")
            lignes.append(dict(dict.fromkeys(C.CARNET_DES_RESULTATS, ""), strategie=s, essai="E01", resultat=C.CARNET_VERSIONS_JOUEES) | v)
            champs = C.FICHE_COMPLETE[:-1] if f == "vieille" else C.FICHE_COMPLETE
            tableau = self.S.K.ecrire_table([dict(dict.fromkeys(champs, ""), **x) for x in FICHES.get(f, [])], champs).decode()
            dossiers += "040000 tree %s\t%s\n" % (git(self.distant, "mktree", entree="100644 blob %s\t%s\n" % (git(
                self.distant, "hash-object", "-w", "--stdin", entree=tableau), "FICHE_X.csv" if f in FICHES else f or "TRI.csv")), v["id_lancement"])
        objet = git(self.distant, "hash-object", "-w", "--stdin", entree=self.S.K.ecrire_table(lignes, C.CARNET_DES_RESULTATS).decode())
        arbre = git(self.distant, "mktree", entree="100644 blob %s\t%s\n" % (objet, C.INDEX_DU_CARNET) + dossiers)
        git(self.distant, "update-ref", ref, git(self.distant, "commit-tree", arbre, "-p", ref, "-m", "carnet"))

    def code_d_avant(self):
        """Un code d'avant la fiche complète, ancêtre de main comme les vrais. [rend: 1] ①–⑪ : un commit vide, réuni à main sans
        en changer un fichier, puis poussé. [sort: non]"""
        g = lambda *a, **k: git(self.atelier, *a, **k)
        vide = g("commit-tree", g("mktree", entree=""), "-m", "code d'avant la fiche")
        g("update-ref", "refs/heads/main", g("commit-tree", "HEAD^{tree}", "-p", "HEAD", "-p", vide, "-m", "réunion"))
        g("push", "-q", "origin", "main")
        return vide

    def modes(self, **m):
        """Dit à la doublure comment se conduire, par stratégie. [rend: rien] ①–⑪ : écrit. [sort: non]"""
        with open(os.path.join(self.faux, "modes.json"), "w", encoding="utf-8") as fh:
            json.dump({k.replace("_", "-"): v for k, v in m.items()}, fh)

    def vivants(self, n):
        """Dit au faux gh combien de passages vivent. [rend: rien] ①–⑪ : écrit. [sort: non]"""
        with open(os.path.join(self.faux, "vivants.json"), "w", encoding="utf-8") as fh:
            json.dump([{"databaseId": i, "status": "in_progress"} for i in range(n)], fh)

    def eprouver(self, dit="-> code 0 · PASSE · épreuve", code=0, passage=800, pointe=None, epreuve="ArriveeSignaux", dits=None, fin=""):
        """Dépose l'épreuve « ne voit pas l'avenir » jouée sur le main d'à présent. [rend: rien] ①–⑪ : une ligne par signal du
        registre, au format de la vraie épreuve, et son résultat ; `pointe` : la version éprouvée ; `epreuve` : le code joué (une tranche) ;
        `dits` : {fiche : son verdict}, elles seules ; `fin` : la dernière ligne. [sort: non]"""
        JS, C = __import__("JUGE_DES_STRATEGIES"), self.S.L.C
        pointe = pointe or git(self.distant, "rev-parse", "main")
        sortie = ""
        for l in csv.DictReader(io.StringIO(git(self.distant, "show", "main:" + C.REGISTRE_DES_STRATEGIES).lstrip("\ufeff"))):
            if not JS.manques_du_signal(l) and (dits is None or l["id"] in dits):
                module, fonction, r = JS.declaration_du_signal(l)
                sortie += "  signal %s · %s · réglages %s · fiche %s · lancé en 1 s\n      %s\n" % (
                    module, fonction, json.dumps({} if r.lower() in JS.VIDE else json.loads(r), sort_keys=True), l["id"], dit if dits is None else dits[l["id"]])
        sortie += fin
        arbre = ""
        for nom, texte in (("RESULTAT.json", json.dumps({"pointe_jouee": pointe, "code_de_sortie": code})), ("SORTIE.txt", sortie)):
            arbre += "100644 blob %s\t%s\n" % (git(self.distant, "hash-object", "-w", "--stdin", entree=texte), nom)
        for nom in (epreuve, str(passage), "epreuves_longues", "rapports"):
            arbre = "040000 tree %s\t%s\n" % (git(self.distant, "mktree", entree=arbre), nom)
        git(self.distant, "update-ref", "refs/heads/epreuves-longues/%d/%s" % (passage, epreuve),
            git(self.distant, "commit-tree", git(self.distant, "mktree", entree=arbre), "-m", "arrivée"))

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
        avant = io.StringIO()
        with contextlib.redirect_stdout(avant):
            lignes, code = self.S.passer(c, travail)
        self.avant = avant.getvalue()
        assert not os.path.isdir(travail) or not os.listdir(travail), "le dossier de travail n'est pas effacé"
        shutil.rmtree(c)
        return "\n".join(lignes), code

    def tomber(self, etape, apres, minutes=0):
        """Un appel tué net : juste AVANT de commencer `etape`, ou APRÈS l'avoir faite et avant de l'écrire. [rend: rien]
        ①–⑪ : `passer`, avec un `noter` qui lève comme une coupure ; plus rien ne s'écrit ensuite. [sort: non]"""
        vrai = self.S.noter

        def noter(depot, demande, e, etat, detail, appel=None):
            """Coupe à l'endroit voulu. [rend: rien] ①–⑪ : [sort: non]"""
            if e == etape and (etat != "COMMENCÉE") == apres:
                raise KeyboardInterrupt
            vrai(depot, demande, e, etat, detail, appel)
        self.S.noter = noter
        try:
            self.passer(minutes)
        except KeyboardInterrupt:
            pass
        else:
            raise AssertionError("l'appel n'a pas été coupé à %s" % etape)
        finally:
            self.S.noter = vrai

    def etat(self):
        """--etat : (texte, alerte) ; vérifie que rien n'est écrit ni lancé. [rend: 2] ①–⑪ : [sort: non]"""
        avant = git(self.distant, "for-each-ref"), len(self.appels())
        c = self.machine()
        self.S.rapporter_main(c)
        lignes, alerte = self.S.etat_lisible(c)
        assert avant == (git(self.distant, "for-each-ref"), len(self.appels())), "--etat a écrit ou lancé"
        return "\n".join(lignes), alerte

    def geste(self, option, valeur, entier=False, raison="essai"):
        """Un geste à la main ; rend la demande, ou toute la phrase. [rend: 1] ①–⑪ : avance d'une minute. [sort: non]"""
        self.minute += 1
        dit = self.S.geste(self.machine(), option, valeur, raison)
        return dit if entier else dit.split()[3]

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

    def changer(self, chemin, fonction, eprouve=True):
        """Change un fichier de main. [rend: 1] ①–⑪ : `fonction` du texte ; pousse. [sort: non]"""
        plein = os.path.join(self.atelier, chemin)
        texte = ""
        if os.path.exists(plein):
            with open(plein, encoding="utf-8") as fh:
                texte = fh.read()
        with open(plein, "w", encoding="utf-8") as fh:
            fh.write(fonction(texte))
        neuf = self.pousser_main("change " + chemin)
        if eprouve:   # un signal changé se joue de nouveau avant d'être installé
            self.eprouver(passage=801 + self.minute)
        return neuf

    def journal(self, demande, tout=False):
        """Les (étape, état) d'une demande, lus au dépôt distant. [rend: 1] ①–⑪ : lit ; les mises en file et les COMMENCÉE si
        `tout`. [sort: non]"""
        return [(l["etape"], l["etat"]) for l in self.S.lire_la_branche(self.machine())[2]
                if l["demande"] == demande and (tout or l["etat"] not in ("EN FILE", "COMMENCÉE"))]

    def rangees(self, sid):
        """Le nombre de lignes d'une stratégie au carnet. [rend: 1] ①–⑪ : lit. [sort: non]"""
        return sum(l["strategie"] == sid for l in self.S.K.lire_l_index(self.machine()))


def exiger(vrai, quoi):
    """Lève si la condition est fausse. [rend: rien] ①–⑪ : outil. [sort: non]"""
    if not vrai:
        raise AssertionError(quoi)


def c1(M):
    """D'un bout à l'autre, deux stratégies, une machine neuve à chaque appel ; l'état est imprimé avant et après, et --etat dit la
    même chose sans rien écrire. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a, b = m.ajouter(A), m.ajouter(B)
    t, code = m.passer()
    exiger(m.avant.startswith("AVANT CE PASSAGE :\nEN COURS : %s E01, vérification. ON ATTEND le prochain passage" % A), m.avant)
    exiger(code == 0 and m.quoi() == ["envoi de 3"] and t.splitlines()[:2] == [
        "EN COURS : %s E01, calcul sur GitHub, 0 morceaux finis sur 3, envoyés il y a 0 min ; fin prévue : non connue. ON ATTEND "
        "GITHUB ; rien à faire." % A, "ENSUITE : %s E01" % B], (t, code, m.quoi()))
    t, code = m.passer(5)
    exiger(code == 0 and "0 morceaux finis sur 3" in t and len(m.quoi()) == 1, (t, code, m.quoi()))
    exiger(t.startswith(m.etat()[0]) and not m.etat()[1], (t, m.etat()))
    m.github(A)
    t, code = m.passer(60)
    exiger(m.quoi() == ["envoi de 3", "rassemble", "envoi de 3"] and m.quoi(B) == ["envoi de 3"], (t, m.quoi()))
    # la première attente a duré 65 min (21h02 → 22h07) : la fin de la seconde est prévue 65 min après son envoi
    exiger("fin prévue : vers 23h12." in t.splitlines()[0] and t.splitlines()[1] == "ENSUITE : rien d'autre dans la file", t)
    exiger(m.journal(a) == [("AUTORISER", "LIVRÉ"), ("ENVOYER", "LIVRÉ")] + [("ATTENDRE", "EN ATTENTE")] * 2 + [
        ("ATTENDRE", "LIVRÉ"), ("JUGER", "LIVRÉ")] and "aucune version retenue" in t, (t, m.journal(a)))
    tout = m.journal(a, tout=True)
    exiger(all(tout[i - 1] == (e, "COMMENCÉE") for i, (e, x) in enumerate(tout) if x not in ("EN FILE", "COMMENCÉE")), tout)
    m.vivants(1)
    exiger("dépassée, c'était 23h12" in m.passer(75)[0] and "dépassée, c'était 23-12 à 23h12" in m.passer(60)[0], m.etat())
    m.github(B, passage=9002)
    t, code = m.passer(60)
    exiger(code == 0 and t.startswith("FILE FINIE. ON ATTEND une nouvelle") and m.journal(b)[-1] == ("JUGER", "LIVRÉ") and "QUESTION" not in t, (t, code))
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
    """Un seul appel à la fois : l'étape est réservée AVANT d'être faite, gel compris ; un second appel le dit et sort ; deux prises
    simultanées, une seule passe. [rend: rien] ①–⑪ : cas ; le second appel n'en lance pas un troisième (S15). [sort: non]"""
    m = M()
    a = m.ajouter(A)
    vus, vrai_a, vrai_g, dedans = [], m.S.autoriser, m.S.geler, []

    def second():
        """Un second appel, pendant le premier. [rend: rien] ①–⑪ : sur une autre machine ; jamais de l'intérieur. [sort: non]"""
        if not dedans:
            dedans.append(1)
            vus.append(m.S.passer(m.machine(), os.path.join(m.d, "travail2")))
            dedans.clear()
    m.S.autoriser = lambda p: (second(), vrai_a(p))[1]
    m.S.geler = lambda *x: (second(), vrai_g(*x))[1]
    try:
        m.passer()
    finally:
        m.S.autoriser, m.S.geler = vrai_a, vrai_g
    exiger(len(vus) == 2 and all(c == 3 and "UN AUTRE APPEL TRAVAILLE" in "\n".join(l) for l, c in vus), vus)
    exiger("vérification, commencé il y a 0 min. ON ATTEND cet appel" in vus[0][0][0] and "envoi sur GitHub, commencé" in vus[1][0][0]
           and m.quoi() == ["envoi de 3"], (vus, m.quoi()))
    vraie, ecrit, autre = m.S.lire_la_branche, m.S.ecrire, m.machine()

    def en_retard(depot):
        """Lit, puis laisse l'autre appel commencer le premier : la poussée suivante est refusée. [rend: 1] ①–⑪ : la course. [sort: non]"""
        lu = vraie(depot)
        m.S.lire_la_branche = vraie
        m.S.noter(autre, a, "ATTENDRE", "COMMENCÉE", {"appel": "autre", "depuis": m.heure().isoformat(), "jusqu_a": (
            m.heure() + datetime.timedelta(minutes=20)).isoformat()})
        return lu

    def ecrire(depot, composer):
        """La première écriture du passage tombe dans la course. [rend: 1] ①–⑪ : [sort: non]"""
        m.S.ecrire, m.S.lire_la_branche = ecrit, en_retard
        return ecrit(depot, composer)
    m.S.ecrire = ecrire
    try:
        t, code = m.passer(1)
    finally:
        m.S.ecrire, m.S.lire_la_branche = ecrit, vraie
    exiger(code == 3 and "UN AUTRE APPEL" in t and m.journal(a, tout=True)[-1] == ("ATTENDRE", "COMMENCÉE"), (t, code))


def c5(M):
    """LA COUPURE NETTE, à chaque étape (B1 du troisième relecteur). Tué avant de commencer : rien n'est en doute, l'appel suivant
    continue. Tué pendant : l'appel suivant attend la fin de la réservation, puis la file est ARRÊTÉE, le dit, et rien n'est refait,
    même après plusieurs appels. --relancer refait l'étape une fois, et le dit au carnet. [rend: rien] ①–⑪ : cas ; IND-003-RETEST
    NOUVELLE, donc sans accord à citer. [sort: non]"""
    for etape in ("AUTORISER", "ENVOYER", "ATTENDRE", "JUGER"):
        m = M()
        m.au_carnet(B)
        m.modes(retenues=2)
        a = m.ajouter(A, "|")
        if etape in ("ATTENDRE", "JUGER"):
            m.vivants(1)
            m.passer()
            m.vivants(0)
            m.github(A)
        faits = m.quoi()
        m.tomber(etape, False, 1)
        exiger(m.quoi() == faits and m.journal(a, tout=True)[-1][1] != "COMMENCÉE" and not m.etat()[1], (etape, m.journal(a, tout=True)))
        m.tomber(etape, True, 1)
        faits, lignes, rangees = m.quoi(), m.journal(a, tout=True), m.rangees(A)
        exiger(lignes[-1] == (etape, "COMMENCÉE") and rangees == (etape == "JUGER"), (etape, lignes, rangees))
        t, code = m.passer(5)
        exiger(code == 3 and "ON ATTEND cet appel" in t, (etape, t, code))
        for minutes in (16, 60, 60, 60):
            t, code = m.passer(minutes)
            exiger(code == 4 and t.startswith("FILE ARRÊTÉE le 23-12 à 21h0") and "%s E01, %s. Ce qui s'est passé : l'appel qui y travaillait a "
                   "été coupé" % (A, m.S.ETAPES[etape]) in t.splitlines()[0] and "ON ATTEND JEAN-LUC" in t.splitlines()[0]
                   and "« relance »" in t.splitlines()[1] and "--relancer=" + a in t.splitlines()[2], (etape, t, code))
            # M3 du quatrième relecteur : coupé après le rangement, deux versions retenues, et personne ne le savait
            exiger(("DÉJÀ AU CARNET, 2 version(s) retenue(s) : « relance » une fois ; sinon noter au BACKLOG" if etape == "JUGER" else "En cas de doute : « relance »")
                   in t.splitlines()[1] and t.splitlines()[-1] == "À ENVOYER : " + " ".join(t.splitlines()[:2]), (etape, t))
        exiger("FILE ARRÊTÉE" in m.avant and (m.quoi(), m.journal(a, tout=True), m.rangees(A)) == (faits, lignes, rangees), (etape, m.quoi()))
        m.geste("--relancer", a, raison="vu par le Chat")
        exiger("ON ATTEND le prochain passage" in m.etat()[0] and m.journal(a)[-1] == (etape, "RELANCÉE"), m.etat())
        m.passer(1)
        if etape in ("AUTORISER", "ENVOYER"):
            exiger(m.quoi() == ["envoi de 3"] * (1 if etape == "AUTORISER" else 2), (etape, m.quoi()))
            m.github(A)
            m.passer(60)
        exiger(m.journal(a)[-1] == ("JUGER", "LIVRÉ"), (etape, m.journal(a)))
        dits = [o for x in m.appels() for o in x["args"] if "--rejeu-voulu" in o]
        exiger(dits == ["--rejeu-voulu=relance de %s au séquenceur : vu par le Chat" % a] * (etape in ("ENVOYER", "JUGER")), (etape, dits))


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
    refusees[m.ajouter(F, "|")] = "famille déjà jouée sur 2000-2023"   # M5 du troisième relecteur : refusée, et la file continue
    m.ajouter(D, ACCORD + "|Jean-Luc le 23-12-2026|A-1624|un commentaire | libre")
    t, code = m.passer()
    exiger(code == 4 and m.quoi() == ["envoi de 3"] and m.quoi(D) and "absente du registre" in t, (t, code, m.quoi()))
    exiger("--famille-deja-jouee-declaree=Jean-Luc le 23-12-2026, A-1624" in m.appels()[0]["args"], m.appels())
    for d, mots in list(refusees.items()) + [(absente, "absente du registre")]:
        l = [json.loads(l["detail"]) for l in m.S.lire_la_branche(m.machine())[2] if l["demande"] == d and l["etat"] == "REFUSÉE"]
        exiger(len(l) == 1 and mots in l[0]["message"], (d, mots, l))
    m.changer(m.S.L.TABLEAU_VALIDE % (B, "E01"), lambda x: x.replace("Jean-Luc le 04-12-2026", "le Chat"))
    m.github(D)
    d, f = m.ajouter(B), m.ajouter(F, "||" + ACCORD)
    t, code = m.passer(60)
    exiger(m.journal(d) == [("AUTORISER", "REFUSÉE")] and "valide_par" in t and not m.quoi(B), t)
    exiger(m.journal(f)[0] == ("AUTORISER", "LIVRÉ") and m.quoi(F) == ["envoi de 3"], (t, m.journal(f)))


CHIFFRES = {"operations": "120", "taux_reussite_pct": "55.0", "jours_pour_atteindre_l_objectif": "4"}
# Les tableaux de fiche du carnet, ligne par ligne ; seul le premier porte tout ce que la porte exige
# ; sa première ligne est celle d'un achat à prix fixé, une position non mesurée (CONTRATS.NON_MESURE_A_PRIX_FIXE, 27-12-2026) : un texte, pas un nombre
NON_MESURE = "non mesuré : achat à prix fixé, la veille on ne sait pas quels ordres passeront"
FICHES = {True: [dict.fromkeys(CHIFFRES, "") | {"operations": NON_MESURE}, CHIFFRES], "sans ligne": [], "0 opération": [dict(CHIFFRES, operations="0")],
          "sans réussite": [dict(CHIFFRES, taux_reussite_pct="")], "sans jours": [dict(CHIFFRES, jours_pour_atteindre_l_objectif="")],
          "éparse": [dict(CHIFFRES, taux_reussite_pct=""), dict(CHIFFRES, operations="0")], "vieille": [CHIFFRES]}


def c7(M):
    """LA PREMIÈRE (B, nommée au réglage) PASSE TOUJOURS ; toute autre attend SON tableau, avec ses chiffres, rangé « VERSIONS JOUÉES »
    par une version ancêtre qui sait faire la fiche (A-1653). Jugée sans SA fiche, une nouvelle n'a pas de verdict ; un rejeu l'a,
    « FICHE ABSENTE ». [rend: rien] ①–⑪ : chaque ligne : ce qui est au carnet, et si A part. [sort: non]"""
    for carnet, attendu in (
            ([(B, {})], 1), ([(B, {"fiche": False})], 0), ([(B, {"commit_du_code": "f" * 40})], 0), ([(B, {"commit_du_code": "à côté"})], 0),
            ([(B, {"commit_du_code": "ancien"})], 0), ([(B, {"fiche": "FICHE_IMPOSSIBLE.txt"})], 0), ([(B, {"resultat": "aucune opération"})], 0),
            *[([(B, {"fiche": f})], 0) for f in ("sans ligne", "0 opération", "sans réussite", "sans jours", "éparse", "vieille")],
            ([(B, {"fiche": "vieille"}), (B, {"id_lancement": "second"})], 1),   # une vieille illisible ne cache pas la bonne
            ([(B, {"fiche": False}), (D, {})], 0), ([(D, {})], 0)):              # T-1 : la fiche d'une autre n'ouvre rien
        m = M()
        vrais = {"ancien": m.code_d_avant(), "à côté": git(m.distant, "commit-tree", m.depart + "^{tree}", "-m", "autre histoire")}
        m.au_carnet(*(x for x, _v in carnet), **{"_%d" % k: {c: vrais.get(x, x) for c, x in v.items()} for k, (_s, v) in enumerate(carnet)})
        m.changer("programmes/LANCER_UNE_STRATEGIE.py", lambda x: x + "# FAIRE_LA_FICHE_COMPLETE FICHE_\n")
        a = m.ajouter(A, "|")
        t, _ = m.passer()
        exiger(len(m.quoi()) == attendu and (attendu or m.journal(a)[-1] == ("AUTORISER", "INCONNU") and "attend les résultats de " + B in t), (carnet, t))
        exiger(not any("--rejeu-voulu" in o for x in m.appels() for o in x["args"]), m.appels())
        exiger(("TABLEAU ILLISIBLE, non compté : %s/FICHE_X.csv" % B in t) == (carnet == [(B, {"fiche": "vieille"})]), t)
        exiger(carnet[0][1].get("fiche") != "FICHE_IMPOSSIBLE.txt" or not m.S.avec_fiche(m.machine(), "origin/" + m.S.L.C.BRANCHE_DU_CARNET), "une déclaration prise pour une fiche")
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
    """Le lanceur rend 1 pour une panne, est tué (-9), rend 2, ou rend 0 sans rien au carnet : INCONNU, la FILE est arrêtée dès la
    première fois, le dit, et rien n'est refait. Deux sorties, avec une raison : --relancer refait une fois, puis arrête de nouveau ;
    --abandonner passe à la suivante, se déclare au carnet, et laisse l'accord entier, même si des résultats étaient déjà rangés
    (M3 du troisième relecteur). [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a, b = m.ajouter(A), m.ajouter(B)
    for fois, mode in enumerate(("panne", "tue", "impossible")):
        m.modes(IND_003_RETEST=mode)
        t, code = m.passer(1)
        exiger(code == 4 and m.quoi() == ["panne", "tue", "impossible"][:fois + 1] and m.journal(a)[-1] == ("ENVOYER", "INCONNU"), (mode, t, code))
        exiger(t.startswith("FILE ARRÊTÉE") and not m.quoi(B), (mode, t))
        exiger(t.splitlines()[-1].startswith("À ENVOYER : FILE ARRÊTÉE") and "« abandonne »" in t.splitlines()[-1], (mode, t))
        t, code = m.passer(60)
        exiger(code == 4 and "FILE ARRÊTÉE" in t and "rien n'a tourné" in t and "AUTRE APPEL" not in t and len(m.quoi()) == fois + 1, (mode, t))
        for option in ("--relancer", "--abandonner"):
            try:
                m.geste(option, a, raison=" ")
            except ValueError as e:
                exiger("--raison" in str(e), e)
            else:
                exiger(False, option + " sans raison accepté")
        if fois < 2:
            m.geste("--relancer", a)
    exiger("--rejeu-voulu=Jean-Luc le 23-12-2026, A-1624 ; relance de %s au séquenceur : essai" % a in m.appels()[-1]["args"], m.appels())
    m.modes()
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
        exiger(("DÉJÀ AU CARNET" in t) == (mode == "juge_en_panne"), (mode, t))
        dit = m.geste("--abandonner", a, entier=True)
        exiger(("NON déclaré" in dit and "résultat rangé" in dit) == (mode == "juge_en_panne"), (mode, dit))
        a = m.ajouter(A)
        t, _ = m.passer(1)
        exiger(m.journal(a)[0] == ("AUTORISER", "LIVRÉ"), (mode, m.journal(a)))
        # même envoi, même pointe : au carnet, un abandon déclaré n'est pas un résultat
        exiger(("DÉJÀ AU CARNET" in t) == (mode == "juge_en_panne"), (mode, t))


def c9(M):
    """Second relecteur, défauts 3 et 5 : une lecture ratée une fois (ls-remote, gh) se refait et ne change rien ; le renouvellement
    de la réservation impossible pendant un jugement ne le tue pas. [rend: rien] ①–⑪ : cas. [sort: non]"""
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
        if m.quoi()[-1] == "lent" and not k:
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
    morceaux tombés ou jamais partis : attendre la fin des vivants, puis ARRÊTER la file sans rien renvoyer ; relancé, l'envoi envoie
    ce qui manque ; s'il finit pendant ce temps, il va jusqu'au verdict. [rend: rien] ①–⑪ : cas. [sort: non]"""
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
    m.tomber("ENVOYER", True)   # coupée entre deux paquets : l'envoi relancé attend le paquet vivant
    m.vivants(1)
    m.passer(21)
    m.geste("--relancer", a)
    t, code = m.passer(1)
    exiger(code == 0 and m.quoi() == ["envoi de 3", "attend les vivants"], (t, m.quoi()))
    m.github(A, (0, 1, None))
    m.github(A, (0, None, None), passage=9002)
    t, code = m.passer(241)
    exiger(code == 4 and "PLUS DE 4 H" in t.splitlines()[0] and "1 morceaux finis sur 3" in t and len(m.quoi()) == 2, (t, code))
    exiger(t.splitlines()[-1] == "À ENVOYER : %s E01, calcul sur GitHub : PLUS DE 4 H, à regarder par le Chat." % A, t)
    m.vivants(0)
    for _ in range(3):
        t, code = m.passer(16)
        exiger(code == 4 and t.startswith("FILE ARRÊTÉE") and "1 morceaux finis sur 3, et plus rien ne tourne" in t and "rendus en erreur : MoulGenT1 (code 1, passage 9001)" in t, t)
        exiger(len(m.quoi()) == 2 and m.journal(a)[-1] == ("ENVOYER", "INCONNU"), (m.quoi(), m.journal(a)))
    m.geste("--relancer", a)
    t, code = m.passer(1)
    exiger(code == 0 and m.quoi()[2:] == ["envoi de 2"] and "envoyés il y a 0 min" in t, (t, m.quoi()))
    m.passer(16)
    m.github(A, passage=9003)   # GitHub finit après l'arrêt : l'envoi relancé trouve tout vert et juge
    m.geste("--relancer", a)
    t, code = m.passer(1)
    exiger(m.quoi()[3:] == ["rassemble"] and m.journal(a)[-1] == ("JUGER", "LIVRÉ") and t.startswith("FILE FINIE"), (t, m.quoi()))
    exiger(all('PHRASES_D_ATTENTE[%d] + "' % k in open(m.S.L.__file__, encoding="utf-8").read() for k in (0, 1)),
           "le vrai lanceur n'écrit plus ses phrases d'attente")


def c11(M):
    """Des versions retenues : la question à Jean-Luc est en tête à chaque appel jusqu'à sa réponse, avec la version du code et ce
    qui a changé depuis ; elle est à envoyer (code 4), la même mot pour mot tant que rien ne change, une autre stratégie en cours
    comprise (M2 du quatrième relecteur) ; l'examen n'est jamais ouvert. [rend: rien] ①–⑪ : cas. [sort: non]"""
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
        exiger(t.startswith("FILE FINIE. ON ATTEND JEAN-LUC : question ci-dessous.\nQUESTION POUR JEAN-LUC : %s E01 a 2 version(s) "
                            "retenue(s)" % A) and t.count("QUESTION") == 2, t)   # l'état, puis « À ENVOYER »
        exiger(base[:9] in t.splitlines()[1] and mots in t.splitlines()[1], t)
        exiger(code == 4 and t.splitlines()[-1] == "À ENVOYER : QUESTION POUR JEAN-LUC : %s E01 a 2 version(s) retenue(s) ; faut-il ouvrir "
               "l'examen final (les 30 %% jamais vus, une seule fois) ?" % A, (t, code))
    b, question = m.ajouter(B), t.splitlines()[-1]
    for _ in range(2):
        t, code = m.passer(5)
        exiger(code == 4 and t.startswith("EN COURS : " + B) and t.splitlines()[-1] == question, (t, code))
    m.geste("--abandonner", b)
    exiger(not any("--depot" in o for x in m.appels() for o in x["args"]), m.appels())
    m.geste("--tranchee", a)
    t, code = m.passer(1)
    exiger(code == 3 and "QUESTION" not in t and "À ENVOYER" not in t, ("la question est redite après la réponse", t, code))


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
    exiger(p.returncode == 2 and "rien n'est conclu" in p.stdout and p.stdout.splitlines()[-1].startswith("À ENVOYER : le séquenceur n'a "
           "rien pu conclure"), p.stdout + p.stderr)   # M1 du quatrième relecteur
    m = M()
    a = m.ajouter(A, "|")
    m.passer()   # refusée : un rejeu exige un accord
    t, code = m.passer(5)
    exiger(code == 4 and t.splitlines()[-1].startswith("À ENVOYER : REFUSÉE PAR LE VERROU : %s E01" % A), (t, code))
    m.geste("--tranchee", a)
    t, code = m.passer(5)
    exiger(code == 3 and "rien n'a tourné" in t, (t, code))


def c13(M):
    """La file refuse un doublon, un nom mal formé, une demande inconnue ou pas dans cet état. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a = m.ajouter(A)
    for option, valeur in (("--ajouter", A + "|E01"), ("--ajouter", "../x|E01"), ("--ajouter", A), ("--abandonner", "RIEN"),
                           ("--tranchee", "RIEN"), ("--relancer", "RIEN"), ("--relancer", a), ("--tranchee", a)):
        try:
            m.geste(option, valeur)
        except ValueError:
            continue
        exiger(False, "%s %s accepté" % (option, valeur))
    exiger(len(m.S.lire_la_branche(m.machine())[1]) == 1, "la file a grandi")


def c14(M):
    """La ligne de la file est changée après l'autorisation : c'est l'autorisée qui continue. Un accord sert quand la demande qui l'a présenté
    est jugée ; celui de la famille aussi (défaut 11 du second relecteur). [rend: rien] ①–⑪ : cas. [sort: non]"""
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
        l = [l for l in m.S.lire_la_branche(m.machine())[2] if (l["demande"], l["etape"]) == (a, "AUTORISER") and l["etat"] in ("LIVRÉ", "REFUSÉE")]
        exiger(("un rejeu exige un accord" in l[0]["detail"]) == (attendu == "REJEU"), (chemin, attendu, l))


def c16(M):
    """Un jugement long n'est pas pris pour une coupure : sa réservation est prolongée ; un second appel dit depuis quand, et alerte
    au-delà du seuil. Réservation perdue (la file a été relancée à la main) : le lanceur est tué et rien n'est écrit. [rend: rien]
    ①–⑪ : cas. [sort: non]"""
    m = M()
    a = m.ajouter(A)
    m.passer()
    m.github(A)
    m.modes(IND_003_RETEST="long")
    vus, vrai, m.S.RENOUVELER_S = [], m.S.tenir, 0.3

    def tenir(p, debut=False):
        """Prolonge, et laisse passer du temps pendant le jugement ; un second appel regarde. [rend: rien] ①–⑪ : [sort: non]"""
        vrai(p, debut)
        if p["etape"] == "JUGER" and m.quoi()[-1] == "lent" and len(vus) < 4:
            m.minute += 15
            m.S.tenir = vrai
            vus.append(m.S.passer(m.machine(), os.path.join(m.d, "travail2")))
            if len(vus) == 3:
                m.minute += 235
                vrai(p)
            if len(vus) == 4:
                open(os.path.join(m.faux, "assez"), "w", encoding="utf-8").close()
            m.S.tenir = tenir
    m.S.tenir = tenir
    try:
        t, code = m.passer(60)
        exiger(m.journal(a)[-1] == ("JUGER", "LIVRÉ"), (t, code))
        exiger(all("jugement, commencé il y a" in l[0] for l, _c in vus) and vus[0][1] == 3 and "il y a 30 min" in vus[1][0][0], vus)
        exiger(vus[-1][1] == 4 and "PLUS DE 4 H" in vus[-1][0][0], vus)
        m = M()
        a = m.ajouter(A)
        m.passer()
        m.github(A)
        m.modes(IND_003_RETEST="lent")

        def vole(p, debut=False):
            """L'appel s'endort ; la file est relancée à la main pendant ce temps. [rend: rien] ①–⑪ : [sort: non]"""
            if p["etape"] == "JUGER" and m.quoi()[-1] == "lent" and not debut:
                m.minute += 21
                m.geste("--relancer", a)
            vrai(p, debut)
        m.S.tenir = vole
        t, code = m.passer(60)
        exiger("n'écrit plus rien" in t and m.quoi()[-1] == "lent" and m.journal(a)[-1] == ("JUGER", "RELANCÉE"), (t, m.journal(a)))
    finally:
        m.S.tenir, m.S.RENOUVELER_S = vrai, 300


def c17(M):
    """Un appel endormi plus longtemps que sa réservation : si personne n'a rien fait, son résultat est écrit et la file repart ; si la
    file a été relancée à la main, il n'écrit rien. Une demande abandonnée entre la lecture et la prise ne part pas (M4 du troisième
    relecteur). [rend: rien] ①–⑪ : cas. [sort: non]"""
    for relancee in (False, True, "et reprise"):
        m = M()
        a = m.ajouter(A)
        vrai = m.S.autoriser

        def endormi(p):
            """AUTORISER dort 21 minutes. [rend: 2] ①–⑪ : [sort: non]"""
            rendu = vrai(p)
            m.minute += 21
            exiger("FILE ARRÊTÉE" in m.etat()[0], "coupure non vue")
            if relancee:
                m.geste("--relancer", a)
            if relancee == "et reprise":   # un autre appel a commencé l'étape relancée : elle est COMMENCÉE, mais pas par celui-ci
                m.S.noter(m.machine(), a, "AUTORISER", "COMMENCÉE", {"appel": "autre", "depuis": m.heure().isoformat(), "jusqu_a": (
                    m.heure() + datetime.timedelta(minutes=20)).isoformat()})
            return rendu
        m.S.autoriser = endormi
        try:
            t, code = m.passer()
        finally:
            m.S.autoriser = vrai
        exiger(("n'écrit plus rien" in t) == bool(relancee) and len(m.quoi()) == (not relancee), (relancee, t, code, m.journal(a)))
        exiger(m.journal(a)[0] == ("AUTORISER", "RELANCÉE" if relancee else "LIVRÉ"), m.journal(a))
    for etape in ("AUTORISER", "ENVOYER"):
        m = M()
        a, vrai = m.ajouter(A), m.S.tenir

        def abandonnee(p, debut=False):
            """La demande est abandonnée juste avant la prise. [rend: rien] ①–⑪ : [sort: non]"""
            if p["etape"] == etape:
                m.geste("--abandonner", a)
            vrai(p, debut)
        m.S.tenir = abandonnee
        try:
            t, code = m.passer()
        finally:
            m.S.tenir = vrai
        exiger(not m.quoi() and m.journal(a)[-1][1] == "ABANDONNÉE" and "n'écrit plus rien" in t, (etape, t, m.journal(a)))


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


def c19(M):
    """M1 du troisième relecteur, avec de VRAIS processus : le séquenceur tué (SIGTERM, puis SIGKILL) pendant que le lanceur travaille ;
    le lanceur meurt avec lui et n'envoie rien. L'appel suivant dit la file arrêtée. [rend: rien] ①–⑪ : cas ; heure réelle dans le
    processus tué. [sort: non]"""
    for coup, attendu in ((signal.SIGTERM, 143), (signal.SIGKILL, -signal.SIGKILL)):
        m = M()
        # ce processus lit le VRAI réglage : la première qu'il nomme doit avoir son tableau
        m.au_carnet(A, B, D, re.search("(?m)^premiere_strategie,([^,]+),", m.reglages).group(1))
        m.modes(IND_003_RETEST="lent")
        a = m.ajouter(A)
        travail = os.path.join(m.d, "travail3")
        p = subprocess.Popen([sys.executable, "-B", m.S.__file__, m.machine(), "--travail=" + travail], stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True)
        for _ in range(1200):
            if m.quoi() or p.poll() is not None:
                break
            time.sleep(0.1)
        exiger(m.quoi() == ["lent"], (m.quoi(), p.poll()))
        p.send_signal(coup)
        dit = p.communicate(timeout=60)[0]
        exiger(p.returncode == attendu and "AVANT CE PASSAGE :\n" in dit and A in dit, (p.returncode, dit))
        exiger(coup == signal.SIGKILL or not os.listdir(travail), "SIGTERM laisse le dossier de travail")
        time.sleep(7)   # la doublure enverrait au bout de 4 secondes
        exiger(m.quoi() == ["lent"] and m.journal(a, tout=True)[-1] == ("ENVOYER", "COMMENCÉE"), (coup, m.quoi(), m.journal(a, tout=True)))
        fin = json.loads(m.S.lire_la_branche(m.machine())[2][-1]["detail"])["jusqu_a"]
        m.minute = (datetime.datetime.fromisoformat(fin) - datetime.datetime(2026, 12, 23, 21, tzinfo=m.S.K.PARIS)).total_seconds() / 60 + 1
        t, code = m.passer()
        exiger(code == 4 and t.startswith("FILE ARRÊTÉE") and m.quoi() == ["lent"], (t, code))


def c20(M):
    """Le radar (M6 du troisième relecteur), par la vraie fonction de programmes/audit_ecosysteme.py : aucune file, file qui avance →
    ✅ ; aucun passage depuis plus de deux heures alors qu'une demande attend, file arrêtée → ❌ ; dépôt injoignable → contrôle
    impossible, jamais ✅. L'état au téléphone dit la même chose. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    with open(m.S.L.V.__file__.replace("VERIFIER_LA_CHAINE", "audit_ecosysteme"), encoding="utf-8") as fh:
        arbre = ast.parse(fh.read())
    fonction = next(n for n in arbre.body if isinstance(n, ast.FunctionDef) and n.name == "_maillon_du_sequenceur")
    exiger(any(isinstance(n, ast.Expr) and isinstance(n.value, ast.Call) and getattr(n.value.func, "id", "") == fonction.name
               for n in arbre.body), "le radar n'appelle pas le maillon")

    def radar(racine=None):
        """Joue le maillon ; rend (✅ ou non, critique, phrase). [rend: 3] ①–⑪ : [sort: non]"""
        dits = []
        lieu = {"os": os, "sys": sys, "PROJ": racine or m.machine(), "chemin_du_code": lambda _n: m.S.__file__,
                "check": lambda _m, ok, bon, mauvais, critique=False: dits.append((bool(ok), critique, bon if ok else mauvais))}
        exec(compile(ast.Module([fonction], []), "maillon", "exec"), lieu)  # noqa: S102 — la vraie fonction, seule
        lieu[fonction.name]()
        exiger(len(dits) == 1, dits)
        return dits[0]
    exiger(radar()[0] and "aucune file" in radar()[2], radar())
    a = m.ajouter(A)
    m.minute += 115
    exiger(radar()[0] and "en cours : %s E01" % A in radar()[2], radar())
    m.minute += 10
    exiger(radar()[:2] == (False, True) and "NE PASSE PLUS : rien depuis 2.1 h" in radar()[2], radar())
    exiger(m.etat()[1] and m.etat()[0].startswith("LE SÉQUENCEUR NE PASSE PLUS"), m.etat())
    t, _code = m.passer()
    exiger("NE PASSE PLUS" in m.avant and "NE PASSE PLUS" not in t and radar()[0], (m.avant, t, radar()))
    m.modes(IND_003_RETEST="panne")
    m.github(A)
    m.passer(60)
    exiger(radar()[:2] == (False, True) and radar()[2].startswith("FILE ARRÊTÉE") and "panne voulue" in radar()[2], radar())
    p = subprocess.run([sys.executable, "-B", m.S.__file__, m.machine(), "--etat"], capture_output=True, text=True, timeout=300)
    exiger(p.returncode == 4 and p.stdout.splitlines()[-1].startswith("À ENVOYER : FILE ARRÊTÉE"), p.stdout + p.stderr)
    m.geste("--abandonner", a)
    m.minute += 600
    exiger(radar()[0] and "en cours : rien" in radar()[2], radar())
    c = m.machine()
    os.rename(m.distant, m.distant + "x")
    exiger(radar(c)[0] is False and "CONTRÔLE IMPOSSIBLE" in radar(c)[2], radar(c))


def c21(M):
    """Les résultats disparaissent de GitHub entre ATTENDRE et JUGER : le lanceur se remet à attendre ; ce n'est pas un verdict, la file
    est arrêtée. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m = M()
    a = m.ajouter(A)
    m.passer()
    m.github(A)
    vrai = m.S.juger

    def perdu(p):
        """Efface un résultat avant de juger. [rend: 2] ①–⑪ : [sort: non]"""
        git(m.distant, "update-ref", "-d", "refs/heads/epreuves-longues/9001/" + CODES[0])
        return vrai(p)
    m.S.juger = perdu
    try:
        t, code = m.passer(60)
    finally:
        m.S.juger = vrai
    exiger(code == 4 and m.journal(a)[-1] == ("JUGER", "INCONNU") and "attend encore des morceaux" in t.splitlines()[0], (t, m.journal(a)))


def c22(M):
    """La première n'a pas rendu son tableau : la file S'ARRÊTE et garde les suivantes ; l'état dit s'il calcule encore, s'il est arrivé,
    ou quoi répondre ; chaque réponse marche. Un rejeu attend aussi. [rend: rien] ①–⑪ : cas. [sort: non]"""
    def arretee():
        """Un monde où A et D attendent B. [rend: 3] ①–⑪ : A, une nouvelle ; D, un rejeu ; rien n'est parti. [sort: non]"""
        m = M()
        m.au_carnet(B, D, fiche=False)
        a, d = m.ajouter(A, "|"), m.ajouter(D)
        t, code = m.passer()
        exiger(code == 4 and not m.quoi() and m.journal(a)[-1] == ("AUTORISER", "INCONNU") and not m.journal(d), (t, m.journal(d)))
        exiger(t.split("AVANT CE PASSAGE")[0].startswith("FILE ARRÊTÉE. %s E01 attend les résultats de %s" % (A, B)) and "ENSUITE : %s E01" % D in t
               and "n'est pas arrivé, et rien ne calcule" in t and "« refais %s »" % B in t and "BACKLOG" not in t and "carnet" not in t, t)
        return m, a, d
    m, a, _d = arretee()   # « refais » : T-2, B passe devant et part, bien que D soit partie sans tableau elle aussi
    m.ajouter(B)
    t, _ = m.passer(60)
    exiger(m.quoi() == ["envoi de 3"] == m.quoi(B) and t.startswith("EN COURS : " + B), (m.quoi(), t))
    m, a, _d = arretee()   # B relancée à la main : elle calcule ; puis son tableau arrive ; « relance »
    jeu, qui = "refs/heads/travail-jouer-%s-tranches", "e <e@e> %d +0100"
    git(m.distant, "update-ref", jeu % (B + "-BIS-E01"), m.depart)   # une autre stratégie, dont le nom commence pareil
    t, _ = m.passer(60)
    exiger("n'est pas arrivé, et rien ne calcule" in t, t)
    for heures, dit, tu in ((1, "RIEN À RÉPONDRE", "refais"), (5, "C'EST TROP LONG, à regarder par le Chat", "RIEN À RÉPONDRE")):
        parti = m.heure() - datetime.timedelta(hours=heures)
        git(m.distant, "update-ref", jeu % (B + "-E01"), git(m.distant, "hash-object", "-t", "commit", "-w", "--stdin", entree="tree %s\nauthor %s\ncommitter %s\n\njeu\n" % (
            git(m.distant, "rev-parse", m.depart + "^{tree}"), qui % parti.timestamp(), qui % parti.timestamp())))
        t, _ = m.passer()
        exiger("Ses calculs sont partis le %s." % parti.strftime("%d-%m à %Hh%M") in t and dit in t and tu not in t and not m.quoi(), (heures, t))
    git(m.distant, "update-ref", jeu % (B + "-E01"), m.depart)
    m.au_carnet(B, D, fiche=False, _0={"pointe_des_tranches": m.depart})   # rangée, sans tableau : plus rien ne calcule
    t, _ = m.passer(60)
    exiger("n'est pas arrivé, et rien ne calcule" in t, t)
    m.au_carnet(B, D, _0={"pointe_des_tranches": m.depart})
    t, _ = m.passer(60)
    exiger("Ce tableau est arrivé. À RÉPONDRE AU CHAT : « relance »" in t and "refais" not in t and not m.quoi(), t)
    m.geste("--relancer", a)
    m.passer()
    exiger(m.quoi() == ["envoi de 3"] == m.quoi(A), m.quoi())
    m, a, _d = arretee()   # « continue sans » : A devient la première
    m.place("0.1", A)
    t, _ = m.passer()
    exiger("C'est elle, maintenant, la première" in t and "est arrivé" not in t, t)
    m.geste("--relancer", a)
    m.passer()
    exiger(m.quoi(A) == ["envoi de 3"], m.quoi())
    m, a, _d = arretee()   # un nom mal tapé au réglage se dit en clair
    m.place("0.1", "CONNORS RSI2")
    m.geste("--relancer", a)
    t, _ = m.passer()
    exiger("nomme « CONNORS RSI2 », qui n'est pas une stratégie connue" in t and not m.quoi(), t)
    m, a, d = arretee()    # un rejeu attend comme les autres
    m.geste("--abandonner", a)
    t, _ = m.passer()
    exiger(not m.quoi() and m.journal(d)[-1] == ("AUTORISER", "INCONNU"), t)


def c23(M):
    """LA FICHE DE L'IDÉE (Jean-Luc, 26-12-2026 à 18h05) : une stratégie nouvelle sans fiche est refusée, le motif dit quoi faire, la
    suivante part ; avec sa fiche sur main, elle part. [rend: rien] ①–⑪ : cas. [sort: non]"""
    m, neuve = M(), "ESSAI-NEUF"
    K = m.S.L.C
    m.changer(K.REGISTRE_DES_STRATEGIES, lambda x: x + next(l for l in reversed(x.splitlines(True)) if l.startswith(B + ",")).replace(B, neuve, 1))
    with open(os.path.join(m.atelier, m.S.L.TABLEAU_VALIDE % (B, "E01")), encoding="utf-8") as fh:
        reglages = fh.read().replace(B, neuve)
    m.changer(m.S.L.TABLEAU_VALIDE % (neuve, "E01"), lambda _x: reglages)
    m.changer(K.CATALOGUE_DES_IDEES, lambda _x: ";".join(K.CATALOGUE_DES_IDEES_COLONNES) + "\nC-01" + ";factice" * 8 + ";FICHE:%s\n" % neuve)
    sans, suivante = m.ajouter(neuve), m.ajouter(B, ACCORD)
    t, _code = m.passer()
    exiger(m.journal(sans) == [("AUTORISER", "REFUSÉE")] and "modele C-01" in t and not m.quoi(neuve), t)
    exiger(m.journal(suivante)[0] == ("AUTORISER", "LIVRÉ"), (t, m.journal(suivante)))
    m.github(B)
    os.makedirs(os.path.join(m.atelier, K.DOSSIER_DES_FICHES_DES_IDEES))
    m.changer(K.DOSSIER_DES_FICHES_DES_IDEES + "/C-01.md", lambda _x: "# C-01 · factice\n" + "".join(
        "\n## %d · %s\n\nnon dit\n" % r for r in enumerate(K.RUBRIQUES_D_UNE_FICHE, 1)))
    avec = m.ajouter(neuve)
    t, _code = m.passer(60)
    exiger(m.journal(avec)[:1] == [("AUTORISER", "LIVRÉ")], (t, m.journal(avec)))


def c24(M):
    """« NE VOIT PAS L'AVENIR » (01-01-2027) : sans épreuve verte pour CE signal, la stratégie est refusée, le motif dit quoi envoyer, la suivante
    part. Signal changé depuis, épreuve rouge pour lui, épreuve verte effacée par une rouge plus récente, réglage du signal varié :
    refusée. Rouge pour une autre raison : ne prouve rien, la verte d'avant vaut toujours. Et A-1703 : un tableau d'un autre
    essai est refusé. [rend: rien] ①–⑪ : cas. [sort: non]"""
    L = None

    def essai(quoi, attendu):
        """Un monde, un geste, deux demandes. [rend: rien] ①–⑪ : A part, ou est refusée avec ces mots et la file passe à B. [sort: non]"""
        m = M()
        quoi(m)
        a, b = m.ajouter(A), m.ajouter(B)
        t, _ = m.passer()
        exiger((m.journal(a)[0] == ("AUTORISER", "LIVRÉ")) == (attendu == "") and attendu in t, (attendu, t))
        exiger(bool(m.quoi(A)) == (attendu == "") and (attendu == "" or m.journal(a) == [("AUTORISER", "REFUSÉE")] and m.journal(b)[0][0] == "AUTORISER"), (m.quoi(), m.journal(b)))   # la file ne s'arrête pas
    effacer = lambda m: git(m.distant, "update-ref", "-d", "refs/heads/epreuves-longues/800/ArriveeSignaux")
    m = M()
    L = m.S.L
    with open(os.path.join(m.atelier, L.C.REGISTRE_DES_STRATEGIES), encoding="utf-8-sig") as fh:
        module = [l for l in csv.DictReader(fh) if l["id"] == A][-1]["module_signal"]
    essai(lambda m: None, "")
    essai(effacer, "aucune épreuve verte pour ce signal")
    essai(lambda m: m.changer(module, lambda x: x + "\nDECALAGE = -1\n", eprouve=False), "envoyer l'épreuve ArriveeSignaux")
    essai(lambda m: m.changer(module, lambda x: x + "\n# un commentaire\n", eprouve=False), "")
    essai(lambda m: m.eprouver("-> code 1 · REFUSÉ · lit le lendemain", 1, 900), "ROUGE pour ce signal (passage 900)")
    essai(lambda m: m.eprouver(code=1, passage=900), "")
    essai(lambda m: (effacer(m), m.eprouver(code=1, passage=900)), "aucune épreuve verte")
    essai(lambda m: (effacer(m), m.eprouver(passage=900, pointe="a" * 40)), "une épreuve verte existe (passage 900), mais la version éprouvée n'existe plus")
    # un module d'AIDE (superviseur R-759, 01-01-2027, § 5) : la vraie règle DOUBLE-7 décide avec MODULE_POSITIONS ; son changement se voit,
    # celui de ses textes ou d'une aide qu'elle ne charge pas, non ; et la définition du rejeu ne bouge pas
    sid, aide = "CONNORS-DOUBLE-7-LIVRE", "programmes/MODULE_POSITIONS.py"
    dire = lambda: (lambda c: L.arrivee_non_prouvee(c, git(c, "rev-parse", "origin/main"), sid, "E01"))(m.machine())
    avant = git(m.distant, "rev-parse", "main")
    exiger(dire() == "", dire())
    m.changer(aide, lambda x: x + "\n# un commentaire\n", eprouve=False)
    m.changer("programmes/MODULE_GLISSEMENT.py", lambda x: x + "\nAUTRE = 1\n", eprouve=False)
    exiger(dire() == "", dire())
    m.changer(aide, lambda x: x + "\nAIDE_CHANGEE = 1\n", eprouve=False)
    exiger("aucune épreuve verte pour ce signal" in dire(), dire())
    lire = lambda v: (lambda f: git(m.distant, "show", "%s:%s" % (v, f)))
    exiger(L.code_du_signal(lire(avant), "programmes/MODULE_SIGNAL_PLUS_BAS.py") == L.code_du_signal(lire("main"), "programmes/MODULE_SIGNAL_PLUS_BAS.py"), "rejeu")
    tableau = L.TABLEAU_VALIDE % (A, "E01")
    essai(lambda m: m.changer(tableau, lambda x: x + "%s,E01,signal.periode,2,2;3,jours,OUI,essai,Jean-Luc le 23-12-2026,x\n" % A), "signal.periode varie")
    essai(lambda m: m.changer(tableau, lambda x: x.replace(A + ",E01,", A + ",E02,")), "il porte %s E02 (A-1703)" % A)
    essai(lambda m: m.changer(tableau, lambda x: x.replace(A + ",E01,", B + ",E01,")), "il porte %s E01 (A-1703)" % B)


def c26(M):
    """LES TRANCHES DE L'ÉPREUVE D'ARRIVÉE (02-01-2027, DR-2) : une stratégie part si la tranche générale est verte ET si son signal passe dans
    une tranche allée au bout, sur la même version jouée ; l'échec d'un autre signal ne la bloque pas ; une preuve d'avant, d'un seul tenant,
    vaut toujours ; un refus plus récent, même sur une version disparue, exige une preuve neuve. [rend: rien] ①–⑪ : cas. [sort: non]"""
    import DECOUPER_EN_TRANCHES as D
    passe, refuse = "-> code 0 · PASSE · épreuve", "-> code 1 · REFUSÉ · lit le lendemain"
    fin = lambda k: D.ligne_de_fin(k, 7, 9) + "\n"
    sans = "la tranche générale ArriveeSignauxT0 n'est pas verte"

    def essai(nom, attendu, *tranches, seul_tenant=False):
        """Un monde, des résultats, une question au lanceur. [rend: 1] ①–⑪ : « » attendu : elle peut partir ; sinon ces mots. [sort: non]"""
        m = M()
        if not seul_tenant:     # le monde en dépose une, verte, au passage 800
            git(m.distant, "update-ref", "-d", "refs/heads/epreuves-longues/800/ArriveeSignaux")
        for k, options in tranches:
            m.eprouver(epreuve="ArriveeSignauxT%d" % k, **dict({"fin": fin(k), "dits": {} if not k else {A: passe}, "passage": 900}, **options))
        c = m.machine()
        dit = m.S.L.arrivee_non_prouvee(c, git(c, "rev-parse", "origin/main"), A, "E01")
        exiger(dit == "" if attendu == "" else attendu in dit, (nom, attendu, dit))
        return m
    essai("générale et tranche vertes", "", (0, {}), (3, {}))
    essai("deux passages de la même version", "", (0, {"passage": 901}), (3, {}))
    essai("tranche générale manquante", sans, (3, {}))
    essai("tranche générale rouge", sans, (0, {"code": 1}), (3, {}))
    essai("tranche générale rejouée, rouge la dernière fois", sans, (0, {}), (0, {"code": 1, "passage": 902}), (3, {}))
    essai("tranche générale d'une autre version", sans, (0, {"pointe": "b" * 40}), (3, {}))
    essai("tranche du signal manquante", "aucune épreuve verte pour ce signal", (0, {}), (3, {"dits": {B: passe}}))
    essai("un AUTRE signal refusé dans la même tranche", "", (0, {}), (3, {"code": 1, "dits": {A: passe, B: refuse}}))
    essai("une AUTRE tranche rouge", "", (0, {}), (3, {}), (4, {"code": 1, "dits": {B: refuse}}))
    essai("ce signal refusé", "ROUGE pour ce signal (passage 900)", (0, {}), (3, {"code": 1, "dits": {A: refuse, B: passe}}))
    essai("ce signal refusé après une preuve d'un seul tenant", "ROUGE pour ce signal (passage 900)", (3, {"code": 1, "dits": {A: refuse}}), seul_tenant=True)
    refus = lambda passage, pointe="b" * 40: (3, {"code": 1, "dits": {A: refuse}, "passage": passage, "pointe": pointe})
    disparue = "sur la version bbbbbbbbb, introuvable même après l'avoir demandée au dépôt. NON PROUVÉ : que ce code refusé soit celui d'aujourd'hui"
    essai("refus plus récent, version disparue", disparue, (0, {}), (3, {}), refus(950))
    essai("le même, après une preuve d'un seul tenant", disparue, refus(950), seul_tenant=True)
    essai("le même, puis une preuve neuve", "", (0, {"passage": 960}), (3, {"passage": 960}), refus(950))
    essai("refus plus ancien, version disparue", "", (0, {}), (3, {}), refus(890))
    essai("un AUTRE signal refusé, version disparue", "", (0, {}), (3, {}), (4, {"code": 1, "dits": {B: refuse}, "passage": 950, "pointe": "b" * 40}))
    # un délai ou une panne n'est pas un refus, sur une version connue ou non (relecteur du 02-01-2027)
    for pointe in (None, "b" * 40):
        for dit in ("-> code 124 · délai de 3900 s dépassé", "-> code 1 · MemoryError: panne"):
            muet = (3, {"code": 2, "dits": {A: dit}, "passage": 950, "pointe": pointe})
            essai("sans verdict après une preuve : %s" % dit, "", (0, {}), (3, {}), muet)
            essai("sans verdict, seul : %s" % dit, "n'a pas rendu de verdict (délai ou panne)", (0, {}), muet)
    essai("non jouable n'est pas une panne", "n'a pas rendu de verdict (le juge ne peut pas jouer ce signal)", (0, {}), (3, {
        "code": 2, "dits": {A: "-> code 3 · NON JOUABLE · ValueError : réglage inconnu"}}))
    essai("ce signal refusé, ce qui est prouvé", "dans son code d'aujourd'hui. NON PROUVÉ : qu'il lise l'avenir, si le refus", (0, {}), (3, {"code": 1, "dits": {A: refuse}}))
    # l'épreuve a changé depuis la preuve ; un texte changé ne compte pas ; une preuve neuve suffit
    for geste, attendu in ((lambda x: x + "\nCONTROLE_AJOUTE = 1\n", "mais l'épreuve elle-même a changé depuis"), (lambda x: x + "\n# un commentaire\n", "")):
        for fichier in (EPREUVE_D_ARRIVEE, "programmes/COMPARER_L_ARRIVEE_DES_SIGNAUX.py"):
            for tranches in (((0, {}), (3, {})), ()):
                m = essai("preuve d'avant", "", *tranches, seul_tenant=not tranches)
                m.changer(fichier, geste, eprouve=False)
                c = m.machine()
                dit = m.S.L.arrivee_non_prouvee(c, git(c, "rev-parse", "origin/main"), A, "E01")
                exiger(dit == "" if attendu == "" else attendu in dit, (fichier, attendu, dit))
    # un brouillon refusé sur une branche vivante que le clone n'a pas : sa version est demandée, son code n'est pas celui de main
    m = essai("avant le brouillon", "", (0, {}), (3, {}))
    with open(os.path.join(m.atelier, m.S.L.C.REGISTRE_DES_STRATEGIES), encoding="utf-8-sig") as fh:
        module = [l for l in csv.DictReader(fh) if l["id"] == A][-1]["module_signal"]
    c = m.machine()
    git(m.atelier, "checkout", "-q", "-b", "travail-brouillon")
    with open(os.path.join(m.atelier, module), "a", encoding="utf-8") as fh:
        fh.write("\nDECALAGE = -1\n")
    git(m.atelier, "commit", "-q", "-am", "brouillon")
    git(m.atelier, "push", "-q", "origin", "travail-brouillon")
    brouillon = git(m.atelier, "rev-parse", "HEAD")
    m.eprouver(epreuve="ArriveeSignauxT3", fin=fin(3), dits={A: refuse}, code=1, passage=950, pointe=brouillon)
    exiger(m.S.L.T.LIVRER.git(c, "cat-file", "-e", brouillon).returncode != 0, "le clone avait déjà le brouillon")
    dit = m.S.L.arrivee_non_prouvee(c, git(c, "rev-parse", "origin/main"), A, "E01")
    exiger(dit == "", ("brouillon refusé sur une branche vivante", dit))
    essai("tranche coupée par le délai", "aucune épreuve verte pour ce signal", (0, {}), (3, {"code": 124, "fin": "ARRÊTÉE : plus de 19112 s\n"}))
    essai("ligne de fin d'une autre tranche", "aucune épreuve verte pour ce signal", (0, {}), (3, {"fin": fin(4)}))
    essai("preuve d'avant les tranches, seule", "", seul_tenant=True)
    essai("preuve d'avant les tranches, générale rouge depuis", "", (0, {"code": 1}), (3, {"dits": {B: passe}}), seul_tenant=True)
    m = essai("signal éprouvé", "", (0, {}), (3, {}))
    with open(os.path.join(m.atelier, m.S.L.C.REGISTRE_DES_STRATEGIES), encoding="utf-8-sig") as fh:
        module = [l for l in csv.DictReader(fh) if l["id"] == A][-1]["module_signal"]
    m.changer(module, lambda x: x + "\nDECALAGE = -1\n", eprouve=False)
    c = m.machine()
    exiger("aucune épreuve verte" in m.S.L.arrivee_non_prouvee(c, git(c, "rev-parse", "origin/main"), A, "E01"), "signal changé depuis ses tranches")


def c25(M):
    """Des versions refusées au jugement (A-1701 ①) : la file s'arrête UNE fois, les motifs de toutes sont au journal, aucun examen n'est
    demandé. [rend: rien] ①–⑪ : cas ; le 31-12-2026, trois relances pour lire un motif effacé. [sort: non]"""
    m = M()
    m.modes(**{A.replace("-", "_"): "juge_refuse", "retenues": 3})
    a = m.ajouter(A)
    m.passer()
    m.github(A)
    t, code = m.passer(60)
    fin = [l for l in m.S.lire_la_branche(m.machine())[2] if l["demande"] == a][-1]
    exiger(code == 4 and (fin["etape"], fin["etat"]) == ("JUGER", "INCONNU") and json.loads(fin["detail"])["versions_refusees"] == {
        "V-0002": "NON FAIT — sans stop"} and "1 version(s) refusée(s) sur 3" in t and "QUESTION POUR JEAN-LUC" not in t, (t, fin))


CAS = {"C%d" % (i + 1): f for i, f in enumerate((c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21, c22, c23, c24, c25, c26))}
# nom : (texte à remplacer, remplaçant, cas qui doit tomber[, programme saboté : le séquenceur si rien n'est dit])
SEQUENCEUR, LANCEUR = ("ENCHAINER_LES_STRATEGIES.py", "LANCER_UNE_STRATEGIE.py")
SABOTAGES = {
    "S1 clone non figé": ('"+refs/heads/travail-*:refs/remotes/origin/travail-*"', '"+refs/heads/*:refs/remotes/origin/*"', "C2"),
    "S2 départ relu à chaque fois": ('geler(p["depot"], p["base"], dossier)', 'geler(p["depot"], K.git(p["depot"], "rev-parse", MAIN).decode().strip(), dossier)', "C2"),
    "S3 clone superficiel admis": ('if K.git(depot, "rev-parse", "--is-shallow-repository").strip() != b"false":', "if False:", "C12"),
    "S4 gh non contrôlé": ("    insister(L.T.passages_vivants, depot, [BRANCHE])", "    pass", "C12"),
    "S5 disque non contrôlé": ('if shutil.disk_usage(travail).free < ', 'if 0 > ', "C12"),
    "S6 forme de l'accord": (" or not L.DECLINER.VALIDATION.fullmatch(par)", "", "C6"),
    "S7 date future": (" or jour > maintenant().date()", "", "C6"),
    "S8 action inconnue": (' or "\\n| %s |" % action not in "\\n" + backlog', "", "C6"),
    "S99 fiche de l'idée non exigée": ("motifs += [sans_fiche] if sans_fiche else []", "pass", "C23"),
    "S100 fiches de main non lues": ("L.C.DOSSIER_DES_FICHES_DES_IDEES):", "):", "C23"),
    "S9 famille non contrôlée": ("for m in (refus, refus_2) if m", "for m in (refus,) if m", "C6"),
    "S10 file relue après l'accord": ('p.update(json.loads(l["detail"]), envoye_le=l["heure"])', 'p.update(json.loads(l["detail"]), envoye_le=l["heure"], strategie=d["strategie"])', "C14"),
    "S11 accord réutilisé": ("        if servi and (d[", "        if False and (d[", "C14"),
    "S12 accord de famille réutilisé": ('{d.get("accord"), d.get("famille")}', '{d.get("accord")}', "C14"),
    "S13 accord consommé sans verdict": ('jugees = {l["demande"] for l in journal if (l["etape"], l["etat"]) == ("JUGER", FAIT)}', 'jugees = {l["demande"] for l in journal if l["demande"] != p["demande"]}', "C8"),
    "S15 étape prise non relue": ("else situation(lignes) == (A_FAIRE, etape)):", "else True):", "C4"),
    "S15bis abandon pendant la prise non relu": ("else situation(lignes) == (A_FAIRE, etape)):", "else True):", "C17"),
    "S16 réservation éternelle": ('if etat == COMMENCEE and depuis(json.loads(lignes[-1]["detail"])["jusqu_a"]) < 0:', "if etat == COMMENCEE:", "C5"),
    "S16bis coupure prise pour une étape à faire": ("in (EN_FILE, ATTEND, RELANCEE) else", "in (EN_FILE, ATTEND, RELANCEE, COMMENCEE) else", "C5"),
    "S16ter INCONNU pris pour une étape à faire": ("in (EN_FILE, ATTEND, RELANCEE) else", "in (EN_FILE, ATTEND, RELANCEE, INCONNU) else", "C8"),
    "S16quater étape commencée sans l'écrire": ("    tenir(p, debut=True)\n", "    pass\n", "C5"),
    "S18 relance tue au carnet": ('p["relance"]) if p["relance"] else ""', 'p["relance"]) if False else ""', "C5"),
    "S19 validation non lue": ("motifs += L.reglages_non_valides(", "motifs += 0 * L.reglages_non_valides(", "C6"),
    "S20 rejeu sans accord": ("    if rejeu and not accorde:", "    if False:", "C6"),
    "S21 fiche non exigée": ("    if sid != elle and", "    if False and sid != elle and", "C7"),
    "S22 fiche d'une version non ancêtre": ('                ["merge-base", "--is-ancestor", l["commit_du_code"], MAIN])):', "                )):", "C7"),
    "S23 fiche de la stratégie non exigée": (' or not (fiche or p["nature"] == "REJEU"):', ":", "C7"),
    "S24 fiche d'un rejeu exigée": ('not (fiche or p["nature"] == "REJEU")', "not fiche", "C7"),
    "S25 verdict sans carnet": ('if l["id_lancement"] == carnet.get("id_lancement")), None)', "), None)", "C8"),
    "S26 juge en panne compté verdict": ('(vide or "examen_final" in etat)', "True", "C8"),
    "S27 une file arrêtée et l'appel continue": ("            if statut != A_FAIRE:", "            if statut == CLOSE:", "C8"),
    "S29 abandon non déclaré au carnet": ("        K.abandonner(depot, pointes[-1]", "        print(pointes[-1]", "C8"),
    "S30 une seule lecture": ("    for essai in range(3):", "    for essai in (2,):", "C9"),
    "S31 prolongation ratée mortelle": ("                    except L.V.Impossible:\n                        pass", "                    except L.V.Impossible:\n                        raise", "C9"),
    "S32 passage vivant ignoré": ("    if vivants or depuis(", "    if depuis(", "C10"),
    "S33 envoi tout frais ignoré": (' or depuis(p["envoye_le"]) < SILENCE_DU_DEPART', "", "C1"),
    "S34 morceau rouge compté vert": (" if s == 0}", "}", "C10"),
    "S35 doublons vivants attendus": ("    if len(verts) == len(codes):", "    if len(verts) == len(codes) and not vivants:", "C10"),
    "S36 doublons comptés deux fois": ("verts = {c for _p, c, s in resultats if s == 0}", "verts = [c for _p, c, s in resultats if s == 0]", "C10"),
    "S37 examen ouvert": ("p[\"essai\"], L.SUR_GITHUB + clone]", "p[\"essai\"], L.SUR_GITHUB + clone, L.DEPOT + clone]", "C11"),
    "S38 question tue": ('        if detail["retenues"]:', "        if False:", "C11"),
    "S39 changement sur main tu": ('*fichiers).decode()', '*fichiers).decode()[:0]', "C11"),
    "S40 vert quand rien ne tourne": ("    dites, code = [], 3\n", "    dites, code = [], 0\n", "C12"),
    "S41 branche absente lue vide": ("    if not haut:\n        raise L.V.Impossible(\"la branche", "    if False:\n        raise L.V.Impossible(\"la branche", "C12"),
    "S42 doublon admis": ("if any(nom_de(x) == nom_de(neuve) and", "if any(False and", "C13"),
    "S43 dossier de travail laissé": ("    finally:\n        shutil.rmtree(dossier, ignore_errors=True)", "    finally:\n        pass", "C1"),
    "S45 fin prévue inventée": ('"non connue" if not fin', '"vers 22h46" if not fin', "C1"),
    "S46 suivantes tues": ("suivantes = [nom_de(x) for x in file if", "suivantes = [nom_de(x) for x in [] if", "C1"),
    "S47 signal non comparé": ("return fiche, au_commit(commit, L.TABLEAU_VALIDE % (sid, essai)), modules", "return fiche, au_commit(commit, L.TABLEAU_VALIDE % (sid, essai)), 0", "C15"),
    "S48 signal importé non suivi": ('re.findall(r"\\bMODULE_SIGNAL_\\w+", texte)', 're.findall("RIEN", texte)', "C15", LANCEUR),
    "S49 texte du signal compté": ("LIRE_LE_CODE.empreinte_du_code(texte)", "texte", "C15", LANCEUR),
    "S119 motifs des refus perdus": ("dict(parti, **refusees, message=", "dict(parti, message=", "C25"),
    "S111 l'avenir non demandé": ("    motifs += [sans_preuve] if sans_preuve else []\n", "", "C24"),
    "S120 module d'aide non suivi": ("ici, module, aides=True), \"signal", "ici, module), \"signal", "C24", LANCEUR),
    "S121 aide suivie pour le rejeu aussi": ("code_sans_textes(texte))] if aides else []", "code_sans_textes(texte))]", "C24", LANCEUR),
    "S122 version effacée non dite": ("effacees += [passage] if", "effacees += [] if", "C24", LANCEUR),
    "S123 morceaux en erreur tus": ("if erreurs else \"\")}", "if False else \"\")}", "C10"),
    "S112 signal changé depuis l'épreuve": ("lecteur(pointe), module, aides=True) != attendu:", "lecteur(pointe), module, aides=True) is None:", "C24", LANCEUR),
    "S113 refus de l'épreuve tu": ("        if refus:\n", "        if False:\n", "C24", LANCEUR),
    "S114 épreuve rouge prise pour verte": ("        if code == EPREUVE_D_ARRIVEE:\n            if rendu.get(\"code_de_sortie\") == 0:", "        if code == EPREUVE_D_ARRIVEE:\n            if True:", "C24", LANCEUR),
    "S124 tranche générale non exigée": ("            if dents.get(pointe) == 0:\n", "            if True:\n", "C26", LANCEUR),
    "S125 tranche générale d'une autre version admise": ("            if dents.get(pointe) == 0:\n", "            if 0 in dents.values():\n", "C26", LANCEUR),
    "S126 tranche coupée prise pour finie": ("elif TRANCHES.allee_au_bout(sortie, tranche[code]):", "else:", "C26", LANCEUR),
    "S127 le rouge d'un autre signal bloque": ("elif TRANCHES.allee_au_bout(sortie, tranche[code]):", "elif rendu.get(\"code_de_sortie\") == 0 and TRANCHES.allee_au_bout(sortie, tranche[code]):", "C26", LANCEUR),
    "S128 preuve d'un seul tenant oubliée": ("            if rendu.get(\"code_de_sortie\") == 0:\n                return \"\"\n", "            pass\n", "C26", LANCEUR),
    "S129 tranches non lues": ("(r.rsplit(\"/\", 1)[1] in tranche or r.rsplit(\"/\", 1)[1] == EPREUVE_D_ARRIVEE)", "r.rsplit(\"/\", 1)[1] == EPREUVE_D_ARRIVEE", "C26", LANCEUR),
    "S130 refus lu dans une tranche tu": ("        if refus:\n", "        if refus and code == EPREUVE_D_ARRIVEE:\n", "C26", LANCEUR),
    "S131 refus sur une version disparue tu": ("        if refus:\n", "        if refus and connue:\n", "C26", LANCEUR),
    "S132 panne prise pour un refus": ('if d.startswith("-> code 1 · REFUSÉ")]', 'if not d.startswith("-> code 0 · PASSE")]', "C26", LANCEUR),
    "S133 preuve d'une autre épreuve admise": ("        if code_de_l_epreuve(ici, lecteur(pointe)) != epreuve:\n", "        if False:\n", "C26", LANCEUR),
    "S134 comparaison de l'épreuve oubliée": ("for f in (chemin, COMPARAISON_D_ARRIVEE)}", "for f in (chemin,)}", "C26", LANCEUR),
    "S135 version dite introuvable sans la demander": ('    T.LIVRER.git(clone, "fetch", "-q", "--no-tags", "origin", pointe)\n', "", "C26", LANCEUR),
    "S115 réglage du signal varié admis": ("    if varies:\n", "    if False:\n", "C24", LANCEUR),
    "S116 tableau d'un autre essai admis": ("    if autre:\n        return autre\n    lignes =", "    if False:\n        return autre\n    lignes =", "C24", LANCEUR),
    "S50 réservation non prolongée": ("if time.monotonic() - renouvele > RENOUVELER_S:", "if False:", "C16"),
    "S68 question sans alerte": ('questions.append(a_envoyer[-1] +', 'questions.append(a_envoyer.pop() +', "C11"),
    "S69 question qui change à chaque version": ('une seule fois) ?" % (nom, detail["retenues"]))', 'une seule fois) ?" % (nom, detail["retenues"]) + suite)', "C11"),
    "S70 refus sans alerte": ("                a_envoyer.append(finies[-1])\n", "", "C12"),
    "S71 code 2 sans message": ('        print("À ENVOYER : le séquenceur', '        str("À ENVOYER : le séquenceur', "C12"),
    "S72 résultats rangés tus à l'arrêt": ('if l["pointe_des_tranches"] in pointes', "if False", "C5"),
    "S73 abandon pris pour un résultat": ('                   and l["resultat"] != L.C.CARNET_ABANDONNE] if pointes', '                   ] if pointes', "C8"),
    "S74 relance d'un rejeu tue au carnet": ('for x in (p["accord"], relance) if x)', 'for x in (p["accord"] or relance,) if x)', "C8"),
    "S75 attente trop longue non envoyée": ("    if alerte or longue:", "    if alerte:", "C10"),
    "S76 message sur plusieurs lignes": ('" ".join(a_envoyer.split())] if a_envoyer else []), 4 if a_envoyer else code', 'a_envoyer] if a_envoyer else []), 4 if a_envoyer else code', "C8"),
    "S78 --etat sans la ligne à envoyer": ("if a_envoyer else []), 4 if a_envoyer else 0", "if False else []), 4 if a_envoyer else 0", "C20"),
    "S77 alerte d'arrêt sans ce qu'il y a à répondre": ('" ".join([tete] + reponses[:1])', "tete", "C5"),
    "S79 fiche déclarée impossible prise pour une fiche": (' and n.endswith(".csv")]', "]", "C7"),
    "S80 tableau à 0 opération pris pour des chiffres": ('float(x["operations"] or 0) > 0 and ', "", "C7"),
    "S81 taux de réussite non exigé": (' and x["taux_reussite_pct"]', "", "C7"),
    "S82 nombre de jours non exigé": (' and x[L.C.jours_pour_atteindre_l_objectif]', "", "C7"),
    "S83 lancement sans versions jouées admis": ('if not l or l["resultat"] != L.C.CARNET_VERSIONS_JOUEES or any(', "if not l or any(", "C7"),
    "S84 fiche d'un vieux code admise": ('l["commit_du_code"] + ":programmes/FAIRE_LA_FICHE_COMPLETE.py"]', 'l["commit_du_code"]]', "C7"),
    "S85 fiche d'une autre admise": (' if l["strategie"] == elle}', "}", "C7"),
    "S86 vieille fiche illisible bloque": ("        except (L.V.Impossible, ValueError):\n            illisibles", "        except ZeroDivisionError:\n            illisibles", "C7"),
    "S87 fiche illisible non nommée": (" if illisibles else []\n", " if False else []\n", "C7"),
    "S88 la première attend aussi": ("    if sid != elle and", "    if", "C22"),
    "S89 refus au lieu d'un arrêt": ('        return INCONNU, {"attend"', '        return REFUS, {"attend"', "C22"),
    "S90 la première, remise en file, reste derrière": ('if x["strategie"] == attendue), ouvertes[0])', "if False), ouvertes[0])", "C22"),
    "S91 calcul en cours non dit": ("    if derniere and derniere[0] not in", "    if False and derniere[0] not in", "C22"),
    "S92 calcul fini dit en cours": ('    if derniere and derniere[0] not in {l["pointe_des_tranches"] for l in siens.values()}:', "    if derniere:", "C22"),
    "S93 arrivée non dite": ("            elif ou == ARRIVE:", "            elif False:", "C22"),
    "S95 calcul mort jamais dit": ('if depuis(parti) > float(reglages["alerte_min"]):', "if False:", "C22"),
    "S96 nom voisin pris pour elle": ('jeu[:-1] + "E[0-9][0-9]-*"', "jeu", "C22"),
    "S97 nom inconnu au réglage tu": ("    if elle not in {", "    if False and elle not in {", "C22"),
    "S98 la nouvelle première non dite": ('            if d["strategie"] == elle:', "            if False:", "C22"),
    "S94 un rejeu n'attend pas": ("    if sid != elle and", "    if not rejeu and sid != elle and", "C22"),
    "S51 attente trop longue tue": ('longue = minutes > float(reglages["alerte_min"])', "longue = False", "C16"),
    "S52 résultat écrit sans vérifier": ('["appel"] == appel if appel', '["appel"] if appel', "C17"),
    "S53 aucune opération prise pour une panne": ('vide = rangee and rangee["resultat"]', 'vide = False and rangee["resultat"]', "C18"),
    "S54 verdict tu": ('            finies.append("VERDICT du', '            0 and finies.append("VERDICT du', "C18"),
    "S55 verdict affiché sans fin": ('elif depuis(fin["heure"]) < 1440', 'elif 0 < 1440', "C18"),
    "S56 morceaux manquants renvoyés seuls": ("        return ATTEND, detail\n    erreurs =", "        return ATTEND, detail\n    travailler(p)\n    erreurs =", "C10"),
    "S57 relancer l'attente au lieu de l'envoi": ('{"a_refaire": "ENVOYER", ', '{"a_refaire": "ATTENDRE", ', "C10"),
    "S58 famille non lue à l'autorisation": ('    if deja and not p["famille_accordee_par"]:', "    if False:", "C6"),
    "S59 geste sans raison": ('and not raison.strip():', "and False:", "C8"),
    "S60 relance permise à tout moment": ("([ARRETEE], RELANCEE)", "([A_FAIRE, ARRETEE], RELANCEE)", "C13"),
    "S61 lanceur orphelin": (", preexec_fn=mourir_avec_le_sequenceur", "", "C19"),
    "S62 SIGTERM non attrapé": ("    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))\n", "", "C19"),
    "S63 état imprimé à la fin seulement": ('    print("\\n".join(["AVANT CE PASSAGE :"]', '    str("\\n".join(["AVANT CE PASSAGE :"]', "C1"),
    "S64 silence tu": ('if muet > float(', 'if False and muet > float(', "C20"),
    "S65 arrêt tu": ("    if statut == ARRETEE:\n        return \"FILE", "    if False:\n        return \"FILE", "C20"),
    "S66 envoi relancé qui juge, non vu": ('etape = "JUGER" if "retenues" in detail else ', "etape = ", "C10"),
    "S67 jugement qui attend encore compté verdict": ('if etat != FAIT or "retenues" in detail else (INCONNU', 'if True else (INCONNU', "C21"),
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
    changé, le seul cas visé, dans un autre processus ; un texte introuvable, où qu'il soit → lève avant d'en jouer un seul. [sort: non]"""
    muets = []
    textes = {}
    for f in (SEQUENCEUR, LANCEUR):
        with open(os.path.join(source, "programmes", f), encoding="utf-8") as fh:
            textes[f] = fh.read()
    sabotages = {nom: s if len(s) == 4 else s + (SEQUENCEUR,) for nom, s in SABOTAGES.items()}
    perdus = ["%s : texte trouvé %d fois" % (nom, textes[f].count(avant)) for nom, (avant, _a, _c, f) in sabotages.items() if textes[f].count(avant) != 1]
    if perdus:
        raise ValueError(" · ".join(perdus))
    for nom, (avant, apres, cas, sabote) in sabotages.items():
        if seuls and nom.split()[0] not in seuls:
            continue
        with tempfile.TemporaryDirectory(prefix="sabotage_sequenceur_") as d:
            os.makedirs(os.path.join(d, "programmes"))
            for f in os.listdir(os.path.join(source, "programmes")):
                if f.endswith(".py") and f not in textes:
                    os.symlink(os.path.join(source, "programmes", f), os.path.join(d, "programmes", f))
            for autre in ("donnees", "tests", "gouvernance", "emp.py", "BACKLOG_DECISIONS.md"):
                os.symlink(os.path.join(source, autre), os.path.join(d, autre))
            for f, texte in textes.items():   # de vrais fichiers : un lien chargerait ses voisins à côté de l'original
                with open(os.path.join(d, "programmes", f), "w", encoding="utf-8") as fh:
                    fh.write(texte.replace(avant, apres) if f == sabote else texte)
            try:
                p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), d, "--sans-sabotages", "--seulement=" + cas],
                                   capture_output=True, text=True, timeout=600)
            except subprocess.TimeoutExpired:   # compté muet, et les suivants sont joués quand même
                muets.append(nom)
                print("MUET  %s → %s : pas fini en 600 s" % (nom, cas), flush=True)
                continue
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
