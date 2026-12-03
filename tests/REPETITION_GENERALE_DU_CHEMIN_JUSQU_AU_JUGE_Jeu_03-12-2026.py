#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LA RÉPÉTITION GÉNÉRALE — UNE STRATÉGIE TÉMOIN FACTICE PARCOURT TOUT LE CHEMIN, DE SA DÉCLARATION AU VERDICT DU JUGE
SUR MAIN. Jeudi 03-12-2026. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE — Jean-Luc a demandé le 27-11-2026 à 16h09 (BACKLOG A-1077) « une ÉPREUVE DE BOUT EN BOUT avec une
stratégie témoin dont on connaît d'avance le résultat […] pour chaque étape, ce qu'elle doit lire (fichier, période,
nombre de séances), ce qu'elle doit écrire, et un contrôle par programme qui rougit à la moindre différence », et
A-923 (19-11-2026) l'épreuve par propriétés de toute la chaîne ; A-1144 et A-1168 : le circuit d'abord, IND-001
ensuite. L'épreuve E1 (tests/EPREUVES_PAR_PROPRIETES_DE_LA_CHAINE_Ven_20-11-2026.py) fait passer ses fiches au juge EN
MÉMOIRE, sans déclaration, sans regard, k « INCONNU » (son ⑨ de `juge_une_fiche`) : le chemin réel
déclaration → moulinette → tri → J1PREP → juge sur main n'avait JAMAIS été joué (A-1201, 03-12-2026 08h40). Les trous
T1 (aucune déclaration sous l'identifiant de la version) et T2 (la chaîne hors de main) n'ont été vus qu'en
préparant IND-001. Cette épreuve joue CE chemin-là, avec les programmes du dépôt, sans en remplacer aucun.

LA STRATÉGIE TÉMOIN ET SON RÉSULTAT CONNU D'AVANCE — reprise de l'épreuve J de la porte
(tests/EPREUVES_J_PORTE_D_ENTREE_Mer_11-11-2026.py, `fabriquer`, réutilisée telle quelle) : trois valeurs (AIRBUS,
TOTALENERGIES, VINCI) aux séances réelles du calendrier 2024-01-02 → 2025-12-31, cours FABRIQUÉS (jamais 2000-2023) :
environ toutes les cinq séances, sur une valeur, une baisse de 3,5 % suivie 17 fois sur 20 de trois hausses de 2 % ; la
stratégie « acheter le lendemain d'une baisse de 3 % » (SIGNAL_J_BON) voit exactement l'événement. La mère RG-MERE est
déclarée en cas 2 (réglée par la moulinette), années de réglage = les 70 % anciens, années d'examen = les 30 %
récents ; la moulinette en décline deux versions (objectif +4 % et +5 %, stop −2,5 %, horizon 20, « toujours »).
VERDICT ATTENDU D'AVANCE pour chaque version envoyée au juge (VERDICT_ATTENDU, fixé à la main le 03-12-2026 avant le
lancement) : « NON TRANCHÉE », motif « MESURE MANQUANTE surapprentissage », premier contrôle bloquant
« surapprentissage » — mesure sans auteur (CONTRATS.MESUREURS_DU_JUGE) ; la déclaration, les années d'examen, le regard
unique, le hasard et les types de marché (« epoques », découpage après coup) doivent être PASSE. Tout autre rendu est un
défaut du chemin. LE DÉPÔT JETABLE porte SA frontière décidée (CONTRATS.FRONTIERE_70_30_DECIDEE = la séance de rang
int(0,70 × 511) des cours fabriqués, 2025-05-28) et SES quatre types de marché, figés par DATER_LES_TYPES_DE_MARCHE.py
sur un indice FABRIQUÉ (jamais l'indice réel) ; le juge est celui du dépôt, inchangé.

① RÔLE — Jouer le chemin E0 → E6 et confronter chaque étape à ce qu'elle doit lire et écrire ; puis chaque sabotage.
② CONTEXTE D'APPEL — Sur GitHub, épreuve longue « RepetitionGenerale » (tests/LANCEMENT_DES_EPREUVES.json) ; à la main :
  `python3 -B tests/REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-2026.py <racine> [--saboter | --sabotage=<nom>]`.
③ ENTRÉE — La racine d'un clone du dépôt (programmes et fichiers de l'indice copiés depuis elle).
④ CONDITIONS D'ENTRÉE — git ; environ 50 Mo dans le dossier temporaire.
⑤ SORTIE — Code 0 : le chemin vert, le verdict égal à l'attendu et, avec --saboter, chaque sabotage a rougi l'étape
  qu'il vise · 1 : une étape rouge, ou un sabotage resté vert · 2 : usage faux, ou un contrôle n'a pas pu tourner
  (R-734). (Le code 3 « ATTEND M1P-4 » a disparu le 03-12-2026 : M1P-4 est réuni dans la branche.)
⑥ TRAITEMENT — Voir `chemin` et `SABOTAGES`.
⑦ UNITÉ — Des étapes ; des séances.
⑧ POURQUOI — A-1077, A-923, A-1201 ; R-731 (un sabotage par étape) ; R-732 (la fiche témoin est faite sur la vraie
  ligne C5E10-QA-V1 du registre, par la fabrication de l'épreuve J) ; R-734.
⑨ CE QUI CLOCHE — ① La moulinette tourne sur le fichier maître FABRIQUÉ (« --cours-du-maitre », A-952), jamais sur
  les 20 ans : le contrôle « les 20 ans ont bien été lus » de l'étape 3 de R-505 v2 n'est pas éprouvé ici. ② Le dépôt
  « origin » est un dépôt nu local : la poussée réelle vers GitHub et INSTALLER (relecture Cowork) ne sont pas jouées ;
  le commit J1PREP est posé DIRECTEMENT sur main du dépôt jetable. ③ Deux versions seulement, une tranche : le
  découpage en tranches de GitHub (DECOUPER_LA_MOULINETTE) n'est pas joué. ④ Le verdict attendu est NON TRANCHÉE par
  construction (six mesures sans auteur) : « Validée » n'est pas atteinte, et l'épreuve ne simule aucune mesure. ⑤ k dépend de l'ordre des jugements (k 2 puis 3 : la première version
  jugée compte comme « autre stratégie jugée » pour la seconde) — constaté, non réparé (note du 03-12-2026). ⑥ Les types
  des 30 % ne sont que deux (HAUSSE_CALME, HAUSSE_AGITEE) : les types en baisse passent « aucune opération ».
⑩ EFFET — Crée puis efface un dossier temporaire ; lance git et python.
⑪ TERMINAISON — Chaque programme lancé est borné (900 s) ; git local peut bloquer.
"""
import csv
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
SID, ESSAI = "RG-MERE", "E01"
ENCH = "programmes/ENCHAINER_LA_MOULINETTE.py"
EPREUVE_J = "EPREUVES_J_PORTE_D_ENTREE_Mer_11-11-2026.py"
EPREUVE_E1 = "EPREUVES_PAR_PROPRIETES_DE_LA_CHAINE_Ven_20-11-2026.py"
TP_A_ESSAYER = ("4", "5")
# FICHIERS DE LA MOULINETTE que la fabrication de l'épreuve J ne copie pas : réglages et étalons LUS par PREPARER,
# DECLINER, JOUER (calibrage de l'instrument sur le golden de C5, 2024-2026) et TRIER. Aucun ne porte de cours d'avant
# 2024 (le témoin du golden couvre 2024-01-02 → 2026-07-10, mesuré le 20-11-2026, E1 `fabriquer_l_etalonnage`).
FICHIERS_DE_LA_MOULINETTE = ("donnees/combinatoires/VOISINAGE.csv", "donnees/combinatoires/RECUL_MAXIMUM_DE_LA_FIN.csv",
                             "donnees/combinatoires/SEUIL_DU_TRI_PROVISOIRE.csv")


def charger(chemin, nom):
    """Charge un module par son chemin.
    ① RÔLE — prendre le programme d'un dossier précis. ② CONTEXTE D'APPEL — partout ici. ③ ENTRÉE — chemin, nom.
    ④ CONDITIONS D'ENTRÉE — le fichier existe. ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT —
    spec_from_file_location, rangé dans sys.modules. ⑦ UNITÉ — —. ⑧ POURQUOI — lire la copie, jamais le dépôt.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — exécute le module. ⑪ TERMINAISON — Rend la main ; lève. [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    sys.modules[nom] = m
    spec.loader.exec_module(m)
    return m


def git(d, *a):
    """Lance git dans `d` ; rend (code, sortie).
    ① RÔLE — un geste git. ② CONTEXTE D'APPEL — `chemin`. ③ ENTRÉE — dossier, arguments. ④ CONDITIONS D'ENTRÉE — git.
    ⑤ SORTIE — DEUX valeurs : le code, la sortie (texte). [rend: 2] ⑥ TRAITEMENT — subprocess, 120 s. ⑦ UNITÉ — —.
    ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui de git. ⑪ TERMINAISON — Rend la main ; lève au délai.
    [sort: non]"""
    p = subprocess.run(["git", "-C", d] + list(a), capture_output=True, text=True, timeout=120)
    return p.returncode, (p.stdout + p.stderr).strip()


def lancer(racine, *args, delai=900):
    """Lance un programme python dans `racine` ; rend (code, sortie).
    ① RÔLE — une étape de la chaîne, en processus neuf. ② CONTEXTE D'APPEL — `chemin`. ③ ENTRÉE — racine, programme
    et arguments. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : code, sortie. [rend: 2] ⑥ TRAITEMENT — variables
    GITHUB_* et DEPOT_* retirées (comme l'enchaîneur) ; `python3 -B`. ⑦ UNITÉ — secondes. ⑧ POURQUOI — un module
    saboté ne survit pas à l'étape. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du programme. ⑪ TERMINAISON — borné.
    [sort: non]"""
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GITHUB_", "DEPOT_"))}
    p = subprocess.run([sys.executable, "-B"] + list(args), cwd=racine, capture_output=True, text=True,
                       timeout=delai, env=env)
    return p.returncode, p.stdout + p.stderr

# L'APPEL DE LA PORTE, en processus neuf, dans le dépôt : la seule ligne qui juge (aucune ligne de commande du juge
# n'existe : « un jugement est un REGARD, il ne se lance pas par mégarde », JUGER_UNE_FICHE)
JUGER = """import sys, json; sys.path.insert(0, %r + "/programmes"); import JUGER_UNE_FICHE as P
r = P.juger_une_fiche(%r, %r, "2")
print("RENDU " + json.dumps({"verdict": r.get("verdict"), "motif": r.get("motif"),
      "premier_controle_bloquant": r.get("premier_controle_bloquant"),
      "etats": {k: v.get("etat") for k, v in (r.get("controles") or {}).items()},
      "raisons": (r.get("lu") or {}).get("raisons"), "regard": (r.get("lu") or {}).get("regard"), "k": ((r.get("lu") or {}).get("k") or {}).get("k")
      if isinstance((r.get("lu") or {}).get("k"), dict) else (r.get("lu") or {}).get("k")}, ensure_ascii=False, default=str))
"""


class Rouge(Exception):
    """Une étape du chemin n'a pas fait ce qu'elle devait : son nom et ce qui a été lu.
    ① RÔLE — porter l'écart d'une étape. ② CONTEXTE D'APPEL — levée par `exiger` et `chemin`, rangée par `un_passage`.
    ③ ENTRÉE — un texte « E<n> : … ». ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — — [rend: —] ⑥ TRAITEMENT — —. ⑦ UNITÉ — —.
    ⑧ POURQUOI — distinguer un écart (rouge) d'un contrôle qui n'a pas tourné (R-734). ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —. ⑪ TERMINAISON — —. [sort: —]"""


def exiger(etape, vrai, detail):
    """Lève Rouge si `vrai` est faux.
    ① RÔLE — le contrôle par programme de chaque étape (A-1077 : « un contrôle par programme qui rougit à la moindre
    différence »). ② CONTEXTE D'APPEL — `chemin`. ③ ENTRÉE — l'étape (« E3 »), le booléen, ce qui a été lu.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune valeur. [rend: 0] ⑥ TRAITEMENT — lever. ⑦ UNITÉ — —.
    ⑧ POURQUOI — le premier écart arrête le chemin : la suite lirait un état faux. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — aucun. ⑪ TERMINAISON — Rend la main ou lève Rouge. [sort: non]"""
    if not vrai:
        raise Rouge("%s : %s" % (etape, str(detail)[:600]))


def ecrire_csv(chemin, entete, lignes):
    """Écrit un CSV (fin de ligne « \\n »). ① RÔLE — un fichier de l'épreuve. ② CONTEXTE D'APPEL — `chemin`.
    ③ ENTRÉE — chemin, en-tête, dictionnaires. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune. [rend: 0]
    ⑥ TRAITEMENT — DictWriter. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=entete, lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)


def chemin(source, base, sabotage=""):
    """Joue le chemin E0 → E6 dans `base` ; rend le relevé des étapes et le verdict de chaque version.

    ① RÔLE — Le parcours entier, chaque étape confrontée à ce qu'elle doit lire et écrire.
    ② CONTEXTE D'APPEL — `main`, une fois pour le chemin vert, puis une fois par sabotage (processus neuf).
    ③ ENTRÉE — `source` : la racine du clone (programmes copiés depuis elle) · `base` : un dossier vide · `sabotage` :
      un nom de SABOTAGES, ou "".
    ④ CONDITIONS D'ENTRÉE — git.
    ⑤ SORTIE — UNE valeur : {etapes : [(étape, ce qui a été lu)], verdicts : {version : (verdict, motif, états)}}.
      [rend: 1]
    ⑥ TRAITEMENT — E0 dépôt fabriqué (épreuve J) avec son dépôt nu « origin » · E1 la mère au registre et SA
      déclaration (`DECLARER_UNE_STRATEGIE.preparer_une_declaration` puis `ajouter_une_declaration`), commitées et
      poussées sur main · E2 la moulinette par l'enchaîneur, sur une copie SANS .git (preparer --cours-du-maitre,
      decliner, jouer 0 1, assembler, trier) · E3 le tri relu : frontière 70/30 = celle déclarée, cours joués = le
      maître fabriqué, versions retenues · E4 T1+J1PREP (`PREPARER_J1PREP.preparer`) dans le dépôt, commit « J1PREP »,
      poussé sur main · E5 la déclaration de chaque version relue par LA lecture de la porte (`lire_la_declaration`) :
      COMPLETE · E6 `JUGER_UNE_FICHE.juger_une_fiche(depot, version, "2")`, en processus neuf, pour chaque version,
      confronté à VERDICT_ATTENDU · E7 la frontière du dépôt déplacée d'une séance → la porte rend NON JUGEABLE
      (frontiere_70_30) SANS regard (JQ-4 dans le chemin réel, remplace F6 de l'épreuve M1JUGE) · E8 un type du figé
      changé après la déclaration → NON JUGEABLE (epoques) SANS regard (exigence E1 du superviseur R-759). E0 fabrique
      aussi l'indice, pose la frontière du dépôt jetable et fige les types.
    ⑦ UNITÉ — Des séances ; des euros.
    ⑧ POURQUOI — A-1077.
    ⑨ CE QUI CLOCHE — voir l'en-tête.
    ⑩ EFFET — Écrit sous `base`.
    ⑪ TERMINAISON — Rend la main ; lève Rouge (une étape a dévié) ou une exception (un contrôle n'a pas pu tourner).
      [sort: non]
    """
    rel = []
    J = charger(os.path.join(ICI, EPREUVE_J), "epreuve_j_pour_rg")
    D, W = os.path.join(base, "depot"), os.path.join(base, "copie_moulinette")
    os.makedirs(D)
    # ── E0 · LE DÉPÔT FABRIQUÉ, son « origin » nu local ─────────────────────────────────────────────────────────────
    J.fabriquer(source, D)
    for f in FICHIERS_DE_LA_MOULINETTE:
        os.makedirs(os.path.dirname(os.path.join(D, f)), exist_ok=True)
        shutil.copyfile(os.path.join(source, f), os.path.join(D, f))
    dates = J.seances(source)
    if sabotage == "S0_cours_d_avant_2024":       # une séance de 2023 glissée dans les cours fabriqués (A-945)
        with open(os.path.join(D, "donnees", "cours_maitre.csv"), "a", encoding="utf-8") as f:
            f.write("AIRBUS,2023-12-29,100.0,100.4,99.6,100.0,100000,google\n")
    with open(os.path.join(D, "donnees", "cours_maitre.csv"), encoding="utf-8") as f:
        lues = sorted({l["date"] for l in csv.DictReader(f)})
    exiger("E0", lues == dates and lues[0] == J.DEBUT and lues[-1] <= J.FIN and not any(d < "2024" for d in lues),
           "cours fabriqués : %d séances %s → %s" % (len(lues), lues[:1], lues[-1:]))
    rel.append(("E0 dépôt fabriqué", "cours_maitre.csv fabriqué : %d séances, %s → %s ; origin = dépôt nu local"
                % (len(lues), lues[0], lues[-1])))
    rang = int(0.70 * len(dates))                 # R-505 v2, LES MOTS : la séance de rang int(0,70 × nombre)
    frontiere = dates[rang]
    # E0bis · L'INDICE DU DÉPÔT JETABLE EST FABRIQUÉ (jamais l'indice réel) : la moyenne des trois clôtures fabriquées,
    # aux séances fabriquées ; il REMPLACE la copie de l'indice réel posée par `fabriquer` (épreuve J), avant tout usage
    indice_fabrique(D)
    # E0ter · LA FRONTIÈRE DÉCIDÉE DU DÉPÔT JETABLE : CONTRATS.FRONTIERE_70_30_DECIDEE vit dans le dépôt ; la copie jetable
    # porte SA valeur, celle de ses cours fabriqués (le juge, inchangé, refuse toute autre frontière que celle du dépôt)
    poser_la_frontiere(D, frontiere)
    # E0quater · LES QUATRE TYPES FIGÉS, tirés de l'indice FABRIQUÉ par le programme du dépôt (option `figer`)
    os.makedirs(os.path.dirname(os.path.join(D, FIGE)), exist_ok=True)
    code, dit = lancer(D, "programmes/DATER_LES_TYPES_DE_MARCHE.py", D, "figer", dates[-1], os.path.join(D, FIGE))
    exiger("E0", code == 0, "figer : code %d : %s" % (code, dit[-400:]))
    with open(os.path.join(D, FIGE + ".fige.json"), encoding="utf-8") as f:
        fige = json.load(f)
    exiger("E0", fige["premiere_seance"] == dates[0] and fige["derniere_seance"] == dates[-1]
           and fige["seances"] == len(dates), "figé : %s" % {c: fige[c] for c in ("premiere_seance", "derniere_seance",
                                                                               "seances")})
    with open(os.path.join(D, FIGE), encoding="utf-8") as f:
        par_type = __import__("collections").Counter(l["type"] for l in csv.DictReader(f) if l["date"] >= frontiere)
    rel.append(("E0 indice, frontière, types", "indice FABRIQUÉ %d séances · frontière du dépôt jetable %s · figé %s @ %s"
                " · types des 30 %% : %s" % (len(dates), frontiere, FIGE, fige["empreinte_sortie"], dict(par_type))))
    for nom_s, (avant, apres) in SABOTAGES_DU_CODE.items():
        if sabotage == nom_s:
            f_s = os.path.join(D, "programmes", "JUGER_UNE_FICHE.py")
            texte = open(f_s, encoding="utf-8").read()
            if texte.count(avant) != 1:
                raise RuntimeError("sabotage %s non applicable (%d occurrences)" % (nom_s, texte.count(avant)))
            open(f_s, "w", encoding="utf-8").write(texte.replace(avant, apres))
    sys.path.insert(0, os.path.join(D, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    import DECLARER_UNE_STRATEGIE as DS
    # ── E1 · LA MÈRE ET SA DÉCLARATION, sur main ──────────────────────────────────────────────────────────────────
    reg = os.path.join(D, C.REGISTRE_DES_STRATEGIES)
    with open(reg, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f)
        entete, lignes = lecteur.fieldnames, list(lecteur)
    mere = dict([l for l in lignes if l["id"] == "BONNE-A"][-1], id=SID, nom="répétition générale " + SID,
                note="répétition générale A-1077 — FACTICE")
    with open(reg, "a", encoding="utf-8", newline="") as f:
        csv.DictWriter(f, fieldnames=entete, lineterminator="\n").writerow(mere)
    saisie = {c: "répétition générale A-1077" for c in C.DECLARATION_DATEE if c not in C.CHAMPS_CALCULES_DE_LA_DECLARATION}
    saisie.update(fiche_id=SID, cas="2", periode_conception="%s..%s" % (dates[0], dates[rang - 1]),
                  part_regardee="aucune", date_regle_univers="2026-11-01", lignee="aucune", parametres_libres="1",
                  annees_d_examen="%s..%s" % (frontiere, dates[-1]), regard_sans_decision="", temoins="aucun",
                  reglages=json.dumps({"tp": list(TP_A_ESSAYER)}),
                  epoques="%s %s @ %s" % (C.MARQUE_DES_TYPES_DE_MARCHE_FIGES, FIGE, fige["empreinte_sortie"]))
    if sabotage != "S1_mere_non_declaree":
        DS.ajouter_une_declaration(D, DS.preparer_une_declaration(D, saisie))
    for a in (("add", "-A"), ("commit", "-q", "-m", "mère et sa déclaration"), ("push", "-q", "origin", "main"),
              ("fetch", "-q", "origin")):
        code, dit = git(D, *a)
        exiger("E1", code == 0, "git %s : %s" % (a[0], dit))
    decl_mere = C.declaration_de_la_fiche(D, SID, "9999-12-31T23:59:59+00:00")
    rel.append(("E1 mère déclarée", "déclaration de %s : %s, cas %s, examen %s"
                % (SID, decl_mere and decl_mere["date_declaration"], decl_mere and decl_mere["cas"],
                   decl_mere and decl_mere["annees_d_examen"])))
    # ── E2 · LA MOULINETTE, sur une copie sans .git ───────────────────────────────────────────────────────────────
    shutil.copytree(D, W, ignore=shutil.ignore_patterns(".git", ".depot_nu", "__pycache__"))
    if sabotage == "S2b_cours_coupes":            # la copie ne porte que 2024 : la période déclarée n'est pas couverte
        f_c = os.path.join(W, "donnees", "cours_maitre.csv")
        lignes_c = open(f_c, encoding="utf-8").read().splitlines(True)
        open(f_c, "w", encoding="utf-8").write("".join(lignes_c[:1] + [l for l in lignes_c[1:] if ",2024-" in l]))
    # L'ÉTALON DE L'INSTRUMENT (A-952) : JOUER calibre le juge sur le golden de C5 (2024-2026) ; posé À CÔTÉ de la
    # copie par les fonctions mêmes d'E1 (`fabriquer_l_etalonnage`, `completer_r_pour_l_etalon`), qui refusent toute
    # ligne d'avant 2024, puis désigné par la variable du contrat (CONTRATS.VARIABLE_D_ETALONNAGE)
    E1 = charger(os.path.join(ICI, EPREUVE_E1), "epreuve_e1_pour_rg")
    etalon = os.path.join(base, "etalonnage_rg")
    E1.fabriquer_l_etalonnage(source, etalon)
    E1.completer_r_pour_l_etalon(source, W)
    os.environ[C.VARIABLE_D_ETALONNAGE] = etalon
    quand = __import__("datetime").datetime.now(__import__("zoneinfo").ZoneInfo("Europe/Paris"))
    raison = "FACTICE — répétition générale (A-1077), copie jetable : aucune validation réelle"
    vp, pl = quand.strftime("Jean-Luc le %d-%m-%Y"), quand.strftime("%Y-%m-%d %Hh%M Paris")
    tableau = [dict(strategie=SID, essai=ESSAI, parametre=p, valeur_fiche=vf, valeurs_a_essayer=va, unite=u,
                    jouable="OUI", raison=raison, valide_par=vp, prepare_le=pl)
               for p, vf, va, u in (("tp", "4", ";".join(TP_A_ESSAYER), "pourcents"), ("sl", "2.5", "2.5", "pourcents"),
                                    ("horizon", "20", "20", "seances"), ("univers", mere["univers"], mere["univers"],
                                                                         "mnemoniques"))]
    ecrire_csv(os.path.join(W, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI)),
               list(tableau[0]), tableau)
    for etape in (["preparer", "--cours-du-maitre"], ["decliner"], ["jouer", "0", "1"], ["assembler"], ["trier"]):
        code, dit = lancer(W, ENCH, W, SID, ESSAI, *etape)
        exiger("E2 " + etape[0], code == 0, "code %d : %s" % (code, dit[-500:]))
        rel.append(("E2 " + etape[0], " ".join(l.strip() for l in dit.splitlines() if "COURS" in l)[:200] or "code 0"))
    if sabotage == "S2_tri_vide":                 # le tri ne retient plus rien : J1PREP doit refuser
        V = charger(os.path.join(W, "programmes", "VERIFIER_LA_CHAINE.py"), "verifier_rg")
        f_tri = os.path.join(V.dossier(W, SID, ESSAI), V.temoins(V.dossier(W, SID, ESSAI))["3-trier"][0])
        open(f_tri, "w", encoding="utf-8").write(open(f_tri, encoding="utf-8").read().split("\n", 1)[0] + "\n")
    # ── E3 · CE QUE LA MOULINETTE A LU ET ÉCRIT ───────────────────────────────────────────────────────────────────
    with open(os.path.join(W, "CHAINE_%s_%s" % (SID, ESSAI), "e3", "TRI_%s_%s.csv" % (SID, ESSAI)), encoding="utf-8") as f:
        tri = list(csv.DictReader(f))
    exiger("E3", (
        [r["id_version"] for r in tri] == ["%s-%s-%04d" % (SID, ESSAI, k + 1) for k in range(len(TP_A_ESSAYER))]
        and all(r["cours_joues"] == "donnees/cours_maitre.csv" and r["frontiere_70_30"] == frontiere
                and r["periode_debut"] == dates[0] and r["periode_fin"] < frontiere and int(r["operations_70"]) > 0
                and int(r["operations"]) == int(r["operations_70"]) for r in tri)),
        "tri : %s" % [(r["id_version"], r["cours_joues"], r["frontiere_70_30"], r["periode_debut"], r["periode_fin"],
                       r["operations"], r["operations_70"]) for r in tri])
    rel.append(("E3 tri relu", "%d version(s) retenue(s), cours %s, frontière %s (déclarée %s), jouées %s → %s, "
                "%s opérations sur les 70 %%" % (len(tri), tri and tri[0]["cours_joues"], tri and tri[0]["frontiere_70_30"],
                                                  frontiere, tri and tri[0]["periode_debut"], tri and tri[0]["periode_fin"],
                                                  [r["operations_70"] for r in tri])))
    # ── E4 · T1 + J1PREP DANS LE DÉPÔT, commit « J1PREP » poussé sur main ─────────────────────────────────────────
    PJ = charger(os.path.join(D, "programmes", "PREPARER_J1PREP.py"), "preparer_j1prep_rg")
    if sabotage == "S3_t1_absent":                # T1 retiré : la version n'a plus de déclaration
        PJ.DLV.declarer_les_versions = lambda racine, ids: []
    if sabotage == "S9_date_de_fabrication":      # l'autre choix de date (T1) : l'heure de fabrication, pas celle de la mère
        _ligne = PJ.DLV.ligne_de_la_version
        PJ.DLV.ligne_de_la_version = lambda r, i, f=None: dict(_ligne(r, i, f), date_declaration=__import__(
            "datetime").datetime.now(__import__("zoneinfo").ZoneInfo("Europe/Paris")).isoformat(timespec="seconds"))
    try:
        pose = PJ.preparer(W, D, SID, ESSAI)
    except ValueError as e:
        raise Rouge("E4 J1PREP refusé : %s" % e)
    if sabotage == "S4_chaine_absente":           # la chaîne n'arrive pas sur main : « quand jouer » illisible
        shutil.rmtree(os.path.join(D, pose["chaine"]))
    if sabotage == "S5_series_absentes":          # les séries n'arrivent pas sur main : k incalculable
        for x in pose["series"]:
            os.remove(os.path.join(D, x))
    versions = pose["versions"]
    exiger("E4", versions == [r["id_version"] for r in tri] and len(pose["series"]) == len(versions),
           "posé : %s" % pose)
    if sabotage != "S6_j1prep_non_commite":
        for a in (("add", "-A"), ("commit", "-q", "-m", "J1PREP (A-1200) : chaîne, fiches marquées, séries, "
                                                         "déclarations des versions"),
                  ("push", "-q", "origin", "main"), ("fetch", "-q", "origin")):
            code, dit = git(D, *a)
            exiger("E4", code == 0, "git %s : %s" % (a[0], dit))
    rel.append(("E4 J1PREP sur main", "chaîne %s · versions %s · déclarations %s" % (pose["chaine"], versions,
                                                                                      pose["declarations"])))
    # ── E5 · LA DÉCLARATION DE CHAQUE VERSION, relue par LA lecture de la porte ───────────────────────────────────
    # l'instant du regard tel que la porte le prend : l'horloge, maintenant (`JUGER_UNE_FICHE._maintenant`) ; une
    # seconde d'écart au moins avec J1PREP, comme au vrai circuit où le regard suit la livraison (sans elle, S9 tombait
    # sur « aucune déclaration » par la seule égalité des secondes, et non sur la date changée)
    __import__("time").sleep(1.1)
    instant = __import__("datetime").datetime.now(__import__("zoneinfo").ZoneInfo("Europe/Paris")).isoformat(
        timespec="seconds")
    for v in versions:
        lu = DS.lire_la_declaration(D, v, instant)
        if True:
            exiger("E5", lu["etat"] == C.ETATS_DE_LA_LECTURE_DE_LA_DECLARATION[0] and
                   {c: lu["declaration"][c] for c in C.DECLARATION_DATEE if c != "fiche_id"} ==
                   {c: decl_mere[c] for c in C.DECLARATION_DATEE if c != "fiche_id"},
                   "%s : %s %s · champs différents de la mère : %s" % (v, lu["etat"], lu["raisons"][:2], [
                       c for c in C.DECLARATION_DATEE if c != "fiche_id" and (lu["declaration"] or {}).get(c) !=
                       (decl_mere or {}).get(c)]))
        rel.append(("E5 déclaration de %s" % v, "%s · date %s (celle de la mère : %s)" % (
            lu["etat"], (lu["declaration"] or {}).get("date_declaration"),
            (lu["declaration"] or {}).get("date_declaration") == (decl_mere or {}).get("date_declaration"))))
    if sabotage == "S7_juge_change":              # le code du juge change APRÈS la déclaration : règle plus figée
        f_j = os.path.join(D, "programmes", "JUGE_DES_STRATEGIES.py")
        open(f_j, "a", encoding="utf-8").write("\n_SABOTAGE_RG = 1\n")
        for a in (("commit", "-q", "-am", "sabotage S7"), ("push", "-q", "origin", "main"), ("fetch", "-q", "origin")):
            git(D, *a)
    # ── E6 · LE JUGE, PAR SA PORTE, SUR MAIN PROPRE ───────────────────────────────────────────────────────────────
    verdicts = {}
    sans_auteur = sorted(c for c, n in C.MESUREURS_DU_JUGE.items() if n is None)
    exiger("E6", VERDICT_ATTENDU[2] in sans_auteur, "le premier manque attendu %r n'est plus une mesure sans auteur : %s"
           % (VERDICT_ATTENDU[2], sans_auteur))
    for v in versions + (versions[:1] if sabotage == "S8_regard_deja_fait" else []):
        r = porte(D, v, "E6")
        etat, detail = verdict_attendu(r, C.MOTS_DU_VERDICT)
        verdicts[v] = dict(r, attendu=etat)
        rel.append(("E6 juge %s" % v, "%s · %s · bloquant %s · k %s · époques %s → %s" % (
            r["verdict"], r["motif"], r["premier_controle_bloquant"], r["k"], r["etats"].get("epoques"), etat)))
        exiger("E6", etat == "VERT", "%s : %s" % (v, detail))
    # ── E7 · UNE FRONTIÈRE DE FICHE AUTRE QUE CELLE DU DÉPÔT EST REFUSÉE AVANT TOUT REGARD (JQ-4, dans le chemin réel) ──
    # la constante du dépôt passe à la séance suivante (commitée, poussée) : la fiche coupe toujours à `frontiere`
    poser_la_frontiere(D, dates[rang + 1])
    pousser(D, "E7", "E7 : frontière du dépôt déplacée d'une séance")
    r7 = porte(D, versions[0], "E7")
    exiger("E7", r7["verdict"] == C.MOTS_DU_VERDICT[3] and "frontiere_70_30" in (r7["raisons"] or {})
           and r7["regard"] is None, "frontière autre : %s" % r7)
    rel.append(("E7 frontière autre refusée", "%s · %s · regard %s" % (r7["verdict"], (r7["raisons"] or {}).get(
        "frontiere_70_30", "")[:90], r7["regard"])))
    poser_la_frontiere(D, frontiere)
    pousser(D, "E7", "E7 : frontière du dépôt remise")
    # ── E8 · UN FIGÉ MODIFIÉ APRÈS LA DÉCLARATION EST REFUSÉ AVANT TOUT REGARD (M1P-4, exigence E1 du superviseur) ──────
    f_fige = os.path.join(D, FIGE)
    lignes_f = open(f_fige, encoding="utf-8").read().splitlines(True)
    i_m = next(i for i, l in enumerate(lignes_f) if l.startswith(frontiere + ","))
    champs_m = lignes_f[i_m].rstrip("\n").split(",")
    champs_m[-1] = "BAISSE_AGITEE" if champs_m[-1] != "BAISSE_AGITEE" else "HAUSSE_CALME"
    lignes_f[i_m] = ",".join(champs_m) + "\n"
    open(f_fige, "w", encoding="utf-8").write("".join(lignes_f))
    pousser(D, "E8", "E8 : un type du figé changé après la déclaration")
    r8 = porte(D, versions[0], "E8")
    exiger("E8", r8["verdict"] == C.MOTS_DU_VERDICT[3] and "epoques" in (r8["raisons"] or {})
           and r8["regard"] is None, "figé changé : %s" % r8)
    rel.append(("E8 figé changé refusé", "%s · %s · regard %s" % (r8["verdict"], (r8["raisons"] or {}).get(
        "epoques", "")[:90], r8["regard"])))
    return {"etapes": rel, "verdicts": verdicts}


def verdict_attendu(r, mots):
    """Confronte le rendu de la porte au verdict FIXÉ D'AVANCE (VERDICT_ATTENDU) ; rend (« VERT » | « ROUGE », détail).

    ① RÔLE — Le contrôle final de la répétition générale. ② CONTEXTE D'APPEL — `chemin`, E6, pour chaque version.
    ③ ENTRÉE — `r` : le rendu réduit de la porte (verdict, motif, premier_controle_bloquant, etats, raisons, k, regard)
      · `mots` : CONTRATS.MOTS_DU_VERDICT.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : l'état, le détail. [rend: 2]
    ⑥ TRAITEMENT — ① k est un entier · ② chaque contrôle de CONTROLES_PASSE est PASSE (les types de marché compris) ·
      ③ verdict, motif et premier contrôle bloquant égaux, mot pour mot, à VERDICT_ATTENDU. Tout écart → ROUGE.
    ⑦ UNITÉ — —. ⑧ POURQUOI — A-1077 : « une stratégie témoin dont on connaît d'avance le résultat ». Avant le
      03-12-2026 (essai-m1-fusion2), « ATTEND M1P-4 » (code 3) tenait lieu de verdict : M1P-4 est réuni, il n'y a plus
      d'attente. ⑨ CE QUI CLOCHE — Le verdict attendu est NON TRANCHÉE par construction (mesures sans auteur) : la
      voie « Validée » n'est pas jouée. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    e = r.get("etats") or {}
    if not isinstance(r.get("k"), int):
        return "ROUGE", "k non lu : %r (raisons %s)" % (r.get("k"), r.get("raisons"))
    pas_passe = [c for c in CONTROLES_PASSE if e.get(c) != "PASSE"]
    if pas_passe:
        return "ROUGE", "contrôles qui devaient PASSER : %s · %s · %s" % (
            {c: e.get(c) for c in pas_passe}, r.get("motif"), r.get("raisons"))
    obtenu = (r.get("verdict"), r.get("motif"), r.get("premier_controle_bloquant"))
    attendu = (mots[VERDICT_ATTENDU[0]], VERDICT_ATTENDU[1], VERDICT_ATTENDU[2])
    if obtenu != attendu:
        return "ROUGE", "verdict obtenu %r, attendu %r" % (obtenu, attendu)
    return "VERT", "verdict égal à l'attendu : %r" % (attendu,)


def porte(D, version, etape):
    """Appelle LA porte du juge sur `version`, en processus neuf ; rend son rendu réduit.
    ① RÔLE — un jugement réel, par `JUGER_UNE_FICHE.juger_une_fiche(depot, version, "2")`. ② CONTEXTE D'APPEL —
    `chemin`, E6 à E8. ③ ENTRÉE — le dépôt jetable, la version, l'étape (pour le rouge). ④ CONDITIONS D'ENTRÉE — main
    propre et poussé. ⑤ SORTIE — UNE valeur : {verdict, motif, premier_controle_bloquant, etats, raisons, k, regard}.
    [rend: 1] ⑥ TRAITEMENT — `lancer` le texte JUGER, lire la dernière ligne « RENDU ». ⑦ UNITÉ — —. ⑧ POURQUOI — un
    seul appel, partout. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui de la porte (un regard poussé, s'il est inscrit).
    ⑪ TERMINAISON — bornée (900 s) ; lève Rouge sans rendu. [sort: non]"""
    code, dit = lancer(D, "-c", JUGER % (D, D, version))
    ligne = [l for l in dit.splitlines() if l.startswith("RENDU ")]
    exiger(etape, code == 0 and ligne, "%s : code %d : %s" % (version, code, dit[-600:]))
    return json.loads(ligne[-1][len("RENDU "):])


def pousser(D, etape, message):
    """Commite tout et pousse sur main du dépôt jetable. ① RÔLE — garder main propre et poussé (la porte l'exige).
    ② CONTEXTE D'APPEL — `chemin`, E7, E8. ③ ENTRÉE — dépôt, étape, message. ④ CONDITIONS D'ENTRÉE — git.
    ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — add, commit, push, fetch. ⑦ UNITÉ — —. ⑧ POURQUOI — —.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — un commit. ⑪ TERMINAISON — Rend la main ou lève Rouge. [sort: non]"""
    for a in (("add", "-A"), ("commit", "-q", "-m", message), ("push", "-q", "origin", "main"), ("fetch", "-q", "origin")):
        code, dit = git(D, *a)
        exiger(etape, code == 0, "git %s : %s" % (a[0], dit))


def indice_fabrique(D):
    """Remplace l'indice du dépôt jetable par un indice FABRIQUÉ à partir des cours fabriqués.
    ① RÔLE — Donner aux types de marché et au calendrier du dépôt jetable un indice qui ne doit rien à l'indice réel.
    ② CONTEXTE D'APPEL — `chemin`, E0, avant tout usage de l'indice. ③ ENTRÉE — le dépôt jetable.
    ④ CONDITIONS D'ENTRÉE — donnees/cours_maitre.csv fabriqué (épreuve J). ⑤ SORTIE — aucune. [rend: 0]
    ⑥ TRAITEMENT — par séance : 100 × exp(tendance fabriquée) × moyenne des trois clôtures fabriquées ÷ leur moyenne
      de la première séance, dans les colonnes `bnains` et `yahoo` (contrat INDICE_CAC40) ; seules les séances
      fabriquées (2024-01-02 → 2025-12-31). La tendance (un sommet fin septembre 2024, un creux fin mars 2025) donne à la
      datation de Pagan et Sossounov les retournements qu'un indice plat n'a pas (mesuré le 03-12-2026 sans elle :
      « 1 point(s) de retournement : découpage impossible »).
    ⑦ UNITÉ — points d'indice. ⑧ POURQUOI — consigne du 03-12-2026 : « N'utilise jamais l'indice réel » ; `fabriquer`
      copie le vrai fichier (il sert de calendrier à l'épreuve J) : la répétition l'écrase AVANT de le lire.
    ⑨ CE QUI CLOCHE — Le calendrier du dépôt jetable s'arrête au 2025-12-31 (puis la liste d'Euronext).
    ⑩ EFFET — Écrit donnees/sources_indice/INDICE_CAC40.csv du dépôt jetable. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    par_date = {}
    with open(os.path.join(D, "donnees", "cours_maitre.csv"), encoding="utf-8") as f:
        for l in csv.DictReader(f):
            par_date.setdefault(l["date"], []).append(float(l["close"]))
    jours = sorted(par_date)
    base = sum(par_date[jours[0]]) / len(par_date[jours[0]])
    import bisect
    import math
    # la TENDANCE FABRIQUÉE (logarithme), linéaire entre ces points : un sommet fin septembre 2024 et un creux fin mars 2025,
    # à huit mois au moins des bords (fenêtre des sommets de Pagan et Sossounov, réglages du dépôt), mouvements > 0,20
    points = [("2024-01-01", 0.0), ("2024-09-30", 0.35), ("2025-03-31", -0.05), ("2025-12-31", 0.25)]
    xs = [x for x, _ in points]

    def tendance(d):
        """Rend le logarithme de la tendance fabriquée au jour `d`.
        ① RÔLE — la forme de l'indice fabriqué. ② CONTEXTE D'APPEL — `indice_fabrique`, une fois par séance.
        ③ ENTRÉE — `d` : AAAA-MM-JJ. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : un nombre. [rend: 1]
        ⑥ TRAITEMENT — interpolation linéaire en jours civils entre les deux points qui encadrent `d` (les bords
        prolongent le premier ou le dernier segment). ⑦ UNITÉ — logarithme népérien. ⑧ POURQUOI — voir `indice_fabrique`.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        from datetime import date as _d
        k = min(max(bisect.bisect_right(xs, d), 1), len(points) - 1)
        (x0, y0), (x1, y1) = points[k - 1], points[k]
        t0, t1, tt = (_d.fromisoformat(x).toordinal() for x in (x0, x1, d))
        return y0 + (y1 - y0) * (tt - t0) / (t1 - t0)
    with open(os.path.join(D, "donnees", "sources_indice", "INDICE_CAC40.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "bnains", "yahoo"])
        for d in jours:
            v = "%.4f" % (100.0 * math.exp(tendance(d)) * sum(par_date[d]) / len(par_date[d]) / base)
            w.writerow([d, v, v])


def poser_la_frontiere(D, date):
    """Écrit la frontière décidée DU DÉPÔT JETABLE dans sa copie de CONTRATS_DES_FICHIERS.
    ① RÔLE — Donner au dépôt jetable SA frontière (celle de ses cours fabriqués), le juge restant inchangé.
    ② CONTEXTE D'APPEL — `chemin`, E0 puis E7 (déplacée, puis remise). ③ ENTRÉE — le dépôt jetable, la date.
    ④ CONDITIONS D'ENTRÉE — la constante écrite une fois (F5 de l'épreuve M1JUGE). ⑤ SORTIE — aucune. [rend: 0]
    ⑥ TRAITEMENT — remplacer la seule ligne « FRONTIERE_70_30_DECIDEE = "<date>" ». ⑦ UNITÉ — une date de séance.
    ⑧ POURQUOI — Les cours fabriqués (2024-2025) ne peuvent pas couper au 2018-10-15 ; la constante vit dans le dépôt
      (A-1155, JQ-4). ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Écrit la copie jetable, jamais le dépôt source.
    ⑪ TERMINAISON — Rend la main ; lève RuntimeError si la ligne n'est pas unique. [sort: non]"""
    import re
    f_c = os.path.join(D, "programmes", "CONTRATS_DES_FICHIERS.py")
    texte = open(f_c, encoding="utf-8").read()
    neuf, n = re.subn(r'(?m)^FRONTIERE_70_30_DECIDEE = "\d{4}-\d{2}-\d{2}"$', 'FRONTIERE_70_30_DECIDEE = "%s"' % date, texte)
    if n != 1:
        raise RuntimeError("FRONTIERE_70_30_DECIDEE écrite %d fois dans la copie" % n)
    open(f_c, "w", encoding="utf-8").write(neuf)


# CHAQUE SABOTAGE ET L'ÉTAPE QU'IL DOIT FAIRE ROUGIR (R-731 : un sabotage par étape, qui mord)
SABOTAGES = {
    "S0_cours_d_avant_2024": "E0",     # une séance de 2023 dans les cours fabriqués : jamais 2000-2023
    "S1_mere_non_declaree": "E4",      # aucune déclaration de la mère : T1 n'a rien à fabriquer, J1PREP refuse
    "S2b_cours_coupes": "E2",          # la moulinette ne lit que 2024 : JOUER refuse de jouer (A-1076)
    "S2_tri_vide": "E3",               # le tri ne retient plus rien : la relecture du tri le voit
    "S3_t1_absent": "E5",              # T1 retiré : la version n'a aucune déclaration (le trou T1)
    "S6_j1prep_non_commite": "E5",     # J1PREP posé mais pas sur main : la déclaration n'est pas engagée (le trou T2)
    "S9_date_de_fabrication": "E5",    # la version datée à sa fabrication : ce n'est plus le texte daté de la mère
    "S7_juge_change": "E6",            # le code du juge change après la déclaration : NON JUGEABLE
    "S4_chaine_absente": "E6",         # la chaîne n'est pas sur main : « quand jouer » inconnu, INCONNU
    "S5_series_absentes": "E6",        # les séries ne sont pas sur main : k INCONNU
    "S8_regard_deja_fait": "E6",       # une version jugée deux fois : le regard unique la refuse (DONNÉES DE CHOIX)
    "S12_frontiere_lue_par_la_garde": "E6",  # la porte relit la frontière par la garde des 20 ans : « coupe au None »
    "S10_jq4_debranche": "E7",         # `cas_retenu == "2"` → "9" : la frontière n'est plus confrontée (JQ-4)
    "S11_motif_des_types_ignore": "E8",  # la porte note le motif des types puis continue : regard dépensé (E1)
}
# LES SABOTAGES DU CODE DE LA PORTE (posés dans la copie jetable AVANT la déclaration : l'empreinte du juge les couvre)
SABOTAGES_DU_CODE = {
    "S10_jq4_debranche": ('    if cas_retenu == "2":\n        _trente', '    if cas_retenu == "9":\n        _trente'),
    "S11_motif_des_types_ignore": ('            raisons["epoques"] = motif_tm\n            return rendre(cas=None, k="INCONNU", '
                                   'declaration_manquants=["epoques"])\n',
                                   '            raisons["epoques"] = motif_tm\n'),
    "S12_frontiere_lue_par_la_garde": ("_trente = JS.frontiere_au_calendrier(fiche, racine)",
                                       "_trente = JS.trente_pour_cent_de_la_fiche(fiche, racine)"),
}
# LE VERDICT FIXÉ D'AVANCE (pour chaque version) : (rang dans MOTS_DU_VERDICT, motif, premier contrôle bloquant).
# Établi À LA MAIN avant le lancement du 03-12-2026, depuis les opérations fabriquées (épreuve J, `cours_fabriques`) :
# un événement toutes les cinq séances, 17 sur 20 réussis (+3 × 2 % après −3,5 %), répartis sur toute la période → la
# version gagne dans chaque type de marché où elle achète, aucun n'est perdant à coup sûr : les types (« epoques ») PASSENT.
# Ensuite, dans l'ordre de CONTRATS.CONTROLES_DU_VERDICT, le premier contrôle qui n'est pas PASSE en cas 2 est
# `surapprentissage` (mesure sans auteur : MESUREURS_DU_JUGE à None) → NON TRANCHÉE, « MESURE MANQUANTE surapprentissage ».
VERDICT_ATTENDU = (2, "MESURE MANQUANTE surapprentissage", "surapprentissage")
CONTROLES_PASSE = ("declaration", "annees_d_examen", "regard_unique", "bat_le_hasard", "epoques")
FIGE = "donnees/types_de_marche/TYPES_DE_MARCHE_FIGES_REPETITION.csv"
def un_passage(source, sabotage):
    """Joue le chemin dans un dossier neuf et affiche son relevé en JSON (dernière ligne).
    ① RÔLE — un passage isolé. ② CONTEXTE D'APPEL — `main`, en processus neuf (« --un <sabotage> »). ③ ENTRÉE — la
    racine, le sabotage ("" pour le chemin vert). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune valeur ; un JSON
    {rouge : « E<n> : … » ou None, etapes, attend, impossible}. [rend: 0] ⑥ TRAITEMENT — dossier temporaire, `chemin`,
    Rouge rangé, toute autre exception = contrôle impossible ; dossier effacé. ⑦ UNITÉ — —. ⑧ POURQUOI — les modules
    du dépôt fabriqué sont chargés dans le processus : un passage par processus. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit
    puis efface. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    base = tempfile.mkdtemp(prefix="repetition_generale_")
    rendu = {"rouge": None, "etapes": [], "impossible": None}
    try:
        r = chemin(source, base, sabotage)
        rendu.update(etapes=r["etapes"])
    except Rouge as e:
        rendu["rouge"] = str(e)
    except Exception as e:  # noqa: BLE001 — R-734 : un contrôle qui n'a pas tourné n'est ni vert ni rouge
        import traceback
        rendu["impossible"] = "%s: %s · %s" % (type(e).__name__, e, traceback.format_exc()[-600:])
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print(json.dumps(rendu, ensure_ascii=False, default=str))


def main(argv):
    """Rend le code de sortie.
    ① RÔLE — Le chemin vert, puis les sabotages demandés. ② CONTEXTE D'APPEL — `__main__`. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1, 2 ou 3 (voir l'en-tête). [rend: 1] ⑥ TRAITEMENT — chaque
    passage en processus neuf (`un_passage`), borné à 900 s ; un sabotage « mord » si son passage rougit À L'ÉTAPE QU'IL
    VISE (une autre étape = il ne mord pas ce qu'il prétend). ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — affiche. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    if len(argv) >= 3 and argv[1] == "--un":
        un_passage(argv[3] if len(argv) > 3 else os.path.dirname(ICI), argv[2] if argv[2] != "-" else "")
        return 0
    if len(argv) < 2 or not os.path.isdir(argv[1]):
        print(__doc__.split("① RÔLE")[0])
        return 2
    source = os.path.abspath(argv[1])
    demandes = []
    for a in argv[2:]:
        if a == "--saboter":
            demandes += list(SABOTAGES)
        elif a.startswith("--sabotage=") and a[len("--sabotage="):] in SABOTAGES:
            demandes.append(a[len("--sabotage="):])
        else:
            print("usage : option inconnue %r" % a)
            return 2

    def passer(sab):
        """Joue un passage en processus neuf ; rend son JSON, ou {impossible}.
        ① RÔLE — isoler un passage. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — le sabotage ("" : chemin vert).
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le dictionnaire du passage. [rend: 1] ⑥ TRAITEMENT —
        ce programme relancé en « --un », dernière ligne lue en JSON. ⑦ UNITÉ — secondes. ⑧ POURQUOI — voir `un_passage`.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du passage. ⑪ TERMINAISON — bornée à 900 s (lève au-delà). [sort: non]"""
        p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un", sab or "-", source],
                           capture_output=True, text=True, timeout=900)
        try:
            return json.loads(p.stdout.strip().splitlines()[-1])
        except (IndexError, ValueError):
            return {"impossible": "aucun JSON (code %d) : %s" % (p.returncode, (p.stdout + p.stderr)[-600:])}
    code = 0
    vert = passer("")
    print("═══ LE CHEMIN, SANS SABOTAGE ═══")
    for e, dit in vert.get("etapes", []):
        print("  ✔ %-38s %s" % (e, dit))
    if vert.get("impossible"):
        print("  CONTRÔLE IMPOSSIBLE (R-734) : %s" % vert["impossible"])
        return 2
    if vert.get("rouge"):
        print("  ✘ ROUGE — %s" % vert["rouge"])
        code = 1
    for sab in demandes:
        r = passer(sab)
        vise = SABOTAGES[sab]
        mord = (r.get("rouge") or "").startswith((vise + " ", vise + ":"))
        print("  %s %-24s vise %s · %s" % ("MORD " if mord else "NE MORD PAS", sab, vise,
                                          (r.get("rouge") or r.get("impossible") or "resté vert")[:300]))
        if not mord:
            code = 1
    print("VERDICT : %s" % ("tout est conforme" if code == 0 else "ÉCHEC"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
