#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_SERIES_EN_MORCEAUX_Sam_05-12-2026.py — Sam 05-12-2026 (Paris)
EN ESSAI · épreuve EQ du superviseur R-759 du 05-12-2026 (PLAN_R505/preuves/SUPERVISEUR_SERIES.md, §2 point 3).
Simulation uniquement : des versions réelles de C5E10-OBS-V1 E01 sur leur PARTIE DE RÉGLAGE 2024-2025 ; aucune séance
de 2000-2023, aucune séance des 30 %, pas d'IND-001 ; aucun ordre réel n'est jamais passé.

USAGE
    python3 -B tests/EPREUVES_DES_SERIES_EN_MORCEAUX_Sam_05-12-2026.py <racine> [--saboter | <sabotage>] [--base <commit>]
    Rien n'est écrit dans la racine. Les racines A et B sont des dossiers temporaires, effacés.
CODE : 0 si Z0 est vert (et, avec « --saboter », si chaque sabotage fait rougir au moins une vérification) ; 1 sinon ;
2 si une donnée manque, si le commit de base n'est pas dans l'histoire, ou si une ancre de sabotage n'est pas unique
(R-734).

LE SENS EN TÊTE — Décision de Jean-Luc A-1294 (option ①) : les séries des versions envoyées au juge ne sont plus
recopiées entières sous chaque version (195 Mo × 131 pour IND-001-RETEST E01, au-delà de la limite de 100 Mo de GitHub) ;
elles vont au juge EN MORCEAUX, posés une fois dans la chaîne, et le chemin de chaque version porte un RELEVÉ des
morceaux. Le superviseur a jugé cette conception « DE FOND » à une condition : le juge lit les morceaux comme UN flux
(en-tête du morceau 0, puis le corps de chacun dans l'ordre de k), et ce flux EST le fichier unique d'avant, octet pour
octet ; « aucun chiffre ne peut changer : le même analyseur lit les mêmes octets ». Cette épreuve le PROUVE au lieu de
le supposer : elle compare l'ANCIEN CODE (celui du commit de base, 8f7aeda01, pointe d'essai-seconde) lisant le FICHIER
UNIQUE au NOUVEAU CODE lisant 12 MORCEAUX, sur les mêmes vraies lignes, au JSON près ; puis elle attaque le relevé et
les morceaux de treize façons, chacune refusée, et sabote treize fois le nouveau code, chaque sabotage devant faire
rougir au moins une vérification (R-731 : une épreuve qui reste verte une fois le contrôle retiré est une décoration).

LE MATÉRIAU (R-732) — Les lignes de séries des 250 versions de C5E10-OBS-V1 E01 que rejoue
tests/EPREUVES_DES_SERIES_QUOTIDIENNES_Mer_02-12-2026.py (`fabriquer_le_materiau` : 245 « TTE seule », quatre nommées,
une FGR sans opération), écrites par `JOUER_LES_VERSIONS.series_des_versions` (la fabrication de la moulinette).
LE DÉCOUPAGE — 12 morceaux par blocs CONTIGUS de versions, de tailles inégales (TAILLES_DES_MORCEAUX). Douze, parce que
k = 10 et 11 prennent l'ordre alphabétique en défaut (« tranche_10 » passe avant « tranche_2 »). Une ligne à 0 d'une
version de bourrage est ajoutée dans le morceau intérieur 5, comme l'écrivain par tranche le fait pour une séance que
personne ne couvre.
LES DEUX RACINES — Mêmes fiches marquées, même chaîne (journal témoignant « 2-tranche-0 » … « 2-tranche-11 » et
« 2-assembler », fichier de résultats assemblé listant les 250 versions jouées), même registre des essais (VIDE, par
substitution de `TENIR_LE_REGISTRE_DES_ESSAIS.lire_le_registre` des deux côtés), même frontière 70/30 (celle du
matériau, par substitution de `JUGE_DES_STRATEGIES.frontiere_au_calendrier`) et même instant `avant` figé.
  A : programmes/ du commit de base (`git archive`), le FICHIER UNIQUE (en-tête + corps des 12 morceaux) au chemin
      `SERIES_DES_VERSIONS_ENVOYEES` de la version jugée ;
  B : programmes/ de la racine éprouvée (ou une copie sabotée), le RELEVÉ écrit par l'écrivain officiel
      (tests/outils/POSER_DES_SERIES_EN_MORCEAUX.py → `ecrire_le_releve_des_morceaux`).
Chaque côté est lancé en sous-processus `python3 -I`, avec son propre sys.path, et écrit un JSON canonique (sort_keys,
flottants en repr) de : ① `pickle.dumps(par_version, 4)` en hexadécimal, sortie du lecteur du juge (A :
`lire_les_series_par_version` ; B : `lire_les_series_d_un_envoi`) · ② `k_du_juge(racine, fid, avant)`, les trois
valeurs · ③ `_surapprentissage(racine, fiche, None)`, les deux valeurs · ④ ce que prépare `_donnees_du_sharpe_de_l_envoi` hors
des 30 % : les séries des 70 % lues par le lecteur du côté AVEC la frontière, `series_de_toutes_les_versions_jouees`
(une plate : la version FGR), puis `grouper_les_versions_semblables` sur les 250 versions jouées, plafond
ONC_PLAFOND_DES_GROUPES donné EXPLICITEMENT · ④bis `_donnees_du_sharpe_de_l_envoi` lui-même (jeu des 30 % VIDE, le
même des deux côtés) : sur ce matériau, le code de base (A) refuse (« plafond d'ONC insuffisant », contrôle des deux
plafonds) ; depuis le lot ONC-REPLI (09-12-2026) ce contrôle est retiré et B rend des groupes : ④bis est donc HORS de
l'égalité, et B y est confronté à ④ de B (méthode « ONC » : les mêmes groupes ; « REPLI_BONFERRONI » : chaque version
seule, avec une raison ; « ONC_ECLATE », lot ONC-ECLATE du 09-12-2026 : chaque groupe inclus dans un groupe de ④, au
moins autant de groupes, la raison donne le compte d'ONC). Deux vides égaux ne prouvent rien : ①, ②, ③ et ④ doivent être MESURÉS (k entier, PBO,
groupes, une plate), sinon Z0 rougit.
EXIGENCE : les octets JSON de A et de B sont ÉGAUX (①, ②, ③, ④) ; ④bis de B est mesuré et dit sa méthode.

LES ATTAQUES (B seulement ; chacune sur une copie neuve de la chaîne et du relevé ; un attaquant recalcule tout ce que
la défense visée ne vérifie pas, pour que CETTE défense soit la seule à pouvoir refuser) :
  A01 morceau absent (ligne et fichier du rang 5 retirés, n gardé, sha256_reuni recalculé) → refus « manquant » ;
  A02 morceau en trop (rang 12 ajouté, fichier compris, sha256_reuni recalculé) → refus « hors de 0 à n − 1 » ;
  A03 deux lignes du même rang 4 (second fichier ajouté, sha256_reuni recalculé) → refus « en double » ;
  A04 relevé PERMUTÉ (lignes à l'envers) → ACCEPTÉ, même sortie ① que le relevé en ordre ;
  A05 un octet d'un morceau changé, même taille (sha256_reuni recalculé, pas le sha256 du morceau) → refus ;
  A06 morceau tronqué d'une ligne (sha256 et sha256_reuni recalculés, pas la taille) → refus « octets » ;
  A07 l'ordre alphabétique : couvert par l'égalité ① de Z0 (12 morceaux) ;
  A08 en-tête du morceau 6 retiré (taille, sha256 et sha256_reuni recalculés comme le lecteur sauterait la ligne) →
      refus « première ligne » ;
  A09 fichiers des rangs 2 et 3 échangés au relevé (tailles et sha256 suivant leurs fichiers, sha256_reuni gardé) →
      refus « flux réuni » ;
  A10 l'assemblé remis dans la chaîne → refus « d'autres séries » ;
  A11 (porte) le relevé nomme une copie de la chaîne sous un autre nom → `_morceaux_de_l_envoi` refuse ;
  A12 (porte) relevé cohérent à 11 morceaux (rang 11 retiré, n = 11, sha256_reuni recalculé) → le lecteur accepte, la
      porte refuse (n ≠ 12 tranches au journal) ;
  A13 un octet du DERNIER morceau changé, rien recalculé → refus (aucun résultat avant la vérification).
  Et : le relevé intact passe la porte (`_morceaux_de_l_envoi` rend "") ; `_refus_de_l_envoi` appelle
  `_morceaux_de_l_envoi` (lecture de l'arbre syntaxique).
LES SABOTAGES (SABOTAGES, dans le nouveau code d'une copie de programmes/) : S01 « manquant » retiré · S02 « en trop »
retiré · S03 « en double » retiré · S04 lecture dans l'ordre des lignes du relevé · S05 sha256 par morceau non vérifié ·
S06 taille non vérifiée · S07 ordre alphabétique des fichiers au lieu de k · S08 en-tête des morceaux suivants non
vérifié · S09 sha256_reuni non vérifié · S10 « rien d'autre » retiré · S11 (porte) chaîne d'une autre marque acceptée ·
S12 (porte) n non confronté au journal · S13 résultat rendu sans la vérification des empreintes.

① RÔLE — Prouver qu'A-1294 ne change aucun chiffre du juge, et que ses défenses ont des dents.
② CONTEXTE D'APPEL — À la main ; le circuit des épreuves sur GitHub (tests/LANCEMENT_DES_EPREUVES.json). Ce
  programme se relance lui-même en « --cote ».
③ ENTRÉE — La racine d'un dépôt git qui contient le commit de base ; « --saboter » ou un nom de sabotage ; « --base ».
④ CONDITIONS D'ENTRÉE — numpy ; git ; sous la racine : les données du matériau (voir l'épreuve des séries
  quotidiennes), gouvernance/REGISTRE_REGLES.md, donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv ; le commit de
  base dans l'histoire (un clone superficiel ne l'a pas : code 2).
⑤ SORTIE — Le code de sortie dit en « CODE » ; une ligne par vérification et par sabotage.
  [rend: 1]
⑥ TRAITEMENT — ① le matériau (`fabriquer_le_materiau` de l'épreuve des séries quotidiennes) · ② les lignes par
  `series_des_versions`, coupées en 12, le bourrage · ③ le programme de base extrait par `git archive` · ④ les racines
  A et B · ⑤ le côté A, puis le côté B (Z0) : JSON égaux, attaques toutes conformes · ⑥ avec « --saboter » : chaque
  sabotage sur une copie de programmes/ de B, le côté B relancé en mode RAPIDE (① et les attaques seulement), il doit
  rougir.
⑦ UNITÉ — Euros par séance ; octets ; k en essais.
⑧ POURQUOI — R-731, R-732, R-734 ; superviseur R-759 du 05-12-2026, §2 point 3.
⑨ CE QUI CLOCHE — ① Les sabotages se rejouent en mode RAPIDE : ②, ③ et ④ (k, PBO, groupes) ne sont recalculés qu'en
  Z0, puisqu'aucun sabotage ne touche ce qui suit la lecture. ② Le registre des essais est VIDE des deux côtés (aucune
  autre stratégie jugée) : k ne compte que les versions. ③ La porte entière (`_refus_de_l_envoi`, git, reçu) n'est pas
  jouée ici : ④bis est éprouvé par sa fonction `_morceaux_de_l_envoi` et par l'arbre syntaxique ; la porte entière est
  l'affaire de la RÉPÉTITION GÉNÉRALE (EQ-RG, sur GitHub). ④ Les attaques sont des relevés FORGÉS à la main, par
  définition : seul le relevé de Z0 vient de l'écrivain officiel. ⑤ Le commit de base est figé (BASE) : l'épreuve
  compare au code d'AVANT la réparation, pas à la pointe de main.
⑩ EFFET — Dossiers temporaires, effacés ; n'écrit rien sous la racine.
⑪ TERMINAISON — Chaque relance « --cote » est bornée (TEMPS_D_UN_COTE) ; un dépassement compte comme rouge.
  [sort: oui — code de sortie]
"""
import csv
import hashlib
import importlib.util
import io
import json
import os
import pickle
import shutil
import subprocess
import sys
import tarfile
import tempfile

sys.dont_write_bytecode = True
BASE = "8f7aeda0151618c2d7d5d32ca1aae47dc1b23819"     # pointe d'origin/essai-seconde, sur laquelle A-1294 est écrite
TEMPS_D_UN_COTE = 600
SID, ESSAI = "C5E10-OBS-V1", "E01"
AVANT = "2026-12-05T02:00:00+01:00"
TAILLES_DES_MORCEAUX = [30, 7, 41, 12, 25, 3, 19, 33, 9, 27, 14, None]   # versions par morceau ; None : le reste
EPREUVE_DES_SERIES = "tests/EPREUVES_DES_SERIES_QUOTIDIENNES_Mer_02-12-2026.py"
OUTIL = "tests/outils/POSER_DES_SERIES_EN_MORCEAUX.py"
COPIES = ("gouvernance/REGISTRE_REGLES.md", "donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv")
K_ = "COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py"
JF_ = "JUGER_UNE_FICHE.py"
# (programme, texte présent UNE fois, remplaçant)
SABOTAGES = {
    "S01_manquant_retire": (K_, "    if manquants:\n", "    if False:\n"),
    "S02_en_trop_retire": (K_, "    if en_trop:\n", "    if False:\n"),
    "S03_en_double_retire": (K_, "    if doubles:\n", "    if False:\n"),
    "S04_ordre_des_lignes_du_releve": (K_, '    morceaux = sorted((int(l["k"]), l["fichier"], int(l["octets"]), '
                                           'l["sha256"]) for l in lignes)\n',
                                       '    morceaux = [(int(l["k"]), l["fichier"], int(l["octets"]), l["sha256"]) '
                                       'for l in lignes]\n'),
    "S05_sha_du_morceau_non_verifie": (K_, "        if flux.sha_par_k.get(k) != h:\n", "        if False:\n"),
    "S06_taille_non_verifiee": (K_, "        if taille != octets:\n", "        if False:\n"),
    "S07_ordre_alphabetique": (K_, '    morceaux = sorted((int(l["k"]), l["fichier"], int(l["octets"]), '
                                   'l["sha256"]) for l in lignes)\n',
                               '    morceaux = sorted(((int(l["k"]), l["fichier"], int(l["octets"]), l["sha256"]) '
                               'for l in lignes), key=lambda m: m[1])\n'),
    "S08_en_tete_suivant_non_verifie": (K_, "                    if premiere != self.entete:\n",
                                        "                    if False:\n"),
    "S09_sha_reuni_non_verifie": (K_, "    if flux.reuni.hexdigest() != reuni:\n", "    if False:\n"),
    "S10_rien_d_autre_retire": (K_, "    if presents != set(fichiers):\n", "    if False:\n"),
    "S14_reunion_au_centime_perdue": (JF_, "    return [j for j in range(len(colonnes)) if not liens[:j, j].any()], \"\"\n",
                                      "    return list(range(len(colonnes))), \"\"\n"),
    "S11_porte_autre_chaine": (JF_, '    if releve["chaine"] != attendue:\n', "    if False:\n"),
    "S12_porte_n_hors_journal": (JF_, '    if releve["n"] != len(temoignes):\n', "    if False:\n"),
    "S13_resultat_avant_verification": (K_, '    verification = _empreintes_du_flux(flux, ordre, releve["sha256_reuni"])\n',
                                        '    verification = ""\n'),
}


def charger(chemin, nom):
    """Charge un fichier Python par son chemin. ① RÔLE — importer l'épreuve des séries et l'outil. ② `main`, `cote`.
    ③ le chemin, un nom. ④ le fichier existe. ⑤ UNE valeur : le module. [rend: 1] ⑥ importlib. ⑦ —. ⑧ R-708 : le
    matériau et la pose se fabriquent par LEUR code. ⑨ —. ⑩ exécute le haut du module. ⑪ Rend la main. [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def canon(x):
    """Rend une forme JSON canonique. ① RÔLE — comparer A et B au JSON près. ② `cote`. ③ une valeur. ④ —. ⑤ UNE
    valeur. [rend: 1] ⑥ dictionnaires à clés texte, listes, flottants en repr (numpy compris), entiers numpy en int.
    ⑦ —. ⑧ superviseur : « flottants en repr ». ⑨ un type inconnu passe par repr(). ⑩ —. ⑪ Rend la main. [sort: non]"""
    if isinstance(x, dict):
        return {str(k): canon(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [canon(v) for v in x]
    if isinstance(x, bool) or x is None or isinstance(x, str):
        return x
    if isinstance(x, int):
        return x
    if isinstance(x, float):
        return "f:" + repr(x)
    if hasattr(x, "tolist"):
        return canon(x.tolist())
    if hasattr(x, "item"):
        return canon(x.item())
    return "r:" + repr(x)


def _octets_reunis(ch, fichiers):
    """Rend le flux « en-tête du premier + corps des suivants » de fichiers donnés, calculé À PART du lecteur.
    ① RÔLE — l'attaquant et le fichier unique de A. ② `fabriquer`, les attaques. ③ la chaîne, les fichiers dans
    l'ordre. ④ —. ⑤ UNE valeur : des octets. [rend: 1] ⑥ lire, retirer la première ligne des suivants. ⑦ octets.
    ⑧ indépendant de `_FluxDesMorceaux`. ⑨ —. ⑩ lit. ⑪ Rend la main. [sort: non]"""
    morceaux = []
    for i, f in enumerate(fichiers):
        b = open(os.path.join(ch, f), "rb").read()
        morceaux.append(b if i == 0 else b[b.index(b"\n") + 1:] if b"\n" in b else b"")
    return b"".join(morceaux)


def lire_releve(f):
    """Lit un relevé en lignes brutes. ① RÔLE — l'attaquant. ② les attaques. ③ le fichier. ④ —. ⑤ DEUX valeurs : les
    champs, les lignes. [rend: 2] ⑥ csv. ⑦ —. ⑧ —. ⑨ —. ⑩ lit. ⑪ Rend la main. [sort: non]"""
    with open(f, encoding="utf-8", newline="") as fh:
        r = csv.DictReader(fh)
        return list(r.fieldnames), list(r)


def ecrire_releve(f, champs, lignes):
    """Écrit un relevé FORGÉ. ① RÔLE — l'attaquant. ② les attaques. ③ fichier, champs, lignes. ④ —. ⑤ aucune.
    [rend: 0] ⑥ csv, « \\n ». ⑦ —. ⑧ un relevé forgé n'est jamais celui de l'écrivain. ⑨ —. ⑩ écrit.
    ⑪ Rend la main. [sort: non]"""
    with open(f, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=champs, lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)


def fabriquer(racine, travail, base):
    """Fabrique les racines A et B et rend leurs paramètres.

    ① RÔLE — Le terrain de l'épreuve EQ. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la racine éprouvée, un dossier de
    travail, le commit de base. ④ CONDITIONS D'ENTRÉE — voir l'en-tête. ⑤ SORTIE — UNE valeur : {A, B, fid, frontiere,
    fiche, versions_jouees, n} (chemins absolus). [rend: 1] ⑥ TRAITEMENT — ① matériau et lignes · ② découpage en 12
    et bourrage · ③ B : programmes/ éprouvés, copies, chaîne, morceaux et relevé par l'outil (écrivain officiel) ·
    ④ A : programmes/ de base, mêmes copies, même chaîne, fichier unique = flux réuni (son sha256 doit être celui du
    relevé de B). ⑦ UNITÉ — —. ⑧ POURQUOI — voir l'en-tête. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous `travail`.
    ⑪ TERMINAISON — Rend la main ; lève (git, données). [sort: non]"""
    sq = charger(os.path.join(racine, EPREUVE_DES_SERIES), "series_quotidiennes_eq")
    materiau = os.path.join(travail, "materiau.pkl")
    ecarts, description = sq.fabriquer_le_materiau(racine, materiau)
    if ecarts:
        raise ValueError("le jeu ne redonne pas le témoin (%d écarts)" % ecarts)
    mat = pickle.load(open(materiau, "rb"))
    import JOUER_LES_VERSIONS as JV          # chargé par le matériau, depuis la racine éprouvée
    import MODULE_JUGEMENT as MJ
    import MODULE_COURBE_DU_COMPTE as MCC
    lignes, _r = JV.series_des_versions(mat["jouees"], mat["ops"], mat["cours_du_jeu"], mat["cles"], mat["debut"],
                                        mat["derniere"], mat["frontiere"], MJ, MCC)
    outil = charger(os.path.join(racine, OUTIL), "outil_eq")
    morceaux = outil.decouper(lignes, TAILLES_DES_MORCEAUX)
    if len(morceaux) != 12:
        raise ValueError("découpage en %d morceaux, 12 attendus" % len(morceaux))
    # LE BOURRAGE : une ligne à 0 de la première version du morceau intérieur 5, une séance qu'elle n'a pas
    m5 = morceaux[5]
    v5 = m5[0][0]
    a_elle = {d for v, d, _g in m5 if v == v5}
    libre = sorted({d for _v, d, _g in lignes} - a_elle)[0]
    m5.append([v5, libre, 0.0])
    rang5 = {}
    for x in m5:
        rang5.setdefault(x[0], len(rang5))
    m5.sort(key=lambda l: (rang5[l[0]], l[1]))
    jouees = [v["id_version"] for v in mat["jouees"]]
    fid = lignes[0][0]
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    import VERIFIER_LA_CHAINE as VC
    import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as KR
    fiche = {"id": fid, C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: "%s %s %s" % (C.MARQUE_DE_MOULINETTE, SID, ESSAI)}
    racines = {}
    for cote in ("B", "A"):
        r = os.path.join(travail, cote)
        os.makedirs(r)
        for rel in COPIES:
            os.makedirs(os.path.dirname(os.path.join(r, rel)), exist_ok=True)
            shutil.copyfile(os.path.join(racine, rel), os.path.join(r, rel))
        racines[cote] = r
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(racines["B"], "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    p = subprocess.run(["git", "-C", racine, "archive", "--format=tar", base, "programmes"], capture_output=True)
    if p.returncode != 0:
        raise LookupError("commit de base %s absent de l'histoire : %s" % (base[:12], p.stderr.decode()[:200]))
    with tarfile.open(fileobj=io.BytesIO(p.stdout)) as t:
        t.extractall(racines["A"], filter="data") if hasattr(tarfile, "data_filter") else t.extractall(racines["A"])
    # LA CHAÎNE DE B : résultats assemblés (les versions jouées), puis morceaux et relevé par l'outil
    ch_b = VC.dossier(racines["B"], SID, ESSAI)
    os.makedirs(os.path.join(ch_b, "e2"))
    with open(os.path.join(ch_b, "e2", "RESULTATS_%s_%s.csv" % (SID, ESSAI)), "w", encoding="utf-8") as f:
        f.write("id_version\n" + "".join(v + "\n" for v in jouees))
    VC.temoigner(ch_b, "2-assembler", "e2/RESULTATS_%s_%s.csv" % (SID, ESSAI))
    releves = outil.poser(racines["B"], ch_b, morceaux, [fid], KR, VC, C)
    # LA MÊME CHAÎNE DANS A, et le FICHIER UNIQUE au chemin de la version
    shutil.copytree(ch_b, VC.dossier(racines["A"], SID, ESSAI))
    _champs, lr = lire_releve(os.path.join(racines["B"], releves[0]))
    unique = _octets_reunis(ch_b, [l["fichier"] for l in sorted(lr, key=lambda l: int(l["k"]))])
    if hashlib.sha256(unique).hexdigest() != lr[0]["sha256_reuni"]:
        raise ValueError("le fichier unique n'a pas le sha256_reuni du relevé de l'écrivain")
    f_a = os.path.join(racines["A"], C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=fid))
    os.makedirs(os.path.dirname(f_a))
    open(f_a, "wb").write(unique)
    return {"A": racines["A"], "B": racines["B"], "fid": fid, "frontiere": mat["frontiere"], "fiche": fiche,
            "jouees": jouees, "description": description, "octets_du_fichier_unique": len(unique),
            "lignes": len(lignes) + 1, "versions_avec_lignes": len({l[0] for l in lignes})}


def cote(prog, racine, params_f, sortie, mode):
    """Joue UN côté dans CE processus et écrit son JSON canonique dans `sortie`.

    ① RÔLE — Le côté A (ancien code, fichier unique) ou B (nouveau code, morceaux). ② CONTEXTE D'APPEL — `main` en
    « --cote ». ③ ENTRÉE — le dossier des programmes, la racine du côté, le fichier des paramètres, le fichier de
    sortie, le mode (« A », « B » ou « B-rapide »). ④ CONDITIONS D'ENTRÉE — lancé en `python3 -I`. ⑤ SORTIE — aucune
    (le fichier). [rend: 0] ⑥ TRAITEMENT — ① modules de `prog` seulement (vérifié) · ② registre des essais VIDE,
    frontière du matériau · ③ eq : ①, puis (hors mode rapide) ②, ③, ④ · ④ B : les attaques. ⑦ UNITÉ — —.
    ⑧ POURQUOI — chaque côté a son propre sys.path. ⑨ CE QUI CLOCHE — ⑨ ② de l'en-tête. ⑩ EFFET — écrit `sortie` ;
    copies temporaires pour les attaques. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    sys.path.insert(0, prog)
    import CONTRATS_DES_FICHIERS as C
    import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as KR
    import JUGER_UNE_FICHE as JF
    import TENIR_LE_REGISTRE_DES_ESSAIS as TR
    for m in (C, KR, JF, TR):
        assert os.path.dirname(os.path.abspath(m.__file__)) == os.path.abspath(prog), m.__file__
    params = json.load(open(params_f, encoding="utf-8"))
    fid, fiche = params["fid"], params["fiche"]
    TR.lire_le_registre = lambda racine: ({}, [])
    JF.JS.frontiere_au_calendrier = lambda fiche, racine=None: (params["frontiere"],)
    chemin = os.path.join(racine, C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=fid))

    def lire(r, ch_r, frontiere=None):
        """Le lecteur du juge de ce côté. ① RÔLE — ① et ④ de l'égalité. ② `cote`. ③ racine, chemin, frontière.
        ④ —. ⑤ DEUX valeurs. [rend: 2] ⑥ A : `lire_les_series_par_version` ; B : `lire_les_series_d_un_envoi`.
        ⑦ euros. ⑧ —. ⑨ —. ⑩ lit. ⑪ Rend la main. [sort: non]"""
        if mode == "A":
            return KR.lire_les_series_par_version(ch_r, frontiere)
        return KR.lire_les_series_d_un_envoi(r, ch_r, frontiere)

    par_version, raison = lire(racine, chemin)
    eq = {"1_lecteur": {"pickle_hex": pickle.dumps(par_version, 4).hex() if par_version is not None else None,
                        "raison": raison}}
    if mode != "B-rapide":
        k, d, r_k = KR.k_du_juge(racine, fid, AVANT)
        eq["2_k_du_juge"] = [k, d, r_k]
        # ③ LA RÉUNION AU CENTIME À PART (28-12-2026) : depuis le 18-12-2026 (Jean-Luc, 20h21, « 1 »), B réunit avant la PBO
        # les versions identiques au centime ; l'ancien code non, et leurs PBO ne peuvent plus être égales. L'égalité prouve
        # que LIRE EN MORCEAUX ne change rien : elle se fait donc sans la réunion, des deux côtés. Le vrai appel de B, la
        # réunion comprise, est rendu à côté, et `juger` recompte sur les séries de A ce qu'il a réuni.
        vrai = list(JF._surapprentissage(racine, fiche, None))
        if mode == "B":
            JF.representants_des_series_identiques = lambda colonnes: (list(range(len(colonnes))), "")
            sans = list(JF._surapprentissage(racine, fiche, None))
            if isinstance(sans[0], dict):
                sans[0].pop("representants_au_centime", None)
            eq["3_surapprentissage"] = sans
        else:
            eq["3_surapprentissage"] = vrai
        etats = {fid: {"jeu": {"ops": [], "cours": {}}, "seances_d_examen": ["2025-11-03", "2025-11-04"],
                       "fiche": fiche, "raisons": {}}}
        # ④ CE QUE PRÉPARE `_donnees_du_sharpe_de_l_envoi` HORS DES 30 % (superviseur §2 point 3 ④) : séries des 70 %,
        # complétées par les plates, groupes ONC sur les versions jouées — plafond EXPLICITE (le juge passe None, et le
        # contrôle des deux plafonds refuse ce matériau des deux côtés : voir ④bis)
        jouees = params["jouees"]
        pv70, r70 = lire(racine, chemin, params["frontiere"])
        complet, plates, r_c = JF.series_de_toutes_les_versions_jouees(pv70, jouees)
        cal = sorted({d for v in jouees for d in complet[v]})
        gains = {v: KR.aligner_sur_le_calendrier(complet[v], cal) for v in jouees}
        eq["4_groupes_hors_30"] = {"raison": r70 + r_c, "plates": plates, "seances": len(cal),
                                   "groupes": KR.grouper_les_versions_semblables(list(jouees), gains,
                                                                                 KR.ONC_PLAFOND_DES_GROUPES)}
        # ④bis l'appel du juge lui-même (son quatrième appel changé), avec un jeu des 30 % vide — HORS de l'égalité
        # depuis le lot ONC-REPLI (09-12-2026) : le code de base (A) refusait ce matériau (« plafond d'ONC
        # insuffisant »), le code éprouvé (B) rend des groupes et DIT la méthode ; `juger` confronte B à ④ de B
        hors_eq = {"4bis_donnees_du_sharpe_de_l_envoi": JF._donnees_du_sharpe_de_l_envoi(racine, [fid], etats, chemin),
                   "3_avec_la_reunion_au_centime": vrai}
    resultat = {"eq": canon(eq)}
    if mode != "B-rapide":
        resultat["hors_eq"] = canon(hors_eq)
    if mode != "A":
        resultat["attaques"] = attaques(KR, JF, C, racine, fid, eq["1_lecteur"]["pickle_hex"])
    with open(sortie, "w", encoding="utf-8") as f:
        json.dump(resultat, f, sort_keys=True, ensure_ascii=False)


def attaques(KR, JF, C, racine, fid, attendu_hex):
    """Joue les attaques A01 à A13 sur des copies neuves ; rend {nom : [conforme, détail]}.

    ① RÔLE — Chaque défense du lecteur et de la porte, seule face à son attaque. ② CONTEXTE D'APPEL — `cote` (B).
    ③ ENTRÉE — les modules de B, la racine B, la version, la sortie ① attendue. ④ CONDITIONS D'ENTRÉE — la racine B
    intacte. ⑤ SORTIE — UNE valeur : le dictionnaire. [rend: 1] ⑥ TRAITEMENT — voir l'en-tête, « LES ATTAQUES ».
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — ⑨ ④ de l'en-tête. ⑩ EFFET — copies temporaires, effacées.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    marque = (SID, ESSAI)
    rel = C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=fid)
    nom_ch = "CHAINE_%s_%s" % marque
    res = {}

    def terrain():
        """Une copie neuve de la chaîne et du relevé. ① RÔLE — isoler chaque attaque. ② `attaques`. ③ —. ④ —.
        ⑤ TROIS valeurs : racine, chaîne, relevé. [rend: 3] ⑥ copier. ⑦ —. ⑧ —. ⑨ —. ⑩ écrit. ⑪ Rend la main.
        [sort: non]"""
        w = tempfile.mkdtemp(prefix="eq_attaque_")
        shutil.copytree(os.path.join(racine, nom_ch), os.path.join(w, nom_ch))
        os.makedirs(os.path.dirname(os.path.join(w, rel)))
        shutil.copyfile(os.path.join(racine, rel), os.path.join(w, rel))
        return w, os.path.join(w, nom_ch), os.path.join(w, rel)

    def reuni(ch, lignes):
        """sha256 du flux, dans l'ordre (k, fichier), calculé à part. ① RÔLE — l'attaquant recalcule. ② les attaques.
        ③ la chaîne, les lignes. ④ —. ⑤ UNE valeur. [rend: 1] ⑥ `_octets_reunis`. ⑦ —. ⑧ —. ⑨ —. ⑩ lit.
        ⑪ Rend la main. [sort: non]"""
        ordre = [l["fichier"] for l in sorted(lignes, key=lambda l: (int(l["k"]), l["fichier"]))]
        return hashlib.sha256(_octets_reunis(ch, ordre)).hexdigest()

    def sha(p):
        """sha256 d'un fichier. ① ② ③ ④ — ⑤ UNE valeur. [rend: 1] ⑥ hashlib. ⑦ ⑧ ⑨ ⑩ ⑪ —. [sort: non]"""
        return hashlib.sha256(open(p, "rb").read()).hexdigest()

    def jouer(nom, forger, attente, porte=False):
        """Forge, lit, juge l'issue. ① RÔLE — une attaque. ② `attaques`. ③ le nom, la forge, l'attente (« refus »
        avec un mot, ou « accepte »), la porte. ④ —. ⑤ aucune. [rend: 0] ⑥ copie, forge, lecteur (et porte).
        ⑦ —. ⑧ —. ⑨ une exception est non conforme. ⑩ écrit `res`. ⑪ Rend la main. [sort: non]"""
        w, ch, f = terrain()
        try:
            champs, lignes = lire_releve(f)
            forger(ch, f, champs, lignes)
            pv, r = KR.lire_les_series_d_un_envoi(w, f)
            if porte:
                r_p = JF._morceaux_de_l_envoi(w, marque, rel)
                ok = pv is not None and bool(r_p) and attente in r_p
                res[nom] = [ok, "lecteur %s · porte : %s" % ("accepte" if pv is not None else r, r_p[:160])]
            elif attente == "accepte":
                ok = pv is not None and pickle.dumps(pv, 4).hex() == attendu_hex
                res[nom] = [ok, "accepté, même sortie ①" if ok else "sortie : %s" % (r or "différente")[:160]]
            else:
                ok = pv is None and attente in r
                res[nom] = [ok, (r or "ACCEPTÉ")[:160]]
        except Exception as e:  # noqa: BLE001 — R-734 : une chute est un rouge nommé
            res[nom] = [False, "EXCEPTION %s: %s" % (type(e).__name__, e)]
        finally:
            shutil.rmtree(w, ignore_errors=True)

    def a01(ch, f, champs, lignes):
        """Rang 5 retiré (ligne et fichier), n gardé, réuni recalculé. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        l5 = [l for l in lignes if l["k"] == "5"][0]
        os.remove(os.path.join(ch, l5["fichier"]))
        reste = [l for l in lignes if l["k"] != "5"]
        h = reuni(ch, reste)
        ecrire_releve(f, champs, [dict(l, sha256_reuni=h) for l in reste])

    def a02(ch, f, champs, lignes):
        """Rang 12 ajouté (fichier compris), n gardé. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        nouveau = "e2/tranche_12_SERIES_QUOTIDIENNES.csv"
        open(os.path.join(ch, nouveau), "wb").write(open(os.path.join(ch, lignes[0]["fichier"]), "rb").readline()
                                                    + b"BOURRAGE-EQ,2024-01-03,0.0\n")
        p = os.path.join(ch, nouveau)
        tout = lignes + [dict(lignes[0], k="12", fichier=nouveau, octets=str(os.path.getsize(p)), sha256=sha(p))]
        h = reuni(ch, tout)
        ecrire_releve(f, champs, [dict(l, sha256_reuni=h) for l in tout])

    def a03(ch, f, champs, lignes):
        """Deux lignes du rang 4. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        nouveau = "e2/tranche_4b_SERIES_QUOTIDIENNES.csv"
        open(os.path.join(ch, nouveau), "wb").write(open(os.path.join(ch, lignes[0]["fichier"]), "rb").readline()
                                                    + b"BOURRAGE-EQ,2024-01-03,0.0\n")
        p = os.path.join(ch, nouveau)
        tout = lignes + [dict(lignes[0], k="4", fichier=nouveau, octets=str(os.path.getsize(p)), sha256=sha(p))]
        h = reuni(ch, tout)
        ecrire_releve(f, champs, [dict(l, sha256_reuni=h) for l in tout])

    def a04(ch, f, champs, lignes):
        """Relevé à l'envers. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        ecrire_releve(f, champs, lignes[::-1])

    def changer_un_octet(p):
        """Change un chiffre au milieu d'un fichier, même taille. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        b = bytearray(open(p, "rb").read())
        i = len(b) // 2
        while not (48 <= b[i] <= 57 and b[i - 1] in b"0123456789"):
            i += 1
        b[i] = 48 + (b[i] - 48 + 1) % 10
        open(p, "wb").write(bytes(b))

    def a05(ch, f, champs, lignes):
        """Un octet du morceau 3, réuni recalculé. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        changer_un_octet(os.path.join(ch, [l for l in lignes if l["k"] == "3"][0]["fichier"]))
        h = reuni(ch, lignes)
        ecrire_releve(f, champs, [dict(l, sha256_reuni=h) for l in lignes])

    def a06(ch, f, champs, lignes):
        """Morceau 7 tronqué d'une ligne, sha256 et réuni recalculés, pas la taille. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        p = os.path.join(ch, [l for l in lignes if l["k"] == "7"][0]["fichier"])
        b = open(p, "rb").read()
        open(p, "wb").write(b[:b[:-1].rindex(b"\n") + 1])
        h = reuni(ch, lignes)
        ecrire_releve(f, champs, [dict(l, sha256_reuni=h, sha256=sha(p) if l["k"] == "7" else l["sha256"])
                                  for l in lignes])

    def a08(ch, f, champs, lignes):
        """En-tête du morceau 6 retiré ; taille, sha256 et réuni comme le lecteur sauterait la ligne. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        p = os.path.join(ch, [l for l in lignes if l["k"] == "6"][0]["fichier"])
        b = open(p, "rb").read()
        open(p, "wb").write(b[b.index(b"\n") + 1:])
        h = reuni(ch, lignes)
        ecrire_releve(f, champs, [dict(l, sha256_reuni=h, sha256=sha(p), octets=str(os.path.getsize(p)))
                                  if l["k"] == "6" else dict(l, sha256_reuni=h) for l in lignes])

    def a09(ch, f, champs, lignes):
        """Fichiers des rangs 2 et 3 échangés, réuni gardé. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        par = {l["k"]: l for l in lignes}
        l2, l3 = dict(par["3"], k="2"), dict(par["2"], k="3")
        ecrire_releve(f, champs, [l2 if l["k"] == "2" else l3 if l["k"] == "3" else l for l in lignes])

    def a10(ch, f, champs, lignes):
        """L'assemblé remis dans la chaîne. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        ordre = [l["fichier"] for l in sorted(lignes, key=lambda l: int(l["k"]))]
        open(os.path.join(ch, "e2", "RESULTATS_%s_%s%s" % (SID, ESSAI, C.SUFFIXE_DES_SERIES_A_COTE)), "wb").write(
            _octets_reunis(ch, ordre))

    def a11(ch, f, champs, lignes):
        """Le relevé nomme une copie de la chaîne sous un autre nom. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        autre = "CHAINE_AUTRE-MARQUE_E01"
        shutil.copytree(ch, os.path.join(os.path.dirname(ch), autre))
        ecrire_releve(f, champs, [dict(l, chaine=autre) for l in lignes])

    def a12(ch, f, champs, lignes):
        """Relevé cohérent à 11 morceaux. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        l11 = [l for l in lignes if l["k"] == "11"][0]
        os.remove(os.path.join(ch, l11["fichier"]))
        reste = [l for l in lignes if l["k"] != "11"]
        h = reuni(ch, reste)
        ecrire_releve(f, champs, [dict(l, sha256_reuni=h, n="11") for l in reste])

    def a13(ch, f, champs, lignes):
        """Un octet du DERNIER morceau, rien recalculé. ① RÔLE — forger cette attaque. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — la chaîne
        copiée, le relevé, ses champs, ses lignes (pour changer_un_octet : un fichier). ④ CONDITIONS D'ENTRÉE —
        une copie neuve. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — voir la phrase ci-dessus. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — l'en-tête, « LES ATTAQUES ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans la copie.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        changer_un_octet(os.path.join(ch, [l for l in lignes if l["k"] == "11"][0]["fichier"]))

    jouer("A00_releve_intact_lu", lambda *a: None, "accepte")
    jouer("A01_morceau_absent", a01, "manquant")
    jouer("A02_morceau_en_trop", a02, "hors de 0 à")
    jouer("A03_rang_en_double", a03, "en double")
    jouer("A04_releve_permute_accepte", a04, "accepte")
    jouer("A05_octet_change", a05, "CHANGÉ")
    jouer("A06_morceau_tronque", a06, "octets")
    jouer("A08_en_tete_suivant", a08, "première ligne")
    jouer("A09_ordre_change", a09, "flux réuni")
    jouer("A10_assemble_remis", a10, "d'autres séries")
    jouer("A11_porte_autre_chaine", a11, "nomme la chaîne", porte=True)
    jouer("A12_porte_n_hors_journal", a12, "journal", porte=True)
    jouer("A13_dernier_morceau_change", a13, "CHANGÉ")
    # la porte laisse passer le relevé intact, et `_refus_de_l_envoi` l'appelle
    w, _ch, _f = terrain()
    try:
        r_p = JF._morceaux_de_l_envoi(w, marque, rel)
        res["P00_porte_releve_intact"] = [r_p == "", r_p[:160] or "rien à redire"]
    finally:
        shutil.rmtree(w, ignore_errors=True)
    import ast
    src = open(JF.__file__, encoding="utf-8").read()
    f = [n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef) and n.name == "_refus_de_l_envoi"][0]
    appels = [ast.unparse(n.func) for n in ast.walk(f) if isinstance(n, ast.Call)]
    res["P01_refus_de_l_envoi_appelle_la_porte_des_morceaux"] = ["_morceaux_de_l_envoi" in appels,
                                                                  "%d appel(s)" % appels.count("_morceaux_de_l_envoi")]
    return res


def lancer_un_cote(prog, racine, params_f, mode, travail):
    """Relance ce fichier en « --cote » (python3 -I) ; rend (code, JSON ou None, sortie). ① RÔLE — isoler chaque côté.
    ② `main`. ③ programmes, racine, paramètres, mode, dossier. ④ —. ⑤ TROIS valeurs. [rend: 3] ⑥ subprocess borné.
    ⑦ —. ⑧ superviseur : « chaque côté est lancé en sous-processus python3 -I, avec son propre sys.path ». ⑨ —.
    ⑩ écrit un fichier de sortie. ⑪ Rend la main ; borné à TEMPS_D_UN_COTE. [sort: non]"""
    sortie = tempfile.mktemp(prefix="eq_%s_" % mode, suffix=".json", dir=travail)
    try:
        p = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), "--cote", prog, racine, params_f,
                            sortie, mode], capture_output=True, text=True, timeout=TEMPS_D_UN_COTE)
    except subprocess.TimeoutExpired:
        return 1, None, "DÉLAI DÉPASSÉ"
    octets = open(sortie, "rb").read() if os.path.exists(sortie) else None
    return p.returncode, octets, (p.stdout + p.stderr)[-1500:]


# Le mode rapide ne calcule pas ③ : le sabotage de la réunion au centime se joue en entier.
SABOTAGES_EN_MODE_ENTIER = ("S14_reunion_au_centime_perdue",)


def juger(octets_a, octets_b, rapide):
    """Compare et rend (vert, lignes). ① RÔLE — l'exigence. ② `main`. ③ JSON de A, de B, le mode. ④ —. ⑤ DEUX valeurs.
    [rend: 2] ⑥ eq de B (le seul ① en mode rapide) égal, À L'OCTET, à celui de A ; chaque attaque conforme. ⑦ —.
    ⑧ superviseur : « les octets JSON de A et de B sont égaux ». ⑨ —. ⑩ —. ⑪ Rend la main. [sort: non]"""
    a, b = json.loads(octets_a), json.loads(octets_b)
    lignes, vert = [], True
    if not rapide:
        # LA RÉUNION AU CENTIME (28-12-2026 ; voir ③ de `cote`) : le nombre de séries distinctes que le vrai appel de B dit
        # comparer est refait sur les séries LUES PAR A, sans le programme (gains arrondis au centime, avant la
        # frontière, une version sans opération = zéro) ; les 250 versions restent toutes comptées comme essais.
        m3_b = ((b.get("hors_eq") or {}).get("3_avec_la_reunion_au_centime") or [None])[0]
        dit = (m3_b or {}).get("representants_au_centime")
        series_a = pickle.loads(bytes.fromhex(a["eq"]["1_lecteur"]["pickle_hex"]))
        front = (m3_b or {}).get("frontiere_70_30") or ""
        distinctes = {tuple(sorted((d, round(g * 100)) for d, g in s.items() if d < front and round(g * 100)))
                      for s in series_a.values()}
        n_versions = (m3_b or {}).get("nombre_d_essais")
        plates = a["eq"]["4_groupes_hors_30"].get("plates") or 0
        attendu = len(distinctes | ({()} if plates else set()))
        ok = dit == attendu and 1 < attendu < n_versions == len(series_a) + plates and "pbo" in m3_b
        vert &= ok
        lignes.append("  %s réunion au centime (B) : %s séries distinctes dites, %s recomptées sur A, pour %s versions"
                      % ("VERT " if ok else "ROUGE", dit, attendu, n_versions))
    eq_a = {"1_lecteur": a["eq"]["1_lecteur"]} if rapide else a["eq"]
    for cle in sorted(eq_a):
        ja = json.dumps(eq_a[cle], sort_keys=True, ensure_ascii=False).encode("utf-8")
        jb = json.dumps(b["eq"].get(cle), sort_keys=True, ensure_ascii=False).encode("utf-8")
        ok = ja == jb
        vert &= ok
        lignes.append("  %s EQ %s : A %d octets · B %d octets%s" % ("VERT " if ok else "ROUGE", cle, len(ja), len(jb),
                                                                  "" if ok else " — DIFFÈRENT"))
    if not rapide:
        # DEUX VIDES ÉGAUX NE PROUVENT RIEN : chaque mesure comparée doit exister (R-731)
        e = a["eq"]
        k, _d, r_k = e["2_k_du_juge"]
        m3, r3 = e["3_surapprentissage"]
        g4 = e["4_groupes_hors_30"]
        pleins = (e["1_lecteur"]["pickle_hex"] is not None and isinstance(k, int) and k >= 1 and not r_k
                  and isinstance(m3, dict) and not r3 and not g4.get("raison") and bool(g4.get("groupes"))
                  and g4.get("plates") == 1)
        vert &= pleins
        lignes.append("  %s EQ non vides : séries lues %s · k = %s %s · PBO mesurée sur %s versions %s · groupes %s, "
                      "plates %s %s" % ("VERT " if pleins else "ROUGE", e["1_lecteur"]["pickle_hex"] is not None, k,
                                        r_k[:60], (m3 or {}).get("nombre_d_essais"), r3[:60],
                                        len(g4.get("groupes") or []), g4.get("plates"), g4.get("raison", "")[:120]))
        # ④bis (lot ONC-REPLI, 09-12-2026) : la porte ne refuse plus ce matériau ; elle rend des groupes et DIT la
        # méthode — « ONC » : les groupes de ④ (même plafond, même graine, même premier passage) ; « REPLI_BONFERRONI » :
        # chaque version jouée seule, avec une raison. Jamais une raison de refus, jamais une méthode muette.
        # LOT ONC-ECLATE (09-12-2026) : « ONC_ECLATE » — chaque groupe de B est INCLUS dans un groupe de ④ (ONC brut au
        # plafond), il y en a au moins autant, et la raison donne le compte d'ONC sur les versions VIVANTES (« ONC rend
        # <groupes de ④ moins les plates> groupes » : une version plate forme son groupe hors d'ONC).
        d4 = (b.get("hors_eq") or {}).get("4bis_donnees_du_sharpe_de_l_envoi") or {}
        g4b = b["eq"]["4_groupes_hors_30"].get("groupes") or []
        meth = d4.get("methode_du_nombre_d_essais")
        seuls = sorted([v] for g in g4b for v in g)
        d4g = d4.get("groupes") or []
        affine = (sorted(v for g in d4g for v in g) == sorted(v for g in g4b for v in g) and len(d4g) >= len(g4b)
                  and all(any(set(g) <= set(h) for h in g4b) for g in d4g))
        bon4 = (not d4.get("raison") and bool(d4.get("groupes"))
                and ((meth == "ONC" and d4.get("groupes") == g4b and d4.get("raison_de_la_methode") == "")
                     or (meth == "REPLI_BONFERRONI" and d4.get("groupes") == seuls
                         and bool(d4.get("raison_de_la_methode")))
                     or (meth == "ONC_ECLATE" and affine
                         and ("ONC rend %d groupes" % (len(g4b) - (b["eq"]["4_groupes_hors_30"].get("plates") or 0)))
                         in str(d4.get("raison_de_la_methode")))))
        vert &= bon4
        lignes.append("  %s 4bis porte du juge (B) : groupes %d, méthode %s%s · raison %r" % (
            "VERT " if bon4 else "ROUGE", len(d4.get("groupes") or []), meth,
            (" — %s" % d4.get("raison_de_la_methode", "")[:100]) if d4.get("raison_de_la_methode") else "",
            str(d4.get("raison", ""))[:120]))
        ja = json.dumps(a["eq"], sort_keys=True, ensure_ascii=False).encode("utf-8")
        jb = json.dumps(b["eq"], sort_keys=True, ensure_ascii=False).encode("utf-8")
        vert &= ja == jb
        lignes.append("  %s EQ ensemble : sha256 A %s · B %s" % ("VERT " if ja == jb else "ROUGE",
                                                                 hashlib.sha256(ja).hexdigest()[:16],
                                                                 hashlib.sha256(jb).hexdigest()[:16]))
    for nom, (ok, detail) in sorted(b.get("attaques", {}).items()):
        vert &= ok
        lignes.append("  %s %s : %s" % ("VERT " if ok else "ROUGE", nom, detail))
    return vert, lignes


def main(argv):
    """La ligne de commande. ① RÔLE — fabriquer, jouer Z0, puis les sabotages. ② `__main__`. ③ `argv`. ④ voir
    l'en-tête. ⑤ UNE valeur : le code. [rend: 1] ⑥ voir l'en-tête ⑥. ⑦ —. ⑧ R-731, R-734. ⑨ voir l'en-tête.
    ⑩ dossiers temporaires. ⑪ Rend la main. [sort: non]"""
    if len(argv) == 7 and argv[1] == "--cote":
        cote(argv[2], argv[3], argv[4], argv[5], argv[6])
        return 0
    args = list(argv[1:])
    base = BASE
    if "--base" in args:
        i = args.index("--base")
        base = args[i + 1]
        del args[i:i + 2]
    pos = [a for a in args if not a.startswith("--")]
    demande = [a for a in args if a.startswith("--")] + [a for a in pos[1:]]
    if len(pos) < 1 or len(demande) > 1 or (demande and demande[0] != "--saboter" and demande[0] not in SABOTAGES):
        print(__doc__.split("LE SENS")[0])
        return 2
    racine = os.path.abspath(pos[0])
    for nom, (prog_f, avant, _apres) in SABOTAGES.items():
        n = open(os.path.join(racine, "programmes", prog_f), encoding="utf-8").read().count(avant)
        if n != 1:
            print("IMPOSSIBLE — ancre du sabotage %s trouvée %d fois dans %s" % (nom, n, prog_f))
            return 2
    zone = "/dev/shm" if os.path.isdir("/dev/shm") and os.access("/dev/shm", os.W_OK) else None
    travail = tempfile.mkdtemp(prefix="eq_series_", dir=zone)
    try:
        try:
            p = fabriquer(racine, travail, base)
        except (LookupError, OSError, ValueError, KeyError) as e:
            print("IMPOSSIBLE — terrain : %s: %s" % (type(e).__name__, e))
            return 2
        print("== matériau : %s" % p.pop("description"))
        print("== découpage : 12 morceaux (versions par morceau %s), %d lignes avec le bourrage, fichier unique %d octets"
              % (TAILLES_DES_MORCEAUX, p["lignes"], p["octets_du_fichier_unique"]))
        params_f = os.path.join(travail, "params.json")
        json.dump(p, open(params_f, "w", encoding="utf-8"))
        code_a, ja, s_a = lancer_un_cote(os.path.join(p["A"], "programmes"), p["A"], params_f, "A", travail)
        if code_a != 0 or ja is None:
            print("IMPOSSIBLE — côté A (code de base %s) : %s" % (base[:12], s_a))
            return 2
        code_b, jb, s_b = lancer_un_cote(os.path.join(p["B"], "programmes"), p["B"], params_f, "B", travail)
        if code_b != 0 or jb is None:
            print("❌ Z0 — côté B tombé : %s" % s_b)
            return 1
        vert, lignes = juger(ja, jb, False)
        print("== Z0 (A : code du commit %s, fichier unique · B : code éprouvé, 12 morceaux)" % base[:12])
        print("\n".join(lignes))
        if not vert:
            print("VERDICT : NON CONFORME (Z0 rouge)")
            return 1
        if not demande:
            print("VERDICT : conforme")
            return 0
        noms = list(SABOTAGES) if demande[0] == "--saboter" else [demande[0]]
        muets = []
        for nom in noms:
            prog_f, avant, apres = SABOTAGES[nom]
            prog = os.path.join(travail, "sab_" + nom)
            shutil.copytree(os.path.join(p["B"], "programmes"), prog, ignore=shutil.ignore_patterns("__pycache__"))
            f = os.path.join(prog, prog_f)
            texte = open(f, encoding="utf-8").read()
            open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
            mode_b = "B" if nom in SABOTAGES_EN_MODE_ENTIER else "B-rapide"
            code, js, s = lancer_un_cote(prog, p["B"], params_f, mode_b, travail)
            if code != 0 or js is None:
                print("  MORD   %s : le côté B tombe (%s)" % (nom, s.strip().splitlines()[-1][:160] if s.strip() else code))
            else:
                v, l = juger(ja, js, mode_b != "B")
                rouges = [x.strip() for x in l if x.strip().startswith("ROUGE")]
                if v:
                    muets.append(nom)
                    print("  MUET   %s : aucune vérification ne rougit" % nom)
                else:
                    print("  MORD   %s : %s" % (nom, rouges[0][:200]))
            shutil.rmtree(prog, ignore_errors=True)
        print("SABOTAGES : %d joués · %d mordent · %d muets %s" % (len(noms), len(noms) - len(muets), len(muets),
                                                                    muets))
        if muets:
            print("VERDICT : NON CONFORME (sabotage muet)")
            return 1
        print("VERDICT : conforme")
        return 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
