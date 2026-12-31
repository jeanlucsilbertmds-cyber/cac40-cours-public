#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_CARNET_DES_RESULTATS_Mer_23-12-2026.py — Mer 23-12-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Éprouve le CARNET DES RÉSULTATS (A-768 ③, décision de Jean-Luc du 14-11-2026, confirmée le 23-12-2026) :
programmes/TENIR_LE_CARNET_DES_RESULTATS.py, et ses deux branchements dans programmes/LANCER_UNE_STRATEGIE.py. Les
lancements sont ceux du VRAI lanceur et du VRAI enchaîneur sur la copie factice de
tests/EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py (fiche factice, cours fabriqués de 2024, moulinette en doublures) ;
le dépôt du carnet est un dépôt git LOCAL jetable. Rien n'est lu ni écrit sur GitHub. Puis des SABOTAGES : chacun retire
une ligne du programme et doit faire tomber le cas nommé.

USAGE
    python3 -B tests/EPREUVES_DU_CARNET_DES_RESULTATS_Mer_23-12-2026.py <source> [--sans-sabotages] [--seulement=S1,S2]
        [--sans-jeu]

① RÔLE — Prouver que le carnet refuse un calcul déjà fait, garde chaque résultat à côté des anciens, et se plaint quand il
  ne peut pas être lu ou écrit.
② CONTEXTE D'APPEL — À la main, ou par la certification.
③ ENTRÉE — `<source>` : la racine du dépôt éprouvé ; `--seulement=` : les seuls sabotages nommés ; `--sans-jeu` : sans le
  vrai jeu de N20 (quatre minutes) ni ses sabotages, pour travailler ; la certification ne la passe pas. Deux VRAIES lignes de
  résultats (R-732) : tests/temoins/CARNET_VRAIES_LIGNES_*.csv, les versions 1 et 2 de FORCE-REL-252 E01 jouées le
  23-12-2026.
④ CONDITIONS D'ENTRÉE — git ; les deux programmes et l'épreuve du lanceur dans la source.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 un cas tombe ou un sabotage ne mord pas · 2 l'épreuve n'a pas pu tourner.
⑥ TRAITEMENT — les cas de CAS ; puis, par sabotage, une copie des programmes faite de liens, le programme visé changé, et
  les seuls cas que le sabotage doit faire tomber.
⑦ UNITÉ — —
⑧ POURQUOI — R-731, R-732.
⑨ CE QUI CLOCHE — ① N20 joue TROIS versions (la fiche, une « quand jouer », une sans stop ni durée) d'une fiche FICTIVE
  au signal tiré au hasard, sur les 20 ans : il ne voit que les fichiers ouverts par ces chemins-là ; une version, un
  signal ou un barème qui ouvrirait un autre fichier ne serait pas vu ; son espion ne voit pas non plus un chemin donné
  en octets, un programme qui n'est pas en Python, un Python lancé avec « -I », ni un simple « ce fichier existe-t-il ? »
  (os.path.exists). ② Le vrai GitHub et un vrai réseau ne sont pas
  joués. Le lancement sur GitHub du
  lanceur, carnet compris, passe par les cas G de l'épreuve du lanceur, sur des dépôts locaux.
⑩ EFFET — Écrit dans un dossier temporaire, effacé à la fin.
⑪ TERMINAISON — Chaque lancement est borné à 120 s, le vrai jeu à 1 800 s. [sort: oui — code]
"""
import ast
import csv
import hashlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
CARNET, LANCEUR = "TENIR_LE_CARNET_DES_RESULTATS.py", "LANCER_UNE_STRATEGIE.py"
REGISTRE_DES_ESSAIS, CONTRAT = "TENIR_LE_REGISTRE_DES_ESSAIS.py", "CONTRATS_DES_FICHIERS.py"
COMPOSITION = os.path.join(ICI, "EPREUVES_DE_LA_MOULINETTE_SUR_LA_COMPOSITION_DU_JOUR_Mer_02-12-2026.py")
EPREUVE_DU_LANCEUR = os.path.join(ICI, "EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py")
VRAIES = os.path.join(ICI, "temoins", "CARNET_VRAIES_LIGNES_%s_FORCE-REL-252_E01.csv")
BRANCHE = "carnet/resultats-des-strategies"


def charger(chemin, nom):
    """Charge un programme par son chemin. [rend: 1] ①–⑪ : outil ; exécute son code de tête ; rend la main. [sort: non]"""
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def git(d, *a, **k):
    """git dans `d` ; rend les octets de sa sortie, lève s'il échoue. [rend: 1] ①–⑪ : outil, borné à 60 s. [sort: non]"""
    return subprocess.run(["git", "-C", d, "-c", "user.name=e", "-c", "user.email=e@e", *a], capture_output=True,
                          check=True, timeout=60, **k).stdout


class Banc:
    """Un dépôt de carnet jetable et les copies factices qui y rangent. ①–⑪ : outil des cas. [rend: rien] [sort: non]"""

    def __init__(self, L, prog_dir, dossier):
        """Fabrique le dépôt. [rend: rien] ①–⑪ : `L` l'épreuve du lanceur, `prog_dir` les programmes éprouvés, `dossier`
        absent ; écrit sous `dossier` ; rend la main. [sort: non]"""
        self.L, self.prog, self.d, self.n = L, prog_dir, dossier, 0
        os.makedirs(dossier)
        self.clone = L.carnet_d_epreuve(os.path.join(dossier, "banc"))
        self.distant = os.path.join(dossier, "banc_carnet", "distant.git")
        self.ch = None

    def copie(self):
        """Fabrique une copie factice neuve ; rend son chemin. [rend: 1] ①–⑪ : comme `L.fabriquer`. [sort: non]"""
        self.n += 1
        c = self.L.fabriquer(os.path.join(self.d, "copie%d" % self.n))
        registre = os.path.join(self.clone, *self.L.REGISTRE_DES_STRATEGIES.split("/"))
        if not os.path.exists(registre):
            shutil.copyfile(os.path.join(c, *self.L.REGISTRE_DES_STRATEGIES.split("/")), registre)
        return c

    @property
    def K(self):
        """Le programme du carnet éprouvé, chargé dans ce processus. [rend: 1] ①–⑪ : outil des cas ; exécute son code de
        tête une fois ; rend la main. [sort: non]"""
        if not hasattr(self, "_K"):
            # le registre des essais, que le carnet prend à côté de lui, est celui du dossier ÉPROUVÉ, saboté ou non
            nom = REGISTRE_DES_ESSAIS[:-3]
            avant = sys.modules.pop(nom, None)
            sys.path.insert(0, self.prog)
            try:
                self._K = charger(os.path.join(self.prog, CARNET), "carnet_%s" % os.path.basename(self.d))
            finally:
                sys.path.remove(self.prog)
                sys.modules.pop(nom, None)
                if avant is not None:
                    sys.modules[nom] = avant
        return self._K

    def lancer(self, c, *options):
        """Lance le vrai lanceur en deux tranches ; rend (code, sortie). [rend: 2] ①–⑪ : borné. [sort: non]"""
        options = options if any(o.startswith("--carnet") for o in options) else options + ("--carnet=" + self.clone,)
        return self.L.lancer(os.path.join(self.prog, LANCEUR), c, "--tranches=2", *options)

    def outil(self, *a, depot=None):
        """Lance le programme du carnet ; rend (code, sortie). [rend: 2] ①–⑪ : borné à 120 s. [sort: non]"""
        p = subprocess.run([sys.executable, "-B", os.path.join(self.prog, CARNET), depot or self.clone, *a], capture_output=True,
                           text=True, timeout=120)
        return p.returncode, p.stdout + p.stderr

    def index(self):
        """Rend l'index lu dans le dépôt DISTANT, sans passer par le programme. [rend: 1] ①–⑪ : lit. [sort: non]"""
        try:
            texte = git(self.distant, "show", BRANCHE + ":INDEX_DU_CARNET.csv").decode()
        except subprocess.CalledProcessError:
            return []
        return list(csv.DictReader(io.StringIO(texte)))

    def fichier(self, nom):
        """Rend les octets d'un fichier du carnet distant. [rend: 1] ①–⑪ : lit ; lève s'il manque. [sort: non]"""
        return git(self.distant, "show", "%s:%s" % (BRANCHE, nom))

    def crochet(self, texte):
        """Pose (ou retire, None) un crochet qui juge les poussées au dépôt distant. [rend: rien] ①–⑪ : écrit. [sort: non]"""
        f = os.path.join(self.distant, "hooks", "pre-receive")
        if texte is None:
            os.remove(f)
            return
        os.makedirs(os.path.dirname(f), exist_ok=True)
        with open(f, "w") as fh:
            fh.write("#!/bin/sh\n" + texte)
        os.chmod(f, 0o755)

    def forcer(self, change):
        """Commet au carnet distant un arbre changé à la main par `change(dossier)`. [rend: rien] ①–⑪ : le geste
        interdit que le contrôle doit voir ; écrit. [sort: non]"""
        d = tempfile.mkdtemp(dir=self.d)
        git(self.d, "clone", "-q", "-b", BRANCHE, self.distant, d)
        change(d)
        git(d, "add", "-A")
        git(d, "commit", "-q", "-m", "geste à la main")
        git(d, "push", "-q", "origin", "HEAD:refs/heads/" + BRANCHE)


def chaine(L, c):
    """Rend le dossier de chaîne d'une copie. [rend: 1] ①–⑪ : jointure. [sort: non]"""
    return os.path.join(c, L.CH)


def tranches_jouees(L, c):
    """Compte les tranches témoignées d'une copie. [rend: 1] ①–⑪ : lit le journal. [sort: non]"""
    return len([e for e in L.journal(c) if e.startswith("2-tranche-")])


def changer(chemin, avant, apres):
    """Remplace un texte présent une fois dans un fichier. [rend: rien] ①–⑪ : lève s'il n'y est pas une fois. [sort: non]"""
    t = open(chemin, encoding="utf-8").read()
    if t.count(avant) != 1:
        raise RuntimeError("ancre absente de %s : %r" % (chemin, avant))
    with open(chemin, "w", encoding="utf-8") as fh:
        fh.write(t.replace(avant, apres))


def n1_ranger(b):
    """N1 — un lancement range ses résultats, son tri et ses empreintes. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    c = b.copie()
    code, _o = b.lancer(c)
    i = b.index()
    ch = chaine(b.L, c)
    if code != 0 or len(i) != 1:
        return False, "code %d, %d ligne(s)" % (code, len(i))
    l = i[0]
    memes = all(b.fichier("%s/%s" % (l["id_lancement"], os.path.basename(f))) == open(os.path.join(ch, f), "rb").read()
                for f in ("e2/RESULTATS_%s_E01.csv" % b.L.SID, "e3/TRI_%s_E01.csv" % b.L.SID))
    series = hashlib.sha256(open(os.path.join(ch, "e2/RESULTATS_%s_E01_SERIES_QUOTIDIENNES.csv" % b.L.SID),
                                 "rb").read()).hexdigest()
    lourds = [f for f in git(b.distant, "ls-tree", "-r", "--name-only", BRANCHE).decode().split() if "SERIES" in f]
    ok = memes and l["versions"] == "7" and l["retenues_par_le_tri"] == "2" and l["empreinte_des_series"] == series and \
        not lourds and "INCONNU" not in (l["empreinte_des_reglages"], l["empreinte_du_code"], l["empreinte_des_donnees"],
                                         l["empreinte_des_cours"]) and l["passages_github"].startswith("AUCUN") and \
        l["resultat"] == "VERSIONS JOUÉES"
    return ok, "%s, %s versions, octets identiques %s" % (l["id_lancement"], l["versions"], memes)


def n2_refuser(b):
    """N2 — le même calcul dans une autre copie est refusé AVANT tout jeu, et le refus dit où lire. [rend: 2] ①–⑪ : cas ;
    rend la main. [sort: non]"""
    b.lancer(b.copie())
    c = b.copie()
    code, o = b.lancer(c)
    ident = b.index()[0]["id_lancement"]
    ok = code == 1 and "TRANCHES DÉJÀ JOUÉES" in o and "git show origin/%s:%s/RESULTATS" % (BRANCHE, ident) in o and \
        tranches_jouees(b.L, c) == 0 and len(b.index()) == 1 and b.L.etat(c)["statut"] == "ÉCHEC"
    return ok, "code %d, tranches jouées %d, lignes %d" % (code, tranches_jouees(b.L, c), len(b.index()))


def n3_rejeu(b):
    """N3 — un rejeu voulu s'ajoute, avec sa raison ; l'ancien résultat ne bouge pas ; sans raison écrite, refus d'usage.
    [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    b.lancer(b.copie())
    avant = git(b.distant, "rev-parse", "%s:%s" % (BRANCHE, b.index()[0]["id_lancement"]))
    c = b.copie()
    vide, _o = b.lancer(c, "--rejeu-voulu=")
    code, _o = b.lancer(c, "--rejeu-voulu=vérifier la machine, neuve")
    i = b.index()
    ok = vide == 2 and code == 0 and len(i) == 2 and i[0]["raison_du_rejeu"] == "" and \
        i[1]["raison_du_rejeu"] == "vérifier la machine, neuve" and i[0]["id_lancement"] != i[1]["id_lancement"] and \
        git(b.distant, "rev-parse", "%s:%s" % (BRANCHE, i[0]["id_lancement"])) == avant
    return ok, "codes %d puis %d, %d lignes" % (vide, code, len(i))


def n4_reprise(b):
    """N4 — une reprise passe, d'un lancement neuf comme d'un rejeu voulu, sans redire la raison ; une chaîne finie ne se
    range pas deux fois. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    codes = []
    for options in ((), ("--rejeu-voulu=épreuve de reprise",)):
        c = b.copie()
        coupure = os.path.join(c, "SABOTAGE_JOUER_1")
        open(coupure, "w").close()
        codes.append(b.lancer(c, *options)[0])
        codes.append(len(b.index()))
        os.remove(coupure)
        codes.append(b.lancer(c)[0])
        codes.append(b.lancer(c)[0])
    i = b.index()
    ok = codes == [1, 0, 0, 0, 1, 1, 0, 0] and len(i) == 2 and i[1]["raison_du_rejeu"] == "épreuve de reprise"
    return ok, "codes et lignes %s, %d lignes" % (codes, len(i))


def quatre_si(c):
    """Fait rendre 4 (« aucune opération ») au jeu de la copie tant que le fichier CODE4 existe. [rend: 1] ①–⑪ : outil ;
    rend le chemin de ce fichier. [sort: non]"""
    changer(os.path.join(c, "programmes/JOUER_LES_VERSIONS.py"), "comb, sortie, tranche = sys.argv[2]",
            'if os.path.exists("CODE4"):\n    sys.exit(4)\ncomb, sortie, tranche = sys.argv[2]')
    f = os.path.join(c, "CODE4")
    open(f, "w").close()
    return f


def n5_ecriture_impossible(b):
    """N5 — la poussée est refusée : le lancement est en échec ; relancé une fois le dépôt rétabli, il range sans rejouer.
    [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    c = b.copie()
    b.crochet("exit 1\n")
    code, o = b.lancer(c)
    e, joues = b.L.etat(c), len(b.L.etat(c).get("etapes", []))
    b.crochet(None)
    code2, _o = b.lancer(c)
    apres = [x for x in b.L.etat(c)["etapes"][joues:] if x["etape"] == "jouer"]
    ok = code not in (0, None) and "NON RANGÉS" in o and e["statut"] == "ÉCHEC" and code2 == 0 and not apres and \
        len(b.index()) == 1
    return ok, "codes %d puis %d, %s, %d ligne(s)" % (code, code2, e["statut"], len(b.index()))


def neuf(b, nom):
    """Rend un clone NEUF du dépôt du carnet, qui n'a encore rien lu. [rend: 1] ①–⑪ : outil des cas ; écrit. [sort: non]"""
    d = os.path.join(b.d, nom)
    git(b.d, "init", "-q", "-b", "main", d)
    git(d, "remote", "add", "origin", b.distant)
    b.L.brancher(d, b.distant)
    shutil.copytree(os.path.join(b.clone, "donnees"), os.path.join(d, "donnees"))
    return d


def reglage(depot, garde):
    """Garde, dans les réglages d'un clone, les seules lignes que `garde` accepte. [rend: rien] ①–⑪ : outil. [sort: non]"""
    f = os.path.join(depot, "donnees", "REGLAGES_DU_REGISTRE_DES_ESSAIS.csv")
    with open(f, encoding="utf-8") as fh:
        lignes = [l for l in fh if garde(l)]
    with open(f, "w", encoding="utf-8") as fh:
        fh.writelines(lignes)


def n6_injoignable(b):
    """N6 — carnet non donné, dépôt étranger, ou branche supprimée : rien n'est joué, code 2. [rend: 2] ①–⑪ : cas ; rend la
    main. [sort: non]"""
    c = b.copie()
    p = subprocess.run([sys.executable, "-B", os.path.join(b.prog, LANCEUR), c, b.L.SID, b.L.ESSAI, "--tranches=2"],
                       capture_output=True, text=True, timeout=120)
    sans = (p.returncode, tranches_jouees(b.L, c))
    git(b.clone, "remote", "set-url", "origin", b.distant)
    etranger = (b.lancer(c)[0], tranches_jouees(b.L, c))
    b.L.brancher(b.clone, b.distant)
    bon = b.lancer(c)[0]
    git(b.distant, "branch", "-D", BRANCHE)
    d = b.copie()
    supprimee = (b.lancer(d)[0], tranches_jouees(b.L, d))
    return (sans, etranger, bon, supprimee) == ((2, 0), (2, 0), 0, (2, 0)), "%s" % ((sans, etranger, bon, supprimee),)


def n7_code_ou_donnees(b):
    """N7 — un commentaire changé : même calcul, refus ; une donnée changée, puis le code : le jeu part, et le fichier
    changé est nommé (le cas d'A-1624). [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    b.lancer(b.copie())
    jouer = "programmes/JOUER_LES_VERSIONS.py"
    c = b.copie()
    with open(os.path.join(c, jouer), "a", encoding="utf-8") as fh:
        fh.write("# un commentaire\n")
    commentaire = b.lancer(c)[0]
    c = b.copie()
    with open(os.path.join(c, "donnees", "cours_factices_2024.csv"), "a", encoding="utf-8") as fh:
        fh.write("2024-03-21,121\n")
    donnee, o1 = b.lancer(c)
    c = b.copie()
    changer(os.path.join(c, jouer), "/ 1000, 2)", "/ 1000, 3)")
    code, o2 = b.lancer(c)
    ok = (commentaire, donnee, code) == (1, 0, 0) and "autres données (donnees/cours_factices_2024.csv)" in o1 and \
        "(%s)" % jouer in o2 and len(b.index()) == 3
    return ok, "codes %s, %d lignes" % ((commentaire, donnee, code), len(b.index()))


def n8_code_change_en_route(b):
    """N8 — le code change entre deux tranches d'une même chaîne : refus. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    c = b.copie()
    open(os.path.join(c, "SABOTAGE_JOUER_1"), "w").close()
    b.lancer(c)
    os.remove(os.path.join(c, "SABOTAGE_JOUER_1"))
    changer(os.path.join(c, "programmes/JOUER_LES_VERSIONS.py"), "/ 1000, 2)", "/ 1000, 3)")
    code, o = b.lancer(c)
    return code == 1 and "empreinte_du_code changé" in o and tranches_jouees(b.L, c) == 1 and not b.index(), \
        "code %d, tranches %d" % (code, tranches_jouees(b.L, c))


def n9_deux_ecrivains(b):
    """N9 — la première poussée est refusée une fois, puis passe ; un second clone, resté sur l'ancien sommet, ajoute sans
    effacer. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    b.crochet('[ -e "$GIT_DIR/deja" ] || { touch "$GIT_DIR/deja"; exit 1; }\n')
    un = b.lancer(b.copie())[0]
    autre = os.path.join(b.d, "autre")
    shutil.copytree(b.clone, autre)
    deux = b.lancer(b.copie(), "--rejeu-voulu=un")[0]
    trois = b.lancer(b.copie(), "--rejeu-voulu=deux", "--carnet=" + autre)[0]
    i = b.index()
    ok = (un, deux, trois) == (0, 0, 0) and [l["raison_du_rejeu"] for l in i] == ["", "un", "deux"] and all(
        b.fichier("%s/TRI_%s_E01.csv" % (l["id_lancement"], b.L.SID)) for l in i)
    return ok, "codes %s, raisons %s" % ((un, deux, trois), [l["raison_du_rejeu"] for l in i])


def n10_controler(b):
    """N10 — le contrôle : vert sur un carnet sain ; rouge sur une chaîne jouée sans carnet, un résultat retouché, une
    ligne d'index retirée ; une branche de jeu sans ligne est « à vérifier », pas un défaut. [rend: 2] ①–⑪ : cas ; rend la
    main. [sort: non]"""
    c = b.copie()
    b.lancer(c)
    git(b.clone, "commit", "-q", "--allow-empty", "-m", "jeu")
    jeu = git(b.clone, "rev-parse", "HEAD").decode().strip()
    git(b.clone, "push", "-q", "origin", jeu + ":refs/heads/travail-jouer-PERDUE-E01-tranches")
    sain = b.outil("--controler", chaine(b.L, c))
    d = b.copie()
    with open(os.path.join(d, "donnees", "cours_factices_2024.csv"), "a", encoding="utf-8") as fh:
        fh.write("2024-03-21,121\n")   # d'autres résultats que ceux de la première copie
    for etape in (("preparer",), ("decliner",), ("jouer", "0", "1"), ("assembler",)):
        b.L.ench(os.path.join(b.prog, LANCEUR), d, *etape)
    absente = b.outil("--controler", chaine(b.L, c), chaine(b.L, d))
    ident = b.index()[0]["id_lancement"]
    b.forcer(lambda x: changer(os.path.join(x, ident, "TRI_%s_E01.csv" % b.L.SID), "0007", "0001"))
    retouche = b.outil("--controler")
    b.forcer(lambda x: changer(os.path.join(x, "INDEX_DU_CARNET.csv"), ident + ",", "AUTRE,"))
    retiree = b.outil("--controler")
    ok = sain[0] == 0 and "PERDUE" in sain[1] and "à vérifier" in sain[1] and absente[0] == 1 and \
        "ABSENT DU CARNET : " + chaine(b.L, d) in absente[1] and absente[1].count("❌") == 1 and retouche[0] == 1 and \
        "modifié ou effacé" in retouche[1] and "différent de l'empreinte" in retouche[1] and retiree[0] == 1 and \
        "l'index a perdu" in retiree[1] and "dossier sans ligne" in retiree[1]
    return ok, "codes %s" % ([x[0] for x in (sain, absente, retouche, retiree)],)


def vraie_chaine(b, dossier, change=None, quand="2026-12-23 11h21:41"):
    """Écrit une chaîne faite de deux VRAIES versions de FORCE-REL-252 E01 ; rend son chemin. [rend: 1]

    ①–⑪ : ① la matière de N11 (R-732) · ② N11 et les cas qui rangent sans lancer · ③ `dossier` absent ; `change` : une fonction qui sabote les
    octets des résultats AVANT leur témoin, ou None ; `quand` : la date du journal · ④ — · ⑤ UNE valeur · ⑥ les deux témoins recopiés, un tri vide, un
    journal · ⑦ — · ⑧ — · ⑨ les réglages validés sont factices · ⑩ écrit · ⑪ rend la main. [sort: non]"""
    ch = os.path.join(dossier, "CHAINE_FORCE-REL-252_E01")
    resultats = open(VRAIES % "RESULTATS", "rb").read()
    contenus = [("0-variables-validees", "valide/VARIABLES_DE_DECLINAISON_FORCE-REL-252_E01.csv", b"parametre\n"),
                ("1-decliner", "e1/COMBINATOIRE_FORCE-REL-252_E01.csv", open(VRAIES % "COMBINATOIRE", "rb").read()),
                ("2-assembler", "e2/RESULTATS_FORCE-REL-252_E01.csv", change(resultats) if change else resultats),
                ("3-trier", "e3/TRI_FORCE-REL-252_E01.csv", b"id_version\n")]
    journal = "etape,fichier,sha256,ecrit_le\n"
    for etape, f, octets in contenus:
        os.makedirs(os.path.dirname(os.path.join(ch, f)))
        with open(os.path.join(ch, f), "wb") as fh:
            fh.write(octets)
        journal += "%s,%s,%s,%s\n" % (etape, f, hashlib.sha256(octets).hexdigest(), quand)
    with open(os.path.join(ch, "JOURNAL_DE_LA_CHAINE.csv"), "w", encoding="utf-8") as fh:
        fh.write(journal)
    return ch


def n11_vraie_ligne(b):
    """N11 — deux vraies lignes importées : poussées tout de suite, empreintes lues dans les lignes, code INCONNU jamais
    inventé ; le lancement suivant s'ajoute. Sabotées : deux fichiers de cours, une version en moins, un octet changé après
    le témoin → rien n'est rangé. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    refus = []
    premiere = open(VRAIES % "RESULTATS", "rb").read().splitlines(True)
    for n, change in enumerate((lambda o: (b"0" * 16).join(o.rsplit(b"d6676b9ba345ed77", 1)),
                                lambda o: b"".join(premiere[:2]), None)):
        ch = vraie_chaine(b, os.path.join(b.d, "vraie%d" % n), change)
        if change is None:
            with open(os.path.join(ch, "e2/RESULTATS_FORCE-REL-252_E01.csv"), "ab") as fh:
                fh.write(b"\n")
        refus.append(b.outil("--importer", ch)[0])
    ch = vraie_chaine(b, os.path.join(b.d, "vraie"))
    code, o = b.outil("--importer", ch, "--mention=essai, de mention")
    au_distant = len(b.index())
    encore = b.outil("--importer", ch)
    lance = b.lancer(b.copie())[0]
    i = b.index()
    ok = refus == [2, 2, 2] and code == 0 and "RANGÉ ET POUSSÉ" in o and au_distant == 1 and "DÉJÀ AU CARNET" in encore[1] and \
        lance == 0 and len(i) == 2 and b.outil("--importer", ch, "--pousser")[0] == 2
    if ok:
        l = i[0]
        ok = (l["strategie"], l["versions"], l["empreinte_de_la_fiche"], l["empreinte_des_cours"], l["empreinte_du_code"],
              l["passages_github"], l["mention"], l["origine"]) == ("FORCE-REL-252", "2", "3a420822b6d5eee4",
              "d6676b9ba345ed77", "INCONNU", "INCONNU", "essai, de mention", "IMPORT")
    return ok, "refus %s, import %d, au distant %d puis %d" % (refus, code, au_distant, len(i))


def n12_vrai_code(b):
    """N12 — sur les vrais programmes : l'empreinte porte les divisions des sociétés sorties (A-1624), le référentiel et
    les chiffres de référence cherchés par leur début, le sceau du découpage figé ; pas l'installeur ; un registre qui
    grandit chaque soir y est par la valeur lue, ou pas du tout ; les avis des banques, pour la seule
    fiche qui les demande. Du contrat, seules comptent les parties lues : une
    constante étrangère n'y change rien (écrite avec une variable de boucle au nom d'un attribut très employé, « append »,
    et un bloc de ligne de commande), une constante lue si. [rend: 2] ①–⑪ : cas ; lit la source ; rend la main.
    [sort: non]"""
    d = b.K.empreintes_du_calcul(b.source, "programmes/MODULE_SIGNAL_FORCE_RELATIVE.py", "FORCE-REL-252")
    par = {n: {f for m, f, _e in d if m == n} for n in ("code", "donnees", "lecture")}
    entiers = ["DIVISIONS_DES_SOCIETES_SORTIES.csv", "BAREME_FRAIS.csv", "REFERENTIEL_VALEURS", "golden_tests_",
               "TABLEAU_100_TRADES_C5E10", ".csv.fige.json"]
    manquants = [x for x in entiers if not any(x in f for f in par["donnees"])]
    codes = {"programmes/" + x for x in ("COURBE_DES_CALCULS.py", "JUGE_DES_STRATEGIES.py", CONTRAT,
                                         "MODULE_SIGNAL_FORCE_RELATIVE.py")}
    from CONTRATS_DES_FICHIERS import REGISTRE_DES_STRATEGIES   # le registre se nomme au contrat (R-708)
    lues = {"donnees/cours_maitre.csv", REGISTRE_DES_STRATEGIES, "donnees/DECLARATIONS_DATEES.csv",
            "gouvernance/REGISTRE_REGLES.md"}
    bannis = {"programmes/INSTALLER.py", "programmes/CERTIFIER_LA_VERSION.py", "donnees/historique_mesures.csv",
              "donnees/signaux_du_jour.json"} | lues
    ok = not manquants and codes <= par["code"] and par["lecture"] == lues and not bannis & (par["code"] | par["donnees"]) \
        and any("MODULE_STATISTIQUES" in f for f in par["code"])
    # LES AVIS DES BANQUES (superviseur R-759 du 24-12-2026, M1) : comptés pour la seule fiche qui les demande
    avis = lambda lignes: {f for _n, f, _e in lignes if "AVIS_DES_BANQUES" in f}
    vraie = b.K.V.fiche_du_registre
    b.K.V.fiche_du_registre = lambda *a, **k: dict(
        vraie(*a, **k), donnees_demandees="cours + cours de toutes les valeurs + avis des banques")
    try:
        demande = avis(b.K.empreintes_du_calcul(b.source, "programmes/MODULE_SIGNAL_AVIS_RELEVE.py", "FORCE-REL-252"))
    finally:
        b.K.V.fiche_du_registre = vraie
    ok = ok and not avis(d) and demande == {"programmes/LIRE_LES_AVIS_DES_BANQUES.py", "donnees/AVIS_DES_BANQUES.csv"}
    autres = [ast.parse(open(os.path.join(b.source, f), encoding="utf-8").read()) for f in par["code"] if CONTRAT not in f]
    texte = open(os.path.join(b.source, "programmes", CONTRAT), encoding="utf-8").read()
    lue = 'FICHIER_DES_DIVISIONS_DES_SORTIES = "'
    empreintes = [b.K.court([ast.dump(i) for i in b.K.contrat_lu(ast.parse(x), autres)]) for x in (
        texte, texte + '\nCHOSE = [append for append in (1,)]\nif __name__ == "__main__":\n    append = 2\n',
        texte.replace(lue, lue + "x"))]
    ok = ok and texte.count(lue) == 1 and empreintes[0] == empreintes[1] != empreintes[2]
    return ok, "%d fichiers ; avis des banques : %d pour cette fiche, %d pour une qui les demande ; manquants %s ; lectures %d ; de trop %s" % (
        len(d), len(avis(d)), len(demande), manquants, len(par["lecture"]), sorted(bannis & (par["code"] | par["donnees"])))


def n13_noms(b):
    """N13 — une stratégie renommée garde son empreinte de réglages ; un réglage changé, ou une version en moins, en donne
    une autre ; INCONNU reste INCONNU. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    K = b.K
    l = list(csv.DictReader(open(VRAIES % "COMBINATOIRE", encoding="utf-8")))
    f = K.empreinte_de_tout_le_lancement
    ref = f("a" * 16, l)
    renomme = f("a" * 16, [dict(x, id_version="Z%d" % n, strategie="Z", essai="E9") for n, x in enumerate(l)][::-1])
    regle = f("a" * 16, [l[0], dict(l[1], horizon="6")])
    return ref == renomme and len({ref, regle, f("a" * 16, l[:1]), f("b" * 16, l)}) == 4 and f("INCONNU", l) == "INCONNU", \
        "%s / %s" % (ref, renomme)


def ranger(b, nom, quand, **k):
    """Range deux vraies versions datées `quand`, sans lanceur ; rend « rangé » ou le motif du refus. [rend: 1] ①–⑪ : outil
    des cas ; écrit au carnet jetable ; rend la main. [sort: non]"""
    ch = vraie_chaine(b, os.path.join(b.d, nom), k.pop("change", None), quand)
    if not k.pop("assemble", True):   # la chaîne d'une fiche sans opération s'arrête avant l'assemblage
        f = os.path.join(ch, "JOURNAL_DE_LA_CHAINE.csv")
        with open(f, encoding="utf-8") as fh:
            lignes = [l for l in fh if not l.startswith(("2-", "3-"))]
        with open(f, "w", encoding="utf-8") as fh:
            fh.writelines(lignes)
    try:
        b.K.ranger(k.pop("depot", b.clone), ch, **k)
        return "rangé"
    except b.K.V.Impossible as e:
        return str(e)


def n14_jamais_forcer(b):
    """N14 — un autre écrivain a poussé après la lecture du sommet : la poussée est refusée, recommencée sur le nouveau
    sommet, et sa ligne reste. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    un = ranger(b, "un", "2026-12-23 11h00:01")
    vieux, vrai = b.K.sommet(b.clone), b.K.sommet
    deux = ranger(b, "deux", "2026-12-23 11h00:02")
    restes = [vieux]
    b.K.sommet = lambda depot, premier_import=False: restes.pop() if restes else vrai(depot, premier_import)
    trois = ranger(b, "trois", "2026-12-23 11h00:03")
    dates = [l["joue_le"][-2:] for l in b.index()]
    return (un, deux, trois) == ("rangé",) * 3 and dates == ["01", "02", "03"], "lignes %s" % dates


def n15_meme_identifiant(b):
    """N15 — le même identifiant avec un autre contenu : refusé, le premier reste à l'octet. [rend: 2] ①–⑪ : cas ; rend la
    main. [sort: non]"""
    ranger(b, "un", "2026-12-23 11h00:01")
    avant = git(b.distant, "rev-parse", BRANCHE)
    motif = ranger(b, "deux", "2026-12-23 11h00:01", change=lambda o: o.replace(b",REEL,", b",AUTRE,"))
    return "autre contenu" in motif and git(b.distant, "rev-parse", BRANCHE) == avant, motif[:120]


def n16_relire_apres_la_poussee(b):
    """N16 — le dépôt accepte la poussée puis revient en arrière : le rangement est en échec. [rend: 2] ①–⑪ : cas ; rend la
    main. [sort: non]"""
    ranger(b, "un", "2026-12-23 11h00:01")
    vieux = git(b.distant, "rev-parse", BRANCHE).decode().strip()
    f = os.path.join(b.distant, "hooks", "post-receive")
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w") as fh:
        fh.write("#!/bin/sh\ngit update-ref refs/heads/%s %s\n" % (BRANCHE, vieux))
    os.chmod(f, 0o755)
    motif = ranger(b, "deux", "2026-12-23 11h00:02")
    return motif != "rangé" and len(b.index()) == 1, motif[:120]


def n17_inconnu(b):
    """N17 — INCONNU n'est égal à rien, pas même à INCONNU. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    ranger(b, "un", "2026-12-23 11h00:01")
    l = b.index()[0]
    memes, proches = b.K.chercher(b.clone, dict(l, detail=[]))
    return l["empreinte_du_code"] == "INCONNU" and not memes and len(proches) == 1, "mêmes %d, proches %d" % (
        len(memes), len(proches))


def n18_commencee_avant(b):
    """N18 — une chaîne dont une tranche a été jouée sans carnet finit, et son code est écrit INCONNU. [rend: 2] ①–⑪ : cas ;
    rend la main. [sort: non]"""
    c = b.copie()
    for etape in (("preparer",), ("decliner",), ("jouer", "0", "2")):
        b.L.ench(os.path.join(b.prog, LANCEUR), c, *etape)
    code, _o = b.lancer(c)
    i = b.index()
    return code == 0 and len(i) == 1 and (i[0]["empreinte_du_code"], i[0]["empreinte_des_donnees"]) == ("INCONNU",) * 2 and \
        i[0]["empreinte_des_reglages"] != "INCONNU", "code %d, %d ligne(s)" % (code, len(i))


def n19_ecart_avec_le_releve(b):
    """N19 — le relevé fait avant le jeu et les résultats se contredisent (réglages, cours, fiche) : rien n'est rangé.
    [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    with open(VRAIES % "RESULTATS", encoding="utf-8") as fh:
        vraie = next(csv.DictReader(fh))
    with open(VRAIES % "COMBINATOIRE", encoding="utf-8") as fh:
        comb = list(csv.DictReader(fh))
    juste = {k: vraie[k] for k in ("empreinte_de_la_fiche", "empreinte_des_cours", "cours_joues")}
    juste.update(empreinte_des_reglages=b.K.empreinte_de_tout_le_lancement(vraie["empreinte_de_la_fiche"], comb),
                 empreinte_du_code="c" * 16, empreinte_des_donnees="d" * 16, empreinte_de_la_regle_du_tri="t" * 16,
                 detail=[["code", "x.py", "c" * 16]])
    faux = [ranger(b, "faux%d" % n, "2026-12-23 11h00:0%d" % n, empreintes=dict(juste, **{k: "0" * 16})) for n, k in
            enumerate(("empreinte_des_reglages", "empreinte_des_cours", "empreinte_de_la_fiche"))]
    bon = ranger(b, "bon", "2026-12-23 11h00:09", empreintes=juste)
    return "rangé" not in faux and bon == "rangé" and len(b.index()) == 1, "%s, puis %s" % (
        [m == "rangé" for m in faux], bon)


# LE RELEVÉ DE N20, gardé pour ses sabotages : le jeu n'est joué qu'une fois par lancement de l'épreuve.
RELEVE = {}
# Posé dans un dossier que Python lit au démarrage de CHAQUE processus, le juge lancé par JOUER compris.
ESPION = '''import os, sys
_r, _f = os.environ.get("CARNET_RACINE"), os.environ.get("CARNET_RELEVE")
if _r and _f:
    _d, _vus = os.open(_f, os.O_WRONLY | os.O_APPEND | os.O_CREAT), set()
    def _espion(evenement, arguments):
        if evenement == "open" and isinstance(arguments[0], str):
            p = os.path.abspath(arguments[0])
            if p.startswith(_r + os.sep) and p not in _vus:
                _vus.add(p)
                os.write(_d, (p[len(_r) + 1:] + "\\n").encode())
    sys.addaudithook(_espion)
'''


def jouer_pour_de_vrai(b):
    """Joue trois versions d'une fiche fictive par le vrai JOUER_LES_VERSIONS ; rend les fichiers ouverts. [rend: 1]

    ① RÔLE — La liste réelle de ce que lit le calcul. ② CONTEXTE D'APPEL — N20, une fois.
    ③ ENTRÉE — `b`. ④ CONDITIONS D'ENTRÉE — L'épreuve de la moulinette sur la composition du jour, dont la copie et la
    fiche fictive au signal tiré au hasard sont reprises (R-708). ⑤ SORTIE — UNE valeur : un ensemble de chemins relatifs.
    ⑥ TRAITEMENT — copie ; réglages préparés, validés DANS LA COPIE, déclinés ; trois versions gardées : la fiche, une
    « quand jouer », une sans stop ni durée ; JOUER sur les 20 ans, sous l'ESPION. ⑦ UNITÉ — —
    ⑧ POURQUOI — I2 de la relecture du 23-12-2026 : la liste tirée du texte du code se confronte à ce qui s'ouvre.
    ⑨ CE QUI CLOCHE — ⑨ ① de l'en-tête. Aucun gain n'est affiché. ⑩ EFFET — écrit sous le dossier du banc.
    ⑪ TERMINAISON — borné à 1 800 s ; lève si le jeu ne rend pas 0. [sort: non]"""
    M = charger(COMPOSITION, "composition")
    M.LISTES = {"tp": "4", "sl": "2.5", "horizon": "20", "quand_jouer": "toujours;HAUSSE_CALME"}
    d = os.path.join(b.d, "jeu")
    os.makedirs(d)
    motif = M.preparer(b.source, d, None)
    if motif:
        raise RuntimeError(motif)

    def py(*a, **k):
        """Un programme de la copie, qui doit rendre 0. [rend: 1] ①–⑪ : outil ; borné ; lève sinon. [sort: non]"""
        p = subprocess.run([sys.executable, "-B", *a], cwd=d, capture_output=True, text=True, timeout=1800, **k)
        if p.returncode:
            raise RuntimeError("%s : code %d %s" % (a[0], p.returncode, [l for l in p.stdout.splitlines() if "ARR" in l][:2]))
        return p.stdout

    def table(f, lignes=None):
        """Lit un CSV de la copie, ou l'écrit. [rend: 1] ①–⑪ : outil ; rend les lignes. [sort: non]"""
        if lignes is None:
            with open(os.path.join(d, f), encoding="utf-8") as fh:
                return list(csv.DictReader(fh))
        with open(os.path.join(d, f), "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(lignes[0]))
            w.writeheader()
            w.writerows(lignes)
        return lignes

    py("programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py", M.REGISTRE, M.FICTIVE, M.VOISINAGE, "E01", "_e0")
    f = "_e0/VARIABLES_DE_DECLINAISON_%s_E01.csv" % M.FICTIVE
    jour = datetime.now(M.ZoneInfo("Europe/Paris")).strftime("%d-%m-%Y")
    table(f, [dict(l, valide_par="Jean-Luc le " + jour) if l["jouable"] == "OUI" else l for l in table(f)])
    py("programmes/DECLINER_LES_STRATEGIES.py", M.REGISTRE, f, "_e1")
    toutes = table("_e1/COMBINATOIRE_%s_E01.csv" % M.FICTIVE)
    gardees = [[v for v in toutes if v["version_de_la_fiche"]][0],
               [v for v in toutes if v["quand_jouer"] == "HAUSSE_CALME" and v["horizon"] == "20" and v["sl"] == "0.025"][0],
               [v for v in toutes if v["quand_jouer"] == "toujours" and v["horizon"] == "aucune" and v["sl"] == "sans stop"][0]]
    table("_e1/TROIS.csv", [dict(v, versions_dans_l_essai="3") for v in gardees])
    espion, releve = os.path.join(b.d, "espion"), os.path.join(b.d, "releve.txt")
    os.makedirs(espion)
    with open(os.path.join(espion, "sitecustomize.py"), "w", encoding="utf-8") as fh:
        fh.write(ESPION)
    import CONTRATS_DES_FICHIERS as C
    import PREPARER_LA_MOULINETTE_D_ESSAI as PM
    py("programmes/JOUER_LES_VERSIONS.py", ".", "_e1/TROIS.csv", "_r.csv", "--cours=" + PM.COURS_DES_VINGT_ANS,
       C.OPTION_TYPES_DE_LA_DECLARATION, env=dict(os.environ, PYTHONPATH=espion, CARNET_RACINE=d, CARNET_RELEVE=releve))
    if len(table("_r.csv")) != 3:
        raise RuntimeError("le jeu n'a pas rendu trois versions")
    with open(releve, encoding="utf-8") as fh:
        return set(fh.read().split("\n")) - {""}


def n20_fichiers_ouverts(b):
    """N20 — un vrai jeu : chaque fichier ouvert sous la racine est dans l'empreinte, ou lu autrement avec sa valeur ; aucun
    de ceux dits « jamais ouverts » ne l'est. [rend: 2]

    ① RÔLE — Rendre sûre la liste C.CARNET_LU_AUTREMENT et la règle des noms. ② CONTEXTE D'APPEL — `main`, puis ses
    sabotages. ③ ENTRÉE — `b`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs. ⑥ TRAITEMENT — relevé (`jouer_pour_de_
    vrai`, une fois), confronté à `empreintes_du_calcul` du programme éprouvé ; TOUT fichier
    ouvert sous la racine y est, ou porte une raison comptée à l'écran (`raison`). ⑦ UNITÉ — —
    ⑧ POURQUOI — I2. ⑨ CE QUI CLOCHE — ⑨ ① de l'en-tête. ⑩ EFFET — celui du jeu. ⑪ TERMINAISON — rend la main. [sort: non]"""
    if not RELEVE:
        RELEVE["ouverts"] = jouer_pour_de_vrai(b)
    import COPIER_POUR_LES_BOUCLES as COPIE
    C = b.K.C
    signal = "programmes/MODULE_SIGNAL_AU_HASARD.py"
    dans = {f for _n, f, _e in b.K.empreintes_du_calcul(b.source, signal, "IND-001-RETEST")}
    autres = {(l.get("module_signal") or "").strip() for l in C.fiches_du_registre(
        os.path.join(b.source, *C.REGISTRE_DES_STRATEGIES.split("/"))).values()} - {"", signal}
    autres |= {x for a in autres for x in COPIE.dependances(b.source, a)}

    def raison(f):
        """Dit pourquoi un fichier ouvert n'est pas dans l'empreinte, ou « » si rien ne l'explique. [rend: 1] ①–⑪ : outil de
        N20. [sort: non]"""
        d, nom = os.path.split(f)
        if os.path.basename(d) == "__pycache__":
            programme = os.path.join(os.path.dirname(d), nom.split(".cpython-")[0] + ".py").lstrip("/")
            return "copie compilée d'un programme compté" if programme in dans or raison(programme) else ""
        if f in autres:
            return "signal d'une AUTRE fiche, que le juge charge avant de choisir la sienne"
        if f in ("_r.csv.en_cours", "_r_SERIES_QUOTIDIENNES.csv.en_cours"):
            return "écrit par le jeu : ses résultats"
        return "combinatoire de l'épreuve, comptée par l'empreinte des réglages" if f == "_e1/TROIS.csv" else ""

    lus = RELEVE["ouverts"]
    raisons = {f: raison(f) for f in lus - dans}
    oublies = sorted(f for f, r in raisons.items() if not r)
    lectures = {f for f, (lecture, _raison) in C.CARNET_LU_AUTREMENT.items() if lecture}
    ok = not oublies and len(lus) > 40 and lectures <= lus and signal in lus
    compte = {r: list(raisons.values()).count(r) for r in sorted(set(raisons.values())) if r}
    return ok, "%d fichiers ouverts, %d comptés, écartés avec leur raison : %s ; sans raison : %s ; lectures jamais " \
        "ouvertes : %s" % (len(lus), len(lus & dans), compte, oublies, sorted(lectures - lus))


def n21_controles(b):
    """N21 — index hors contrat, histoire du carnet coupée, fiche absente du registre : dits, jamais verts ; un clone coupé
    sur une AUTRE branche se contrôle. [rend: 2] ①–⑪ : cas ;
    rend la main. [sort: non]"""
    b.lancer(b.copie())
    b.lancer(b.copie(), "--rejeu-voulu=deux commits")
    peu = os.path.join(b.d, "peu")
    git(b.d, "init", "-q", "-b", "main", peu)
    git(peu, "remote", "add", "origin", b.distant)
    git(peu, "fetch", "-q", "--depth", "1", "file://" + b.distant, "%s:refs/remotes/origin/%s" % (BRANCHE, BRANCHE))
    b.L.brancher(peu, b.distant)
    shutil.copytree(os.path.join(b.clone, "donnees"), os.path.join(peu, "donnees"))
    superficiel = b.outil("--controler", depot=peu)
    git(peu, "fetch", "-q", "--unshallow", "file://" + b.distant, BRANCHE)
    git(b.clone, "push", "-q", "file://" + b.distant, "refs/remotes/origin/%s:refs/heads/copie" % BRANCHE)
    for n in ("1", "2"):
        git(b.d, "clone", "-q", "-b", "copie", b.distant, os.path.join(b.d, "ailleurs" + n))
        git(os.path.join(b.d, "ailleurs" + n), "commit", "-q", "--allow-empty", "-m", n)
        git(os.path.join(b.d, "ailleurs" + n), "push", "-q", "origin", "HEAD:copie")
    git(peu, "fetch", "-q", "--depth", "1", "file://" + b.distant, "copie:refs/remotes/origin/copie")
    coupe_ailleurs = b.outil("--controler", depot=peu)
    est_coupe = git(peu, "rev-parse", "--is-shallow-repository").decode().strip()
    registre = os.path.join(b.clone, *b.L.REGISTRE_DES_STRATEGIES.split("/"))
    garde = open(registre, encoding="utf-8").read()
    with open(registre, "w", encoding="utf-8") as fh:
        fh.write("".join(l for l in garde.splitlines(True) if not l.startswith(b.L.SID)))
    sans_fiche = b.outil("--controler")
    with open(registre, "w", encoding="utf-8") as fh:
        fh.write(garde)
    b.forcer(lambda x: changer(os.path.join(x, "INDEX_DU_CARNET.csv"), ",origine,", ",provenance,"))
    hors = b.outil("--index")
    ok = superficiel[0] == 2 and "superficiel" in superficiel[1] and (est_coupe, coupe_ailleurs[0]) == ("true", 0) and sans_fiche[0] == 1 and \
        "n'existe pas au registre" in sans_fiche[1] and hors[0] == 2 and "contrat" in hors[1]
    return ok, "codes %s, coupé ailleurs %s" % ([superficiel[0], sans_fiche[0], hors[0]], (est_coupe, coupe_ailleurs[0]))


def n22_jeton(b):
    """N22 — un FAUX jeton dans l'adresse du dépôt, ou renvoyé par lui : jamais à l'écran ni dans l'état. [rend: 2] ①–⑪ :
    cas ; rend la main. [sort: non]"""
    faux, secret = "ghp_" + "A1b2" * 9, "motdepasse-invente"      # fabriqués ici, valables nulle part
    vus = []
    # L'ADRESSE SE COLLE À L'EXÉCUTION : ce fichier ne porte jamais la forme écrite d'un jeton, que la publication refuse
    protocole, compte, lieu = "https:" + "//", "x-access-token" + ":", "@" + "epreuve.invalid/autre"
    for adresse in (protocole + compte + faux + lieu, protocole + secret + lieu):
        c = b.copie()
        git(b.clone, "remote", "set-url", "origin", adresse)
        code, o = b.lancer(c)
        vus.append((code, faux in o + json.dumps(b.L.etat(c)) or secret in o + json.dumps(b.L.etat(c)),
                    "epreuve.invalid/autre" in o))
    b.L.brancher(b.clone, b.distant)
    b.crochet("echo %s >&2\nexit 1\n" % faux)
    c = b.copie()
    code, o = b.lancer(c)
    vus.append((code, faux in o + json.dumps(b.L.etat(c)), "NON RANGÉS" in o))
    return vus == [(2, False, True)] * 3, "(code, jeton vu, message dit) %s" % vus


def n23_aucune_operation(b):
    """N23 — une fiche qui n'achète jamais (code 4 du jeu) : un résultat, rangé sous ce nom, et refusé au second jeu.
    [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    codes = []
    for _n in (1, 2):
        c = b.copie()
        changer(os.path.join(c, "programmes/JOUER_LES_VERSIONS.py"), "comb, sortie, tranche = sys.argv[2]",
                "sys.exit(4)\ncomb, sortie, tranche = sys.argv[2]")
        code, o = b.lancer(c)
        codes.append((code, len(b.index()), "TRANCHES DÉJÀ JOUÉES" in o))
    i = b.index()
    controle = b.outil("--controler")[0]
    return codes == [(1, 1, False), (1, 1, True)] and i[0]["resultat"].startswith("aucune opération") and \
        i[0]["versions"] == "0" and controle == 0, "codes %s, contrôle %d" % (codes, controle)


def n29_vide_puis_joue(b):
    """N29 — « aucune opération », puis la MÊME chaîne reprise joue vraiment : le vrai résultat est rangé, entier ; et une
    chaîne assemblée ne se range jamais vide. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    c = b.copie()
    f = quatre_si(c)
    un = b.lancer(c)[0]
    os.remove(f)
    deux = b.lancer(c)[0]
    trois = b.lancer(c, "--rejeu-voulu=le code 4 était une panne")[0]
    i = b.index()
    try:
        b.K.ranger(b.clone, chaine(b.L, c), vide=True)
        force = "rangé"
    except b.K.V.Impossible:
        force = "refusé"
    vus = [(l["versions"], l["resultat"][:8]) for l in i]
    return (un, deux, trois, force) == (1, 1, 0, "refusé") and vus == [("0", "aucune o"), ("7", "VERSIONS")], \
        "codes %s, lignes %s, vide de force : %s" % ((un, deux, trois), vus, force)


def n30_deux_fois_vide(b):
    """N30 — « aucune opération », code changé, « aucune opération » : deux lignes ; la raison d'un rejeu ne passe pas au
    jeu d'un autre code. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    c = b.copie()
    quatre_si(c)
    jouer = os.path.join(c, "programmes/JOUER_LES_VERSIONS.py")
    b.lancer(c)
    changer(jouer, "/ 1000, 2)", "/ 1000, 3)")
    b.lancer(c)
    deux = len(b.index())
    b.lancer(c, "--rejeu-voulu=encore")
    changer(jouer, "/ 1000, 3)", "/ 1000, 4)")
    b.lancer(c)
    raisons = [l["raison_du_rejeu"] for l in b.index()]
    # la même seconde par construction, quelle que soit la vitesse de la machine : l'horloge du carnet est arrêtée (30-12-2026,
    # passage 52657582397 : deux secondes différentes, et le sabotage S30c ne mordait plus) ; deux lignes quand même
    vraie = b.K.datetime
    b.K.datetime = type("Arretee", (vraie,), {"now": classmethod(lambda _c, tz=None: vraie(2026, 12, 23, 11, 0, 1, tzinfo=tz))})
    try:
        vides = [ranger(b, "vide%d" % n, "2026-12-23 11h00:01", vide=True, raison="r%d" % n, change=None, assemble=False)
                 for n in (1, 2)]
    finally:
        b.K.datetime = vraie
    lignes = len(b.index())
    return deux == 2 and raisons == ["", "", "encore", ""] and vides == ["rangé"] * 2 and lignes == 6, \
        "%d lignes, puis raisons %s, puis %s" % (deux, raisons, vides)


def n27_disparu(b):
    """N27 — carnet supprimé, ou remplacé par un autre : un clone NEUF le voit (défaut au contrôle, rien n'est joué, rien
    n'est rangé) ; réglage absent : impossible, jamais vert ; le premier import passe avant le réglage, et plus après.
    [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    c = b.copie()
    ch = vraie_chaine(b, os.path.join(b.d, "vraie"))
    registre = os.path.join(b.clone, *b.L.REGISTRE_DES_STRATEGIES.split("/"))
    with open(registre, "a", encoding="utf-8") as fh:
        fh.write("FORCE-REL-252,4,2,10,CAC40,LABO,fiche des vraies lignes,,\n")
    cle = "premier_commit_du_carnet"
    sain = b.outil("--controler", depot=neuf(b, "un"))[0]
    trop_tard = b.outil("--importer", ch, "--premier-import")[0]
    muet = neuf(b, "muet")
    reglage(muet, lambda l: not l.startswith(cle))
    sans = (b.outil("--controler", depot=muet)[0], b.outil("--importer", ch, depot=muet)[0])
    git(b.distant, "branch", "-D", BRANCHE)
    d = neuf(b, "deux")
    disparu = b.outil("--controler", depot=d)
    joue = (b.lancer(c, "--carnet=" + d)[0], tranches_jouees(b.L, c), b.outil("--importer", ch, depot=d)[0])
    premier = b.outil("--importer", ch, "--premier-import", depot=muet)[0]      # il recrée la branche : c'en est une autre
    remplace = b.outil("--controler", depot=neuf(b, "trois"))
    ok = (sain, trop_tard, sans, disparu[0], joue, premier, remplace[0]) == (0, 2, (2, 2), 1, (2, 0, 2), 0, 1) and \
        "DISPARU" in disparu[1] and "REMPLACÉE" in remplace[1]
    return ok, "sain %d, option après réglage %d, sans réglage %s, disparu %d, lanceur et import %s, premier import %d, " \
        "remplacé %d" % (sain, trop_tard, sans, disparu[0], joue, premier, remplace[0])


def n28_delais(b):
    """N28 — un dépôt qui ne répond plus est coupé au délai, processus fils compris ; une poussée coupée après avoir réussi
    n'ajoute pas deux lignes. [rend: 2] ①–⑪ : cas ; délai ramené à 2 s ; rend la main. [sort: non]"""
    b.K.DELAI_DU_RESEAU = 2
    b.outil("--index")
    f = os.path.join(b.distant, "hooks", "post-receive")
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w") as fh:
        fh.write("#!/bin/sh\nsleep 25\n")
    os.chmod(f, 0o755)
    t = time.monotonic()
    pousse = ranger(b, "un", "2026-12-23 11h00:01")
    duree = time.monotonic() - t
    lent = os.path.join(b.d, "lent.sh")
    with open(lent, "w") as fh:
        fh.write("#!/bin/sh\nsleep 25\n")
    os.chmod(lent, 0o755)
    git(b.clone, "config", "remote.origin.uploadpack", lent)
    t = time.monotonic()
    try:
        b.K.controler(b.clone)
        muet = "a répondu"
    except b.K.CarnetAbime:
        muet = "dit abîmé"
    except b.K.V.Impossible as e:
        muet = "délai" if "délai" in str(e) else str(e)
    duree2 = time.monotonic() - t
    return pousse == "rangé" and len(b.index()) == 1 and muet == "délai" and max(duree, duree2) < 15, \
        "poussée %s en %.0f s, %d ligne ; lecture : %s en %.0f s" % (pousse, duree, len(b.index()), muet, duree2)


def n31_abandon(b):
    """N31 — un abandon déclaré : plus « à vérifier », ignoré des recherches, contrôle vert ; refusé sans raison, ou sur la
    pointe d'un résultat rangé. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    c = b.copie()
    d = os.path.join(b.d, "jeux")
    git(b.d, "init", "-q", "-b", "main", d)
    os.makedirs(os.path.join(d, "donnees", "combinatoires"))
    b.L.a_jouer(d, 2)
    git(d, "add", "-A")
    git(d, "commit", "-q", "-m", "jeu")
    pointe = git(d, "rev-parse", "HEAD").decode().strip()
    git(d, "push", "-q", b.distant, "HEAD:refs/heads/travail-jouer-X-E01-tranches")
    git(b.clone, "fetch", "-q", "origin", "travail-jouer-X-E01-tranches")
    avant = b.outil("--controler")
    sans_raison = b.outil("--abandonner", pointe)[0]
    fait = b.outil("--abandonner", pointe, "--mention=remplacé par la série du lendemain")
    encore = b.outil("--abandonner", pointe, "--mention=remplacé par la série du lendemain")
    apres = b.outil("--controler")
    joue = b.lancer(c)[0]
    l = b.index()[0]
    ligne = dict(l, detail=[], **{k: "a" * 16 for k in b.K.EMPREINTES_DU_MEME_CALCUL})
    b.K.lire_l_index = lambda depot: [dict(ligne, resultat="ABANDONNÉ")]
    ignore = b.K.chercher(b.clone, ligne) == ([], [])
    b.K.index_au_commit = lambda depot, commit: [dict(ligne, resultat="VERSIONS JOUÉES")]
    try:
        b.K.abandonner(b.clone, pointe, "à tort")
        a_tort = "accepté"
    except b.K.V.Impossible:
        a_tort = "refusé"
    ok = "1 lancement(s) à vérifier" in avant[1] and sans_raison == 2 and fait[0] == 0 and "DÉJÀ" in encore[1] and \
        apres[0] == 0 and "0 lancement(s) à vérifier" in apres[1] and joue == 0 and ignore and a_tort == "refusé" and \
        (l["resultat"], l["strategie"], l["pointe_des_tranches"]) == ("ABANDONNÉ", b.L.SID, pointe) and pointe in l["mention"]
    return ok, "sans raison %d, fait %d, contrôle %d, ignoré %s, sur un résultat : %s" % (
        sans_raison, fait[0], apres[0], ignore, a_tort)


def n24_finie_sans_reseau(b):
    """N24 — une chaîne déjà rangée se relance (pour l'examen final) même si le dépôt ne répond plus. [rend: 2] ①–⑪ : cas ;
    rend la main. [sort: non]"""
    c = b.copie()
    un = b.lancer(c)[0]
    git(b.clone, "remote", "set-url", "origin", "https://epreuve.invalid/autre")
    deux = b.lancer(c)[0]
    return (un, deux, b.L.etat(c)["statut"]) == (0, 0, "TERMINÉ"), "codes %d puis %d, %s" % (un, deux, b.L.etat(c)["statut"])


def n25_regle_du_tri(b):
    """N25 — seule la règle du tri change : les tranches ne se rejouent pas, et le refus le dit. [rend: 2] ①–⑪ : cas ; rend
    la main. [sort: non]"""
    b.lancer(b.copie())
    pareil = b.lancer(b.copie())
    c = b.copie()
    changer(os.path.join(c, "programmes/TRIER_LES_VARIANTES.py"), "[:2]", "[:1]")
    change = b.lancer(c)
    ok = pareil[0] == change[0] == 1 and "n'a pas changé depuis" in pareil[1] and "A CHANGÉ" in change[1] and \
        "A CHANGÉ" not in pareil[1]
    return ok, "codes %d et %d" % (pareil[0], change[0])


def n26_programme_absent(b):
    """N26 — un programme dont le carnet a besoin manque : code 2 et une phrase, avant le jeu comme au rangement, jamais une trace
    brute. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    prog = os.path.join(b.d, "incomplet", "programmes")
    os.makedirs(prog)
    for f in os.listdir(b.prog):
        if f.endswith(".py") and f != "COPIER_POUR_LES_BOUCLES.py":
            shutil.copyfile(os.path.join(b.prog, f), os.path.join(prog, f))
    shutil.copyfile(os.path.join(b.source, "emp.py"), os.path.join(b.d, "incomplet", "emp.py"))
    c = b.copie()
    avant = b.L.lancer(os.path.join(prog, LANCEUR), c, "--tranches=2", "--carnet=" + b.clone)
    joues = tranches_jouees(b.L, c)
    for etape in (("jouer", "0", "2"), ("jouer", "1", "2"), ("assembler",), ("trier",)):
        b.L.ench(os.path.join(b.prog, LANCEUR), c, *etape)
    apres = b.L.lancer(os.path.join(prog, LANCEUR), c, "--tranches=2", "--carnet=" + b.clone)
    ok = (avant[0], joues, apres[0]) == (2, 0, 2) and all("programme absent" in x[1] and "Traceback" not in x[1]
                                                          for x in (avant, apres))
    return ok, "codes %d puis %d" % (avant[0], apres[0])


def n32_temoin(b):
    """N32 — un témoin (A-1656) : rangé une fois, marqué, zéro version, ni défaut ni fiche réclamée, jamais pris pour un
    résultat joué ; un fichier sans la marque est refusé. [rend: 2] ①–⑪ : cas ; chiffres inventés ; rend la main. [sort: non]"""
    b.copie()
    f = os.path.join(b.d, "temoin.csv")
    champs = b.K.C.TEMOIN_COMME_LE_LIVRE
    def poser(nature):
        """Écrit le fichier témoin. [rend: rien] ①–⑪ : outil du cas ; écrit. [sort: non]"""
        with open(f, "w", encoding="utf-8") as fh:
            fh.write(",".join(champs) + "\n" + ",".join({"nature": nature, "strategie": b.L.SID}.get(c, "7") for c in champs) + "\n")
    poser("RETENU")
    faux = b.outil("--temoin", f)[0]
    poser('"%s"' % b.K.C.CARNET_TEMOIN)
    fait, encore, controle = b.outil("--temoin", f, "--mention=essai"), b.outil("--temoin", f), b.outil("--controler")
    lignes = b.index()
    l = lignes[0] if lignes else {}
    garde = l and b.fichier("%s/TEMOIN_%s.csv" % (l["id_lancement"], b.L.SID)) == open(f, "rb").read()
    memes = b.K.chercher(b.clone, dict(l, detail=[])) if l else None
    ok = faux == 2 and fait[0] == 0 and "RANGÉ" in fait[1] and "DÉJÀ" in encore[1] and len(lignes) == 1 and garde and \
        controle[0] == 0 and "0 défaut(s), 0 lancement(s) à vérifier" in controle[1] and memes == ([], []) and \
        (l["resultat"], l["versions"], l["retenues_par_le_tri"], l["essai"]) == ("TÉMOIN, JAMAIS RETENU", "0", "0", "TEMOIN") and \
        l["mention"].startswith("TÉMOIN, JAMAIS RETENU") and "TEMOIN_%s.csv" % b.L.SID in b.outil("--index")[1]
    return ok, "sans marque %d, fait %s, contrôle %s" % (faux, fait, controle[1][-120:])


def n33_racine_d_epreuve(b):
    """N33 — une chaîne d'une racine déclarée jetable n'entre pas au carnet, ni ses résultats ni sa fiche (A-1696) ; la même chaîne,
    sans la marque, y entre. [rend: 2] ①–⑪ : cas ; la marque est posée par son programme ; rend la main. [sort: non]"""
    b.copie()
    racine = os.path.join(b.d, "monde_d_epreuve")
    ch = vraie_chaine(b, racine)
    import BANC_DES_STRATEGIES_SIMULEES as BANC
    marque = BANC.declarer_une_racine_jetable(racine)
    importee, fiche = b.outil("--importer", ch), b.outil("--ajouter-la-fiche", ch)
    vide = len(b.index())
    os.remove(marque)
    sans = b.outil("--importer", ch)
    dit = [("racine d'épreuve" in o) for o in (importee[1], fiche[1], sans[1])]
    ok = (importee[0], fiche[0], sans[0]) == (2, 2, 0) and dit == [True, True, False] and vide == 0 and len(b.index()) == 1
    return ok, "codes %s, dit %s, au distant %d puis %d" % ((importee[0], fiche[0], sans[0]), dit, vide, len(b.index()))


CAS = [n1_ranger, n2_refuser, n3_rejeu, n4_reprise, n5_ecriture_impossible, n6_injoignable, n7_code_ou_donnees,
       n8_code_change_en_route, n9_deux_ecrivains, n10_controler, n11_vraie_ligne, n12_vrai_code, n13_noms, n14_jamais_forcer,
       n15_meme_identifiant, n16_relire_apres_la_poussee, n17_inconnu, n18_commencee_avant, n19_ecart_avec_le_releve,
       n20_fichiers_ouverts, n21_controles, n22_jeton, n23_aucune_operation, n24_finie_sans_reseau, n25_regle_du_tri,
       n26_programme_absent, n27_disparu, n28_delais, n29_vide_puis_joue, n30_deux_fois_vide, n31_abandon, n32_temoin,
       n33_racine_d_epreuve]

# (nom, ce qui est retiré, programme, texte, texte saboté, le cas qui DOIT tomber)
SABOTAGES = [
    ("S33a", "les résultats d'une racine d'épreuve s'importent", CARNET,
     "            refuser_une_racine_d_epreuve(ch)\n            empreintes, motif", "            empreintes, motif", n33_racine_d_epreuve),
    ("S33b", "la fiche d'une racine d'épreuve s'ajoute", CARNET,
     "            refuser_une_racine_d_epreuve(ch)\n            t = V.temoins(ch)", "            t = V.temoins(ch)", n33_racine_d_epreuve),
    ("S32a", "le contrôle réclame la fiche d'un témoin", CARNET, '[l for l in index if l["resultat"] != C.CARNET_TEMOIN]',
     "list(index)", n32_temoin),
    ("S32b", "un fichier sans la marque est rangé", CARNET, ' or {l["nature"] for l in table} != {C.CARNET_TEMOIN} or len(', " or len(", n32_temoin),
    ("S1", "le lanceur ne range plus", LANCEUR, "    code = ranger_au_carnet(ch, etat, carnet)\n", "    code = None\n", n1_ranger),
    ("S2", "le lanceur ne consulte plus", LANCEUR,
     "                code = consulter_le_carnet(racine, sid, ch, etat, carnet, rejeu)\n", "                code = None\n",
     n2_refuser),
    ("S3", "un rejeu efface l'ancien résultat", CARNET,
     'if l.partition("\\t")[2] != C.INDEX_DU_CARNET]', 'if False]', n3_rejeu),
    ("S4", "la raison du rejeu n'est pas gardée pour la reprise", LANCEUR,
     '        note["raison_du_rejeu"] = raison\n', "        pass\n", n4_reprise),
    ("S5", "l'échec du rangement est ignoré", LANCEUR,
     '        print("ÉCHEC — " + m)\n        return 2\n    note.update(',
     '        print("ÉCHEC — " + m)\n        return None\n    note.update(', n5_ecriture_impossible),
    ("S6", "le dépôt commun n'est plus vérifié", CARNET, "    if not commun:\n", "    if False:\n", n6_injoignable),
    ("S6b", "une branche supprimée passe pour un carnet vide", CARNET, "        if premier_import:\n            return",
     "        if True:\n            return", n27_disparu),
    ("S7", "les données ne comptent plus (le cas d'A-1624)", CARNET,
     '"empreinte_du_code", "empreinte_des_donnees")', '"empreinte_du_code")', n7_code_ou_donnees),
    ("S7b", "le code ne compte plus", CARNET,
     '"empreinte_du_code", "empreinte_des_donnees")', '"empreinte_des_donnees")', n7_code_ou_donnees),
    ("S8", "un code changé en route est accepté", LANCEUR,
     "            elif any(avant[k] != vues[k] for k in CARNET.EMPREINTES_DU_MEME_CALCUL):", "            elif False:",
     n8_code_change_en_route),
    ("S9", "une poussée refusée n'est pas retentée", CARNET,
     '    for tentative in range(int(reglage["valeur"])):', "    for tentative in range(1):", n9_deux_ecrivains),
    ("S10", "le contrôle ne cherche plus les résultats absents", CARNET,
     '        if "2-assembler" in t and t["2-assembler"][1] not in connus:', "        if False:", n10_controler),
    ("S10b", "le contrôle ne lit plus l'histoire des fichiers", CARNET,
     '                    for f in sorted(set(touches) - {"", C.INDEX_DU_CARNET})]', "                    for f in []]",
     n10_controler),
    ("S10c", "le contrôle ne voit plus une ligne retirée de l'index", CARNET, "        if retirees:\n", "        if False:\n",
     n10_controler),
    ("S11", "un fichier changé après son témoin est rangé", CARNET,
     '        if hashlib.sha256(octets).hexdigest() != t[etape]["sha256"]:', "        if False:", n11_vraie_ligne),
    ("S11b", "deux empreintes de cours dans un même fichier sont acceptées", CARNET, "        if len(lues) > 1 or (lues",
     "        if (lues", n11_vraie_ligne),
    ("S11c", "une version sans résultat est acceptée", CARNET,
     '    if not vide and [l["id_version"] for l in resultats] != [l["id_version"] for l in combinatoire]:', "    if False:",
     n11_vraie_ligne),
    ("S12", "les variables de compréhension comptent comme des noms du contrat", CARNET,
     "        if isinstance(n, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp, ast.Lambda)):\n            continue\n",
     "", n12_vrai_code),
    ("S12c", "le bloc de la ligne de commande compte comme des noms du contrat", CARNET,
     '    if isinstance(instruction, ast.If) and any(', "    if False and any(", n12_vrai_code),
    ("S12e", "les avis des banques comptent pour toutes les fiches", CARNET, "if fiche is None or J.demande_les_avis(fiche) else",
     "if True else", n12_vrai_code),
    ("S12f", "les avis des banques ne comptent pour aucune", CARNET, "if fiche is None or J.demande_les_avis(fiche) else",
     "if False else", n12_vrai_code),
    ("S12b", "l'enchaîneur est suivi", CARNET, "                    - non_suivis)", "                    - set())", n12_vrai_code),
    ("S12d", "un nom cherché par son début échappe (le référentiel)", CARNET, "            if DEBUT_DE_NOM.fullmatch(n.value):",
     "            if False:", n12_vrai_code),
    ("S13", "les noms comptent comme des réglages", CARNET,
     'NOMS_DE_LA_COMBINATOIRE = ("id_version", "strategie", "essai")', "NOMS_DE_LA_COMBINATOIRE = ()", n13_noms),
    ("S14", "la poussée est forcée", CARNET, '["push", "--quiet", distant', '["push", "--force", "--quiet", distant',
     n14_jamais_forcer),
    ("S15", "un même identifiant écrase l'ancien contenu en silence", CARNET,
     '        if deja and (deja[0]["empreinte_des_resultats"]', '        if False and (deja[0]["empreinte_des_resultats"]',
     n15_meme_identifiant),
    ("S16", "la poussée n'est plus relue", CARNET, "            sommet(depot, premier_import)\n            return ligne, True",
     "            return ligne, True", n16_relire_apres_la_poussee),
    ("S17", "INCONNU égal à INCONNU", CARNET, "if INCONNU not in (l[k], empreintes[k]) and l[k]", "if l[k]", n17_inconnu),
    ("S18", "une chaîne commencée avant le carnet n'est plus reconnue", LANCEUR, "            if avant is None:\n",
     "            if False:\n", n18_commencee_avant),
    ("S19", "la combinatoire n'est plus confrontée au relevé", CARNET,
     '    if connues["empreinte_des_reglages"] not in (INCONNU, reglages):', "    if False:", n19_ecart_avec_le_releve),
    ("S19b", "les cours et la fiche ne sont plus confrontés au relevé", CARNET,
     "(lues and connues[col] not in (INCONNU, *lues)):", "False:", n19_ecart_avec_le_releve),
    ("S20", "le référentiel retiré de l'empreinte", CARNET, '            if f not in C.CARNET_LU_AUTREMENT:\n',
     '            if "REFERENTIEL" in f:\n                continue\n            if f not in C.CARNET_LU_AUTREMENT:\n',
     n20_fichiers_ouverts),
    ("S20b", "un registre lu par le jeu est dit jamais ouvert", CARNET, "            elif C.CARNET_LU_AUTREMENT[f][0]:",
     '            elif C.CARNET_LU_AUTREMENT[f][0] and "REGISTRE_REGLES" not in f:', n20_fichiers_ouverts),
    ("S21", "un index hors contrat est lu", CARNET, "    if lecteur.fieldnames != list(champs) or any(",
     "    if False and any(", n21_controles),
    ("S21b", "une histoire coupée est contrôlée", CARNET, "    if os.path.exists(coupures):", "    if False:",
     n21_controles),
    ("S21d", "un clone coupé ailleurs est refusé", CARNET,
     '            if set(fh.read().split()) & set(git(depot, "rev-list", haut).decode().split()):', "            if True:",
     n21_controles),
    ("S21c", "une fiche absente du registre passe", CARNET, '        if l["strategie"] not in fiches:', "        if False:",
     n21_controles),
    ("S22", "l'adresse du dépôt est montrée telle quelle", REGISTRE_DES_ESSAIS, '        lu = re.sub(r"//[^/@]*@", "//", lu)',
     "        pass", n22_jeton),
    ("S22b", "les messages ne sont plus masqués", CARNET, "    return ENVOYER_LES_EPREUVES_SUR_GITHUB.masquer(texte)",
     "    return texte", n22_jeton),
    ("S23", "une fiche sans opération n'est pas rangée", LANCEUR,
     '                if etat["etapes"][-1]["code"] == C.CODE_RESULTAT_AUCUNE_OPERATION:', "                if False:",
     n23_aucune_operation),
    ("S24", "une chaîne finie redemande le réseau", LANCEUR, '    if not vide and note.get("range") == a_ranger:',
     "    if False:", n24_finie_sans_reseau),
    ("S25", "le refus tait que la règle du tri a changé", LANCEUR,
     'if l["empreinte_de_la_regle_du_tri"] == vues["empreinte_de_la_regle_du_tri"] else', "if True else", n25_regle_du_tri),
    ("S27", "un carnet remplacé passe", CARNET, "    if ancre and REGISTRE.lancer_git(", "    if False and REGISTRE.lancer_git(",
     n27_disparu),
    ("S27b", "le réglage absent, ou l'option après le réglage, passe", CARNET, "    if bool(ancre) == bool(premier_import):",
     "    if False:", n27_disparu),
    ("S28", "la poussée n'a plus de délai", CARNET, "                                            delai=DELAI_DU_RESEAU)",
     "                                            delai=None)", n28_delais),
    ("S28b", "git seul est tué au délai, pas ses fils", REGISTRE_DES_ESSAIS, "            os.killpg(p.pid, signal.SIGKILL)",
     "            p.kill()", n28_delais),
    ("S29", "le vrai résultat d'une chaîne reprise est rangé vide", LANCEUR,
     "    code = ranger_au_carnet(ch, etat, carnet)\n", "    code = ranger_au_carnet(ch, etat, carnet, vide=True)\n",
     n29_vide_puis_joue),
    ("S29b", "une chaîne assemblée peut se ranger vide", CARNET, '    if vide and "2-assembler" in t:', "    if False:",
     n29_vide_puis_joue),
    ("S30", "un second résultat vide passe pour déjà rangé", LANCEUR, '    if not vide and note.get("range") == a_ranger:',
     '    if note.get("range") == a_ranger:', n30_deux_fois_vide),
    ("S30c", "deux résultats vides de la même seconde se confondent", CARNET, "raison])[:8]", '"figé"])[:0]',
     n30_deux_fois_vide),
    ("S30b", "la raison d'un rejeu passe au jeu suivant", LANCEUR, '        note.pop("raison_du_rejeu", None)', "        pass",
     n30_deux_fois_vide),
    ("S31", "un abandon compte comme un résultat proche", CARNET,
     '        if l["resultat"] == C.CARNET_ABANDONNE:\n            continue\n', "", n31_abandon),
    ("S31b", "la pointe d'un résultat rangé peut être dite abandonnée", CARNET,
     '    if any(l["pointe_des_tranches"] == pointe and', "    if any(False and", n31_abandon),
    ("S26", "un programme absent avant le jeu sort en trace brute", LANCEUR,
     '    except ImportError as e:\n        m = "CARNET', '    except ZeroDivisionError as e:\n        m = "CARNET',
     n26_programme_absent),
    ("S26b", "un programme absent au rangement sort en trace brute", LANCEUR,
     '    except ImportError as e:\n        m = "RÉSULTATS', '    except ZeroDivisionError as e:\n        m = "RÉSULTATS',
     n26_programme_absent),
]


def jouer(L, source, prog_dir, cas, dossier):
    """Joue un cas sur les programmes de `prog_dir` ; rend (vrai/faux, détail). [rend: 2]

    ①–⑪ : ① un banc neuf par cas · ② `main` · ③ `L`, `source`, `prog_dir`, `cas`, `dossier` absent · ④ — · ⑤ DEUX
    valeurs · ⑥ une exception est un cas tombé, avec son texte · ⑦ — · ⑧ — · ⑨ — · ⑩ écrit sous `dossier`, puis l'efface ·
    ⑪ rend la main. [sort: non]"""
    b = Banc(L, prog_dir, dossier)
    b.source = source
    try:
        return cas(b)
    except Exception as e:   # noqa: BLE001
        return False, "%s: %s" % (type(e).__name__, str(e)[:200])
    finally:
        shutil.rmtree(dossier, ignore_errors=True)


def main(argv):
    """Rend le code de sortie. [rend: 1] ①–⑪ : voir l'en-tête ; rend la main. [sort: non]"""
    pos = [a for a in argv[1:] if not a.startswith("--")]
    seuls = [a[len("--seulement="):].split(",") for a in argv[1:] if a.startswith("--seulement=")]
    if len(pos) != 1 or len(seuls) > 1 or any(a.startswith("--") and a not in ("--sans-sabotages", "--sans-jeu") and
                                             not a.startswith("--seulement=") for a in argv[1:]):
        print("usage : %s <source> [--sans-sabotages] [--seulement=S1,S2] [--sans-jeu]" % argv[0])
        return 2
    source = os.path.abspath(pos[0])
    prog_dir = os.path.join(source, "programmes")
    manque = [f for f in (os.path.join(prog_dir, CARNET), os.path.join(prog_dir, LANCEUR), EPREUVE_DU_LANCEUR,
                          VRAIES % "RESULTATS", VRAIES % "COMBINATOIRE") if not os.path.isfile(f)]
    if manque or shutil.which("git") is None:
        print("❌ IMPOSSIBLE — absent : %s" % (manque or "git"))
        return 2
    L = charger(EPREUVE_DU_LANCEUR, "epreuve_du_lanceur")
    L.SOURCE_DES_PROGRAMMES = prog_dir
    sys.path.insert(0, prog_dir)
    travail = tempfile.mkdtemp(prefix="carnet_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    rouge = False
    try:
        for cas in CAS:
            if cas is n20_fichiers_ouverts and "--sans-jeu" in argv:
                print("⚠️ N20 NON JOUÉ (--sans-jeu)")
                continue
            ok, detail = jouer(L, source, prog_dir, cas, os.path.join(travail, cas.__name__))
            print("%s %s : %s" % ("✅" if ok else "❌", " ".join(cas.__doc__.split("[rend")[0].split()), detail),
                  flush=True)
            rouge |= not ok
        if "--sans-sabotages" in argv:
            return 1 if rouge else 0
        os.symlink(os.path.join(source, "emp.py"), os.path.join(travail, "emp.py"))
        for nom, quoi, cible, avant, apres, cas in SABOTAGES:
            if (seuls and nom not in seuls[0]) or (cas is n20_fichiers_ouverts and "--sans-jeu" in argv):
                continue
            texte = open(os.path.join(prog_dir, cible), encoding="utf-8").read()
            if texte.count(avant) != 1:
                print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois dans %s" % (nom, texte.count(avant), cible))
                return 2
            sab = os.path.join(travail, "prog_" + nom)
            os.makedirs(sab)
            for f in os.listdir(prog_dir):
                if f.endswith(".py") and f != cible:
                    os.symlink(os.path.join(prog_dir, f), os.path.join(sab, f))
            with open(os.path.join(sab, cible), "w", encoding="utf-8") as fh:
                fh.write(texte.replace(avant, apres))
            ast.parse(texte.replace(avant, apres))
            ok, detail = jouer(L, source, sab, cas, os.path.join(travail, nom))
            print("%s %s %s (%s) → %s" % ("❌" if ok else "✅", nom, quoi, cible, "AUCUN CAS NE TOMBE" if ok else
                                          "%s tombe : %s" % (cas.__name__, detail)), flush=True)
            rouge |= ok
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
