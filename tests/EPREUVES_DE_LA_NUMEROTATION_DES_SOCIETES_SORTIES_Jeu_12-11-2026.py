#!/usr/bin/env python3
"""ÉPREUVES DE LA NUMÉROTATION DES SOCIÉTÉS SORTIES — Plan V7, E2a tour 3 (12-11-2026). SIMULATION UNIQUEMENT.

① RÔLE — Éprouver etudes/outils/NUMEROTER_LES_SOCIETES_SORTIES.py, et, avec --saboter,
  vérifier que chaque garde retirée fait tomber au moins un cas.
② CONTEXTE D'APPEL — `python3 -I <ce fichier> <racine> [--saboter]`, à la main ou par le relais des séries.
③ ENTRÉE — La racine du dépôt (le programme éprouvé, LIRE_LES_COURS et les vraies tables y sont lus, jamais écrits).
④ CONDITIONS D'ENTRÉE — Les tables existent. N1, N3, N7 et N9 partent des tables D'AVANT la numérotation,
  RECONSTRUITES depuis les tables vivantes par `tables_d_origine` (lignes d'identité de numéro ≥ PREMIER_NUMERO
  retirées, leurs mnémoniques ramenés à leur ISIN dans la liste des taxes) : aucune dépendance à git, l'épreuve tourne
  aussi dans une copie sans .git (le rejeu du contrôle de livraison).
⑤ SORTIE — Le code de sortie : 0 si tous les cas passent (et, avec --saboter, si chaque sabotage mord) ; 1 sinon ;
  2 si un sabotage ne s'applique plus. [rend: 1]
⑥ TRAITEMENT — N1 vraie ligne (Alcatel, FR0000130007 : ALU, 2000-01-03 → 2016-01-06, numéro ≥ 41 ; 40 lignes,
  39 numéros) · N2 Alstom : ses deux codes ont le même numéro · N3 la vraie liste des taxes : 18 cases par année remplacées,
  plus aucun ISIN en deuxième colonne, toute autre ligne identique à l'octet, fins de ligne gardées · N4 un passage
  encore ouvert est refusé · N5 un mnémonique sourcé déjà porté par une autre société est refusé · N6 un ISIN de la
  liste sans mnémonique, ou avec deux, est refusé · N7 écriture sur une copie minimale : code 0, puis relancé « rien à
  faire », code 0 · N8 une table dont le plus grand numéro est 5 commence quand même à 41 · N9 le programme appliqué
  aux tables reconstruites redonne, à l'octet, les tables vivantes (si elles portent déjà les numéros) · N10 (14-11-2026,
  QE) la garde d'après écriture (`ecart_du_rendu`) admet un mnémonique ajouté par une ligne écrite (UG), refuse un
  ajout non écrit, des années prêtées à une société déjà lue (celles d'UG à STLAP) et un mnémonique perdu.
⑦ UNITÉ — Des codes de sortie.
⑧ POURQUOI — R-731 (tout code écrit passe des épreuves sabotées) ; R-732 (un cas vient d'une vraie ligne : N1, N3).
⑨ CE QUI CLOCHE — La branche « garde levée → fichiers remis à l'identique » n'est pas éprouvée de bout en bout : N10
  éprouve la garde seule, sur des rendus construits. · La reconstruction suppose que les numéros ≥ 41 ne viennent que de ce programme : une ligne
  ajoutée à la main sous un tel numéro serait retirée à tort, et N9 rougirait.
⑩ EFFET — Des dossiers jetables, effacés à la fin.
⑪ TERMINAISON — Rend la main ; sort par sys.exit. Le lancement de N7 est borné à 120 secondes. [sort: oui]
"""
import csv
import importlib.util
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile

RACINE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.getcwd()
# etudes/outils/ depuis le 15-11-2026 (dossier gardé par le circuit ; ses tables restent au dossier daté, que le
# programme lit dans DOSSIER_DES_TABLES)
OUTIL = os.path.join(RACINE, "etudes", "outils", "NUMEROTER_LES_SOCIETES_SORTIES.py")
sys.path.insert(0, os.path.join(RACINE, "programmes"))
import LIRE_LES_COURS as LECTEUR  # noqa: E402

SABOTAGES = {
    "S1_passage_ouvert_admis": [('        if not p["derniere_seance"]:\n', "        if False:\n")],
    "S2_mnemonique_double_admis": [("        if m and pris.setdefault(mnemo, n) != n:\n", "        if False:\n")],
    "S3_deux_mnemoniques_admis": [("            if len(m) != 1:\n", "            if not m:\n")],
    "S4_taxe_non_remplacee": [("                cases[1] = next(iter(m))\n", "                pass\n")],
    "S5_meme_societe_ignoree": [('        cible = autre if autre in sejours else code\n', "        cible = code\n")],
    "S6_fin_de_ligne_perdue": [("        fin = ligne[len(corps):]\n", '        fin = "\\n"\n')],
    "S7_premier_numero_ignore": [(" + [PREMIER_NUMERO - 1]", "")],
    # tour 4 (D2) : le nom corrigé ignoré, le libellé bnains tronqué revient (N9 doit rougir)
    "S8_nom_corrige_ignore": [('        nom = nm["nom"] if nm else libelle[code]\n', "        nom = libelle[code]\n")],
    # 14-11-2026 (QE, A-713 ①) : la garde d'après écriture, une dent par moitié, et la garde d'avant QE (N7 doit rougir)
    "S9_garde_d_avant_qe_rendu_egal": [("    changes = sorted(m for m in avant if apres.get(m) != avant[m])\n",
                                        "    changes = [] if apres == avant else ['rendu entier']\n")],
    "S10_mnemoniques_deja_lus_non_gardes": [("    changes = sorted(m for m in avant if apres.get(m) != avant[m])\n",
                                             "    changes = []\n")],
    "S11_mnemoniques_nouveaux_non_gardes": [('    inattendus = sorted(set(apres) - set(avant) - {r["mnemonique"] for r in nouvelles})\n',
                                             "    inattendus = []\n")],
}



def sans_les_cles_de_lecture(octets):
    """Rend la table des identités vivante telle que le programme l'a écrite, avant la pose des clés de lecture.

    ① RÔLE — Retirer de la table VIVANTE ce qui y a été ajouté à la main APRÈS le programme : les clés de lecture
      SORTIE<numéro> du lot UNIVERS (02-12-2026), pour que N9 compare le programme à ce qu'il a lui-même écrit.
    ② CONTEXTE D'APPEL — N9 de `epreuves`, une fois.
    ③ ENTRÉE — `octets` : le contenu de donnees/sources_indice/IDENTITES_DES_SOCIETES.csv.
    ④ CONDITIONS D'ENTRÉE — Du texte UTF-8, en-tête du contrat IDENTITES_DES_SOCIETES (mnemonique 6e, preuve 8e).
    ⑤ SORTIE — UNE valeur : les octets, chaque ligne dont le mnémonique vaut exactement « SORTIE » suivi de SON numéro
      ramenée à « non trouvé », la note de pose retirée de sa preuve ; les autres lignes intactes. [rend: 1]
    ⑥ TRAITEMENT — Lire chaque ligne au module csv ; reconnaître la clé par PROPRIÉTÉ (« SORTIE » + le numéro de la
      ligne), jamais par une liste ; couper la preuve à la note « ; CLÉ DE LECTURE SORTIE » ; réécrire.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — B1 d'A-829, A-780 (lot UNIVERS, délégation A-1160) : 19 sociétés sorties sans mnémonique sourcé ont
      reçu une clé de lecture pour verser leurs barres N3 ; le programme de numérotation, lui, écrit « non trouvé ».
      Comme TechnipFMC numérotée après coup (même cas, ci-dessous), l'ajout manuel ne doit pas faire mentir N9.
    ⑨ CE QUI CLOCHE — Une clé SORTIE<n> posée sur une AUTRE société que n n'est pas ramenée : N9 rougit, c'est voulu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    sortie = io.StringIO()
    w = csv.writer(sortie, lineterminator="\n")
    for i, x in enumerate(csv.reader(octets.decode("utf-8-sig").splitlines())):
        if i and len(x) > 7 and x[5] == "SORTIE" + x[0]:
            x[5] = "non trouvé"
            x[7] = x[7].split(" ; CLÉ DE LECTURE SORTIE")[0]
        w.writerow(x)
    return sortie.getvalue().encode("utf-8")

def charger(chemin):
    """Charge le programme éprouvé comme module.

    ① RÔLE — Import par chemin. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — `chemin`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — — ⑧ POURQUOI — éprouver une
    copie sabotée sans toucher l'original. ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    spec = importlib.util.spec_from_file_location("numeroter_eprouve", chemin)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


F_ID = "donnees/sources_indice/IDENTITES_DES_SOCIETES.csv"
F_TTF = "donnees/VALEURS_TTF.csv"


def tables_d_origine(premier):
    """Reconstruit les deux tables d'avant la numérotation, depuis les tables vivantes.

    ① RÔLE — Donner à N1, N3, N7 et N9 les vraies lignes d'origine sans git.
    ② CONTEXTE D'APPEL — `tour`.
    ③ ENTRÉE — `premier` : le premier numéro attribué par le programme (son PREMIER_NUMERO).
    ④ CONDITIONS D'ENTRÉE — Les deux tables vivantes existent.
    ⑤ SORTIE — DEUX valeurs : les octets des identités d'origine, ceux de la liste des taxes d'origine. [rend: 2]
    ⑥ TRAITEMENT — ① identités : retirer chaque ligne dont le numéro est ≥ `premier`, octets des autres lignes gardés ·
      ② taxes : dans chaque ligne dont la deuxième case est le mnémonique (hors « non trouvé ») d'une ligne retirée,
      remettre l'ISIN de cette ligne ; fins de ligne gardées.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le contrôle de livraison rejoue l'épreuve dans une copie SANS .git : la version précédente, qui lisait
      les tables d'origine par `git show`, y tombait (12-11-2026).
    ⑨ CE QUI CLOCHE — Fiche en tête, ⑨.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    import csv
    ident = open(os.path.join(RACINE, F_ID), "rb").read().decode("utf-8")
    gardees, isin_de = [], {}
    for ligne in ident.splitlines(keepends=True):
        r = next(csv.reader([ligne]), [])
        if r and r[0].isdigit() and int(r[0]) >= premier:
            if r[5] and r[5] != "non trouvé":
                isin_de[r[5]] = r[6]
            continue
        gardees.append(ligne)
    sortie = []
    for ligne in open(os.path.join(RACINE, F_TTF), "rb").read().decode("utf-8").splitlines(keepends=True):
        c = ligne.split(",", 2)
        if len(c) == 3 and not ligne.startswith("#") and c[1] in isin_de:
            c[1] = isin_de[c[1]]
            ligne = ",".join(c)
        sortie.append(ligne)
    return "".join(gardees).encode("utf-8"), "".join(sortie).encode("utf-8")


def lignes_csv(octets):
    """Lit des octets CSV en lignes-dictionnaires. ① RÔLE — aide. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — octets.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste. [rend: 1] ⑥ TRAITEMENT — csv.DictReader.
    ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    import csv
    import io
    return list(csv.DictReader(io.StringIO(octets.decode("utf-8-sig"))))


def tour(outil):
    """Joue N1 à N9 sur le programme `outil` ; rend la liste des cas faux.

    ① RÔLE — Un tour. ② CONTEXTE D'APPEL — `main`, tel quel puis par sabotage. ③ ENTRÉE — chemin du programme.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : liste de noms de cas faux. [rend: 1] ⑥ TRAITEMENT — fiche en
    tête, ⑥. ⑦ UNITÉ — — ⑧ POURQUOI — fiche en tête. ⑨ CE QUI CLOCHE — fiche en tête. ⑩ EFFET — dossier jetable.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    faux = []
    T = charger(outil)
    ok = LECTEUR.isin_valide
    o_id, o_ttf = tables_d_origine(T.PREMIER_NUMERO)
    ident = lignes_csv(o_id)
    passages = lignes_csv(open(os.path.join(RACINE, LECTEUR.PASSAGES), "rb").read())
    mnemos = {r["isin"]: r for r in lignes_csv(open(T.MNEMOS, "rb").read())}
    groupes = {r["isin"]: r for r in lignes_csv(open(T.GROUPES, "rb").read())}
    nouv, refus = T.plan_des_numeros(ident, passages, mnemos, groupes, ok)
    alc = [r for r in nouv if r["isin"] == "FR0000130007"]
    # 40 lignes et 39 numéros depuis le 14-11-2026 (QE2 tour 2, D3 : TechnipFMC, GB00BDSFG982, coupée de Technip)
    if refus or len(nouv) != 40 or len({r["numero"] for r in nouv}) != 39 or len(alc) != 1 \
            or (alc[0]["mnemonique"], alc[0]["debut"], alc[0]["fin"]) != ("ALU", "2000-01-03", "2016-01-06") \
            or int(alc[0]["numero"]) < 41:
        faux.append("N1")
    alst = {r["numero"] for r in nouv if r["isin"] in ("FR0000120198", "FR0010220475")}
    if len(alst) != 1:
        faux.append("N2")
    ttf = o_ttf
    sortie, n, r3 = T.ramener_la_taxe(ttf, ident + nouv, ok)
    a, b = ttf.split(b"\n"), sortie.split(b"\n")
    autres_egales = len(a) == len(b) and all(x == y for x, y in zip(a, b) if not any(ok(c) for c in x.decode().split(",")[1:2]))
    reste = [l for l in sortie.decode().splitlines() if ok((l.split(",") + ["", ""])[1])]
    fins = [x.endswith(b"\r") for x in a] == [y.endswith(b"\r") for y in b]
    # LE COMPTE ATTENDU (28-12-2026) ne se fige plus : la liste gagne une année par an (216 cases en 2012-2023, 270 après
    # 60b0a7842, 288 avec 2027). Il vient des 18 sociétés sorties au mnémonique sourcé (commit 9231af45c), présentes à
    # CHAQUE année de la liste sans trou depuis 2012, comptées ici sans le programme.
    par_an = {}
    for l in ttf.decode("utf-8").splitlines():
        c = l.split(",")
        if c[0].isdigit() and len(c) > 1:
            par_an[int(c[0])] = par_an.get(int(c[0]), 0) + bool(re.fullmatch(r"[A-Z]{2}[A-Z0-9]{9}[0-9]", c[1]))
    if set(par_an) != set(range(2012, max(par_an) + 1)) or set(par_an.values()) != {18}:
        faux.append("N3 (liste des taxes : 18 sociétés sorties par an attendues, lu %s)" % par_an)
    if r3 or n != 18 * len(par_an) or reste or not autres_egales or not fins:
        faux.append("N3")
    base_id = [{"numero": "1", "societe": "A", "debut": "", "fin": "", "nom_cote": "A", "mnemonique": "AA",
                "isin": "FR0000120404", "preuve": "", "etat": ""}]
    p_ouvert = [{"isin_bnains": "FR0000130007", "libelle_bnains": "X", "premiere_seance": "2000-01-03",
                 "derniere_seance": ""}]
    if not T.plan_des_numeros(base_id, p_ouvert, {}, {}, ok)[1]:
        faux.append("N4")
    p_ferme = [dict(p_ouvert[0], derniere_seance="2001-01-03")]
    m_double = {"FR0000130007": {"isin": "FR0000130007", "mnemonique": "AA", "source": "s", "citation": "c",
                                 "lu_le": "d"}}
    if not T.plan_des_numeros(base_id, p_ferme, m_double, {}, ok)[1]:
        faux.append("N5")
    sans = "annee,mnemonique,nom_usuel\r\n2012,FR0000130007,X\r\n".encode()
    deux = base_id + [dict(base_id[0], numero="2", isin="FR0000130007", mnemonique="B1"),
                      dict(base_id[0], numero="2", isin="FR0000130007", mnemonique="B2")]
    if not T.ramener_la_taxe(sans, base_id, ok)[2] or not T.ramener_la_taxe(sans, deux, ok)[2]:
        faux.append("N6")
    cinq = [dict(base_id[0], numero="5")]
    n8 = T.plan_des_numeros(cinq, p_ferme, {}, {}, ok)[0]
    if not n8 or n8[0]["numero"] != "41":
        faux.append("N8")
    d = tempfile.mkdtemp(prefix="E2a_num_")
    try:
        for rel in ("programmes/LIRE_LES_COURS.py", "programmes/CONTRATS_DES_FICHIERS.py", LECTEUR.PASSAGES):
            os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
            shutil.copy(os.path.join(RACINE, rel), os.path.join(d, rel))
        open(os.path.join(d, F_ID), "wb").write(o_id)
        open(os.path.join(d, F_TTF), "wb").write(o_ttf)
        for rel in os.listdir(os.path.join(RACINE, "programmes")):     # les modules que les deux lecteurs importent
            if rel.endswith(".py") and not os.path.exists(os.path.join(d, "programmes", rel)):
                shutil.copy(os.path.join(RACINE, "programmes", rel), os.path.join(d, "programmes", rel))
        k1 = subprocess.run([sys.executable, "-I", outil, d, "--ecrire"], capture_output=True, text=True, timeout=120)
        k2 = subprocess.run([sys.executable, "-I", outil, d, "--ecrire"], capture_output=True, text=True, timeout=120)
        if k1.returncode != 0 or "FINI écrit" not in k1.stdout or k2.returncode != 0 or "rien à faire" not in k2.stdout:
            faux.append(f"N7 ({k1.returncode}, {k2.returncode} : {(k1.stdout + k1.stderr)[-200:]!r})")
        vivant_id = open(os.path.join(RACINE, F_ID), "rb").read()
        # N9 depuis le 14-11-2026 (QE2 tour 2) : une société numérotée APRÈS le premier passage du programme (TechnipFMC,
        # 79) prend, rejouée d'un seul coup, la place que lui donne l'ordre des séances, et décale les numéros suivants ;
        # une société garde son numéro (I-7). N9 compare donc les lignes par code ISIN, numéro mis à part, puis exige
        # autant de numéros distincts — l'octet près reste exigé pour la liste des taxes.
        par_isin = lambda b: sorted([x[1:] for x in csv.reader(b.decode("utf-8-sig").splitlines()[1:]) if x])
        if vivant_id != o_id and (par_isin(open(os.path.join(d, F_ID), "rb").read()) != par_isin(sans_les_cles_de_lecture(vivant_id))
                                  or len({x[0] for x in csv.reader(open(os.path.join(d, F_ID), encoding="utf-8-sig").read().splitlines()[1:]) if x})
                                  != len({x[0] for x in csv.reader(vivant_id.decode("utf-8-sig").splitlines()[1:]) if x})
                                  or open(os.path.join(d, F_TTF), "rb").read() != open(os.path.join(RACINE, F_TTF), "rb").read()):
            faux.append("N9 (le programme appliqué aux tables reconstruites ne redonne pas les tables vivantes)")
    finally:
        shutil.rmtree(d, ignore_errors=True)
    # N10 (14-11-2026, QE) : la garde d'après écriture, sur des rendus construits ; UG (Peugeot S.A.) et STLAP sont de
    # vrais mnémoniques, leurs passages lus dans le rendu réel du lecteur
    vrai = LECTEUR.lire_les_passages(RACINE)
    if "UG" in vrai and "STLAP" in vrai:
        sans_ug = {m: p for m, p in vrai.items() if m != "UG"}
        prete = dict(vrai, STLAP=sorted(vrai["STLAP"] + vrai["UG"]))
        attendus = [T.ecart_du_rendu(sans_ug, vrai, [{"mnemonique": "UG"}]) is None,        # ajout écrit : admis
                    T.ecart_du_rendu(sans_ug, vrai, [{"mnemonique": "XX"}]) is not None,    # ajout non écrit : refusé
                    T.ecart_du_rendu(vrai, prete, []) is not None,                           # années prêtées : refusé
                    T.ecart_du_rendu(vrai, sans_ug, []) is not None]                         # mnémonique perdu : refusé
        if not all(attendus):
            faux.append(f"N10 (garde d'après écriture : {attendus})")
    else:
        faux.append("N10 (UG ou STLAP absent du rendu du lecteur : prémisse fausse)")
    return faux


def main():
    """Tel quel, puis chaque sabotage dans une copie. ① RÔLE — fiche en tête. ② CONTEXTE D'APPEL — ligne de commande.
    ③ ENTRÉE — sys.argv. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — fiche
    en tête. ⑦ UNITÉ — — ⑧ POURQUOI — fiche en tête. ⑨ CE QUI CLOCHE — — ⑩ EFFET — dossiers jetables.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    faux = tour(OUTIL)
    print("Z0 programme tel quel : " + ("N1 à N9 conformes" if not faux else "FAUX " + ", ".join(faux)))
    code = 1 if faux else 0
    if "--saboter" in sys.argv:
        texte = open(OUTIL, encoding="utf-8").read()
        for nom, remplacements in SABOTAGES.items():
            t = texte
            for cible, rempl in remplacements:
                if t.count(cible) != 1:
                    print(f"{nom} NE S'APPLIQUE PLUS : texte cible trouvé {t.count(cible)} fois")
                    return 2
                t = t.replace(cible, rempl)
            d = tempfile.mkdtemp(prefix="E2a_sab_")
            try:
                # la copie sabotée reprend la disposition du dépôt (15-11-2026) : le programme sous etudes/outils/,
                # ses tables sous son DOSSIER_DES_TABLES, qu'il retrouve depuis son propre emplacement
                copie = os.path.join(d, "etudes", "outils", os.path.basename(OUTIL))
                os.makedirs(os.path.dirname(copie))
                open(copie, "w", encoding="utf-8").write(t)
                tables = charger(OUTIL).DOSSIER_DES_TABLES
                os.makedirs(os.path.join(d, tables))
                for f in ("MNEMONIQUES_DES_SOCIETES_SORTIES.csv", "ISIN_D_UNE_MEME_SOCIETE.csv",
                          "NOMS_DES_SOCIETES_SORTIES.csv"):
                    shutil.copy(os.path.join(RACINE, tables, f), os.path.join(d, tables, f))
                tombes = tour(copie)
            finally:
                shutil.rmtree(d, ignore_errors=True)
            print(f"{nom} {'mord' if tombes else 'NE MORD PAS'} : {tombes}")
            code = code or (0 if tombes else 1)
        print("VERDICT : " + ("tout est conforme" if code == 0 else "NON CONFORME"))
    sys.exit(code)


if __name__ == "__main__":
    main()
