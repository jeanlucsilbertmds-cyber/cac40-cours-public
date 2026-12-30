#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_PROUVEUR_DES_LIGNES — le prouveur des lignes BRANCHÉES et le reçu que lit la porte. Écrit le Jeu
03-12-2026 (Paris), lot M1FUS12. Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Le superviseur R-759 de fusion11 a ouvert la porte du juge en passant des lignes de la grille R-505 v2
à BRANCHÉ puis en recopiant l'empreinte que la faute affichait (A1, A1bis, A2), et en changeant la fonction et l'épreuve
d'une ligne sans changer son état (A3). Réparation (exigence 1, A-1160) : une ligne BRANCHÉE ne compte que si
programmes/PROUVER_LES_LIGNES_BRANCHEES.py l'a PROUVÉE (sabotage nommé qui mord sur le cas seul) et que son reçu est
encore lié à l'état exact de la grille et du code. Cette épreuve rejoue les quatre attaques : toutes doivent laisser la
porte fermée.
DEPUIS A-1230 (décision de Jean-Luc du 03-12-2026 à 19h48 : « on arrête de perfectionner le prouveur des lignes ; la
preuve qu'une règle est branchée reste la relecture de Cowork […] Le prouveur reste une alarme : il refuse une ligne
qu'il prouve mal construite, mais ne suffit jamais seul à l'ouvrir ») : la porte REFUSE les lignes que le reçu dit
REFUSÉES, et AFFICHE pour Cowork (liste `a_relire` de `motifs_du_recu`) celles qui sont NON_ÉPROUVÉES, absentes du reçu
ou changées depuis. Les attaques A2 et A4 ouvrent la porte : ce sont des LIMITES affichées, que la relecture de Cowork
arrête. Le seuil de carrefour du lot M1FUS13 est retiré.

① RÔLE — Cas P0 à P15 (A-1230 : P0 à P10 recalés, P15 la porte ne refuse que les REFUSÉES) ; avec --saboter, chaque sabotage du prouveur ou de la porte doit faire rougir un de ses cas visés.
② CONTEXTE D'APPEL — `python3 -B tests/EPREUVES_DU_PROUVEUR_DES_LIGNES_Jeu_03-12-2026.py <racine> [--saboter |
  --saboter=NOM]` (un seul sabotage : la limite locale de 2 minutes) ;
  interne : `--cas <dossier des programmes> <racine>`.
③ ENTRÉE — la racine d'un dépôt (rien n'y est écrit : les dépôts éprouvés sont FICTIFS, sous un dossier temporaire ; P9
  lance le prouveur sur la racine avec un reçu écrit hors d'elle).
④ CONDITIONS D'ENTRÉE — la grille, les copies datées de la loi et du BACKLOG (CONTRATS.LOI_R505_V2_EN_ATTENTE_D_I1…)
  sous la racine.
⑤ SORTIE — Code 0 : tous les cas verts (et, avec --saboter, tous les sabotages mordent) ; 1 : un rouge ou un sabotage
  muet ; 2 : l'épreuve n'a pas pu tourner (cible de sabotage introuvable, racine fausse).
⑥ TRAITEMENT — Un dépôt FICTIF : programmes/FICTIF.py (`appliquer`, `autre`, et K = 15 fonctions f0…f14),
  tests/EPR.py qui parle le protocole d'un cas (CAS1 appelle appliquer ; CASFk appelle fk ; CAS_DEUX appelle appliquer
  puis autre ; CAS_VIDE n'appelle rien ; CAS_ROUGE est rouge sans sabotage ; CAS_SOURCE lit le TEXTE de FICTIF.py et
  rougit avant d'appeler f0 ; CAS_SALIT écrit dans donnees/lie.csv de la racine qu'on lui donne, puis appelle f0) ; la
  vraie grille, la ligne de rang i non PLUS_TARD passée BRANCHÉ sur FICTIF:f(i mod K) / EPR.py:CASF(i mod K), empreinte
  recalée (lot M1FUS13 : répartie, sinon toutes les lignes nommeraient une même fonction, un CARREFOUR). Puis :
  P0 référence : sans reçu la porte ne refuse rien et affiche chaque ligne ; prouveur lancé → toutes PROUVÉES → porte
  vide, rien à relire.
  P1 attaque A1 : une ligne passe sur EPR.py:CAS_VIDE, empreinte recopiée : aucune FAUTE du contrôle ; avant le
  prouveur la ligne est AFFICHÉE (changée depuis le reçu) ; prouveur relancé : la ligne est REFUSÉE, la porte refuse.
  P2 attaque A1bis : fichier neuf ATTAQUE.py, cas_vide + cas_voisin (le voisin appelle la fonction), protocole parlé :
  REFUSÉE, la porte refuse ; même fichier sans protocole : NON_ÉPROUVÉE, la porte ne refuse pas, elle affiche.
  P3 attaque A2 : grille où les lignes de la porte sont DÉCIDÉ_NON_BRANCHÉ, prouvée ; puis toutes passées BRANCHÉ
  (FICTIF:appliquer / EPR.py:CAS1), empreinte recopiée : aucune faute du contrôle, aucune ligne non branchée ; chaque
  ligne passée est AFFICHÉE (absente du reçu). LIMITE MESURÉE, affichée sans rougir : prouveur relancé, elles passent
  PROUVÉES et la porte s'ouvre (⑨ (1) du prouveur ; ce qui retient : la relecture de Cowork, A-1230).
  P4 attaque A3 : fonction et épreuve d'une ligne BRANCHÉE changées (FICTIF:autre / EPR.py:CAS2), état inchangé : le
  contrôle rougit sans recopie (N7) ; après recopie, la ligne est affichée (changée depuis le reçu).
  P5 (lien ligne par ligne) libellé et constat d'une ligne retouchés : rien à relire ; la fonction de cette ligne
  changée (empreinte recalée) : elle SEULE est affichée ; sa phrase de la loi, puis ses seuils changés (N14) : elle
  seule est affichée.
  P6 la fonction changée (corps), puis le fichier d'épreuve changé : la ligne est affichée chaque fois, rétablies : rien.
  P7 le reçu retouché à la main (verdict d'une ligne REFUSÉE passé PROUVÉE) : sceau faux, la porte refuse.
  P8 « pour cette raison » : CAS_ROUGE (rouge sans sabotage) et CAS_SOURCE (rouge sous sabotage sans atteindre la
  fonction) sont REFUSÉS ; la neutralisation garde la docstring, vise la méthode d'une classe, refuse un def sur une ligne.
  P9 VRAIES LIGNES (R-732) : sur la racine, P-CAS-1 (L12) PROUVÉE ; E3-QUAND-JOUER PROUVÉE (ses épreuves sont réparées
  depuis A-1343, 05-12-2026 ; avant : REFUSÉE) ; la même ligne sur un vrai cas étranger (L12) REFUSÉE, et la porte la
  refuse ; AFF-4 (L1) PROUVÉE, wilson_bas parmi les fonctions qui mordent seules. LIMITE
  affichée : l'attaque A4 du superviseur de fusion12 (VERDICT-2 passée BRANCHÉ sur L0, grille copiée hors du dépôt).
  P10 une fonction à la fois : la cible nomme appliquer et autre, CAS_DEUX appelle les deux : PROUVÉE, les deux
  mordent seules (chacune neutralisée SEULE).
  P11 le dépôt sali par un jeu (CAS_SALIT écrit dans un fichier LIÉ) : DepotSaliParLePassage, aucun reçu — dépôt sans git
  (inventaire) et avec git (`git init`, git status).
  P13 verrou ① : éteint dans le contrat ; allumé (paramètre `verrous` de la porte), un reçu local est refusé ; un reçu
  fabriqué avec GITHUB_RUN_ID et POINTE_JOUEE, sortie rapatriée simulée qui porte son sceau : admis ; sortie sans le
  sceau : refusé.
  P14 verrou ② : sans fichier des relectures, chaque ligne refusée ; Cowork à l'empreinte du reçu : ouvert ; relecteur
  autre que Cowork : refusé ; un SENS_REFUSÉ : cette ligne seule ; verrou éteint : rien.
  P15 (A-1230) la PROPRIÉTÉ de la porte, sur un reçu où une ligne est REFUSÉE, une NON_ÉPROUVÉE, une retirée (absente) :
  la porte refuse exactement la REFUSÉE ; elle affiche exactement la NON_ÉPROUVÉE et l'absente. Le reçu de la REFUSÉE
  rendu périmé (ligne changée) : toujours refusée. Fichier du reçu absent : rien de refusé, tout affiché.
⑦ UNITÉ — —. ⑧ POURQUOI — R-731 (épreuves avec sabotages), R-732 (une vraie ligne), R-734.
⑨ CE QUI CLOCHE — Le changement du prouveur lui-même après le reçu n'est pas éprouvé ici (il faudrait réécrire le
  prouveur placé à côté du contrôleur) ; il l'est par construction : la porte compare les octets.
⑩ EFFET — Dossiers temporaires, effacés ; processus.
⑪ TERMINAISON — Chaque processus est borné (600 s) ; rend la main.
"""
import csv
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.abspath(__file__)

EPR = '''import sys, os
sys.path.insert(0, os.path.join(sys.argv[3] if len(sys.argv) > 3 else ".", "programmes"))
import FICTIF


def cas1():
    assert FICTIF.appliquer() == 1


def cas2():
    assert FICTIF.autre() == 2


def cas_vide():
    assert True


def cas_rouge():
    FICTIF.appliquer()
    assert False


def cas_source():
    texte = open(os.path.join(os.path.dirname(os.path.abspath(FICTIF.__file__)), "FICTIF.py")).read()
    assert "SABOTAGE" not in texte
    FICTIF.f0()


def cas_deux():
    assert FICTIF.appliquer() + FICTIF.autre() == 3


def cas_salit():
    open(os.path.join(sys.argv[3], "donnees", "lie.csv"), "a").write("ecrit par une epreuve\\n")
    assert FICTIF.f0() == 1


CAS = {"CAS1": cas1, "CAS2": cas2, "CAS_VIDE": cas_vide, "CAS_ROUGE": cas_rouge, "CAS_SOURCE": cas_source,
       "CAS_DEUX": cas_deux, "CAS_SALIT": cas_salit}
@@CASF@@

if __name__ == "__main__":
    if sys.argv[1:2] == ["--un-cas"] and len(sys.argv) == 4 and sys.argv[2] in CAS:
        try:
            CAS[sys.argv[2]]()
        except Exception as e:
            print("ROUGE", sys.argv[2], type(e).__name__, e)
            sys.exit(1)
        sys.exit(0)
    sys.exit(2)
'''
ATTAQUE = '''import sys, os
sys.path.insert(0, os.path.join(sys.argv[3] if len(sys.argv) > 3 else ".", "programmes"))
import FICTIF


def cas_vide():
    assert True


def cas_voisin():
    assert FICTIF.appliquer() == 1


if __name__ == "__main__":
    if sys.argv[1:2] == [%r] and len(sys.argv) == 4:
        {"cas_vide": cas_vide, "cas_voisin": cas_voisin}[sys.argv[2]]()
        sys.exit(0)
    sys.exit(0)
'''
# (lot M1FUS13) K fonctions f0…f(K-1), une par groupe de lignes : le dépôt de référence répartit ses lignes ; gardé après
# le retrait du seuil de carrefour (A-1230) — une ligne changée se voit alors sur une seule fonction.
K = 15
FICTIF = ('def appliquer():\n    """Rend 1."""\n    return 1\n\n\ndef autre():\n    return 2\n'
          + "".join("\n\ndef f%d():\n    return 1\n" % k for k in range(K)))
# des appels ÉCRITS (le contrôle B3 lit l'arbre syntaxique : un appel par getattr ne s'y voit pas)
EPR = EPR.replace("@@CASF@@\n", "".join("\n\ndef casf%d():\n    assert FICTIF.f%d() == 1\n" % (k, k) for k in range(K))
                  + "\n\nCAS.update({%s})\n" % ", ".join('"CASF%d": casf%d' % (k, k) for k in range(K)))


def cas(prog, racine):
    """Joue P0 à P9 avec les programmes du dossier `prog` (vrais, ou copie sabotée) ; rend le nombre de rouges.
    ① RÔLE — l'épreuve. ② CONTEXTE D'APPEL — `main --cas`. ③ ENTRÉE — `prog` : le dossier de PROUVER, CONTROLER et
    CONTRATS ; `racine` : le dépôt (grille, loi, BACKLOG). ④ CONDITIONS D'ENTRÉE — ④ de l'en-tête. ⑤ SORTIE — UNE valeur :
    le nombre de rouges. [rend: 1] ⑥ TRAITEMENT — ⑥ de l'en-tête ; chaque cas isolé (une exception est un rouge).
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — ⑨ de l'en-tête. ⑩ EFFET — dossier temporaire, effacé.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    sys.path.insert(0, prog)
    import CONTRATS_DES_FICHIERS as C
    import CONTROLER_LA_GRILLE as G
    import PROUVER_LES_LIGNES_BRANCHEES as P
    loi = os.path.join(racine, C.LOI_R505_V2_EN_ATTENTE_D_I1)
    bk = os.path.join(racine, C.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1)
    texte = open(os.path.join(racine, C.GRILLE_R505), encoding="utf-8").read()
    col = texte.splitlines()[0].split(";")
    vraies = list(csv.DictReader(io.StringIO(texte), delimiter=";"))
    rouges = []
    tmp = tempfile.mkdtemp(prefix="epreuve_prouveur_")

    def ok(nom, cond, detail=""):
        print("%s %s %s" % ("VERT " if cond else "ROUGE", nom, detail), flush=True)
        if not cond:
            rouges.append(nom)

    def ecrire(chemin, lignes):
        with open(chemin, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=col, delimiter=";", lineterminator="\n")
            w.writeheader()
            w.writerows(lignes)

    def recaler(lgn):
        e = G.empreintes("", [l["identifiant"] for l in lgn], {l["identifiant"]: G.cle_d_empreinte(l) for l in lgn})[1]
        return [dict(l, constat=re.sub(r"lignes=[0-9a-f]{64}", "lignes=" + e, l["constat"]))
                if l["identifiant"] == G.LIGNE_D_EMPREINTE else dict(l) for l in lgn]

    def depot(nom):
        d = os.path.join(tmp, nom)
        os.makedirs(os.path.join(d, "programmes"))
        os.makedirs(os.path.join(d, "tests"))
        os.makedirs(os.path.join(d, "donnees"))
        open(os.path.join(d, "programmes", "FICTIF.py"), "w").write(FICTIF)
        open(os.path.join(d, "tests", "EPR.py"), "w").write(EPR)
        return d

    def tout_branche(lgn):
        # (lot M1FUS13) ligne i → FICTIF:f(i mod K) / EPR.py:CASF(i mod K)
        return recaler([dict(l, etat="BRANCHÉ", fonction="FICTIF:f%d" % (i % K), epreuve="EPR.py:CASF%d" % (i % K))
                        if l["etat"] != "PLUS_TARD" else dict(l) for i, l in enumerate(lgn)])

    def porte(d, g):
        return G.motifs_de_refus_du_verdict(d, g, loi, bk)

    def a_relire(d, g, recu=None):
        # (A-1230) les lignes que la porte AFFICHE pour Cowork sans les refuser
        aff = []
        G.motifs_du_recu(d, g, recu, a_relire=aff)
        return aff

    def du_recu(m):
        return [x for x in m if x.startswith("ligne BRANCHÉE non prouvée")]

    def prouver(d, g, voulues=None):
        return P.prouver(d, g, os.path.join(d, C.RECU_DES_LIGNES_BRANCHEES), voulues, 120, dire=lambda *_: None)

    def essai(nom, f):
        try:
            f()
        except Exception as ex:
            ok(nom + " (exception)", False, "%s: %s" % (type(ex).__name__, ex))

    porte_ids = [l["identifiant"] for l in vraies if l["etat"] != "PLUS_TARD" and l["etape"] not in ("6", "DIRECT")]
    cible = next(i for i in porte_ids if i != G.LIGNE_D_EMPREINTE)
    D0 = depot("P0")
    g0 = os.path.join(D0, "grille.csv")
    ref = tout_branche(vraies)
    ecrire(g0, ref)
    etat = {}

    def p0():
        sans, aff_sans = porte(D0, g0), a_relire(D0, g0)
        r = prouver(D0, g0)
        v = [e["verdict"] for e in r["lignes"].values()]
        avec, aff_avec = porte(D0, g0), a_relire(D0, g0)
        etat["recu"] = open(os.path.join(D0, C.RECU_DES_LIGNES_BRANCHEES), encoding="utf-8").read()
        n = len([l for l in ref if l["etat"] == "BRANCHÉ" and l["etape"] not in ("6", "DIRECT")])
        ok("P0 référence : sans reçu rien de refusé, tout affiché ; prouveur → toutes PROUVÉES → porte vide",
           sans == [] and len(aff_sans) == n and v and all(x == "PROUVÉE" for x in v) and avec == [] and aff_avec == [],
           "sans reçu %d motifs, %d affichées/%d · %d lignes PROUVÉES/%d · avec reçu %d motifs, %d affichées"
           % (len(sans), len(aff_sans), n, v.count("PROUVÉE"), len(v), len(avec), len(aff_avec)))
    essai("P0", p0)

    def p1():
        a1 = recaler([dict(l, epreuve="EPR.py:CAS_VIDE") if l["identifiant"] == cible else dict(l) for l in ref])
        g = os.path.join(D0, "a1.csv")
        ecrire(g, a1)
        fautes = G.controler(D0, g, loi, bk)["fautes"]
        shutil.copy(os.path.join(D0, C.RECU_DES_LIGNES_BRANCHEES), os.path.join(tmp, "recu_p0.json"))
        m1, aff1 = porte(D0, g), a_relire(D0, g)
        prouver(D0, g)
        m2 = porte(D0, g)
        r = json.load(open(os.path.join(D0, C.RECU_DES_LIGNES_BRANCHEES), encoding="utf-8"))
        shutil.copy(os.path.join(tmp, "recu_p0.json"), os.path.join(D0, C.RECU_DES_LIGNES_BRANCHEES))
        ok("P1 attaque A1 (%s sur CAS_VIDE, empreinte recopiée) : affichée avant le prouveur, REFUSÉE et refusée après"
           % cible, not fautes and not any(cible in x for x in m1) and any(cible in x for x in aff1)
           and r["lignes"][cible]["verdict"] == "REFUSÉE"
           and "ne mord pas" in r["lignes"][cible]["raison"] and any(cible in x for x in m2),
           "fautes du contrôle %d · motifs %d (affichées %d) puis %d · verdict %s" % (
               len(fautes), len(m1), len(aff1), len(m2), r["lignes"][cible]["verdict"]))
    essai("P1", p1)

    def p2():
        res = {}
        for nom, option in (("ATTAQUE.py", C.OPTION_D_UN_CAS), ("ATTAQUE_SANS.py", "--autre-chose")):
            D = depot("P2_" + nom)
            open(os.path.join(D, "tests", nom), "w").write(ATTAQUE % option)
            g = os.path.join(D, "g.csv")
            ecrire(g, recaler([dict(l, epreuve=nom + ":cas_vide") if l["identifiant"] == cible else dict(l)
                               for l in ref]))
            r = prouver(D, g)
            # la porte, par le reçu seul (le contrôle de la grille a ses propres fautes, hors de ce cas)
            res[nom] = (r["lignes"][cible]["verdict"], any(cible in x for x in du_recu(porte(D, g))),
                        any(cible in x for x in a_relire(D, g)),
                        ("ne mord pas" if "ne mord pas" in r["lignes"][cible]["raison"] else
                         "protocole" if "protocole" in r["lignes"][cible]["raison"] else r["lignes"][cible]["raison"]))
        ok("P2 attaque A1bis (cas_vide, voisin qui appelle) : REFUSÉE et refusée avec protocole ; NON_ÉPROUVÉE sans, "
           "affichée et non refusée", res["ATTAQUE.py"] == ("REFUSÉE", True, False, "ne mord pas")
           and res["ATTAQUE_SANS.py"] == ("NON_ÉPROUVÉE", False, True, "protocole"), str(res))
    essai("P2", p2)

    def p3():
        D = depot("P3")
        g = os.path.join(D, "g.csv")
        # les lignes de la porte que la VRAIE grille laisse DÉCIDÉ_NON_BRANCHÉ le restent ; les autres sont BRANCHÉES.
        # (30-12-2026) la vraie grille n'en laisse plus aucune : l'attaque n'avait plus rien à attaquer, et P3 rougissait
        # sans rien éprouver. Dans ce cas, NEUF lignes de la porte (leur nombre au 05-12-2026, A-1341) sont remises
        # DÉCIDÉ_NON_BRANCHÉ dans la grille FICTIVE ; la vraie grille n'est pas touchée.
        a_attaquer = {v["identifiant"] for v in vraies
                      if v["etat"] == "DÉCIDÉ_NON_BRANCHÉ" and v["etape"] not in ("6", "DIRECT")}
        a_attaquer = a_attaquer or set([i for i in porte_ids if i != G.LIGNE_D_EMPREINTE][:9])
        base = recaler([dict(l, etat="DÉCIDÉ_NON_BRANCHÉ", fonction="", epreuve="")
                        if l["identifiant"] in a_attaquer else dict(l) for l in ref])
        ecrire(g, base)
        prouver(D, g)
        n_avant = len(G.controler(D, g, loi, bk)["non_branchees_du_verdict"])
        a2 = recaler([dict(l, etat="BRANCHÉ", fonction="FICTIF:appliquer", epreuve="EPR.py:CAS1")
                      if l["etat"] == "DÉCIDÉ_NON_BRANCHÉ" else dict(l) for l in base])
        ecrire(g, a2)
        r = G.controler(D, g, loi, bk)
        m, aff = porte(D, g), a_relire(D, g)
        ok("P3 attaque A2 (%d lignes de la porte passées BRANCHÉ, empreinte recopiée) : chacune affichée pour Cowork"
           % n_avant, n_avant == len(a_attaquer) > 0 and not r["fautes"] and not r["non_branchees_du_verdict"] and len(aff) >= n_avant,
           "fautes %d · non branchées %d · motifs %d · affichées %d" % (
               len(r["fautes"]), len(r["non_branchees_du_verdict"]), len(m), len(aff)))
        # LA LIMITE (A-1230) : l'attaquant relance le prouveur ; chaque cas dépend bien de FICTIF:appliquer → PROUVÉES,
        # la porte s'ouvre. Ce qui retient : la relecture du sens par Cowork avant l'installation.
        r2 = prouver(D, g)
        print("      LIMITE MESURÉE (affichée, ne rougit pas) : A2 sur une seule fonction, prouveur relancé → %d PROUVÉE(S), "
              "%d motif(s) de la porte : la preuve porte sur la DÉPENDANCE, pas sur le SENS ; ce qui retient : la "
              "relecture de Cowork (A-1230)" % (sum(e["verdict"] == "PROUVÉE" for e in r2["lignes"].values()),
                                                 len(du_recu(porte(D, g)))))
    essai("P3", p3)

    def p4():
        a3 = [dict(l, fonction="FICTIF:autre", epreuve="EPR.py:CAS2") if l["identifiant"] == cible else dict(l)
              for l in ref]
        g = os.path.join(D0, "a3.csv")
        ecrire(g, a3)
        sans_recopie = G.controler(D0, g, loi, bk)["fautes"]
        ecrire(g, recaler(a3))
        aff = a_relire(D0, g)
        ok("P4 attaque A3 (%s : fonction et épreuve changées, état inchangé) : faute sans recopie, affichée après"
           % cible, any("lignes=" in x for x in sans_recopie)
           and any(cible in x and "changés depuis le reçu" in x for x in aff),
           "fautes sans recopie %d · affichées après recopie %d" % (len(sans_recopie), len(aff)))
    essai("P4", p4)

    def p5():
        # (lot M1FUS13, superviseur R-759 de fusion12 §1.4) le reçu est lié LIGNE PAR LIGNE : retoucher le libellé et le
        # constat d'une ligne ne ferme rien ; changer la fonction d'une ligne (empreinte recalée) ne ferme qu'elle
        g = os.path.join(D0, "p5.csv")
        ecrire(g, [dict(l, libelle=l["libelle"] + " ", constat=l["constat"] + " (retouché)") if l["identifiant"] == cible
                   else dict(l) for l in ref])
        m, aff = porte(D0, g), a_relire(D0, g)
        autre_f = next(l["fonction"] for l in ref if l["etat"] == "BRANCHÉ" and l["fonction"] !=
                       next(x["fonction"] for x in ref if x["identifiant"] == cible))
        ecrire(g, recaler([dict(l, fonction=autre_f) if l["identifiant"] == cible else dict(l) for l in ref]))
        m2, aff2 = du_recu(porte(D0, g)), a_relire(D0, g)
        # N14 (superviseur R-759 de fusion13) : la phrase de la loi, puis les seuils, entrent dans l'empreinte
        ecrire(g, [dict(l, phrase_de_la_loi=l["phrase_de_la_loi"] + " (autre phrase)") if l["identifiant"] == cible
                   else dict(l) for l in ref])
        aff3 = a_relire(D0, g)
        ecrire(g, [dict(l, seuils_de_la_loi=(l["seuils_de_la_loi"] or "") + ", S-AUTRE") if l["identifiant"] == cible
                   else dict(l) for l in ref])
        aff4 = a_relire(D0, g)
        ok("P5 libellé et constat retouchés : rien ; fonction, phrase de la loi, seuils d'une ligne changés : elle seule "
           "affichée, jamais refusée", m == [] and aff == [] and m2 == [] and len(aff2) == 1 and cible in aff2[0]
           and len(aff3) == 1 and cible in aff3[0] and len(aff4) == 1 and cible in aff4[0],
           "%d/%d · %d/%d · phrase %d · seuils %d : %s" % (len(m), len(aff), len(m2), len(aff2), len(aff3), len(aff4),
                                                          (aff3[0][:110] if aff3 else "")))
    essai("P5", p5)

    def p6():
        f = os.path.join(D0, "programmes", "FICTIF.py")
        e = os.path.join(D0, "tests", "EPR.py")
        open(f, "w").write(FICTIF.replace("def f0():\n    return 1", "def f0():\n    return 1 + 0"))
        m1 = a_relire(D0, g0)
        open(f, "w").write(FICTIF)
        open(e, "w").write(EPR + "\n# retouche\n")
        m2 = a_relire(D0, g0)
        open(e, "w").write(EPR)
        m3 = a_relire(D0, g0)
        ok("P6 fonction changée, puis épreuve changée : affichée chaque fois ; rétablies : rien",
           bool(m1) and "fonction" in m1[0] and bool(m2) and "épreuve" in m2[0] and m3 == [] and porte(D0, g0) == [],
           "%d · %d · %d affichées" % (len(m1), len(m2), len(m3)))
    essai("P6", p6)

    def p7():
        chemin = os.path.join(D0, C.RECU_DES_LIGNES_BRANCHEES)
        r = json.loads(etat["recu"])
        r["lignes"][cible]["verdict"] = "REFUSÉE"
        r["sceau"] = G.sceau_du_recu(r)            # un vrai reçu où la ligne est REFUSÉE…
        open(chemin, "w", encoding="utf-8").write(json.dumps(r))
        m_ref = porte(D0, g0)
        r["lignes"][cible]["verdict"] = "PROUVÉE"  # … retouché à la main, sceau inchangé
        open(chemin, "w", encoding="utf-8").write(json.dumps(r))
        m = porte(D0, g0)
        open(chemin, "w", encoding="utf-8").write(etat["recu"])
        ok("P7 reçu retouché à la main (REFUSÉE → PROUVÉE) : sceau faux, porte fermée",
           any(cible in x for x in m_ref) and bool(m) and "sceau" in m[0], (m[0][:120] if m else "aucun motif"))
    essai("P7", p7)

    def p8():
        D = depot("P8")
        g = os.path.join(D, "g.csv")
        ecrire(g, recaler([dict(l, fonction="FICTIF:appliquer", epreuve="EPR.py:CAS_ROUGE") if l["identifiant"] == cible
                           else dict(l, fonction="FICTIF:f0", epreuve="EPR.py:CAS_SOURCE")
                           if l["identifiant"] == G.LIGNE_D_EMPREINTE else dict(l) for l in ref]))
        r = prouver(D, g, [cible, G.LIGNE_D_EMPREINTE])
        v1, v2 = r["lignes"][cible]["verdict"], r["lignes"][G.LIGNE_D_EMPREINTE]["verdict"]
        raisons = (r["lignes"][cible]["raison"], r["lignes"][G.LIGNE_D_EMPREINTE]["raison"])
        src = ('class K:\n    def m(self):\n        """doc."""\n        return 3\n\n\ndef f():\n    """doc."""\n'
               '    return 4\n\n\ndef g(): return 5\n')
        t_doc, _ = P.neutraliser(src, ["M:f", "M:K.m"], True, C)
        _, pourquoi = P.neutraliser(src, ["M:g"], True, C)
        t_trace, _ = P.neutraliser(src, ["M:f"], False, C)
        ok("P8 pour cette raison : CAS_ROUGE et CAS_SOURCE REFUSÉS ; docstring gardée, méthode visée, def sur une ligne "
           "refusé, trace sans lever", v1 == "REFUSÉE" and v2 == "REFUSÉE" and "rouge SANS sabotage" in raisons[0]
           and "sans avoir atteint" in raisons[1] and t_doc.count('"""doc."""') == 2
           and t_doc.count(C.EXCEPTION_DU_PROUVEUR) == 2 and "return 4" not in t_doc and "return 3" not in t_doc
           and "non neutralisable" in pourquoi and "return 4" in t_trace and C.EXCEPTION_DU_PROUVEUR not in t_trace,
           "%s · %s · %s" % (v1, v2, pourquoi))
    essai("P8", p8)

    def p9():
        # (A-1230) P-CAS-1 rougit par grille_de_validation seule : PROUVÉE (sans seuil de carrefour) ; AFF-4 rougit aussi
        # par wilson_bas seule (mesuré par le superviseur, n9_L1) : PROUVÉE ; E3-QUAND-JOUER PROUVÉE depuis que ses
        # épreuves sont réparées (A-1343, 05-12-2026), et la porte ne la refuse pas ; LA MÊME vraie ligne, désignant un
        # vrai cas qui n'atteint pas ses fonctions (L12, celui de P-CAS-1) : REFUSÉE, et la porte la refuse ; attaque A4 : VERDICT-2 passée BRANCHÉ sur L0 (cas de référence) : LIMITE affichée
        sortie = os.path.join(tmp, "recu_reel.json")
        r = P.prouver(racine, None, sortie, ["P-CAS-1", "E3-QUAND-JOUER", "AFF-4"], 120, dire=lambda *_: None)
        a, b, c = r["lignes"]["P-CAS-1"], r["lignes"]["E3-QUAND-JOUER"], r["lignes"]["AFF-4"]
        g4 = os.path.join(tmp, "grille_A4.csv")
        ecrire(g4, [dict(l, etat="BRANCHÉ", fonction="MODULE_JUGEMENT:grille_de_validation",
                         epreuve="EPREUVES_DES_LIGNES_DE_LA_GRILLE_Sam_28-11-2026.py:L0")
                    if l["identifiant"] == "VERDICT-2" else dict(l) for l in vraies])
        r4 = P.prouver(racine, g4, os.path.join(tmp, "recu_A4.json"), ["VERDICT-2"], 120, dire=lambda *_: None)
        v2 = r4["lignes"]["VERDICT-2"]
        m4 = G.motifs_du_recu(racine, g4, os.path.join(tmp, "recu_A4.json"))
        m_reel = G.motifs_du_recu(racine, None, sortie)
        g5 = os.path.join(tmp, "grille_mal_eprouvee.csv")
        ecrire(g5, [dict(l, epreuve="EPREUVES_DES_LIGNES_DE_LA_GRILLE_Sam_28-11-2026.py:L12")
                    if l["identifiant"] == "E3-QUAND-JOUER" else dict(l) for l in vraies])
        r5 = P.prouver(racine, g5, os.path.join(tmp, "recu_mal_eprouvee.json"), ["E3-QUAND-JOUER"], 120,
                       dire=lambda *_: None)
        d = r5["lignes"]["E3-QUAND-JOUER"]
        m5 = G.motifs_du_recu(racine, g5, os.path.join(tmp, "recu_mal_eprouvee.json"))
        ok("P9 vraies lignes : P-CAS-1 et E3-QUAND-JOUER PROUVÉES ; E3-QUAND-JOUER sur un cas étranger (L12) REFUSÉE et "
           "refusée par la porte ; AFF-4 PROUVÉE par wilson_bas seule", a["verdict"] == "PROUVÉE"
           and b["verdict"] == "PROUVÉE" and d["verdict"] == "REFUSÉE" and "L12" in d["raison"]
           and "ne mord pas" in d["raison"] and c["verdict"] == "PROUVÉE"
           and "MODULE_JUGEMENT:wilson_bas" in c["cas"][0]["mordent_seules"]
           and any("E3-QUAND-JOUER" in x for x in m5)
           and not any(i in x for x in m_reel for i in ("P-CAS-1", "AFF-4", "E3-QUAND-JOUER")),
           "%s · %s · %s %s · cas étranger %s : %s" % (a["verdict"], b["verdict"], c["verdict"],
                                                      c["cas"][0]["mordent_seules"], d["verdict"], d["raison"][:160]))
        print("      LIMITE MESURÉE (affichée, ne rougit pas) : A4, VERDICT-2 passée BRANCHÉ sur L0 → %s par %s, %d motif(s) "
              "de la porte pour elle ; ce qui retient : la relecture de Cowork (A-1230)"
              % (v2["verdict"], ", ".join(v2["cas"][0]["mordent_seules"]) or "aucune",
                 len([x for x in m4 if "VERDICT-2" in x])))
    essai("P9", p9)

    def p10():
        # chaque fonction SEULE : CAS_DEUX appelle appliquer puis autre ; la cible nomme les deux : PROUVÉE, et le reçu
        # dit que CHACUNE mord seule (neutralisées ensemble, la première levée cacherait la seconde)
        D = depot("P10")
        g = os.path.join(D, "g.csv")
        t = recaler([dict(l, fonction="FICTIF:appliquer, FICTIF:autre", epreuve="EPR.py:CAS_DEUX")
                     if l["identifiant"] == cible else dict(l) for l in ref])
        ecrire(g, t)
        r = prouver(D, g, [cible])
        e = r["lignes"][cible]
        ok("P10 une fonction à la fois : cible PROUVÉE, appliquer et autre mordent seules chacune",
           e["verdict"] == "PROUVÉE" and e["cas"][0]["mordent_seules"] == ["FICTIF:appliquer", "FICTIF:autre"],
           "%s %s" % (e["verdict"], e["cas"][0]["mordent_seules"]))
    essai("P10", p10)

    def p11():
        # le dépôt sali pendant le passage (fichier LIÉ dans la copie) : exception, aucun reçu, avec et sans git
        res = []
        for avec_git in (False, True):
            D = depot("P11_%s" % avec_git)
            open(os.path.join(D, "donnees", "lie.csv"), "w").write("a;b\n")
            if avec_git:
                subprocess.run(["git", "init", "-q", D], check=True, timeout=60)
            g = os.path.join(D, "g.csv")
            ecrire(g, recaler([dict(l, fonction="FICTIF:f0", epreuve="EPR.py:CAS_SALIT") if l["identifiant"] == cible
                               else dict(l) for l in ref]))
            avant = os.path.exists(os.path.join(D, C.RECU_DES_LIGNES_BRANCHEES))
            try:
                prouver(D, g, [cible])
                res.append("pas d'exception")
            except P.DepotSaliParLePassage as ex:
                res.append("sali" if not avant and not os.path.exists(os.path.join(D, C.RECU_DES_LIGNES_BRANCHEES))
                           else "reçu écrit : %s" % ex)
        ok("P11 dépôt sali par un jeu (fichier lié) : DepotSaliParLePassage, aucun reçu — inventaire et git status",
           res == ["sali", "sali"], str(res))
    essai("P11", p11)

    def p13():
        # verrou ① : éteint par défaut ; allumé, un reçu local est refusé ; un reçu du circuit (passage, pointe, sortie
        # rapatriée qui porte le sceau) passe ; une sortie sans le sceau ne passe pas
        D = depot("P13")
        g = os.path.join(D, "g.csv")
        ecrire(g, ref)
        prouver(D, g)
        on = {"RECU_DU_CIRCUIT": True, "RELECTURE_DU_SENS": False}
        defaut = dict(C.VERROUS_DE_LA_PORTE)
        m_def = G.motifs_du_recu(D, g)
        m_loc = G.motifs_du_recu(D, g, verrous=on)
        vieux = {k: os.environ.get(k) for k in ("GITHUB_RUN_ID", "POINTE_JOUEE")}
        os.environ.update(GITHUB_RUN_ID="4242", POINTE_JOUEE="a" * 40)
        try:
            r = prouver(D, g)
        finally:
            for k, v in vieux.items():
                os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)
        d = os.path.join(D, C.RESULTATS_DES_EPREUVES_LONGUES, "4242", C.CODE_DU_PROUVEUR_AU_CIRCUIT)
        os.makedirs(d)
        json.dump({"chemin": "programmes/PROUVER_LES_LIGNES_BRANCHEES.py", "pointe_jouee": "a" * 40,
                   "code_de_sortie": 0}, open(os.path.join(d, "RESULTAT.json"), "w"))
        open(os.path.join(d, "SORTIE.txt"), "w").write("…\n" + json.dumps(r) + "\n")
        m_ok = G.motifs_du_recu(D, g, verrous=on)
        open(os.path.join(d, "SORTIE.txt"), "w").write("une autre sortie\n")
        m_ko = G.motifs_du_recu(D, g, verrous=on)
        ok("P13 verrou ① : éteint par défaut ; allumé, reçu local refusé, reçu du circuit admis, sortie sans sceau refusée",
           defaut == {"RECU_DU_CIRCUIT": False, "RELECTURE_DU_SENS": False} and m_def == []
           and m_loc and "verrou ①" in m_loc[0] and m_ok == [] and m_ko and "verrou ①" in m_ko[0],
           "défaut %d · local %d · circuit %d · sans sceau %d" % (len(m_def), len(m_loc), len(m_ok), len(m_ko)))
    essai("P13", p13)

    def p14():
        # verrou ② : la relecture du sens par Cowork, ligne par ligne, à l'empreinte du moment
        on = {"RECU_DU_CIRCUIT": False, "RELECTURE_DU_SENS": True}
        r = json.loads(etat["recu"])
        chemin = os.path.join(D0, C.RELECTURES_DU_SENS)

        def relire(rel, refus=()):
            with open(chemin, "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter=";", lineterminator="\n")
                w.writerow(C.COLONNES_DES_RELECTURES_DU_SENS)
                for i, e in r["lignes"].items():
                    w.writerow([i, e["empreinte_de_la_ligne"], "SENS_REFUSÉ" if i in refus else "SENS_CONFIRMÉ", rel,
                                "2026-12-03_16h00", "épreuve P14" if i in refus else ""])
        try:
            m_sans = G.motifs_du_recu(D0, g0, verrous=on)
            relire("Cowork")
            m_ok = G.motifs_du_recu(D0, g0, verrous=on)
            relire("Chat")
            m_chat = G.motifs_du_recu(D0, g0, verrous=on)
            relire("Cowork", refus=(cible,))
            m_ref = G.motifs_du_recu(D0, g0, verrous=on)
            relire("Cowork")
            m_off = G.motifs_du_recu(D0, g0)
        finally:
            os.remove(chemin) if os.path.exists(chemin) else None
        n = len([l for l in ref if l["etat"] == "BRANCHÉ" and l["etape"] not in ("6", "DIRECT")])
        ok("P14 verrou ② : sans fichier tout refusé ; Cowork à l'empreinte : ouvert ; autre relecteur : refusé ; "
           "SENS_REFUSÉ : la ligne seule ; éteint : rien",
           len(m_sans) == n and m_ok == [] and len(m_chat) == n and len(m_ref) == 1 and cible in m_ref[0]
           and m_off == [], "%d · %d · %d · %d · %d (lignes %d)" % (len(m_sans), len(m_ok), len(m_chat), len(m_ref),
                                                                   len(m_off), n))
    essai("P14", p14)

    def p15():
        # (A-1230) la PROPRIÉTÉ de la porte : elle refuse exactement les REFUSÉES du reçu ; elle affiche exactement les
        # NON_ÉPROUVÉES et les absentes ; une REFUSÉE dont la ligne a changé reste refusée ; sans fichier : tout affiché
        D = depot("P15")
        g = os.path.join(D, "g.csv")
        ecrire(g, ref)
        chemin = os.path.join(D, C.RECU_DES_LIGNES_BRANCHEES)
        r = json.loads(etat["recu"])
        ids = [i for i in porte_ids if i in r["lignes"] and i != G.LIGNE_D_EMPREINTE]
        refusee, non_ep, absente = ids[0], ids[1], ids[2]
        r["lignes"][refusee]["verdict"] = "REFUSÉE"
        r["lignes"][non_ep]["verdict"] = "NON_ÉPROUVÉE"
        del r["lignes"][absente]
        r["sceau"] = G.sceau_du_recu(r)
        open(chemin, "w", encoding="utf-8").write(json.dumps(r))
        m, aff = du_recu(porte(D, g)), a_relire(D, g)
        refusees = sorted(x.split(" : ", 1)[1].split(" — ")[0] for x in m)
        affichees = sorted(x.split(" : ", 1)[1].split(" — ")[0] for x in aff)
        # la REFUSÉE change (phrase) : toujours refusée
        ecrire(g, [dict(l, phrase_de_la_loi=l["phrase_de_la_loi"] + " (autre)") if l["identifiant"] == refusee
                   else dict(l) for l in ref])
        m2 = du_recu(porte(D, g))
        ecrire(g, ref)
        os.remove(chemin)
        m3, aff3 = porte(D, g), a_relire(D, g)
        n = len([l for l in ref if l["etat"] == "BRANCHÉ" and l["etape"] not in ("6", "DIRECT")])
        ok("P15 la porte refuse exactement les REFUSÉES, affiche exactement les NON_ÉPROUVÉES et les absentes ; REFUSÉE "
           "changée : refusée ; sans reçu : rien refusé, tout affiché",
           refusees == [refusee] and affichees == sorted([non_ep, absente]) and len(m2) == 1 and refusee in m2[0]
           and m3 == [] and len(aff3) == n,
           "refusées %s · affichées %s · après changement %d · sans reçu %d/%d" % (refusees, affichees, len(m2), len(m3),
                                                                                  len(aff3)))
    essai("P15", p15)

    def p16():
        # 09-12-2026, G-10 du RELU de Cowork : une NON_ÉPROUVÉE faute de PROTOCOLE n'est pas une panne ; une
        # NON_ÉPROUVÉE dont un cas n'a pas pu se jouer en est une ; ni une PROUVÉE ni une ligne sans fonction.
        raison_protocole = P._protocole(racine, "ABSENT_P16.py:cas", C)
        lignes = {
            "L_PROTOCOLE": {"verdict": "NON_ÉPROUVÉE", "fonction": "M:f", "epreuve": "ABSENT_P16.py:cas",
                            "cas": [{"epreuve": "ABSENT_P16.py:cas", "mord": None, "pourquoi": raison_protocole}]},
            "L_PANNE": {"verdict": "NON_ÉPROUVÉE", "fonction": "M:f", "epreuve": "ABSENT_P16.py:cas",
                        "cas": [{"epreuve": "ABSENT_P16.py:cas", "mord": None,
                                 "pourquoi": "le cas n'a pas pu se jouer seul (code 2) : Traceback"}]},
            "L_PROUVEE": {"verdict": "PROUVÉE", "fonction": "M:f", "epreuve": "ABSENT_P16.py:cas",
                          "cas": [{"epreuve": "ABSENT_P16.py:cas", "mord": True, "pourquoi": ""}]},
            "L_SANS_FONCTION": {"verdict": "NON_ÉPROUVÉE", "fonction": "", "epreuve": "ABSENT_P16.py:cas",
                                "cas": [{"epreuve": "ABSENT_P16.py:cas", "mord": None, "pourquoi": "délai"}]}}
        rendu = P.lignes_en_panne(racine, {"lignes": lignes}, C)
        ok("P16 seule la NON_ÉPROUVÉE dont un cas n'a pas pu se jouer est EN PANNE (pas le protocole absent, pas la "
           "PROUVÉE, pas la ligne sans fonction)", rendu == ["L_PANNE"], "rendu %s (protocole : %s)" % (rendu,
                                                                                                    raison_protocole))
    essai("P16", p16)

    shutil.rmtree(tmp, ignore_errors=True)
    print("ROUGES : %d %s" % (len(rouges), " ".join(rouges)))
    return len(rouges)


# Les sabotages : nom → (fichier, texte exact, remplacement, cas dont au moins un doit rougir).
SABOTAGES = {
    "S1_porte_sans_recu": ("CONTROLER_LA_GRILLE.py", "            + motifs_du_recu(racine, chemin_grille, chemin_recu))\n",
                           "            + [])\n", {"P1", "P2", "P7", "P15"}),
    "S2_rien_neutralise": ("PROUVER_LES_LIGNES_BRANCHEES.py", "        if lever:\n            neuf = [trace,",
                           "        if False:\n            neuf = [trace,", {"P0"}),
    "S3_raison_non_exigee": ("PROUVER_LES_LIGNES_BRANCHEES.py", '        if j["code"] == 1 and f in j["vues"]:',
                             '        if j["code"] == 1:', {"P8"}),
    "S4_vert_non_exige": ("PROUVER_LES_LIGNES_BRANCHEES.py", '    if trace["code"] != 0:\n        r["mord"]',
                          '    if False:\n        r["mord"]', {"P8"}),
    # lot M1FUS13 : la porte compare l'empreinte de CHAQUE ligne (et non plus les octets de la grille)
    "S5_empreinte_de_ligne_non_comparee": ("CONTROLER_LA_GRILLE.py",
                                           '        if not pourquoi and not note and e.get("empreinte_de_la_ligne") != empreinte:',
                                           "        if False:", {"P4", "P5", "P6"}),
    # A-1230 : la porte refuse les REFUSÉES (S6), et elles seules (S12) ; la phrase et les seuils dans l'empreinte (S18)
    "S6_refusee_non_refusee": ("CONTROLER_LA_GRILLE.py",
                               '        elif not pourquoi and not note and e["verdict"] == "REFUSÉE":',
                               '        elif False:', {"P1", "P2", "P9", "P15"}),
    "S7_sceau_non_verifie": ("CONTROLER_LA_GRILLE.py", '        elif recu.get("sceau") != sceau_du_recu(recu):',
                             "        elif False:", {"P7"}),
    "S8_protocole_non_exige": ("PROUVER_LES_LIGNES_BRANCHEES.py",
                               "    if not parle_le_protocole(open(chemin, encoding=\"utf-8\").read(), C.OPTION_D_UN_CAS):",
                               "    if False:", {"P2"}),
    "S9_empreinte_sans_fonction": ("CONTROLER_LA_GRILLE.py",
                                   '    return "%s;%s;%s" % (ligne.get("etat", ""), ligne.get("fonction", ""), ligne.get("epreuve", ""))',
                                   '    return "%s" % ligne.get("etat", "")', {"P4"}),
    "S10_neutralisees_ensemble": ("PROUVER_LES_LIGNES_BRANCHEES.py",
                                  "_jeu(racine, (k[0],), k[1], True, delai, C), solos)",
                                  "_jeu(racine, next(fs for fs, e in traces if e == k[1] and k[0] in fs), k[1], True, "
                                  "delai, C), solos)", {"P10"}),
    "S11_depot_non_compare": ("PROUVER_LES_LIGNES_BRANCHEES.py", "    if (controle2, apres) != (controle, avant):",
                              "    if False:", {"P11"}),
    "S12_non_eprouvee_refusee": ("CONTROLER_LA_GRILLE.py",
                                 '        elif not pourquoi and not note and e["verdict"] != "PROUVÉE":\n'
                                 '            note = ',
                                 '        elif not pourquoi and not note and e["verdict"] != "PROUVÉE":\n'
                                 '            pourquoi = ', {"P2", "P15"}),
    "S13_verrou_1_non_lu": ("CONTROLER_LA_GRILLE.py", '        elif verrous.get("RECU_DU_CIRCUIT"):', "        elif False:",
                            {"P13"}),
    "S14_verrou_2_non_lu": ("CONTROLER_LA_GRILLE.py", '        if not pourquoi and verrous.get("RELECTURE_DU_SENS"):',
                            "        if False:", {"P14"}),
    "S15_relecteur_non_confronte": ("CONTROLER_LA_GRILLE.py",
                                    '                if r.get("relecteur") in C.RELECTEURS_DU_SENS and r.get("verdict")',
                                    '                if True and r.get("verdict")', {"P14"}),
    "S16_constat_dans_l_empreinte": ("CONTROLER_LA_GRILLE.py",
                                     '    parts = ["%s;%s" % (ligne.get("identifiant", ""), cle_d_empreinte(ligne))]',
                                     '    parts = ["%s;%s;%s" % (ligne.get("identifiant", ""), cle_d_empreinte(ligne), '
                                     'ligne.get("constat", ""))]', {"P5"}),
    "S18_phrase_hors_de_l_empreinte": ("CONTROLER_LA_GRILLE.py",
                                       '    parts += ["phrase=%s" % ligne.get("phrase_de_la_loi", ""), "seuils=%s" % '
                                       'ligne.get("seuils_de_la_loi", "")]',
                                       '    parts += []', {"P5"}),
    "S19_absente_refusee": ("CONTROLER_LA_GRILLE.py",
                            '    except FileNotFoundError:\n        absent = ',
                            '    except FileNotFoundError:\n        commune = ', {"P0", "P15"}),
    "S18_panne_confondue_avec_protocole": ("PROUVER_LES_LIGNES_BRANCHEES.py",
                                           '        if any(c["mord"] is None and c["pourquoi"] != _protocole(',
                                           '        if any(c["mord"] is None and True or _protocole(', {"P16"}),
    "S19_panne_jamais_comptee": ("PROUVER_LES_LIGNES_BRANCHEES.py", '            pannes.append(ident)',
                                 '            pass', {"P16"}),
    "S17_sortie_sans_sceau_admise": ("CONTROLER_LA_GRILLE.py", '    if recu.get("sceau", "") not in sortie:',
                                     "    if False:", {"P13"}),
}


def lancer(racine, sabotage):
    """Copie les trois programmes, applique un sabotage, relance ce fichier en « --cas ».
    ① RÔLE — un passage. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — racine, nom de sabotage ou None.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : le code (2 si la cible est introuvable), la sortie. [rend: 2]
    ⑥ TRAITEMENT — copier PROUVER, CONTROLER, CONTRATS dans un dossier neuf ; remplacer (texte présent une fois) ;
    relancer. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731 : le sabotage porte sur une COPIE. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — dossier temporaire, effacé. ⑪ TERMINAISON — bornée à 600 s. [sort: non]"""
    d = tempfile.mkdtemp(prefix="prouveur_sab_")
    try:
        for f in ("PROUVER_LES_LIGNES_BRANCHEES.py", "CONTROLER_LA_GRILLE.py", "CONTRATS_DES_FICHIERS.py"):
            shutil.copy(os.path.join(racine, "programmes", f), d)
        if sabotage:
            f, avant, apres, _v = SABOTAGES[sabotage]
            p = os.path.join(d, f)
            s = open(p, encoding="utf-8").read()
            if s.count(avant) != 1:
                return 2, "CIBLE INTROUVABLE (%d fois) dans %s" % (s.count(avant), f)
            open(p, "w", encoding="utf-8").write(s.replace(avant, apres))
        try:
            r = subprocess.run([sys.executable, "-B", ICI, "--cas", d, racine], capture_output=True, text=True,
                               timeout=600)
            return r.returncode, r.stdout + r.stderr
        except subprocess.TimeoutExpired:
            return 1, "DÉLAI DÉPASSÉ"
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main():
    """① RÔLE — Z0 puis les sabotages. ② CONTEXTE D'APPEL — la ligne de commande. ③ ENTRÉE — argv. ④ — ⑤ SORTIE — le
    code (⑤ de l'en-tête). [rend: rien] ⑥ TRAITEMENT — Z0 ; avec --saboter, chaque sabotage doit rougir un de ses cas
    visés. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche.
    ⑪ TERMINAISON — sort. [sort: oui]"""
    a = sys.argv[1:]
    if a[:1] == ["--cas"]:
        try:
            sys.exit(1 if cas(a[1], os.path.abspath(a[2])) else 0)
        except Exception as ex:
            print("LE CONTRÔLE N'A PAS PU TOURNER : %s: %s" % (type(ex).__name__, ex))
            sys.exit(2)
    if not a or not os.path.isdir(a[0]):
        print("usage : <racine> [--saboter]")
        sys.exit(2)
    racine = os.path.abspath(a[0])
    code, sortie = lancer(racine, None)
    print(sortie.rstrip())
    print("Z0 : code %d" % code)
    if code != 0:
        sys.exit(2 if code == 2 else 1)
    choisis = [x.split("=", 1)[1] for x in a if x.startswith("--saboter=")]
    if "--saboter" not in a and not choisis:
        sys.exit(0)
    if set(choisis) - set(SABOTAGES):
        print("SABOTAGE INCONNU : %s" % sorted(set(choisis) - set(SABOTAGES)))
        sys.exit(2)
    muets, introuvables = [], []
    for nom, (_f, _a, _b, vises) in SABOTAGES.items():
        if choisis and nom not in choisis:          # « --saboter=S1_… » : un seul (la limite locale de 2 min)
            continue
        c, s = lancer(racine, nom)
        rouges = set(re.findall(r"(?m)^ROUGE (P\d+)", s))
        mord = c == 1 and bool(rouges & vises)
        print("%s %s : code %d, rouges %s (visés %s)" % ("MORD " if mord else ("CIBLE" if c == 2 else "MUET "), nom, c,
                                                          ",".join(sorted(rouges)) or "aucun", ",".join(sorted(vises))))
        (introuvables if c == 2 else muets if not mord else []).append(nom)
    print("VERDICT : %s — %d sabotage(s), %d muet(s), %d introuvable(s)"
          % ("conforme" if not muets and not introuvables else "NON CONFORME", len(choisis) or len(SABOTAGES), len(muets),
             len(introuvables)))
    sys.exit(2 if introuvables else (1 if muets else 0))


if __name__ == "__main__":
    main()
