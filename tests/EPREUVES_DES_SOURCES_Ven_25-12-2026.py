#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_SOURCES — les épreuves de programmes/CONTROLER_LES_SOURCES.py, avec sabotages (R-779, A-1664).

① RÔLE — Prouver que chaque oubli et chaque défaut annoncé est vu, que la liste saine passe sans rien dire, et que chaque
  épreuve ROUGIT quand on retire ce qu'elle teste (R-731 : sinon c'est une décoration).
② CONTEXTE D'APPEL — Le certificateur, et à la main : `python3 tests/EPREUVES_DES_SOURCES_Ven_25-12-2026.py <racine> [--saboter]`.
③ ENTRÉE — La racine d'un clone ; `--saboter`.
④ CONDITIONS D'ENTRÉE — Les programmes existent sous la racine. La vraie liste n'est PAS lue : voir ⑧.
⑤ SORTIE — UNE valeur : 0 tout est vert (avec --saboter : et chaque sabotage a rougi l'épreuve qu'il vise) · 1 sinon.
⑥ TRAITEMENT — ① écrire dans un dossier jetable une petite liste et un petit catalogue, faits de VRAIES lignes recopiées et
  figées le 25-12-2026 (R-732), et fabriquer les fichiers que la liste cite ·
  ② pour chaque cas, abîmer une chose sur une vraie ligne, exiger le constat attendu ET aucun autre · ③ avec --saboter,
  neutraliser une ligne du programme, exiger que l'épreuve visée rougisse.
⑦ UNITÉ — Des épreuves.
⑧ POURQUOI — Exiger « aucun autre constat » attrape un contrôle qui crierait pour tout. Les lignes sont figées parce que la
  vraie liste s'écrit chaque jour sur la version officielle : une faute de frappe y rougissait 27 épreuves sur 29 et aurait
  arrêté des livraisons sans rapport (relecteur, 25-12-2026). La vraie liste se contrôle au radar du soir. On ne sabote que si
  tout est vert : une épreuve déjà rouge passerait pour un sabotage vu.
⑨ CE QUI CLOCHE — Le branchement au radar est éprouvé par la lecture de son texte et par un appel de la fonction seule,
  pas par un passage complet du radar.
⑩ EFFET — Crée et efface un dossier temporaire ; écrit à l'écran.
⑪ TERMINAISON — Rend la main ; aucun appel réseau.
  [sort: oui]
"""
import datetime
import os
import re
import shutil
import sys
import tempfile
import types

RACINE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else os.getcwd()
sys.path.insert(0, os.path.join(RACINE, "programmes"))
import CONTRATS_DES_FICHIERS as C  # noqa: E402

JOUR = datetime.date(2027, 1, 15)
CODE = open(os.path.join(RACINE, "programmes/CONTROLER_LES_SOURCES.py"), encoding="utf-8").read()


def lire(rel):
    """Rend le texte du fichier `rel` de la racine. (rend: 1 ; sort: non)"""
    with open(os.path.join(RACINE, rel), encoding="utf-8-sig", newline="") as f:
        return f.read()


# QUATRE VRAIES LIGNES de la liste et DEUX du catalogue, figées le 25-12-2026 ; numéros resserrés de 1 à 4 (S-083 → S-004).
LISTE = """# Rôle : liste d'épreuve, vraies lignes figées. Simulation uniquement, aucun ordre réel.
%s
S-001;X (Twitter), dont @Virginia01x;X;les deux;SUIVIE;"étude demandée : quels comptes donnent une information rapide ; premier article lu, peu de neuf";à chaque message envoyé par Jean-Luc;—;Jean-Luc, 24-12-2026;https://x.com/virginia01x/status/2134890916099883492
S-002;Connors & Alvarez, Short Term Trading Strategies That Work (2009);livres;stratégies;EXPLOITÉE;"acheté le 03-10-2026, 15 chapitres lus ; le RSI 2 jours est en cours de test avec la vente du livre (A-1656)";après le verdict du RSI 2 jours : les autres idées du livre (A-559);etudes/FICHES_CONNORS_CHAP01_INTRODUCTION_2026-10-09_23h46.md (et chapitres 2 à 15);Jean-Luc, 03-10-2026;—
S-003;Trading Automatique avec ProRealTime;livres;méthode;À EXAMINER;"déjà possédé par Jean-Luc (Kindle) ; aucune fiche de lecture trouvée au dépôt";quand on reprend ProRealTime;—;Jean-Luc, 03-10-2026;—
S-004;Origine inconnue;sources internes;stratégies;SUIVIE;"reçoit une idée dont la source n'est pas connue ; à rattacher dès qu'on la trouve";à chaque idée;—;règle R-779, 25-12-2026;—
""" % ";".join(C.SOURCES_COLONNES)
CITES = ("etudes/FICHES_CONNORS_CHAP01_INTRODUCTION_2026-10-09_23h46.md",)
CATALOGUE = """%s
C-51;MACD (IND-002);Acheter quand l'élan des moyennes (MACD) redevient positif (revente pas fixée).;Tournant;ÉTUDE 10;2026-08-23;cours journaliers d'une valeur;ouverture du lendemain;signal par valeur;FICHE:IND-002
C-308;Le RSI à 2 jours sous 5 dans une hausse (CONNORS-RSI2-LIVRE);"Acheter une forte baisse de deux jours dans une action qui monte ; revendre à la première clôture au-dessus de la moyenne des 5 dernières.";Repli dans une hausse;ÉTUDE 10, fiche C-103;2026-12-25;cours journaliers d'une valeur;ouverture du lendemain;signal par valeur;FICHE:CONNORS-RSI2-LIVRE
""" % ";".join(C.CATALOGUE_DES_IDEES_COLONNES)


def en_tete(texte, rattrapage="15-01-2027 09h00", revue="10-01-2027"):
    """Rend la liste avec ses deux lignes de date ; None retire la ligne. (rend: 1 ; sort: non)"""
    return "".join("# %s : %s\n" % (t, v) for t, v in (("Dernier rattrapage", rattrapage), ("Dernière revue", revue)) if v) + texte


def remplacer(texte, avant, apres):
    """Remplace la première occurrence ; lève si elle manque (une épreuve qui ne change rien ment). (rend: 1 ; sort: non)"""
    assert avant in texte, "épreuve inapplicable, texte absent : " + avant
    return texte.replace(avant, apres, 1)


def jouer(code, liste, catalogue=None, sans=None, fiche=None):
    """Joue `code` sur la petite liste, dans un dossier jetable, avec le texte `fiche` pour C-308 ; rend les constats, défauts puis oublis. (rend: 1 ; sort: non)"""
    d = tempfile.mkdtemp(prefix="epreuve_sources_")
    try:
        for rel in ("echanges", "donnees"):
            os.makedirs(os.path.join(d, rel))
        for rel in CITES:
            os.makedirs(os.path.join(d, os.path.dirname(rel)), exist_ok=True)
            open(os.path.join(d, rel), "w").close()
        for rel, t in ((C.LISTE_DES_SOURCES, liste), (C.CATALOGUE_DES_IDEES, catalogue or CATALOGUE)):
            if rel != sans:
                with open(os.path.join(d, rel), "w", encoding="utf-8", newline="") as f:
                    f.write(t)
        if fiche is not None:
            os.makedirs(os.path.join(d, C.DOSSIER_DES_FICHES_DES_IDEES))
            with open(os.path.join(d, C.DOSSIER_DES_FICHES_DES_IDEES, "C-308.md"), "w", encoding="utf-8") as f:
                f.write(fiche)
        m = types.ModuleType("sources")
        m.__file__ = "CONTROLER_LES_SOURCES.py"
        exec(compile(code, m.__file__, "exec"), m.__dict__)
        defauts, oublis = m.controler(d, JOUR)
        return defauts + oublis
    finally:
        shutil.rmtree(d)


BASE = en_tete(LISTE)
PREMIERE = next(x for x in BASE.splitlines() if x.startswith("S-002;"))      # une vraie ligne : le livre de Connors


def idee_neuve(source):
    """Rend le catalogue avec une idée de plus, entrée le 05-01-2027. (rend: 1 ; sort: non)"""
    return CATALOGUE + "C-999;essai;essai;Inclassable;%s;2027-01-05;cours;ouverture;autre;—\n" % source


def ligne(en_plus=False, **cases):
    """Rend la base où S-002 porte les cases données ; `en_plus` : S-002 reste, sa copie changée s'ajoute. (rend: 1 ; sort: non)"""
    import csv
    import io
    x = dict(zip(C.SOURCES_COLONNES, next(csv.reader([PREMIERE], delimiter=";"))))
    x.update(cases)
    b = io.StringIO()
    csv.writer(b, delimiter=";", lineterminator="").writerow([x[c] for c in C.SOURCES_COLONNES])
    return BASE + b.getvalue() + "\n" if en_plus else remplacer(BASE, PREMIERE, b.getvalue())


# nom → (ce qu'on joue, le morceau attendu dans l'UNIQUE constat ; None : aucun constat)
CAS = {
    "saine": (lambda c: jouer(c, BASE), None),
    "case_vide": (lambda c: jouer(c, ligne(lien=" ")), "case vide"),
    "case_en_trop": (lambda c: jouer(c, remplacer(BASE, PREMIERE, PREMIERE + ";x")), "case vide, en trop"),
    "numero_double": (lambda c: jouer(c, ligne(True, numero="S-003", nom="autre")), "numero en double"),
    "nom_double": (lambda c: jouer(c, ligne(nom="Origine inconnue")), "nom en double"),
    "numero_mal_forme": (lambda c: jouer(c, ligne(True, numero="S-2", nom="autre")), "numéro mal formé"),
    "ligne_disparue": (lambda c: jouer(c, remplacer(BASE, PREMIERE + "\n", "")), "S-002 manque"),
    "etat_inconnu": (lambda c: jouer(c, ligne(etat="PEUT-ÊTRE")), "état inconnu"),
    "famille_inconnue": (lambda c: jouer(c, ligne(type="réseau social")), "famille inconnue"),
    "fichier_absent": (lambda c: jouer(c, ligne(contenu="etudes/N_EXISTE_PAS.md")), "fichier absent"),
    "branche_non_verifiee": (lambda c: jouer(c, ligne(contenu="branche une-autre")), None),
    "rappel_passe": (lambda c: jouer(c, ligne(a_revoir="2027-01-14")), "devait être revue le 14-01-2027"),
    "rappel_forme_francaise": (lambda c: jouer(c, ligne(a_revoir="14-01-2027")), "devait être revue le 14-01-2027"),
    "rappel_du_jour": (lambda c: jouer(c, ligne(a_revoir="2027-01-15")), None),
    "rappel_ecartee": (lambda c: jouer(c, ligne(a_revoir="2027-01-14", etat="ÉCARTÉE")), None),
    "idee_vieille": (lambda c: jouer(c, ligne(pourquoi="lu ; IDÉE À VERSER (31-12-2026) : essai")), "attend le catalogue depuis le 31-12-2026"),
    "idee_recente": (lambda c: jouer(c, ligne(pourquoi="lu ; IDÉE À VERSER (01-01-2027) : essai")), None),
    "seconde_idee_vieille": (lambda c: jouer(c, ligne(pourquoi="IDÉE À VERSER (14-01-2027) : a ; IDÉE À VERSER (02-12-2026) : b")), "depuis le 02-12-2026"),
    "idee_sans_date": (lambda c: jouer(c, ligne(pourquoi="IDÉE À VERSER : essai")), "pas de date lisible"),
    "idee_sans_accent": (lambda c: jouer(c, ligne(pourquoi="lu ; Idées à verser (31-12-2026) : essai")), "attend le catalogue depuis le 31-12-2026"),
    "idee_autre_case": (lambda c: jouer(c, ligne(demande="IDÉE À VERSER (31-12-2026) : essai")), "attend le catalogue depuis le 31-12-2026"),
    "catalogue_sans_source": (lambda c: jouer(c, BASE, idee_neuve("un livre")), "idée C-999 : aucune source connue"),
    "catalogue_source_inconnue": (lambda c: jouer(c, BASE, idee_neuve("S-999")), "idée C-999 : aucune source connue"),
    "catalogue_avec_source": (lambda c: jouer(c, BASE, idee_neuve("S-002, 05-01-2027")), None),
    "rattrapage_vieux": (lambda c: jouer(c, en_tete(LISTE, rattrapage="11-01-2027")), "« Dernier rattrapage » date du 11-01-2027"),
    "rattrapage_limite": (lambda c: jouer(c, en_tete(LISTE, rattrapage="12-01-2027")), None),
    "rattrapage_absent": (lambda c: jouer(c, en_tete(LISTE, rattrapage=None)), "« Dernier rattrapage » : ligne absente"),
    "rattrapage_futur": (lambda c: jouer(c, en_tete(LISTE, rattrapage="16-01-2027")), "daté du futur"),
    "revue_vieille": (lambda c: jouer(c, en_tete(LISTE, revue="25-12-2026")), "« Dernière revue » date du 25-12-2026"),
    "fiche_incomplete": (lambda c: jouer(c, BASE, fiche="# C-308 · vide\n"), "fiche C-308 à reprendre"),
    "revue_limite": (lambda c: jouer(c, en_tete(LISTE, revue="26-12-2026")), None),
}
# sabotage : (texte retiré, son remplaçant, l'épreuve qui doit rougir)
SABOTAGES = [
    ("not all(case.strip() for case in x)", "False", "case_vide"),
    ("len(x) != len(col) or", "", "case_en_trop"),
    ("if n > 1:", "if n > 9:", "numero_double"),
    ('("numero", "nom")', '("numero",)', "nom_double"),
    ("if not NUMERO.fullmatch(num):", "if False:", "numero_mal_forme"),
    ('if s["etat"] not in C.ETATS_DES_SOURCES:', "if False:", "etat_inconnu"),
    ('if s["type"] not in C.FAMILLES_DES_SOURCES:', "if False:", "famille_inconnue"),
    ("not os.path.exists(os.path.join(racine, contenu))", "False", "fichier_absent"),
    ('and not contenu.startswith("branche ")', "", "branche_non_verifiee"),
    ("if rappel and rappel < jour", "if False", "rappel_passe"),
    ('("%d-%m-%Y", "%Y-%m-%d")', '("%Y-%m-%d",)', "rappel_forme_francaise"),
    ("rappel < jour", "rappel <= jour", "rappel_du_jour"),
    (' and s["etat"] != C.SOURCE_ECARTEE', "", "rappel_ecartee"),
    ("(jour - notee).days > IDEE_MAX", "False", "idee_vieille"),
    ("(jour - notee).days > IDEE_MAX", "(jour - notee).days >= IDEE_MAX", "idee_recente"),
    ('IDEE_A_VERSER.finditer(sans_accents(" ; ".join(s.values())))', 'list(IDEE_A_VERSER.finditer(sans_accents(" ; ".join(s.values()))))[:1]', "seconde_idee_vieille"),
    ('" ; ".join(s.values())', 's["pourquoi"]', "idee_autre_case"),
    ("if not unicodedata.combining(c)", "", "idee_sans_accent"),
    ("- rangs):", "- rangs)[:0]:", "ligne_disparue"),
    ("if notee is None:", "if notee is None and False:", "idee_sans_date"),
    ("if entree and entree > DERNIER_JOUR_SANS_NUMERO", "if False", "catalogue_sans_source"),
    ("connus.intersection(NUMERO.findall(x[rang[\"source\"]]))", "NUMERO.findall(x[rang[\"source\"]])", "catalogue_source_inconnue"),
    ("not connus.intersection", "True or connus.intersection", "catalogue_avec_source"),
    ("elif (jour - fait).days > limite:", "elif False:", "rattrapage_vieux"),
    ("elif (jour - fait).days > limite:", "elif (jour - fait).days >= limite:", "rattrapage_limite"),
    ("if fait is None:", "if False:", "rattrapage_absent"),
    ("elif fait > jour:", "elif False:", "rattrapage_futur"),
    (', ("Dernière revue", REVUE_MAX)', "", "revue_vieille"),
    ("REVUE_MAX = 20", "REVUE_MAX = 19", "revue_limite"),
    ("    oublis += FICHES.controler(", "    FICHES.controler(", "fiche_incomplete"),
]


def eprouver(code, nom):
    """Rend « » si l'épreuve passe, sinon ce qui ne va pas. (rend: 1 ; sort: non)"""
    joue, attendu = CAS[nom]
    try:
        vus = joue(code)
    except Exception as e:
        return "%s : %s" % (type(e).__name__, e)
    if attendu is None:
        return "" if not vus else "constats inattendus : %s" % vus[:3]
    return "" if len(vus) == 1 and attendu in vus[0] else "attendu « %s » seul, vu %s" % (attendu, vus[:3])


def impossible():
    """Un fichier absent, puis des colonnes fausses, doivent lever et non rendre « rien à dire » (R-734). (rend: 1 ; sort: non)"""
    for quoi, essai in (("liste absente", lambda: jouer(CODE, BASE, sans=C.LISTE_DES_SOURCES)),
                        ("catalogue absent", lambda: jouer(CODE, BASE, sans=C.CATALOGUE_DES_IDEES)),
                        ("colonnes", lambda: jouer(CODE, remplacer(BASE, "numero;nom;", "numero;titre;")))):
        try:
            essai()
            return "%s : aucune erreur levée" % quoi
        except (OSError, ValueError):
            pass
    return ""


def radar():
    """Le maillon du radar : appelé une fois ; ✅ si rien, ⚠️ sinon, ⚠️ « IMPOSSIBLE » si le contrôle tombe. (rend: 1 ; sort: non)"""
    texte = lire("programmes/audit_ecosysteme.py")
    corps = re.search(r"^def _maillon_des_sources\(\):\n.*?(?=^\S)", texte, re.S | re.M)
    if not corps or len(re.findall(r"^_maillon_des_sources\(\)$", texte, re.M)) != 1:
        return "le maillon n'est pas appelé une fois et une seule"
    for rendu, attendu in ((([], []), [True]), ((["d"], ["o"]), [False, False]), (None, [False])):
        vus = []
        faux = types.ModuleType("CONTROLER_LES_SOURCES")
        faux.controler = lambda _p, r=rendu: r
        garde, sys.modules["CONTROLER_LES_SOURCES"] = sys.modules.get("CONTROLER_LES_SOURCES"), faux
        ns = {"os": os, "sys": sys, "PROJ": "x", "chemin_du_code": lambda n: os.path.join(RACINE, "programmes", n),
              "check": lambda m, ok, a, b, critique=False: vus.append((ok, critique, a or b))}
        try:
            exec(corps.group(0), ns)
            ns["_maillon_des_sources"]()
        finally:
            sys.modules.pop("CONTROLER_LES_SOURCES")
            if garde:
                sys.modules["CONTROLER_LES_SOURCES"] = garde
        if [v[0] for v in vus] != attendu or any(v[1] for v in vus) or not all(v[2] for v in vus):
            return "pour %s, le radar écrit %s" % (rendu, vus)
        if rendu is None and "IMPOSSIBLE" not in vus[0][2]:
            return "un contrôle tombé ne se dit pas"
    return ""


def principal():
    """Joue tout et rend le code de sortie. (rend: 1 ; sort: non)"""
    rates = {n: r for n, r in ([(n, eprouver(CODE, n)) for n in CAS] + [("impossible", impossible()), ("radar", radar())]) if r}
    print("%d épreuves, %d rouge(s)" % (len(CAS) + 2, len(rates)))
    for n, r in rates.items():
        print("❌ %s : %s" % (n, r))
    if "--saboter" in sys.argv and rates:
        print("sabotages NON JOUÉS : une épreuve est déjà rouge")
    elif "--saboter" in sys.argv:
        muets = []
        for avant, apres, vise in SABOTAGES:
            if CODE.count(avant) < 1 or not eprouver(CODE.replace(avant, apres), vise):
                muets.append("%s (%s)" % (vise, avant))
        jamais = set(CAS) - {s[2] for s in SABOTAGES} - {"saine"}
        print("%d sabotages, %d muet(s) ; épreuves jamais sabotées : %s" % (len(SABOTAGES), len(muets), sorted(jamais) or "aucune"))
        for x in muets:
            print("❌ sabotage non vu : " + x)
        rates.update(dict.fromkeys(muets + sorted(jamais), "sabotage"))
    return 1 if rates else 0


if __name__ == "__main__":
    sys.exit(principal())
