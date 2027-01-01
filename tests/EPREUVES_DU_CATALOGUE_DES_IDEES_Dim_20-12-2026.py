#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_CATALOGUE_DES_IDEES — les épreuves de programmes/TENIR_LE_CATALOGUE_DES_IDEES.py, avec sabotages.

① RÔLE — Prouver que le programme du catalogue fait ce que la décision n°24 du 31-10-2026 et la décision de 23h09 du
  20-12-2026 demandent : stations déduites, listes fermées, doublon refusé, saut de station vu, phrase simple jamais
  vide, numéro donné par programme, code non nul quand les verdicts ne sont pas lus (R-734) ; depuis le 23-12-2026
  (BACKLOG A-1644), qu'aucune idée ne se perd dans la liste par catégorie demandée par Jean-Luc : catégorie obligatoire,
  répétition qui renvoie à une vraie idée, étape en mots simples, ligne impossible à ranger nommée ; et que chaque épreuve
  ROUGIT quand on retire ce qu'elle teste (R-731 : une épreuve qui reste verte sans ce qu'elle teste est une
  décoration).
② CONTEXTE D'APPEL — À la main : `python3 tests/EPREUVES_DU_CATALOGUE_DES_IDEES_Dim_20-12-2026.py <racine> [--saboter]`.
③ ENTRÉE — La racine d'un clone ; tout se joue sur une COPIE jetable des fichiers nécessaires (les programmes du
  circuit écrivent).
④ CONDITIONS D'ENTRÉE — Le catalogue, le registre des stratégies, le REGISTRE des règles, l'épreuve de R-513, le
  tableau des films existent sous la racine.
⑤ SORTIE — UNE valeur, le code de sortie : sans option, 0 si toutes les épreuves passent, 1 sinon ; avec --saboter, 0
  si CHAQUE sabotage fait rougir au moins une épreuve et que la version saine est verte, 1 sinon ; 2 si la copie n'a
  pas pu se faire (R-734).
⑥ TRAITEMENT — ① copier · ② jouer les épreuves E1 à E20 · ③ avec --saboter : pour chaque sabotage, remplacer une
  fonction du module chargé, rejouer, exiger un rouge, rétablir.
⑦ UNITÉ — Des épreuves.
⑧ POURQUOI — R-731, R-732 (au moins un cas tiré d'une VRAIE ligne : C-01, C-61, C-119 du catalogue réel), R-734.
⑨ CE QUI CLOCHE — La lecture réelle du registre des essais (réseau) n'est pas jouée : les verdicts sont fournis à la
  main à `verdicts_par_fiche` (E6). Le sens des phrases simples n'est pas éprouvé (seule leur présence l'est).
⑩ EFFET — Crée et efface un dossier temporaire à lui ; écrit à l'écran.
⑪ TERMINAISON — Rend la main ; aucun appel réseau.
  [sort: oui]
"""
import collections
import contextlib
import importlib
import io
import os
import re
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "programmes"))
from CONTRATS_DES_FICHIERS import REGISTRE_DES_STRATEGIES  # noqa: E402  le registre se nomme au contrat (R-708)
sys.path.pop(0)

A_COPIER = ("programmes", "tests/EPREUVE_UNE_STATION_PAR_FICHE_Mer_04-11-2026.py", "gouvernance/REGISTRE_REGLES.md",
            REGISTRE_DES_STRATEGIES, "donnees/CATALOGUE_DES_IDEES.csv",
            "etudes/IDEES_VIDEOS_INSTAGRAM/idees_videos.csv")


def copier(racine):
    """Copie les fichiers nécessaires dans un dossier temporaire ; rend son chemin. (rend: 1 ; sort: non)"""
    d = tempfile.mkdtemp(prefix="epreuve_catalogue_")
    for rel in A_COPIER:
        src, dst = os.path.join(racine, rel), os.path.join(d, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.isdir(src):
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copy2(src, dst)
    return d


# DEUX LIGNES INVENTÉES (figées le 26-12-2026, réécrites le 30-12-2026 : ce fichier est PUBLIC, une vraie ligne ne s'y écrit jamais,
# A-1690), de la forme des vraies, numéros hors du catalogue : une vraie ligne change le jour où l'idée reçoit sa stratégie, et
# rougirait des livraisons sans rapport. La station se déduit des trois cases « donnée ; moment ; type », gardées.
FIGEES = """C-90001;ligne figée, une moyenne inventée;Acheter une action inventée après un passage inventé.;Tournant;épreuve;2026-01-01;cours journaliers d'une valeur;ouverture du lendemain;signal par valeur;TEXTE:épreuve, ligne figée 1
C-90002;ligne figée, une cassure inventée en séance;Acheter une action inventée sur une bougie inventée.;Élan;épreuve;2026-01-01;cours intraday;pendant la séance;signal par valeur;TEXTE:épreuve, ligne figée 2
"""


def lancer(T, argv):
    """Lance T.main(argv) en capturant l'écran ; rend (code, texte). (rend: 2 ; sort: non)"""
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        code = T.main(argv)
    return code, tampon.getvalue()


def epreuves(T, C, copie):
    """Joue E1 à E20 sur la copie (remise à neuf avant chaque épreuve qui écrit). Rend [(nom, vrai/faux, détail)].
    (rend: 1 ; sort: non)"""
    res = []
    cat = T.chemin_du_catalogue(copie)
    origine = open(cat, encoding="utf-8").read()

    def remettre(texte=origine):
        with open(cat, "w", encoding="utf-8") as fh:
            fh.write(texte)

    lignes, _d = T.lire_le_catalogue(cat)
    fiches = C.fiches_du_registre(os.path.join(copie, C.REGISTRE_DES_STRATEGIES))
    table = T.table_des_stations_de_r513(copie)
    defauts, signaux, st = T.controler_le_catalogue(lignes, fiches, table, None)
    # E1 — C-01, vraie ligne (R-732 ; fiche QA) en vie ; deux lignes figées : sans fiche, au catalogue ; intraday, non testable.
    remettre(origine + FIGEES)
    figees = T.controler_le_catalogue(T.lire_le_catalogue(cat)[0], fiches, table, None)[2]
    remettre()
    ok = st.get("C-01") == T.EN_VIE and figees.get("C-90002") == T.NON_TESTABLE and figees.get("C-90001") == T.AU_CATALOGUE
    res.append(("E1 stations de C-01 et de deux lignes figées", ok,
                "%s / %s / %s" % (st.get("C-01"), figees.get("C-90002"), figees.get("C-90001"))))
    # E2 — SAUT DE STATION VU sur une vraie ligne : C-61 (fiche C2-001, moment « pendant la séance ») ; il est connu, donc
    # signalé, jamais tu.
    ok = any(s.startswith("SAUT CONNU : C-61 ") and "non jouable" in s for s in signaux)
    res.append(("E2 saut de station de C-61 (moment non jouable) vu", ok, "%d défauts" % len(defauts)))
    # E3 — AJOUT : numéro donné par programme à la suite ; phrase gardée ; puis la même référence est refusée.
    remettre()
    code, sortie = lancer(T, [copie, "ajouter", "--idee", "idée d'épreuve", "--phrase", "Acheter X quand Y.",
                              "--categorie", "Tournant", "--source", "épreuve", "--reference", "TEXTE:épreuve-1",
                              "--sans-registre-des-essais"])
    l2, _ = T.lire_le_catalogue(cat)
    ok = "AJOUTÉE : C-%02d" % (len(lignes) + 1) in sortie and l2[-1]["phrase_simple"] == "Acheter X quand Y."
    code2, sortie2 = lancer(T, [copie, "ajouter", "--idee", "autre", "--phrase", "p", "--categorie", "Tournant",
                                "--source", "s", "--reference", "TEXTE:épreuve-1", "--sans-registre-des-essais"])
    ok = ok and code2 == 2 and "doublon refusé" in sortie2
    res.append(("E3 ajout numéroté, puis doublon de référence refusé", ok, sortie.strip()[-90:] + " | " + str(code2)))
    # E4 — PHRASE SIMPLE OBLIGATOIRE : un ajout sans phrase est refusé ; une ligne sans phrase est un défaut.
    remettre()
    code, sortie = lancer(T, [copie, "ajouter", "--idee", "i", "--categorie", "Tournant", "--source", "s",
                              "--reference", "TEXTE:épreuve-2", "--sans-registre-des-essais"])
    l = dict(lignes[0], phrase_simple="")
    ok = code == 2 and "phrase_simple vide" in sortie and any("phrase_simple vide" in f
                                                              for f in T.fautes_d_une_ligne(l, set(fiches)))
    res.append(("E4 phrase simple vide refusée (décision de 23h09)", ok, "code %s" % code))
    # E5 — LISTE FERMÉE : « acheter au plus haut de la journée » (l'exemple de Jean-Luc, n°24) est refusé.
    l = dict(lignes[0], moment_d_achat="acheter au plus haut de la journée")
    ok = any("hors de la liste fermée" in f for f in T.fautes_d_une_ligne(l, set(fiches)))
    res.append(("E5 « au plus haut de la journée » hors liste fermée", ok, ""))
    # E6 — VERDICTS : toutes les fiches LABO de C-37 RÉFUTÉES font d'elle une idée réfutée. Deux depuis le 01-01-2027 :
    # la règle ancienne, et la même préparée sous un nom neuf ; une seule réfutée laisserait l'idée « en fiche ».
    entrees = {}
    for n, sid in enumerate(("C1-005-RETEST", "FLUX20-BANDE-BASSE")):
        entrees["p%d" % n] = {"nature": "PREENREGISTREMENT", "fiche_id": sid}
        entrees["r%d" % n] = {"nature": "RESULTAT", "preenregistrement": "p%d" % n, "horodatage_paris": "2026-12-20T10:00:00+01:00",
                              "resultat": {"verdict": "RÉFUTÉE", "motif": "", "premier_controle_bloquant": ""}}
    v = T.verdicts_par_fiche(entrees)
    _d, _s, st6 = T.controler_le_catalogue(lignes, fiches, table, v)
    res.append(("E6 verdict RÉFUTÉE lu → C-37 réfutée", st6.get("C-37") == T.REFUTEE, st6.get("C-37")))
    # E7 — R-734 : un catalogue sans défaut, verdicts non lus → code 3, jamais 0.
    propre = io.StringIO()
    import csv as _csv
    _csv.writer(propre, delimiter=";", lineterminator="\n").writerow(C.CATALOGUE_DES_IDEES_COLONNES)
    remettre(propre.getvalue() + T.texte_d_une_ligne(lignes[0]))
    films = os.path.join(copie, T.TABLEAU_DES_FILMS)
    films_origine = open(films, encoding="utf-8").read()
    with open(films, "w", encoding="utf-8") as fh:  # sans film : un catalogue d'une ligne n'en cite aucun
        fh.write(films_origine.split("\n")[0] + "\n")
    registre = os.path.join(copie, C.REGISTRE_DES_STRATEGIES)  # et sa seule fiche, sans les sauts connus des autres
    with open(registre, encoding="utf-8", newline="") as fh:
        registre_origine = fh.read()
    with open(registre, encoding="utf-8", newline="") as fh:
        rangs = list(_csv.reader(fh))
    with open(registre, "w", encoding="utf-8", newline="") as fh:
        _csv.writer(fh).writerows([rangs[0]] + [r for r in rangs[1:] if r[0] == "C5E10-QA-V1"])
    connus, C.SAUTS_DE_STATION_CONNUS = C.SAUTS_DE_STATION_CONNUS, {}
    code, sortie = lancer(T, [copie, "controler", "--sans-registre-des-essais"])
    with open(films, "w", encoding="utf-8") as fh:
        fh.write(films_origine)
    with open(registre, "w", encoding="utf-8", newline="") as fh:
        fh.write(registre_origine)
    C.SAUTS_DE_STATION_CONNUS = connus
    res.append(("E7 verdicts non lus → code 3 (R-734)", code == 3, "code %s" % code))
    # E8 — FILM : l'idée I37 est déjà sous C-102 (refusée) ; une idée non « stratégie » est refusée.
    remettre()
    code, sortie = lancer(T, [copie, "ajouter-video", "I37", "--phrase", "p", "--categorie", "Tournant",
                              "--sans-registre-des-essais"])
    code_b, sortie_b = lancer(T, [copie, "ajouter-video", "I03", "--phrase", "p", "--categorie", "Tournant",
                                  "--sans-registre-des-essais"])
    ok = code == 2 and "C-102" in sortie and code_b == 2 and "pas « 1 stratégie »" in sortie_b
    res.append(("E8 film déjà catalogué refusé ; film non stratégie refusé", ok, "%s / %s" % (code, code_b)))
    # E9 — EN-TÊTE : un en-tête qui n'est pas celui du contrat → code 2 ; et la confrontation des contrats le voit.
    remettre(origine.replace("phrase_simple", "phrase", 1))
    code, _s = lancer(T, [copie, "controler", "--sans-registre-des-essais"])
    ecarts = C.confronter_tous(copie)
    ok = code == 2 and any(C.NOM_DU_CATALOGUE_DES_IDEES in e for e in ecarts)
    res.append(("E9 en-tête hors contrat → code 2 et écart de contrat", ok, "code %s" % code))
    remettre()
    # E10 — RIEN DE PERDU : toute ligne du vrai catalogue est affichée une fois et une seule, sauf les répétitions et les
    # hors sujet, lus dans la case brute (et non par la fonction éprouvée).
    texte, caches = T.liste_par_categorie(lignes, st, True)
    montres = re.findall(r"^\*\*(C-\d+)\*\* ", texte, re.M)
    attendus = [l["numero"] for l in lignes if not l["categorie"].startswith(("répétition de", "hors sujet"))]
    ok = sorted(montres) == sorted(attendus) and not caches and "**%d idées différentes" % len(attendus) in texte
    res.append(("E10 liste : chaque idée une fois, aucune perdue", ok, "%d montrées / %d" % (len(montres), len(attendus))))
    # E11 — CATÉGORIE OBLIGATOIRE ET FERMÉE : vide, approchante, hors sujet sans motif → défaut ; ajout sans elle refusé.
    ok = all(any("categorie :" in f for f in T.fautes_d_une_ligne(dict(lignes[0], categorie=c), set(fiches)))
             for c in ("", "vendeur pressé", "Vendeurs", "hors sujet", "répétition de : la première"))
    code, sortie = lancer(T, [copie, "ajouter", "--idee", "i", "--phrase", "p", "--source", "s", "--reference",
                              "TEXTE:épreuve-3", "--sans-registre-des-essais"])
    res.append(("E11 catégorie vide ou hors liste refusée", ok and code == 2 and "categorie" in sortie, "code %s" % code))
    # E12 — RÉPÉTITION (vraie ligne C-15, de C-01) : non affichée ; renvoyer à un absent, à une répétition ou à soi : défaut.
    ok = "C-15" not in montres and "C-01" in montres and not any("répétition de" in d for d in defauts)
    for vise in ("C-9999", "C-41", "C-15"):
        l12 = [dict(l, categorie="répétition de : " + vise) if l["numero"] == "C-15" else l for l in lignes]
        ok = ok and any(d.startswith("C-15 : répétition de " + vise)
                        for d in T.controler_le_catalogue(l12, fiches, table, None)[0])
    res.append(("E12 répétition cachée, et qui renvoie à une vraie idée", ok, ""))
    # E13 — UNE SEULE CATÉGORIE, dictée sans accent ni majuscule ; un nom inconnu est refusé (code 2).
    code, sortie = lancer(T, [copie, "liste", "--categorie", "vendeur presse", "--sans-registre-des-essais"])
    seuls = set(re.findall(r"^\*\*(C-\d+)\*\* ", sortie, re.M))
    code_b, sortie_b = lancer(T, [copie, "liste", "--categorie", "rsi", "--sans-registre-des-essais"])
    ok = (seuls == {l["numero"] for l in lignes if l["categorie"] == "Vendeur pressé"} and code == 3
          and "VERDICTS DU JUGE NON LUS" in sortie and code_b == 2 and "REFUS" in sortie_b)
    res.append(("E13 liste d'une catégorie ; nom inconnu refusé", ok, "%s / %s" % (code, code_b)))
    # E14 — L'ÉTAPE EN MOTS SIMPLES, sur de vraies lignes ; C-37 passe de Laboratoire à Écartée si le juge la réfute.
    def ligne_de(num, t):
        return next((x for x in t.split("\n") if x.startswith("**%s** " % num)), "")
    t6 = T.liste_par_categorie(lignes, st6, True)[0]
    ok = ("*En service*" in ligne_de("C-01", texte) and "*Laboratoire" in ligne_de("C-37", texte)
          and "*Écartée" in ligne_de("C-37", t6) and "*En attente d'une donnée" in ligne_de("C-119", texte)
          and "*Écartée · essai du passé*" in ligne_de("C-22", texte) and "*Idée*" in ligne_de("C-116", texte)   # C-114 avant sa fiche du 01-01-2027
         
          and "*À refaire*" in ligne_de("C-16", texte) and "*À refaire · en attente d'une donnée*" in ligne_de("C-141", texte)
          and "*Laboratoire · essai du passé : échec*" in ligne_de("C-53", texte))
    # Aucune ligne « Idée » ne porte une preuve d'essai ; et un mot du NOM ne décide de rien (C-22 dit « TRANCHÉ »).
    essayees = {l["numero"] for l in lignes if "ESSAI:" in l["references"]}
    sans_preuve = dict(next(l for l in lignes if l["numero"] == "C-22"), references="ETUDE10:453")
    ok = ok and not essayees & set(re.findall(r"^\*\*(C-\d+)\*\* .*\*Idée[^*]*\*  $", texte, re.M))
    ok = ok and T.etape_affichee(sans_preuve, T.AU_CATALOGUE) == ("Idée", "")
    res.append(("E14 étapes en mots simples, essai passé dit", ok, ligne_de("C-22", texte)[-45:]))
    # E15 — UNE LIGNE IMPOSSIBLE À RANGER EST NOMMÉE (code 1), et aucune ligne affichée ne déborde du téléphone.
    remettre(origine.replace(";Vendeur pressé;", ";;", 1))
    code, sortie = lancer(T, [copie, "liste", "--sans-registre-des-essais"])
    ok = code == 1 and "À RÉPARER" in sortie and "C-01" in sortie.split("À RÉPARER")[1].split("\n")[0]
    longues = [x for x in texte.split("## ", 1)[1].split("\n") if len(x) > 190]
    res.append(("E15 ligne sans catégorie nommée, code 1 ; lignes courtes", ok and not longues,
                "code %s, %d longues" % (code, len(longues))))
    # E16 — VIDÉO LIVRÉE : aucune ne manque au vrai catalogue ; retirer la référence de I94, vraie vidéo : défaut nommé.
    entier = T.films_hors_du_catalogue(copie, lignes)
    remettre(origine.replace("VIDEO:I94 | ", "", 1))
    code, sortie = lancer(T, [copie, "controler", "--sans-registre-des-essais"])
    vus = re.findall(r"VIDÉO HORS DU CATALOGUE : (I\d+)", sortie)
    res.append(("E16 vidéo « 1 stratégie » hors du catalogue nommée", not entier and code == 1 and vus == ["I94"],
                "manquantes au vrai catalogue : %d ; sans I94 : %s" % (len(entier), vus)))
    # E17 — RECLASSER une vraie ligne (C-16) : une seule ligne change, l'ancienne catégorie, la date et la raison restent ;
    # sans raison, même catégorie, numéro absent, ou une idée répétée (C-01, par C-15) mise hors sujet : refus, rien d'écrit.
    def reclasser(*arg):
        remettre()
        code, sortie = lancer(T, [copie, "reclasser"] + list(arg) + ["--sans-registre-des-essais"])
        return code, sortie, open(cat, encoding="utf-8").read()
    _c, sortie, apres = reclasser("C-16", "--categorie", "Tournant", "--raison", "raison d'épreuve")
    changees = [(x, y) for x, y in zip(origine.split("\n"), apres.split("\n")) if x != y]
    l16 = next(l for l in T.lire_le_catalogue(cat)[0] if l["numero"] == "C-16")
    avant16 = next(l for l in lignes if l["numero"] == "C-16")["categorie"]
    trace = "RECLASSEMENT:%s — avant : %s — raison d'épreuve" % (T.aujourd_hui(), avant16)
    ok = (len(changees) == 1 and l16["categorie"] == "Tournant" and l16["references"].endswith(trace)
          and "C-16 : " not in sortie and len(origine.split("\n")) == len(apres.split("\n")))
    for arg in (("C-16", "--categorie", "Tournant"), ("C-16", "--categorie", avant16, "--raison", "r"),
                ("C-9999", "--categorie", "Tournant", "--raison", "r"), ("C-16", "--categorie", "RSI", "--raison", "r"),
                ("C-01", "--categorie", "hors sujet : épreuve", "--raison", "r")):
        code, _s, apres = reclasser(*arg)
        ok = ok and code == 2 and apres == origine
    res.append(("E17 reclasser garde la trace ; cinq refus sans rien écrire", ok, l16["references"][-60:]))
    # E18 — UN SAUT NOUVEAU SE VOIT, les connus ne le cachent pas : le vrai catalogue n'a aucun défaut ; C-37 (fiche LABO)
    # privée de son moment d'achat, C-33 à qui l'on ajoute une fiche, C-18 réparée : chacun est un défaut nommé.
    def defauts_avec(num, **cases):
        l18 = [dict(l, **cases) if l["numero"] == num else l for l in lignes]
        return T.controler_le_catalogue(l18, fiches, table, None)[0]
    c33 = next(l for l in lignes if l["numero"] == "C-33")["references"]
    neuf = defauts_avec("C-37", moment_d_achat="VIDE — épreuve")
    fiche_de_plus = defauts_avec("C-33", references=c33 + " | FICHE:C1-005")
    repare = defauts_avec("C-18", moment_d_achat="ouverture du lendemain", type="signal par valeur")
    ok = (not defauts and len(neuf) == 1 and neuf[0].startswith("C-37 : SAUT DE STATION")
          and any(d.startswith("C-33 : SAUT DE STATION") for d in fiche_de_plus)
          and len(repare) == 1 and repare[0].startswith("C-18 : SAUT CONNU qui n'existe plus")
          and sum(s.startswith("SAUT CONNU") for s in signaux) == len(C.SAUTS_DE_STATION_CONNUS))
    res.append(("E18 saut nouveau : défaut ; sauts connus affichés", ok, "%d défaut(s) au vrai catalogue" % len(defauts)))
    # E19 — FICHE DU REGISTRE SANS IDÉE : aucune au vrai catalogue ; sans la référence de FORCE-REL-252, défaut, code 1.
    remettre(origine.replace("FICHE:FORCE-REL-252 | ", "", 1))
    code, sortie = lancer(T, [copie, "controler", "--sans-registre-des-essais"])
    vus = re.findall(r"DÉFAUT : FICHE SANS IDÉE : (\S+)", sortie)
    res.append(("E19 fiche du registre sans idée : défaut nommé", code == 1 and vus == ["FORCE-REL-252"],
                "code %s, %s" % (code, vus)))
    # E20 — RELIER une stratégie neuve à une idée déjà là (Jean-Luc, 26-12-2026) : une seule ligne change, une seule référence de
    # plus ; idée absente, stratégie absente du registre ou déjà reliée, idée non jouable (pendant la séance) : refus. Lignes figées.
    registre = os.path.join(copie, REGISTRE_DES_STRATEGIES)
    avant_registre = open(registre, encoding="utf-8").read()
    derniere = avant_registre.rstrip("\n").rsplit("\n", 1)[1]
    with open(registre, "a", encoding="utf-8") as fh:
        fh.write("ESSAI-NEUF," + derniere.split(",", 1)[1] + "\n")
    base = origine + FIGEES
    def relier(*arg, depart=base):
        remettre(depart)
        code, sortie = lancer(T, [copie, "relier"] + list(arg) + ["--sans-registre-des-essais"])
        return code, sortie, open(cat, encoding="utf-8").read()
    _c, sortie, apres = relier("C-90001", "ESSAI-NEUF")
    reliee = apres
    changees = [(x, y) for x, y in zip(base.split("\n"), apres.split("\n")) if x != y]
    ok = len(changees) == 1 and changees[0][1] == changees[0][0] + " | FICHE:ESSAI-NEUF" and "DÉFAUT" not in sortie
    refuses = []
    for arg, depart in ((("C-9999", "ESSAI-NEUF"), base), (("C-90001", "PAS-AU-REGISTRE"), base),
                        (("C-90001", "ESSAI-NEUF"), reliee), (("C-90002", "ESSAI-NEUF"), base)):
        code, _s, apres = relier(*arg, depart=depart)
        refuses.append(code == 2 and apres == depart)
    res.append(("E20 relier une stratégie à son idée ; quatre refus sans rien écrire", ok and all(refuses),
                "%d ligne changée, refus %s" % (len(changees), refuses)))
    with open(registre, "w", encoding="utf-8") as fh:
        fh.write(avant_registre)
    remettre()
    return res


SABOTAGES = {
    "S1 donnée toujours disponible": ("donnees_absentes", lambda ligne: []),
    "S2 phrase simple non contrôlée": ("CASES_DE_TEXTE", ("idee", "source")),
    "S3 moment toujours jouable": ("moment_jouable", lambda ligne: True),
    "S4 verdicts ignorés": ("verdicts_par_fiche", lambda entrees: {}),
    "S5 jamais de code 3": ("releve", None),
    "S6 doublon non refusé": ("references_deja_cataloguees", lambda lignes: {}),
    "S7 numéro écrit à la main (toujours C-01)": ("prochain_numero", lambda lignes: "C-01"),
    "S8 catégorie jamais contrôlée": ("categorie_de_la_ligne", lambda ligne: ("Vendeur pressé", "")),
    "S9 répétition vers rien acceptée": ("fautes_des_repetitions", lambda lignes: []),
    "S10 étape fausse : tout est « Idée »": ("ETAPES_EN_MOTS_SIMPLES", collections.defaultdict(lambda: "Idée")),
    "S11 essai passé tu": ("etape_affichee", None),
    "S15 reclasser sans trace": ("reclasser_une_idee", None),
    "S12 phrases jamais coupées": ("court", lambda texte, longueur: texte),
    "S14 vidéo absente tue": ("films_hors_du_catalogue", lambda racine, lignes: []),
    "S16 sauts jamais comptés comme connus ni nouveaux": ("saut_de_station", lambda ligne, station: []),
    "S17 tout saut passe pour connu": ("controler_le_catalogue", ": SAUT DE STATION"),
    "S18 fiche sans idée seulement signalée": ("controler_le_catalogue", "FICHE SANS IDÉE"),
    "S19 relier sans contrôler le saut": ("saut_de_station", lambda ligne, station: []),
    "S20 relier n'écrit rien": ("relier_une_strategie", lambda racine, numero, strategie: []),
    "S13 ligne impossible à ranger tue": ("liste_par_categorie", None),
}


def main():
    """Point d'entrée ; voir l'en-tête. (rend: 1 ; sort: non)"""
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__.split("\n")[0])
        return 2
    try:
        copie = copier(os.path.abspath(args[0]))
    except OSError as e:
        print("COPIE IMPOSSIBLE : %s" % e)
        return 2
    try:
        sys.path.insert(0, os.path.join(copie, "programmes"))
        T = importlib.import_module("TENIR_LE_CATALOGUE_DES_IDEES")
        C = importlib.import_module("CONTRATS_DES_FICHIERS")
        saines = epreuves(T, C, copie)
        for nom, ok, det in saines:
            print("  %s %s — %s" % ("✅" if ok else "❌", nom, det))
        tout_vert = all(ok for _n, ok, _d in saines)
        print("  %d/%d épreuves passent" % (sum(ok for _n, ok, _d in saines), len(saines)))
        if "--saboter" not in sys.argv:
            return 0 if tout_vert else 1
        mordent = True
        vrai_main = T.main
        for nom, (attribut, remplacant) in SABOTAGES.items():
            garde = getattr(T, attribut)
            if attribut == "releve":
                # S5 : le programme rend 0 au lieu de 3 quand les verdicts ne sont pas lus.
                def remplacant_main(argv=None, _m=vrai_main):
                    c = _m(argv)
                    return 0 if c == 3 else c
                T.main = remplacant_main
            elif attribut == "liste_par_categorie":
                # S13 : la liste ne dit plus ce qu'elle n'a pas su ranger.
                setattr(T, attribut, lambda *a, _v=garde: (_v(*a)[0].replace("À RÉPARER", ""), []))
            elif attribut == "controler_le_catalogue":
                # S17, S18 : une sorte de défaut redevient un simple signalement.
                def signalee(*a, _v=garde, _mot=remplacant):
                    d, s, st = _v(*a)
                    return [x for x in d if _mot not in x], s + [x for x in d if _mot in x], st
                setattr(T, attribut, signalee)
            elif attribut == "etape_affichee":
                # S11 : l'étape ne regarde plus la preuve d'un essai passé.
                setattr(T, attribut, lambda ligne, station, _v=garde: _v(dict(ligne, references=""), station))
            elif attribut == "reclasser_une_idee":
                # S15 : la catégorie change, sa trace est effacée du fichier.
                def sans_trace(racine, *a, _v=garde):
                    rendu = _v(racine, *a)
                    chemin = T.chemin_du_catalogue(racine)
                    texte = open(chemin, encoding="utf-8").read()
                    with open(chemin, "w", encoding="utf-8") as fh:
                        fh.write(re.sub(r" \| RECLASSEMENT:[^|\n]*", "", texte))
                    return rendu
                setattr(T, attribut, sans_trace)
            else:
                setattr(T, attribut, remplacant)
            rouges = [n for n, ok, _d in epreuves(T, C, copie) if not ok]
            setattr(T, attribut, garde)
            T.main = vrai_main
            print("  %s %s — rouges : %s" % ("✅ mord" if rouges else "❌ NE MORD PAS", nom, rouges or "aucune"))
            mordent = mordent and bool(rouges)
        return 0 if (tout_vert and mordent) else 1
    finally:
        shutil.rmtree(copie, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
