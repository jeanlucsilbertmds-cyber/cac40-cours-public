#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_FICHES_DES_IDEES — les épreuves de programmes/TENIR_LES_FICHES_DES_IDEES.py et de sa porte dans le lanceur, avec sabotages.

① RÔLE — Prouver que le modèle, le contrôle et la porte font ce que Jean-Luc a décidé le 26-12-2026 à 18h02 et 18h05 : huit rubriques,
  aucune vide ; noter n'est jamais bloqué ; tester une stratégie nouvelle exige la fiche ; celles d'avant passent. Et que chaque
  épreuve ROUGIT quand on retire ce qu'elle teste (R-731).
② CONTEXTE D'APPEL — Le certificateur, et à la main :
  `python3 tests/EPREUVES_DES_FICHES_DES_IDEES_Sam_26-12-2026.py <racine> [--saboter]`.
③ ENTRÉE — La racine d'un clone ; `--saboter`.
④ CONDITIONS D'ENTRÉE — Les programmes existent sous la racine. Le vrai catalogue est là : une épreuve, « vraie_ligne », en lit
  UNE ligne ; absent, elle rougit (R-732). Les vraies fiches ne sont PAS lues.
⑤ SORTIE — UNE valeur : 0 tout est vert (avec --saboter : et chaque sabotage a rougi l'épreuve qu'il vise) · 1 sinon.
⑥ TRAITEMENT — ① écrire dans un dossier jetable un petit catalogue de lignes INVENTÉES, ou d'une vraie ligne lue à l'instant (R-732) · ② jouer chaque
  cas · ③ avec --saboter, changer une ligne du programme, exiger que l'épreuve visée rougisse. Le lanceur est lancé pour de vrai,
  dans un autre processus, sur un dossier sans cours : il refuse ou s'arrête avant tout calcul.
⑦ UNITÉ — Des épreuves.
⑧ POURQUOI — Lignes inventées : la vraie liste change chaque jour, et une faute de frappe y arrêterait des livraisons sans rapport ;
  et ce fichier part au dépôt PUBLIC, où aucune ligne de donnees/ ne se publie (A-555, A-662 ; refus C8 du 29-12-2026).
⑨ CE QUI CLOCHE — La porte du séquenceur est éprouvée dans tests/EPREUVES_DU_SEQUENCEUR_Mer_23-12-2026.py (C23), le contrôle du soir
  dans tests/EPREUVES_DES_SOURCES_Ven_25-12-2026.py (fiche_incomplete), le lien idée-stratégie dans
  tests/EPREUVES_DU_CATALOGUE_DES_IDEES_Dim_20-12-2026.py (E20).
⑩ EFFET — Crée et efface des dossiers temporaires ; écrit à l'écran. Aucune stratégie n'est jouée.
⑪ TERMINAISON — Rend la main ; aucun appel réseau ; chaque lancement est borné à 120 s.
  [sort: oui]
"""
import contextlib
import csv
import io
import os
import shutil
import subprocess
import sys
import tempfile
import types

RACINE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else os.getcwd()
PROGRAMMES = os.path.join(RACINE, "programmes")
sys.path.insert(0, PROGRAMMES)
import CONTRATS_DES_FICHIERS as C  # noqa: E402

FICHES, LANCEUR = "TENIR_LES_FICHES_DES_IDEES.py", "LANCER_UNE_STRATEGIE.py"
CODE = {n: open(os.path.join(PROGRAMMES, n), encoding="utf-8").read() for n in (FICHES, LANCEUR)}
OUTIL = "tests/EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py"      # il porte `ecrire_dans_la_copie`, dont d'autres épreuves se servent
CODE_DE_L_OUTIL = open(os.path.join(RACINE, OUTIL), encoding="utf-8").read()
ANCIENNE, NEUVE = "CONNORS-RSI2-LIVRE", "ESSAI-NEUF"      # au registre le 26-12-2026 ; inventée
# DEUX LIGNES INVENTÉES, de la forme des vraies (un « ; » entre guillemets, des renvois séparés par « | ») : ce fichier est PUBLIC,
# une vraie ligne ne s'y écrit jamais (A-555, A-662) ; l'épreuve « vraie_ligne » en lit une. NEUVE s'y ajoute selon le cas.
CATALOGUE = """%s
C-104;L'idée inventée (essai ① · première);"Acheter quand la note inventée passe sous un seuil (1 ou 2) ; revendre quand elle repasse au-dessus.";Catégorie inventée;LE LIVRE INVENTÉ (1) — *ajoutée pour l'essai*;2026-01-01;donnée inventée;"moment inventé (le soir ; ou le lendemain)";signal par valeur;ETUDE0:1 | INVENTAIRE:120
C-308;La seconde idée inventée (CONNORS-RSI2-LIVRE);Acheter une baisse inventée.;Catégorie inventée;Source inventée, fiche C-104;2026-01-02;donnée inventée;moment inventé;signal par valeur;FICHE:CONNORS-RSI2-LIVRE
""" % ";".join(C.CATALOGUE_DES_IDEES_COLONNES)
UNE = CATALOGUE.replace("INVENTAIRE:120", "INVENTAIRE:120 | FICHE:" + NEUVE)
DEUX = UNE.replace("FICHE:CONNORS-RSI2-LIVRE\n", "FICHE:CONNORS-RSI2-LIVRE | FICHE:%s\n" % NEUVE)


def fiche(numero="C-104", titres=None, **corps):
    """Rend une fiche remplie ; `r3="…"` remplace le corps de la rubrique 3 ; `titres` remplace les titres. (rend: 1 ; sort: non)"""
    titres = titres or ["%d · %s" % x for x in enumerate(C.RUBRIQUES_D_UNE_FICHE, 1)]
    return "# %s · L'idée inventée\n" % numero + "".join(
        "\n## %s\n\n%s\n" % (t, corps.get("r%d" % i, "non dit")) for i, t in enumerate(titres, 1))


TITRES = ["%d · %s" % x for x in enumerate(C.RUBRIQUES_D_UNE_FICHE, 1)]
INVERSES = [TITRES[1], TITRES[0]] + TITRES[2:]


class Banc:
    """Un petit dépôt jetable, et le programme (peut-être saboté) chargé dessus. (sort: non)"""

    def __init__(self, code, catalogue=CATALOGUE, **fiches):
        """Écrit le catalogue (None : absent) et les fiches, `C_104=texte` → C-104.md. (rend: rien ; sort: non)"""
        self.code, self.d = code, tempfile.mkdtemp(prefix="epreuve_fiches_")
        self.m = types.ModuleType("fiches")
        self.m.__file__ = os.path.join(PROGRAMMES, FICHES)
        exec(compile(code[FICHES], FICHES, "exec"), self.m.__dict__)
        os.makedirs(os.path.join(self.d, "donnees"))
        if catalogue is not None:
            self.ecrire(C.CATALOGUE_DES_IDEES, catalogue)
        for nom, texte in fiches.items():
            self.ecrire("%s/%s.md" % (C.DOSSIER_DES_FICHES_DES_IDEES, nom.replace("_", "-")), texte)

    def ecrire(self, rel, texte):
        """Écrit un fichier du petit dépôt. (rend: rien ; sort: non)"""
        chemin = os.path.join(self.d, rel)
        os.makedirs(os.path.dirname(chemin), exist_ok=True)
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(texte)

    def commande(self, *mots):
        """Rend (code, écran) de la ligne de commande. (rend: 2 ; sort: non)"""
        ecran = io.StringIO()
        with contextlib.redirect_stdout(ecran):
            code = self.m.main(["x", self.d] + list(mots))
        return code, ecran.getvalue()

    def lancer(self, strategie):
        """Lance le vrai lanceur sur le petit dépôt ; rend (code, écran). (rend: 2 ; sort: non)"""
        dossier = os.path.join(self.d, "programmes")
        os.makedirs(dossier)
        for nom in os.listdir(PROGRAMMES):
            if nom.endswith(".py") and nom not in self.code:
                os.symlink(os.path.join(PROGRAMMES, nom), os.path.join(dossier, nom))
        for nom, texte in ((n, t) for n, t in self.code.items() if n != OUTIL):
            self.ecrire("programmes/" + nom, texte)
        if os.path.exists(os.path.join(RACINE, "emp.py")):
            os.symlink(os.path.join(RACINE, "emp.py"), os.path.join(self.d, "emp.py"))
        p = subprocess.run([sys.executable, "-B", os.path.join(dossier, LANCEUR), self.d, strategie, "E01", "--tranches=2"],
                           capture_output=True, text=True, timeout=120)
        return p.returncode, p.stdout + p.stderr


def constats(code, attendu, **fiches):
    """Vrai si le contrôle rend l'UNIQUE constat attendu (None : aucun). (rend: 1 ; sort: non)"""
    b = Banc(code, **fiches)
    vus = b.m.controler(b.d, {"C-104", "C-308"})
    return vus == [] if attendu is None else len(vus) == 1 and attendu in vus[0]


def le_modele(code):
    """Titre et source préremplis ; code 0 ; huit rubriques encore vides, code 1. (rend: 1 ; sort: non)"""
    b = Banc(code)
    c1, _e = b.commande("modele", "C-104")
    texte = open(b.m.chemin_de_la_fiche(b.d, "C-104"), encoding="utf-8").read()
    c2, ecran = b.commande("controler")
    return (c1 == 0 and texte.startswith("# C-104 · L'idée inventée (essai ①") and "LE LIVRE INVENTÉ" in texte.split("## 4")[1].split("## 5")[0]
            and c2 == 1 and ecran.count(" vide (") == len(C.RUBRIQUES_D_UNE_FICHE))


def vraie_ligne(code):
    """La première ligne bien formée du VRAI catalogue, lue à l'instant et jamais écrite ici : son modèle porte son nom, sa phrase
    et sa source. Une ligne abîmée est sautée ; aucun catalogue, ou aucune ligne : rouge (R-732, R-734). (rend: 1 ; sort: non)"""
    with open(os.path.join(RACINE, C.CATALOGUE_DES_IDEES), encoding="utf-8", newline="") as f:
        ligne = next((x for x in list(csv.reader(f, delimiter=";"))[1:]
                      if len(x) == len(C.CATALOGUE_DES_IDEES_COLONNES) and all(c.strip() for c in x)), None)
    if ligne is None:
        raise ValueError("aucune ligne bien formée au vrai catalogue")
    texte = io.StringIO()
    csv.writer(texte, delimiter=";", lineterminator="\n").writerows([C.CATALOGUE_DES_IDEES_COLONNES, ligne])
    idee, b = dict(zip(C.CATALOGUE_DES_IDEES_COLONNES, ligne)), Banc(code, texte.getvalue())
    c, _e = b.commande("modele", idee["numero"])
    if c != 0:
        return False
    rendu = open(b.m.chemin_de_la_fiche(b.d, idee["numero"]), encoding="utf-8").read()
    return (rendu.startswith("# %s · %s\n" % (idee["numero"], idee["idee"])) and idee["phrase_simple"] in rendu.split("## 2")[0]
            and idee["source"].rstrip(".") in rendu.split("## 4")[-1])


def modele_inconnu(code):
    """Un numéro hors du catalogue : code 2, rien d'écrit. (rend: 1 ; sort: non)"""
    b = Banc(code)
    c, ecran = b.commande("modele", "C-999")
    return c == 2 and "n'est pas au catalogue" in ecran and not os.path.exists(os.path.join(b.d, C.DOSSIER_DES_FICHES_DES_IDEES))


def modele_deja_la(code):
    """Une fiche déjà là : code 2, et elle ne change pas. (rend: 1 ; sort: non)"""
    b = Banc(code, C_104="travail long")
    c, _e = b.commande("modele", "C-104")
    return c == 2 and open(b.m.chemin_de_la_fiche(b.d, "C-104"), encoding="utf-8").read() == "travail long"


def porte(code, strategie, catalogue, *attendus, **fiches):
    """Vrai si le motif porte tous les textes attendus ; aucun attendu : le motif est vide. (rend: 1 ; sort: non)"""
    b = Banc(code, catalogue, **fiches)
    motif = b.m.motif_sans_fiche(b.d, strategie)
    return all(a in motif for a in attendus) if attendus else motif == ""


def catalogue_illisible(code):
    """Une stratégie nouvelle, pas de catalogue : une erreur, jamais « elle passe » (R-734). (rend: 1 ; sort: non)"""
    try:
        porte(code, NEUVE, None)
        return False
    except ValueError:
        return Banc(code, None).commande("controler")[0] == 2


def le_lanceur_refuse(code):
    """Le vrai lanceur : code 1, quoi faire, l'état écrit, et aucune étape commencée. (rend: 1 ; sort: non)"""
    b = Banc(code, UNE)
    c, ecran = b.lancer(NEUVE)
    etats = [open(os.path.join(d, f), encoding="utf-8").read() for d, _s, fs in os.walk(b.d) for f in fs if f == "ETAT_DU_LANCEUR.json"]
    return c == 1 and "modele C-104" in ecran and len(etats) == 1 and "ÉCHEC" in etats[0] and "la fiche de son idée" in etats[0]


def le_lanceur_laisse_passer(code, strategie, **fiches):
    """Le vrai lanceur va plus loin que la porte : il ne parle plus de fiche. (rend: 1 ; sort: non)"""
    c, ecran = Banc(code, UNE, **fiches).lancer(strategie)
    return c != 0 and "stratégie nouvelle" not in ecran and "CONTRÔLE IMPOSSIBLE" in ecran


def ecriture_par_lien(code):
    """L'outil qui pose une fiche, dans une copie dont donnees/ est fait de liens : le vrai catalogue ne bouge pas, la copie a le
    sien (défaut réel du 26-12-2026, 18h29 : le vrai catalogue remplacé par une ligne). (rend: 1 ; sort: non)"""
    d, m = tempfile.mkdtemp(), types.ModuleType("outil")
    m.__file__ = os.path.join(RACINE, OUTIL)
    exec(compile(code.get(OUTIL, CODE_DE_L_OUTIL), OUTIL, "exec"), m.__dict__)
    vrai, copie = os.path.join(d, "vrai"), os.path.join(d, "copie")
    os.makedirs(os.path.join(vrai, "donnees"))
    os.makedirs(os.path.join(copie, "donnees"))
    catalogue = os.path.join(vrai, C.CATALOGUE_DES_IDEES)
    with open(catalogue, "w", encoding="utf-8") as f:
        f.write(CATALOGUE)
    os.symlink(catalogue, os.path.join(copie, C.CATALOGUE_DES_IDEES))
    m.poser_la_fiche_de_l_idee(copie, NEUVE)
    lire = lambda p: open(p, encoding="utf-8").read()
    return lire(catalogue) == CATALOGUE and NEUVE in lire(os.path.join(copie, C.CATALOGUE_DES_IDEES))


def ecriture_par_dossier_lie(code):
    """Le dossier entier est un lien vers le vrai dépôt : l'outil refuse, et n'y crée rien. (rend: 1 ; sort: non)"""
    d, m = tempfile.mkdtemp(), types.ModuleType("outil")
    m.__file__ = os.path.join(RACINE, OUTIL)
    exec(compile(code.get(OUTIL, CODE_DE_L_OUTIL), OUTIL, "exec"), m.__dict__)
    vrai, copie = os.path.join(d, "vrai"), os.path.join(d, "copie")
    os.makedirs(vrai)
    os.makedirs(copie)
    os.symlink(vrai, os.path.join(copie, "echanges"))
    try:
        m.ecrire_dans_la_copie(copie, "echanges/neuf/C-01.md", "x")
        return False
    except ValueError:
        return os.listdir(vrai) == []


CAS = {
    "ecriture_par_lien": ecriture_par_lien,
    "ecriture_par_dossier_lie": ecriture_par_dossier_lie,
    "modele": le_modele,
    "vraie_ligne": vraie_ligne,
    "modele_inconnu": modele_inconnu,
    "modele_deja_la": modele_deja_la,
    "complete": lambda c: constats(c, None, C_104=fiche()),
    "aucune_fiche": lambda c: constats(c, None),
    "titre_manquant": lambda c: constats(c, "à revoir : ## 8", C_104=fiche(titres=TITRES[:-1])),
    "titres_inverses": lambda c: constats(c, "dans l'ordre", C_104=fiche(titres=INVERSES)),
    "titre_en_trop": lambda c: constats(c, "9 · Divers", C_104=fiche(titres=TITRES + ["9 · Divers"])),
    "rubrique_vide": lambda c: constats(c, "rubrique 5 vide", C_104=fiche(r5="")),
    "rubrique_tiret": lambda c: constats(c, "rubrique 5 vide", C_104=fiche(r5="—")),
    "reste_du_modele": lambda c: constats(c, "rubrique 3 vide", C_104=fiche(r3="Vendre.\n\nÀ REMPLIR : la nôtre")),
    "numero_autre": lambda c: constats(c, "première ligne", C_104=fiche("C-308")),
    "nom_hors_catalogue": lambda c: constats(c, "fiche C-999.md", C_999=fiche("C-999")),
    "porte_ancienne": lambda c: porte(c, ANCIENNE, None),
    "porte_sans_idee": lambda c: porte(c, NEUVE, CATALOGUE, "relier C-", NEUVE),
    "porte_sans_fiche": lambda c: porte(c, NEUVE, UNE, "modele C-104", "fiche absente"),
    "porte_incomplete": lambda c: porte(c, NEUVE, UNE, "rubrique 5 vide", C_104=fiche(r5="")),
    "porte_complete": lambda c: porte(c, NEUVE, UNE, C_104=fiche()),
    "porte_deux_idees": lambda c: porte(c, NEUVE, DEUX, C_308=fiche("C-308")),
    "catalogue_illisible": catalogue_illisible,
    "lanceur_refuse": le_lanceur_refuse,
    "lanceur_ancienne": lambda c: le_lanceur_laisse_passer(c, ANCIENNE),
    "lanceur_complete": lambda c: le_lanceur_laisse_passer(c, NEUVE, C_104=fiche()),
}
# (fichier, texte retiré, son remplaçant, l'épreuve qui doit rougir)
SABOTAGES = [
    (OUTIL, "    if os.path.islink(chemin):\n        os.remove(chemin)\n", "", "ecriture_par_lien"),
    (OUTIL, "raise ValueError(\"%s mène hors", "print(\"%s mène hors", "ecriture_par_dossier_lie"),
    (FICHES, 'connu = {1: idee["phrase_simple"], 4:', "connu = {1:", "modele"),
    (FICHES, '1: idee["phrase_simple"]', '1: idee["categorie"]', "vraie_ligne"),
    (FICHES, "    if idee is None:\n", '    idee = idee or {"idee": "", "phrase_simple": "", "date": "", "source": ""}\n    if False:\n', "modele_inconnu"),
    (FICHES, 'open(chemin, "x"', 'open(chemin, "w"', "modele_deja_la"),
    (FICHES, r'r"\w\w"', r'r"\w\w\w\w"', "complete"),
    (FICHES, "if os.path.isdir(dossier) else []", "", "aucune_fiche"),
    (FICHES, "if titres != voulus:", "if set(titres) - set(voulus):", "titre_manquant"),
    (FICHES, "if titres != voulus:", "if sorted(titres) != sorted(voulus):", "titres_inverses"),
    (FICHES, "if titres != voulus:", "if titres[:len(voulus)] != voulus:", "titre_en_trop"),
    (FICHES, r'not re.search(r"\w\w", dedans) or ', "", "rubrique_vide"),
    (FICHES, r'not re.search(r"\w\w", dedans)', "not dedans.strip()", "rubrique_tiret"),
    (FICHES, " or C.A_REMPLIR in dedans", "", "reste_du_modele"),
    (FICHES, 're.escape(numero), texte)', '"C-[0-9]+", texte)', "numero_autre"),
    (FICHES, ' or numero not in numeros:', ":", "nom_hors_catalogue"),
    (FICHES, "if strategie in C.STRATEGIES_D_AVANT_LA_FICHE:", "if False:", "porte_ancienne"),
    (FICHES, "    if not idees:\n        return (", "    if not idees:\n        return \"\" and (", "porte_sans_idee"),
    (FICHES, '        return ["fiche absente"]', "        return []", "porte_sans_fiche"),
    (FICHES, "if not all(fautes.values()):", 'if not any("fiche absente" in f for f in fautes.values()):', "porte_incomplete"),
    (FICHES, "if not all(fautes.values()):", "if False:", "porte_complete"),
    (FICHES, "if not all(fautes.values()):", "if not any(fautes.values()):", "porte_deux_idees"),
    (FICHES, "    if defauts:\n        raise", "    if False:\n        raise", "catalogue_illisible"),
    (LANCEUR, "    if sans_fiche:\n", "    if False:\n", "lanceur_refuse"),
    (LANCEUR, "FICHES.motif_sans_fiche(racine, sid)", 'FICHES.motif_sans_fiche(racine, sid + "-X")', "lanceur_ancienne"),
    (LANCEUR, "    if sans_fiche:\n", '    sans_fiche = sans_fiche or "stratégie nouvelle"\n    if sans_fiche:\n', "lanceur_complete"),
]


def eprouver(code, nom):
    """Rend « » si l'épreuve passe, sinon ce qui ne va pas ; les dossiers jetables sont effacés. (rend: 1 ; sort: non)"""
    garde = tempfile.tempdir
    tempfile.tempdir = tempfile.mkdtemp(prefix="epreuves_fiches_")
    try:
        return "" if CAS[nom](code) else "rendu inattendu"
    except Exception as e:  # noqa: BLE001 — une épreuve qui plante est une épreuve rouge
        return "%s : %s" % (type(e).__name__, e)
    finally:
        shutil.rmtree(tempfile.tempdir)
        tempfile.tempdir = garde


def principal():
    """Joue tout et rend le code de sortie. (rend: 1 ; sort: non)"""
    rates = {n: r for n, r in ((n, eprouver(CODE, n)) for n in CAS) if r}
    print("%d épreuves, %d rouge(s)" % (len(CAS), len(rates)))
    for n, r in rates.items():
        print("❌ %s : %s" % (n, r))
    if "--saboter" in sys.argv and rates:
        print("sabotages NON JOUÉS : une épreuve est déjà rouge")
    elif "--saboter" in sys.argv:
        muets = []
        for fichier, avant, apres, vise in SABOTAGES:
            texte = CODE.get(fichier, CODE_DE_L_OUTIL)
            if texte.count(avant) != 1 or not eprouver(dict(CODE, **{fichier: texte.replace(avant, apres)}), vise):
                muets.append("%s (%s)" % (vise, avant))
        jamais = sorted(set(CAS) - {s[3] for s in SABOTAGES})
        print("%d sabotages, %d muet(s) ; épreuves jamais sabotées : %s" % (len(SABOTAGES), len(muets), jamais or "aucune"))
        for x in muets:
            print("❌ sabotage non vu : " + x)
        rates.update(dict.fromkeys(muets + jamais, "sabotage"))
    return 1 if rates else 0


if __name__ == "__main__":
    sys.exit(principal())
