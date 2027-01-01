#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_PORTES_DU_PREMIER_VERDICT — les deux portes d'avant le premier verdict réel, puis leurs sabotages.
Écrit le Jeu 10-12-2026 (Paris), branche travail-portes-du-premier-verdict (A-1371 ①). Simulation uniquement : aucun
ordre réel, jamais. N'écrit que dans des dossiers temporaires ; ne joue aucune stratégie.

USAGE
    python3 -B tests/EPREUVES_DES_PORTES_DU_PREMIER_VERDICT_Jeu_10-12-2026.py <racine> [--saboter]
    python3 -B tests/EPREUVES_DES_PORTES_DU_PREMIER_VERDICT_Jeu_10-12-2026.py --un-cas <CAS> <racine>   (prouveur)

LE SENS EN TÊTE. Deux lignes de la grille R-505 v2 retenaient tout verdict par leur seul état DÉCIDÉ_NON_BRANCHÉ :
E5-K-CALIBRAGE-VERT (« avant le premier verdict réel, l'épreuve EssaisRessemblance est verte », A-1349) et P-BANC
(« la méthode entière passe le banc des stratégies simulées, puis les experts et Cowork », A-1094). Elles sont branchées
sur programmes/PORTES_DU_PREMIER_VERDICT.py, que la porte du juge appelle (`JUGER_UNE_FICHE._refus_de_la_grille`).
Cette épreuve prouve que chaque porte REFUSE ce qu'elle doit refuser et OUVRE quand la condition est vraie.
CAS DU CALIBRAGE (dépôts git fabriqués : un commit A, HEAD = B enfant de A qui n'ajoute qu'une note sous echanges/ —
A et B portent donc le MÊME CODE au sens d'`INSTALLER.meme_code` (A-1433, 12-12-2026) —, un commit Z hors de l'histoire
de HEAD, et des branches de résultat refs/remotes/origin/epreuves-longues/<passage>/<CODE> comme celles du circuit) :
  C1 — VRAIES LIGNES (R-732) : les RESULTAT.json réels des passages 48339874441 (code 1, « CALIBRAGE : NON REPRODUIT »,
       09-12-2026) et 48506130776 (code 0, « CALIBRAGE : REPRODUIT », travail-essai-banc, 10-12-2026), recopiés à
       l'octet sauf leur « pointe_jouee », placée l'un sur A, l'autre sur Z : la situation mesurée sur main le
       10-12-2026 — refus qui nomme 48339874441 et le code 1.
  C2 — vert : passage 9 rouge puis passage 10 vert sur A, et un passage 11 ROUGE d'un AUTRE code sur HEAD → [].
  C3 — un plus récent rouge sur HEAD ne se rattrape pas par un plus ancien vert → refus.
  C4 — un seul résultat, vert, sur Z (hors de l'histoire) → refus « aucun résultat ».
  C5 — un résultat plus récent illisible → refus ; C6 — « code_de_sortie » false de JSON → refus ; C7 — racine sans git
       → refus (HEAD illisible).
  C8 — (superviseur R-759 du 10-12-2026, défaut 1) la racine est un sous-dossier sans .git d'un dépôt vert : git
       remonterait au parent → refus « pas le sommet » ; le sommet du même dépôt, lui, est vert.
  C9 — (défaut 2) calibrage vert, mais un fichier suivi modifié, ou un fichier non suivi ajouté → refus « arbre de
       travail » ; le même dépôt propre est vert.
  C12 — (A-1433, R8-2 du RELU de Cowork du 12-12-2026 à 11h15) vert sur B, puis un commit qui change du CODE (f.txt)
       devient HEAD → refus « aucun résultat … joué sur le même code », qui compte 1 passage sur un ancêtre périmé.
  C13 — (A-1433) vert sur B, puis un commit qui ne change QUE echanges/ devient HEAD → [] (le même code).
CAS DU BANC (dossiers de constats fabriqués) :
  B1 — VRAI DOSSIER (R-732) : gouvernance/constats_p_banc de la racine ; le nombre de refus égale celui d'une lecture
       indépendante du dernier constat (conditions non remplies) — vrai aujourd'hui (3) comme demain.
  B2 — constat complet (forme v2 : 0 validée sur 96 aux deux bancs) → [] ; B3 — le plus récent fait foi (experts non remplie) ; B4 — forme ou date fausses ;
  B5 — « remplie » en texte, ou sans source → refus ; B6 — dossier absent, ou seul un nom presque juste → refus.
  B7 — (non-bloquant 4) le constat qui fait foi daté dans le futur (heure de Paris), ou d'une heure impossible
       (« 25h99 ») → refus ; daté d'une minute avant maintenant → ouvert.
  B8 — (A-1381) la condition « banc » remplie exige les chiffres des deux bancs (n, validees, borne_haute, reglage) ;
       la borne haute est RECALCULÉE (Wilson, z = 1,96) et doit valoir au plus 0,05 ; détail des sous-cas au cas.
  B9 — (superviseur R-759 du 10-12-2026, point 1) une borne NaN ou −Infinity, un n NaN → refus « non fini » ; avant
       la réparation, la borne NaN ouvrait la porte.
  B10 — (point 2, A-1381) vraies_jugees et vraies_reconnues exigés du banc ordinaire (manquant, hors bornes, en
       flottant → refus), AUCUN seuil (0/40 et 40/40 ouvrent), et affichés.
  B11 — (PC-4, 11-12-2026) le banc des tricheurs ne joue aucune vraie stratégie : ses VRAIS chiffres (assemblage
       48680599922, 0 validée sur 176, sans chiffre de vraies) ouvrent la porte ; un chiffre de vraies inventé, ou
       même nul, y est refusé ; l'ordinaire reste tenu de les porter ; l'affichage dit « sans objet ».
  B12 — (A-1477, décision de Jean-Luc du Mer 16-12-2026 à 12h25) chaque banc déclare son DÉNOMINATEUR, celui du contrat
       (ordinaire : toutes les idées sans talent essayées ; tricheurs : les seules arrivées au juge) — absent ou
       contraire → refus ; le banc ordinaire porte ses chiffres PAR DÉRIVE, qui recomposent le total — absents,
       illisibles ou faux → refus ; VRAIES LIGNES (R-732) : le vrai B1 du passage 49736591481 (1/192, borne 0,0289)
       avec le vrai banc des tricheurs → OUVERT ; le même B1 compté sur les 28 versions envoyées → refusé ;
       l'affichage dit le dénominateur et « dérive 0.12 : 1/32, borne [0.6 ; 15.7] % ».
  B13 — (A-1481, décision de Jean-Luc du Mer 16-12-2026 à 13h53, « 1 » ; défaut PB-1 de Cowork) le « banc ordinaire »
       est DEUX bancs, « B1 » et « B2 », exigés ENSEMBLE : B1 passe et B2 échoue, B2 passe et B1 échoue, l'un des deux
       absent, l'ancienne clé « ordinaire », B2 sans dérives, sans vraies ou compté sur les arrivées → refus ; le vrai
       B1 avec B2 0/96 et le vrai banc des tricheurs → OUVERT ; l'affichage a une ligne par banc et dit leur provenance ;
       GARDE (16-12-2026) : le vrai B1 recopié sous « B2 », même au réglage réécrit ou à la borne retouchée dans la
       tolérance (0.02891 au lieu de 0.0289, défaut PB-7 de Cowork) → refus « IDENTIQUES » ; la même copie à la
       dérive « 0 » coupée en « 0 » et « 0.0 » (sonde du superviseur R-759) → refus « même dérive écrite deux fois »
       au test d'entrée ; B1 et B2 qui diffèrent d'un seul compte (une vraie reconnue, ou le détail par dérive) →
       OUVERT.
       Depuis A-1481, dans les cas B8 à B12 et W2, le banc nommé « B1 » tient le rôle que tenait « ordinaire ».
  W1 — (R-708) une seule fourchette de Wilson numérique, `MODULE_JUGEMENT.bornes_de_wilson`, que le banc appelle.
  W2 — (point 3, R-708) un seul test d'entrée des chiffres, `_raison_contre_les_chiffres`, que la porte ET
       l'affichage appellent : ils s'accordent sur une borne NaN, et une sonde mise à sa place se lit dans les deux.
CAS DE LA PORTE : P1 — les deux ouvertes ensemble (constat COMMITÉ : l'arbre reste propre) → [] ; J1 — la porte réelle du juge, sur la racine, rend EXACTEMENT
  refus_du_calibrage + refus_du_banc (préfixe du contrat), jamais vide quand l'une refuse (P-BANC ouverte le 18-12-2026, constat de 12h18).
① RÔLE — Éprouver ces propriétés ; puis chaque sabotage doit faire rougir SON cas (R-731).
② CONTEXTE D'APPEL — À la main avant toute livraison qui touche les portes ; sur GitHub (code PortesPremierVerdict) ;
  le prouveur des lignes (`--un-cas`).
③ ENTRÉE — la racine d'un dépôt (copie ou arbre de travail ; rien n'y est écrit) ; git installé.
④ CONDITIONS D'ENTRÉE — programmes/ sous la racine.
⑤ SORTIE — Un code : 0 tout vert (et, avec --saboter, chaque sabotage mord) ; 1 sinon ; 2 usage.
⑥ TRAITEMENT — chaque cas dans un processus neuf ; un sabotage : une copie de programmes/ (et gouvernance/ pour B1, J1),
  un texte remplacé (une occurrence exactement), le cas visé rejoué.
⑦ UNITÉ — —
⑧ POURQUOI — R-731, R-732, R-734.
⑨ CE QUI CLOCHE — 34 cas, 67 sabotages, comptés par len(CAS) et len(SABOTAGES) le 19-12-2026 après la pré-relecture
  du même jour (C16 ③ et ④, S65 et S66). Avant : 34 cas, 65 sabotages le 19-12-2026 après A-1535 (C14 à
  C16, S61 à S64 : les fichiers écrits sur main par les robots ne périment plus le calibrage ; S2, S36, S37 recalés sur
  la ligne `meme_code_du_calibrage`, S38 sur le paramètre `ecrits_sur_main`). Avant : 31 cas, 61 sabotages (compte du
  19-12-2026 ; la ligne suivante, du 16-12-2026, n'avait pas été recomptée depuis). Avant : 30 cas, 59 sabotages, comptés par len(CAS) et len(SABOTAGES) le 16-12-2026 après la correction (a)
  du superviseur R-759, tour 7 (B13 k6, k7 et S58 ajoutés : la garde compare le détail par dérive SANS ses clés). Avant :
  30 cas, 58 sabotages après la reprise à la
  racine demandée par le superviseur R-759 (B13 k4, k5, m et S55 à S57 ajoutés ; S54 recalé sur la liste des comptes
  du contrat, CONTRATS.COMPTES_COMPARES_ENTRE_BANCS). Avant : 30 cas, 55 sabotages après la réparation
  PB-7 (B13 k3 et S54 ajoutés : la garde des bancs identiques ne compare que les comptes, jamais la borne écrite).
  Avant : 30 cas, 54 sabotages le 16-12-2026 après la garde des
  bancs identiques (B13 k, k2, l et S53 ajoutés ; B2 par défaut à 29/40 vraies reconnues pour différer de B1).
  Avant : 30 cas, 53 sabotages le 16-12-2026 après A-1481 (B13 et
  S45 à S52 ajoutés ; B8 h, B10 e et f, B11 e et W2 attendent trois lignes d'affichage, une par banc). Avant : 29 cas,
  45 sabotages le 16-12-2026 (B12, S39 à S44 ajoutés pour A-1477 ; B8 h, B10 e et f, B11 e lisent l'affichage sans la ligne « PAR TYPE DE MARCHÉ »). Avant : 28 cas, 39
  sabotages le 12-12-2026 (C12, C13, S36 à S38
  ajoutés pour A-1433 ; le dépôt fabriqué recalé : B n'ajoute plus qu'une note sous echanges/, sans quoi les résultats
  posés sur A ne vaudraient plus pour B ; P1 recalé : le calibrage est posé après le commit du constat). Avant le
  12-12-2026 : 26 cas et 36 sabotages par len(), alors que ce texte disait « 25 cas, 35 sabotages » (B11, S34 et S35 ajoutés le 11-12-2026 pour PC-4 ; S28 à S32 recalés) (S27 à S32 ajoutés le 10-12-2026 au soir, points 1 à 3 du superviseur R-759 ;
  C10 et S33 le 11-12-2026 : séparateur des raisons du juge, E5G rouge au passage 48658236985 ; recalés le même jour
  sur l'assemblage réel, `JUGER_UNE_FICHE._refus_de_la_grille`, après le superviseur R-759).
  Un entier géant (10**400) n'est pas éprouvé par un cas (seulement mesuré à la main sur `math.isfinite`) ; le
  constat RÉEL n'a pas encore la condition « banc » remplie ; depuis le 16-12-2026, B12 lit le vrai assemblage B1
  (tests/donnees_banc_b1/ASSEMBLAGE_B1_49736591481.txt, recopié de l'assemblage du Chat, pas relu contre GitHub par
  cette épreuve) pour l'ordinaire ; pour les tricheurs, B11 et B12 lisent le vrai assemblage 48680599922. Le nombre
  d'idées ARRIVÉES au juge n'est pas dans l'assemblage B1 : B12 i prend les VERSIONS envoyées (28), un majorant. Le clone superficiel n'est pas éprouvé (aucun cas ne fabrique de clone « --depth ») ; J1 ne prouve
  que l'appel, pas l'ordre des raisons ; aucun cas ne joue un vrai passage GitHub (les branches sont fabriquées).
⑩ EFFET — Écrit et efface des dossiers temporaires ; affiche.
⑪ TERMINAISON — Rend la main ; chaque processus fils est borné à 900 s, chaque git à 60 s.
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
CODE = "EssaisRessemblance"
# R-732 : deux RESULTAT.json réels, recopiés à l'octet depuis origin/epreuves-longues/<passage>/EssaisRessemblance
# (lus par git show le 10-12-2026) ; seule « pointe_jouee » est remplacée par `_resultat` (ancre POINTE).
VRAI_ROUGE_48339874441 = ('{\n "code_epreuve": "EssaisRessemblance",\n "delai_secondes": 19131,\n "pointe_jouee": '
                          '"a39ad9f56b2e15592a2fe9f32756da5d6f4b15dd",\n "chemin": "programmes/COMPTER_LES_ESSAIS_PAR_'
                          'RESSEMBLANCE.py",\n "arguments": [\n  "{copie}",\n  "--calibrer-c5",\n  "--processus=2"\n ],\n '
                          '"debut": "2026-12-09 17:10:53",\n "fin": "2026-12-09 17:18:34",\n "duree_secondes": 460,\n '
                          '"code_de_sortie": 1\n}\n')
VRAI_VERT_48506130776 = ('{\n "code_epreuve": "EssaisRessemblance",\n "delai_secondes": 19129,\n "pointe_jouee": '
                         '"84f18d4e992ab6285ed5af28f90a385ffaf5fffd",\n "chemin": "programmes/COMPTER_LES_ESSAIS_PAR_'
                         'RESSEMBLANCE.py",\n "arguments": [\n  "{copie}",\n  "--calibrer-c5",\n  "--processus=2"\n ],\n '
                         '"debut": "2026-12-10 09:38:00",\n "fin": "2026-12-10 09:44:28",\n "duree_secondes": 388,\n '
                         '"code_de_sortie": 0\n}\n')


def _pv(racine):
    """Charge programmes/PORTES_DU_PREMIER_VERDICT.py de la racine. ①charger ②les cas ③racine ④— ⑤le module ⑥importlib
    ⑦— ⑧la copie sabotée est celle chargée ⑨— ⑩exécute le module ⑪rend. [rend: 1] [sort: non]"""
    p = os.path.join(racine, "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    spec = importlib.util.spec_from_file_location("PORTES_DU_PREMIER_VERDICT", os.path.join(p, "PORTES_DU_PREMIER_VERDICT.py"))
    m = importlib.util.module_from_spec(spec)
    sys.modules["PORTES_DU_PREMIER_VERDICT"] = m
    spec.loader.exec_module(m)
    return m


def _git(d, *a, entree=None, env=None):
    """git dans d, borné. ①lancer ②fabrication ③dossier, arguments ④— ⑤la sortie texte ⑥subprocess ⑦— ⑧— ⑨lève si
    code non nul ⑩lance git ⑪60 s. [rend: 1] [sort: non]"""
    e = dict(os.environ, GIT_AUTHOR_NAME="e", GIT_AUTHOR_EMAIL="e@e", GIT_COMMITTER_NAME="e",
             GIT_COMMITTER_EMAIL="e@e", **(env or {}))
    for v in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        if v not in (env or {}):
            e.pop(v, None)
    r = subprocess.run(["git", "-C", d] + list(a), capture_output=True, text=True, input=entree, env=e, timeout=60)
    if r.returncode != 0:
        raise RuntimeError("git %s : %s" % (" ".join(a[:3]), r.stderr.strip()[:200]))
    return r.stdout.strip()


def _depot():
    """Fabrique le dépôt : A, puis B = HEAD (enfant de A), et Z hors de l'histoire. ①fabriquer ②cas C ③— ④git
    ⑤DEUX valeurs : le dossier, {A, B, Z} ⑥git init, commits ⑦— ⑧une histoire connue ⑨— ⑩écrit un dossier temporaire
    ⑪rend. [rend: 2] [sort: non]"""
    d = tempfile.mkdtemp(prefix="portes_pv_")
    _git(d, "init", "-q", "-b", "main")
    c = {}
    open(os.path.join(d, "f.txt"), "w").write("A")
    _git(d, "add", "f.txt")
    _git(d, "commit", "-q", "-m", "A")
    c["A"] = _git(d, "rev-parse", "HEAD")
    _commit_note(d, "B")                     # B = A + une note sous echanges/ : le même code (A-1433)
    c["B"] = _git(d, "rev-parse", "HEAD")
    arbre = _git(d, "rev-parse", "HEAD^{tree}")
    c["Z"] = _git(d, "commit-tree", arbre, "-m", "Z hors histoire")       # sans parent : jamais ancêtre de HEAD
    return d, c


def _commit_note(d, nom):
    """Commite une note echanges/<nom>.md (rien qui s'exécute). ①commiter ②`_depot`, C13 ③dépôt, nom ④dépôt git
    ⑤aucune ⑥écrire, add, commit ⑦— ⑧ce que `INSTALLER.meme_code` tolère entre deux commits ⑨— ⑩écrit et commite
    ⑪rend. [rend: 0] [sort: non]"""
    os.makedirs(os.path.join(d, "echanges"), exist_ok=True)
    open(os.path.join(d, "echanges", nom + ".md"), "w").write("note " + nom)
    _git(d, "add", "echanges")
    _git(d, "commit", "-q", "-m", nom)


def _resultat(d, passage, texte, pointe=None, code=CODE):
    """Pose une branche de résultat comme le circuit : refs/remotes/origin/epreuves-longues/<passage>/<code>.
    ①poser ②cas C ③dépôt, passage, texte de RESULTAT.json, pointe (remplace « pointe_jouee » si donnée), code
    ④dépôt de `_depot` ⑤aucune ⑥blob, index temporaire, arbre, commit, référence ⑦— ⑧la forme lue par
    RESULTATS_DES_EPREUVES_LONGUES ⑨— ⑩écrit dans .git ⑪rend. [rend: 0] [sort: non]"""
    if pointe is not None:
        v = json.loads(texte)
        texte = texte.replace(v["pointe_jouee"], pointe)
    blob = _git(d, "hash-object", "-w", "--stdin", entree=texte)
    idx = os.path.join(d, ".git", "index_resultat_%d" % passage)
    _git(d, "update-index", "--add", "--cacheinfo",
         "100644,%s,rapports/epreuves_longues/%d/%s/RESULTAT.json" % (blob, passage, code), env={"GIT_INDEX_FILE": idx})
    arbre = _git(d, "write-tree", env={"GIT_INDEX_FILE": idx})
    commit = _git(d, "commit-tree", arbre, "-m", "résultat %d" % passage)
    _git(d, "update-ref", "refs/remotes/origin/epreuves-longues/%d/%s" % (passage, code), commit)


def _json(code_de_sortie, pointe):
    """Un RESULTAT.json minimal. ①écrire ②cas C ③code, pointe ④— ⑤le texte ⑥json ⑦— ⑧— ⑨— ⑩— ⑪rend.
    [rend: 1] [sort: non]"""
    return json.dumps({"code_epreuve": CODE, "pointe_jouee": pointe, "code_de_sortie": code_de_sortie})


def _cas_calibrage(racine, poser, attendu):
    """Joue un cas du calibrage : fabrique, pose, lit, compare. ①jouer ②C1 à C6 ③racine, poser(d, c), attendu(refus)
    → (vert, détail) ④— ⑤DEUX valeurs ⑥`refus_du_calibrage(d)` ⑦— ⑧une seule mécanique ⑨— ⑩dossier temporaire
    ⑪rend. [rend: 2] [sort: non]"""
    pv = _pv(racine)
    d, c = _depot()
    try:
        poser(d, c)
        r = pv.refus_du_calibrage(d)
        return attendu(r), "rendu : %s" % (r or "[] (vert)")
    finally:
        shutil.rmtree(d, ignore_errors=True)


def c1(racine):
    """C1 — VRAIES lignes (R-732) : rouge 48339874441 sur A, vert 48506130776 sur Z → refus qui nomme 48339874441.
    [rend: 2] [sort: non]"""
    return _cas_calibrage(racine, lambda d, c: (_resultat(d, 48339874441, VRAI_ROUGE_48339874441, c["A"]),
                                                _resultat(d, 48506130776, VRAI_VERT_48506130776, c["Z"])),
                          lambda r: len(r) == 1 and "E5-K-CALIBRAGE-VERT" in r[0] and "48339874441" in r[0]
                          and "code de sortie 1" in r[0])


def c2(racine):
    """C2 — 9 rouge puis 10 vert sur A ; 11 rouge d'un AUTRE code sur HEAD → vert. [rend: 2] [sort: non]"""
    return _cas_calibrage(racine, lambda d, c: (_resultat(d, 9, _json(1, c["A"])), _resultat(d, 10, _json(0, c["A"])),
                                                _resultat(d, 11, _json(1, c["B"]), code="AutreEpreuve")),
                          lambda r: r == [])


def c3(racine):
    """C3 — 10 vert sur A, 11 rouge sur HEAD → refus qui nomme 11. [rend: 2] [sort: non]"""
    return _cas_calibrage(racine, lambda d, c: (_resultat(d, 10, _json(0, c["A"])), _resultat(d, 11, _json(1, c["B"]))),
                          lambda r: len(r) == 1 and "passage 11" in r[0])


def c4(racine):
    """C4 — un seul résultat, vert, sur Z hors de l'histoire → refus « aucun résultat ». [rend: 2] [sort: non]"""
    return _cas_calibrage(racine, lambda d, c: _resultat(d, 10, _json(0, c["Z"])),
                          lambda r: len(r) == 1 and "aucun résultat" in r[0])


def c5(racine):
    """C5 — 10 vert sur A, 11 illisible → refus qui nomme 11. [rend: 2] [sort: non]"""
    return _cas_calibrage(racine, lambda d, c: (_resultat(d, 10, _json(0, c["A"])), _resultat(d, 11, "{pas du json")),
                          lambda r: len(r) == 1 and "11" in r[0] and "illisible" in r[0])


def c6(racine):
    """C6 — « code_de_sortie » false de JSON sur HEAD → refus (false vaut 0 en Python). [rend: 2] [sort: non]"""
    return _cas_calibrage(racine, lambda d, c: _resultat(d, 10, _json(False, c["B"])),
                          lambda r: len(r) == 1 and "False" in r[0])


def c7(racine):
    """C7 — une racine sans git → refus « HEAD illisible ». [rend: 2] [sort: non]"""
    pv = _pv(racine)
    d = tempfile.mkdtemp(prefix="portes_pv_sans_git_")
    try:
        r = pv.refus_du_calibrage(d)
        return len(r) == 1 and "HEAD illisible" in r[0], "rendu : %s" % r
    finally:
        shutil.rmtree(d, ignore_errors=True)


def c8(racine):
    """C8 — DÉFAUT 1 du superviseur R-759 du 10-12-2026 : la racine jugée est un SOUS-DOSSIER sans .git d'un dépôt dont
    le calibrage est vert sur HEAD ; git remonte au parent et lirait SON HEAD → refus « pas le sommet ». Le sous-dossier
    est COMMITÉ (arbre propre) : seul le contrôle du sommet peut refuser ici. [rend: 2] [sort: non]"""
    def poser(d, c):
        os.makedirs(os.path.join(d, "sous"))
        open(os.path.join(d, "sous", "g.txt"), "w").write("sous")
        _git(d, "add", "sous/g.txt")
        _git(d, "commit", "-q", "-m", "sous")
        _resultat(d, 10, _json(0, _git(d, "rev-parse", "HEAD")))
    pv = _pv(racine)
    d, c = _depot()
    try:
        poser(d, c)
        vert_au_sommet = pv.refus_du_calibrage(d)
        r = pv.refus_du_calibrage(os.path.join(d, "sous"))
        return (vert_au_sommet == [] and len(r) == 1 and "E5-K-CALIBRAGE-VERT" in r[0] and "sommet" in r[0],
                "au sommet : %s · sous-dossier : %s" % (vert_au_sommet or "[] (vert)", r or "[] (vert)"))
    finally:
        shutil.rmtree(d, ignore_errors=True)


def c9(racine):
    """C9 — DÉFAUT 2 du superviseur R-759 du 10-12-2026 : calibrage vert sur HEAD, mais un fichier SUIVI modifié et non
    commité → refus « arbre de travail » ; de même un fichier NON SUIVI ajouté. [rend: 2] [sort: non]"""
    def modifie(d, c):
        _resultat(d, 10, _json(0, c["B"]))
        open(os.path.join(d, "f.txt"), "w").write("modifié, non commité")

    def ajoute(d, c):
        _resultat(d, 10, _json(0, c["B"]))
        open(os.path.join(d, "nouveau.py"), "w").write("print('non suivi')")
    attendu = (lambda r: len(r) == 1 and "E5-K-CALIBRAGE-VERT" in r[0] and "arbre de travail" in r[0])
    v1, d1 = _cas_calibrage(racine, modifie, attendu)
    v2, d2 = _cas_calibrage(racine, ajoute, attendu)
    v0, d0 = _cas_calibrage(racine, lambda d, c: _resultat(d, 10, _json(0, c["B"])), lambda r: r == [])
    return v0 and v1 and v2, "propre : %s · modifié : %s · non suivi : %s" % (d0, d1, d2)


def c10(racine):
    """C10 — PROPRIÉTÉ, PAR LA VRAIE PORTE (11-12-2026 ; recalé le même jour après le superviseur R-759, « RUSTINE, À
    REPRENDRE » sur aa443b42e) : aucune raison rendue par `JUGER_UNE_FICHE._refus_de_la_grille` — l'assemblage réel
    que la porte du juge met bout à bout dans sa case « grille » — ne contient C.SEPARATEUR_DES_RAISONS_DU_JUGE ni une
    fin de ligne, QUEL QUE SOIT SON PRODUCTEUR ; mises bout à bout puis découpées, elles reviennent identiques.
    Éprouvé dans une copie jetable de la racine (programmes, gouvernance, loi en attente, tests, grille et reçu) sur
    deux producteurs qui le portent : ① une VRAIE faute de grille — la case `phrase_de_la_loi` de E2-3 changée de
    « 25 % » en « 26 % », le geste du superviseur : CONTROLER_LA_GRILLE recopie alors ses 80 premiers signes, « ③ Les
    seuils (baisse de 15, 20 ou 26 % ; fenêtre… », dans la faute « l'extrait n'est pas dans la loi » ; ② un message
    d'exception — CONTROLER_LA_GRILLE de la copie lève au chargement « panne simulée ; second morceau » suivi d'une fin
    de ligne. Avant la réparation centrale, ① rougissait E5G (le superviseur l'a mesuré) ; C10 ne lisait que
    PORTES_DU_PREMIER_VERDICT, et n'empruntait jamais l'assemblage réel. [rend: 2] [sort: non]"""
    _pv(racine)
    import CONTRATS_DES_FICHIERS as C
    sep = C.SEPARATEUR_DES_RAISONS_DU_JUGE
    t = tempfile.mkdtemp(prefix="portes_pv_c10_")
    try:
        for rel in ("programmes", "gouvernance", "etudes/R505_V2/EN_ATTENTE_D_I1", "tests"):
            shutil.copytree(os.path.join(racine, rel), os.path.join(t, rel), ignore=shutil.ignore_patterns("__pycache__"))
        for rel in (C.GRILLE_R505, "donnees/RECU_DES_LIGNES_BRANCHEES.json", "BACKLOG_DECISIONS.md"):   # A-1679 : le vrai BACKLOG
            if os.path.exists(os.path.join(racine, rel)):
                os.makedirs(os.path.dirname(os.path.join(t, rel)), exist_ok=True)
                shutil.copyfile(os.path.join(racine, rel), os.path.join(t, rel))

        def raisons():
            p = subprocess.run([sys.executable, "-B", "-c", "import sys, json; sys.path.insert(0, 'programmes'); "
                                "import JUGER_UNE_FICHE as J; print('RAISONS ' + json.dumps(J._refus_de_la_grille("
                                "%r), ensure_ascii=False))" % t], cwd=t, capture_output=True, text=True, timeout=900)
            m = [x for x in p.stdout.splitlines() if x.startswith("RAISONS ")]
            if p.returncode or not m:
                raise RuntimeError("porte illisible : %s" % (p.stdout + p.stderr)[-300:])
            return json.loads(m[-1][len("RAISONS "):])

        g = os.path.join(t, C.GRILLE_R505)
        texte = open(g, encoding="utf-8").read()
        ligne = [x for x in texte.splitlines() if x.startswith("E2-3;")]
        if len(ligne) != 1 or ligne[0].count("ou 25 % ;") != 1:
            return False, "ligne E2-3 de la grille introuvable ou changée : le cas ne s'applique plus (à recaler)"
        open(g, "w", encoding="utf-8").write(texte.replace(ligne[0], ligne[0].replace("ou 25 % ;", "ou 26 % ;"), 1))
        r1 = raisons()
        f = os.path.join(t, "programmes", "CONTROLER_LA_GRILLE.py")
        open(f, "w", encoding="utf-8").write('raise ValueError("panne simulée' + sep + 'second morceau\\nligne suivante")\n'
                                             + open(f, encoding="utf-8").read())
        r2 = raisons()
        faute = [x for x in r1 if "(E2-3) : l'extrait n'est pas dans la loi" in x and "26 %" in x]   # « ligne 17 (E2-3) : … »
        panne = [x for x in r2 if x.startswith("grille non contrôlée") and "panne simulée" in x]
        tout = list(r1) + list(r2)
        ok = (len(faute) == 1 and len(panne) == 1 and not any(sep in x or "\n" in x for x in tout)
              and sep.join(r1).split(sep) == r1 and sep.join(r2).split(sep) == r2)
        return ok, "faute de grille : %s · panne : %s · %d raison(s) au total" % (
            [x[:140] for x in faute] or "ABSENTE", [x[:120] for x in panne] or "ABSENTE", len(tout))
    finally:
        shutil.rmtree(t, ignore_errors=True)


def _derives(n, validees):
    """Des chiffres par dérive qui recomposent le total (A-1477 ①) : deux dérives « 0 » et « 0.12 », toutes les validées
    dans « 0 » ; un seul morceau si n < 2 ; une entrée quelconque si n ou validees ne sont pas des entiers (la porte
    refuse alors le total AVANT de lire le détail). ①écrire ②`_chiffres` ③n, validees ④— ⑤le dictionnaire ⑥— ⑦comptes
    ⑧— ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    if not (type(n) is int and type(validees) is int and n >= 1):
        return {"0": {"n": 1, "validees": 0}}
    if n < 2:
        return {"0": {"n": n, "validees": validees}}
    return {"0": {"n": n - n // 2, "validees": validees}, "0.12": {"n": n // 2, "validees": 0}}


def _chiffres(n=96, validees=0, borne_haute=0.0385, reglage="reglage@abc", retire=(), vraies_jugees=40,
             vraies_reconnues=30, vraies=True, denominateur="auto", par_derive="auto"):
    """Les chiffres d'un banc (forme v2, A-1381). Défaut : 0 sur 96, borne écrite 0,0385 (recalculée 0,03848, à
    l'arrondi près) ; 30 vraies stratégies reconnues sur 40 jugées (superviseur R-759 du 10-12-2026, point 2) ;
    `vraies` faux → AUCUN chiffre de vraies stratégies, la forme du banc des tricheurs (PC-4, 11-12-2026).
    A-1477 (16-12-2026) : `denominateur` « auto » → celui du contrat pour le banc que `vraies` désigne (vrai : B1 ou
    B2 — depuis A-1481 —, « toutes_les_idees_sans_talent » ; faux : les tricheurs, « arrivees_au_juge ») ; `par_derive`
    « auto » → `_derives(n, validees)` pour B1 et B2 seulement, None → absent.
    ①écrire ②cas B ③chiffres, `retire` (les clés à retirer), `vraies`, `denominateur`, `par_derive` ④— ⑤le dictionnaire
    ⑥— ⑦borne en FRACTION ⑧— ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    if denominateur == "auto":
        denominateur = "toutes_les_idees_sans_talent" if vraies else "arrivees_au_juge"
    d = {"n": n, "validees": validees, "borne_haute": borne_haute, "reglage": reglage, "denominateur": denominateur}
    if vraies:
        d.update(vraies_jugees=vraies_jugees, vraies_reconnues=vraies_reconnues)
    if par_derive == "auto":
        par_derive = _derives(n, validees) if vraies else None
    if par_derive is not None:
        d["par_derive"] = par_derive
    for k in retire:
        d.pop(k)
    return d


def _banc_rempli(**bancs):
    """L'entrée « banc » remplie, avec les chiffres donnés par banc (les autres par défaut). ①écrire ②B8 ③bancs
    ④— ⑤le dictionnaire ⑥— ⑦— ⑧— ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    # PC-4 ; A-1481 : B1 ET B2 — B2 diffère de B1 d'une vraie reconnue (29/40) : la garde du 16-12-2026 refuse deux
    # bancs aux chiffres identiques, et les cas qui ne la visent pas ne doivent pas la déclencher.
    b = {"B1": _chiffres(), "B2": _chiffres(vraies_reconnues=29), "tricheurs": _chiffres(vraies=False)}
    b.update(bancs)
    return {"remplie": True, "source": "rapport banc@abc", "par": "Chat", "bancs": b}


def _constat(dossier, date, remplies=("banc", "experts", "cowork"), forme=None, date_dedans=None, **remplace):
    """Écrit un constat. ①écrire ②cas B ③dossier, date du nom, conditions remplies, forme et date intérieures,
    remplacements d'entrées ④— ⑤le chemin ⑥json ⑦— ⑧— ⑨— ⑩écrit ⑪rend. [rend: 1] [sort: non]"""
    os.makedirs(dossier, exist_ok=True)
    cond = {k: {"remplie": k in remplies, "source": "rapport %s@abc" % k if k in remplies else "",
                "par": "Chat" if k in remplies else ""} for k in ("banc", "experts", "cowork")}
    if "banc" in remplies:          # forme v2 (A-1381) : 0 validée sur 96, borne haute 0,0385 (Wilson, z = 1,96)
        cond["banc"]["bancs"] = {"B1": _chiffres(), "B2": _chiffres(vraies_reconnues=29),   # A-1481 ; B2 ≠ B1 : garde
                                 "tricheurs": _chiffres(vraies=False)}                      # des bancs identiques
    cond.update(remplace)
    f = os.path.join(dossier, "CONSTAT_P_BANC_%s.json" % date)
    json.dump({"forme": forme or "CONSTAT_P_BANC v2", "date": date_dedans or date, "conditions": cond},
              open(f, "w", encoding="utf-8"))
    return f


def _cas_banc(racine, poser, attendu):
    """Joue un cas du banc. ①jouer ②B2 à B6 ③racine, poser(dossier), attendu ④— ⑤DEUX valeurs
    ⑥`refus_du_banc(racine, dossier)` ⑦— ⑧— ⑨— ⑩dossier temporaire ⑪rend. [rend: 2] [sort: non]"""
    pv = _pv(racine)
    t = tempfile.mkdtemp(prefix="portes_banc_")
    try:
        dossier = os.path.join(t, "constats")
        poser(dossier)
        r = pv.refus_du_banc(racine, dossier)
        return attendu(r), "rendu : %s" % (r or "[] (ouvert)")
    finally:
        shutil.rmtree(t, ignore_errors=True)


def b1(racine):
    """B1 — VRAI dossier (R-732) : autant de refus que de conditions non remplies au dernier constat, lu ici à part.
    [rend: 2] [sort: non]"""
    pv = _pv(racine)
    dossier = os.path.join(racine, "gouvernance", "constats_p_banc")
    noms = sorted(n for n in os.listdir(dossier) if n.startswith("CONSTAT_P_BANC_") and n.endswith(".json"))
    if not noms:
        return False, "aucun constat réel dans %s" % dossier
    dernier = json.load(open(os.path.join(dossier, noms[-1]), encoding="utf-8"))
    manquent = [k for k, e in dernier["conditions"].items()
                if not (e.get("remplie") is True and str(e.get("source") or "").strip() and str(e.get("par") or "").strip())]
    r = pv.refus_du_banc(racine)
    return (len(r) == len(manquent) and all(any("« %s »" % k in x for x in r) for k in manquent),
            "%s : non remplies %s · rendu %d refus" % (noms[-1], manquent, len(r)))


def b2(racine):
    """B2 — constat complet → ouvert. [rend: 2] [sort: non]"""
    return _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00"), lambda r: r == [])


def b3(racine):
    """B3 — un ancien complet, un récent sans experts : le récent fait foi. Dates PASSÉES (le 10-12-2026, le récent
    était daté du 11-12 : B7 refuse désormais un constat futur). [rend: 2] [sort: non]"""
    return _cas_banc(racine, lambda d: (_constat(d, "2026-12-09_18h00"),
                                        _constat(d, "2026-12-10_09h05", remplies=("banc", "cowork"))),
                     lambda r: len(r) == 1 and "« experts »" in r[0] and "2026-12-10_09h05" in r[0])


def b4(racine):
    """B4 — forme fausse ; puis date intérieure différente du nom : un refus chacun. [rend: 2] [sort: non]"""
    v1, d1 = _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00", forme="CONSTAT v0"),
                       lambda r: len(r) == 1 and "forme" in r[0])
    v2, d2 = _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00", date_dedans="2026-12-09_10h00"),
                       lambda r: len(r) == 1 and "date" in r[0])
    v3, d3 = _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00", forme="CONSTAT_P_BANC v1"),
                       lambda r: len(r) == 1 and "forme" in r[0] and "v1" in r[0])
    return v1 and v2 and v3, "forme : %s · date : %s · v1 : %s" % (d1, d2, d3)


def b5(racine):
    """B5 — « remplie » en texte « oui » ; puis remplie sans source : refus chacun. [rend: 2] [sort: non]"""
    v1, d1 = _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00",
                                                  experts={"remplie": "oui", "source": "x", "par": "Chat"}),
                       lambda r: len(r) == 1 and "« experts »" in r[0])
    v2, d2 = _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00",
                                                  cowork={"remplie": True, "source": " ", "par": "Chat"}),
                       lambda r: len(r) == 1 and "« cowork »" in r[0] and "SANS source" in r[0])
    return v1 and v2, "texte : %s · sans source : %s" % (d1, d2)


def b6(racine):
    """B6 — dossier absent ; puis un seul fichier au nom presque juste : refus « aucun constat ». [rend: 2] [sort: non]"""
    v1, d1 = _cas_banc(racine, lambda d: None, lambda r: len(r) == 1 and "aucun constat" in r[0])

    def presque(d):
        f = _constat(d, "2026-12-10_18h00")
        os.rename(f, os.path.join(d, "constat_p_banc_2026-12-10_18h00.json"))
    v2, d2 = _cas_banc(racine, presque, lambda r: len(r) == 1 and "aucun constat" in r[0])
    return v1 and v2, "absent : %s · nom presque juste : %s" % (d1, d2)


def b7(racine):
    """B7 — NON-BLOQUANT 4 du superviseur R-759 du 10-12-2026 : un constat complet daté dans le FUTUR (heure de Paris)
    → refus « futur » ; un constat complet au nom d'heure impossible (« 25h99 ») → refus « date impossible » ; un
    constat complet d'aujourd'hui, une minute avant → ouvert (le contrôle ne refuse pas tout). [rend: 2] [sort: non]"""
    from datetime import datetime, timedelta
    from zoneinfo import ZoneInfo
    avant = (datetime.now(ZoneInfo("Europe/Paris")) - timedelta(minutes=1)).strftime("%Y-%m-%d_%Hh%M")
    v0, d0 = _cas_banc(racine, lambda d: _constat(d, avant), lambda r: r == [])
    v1, d1 = _cas_banc(racine, lambda d: (_constat(d, "2026-12-10_18h00"), _constat(d, "2099-01-01_10h00")),
                       lambda r: len(r) == 1 and "P-BANC" in r[0] and "futur" in r[0] and "2099-01-01_10h00" in r[0])
    v2, d2 = _cas_banc(racine, lambda d: (_constat(d, "2026-12-10_18h00"), _constat(d, "2026-12-10_25h99")),
                       lambda r: len(r) == 1 and "P-BANC" in r[0] and "date impossible" in r[0] and "25h99" in r[0])
    return v0 and v1 and v2, "une minute avant : %s · futur : %s · 25h99 : %s" % (d0, d1, d2)


def b8(racine):
    """B8 — A-1381 (décision de Jean-Luc du 10-12-2026 à 19h05) : la condition « banc » remplie n'est prise que si les
    DEUX bancs portent leurs chiffres et que la borne haute RECALCULÉE (Wilson, z = 1,96) vaut au plus 0,05.
    a : tricheurs 1 sur 50 (borne écrite juste, 0,1050) → refus « AU-DESSUS du seuil », sur le seul banc des tricheurs ;
    b : tricheurs sans « n » → refus « manquant » ; c : ordinaire borne écrite 0,01 (recalculée 0,0385) → refus
    « diffèrent » ; d : « n » en 96.0 ou « validees » en booléen → refus ; e : clé « tricheurs » absente → refus
    « SANS les chiffres » ; f : 0 sur 76 (borne 0,0481, sous 0,05) → ouvert ; g : 0 sur 72 (borne 0,0507) → refus ;
    h : l'affichage (`chiffres_du_banc`) donne le taux et la borne même quand la porte est ouverte. [rend: 2] [sort: non]"""
    def cas(bancs, attendu):
        return _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00", banc=bancs), attendu)
    res = [
        ("a", cas(_banc_rempli(tricheurs=_chiffres(50, 1, 0.1050, vraies=False)),
                  lambda r: len(r) == 1 and "« tricheurs »" in r[0] and "AU-DESSUS du seuil" in r[0])),
        ("b", cas(_banc_rempli(tricheurs=_chiffres(retire=("n",), vraies=False)),
                  lambda r: len(r) == 1 and "« tricheurs »" in r[0] and "manquant" in r[0] and "'n'" in r[0])),
        ("c", cas(_banc_rempli(B1=_chiffres(borne_haute=0.01)),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "diffèrent" in r[0])),
        ("d", cas(_banc_rempli(B1=_chiffres(n=96.0), tricheurs=_chiffres(validees=False, vraies=False)),
                  lambda r: len(r) == 2 and all("entiers" in x for x in r))),
        ("e", cas({"remplie": True, "source": "s", "par": "Chat", "bancs": {"ordinaire": _chiffres()}},
                  lambda r: len(r) == 1 and "SANS les chiffres" in r[0])),
        ("f", cas(_banc_rempli(B1=_chiffres(76, 0, 0.0481), tricheurs=_chiffres(76, 0, 0.0481, vraies=False)),
                  lambda r: r == [])),
        ("g", cas(_banc_rempli(B1=_chiffres(72, 0, 0.0507)),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "AU-DESSUS du seuil" in r[0])),
    ]
    pv = _pv(racine)
    t = tempfile.mkdtemp(prefix="portes_banc_aff_")
    try:
        _constat(t, "2026-12-10_18h00")
        aff = [x for x in pv.chiffres_du_banc(racine, t) if "PAR TYPE DE MARCHÉ" not in x]   # A-1477 : ligne à part
        ok_h = len(aff) == 3 and all("0/96" in x and "taux 0.00 %" in x and "borne haute à 95 % 3.85 %" in x
                                     for x in aff)      # A-1481 : une ligne par banc, B1, B2, tricheurs
    finally:
        shutil.rmtree(t, ignore_errors=True)
    res.append(("h", (ok_h, "affichage : %s" % aff)))
    return all(v for _, (v, _d) in res), " · ".join("%s %s %s" % (k, "ok" if v else "ROUGE", d[:160])
                                                  for k, (v, d) in res)


def b9(racine):
    """B9 — superviseur R-759 du 10-12-2026, point 1 : `json.load` accepte NaN et Infinity, et `abs(haut − NaN) >
    tolérance` vaut faux : une borne écrite NaN ouvrait la porte. a : borne de l'ordinaire NaN → UN refus « B1 »
    qui dit « non fini » et nomme borne_haute ; b : borne des tricheurs −Infinity → UN refus « tricheurs » « non
    fini » (et non « diffèrent ») ; c : n des tricheurs NaN → UN refus « non fini » qui nomme n. [rend: 2] [sort: non]"""
    def cas(bancs, attendu):
        return _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00", banc=bancs), attendu)
    res = [
        ("a", cas(_banc_rempli(B1=_chiffres(borne_haute=float("nan"))),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "non fini" in r[0] and "borne_haute" in r[0])),
        ("b", cas(_banc_rempli(tricheurs=_chiffres(borne_haute=float("-inf"), vraies=False)),
                  lambda r: len(r) == 1 and "« tricheurs »" in r[0] and "non fini" in r[0] and "diffèrent" not in r[0])),
        ("c", cas(_banc_rempli(tricheurs=_chiffres(n=float("nan"), vraies=False)),
                  lambda r: len(r) == 1 and "« tricheurs »" in r[0] and "non fini" in r[0] and "'n'" in r[0])),
    ]
    return all(v for _, (v, _d) in res), " · ".join("%s %s %s" % (k, "ok" if v else "ROUGE", d[:200])
                                                  for k, (v, d) in res)


def b10(racine):
    """B10 — A-1381 (« Le taux de VRAIES stratégies reconnues est affiché SANS seuil : Jean-Luc le juge »), relevé par
    le superviseur R-759 du 10-12-2026, point 2 : le banc ORDINAIRE porte `vraies_jugees` et `vraies_reconnues`
    (depuis PC-4, 11-12-2026, le banc des tricheurs n'en porte aucun : cas B11).
    a : vraies_jugees absent à l'ordinaire → UN refus « manquant » qui le nomme ; b : vraies_reconnues 41 sur 40 à
    l'ordinaire → UN refus qui nomme vraies_reconnues ; c : vraies_jugees en 40.0 → UN refus ; d : AUCUN SEUIL — 0
    reconnue sur 40, puis 40 sur 40 → ouvert les deux fois ; e : l'affichage (`chiffres_du_banc`) donne, pour
    l'ordinaire, « vraies stratégies reconnues 30/40 » et « 75.00 % » ; f : il le donne aussi pour 0/40 (« 0.00 % »).
    [rend: 2] [sort: non]"""
    def cas(bancs, attendu):
        return _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00", banc=bancs), attendu)
    res = [
        ("a", cas(_banc_rempli(B1=_chiffres(retire=("vraies_jugees",))),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "manquant" in r[0] and "vraies_jugees" in r[0])),
        ("b", cas(_banc_rempli(B1=_chiffres(vraies_reconnues=41)),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "vraies_reconnues" in r[0])),
        ("c", cas(_banc_rempli(B1=_chiffres(vraies_jugees=40.0)),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "vraies_jugees" in r[0])),
        ("d", cas(_banc_rempli(B1=_chiffres(vraies_reconnues=0)), lambda r: r == [])),
        ("d2", cas(_banc_rempli(B1=_chiffres(vraies_reconnues=40)), lambda r: r == [])),
    ]
    pv = _pv(racine)
    for k, vr, txt in (("e", 30, "75.00 %"), ("f", 0, "0.00 %")):
        t = tempfile.mkdtemp(prefix="portes_banc_vraies_")
        try:
            _constat(t, "2026-12-10_18h00", banc=_banc_rempli(B1=_chiffres(vraies_reconnues=vr)))
            aff = [x for x in pv.chiffres_du_banc(racine, t) if "PAR TYPE DE MARCHÉ" not in x]   # A-1477
            ok = (len(aff) == 3 and "vraies stratégies reconnues %d/40" % vr in aff[0] and txt in aff[0]
                  and "sans objet" in aff[2])      # A-1481 : aff[0] B1, aff[1] B2, aff[2] tricheurs
        finally:
            shutil.rmtree(t, ignore_errors=True)
        res.append((k, (ok, "affichage : %s" % aff)))
    return all(v for _, (v, _d) in res), " · ".join("%s %s %s" % (k, "ok" if v else "ROUGE", d[:200])
                                                  for k, (v, d) in res)


# R-732 : l'assemblage RÉEL du banc des tricheurs, passage GitHub 48680599922 (24 tranches jouées sur le commit
# 932a19b92, qui contient A-1385), recopié à l'octet le 11-12-2026 ; lu à côté de cette épreuve (et non sous la
# racine) pour que les copies des sabotages, qui ne portent que programmes/, le lisent aussi.
ASSEMBLAGE_REEL_DES_TRICHEURS = os.path.join(ICI, "donnees_banc_tricheurs", "ASSEMBLAGE_TRICHEURS_48680599922.txt")


def _chiffres_du_vrai_banc_des_tricheurs():
    """Les chiffres du banc des tricheurs tirés de son VRAI assemblage, AU RÉGLAGE EN SERVICE, colonne « grille
    entière » du calcul publié, marchés réunis. ① donner une vraie ligne à B11 (R-732) ② B11 ③ — ④ le fichier
    ASSEMBLAGE_REEL_DES_TRICHEURS existe ⑤ UN dictionnaire : n, validees, borne_haute (Wilson z = 1,96, quatre
    décimales), reglage — et AUCUN chiffre de vraies stratégies, puisque ce banc n'en joue aucune ; exemple réel :
    n 176, validees 0, borne_haute 0.0214 ⑥ section « 2. AU RÉGLAGE EN SERVICE », ligne « | réunis | n | calcul publié
    … | v/n » ⑦ borne en FRACTION ⑧ PC-4 : la porte doit s'ouvrir sur ce que le banc écrit vraiment ⑨ la ligne est
    relue par motif : un changement de forme du tableau fait tomber le cas (rouge), jamais passer ⑩ lit ⑪ rend.
    [rend: 1] [sort: non]"""
    with open(ASSEMBLAGE_REEL_DES_TRICHEURS, encoding="utf-8") as f:
        section = f.read().split("2. AU RÉGLAGE EN SERVICE")[1].split("\n3. ")[0]
    m = re.search(r"\| réunis \| (\d+) \| calcul publié[^|]*\| (\d+)/(\d+) ", section)
    n, v = int(m.group(1)), int(m.group(2))
    haut = sys.modules["MODULE_JUGEMENT"].bornes_de_wilson(v, n, 1.96)[1]
    # « denominateur » : le banc des tricheurs compte les idées ARRIVÉES AU JUGE (son en-tête : « tricheurs ARRIVÉS AU
    # JUGE : 176 ») — c'est ce que le contrat exige de lui depuis A-1477 ; le mot est écrit par celui qui fait le constat.
    return {"n": n, "validees": v, "borne_haute": round(haut, 4),
            "reglage": "passage GitHub 48680599922, code 932a19b92, filtre large 0.5, PBO 0.3",
            "denominateur": "arrivees_au_juge"}


def b11(racine):
    """B11 — PC-4 (RELU PRÉPARATOIRE de Cowork, 11-12-2026, BLOQUANT selon A-1057) : le banc des tricheurs ne joue AUCUNE
    vraie stratégie (A-1379 ③, θ = 0) ; la porte n'exige donc pas de lui `vraies_jugees`, et refuse un tel chiffre,
    qui ne pourrait être qu'inventé ou recopié du banc ordinaire (R-708, R-728).
    a : VRAIE LIGNE (R-732) — les chiffres du vrai assemblage 48680599922 (0 validée sur 176), SANS chiffre de vraies,
    pour les tricheurs → ouvert (avant la réparation : refus « manquant vraies_jugees », la porte fermée pour toujours) ;
    b : les mêmes plus vraies_jugees 1 et vraies_reconnues 0 (inventés) → UN refus « tricheurs » « n'en joue aucune » ;
    c : les mêmes plus vraies_jugees null → UN refus « n'en joue aucune » (la présence suffit) ; d : l'ordinaire SANS
    ses chiffres de vraies → toujours UN refus « manquant » (la réparation ne relâche pas l'ordinaire) ; e :
    l'affichage dit, pour les tricheurs, « 0/176 » et « sans objet ». [rend: 2] [sort: non]"""
    pv = _pv(racine)
    vrai = _chiffres_du_vrai_banc_des_tricheurs()

    def cas(bancs, attendu):
        return _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00", banc=bancs), attendu)
    res = [
        ("a", cas(_banc_rempli(tricheurs=dict(vrai)), lambda r: r == [])),
        ("b", cas(_banc_rempli(tricheurs=dict(vrai, vraies_jugees=1, vraies_reconnues=0)),
                  lambda r: len(r) == 1 and "« tricheurs »" in r[0] and "n'en joue aucune" in r[0])),
        ("c", cas(_banc_rempli(tricheurs=dict(vrai, vraies_jugees=None)),
                  lambda r: len(r) == 1 and "« tricheurs »" in r[0] and "n'en joue aucune" in r[0])),
        ("d", cas(_banc_rempli(B1=_chiffres(vraies=False)),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "manquant" in r[0])),
    ]
    t = tempfile.mkdtemp(prefix="portes_banc_tricheurs_")
    try:
        _constat(t, "2026-12-10_18h00", banc=_banc_rempli(tricheurs=dict(vrai)))
        aff = [x for x in pv.chiffres_du_banc(racine, t) if "PAR TYPE DE MARCHÉ" not in x]   # A-1477
        ok_e = len(aff) == 3 and "« tricheurs »" in aff[2] and "0/176" in aff[2] and "sans objet" in aff[2]   # A-1481
    finally:
        shutil.rmtree(t, ignore_errors=True)
    res.append(("e", (ok_e, "affichage : %s" % aff)))
    return all(v for _, (v, _d) in res), "vrai banc %s · " % vrai + " · ".join(
        "%s %s %s" % (k, "ok" if v else "ROUGE", d[:200]) for k, (v, d) in res)


# R-732 : l'assemblage RÉEL du banc B1 (tableau du banc des stratégies simulées), passage GitHub 49736591481 (pointe
# 5bd0f9cdc, tranches BancT0 à BancT3), assemblé par le Chat le 16-12-2026 vers 12h15 et recopié ici à l'octet le même
# jour ; c'est sur ces chiffres que Jean-Luc a décidé A-1477 (12h25). Lu à côté de cette épreuve, comme celui des
# tricheurs, pour que les copies des sabotages le lisent aussi.
ASSEMBLAGE_REEL_DU_B1 = os.path.join(ICI, "donnees_banc_b1", "ASSEMBLAGE_B1_49736591481.txt")


def _chiffres_du_vrai_banc_ordinaire():
    """Les chiffres du banc ordinaire tirés du VRAI assemblage B1, AU RÉGLAGE EN SERVICE (largeur 0.5, contrôle 1
    dsr_groupes, PBO ≤ 0,3, bloc « (registre) »), idées SANS talent (θ 0), comptées sur TOUTES les idées sans talent
    essayées (A-1477). ① donner une vraie ligne à B12 (R-732) ② B12 ③ — ④ ASSEMBLAGE_REEL_DU_B1 existe ⑤ DEUX valeurs :
    les chiffres de l'ordinaire (n, validees, borne_haute, reglage, denominateur, par_derive, vraies_jugees,
    vraies_reconnues) et le nombre de VERSIONS envoyées au juge au filtre 0,5 par les idées sans talent (au plus autant
    d'idées arrivées) ; exemple réel : 1/192, par dérive 0/80 · 0/80 · 1/32, envoyées 2 + 5 + 21 = 28 ⑥ section 1,
    bloc « largeur 0.5 · contrôle 1 dsr_groupes · PBO ≤ 0.3  (registre) », lignes « dérive D, θ T : … (v/n) » ;
    section 2, sous chaque « dérive D, θ 0 — », la ligne « largeur 0.5 : N envoyées » ; les vraies = les θ > 0 ⑦ borne
    en FRACTION ⑧ A-1477 : la porte doit s'ouvrir sur ce que le banc écrit vraiment, compté comme décidé ⑨ relu par
    motif : un changement de forme fait tomber le cas (rouge), jamais passer ⑩ lit ⑪ rend. [rend: 2] [sort: non]"""
    with open(ASSEMBLAGE_REEL_DU_B1, encoding="utf-8") as f:
        texte = f.read()
    bloc = texte.split("largeur 0.5  · contrôle 1 dsr_groupes · PBO ≤ 0.3  (registre) :")[1].split("  largeur")[0]
    par_derive, vraies_j, vraies_r = {}, 0, 0
    for d, t, v, n in re.findall(r"dérive ([\d.]+), θ ([\d.]+) :\s+[\d.]+ % \((\d+)/(\d+)\)", bloc):
        if float(t) == 0:
            par_derive[d] = {"n": int(n), "validees": int(v)}
        else:
            vraies_j += int(n)
            vraies_r += int(v)
    n = sum(e["n"] for e in par_derive.values())
    v = sum(e["validees"] for e in par_derive.values())
    haut = sys.modules["MODULE_JUGEMENT"].bornes_de_wilson(v, n, 1.96)[1]
    section2 = texte.split("2. FILTRE PAR FILTRE")[1]
    envoyees = 0
    for d in par_derive:
        morceau = section2.split("dérive %s, θ 0 —" % d)[1].split("\n  dérive ")[0]
        envoyees += int(re.search(r"largeur 0\.5 : (\d+) envoyées", morceau).group(1))
    return ({"n": n, "validees": v, "borne_haute": round(haut, 4),
             "reglage": "passage GitHub 49736591481, pointe 5bd0f9cdc, filtre large 0.5, contrôle 1 dsr_groupes, PBO 0.3",
             "denominateur": "toutes_les_idees_sans_talent", "par_derive": par_derive,
             "vraies_jugees": vraies_j, "vraies_reconnues": vraies_r}, envoyees)


def b12(racine):
    """B12 — A-1477 (décision de Jean-Luc du Mer 16-12-2026 à 12h25, « 1 ») : chaque banc DÉCLARE son dénominateur, qui
    doit être celui du contrat (ordinaire : toutes les idées sans talent essayées ; tricheurs : les seules arrivées au
    juge), et le banc ordinaire porte ses chiffres PAR DÉRIVE, qui recomposent le total.
    a : ordinaire sans « denominateur » → UN refus « manquant » qui le nomme ; b : ordinaire compté sur les arrivées
    → UN refus « contraire au contrat » ; c : tricheurs comptés sur toutes les idées → UN refus « contraire au contrat » ;
    d : ordinaire sans « par_derive » → UN refus « manquant » qui le nomme ; e : dérives qui ne recomposent pas le total
    → « ne recompose pas » ; f : clé de dérive « forte » → « illisible » ; g : une dérive à validees booléen → refus ;
    h : VRAIE LIGNE (R-732) — le vrai B1 (1/192, borne 0,0289) et le vrai banc des tricheurs (0/176) → OUVERT ;
    i : le même B1 compté sur les seules arrivées (1 sur 28 versions envoyées, borne 0,1771, dénominateur
    « arrivees_au_juge ») → refusé (dénominateur contraire) — l'effet de la décision ; j : l'affichage du vrai B1 dit
    « TOUTES les idées sans talent » et « dérive 0.12 : 1/32, borne [0.6 ; 15.7] % ». [rend: 2] [sort: non]"""
    pv = _pv(racine)
    vrai_o, envoyees = _chiffres_du_vrai_banc_ordinaire()
    vrai_t = _chiffres_du_vrai_banc_des_tricheurs()
    deux = {"0": {"n": 48, "validees": 0}, "0.12": {"n": 48, "validees": 0}}

    def cas(bancs, attendu):
        return _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00", banc=bancs), attendu)
    sur_arrivees = dict(vrai_o, n=envoyees, borne_haute=round(sys.modules["MODULE_JUGEMENT"].bornes_de_wilson(
        vrai_o["validees"], envoyees, 1.96)[1], 4), denominateur="arrivees_au_juge")
    res = [
        ("a", cas(_banc_rempli(B1=_chiffres(retire=("denominateur",))),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "manquant" in r[0] and "denominateur" in r[0])),
        ("b", cas(_banc_rempli(B1=_chiffres(denominateur="arrivees_au_juge")),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "contraire au contrat" in r[0])),
        ("c", cas(_banc_rempli(tricheurs=_chiffres(vraies=False, denominateur="toutes_les_idees_sans_talent")),
                  lambda r: len(r) == 1 and "« tricheurs »" in r[0] and "contraire au contrat" in r[0])),
        ("d", cas(_banc_rempli(B1=_chiffres(par_derive=None)),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "manquant" in r[0] and "par_derive" in r[0])),
        ("e", cas(_banc_rempli(B1=_chiffres(par_derive={"0": {"n": 48, "validees": 0},
                                                               "0.12": {"n": 47, "validees": 0}})),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "ne recompose pas" in r[0])),
        ("f", cas(_banc_rempli(B1=_chiffres(par_derive={"0": {"n": 48, "validees": 0},
                                                               "forte": {"n": 48, "validees": 0}})),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "illisible" in r[0])),
        ("g", cas(_banc_rempli(B1=_chiffres(par_derive=dict(deux, **{"0.12": {"n": 48, "validees": False}}))),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "0.12" in r[0])),
        ("h", cas(_banc_rempli(B1=dict(vrai_o), tricheurs=dict(vrai_t)), lambda r: r == [])),
        ("i", cas(_banc_rempli(B1=sur_arrivees, tricheurs=dict(vrai_t)),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "contraire au contrat" in r[0])),
    ]
    t = tempfile.mkdtemp(prefix="portes_banc_denom_")
    try:
        _constat(t, "2026-12-10_18h00", banc=_banc_rempli(B1=dict(vrai_o), tricheurs=dict(vrai_t)))
        aff = pv.chiffres_du_banc(racine, t)
        ok_j = (any("« B1 »" in x and "1/192" in x and "TOUTES les idées sans talent" in x for x in aff)
                and any("PAR TYPE DE MARCHÉ" in x and "dérive 0.12 : 1/32, borne [0.6 ; 15.7] %" in x for x in aff)
                and any("« tricheurs »" in x and "ARRIVÉES AU JUGE" in x for x in aff))
    finally:
        shutil.rmtree(t, ignore_errors=True)
    res.append(("j", (ok_j, "affichage : %s" % [x[:220] for x in aff])))
    return all(v for _, (v, _d) in res), "vrai B1 %s/%s, envoyées %d · " % (
        vrai_o["validees"], vrai_o["n"], envoyees) + " · ".join(
        "%s %s %s" % (k, "ok" if v else "ROUGE", d[:200]) for k, (v, d) in res)


def b13(racine):
    """B13 — A-1481 (décision de Jean-Luc du Mer 16-12-2026 à 13h53, « 1 » à « Je retiens « les deux bancs doivent
    passer » ? » ; défaut PB-1 du RELU de Cowork 2855b563 : rien ne disait si le banc « ordinaire » était B1 ou B2, et
    celui qui écrit le constat pouvait prendre le plus favorable) : les DEUX bancs de stratégies simulées, B1 et B2,
    sont exigés ENSEMBLE, chacun avec ses chiffres de vraies, son dénominateur « toutes les idées sans talent » et ses
    chiffres par dérive. a : B1 passe (VRAI B1, 1/192), B2 échoue (0/72, borne 0,0507) → UN refus « B2 » « AU-DESSUS » ;
    b : B2 passe, B1 échoue (0/72) → UN refus « B1 » ; c : B1 absent → UN refus « SANS les chiffres » ; d : B2 absent →
    de même ; e : l'ancienne clé « ordinaire » seule à la place de B1 et B2 → de même ; f : B2 sans « par_derive » →
    UN refus « B2 » « manquant » ; g : B2 sans AUCUN chiffre de vraies → UN refus « B2 » « manquant » ; h : B2 compté
    sur les arrivées au juge → UN refus « B2 » « contraire au contrat » ; i : vrai B1 (1/192), B2 aux chiffres du jour
    réassemblés par Cowork (0/96, borne 0,0385 ; détail par dérive FABRIQUÉ, Cowork ne l'a pas donné) et vrai banc des
    tricheurs → OUVERT ; j : l'affichage a une ligne pour chacun des trois bancs, et dit la provenance de B1
    (« --assembler sur les sorties du banc B1 ») et de B2 (« --assembler sur les sorties du banc B2 », et jamais
    « --assembler-b2 », figé à la largeur 0.1 — correction du 16-12-2026) ; GARDE DES BANCS IDENTIQUES (16-12-2026, défaut trouvé à la
    relecture à mandat inversé d'A-1481 : le vrai B1 recopié sous « B2 » ouvrait la porte, sortie True) : k : le vrai
    B1 recopié tel quel sous « B2 » → UN refus « IDENTIQUES » qui nomme B1 et B2 ; k2 : la même copie au réglage
    réécrit (un texte) → refusée de même ; k3 (défaut PB-7 du RELU de Cowork 6f407f898, réparé le 16-12-2026) : la
    même copie avec la borne ÉCRITE retouchée, 0.02891 au lieu de 0.0289 — écart 0,00001, sous la tolérance de la
    borne écrite, donc acceptée par le contrôle de l'écart — → refusée de même : la garde ne compare que les COMPTES ;
    k4 (sonde du superviseur R-759 du 16-12-2026, PB-4 de Cowork) : la même copie avec la dérive « 0 » (80/0) coupée en
    « 0 » : 40/0 et « 0.0 » : 40/0 → UN refus « B2 » « même dérive écrite deux fois », au TEST D'ENTRÉE (pas
    « IDENTIQUES ») ; k5 : un B2 distinct dont le détail porte « 0.06 » et « 0.060 » → refusé de même ; m : le vrai B1
    et un B2 qui ne diffère que par le détail par dérive (80/80 redécoupé en 79/81) → OUVERT (rougit si le détail
    sort de CONTRATS.COMPTES_COMPARES_ENTRE_BANCS) ; k6 (superviseur R-759, tour 7) : la copie avec la clé « 0 »
    réécrite « 1e-300 » → refusée « IDENTIQUES » ; k7 : la copie avec les comptes de « 0.06 » et « 0.12 » permutés →
    refusée de même (la garde compare le détail SANS ses clés ; sabotage S58) ;
    l : B1 et B2 qui ne diffèrent que d'une vraie stratégie reconnue (30/40
    contre 29/40) → OUVERT — le cas qui doit échouer à la garde, pour qu'elle ne sur-détecte pas (rougit si
    vraies_reconnues sort de la liste du contrat). [rend: 2]
    [sort: non]"""
    pv = _pv(racine)
    vrai_o, _envoyees = _chiffres_du_vrai_banc_ordinaire()
    vrai_t = _chiffres_du_vrai_banc_des_tricheurs()
    echoue = _chiffres(72, 0, 0.0507)

    def cas(bancs, attendu):
        return _cas_banc(racine, lambda d: _constat(d, "2026-12-10_18h00", banc=bancs), attendu)

    def sans(*cles):
        b = _banc_rempli(B1=dict(vrai_o), tricheurs=dict(vrai_t))
        for k in cles:
            b["bancs"].pop(k)
        return b
    ancienne = sans("B1", "B2")
    ancienne["bancs"]["ordinaire"] = dict(vrai_o)
    b2_sans_vraies = _chiffres(vraies=False, denominateur="toutes_les_idees_sans_talent", par_derive=_derives(96, 0))
    # k4 : la sonde du superviseur R-759 (16-12-2026) — le vrai B1 recopié sous « B2 », la dérive « 0 » (80/0) coupée
    # en « 0 » : 40/0 et « 0.0 » : 40/0, aucun compte total changé
    coupee = dict(vrai_o, par_derive=dict(vrai_o["par_derive"]))
    entier = coupee["par_derive"].pop("0")
    coupee["par_derive"]["0"] = {"n": entier["n"] // 2, "validees": 0}
    coupee["par_derive"]["0.0"] = {"n": entier["n"] - entier["n"] // 2, "validees": entier["validees"]}
    # m : le vrai B1 et un B2 qui ne diffère QUE par le détail par dérive (80/80 → 79/81) → la garde ne doit pas
    # refuser (le cas qui rougit si le détail par dérive sort de la liste des comptes du contrat)
    redecoupe = dict(vrai_o, par_derive={"0": {"n": 79, "validees": 0}, "0.06": {"n": 81, "validees": 0},
                                         "0.12": dict(vrai_o["par_derive"]["0.12"])})
    # k6, k7 : sondes du superviseur R-759 (tour 7, 16-12-2026, « RUSTINE, À REPRENDRE ») — le vrai B1 recopié sous
    # « B2 », clé « 0 » réécrite « 1e-300 » (k6) ; comptes de « 0.06 » et « 0.12 » permutés (k7) → la garde, qui
    # compare le détail SANS ses clés (correction (a)), doit refuser « IDENTIQUES »
    renommee = dict(vrai_o, par_derive={("1e-300" if c == "0" else c): dict(e) for c, e in vrai_o["par_derive"].items()})
    permutee = dict(vrai_o, par_derive=dict(vrai_o["par_derive"], **{"0.06": dict(vrai_o["par_derive"]["0.12"]),
                                                                    "0.12": dict(vrai_o["par_derive"]["0.06"])}))
    res = [
        ("a", cas(_banc_rempli(B1=dict(vrai_o), B2=echoue, tricheurs=dict(vrai_t)),
                  lambda r: len(r) == 1 and "« B2 »" in r[0] and "AU-DESSUS du seuil" in r[0])),
        ("b", cas(_banc_rempli(B1=echoue, tricheurs=dict(vrai_t)),
                  lambda r: len(r) == 1 and "« B1 »" in r[0] and "AU-DESSUS du seuil" in r[0])),
        ("c", cas(sans("B1"), lambda r: len(r) == 1 and "SANS les chiffres" in r[0])),
        ("d", cas(sans("B2"), lambda r: len(r) == 1 and "SANS les chiffres" in r[0])),
        ("e", cas(ancienne, lambda r: len(r) == 1 and "SANS les chiffres" in r[0])),
        ("f", cas(_banc_rempli(B1=dict(vrai_o), B2=_chiffres(par_derive=None), tricheurs=dict(vrai_t)),
                  lambda r: len(r) == 1 and "« B2 »" in r[0] and "manquant" in r[0] and "par_derive" in r[0])),
        ("g", cas(_banc_rempli(B1=dict(vrai_o), B2=b2_sans_vraies, tricheurs=dict(vrai_t)),
                  lambda r: len(r) == 1 and "« B2 »" in r[0] and "manquant" in r[0] and "vraies_jugees" in r[0])),
        ("h", cas(_banc_rempli(B1=dict(vrai_o), B2=_chiffres(denominateur="arrivees_au_juge"), tricheurs=dict(vrai_t)),
                  lambda r: len(r) == 1 and "« B2 »" in r[0] and "contraire au contrat" in r[0])),
        ("i", cas(_banc_rempli(B1=dict(vrai_o), B2=_chiffres(96, 0, 0.0385), tricheurs=dict(vrai_t)),
                  lambda r: r == [])),
        ("k", cas(_banc_rempli(B1=dict(vrai_o), B2=dict(vrai_o), tricheurs=dict(vrai_t)),
                  lambda r: len(r) == 1 and "« B1 » et « B2 »" in r[0] and "IDENTIQUES" in r[0])),
        ("k2", cas(_banc_rempli(B1=dict(vrai_o), B2=dict(vrai_o, reglage="banc B2, réglage réécrit"),
                                tricheurs=dict(vrai_t)),
                   lambda r: len(r) == 1 and "« B1 » et « B2 »" in r[0] and "IDENTIQUES" in r[0])),
        ("k3", cas(_banc_rempli(B1=dict(vrai_o), B2=dict(vrai_o, borne_haute=0.02891), tricheurs=dict(vrai_t)),
                   lambda r: len(r) == 1 and "« B1 » et « B2 »" in r[0] and "IDENTIQUES" in r[0])),
        ("k4", cas(_banc_rempli(B1=dict(vrai_o), B2=coupee, tricheurs=dict(vrai_t)),
                   lambda r: len(r) == 1 and "« B2 »" in r[0] and "même dérive écrite deux fois" in r[0]
                   and "IDENTIQUES" not in r[0])),
        ("k5", cas(_banc_rempli(B1=dict(vrai_o), B2=_chiffres(vraies_reconnues=29, par_derive={
            "0.06": {"n": 48, "validees": 0}, "0.060": {"n": 48, "validees": 0}}), tricheurs=dict(vrai_t)),
                   lambda r: len(r) == 1 and "« B2 »" in r[0] and "même dérive écrite deux fois" in r[0])),
        ("k6", cas(_banc_rempli(B1=dict(vrai_o), B2=renommee, tricheurs=dict(vrai_t)),
                   lambda r: len(r) == 1 and "« B1 » et « B2 »" in r[0] and "IDENTIQUES" in r[0])),
        ("k7", cas(_banc_rempli(B1=dict(vrai_o), B2=permutee, tricheurs=dict(vrai_t)),
                   lambda r: len(r) == 1 and "« B1 » et « B2 »" in r[0] and "IDENTIQUES" in r[0])),
        ("m", cas(_banc_rempli(B1=dict(vrai_o), B2=redecoupe, tricheurs=dict(vrai_t)), lambda r: r == [])),
        ("l", cas(_banc_rempli(B1=_chiffres(), B2=_chiffres(vraies_reconnues=29), tricheurs=dict(vrai_t)),
                  lambda r: r == [])),
    ]
    t = tempfile.mkdtemp(prefix="portes_banc_deux_")
    try:
        _constat(t, "2026-12-10_18h00", banc=_banc_rempli(B1=dict(vrai_o), tricheurs=dict(vrai_t)))
        aff = [x for x in pv.chiffres_du_banc(racine, t) if "PAR TYPE DE MARCHÉ" not in x]
        ok_j = (len(aff) == 3 and "« B1 »" in aff[0] and "1/192" in aff[0]
                and "--assembler sur les sorties du banc B1" in aff[0]
                and "« B2 »" in aff[1] and "0/96" in aff[1]
                and "--assembler sur les sorties du banc B2" in aff[1] and "--assembler-b2" not in aff[1]
                and "« tricheurs »" in aff[2] and "0/176" in aff[2])
    finally:
        shutil.rmtree(t, ignore_errors=True)
    res.append(("j", (ok_j, "affichage : %s" % [x[:160] for x in aff])))
    return all(v for _, (v, _d) in res), " · ".join("%s %s %s" % (k, "ok" if v else "ROUGE", d[:200])
                                                  for k, (v, d) in res)


def w2(racine):
    """W2 — R-708, superviseur R-759 du 10-12-2026, point 3 : UN SEUL test d'entrée des chiffres d'un banc,
    `PORTES_DU_PREMIER_VERDICT._raison_contre_les_chiffres`, que la porte (`_refus_des_chiffres_du_banc`) ET
    l'affichage (`chiffres_du_banc`) appellent. ① accord : borne de l'ordinaire NaN — la porte la refuse et
    l'affichage dit « illisibles » pour l'ordinaire (il n'affiche pas « 0/96 ») et affiche les tricheurs ; ② sonde :
    la fonction remplacée dans le processus par une qui rend « SONDE W2 » — la porte ET l'affichage la citent.
    [rend: 2] [sort: non]"""
    pv = _pv(racine)
    t = tempfile.mkdtemp(prefix="portes_banc_w2_")
    try:
        _constat(t, "2026-12-10_18h00", banc=_banc_rempli(B1=_chiffres(borne_haute=float("nan"))))
        porte = pv.refus_du_banc(racine, t)
        aff = [x for x in pv.chiffres_du_banc(racine, t) if "PAR TYPE DE MARCHÉ" not in x]   # A-1481 : B2 en a une
        ok1 = (len(porte) == 1 and "« B1 »" in porte[0] and len(aff) == 3      # A-1481 : B1, B2, tricheurs
               and "illisibles" in aff[0] and "0/96" not in aff[0] and "« B2 »" in aff[1] and "0/96" in aff[1]
               and "« tricheurs »" in aff[2] and "0/96" in aff[2])
        garde = getattr(pv, "_raison_contre_les_chiffres", None)
        pv._raison_contre_les_chiffres = lambda ch, banc: "SONDE W2"
        try:
            porte2 = pv.refus_du_banc(racine, t)
            aff2 = pv.chiffres_du_banc(racine, t)
        finally:
            pv._raison_contre_les_chiffres = garde
        ok2 = (garde is not None and len(porte2) == 3 and all("SONDE W2" in x for x in porte2)
               and len(aff2) == 3 and all("SONDE W2" in x for x in aff2))
    finally:
        shutil.rmtree(t, ignore_errors=True)
    return ok1 and ok2, "accord : porte %s · affichage %s · sonde : porte %s · affichage %s" % (
        [x[-120:] for x in porte], [x[-120:] for x in aff], [x[-60:] for x in porte2], [x[-60:] for x in aff2])


def w1(racine):
    """W1 — R-708 (A-1381) : UNE seule fourchette de Wilson numérique. ① `MODULE_JUGEMENT.bornes_de_wilson(0, 96)`
    rend une borne haute de 0,03848 (à 1e-5) et sa borne basse pour 7 sur 12 égale, à 1e-9, celle de l'AUTRE copie
    `wilson_bas` (témoin indépendant, mesuré le 19-09-2026 : 31,95 %) ; ② le banc (`_wilson`) l'APPELLE : remplacée
    dans le processus par une fonction qui rend (0,1 ; 0,2), le texte du banc devient « [10.0 ; 20.0] ».
    [rend: 2] [sort: non]"""
    pv = _pv(racine)
    mj = sys.modules["MODULE_JUGEMENT"]
    haut = mj.bornes_de_wilson(0, 96)[1]
    bas_7_12 = mj.bornes_de_wilson(7, 12)[0]
    ok1 = abs(haut - 0.03848) < 1e-5 and abs(100 * bas_7_12 - mj.wilson_bas(12, 100 * 7 / 12)) < 1e-9
    spec = importlib.util.spec_from_file_location("BANC_W1", os.path.join(racine, "programmes",
                                                                          "BANC_DES_STRATEGIES_SIMULEES.py"))
    banc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(banc)
    reel = banc._wilson(0, 96)
    mj_du_banc = banc._modules_de_l_ecrivain_d_essai()[1]
    garde = mj_du_banc.bornes_de_wilson
    mj_du_banc.bornes_de_wilson = lambda x, n, z=1.96: (0.1, 0.2)
    try:
        remplace = banc._wilson(0, 96)
    finally:
        mj_du_banc.bornes_de_wilson = garde
    ok2 = reel == "0/96 (0 %) [0.0 ; 3.8]" and remplace.endswith("[10.0 ; 20.0]")
    del pv
    return ok1 and ok2, "borne haute 0/96 %.6f · basse 7/12 %.4f · banc %r · banc remplacé %r" % (
        haut, bas_7_12, reel, remplace)


def p1(racine):
    """P1 — calibrage vert ET constat complet dans le même dépôt → la porte entière rend []. [rend: 2] [sort: non]"""
    pv = _pv(racine)
    d, c = _depot()
    try:
        _constat(os.path.join(d, "gouvernance", "constats_p_banc"), "2026-12-10_18h00")
        _git(d, "add", "gouvernance")                  # commité : un constat non suivi salirait l'arbre (C9)
        _git(d, "commit", "-q", "-m", "constat")
        # le calibrage est joué APRÈS le constat : gouvernance/ n'est pas tolérée par `INSTALLER.meme_code` (A-1433,
        # 12-12-2026), un calibrage joué avant le constat ne vaudrait plus pour HEAD
        _resultat(d, 10, _json(0, _git(d, "rev-parse", "HEAD")))
        r = pv.motifs_des_portes_du_premier_verdict(d)
        return r == [], "rendu : %s" % (r or "[] (ouvertes)")
    finally:
        shutil.rmtree(d, ignore_errors=True)


def j1(racine):
    """J1 — la porte RÉELLE du juge (`JUGER_UNE_FICHE._refus_de_la_grille`) sur la racine rend EXACTEMENT les refus des
    deux portes, `refus_du_calibrage(racine) + refus_du_banc(racine)`, au préfixe du contrat, et pas une liste vide
    quand l'une des deux refuse. POURQUOI UNE PROPRIÉTÉ ET NON PLUS « E5-K ET P-BANC » : le constat de 12h18 du
    18-12-2026, installé sur main (a0275103d, la condition de Cowork remplie), a OUVERT la porte P-BANC —
    `refus_du_banc('.')` rend [] sur main 494ad47a1 — et J1, qui exigeait une raison P-BANC, est devenu rouge
    (PortesPremierVerdict, passage 50370827887 : « 1 raison(s) dont 1 des portes : E5-K-CALIBRAGE-VERT … ») sans
    qu'aucun code n'ait changé. Le cas épelait l'état des portes au lieu de vérifier que le juge les recopie toutes.
    Sabotages : S10 (le juge n'appelle plus les portes) et S13 (les portes rendues vides) font rougir J1 TANT QU'UNE
    porte refuse sur la racine ; les deux portes ouvertes, ils ne mordraient plus (la sortie le dit : « attendu [] »).
    L'attendu passe par `raison_sans_le_separateur` du juge, comme ses raisons. [rend: 2] [sort: non]"""
    pv = _pv(racine)
    import CONTRATS_DES_FICHIERS as C
    brut = pv.refus_du_calibrage(racine) + pv.refus_du_banc(racine)
    spec = importlib.util.spec_from_file_location("JUGER_UNE_FICHE", os.path.join(racine, "programmes", "JUGER_UNE_FICHE.py"))
    jf = importlib.util.module_from_spec(spec)
    sys.modules["JUGER_UNE_FICHE"] = jf
    spec.loader.exec_module(jf)
    r = jf._refus_de_la_grille(racine)
    # le juge neutralise « ; » dans chaque raison (`raison_sans_le_separateur`, écrite une fois, R-708) : l'attendu
    # passe par LA même fonction (premier jet du 18-12-2026 : « HEAD … ; 0 passage(s) » contre « HEAD … · 0 »)
    attendu = [jf.raison_sans_le_separateur(x) for x in brut]
    portes = [x for x in r if x.startswith(C.PREFIXE_DES_PORTES_DU_PREMIER_VERDICT)]
    ok = portes == attendu and all(x.startswith(C.PREFIXE_DES_PORTES_DU_PREMIER_VERDICT) for x in attendu)
    return ok, "%d raison(s) dont %d des portes, attendu %d (calibrage + banc) : %s" % (
        len(r), len(portes), len(attendu), [x[:90] for x in portes][:4] or "attendu []")


def j2(racine):
    """J2 — la même propriété que J1 (raisons des portes du juge = `refus_du_calibrage + refus_du_banc`, dans cet
    ordre, au préfixe du contrat), jouée sur une RACINE FABRIQUÉE où LES DEUX portes refusent : une copie des
    programmes, de la gouvernance, de la loi en attente, de la grille et de son reçu, HORS DÉPÔT GIT (le calibrage
    refuse : « HEAD illisible ») et SANS LE DOSSIER DES CONSTATS (le banc refuse : « aucun constat daté »).
    POURQUOI (superviseur R-759 du 18-12-2026, 22h55, « RUSTINE, À REPRENDRE » sur J1) : sur la vraie racine, seule
    E5-K refuse ; une fonction des portes qui OUBLIE `refus_du_banc` (sabotage S59) ou un juge qui ne garde que la
    PREMIÈRE raison des portes (sabotage S60) laissaient J1 vert, en silence. Ici l'attendu compte 2 raisons, une
    par porte, et l'épreuve exige les deux identifiants. ①rôle ci-dessus ②cas J2 ③racine (la vraie, ou la copie
    sabotée) ④copie possible ⑤DEUX valeurs ⑥copier, retirer, lancer ⑦— ⑧ci-dessus ⑨la raison du calibrage est
    celle d'un dossier sans git, pas d'un calibrage rouge (les cas C le couvrent) ⑩dossier temporaire, effacé
    ⑪rend. [rend: 2] [sort: non]"""
    d = tempfile.mkdtemp(prefix="portes_pv_j2_")
    try:
        for rel in ("programmes", "gouvernance", "etudes/R505_V2/EN_ATTENTE_D_I1"):
            if os.path.isdir(os.path.join(racine, rel)):
                shutil.copytree(os.path.join(racine, rel), os.path.join(d, rel),
                                ignore=shutil.ignore_patterns("__pycache__"))
        for rel in ("donnees/GRILLE_R505_V2.csv", "donnees/RECU_DES_LIGNES_BRANCHEES.json", "BACKLOG_DECISIONS.md"):
            if os.path.exists(os.path.join(racine, rel)):
                os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
                shutil.copyfile(os.path.join(racine, rel), os.path.join(d, rel))
        pv = _pv(d)
        import CONTRATS_DES_FICHIERS as C
        shutil.rmtree(os.path.join(d, C.DOSSIER_DES_CONSTATS_DU_BANC), ignore_errors=True)
        brut = pv.refus_du_calibrage(d) + pv.refus_du_banc(d)
        spec = importlib.util.spec_from_file_location("JUGER_UNE_FICHE", os.path.join(d, "programmes", "JUGER_UNE_FICHE.py"))
        jf = importlib.util.module_from_spec(spec)
        sys.modules["JUGER_UNE_FICHE"] = jf
        spec.loader.exec_module(jf)
        r = jf._refus_de_la_grille(d)
        attendu = [jf.raison_sans_le_separateur(x) for x in brut]
        portes = [x for x in r if x.startswith(C.PREFIXE_DES_PORTES_DU_PREMIER_VERDICT)]
        ok = (portes == attendu and len(attendu) == 2 and "E5-K-CALIBRAGE-VERT" in attendu[0]
              and "P-BANC" in attendu[1])
        return ok, "racine fabriquée : %d raison(s) dont %d des portes, attendu %d : %s" % (
            len(r), len(portes), len(attendu), [x[:70] for x in portes][:4] or "AUCUNE")
    finally:
        shutil.rmtree(d, ignore_errors=True)

def c11(racine):
    """C11 — PA-1 de Cowork (11-12-2026) : 11 ROUGE sur HEAD, puis 12 VERT relancé sur l'ancêtre A → refus qui nomme 11
    (le résultat le plus proche du code jugé fait foi, pas le dernier lancé). [rend: 2] [sort: non]"""
    return _cas_calibrage(racine, lambda d, c: (_resultat(d, 11, _json(1, c["B"])), _resultat(d, 12, _json(0, c["A"]))),
                          lambda r: len(r) == 1 and "passage 11" in r[0])


def c12(racine):
    """C12 — A-1433 : vert (passage 10) sur B, puis un commit qui change f.txt (du code au sens d'`INSTALLER.meme_code`)
    devient HEAD → refus « aucun résultat … joué sur le même code », 1 passage sur un ancêtre périmé. Avant la
    réparation, la porte s'ouvrait : B est un ancêtre de HEAD. [rend: 2] [sort: non]"""
    def poser(d, c):
        _resultat(d, 10, _json(0, c["B"]))
        open(os.path.join(d, "f.txt"), "w").write("le calcul de k a changé")
        _git(d, "commit", "-q", "-am", "code changé")
    return _cas_calibrage(racine, poser, lambda r: len(r) == 1 and "E5-K-CALIBRAGE-VERT" in r[0]
                          and "aucun résultat" in r[0] and "même code" in r[0] and "dont 1 sur un ancêtre" in r[0])


def c13(racine):
    """C13 — A-1433 : vert (passage 10) sur B, puis un commit qui ne change QUE echanges/ devient HEAD → [] : le
    résultat joué sur l'ancêtre vaut (même code). Garde contre une réparation trop stricte (égalité exacte des commits).
    [rend: 2] [sort: non]"""
    return _cas_calibrage(racine, lambda d, c: (_resultat(d, 10, _json(0, c["B"])), _commit_note(d, "C")),
                          lambda r: r == [])


def _robots_apres_le_calibrage(d, cours_apres, code=None):
    """Pose le scénario A-1535 : un commit porte le fichier des cours (deux séances : 2026-06-08 et 2026-12-17), le
    calibrage y est joué VERT (passage 10), puis un commit du « circuit du soir » écrit des fichiers déclarés écrits sur main par les robots
    (CONTRATS_DES_FICHIERS.ECRITS_SUR_MAIN_PAR_LES_ROBOTS : le fichier des cours, gouvernance/PILOTE.md,
    rapports/audit_du_jour.md) et devient HEAD. Au commit joué, le maître porte COURS_DU_PASSE (2026-06-08) et
    COURS_DU_17 (2026-12-17) : chaque cas donne le texte ENTIER du maître à HEAD. ①poser ②C14, C15, C16 ③dépôt, texte des cours à HEAD, et un fichier
    de code {chemin: texte} à changer dans le même commit (C15) ④dépôt de `_depot` ⑤aucune ⑥écrire, commiter, poser le
    résultat ⑦dates AAAA-MM-JJ ⑧des lignes FABRIQUÉES de la forme du maître (une vraie ligne de donnees/ ne se publie pas, A-555) ⑨— ⑩écrit et commite ⑪rend. [rend: 0] [sort: non]"""
    os.makedirs(os.path.join(d, "donnees"), exist_ok=True)
    f = os.path.join(d, "donnees", "cours_maitre.csv")
    open(f, "w").write(ENTETE_DES_COURS + COURS_DU_PASSE + COURS_DU_17)
    _git(d, "add", "donnees")
    _git(d, "commit", "-q", "-m", "cours du 17")
    _resultat(d, 10, _json(0, _git(d, "rev-parse", "HEAD")))
    open(f, "w").write(cours_apres)
    for rel, texte in (("gouvernance/PILOTE.md", "pilote du soir"), ("rapports/audit_du_jour.md", "audit du soir"),
                       *((code or {}).items())):
        os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
        open(os.path.join(d, rel), "w").write(texte)
    _git(d, "add", "-A")
    _git(d, "commit", "-q", "-m", "circuit du soir")


ENTETE_DES_COURS = "valeur,date,open,high,low,close,volume,source\n"
COURS_DU_17 = "ACCOR,2026-12-17,49.10,49.60,49.00,49.50,1000000,abc\n"
COURS_DU_PASSE = "ACCOR,2026-06-08,40.00,41.00,39.00,40.50,900000,abc\n"   # une séance dans la période de la fiche C5
# Ligne FABRIQUÉE, de la forme exacte du maître (valeur,date,open,high,low,close,volume,source) : une vraie ligne de
# donnees/ ne se publie pas (FABRIQUER_LE_CIRCUIT_PUBLIC.ligne_de_donnees_publiee, A-555, A-662 ; refus mesuré par
# ENVOYER_LES_EPREUVES_SUR_GITHUB le 19-12-2026). Écart à R-732 assumé : une vraie ligne ne peut pas partir sur GitHub.
SEANCE_NOUVELLE_DU_18 = "VALEUR_FICTIVE,2026-12-18,12.34,12.56,12.30,12.50,123456,abc\n"


def c14(racine):
    """C14 — A-1535 (mesure du 19-12-2026 : le vert du passage 50399002899 sur c754d5884 était périmé sur d64dca64e par
    56 chemins des robots) : après le calibrage vert, SEULS des fichiers écrits par les robots changent (une séance
    NOUVELLE ajoutée au maître, PILOTE, audit) → [] : le calibrage vaut toujours. [rend: 2] [sort: non]"""
    return _cas_calibrage(racine, lambda d, c: _robots_apres_le_calibrage(
        d, ENTETE_DES_COURS + COURS_DU_PASSE + COURS_DU_17 + SEANCE_NOUVELLE_DU_18), lambda r: r == [])


def c15(racine):
    """C15 — A-1535, garde contre une réparation trop large : même nuit que C14, mais le commit change AUSSI un vrai
    programme (programmes/calcul_de_k.py) → refus « aucun résultat … même code ». [rend: 2] [sort: non]"""
    return _cas_calibrage(racine, lambda d, c: _robots_apres_le_calibrage(
        d, ENTETE_DES_COURS + COURS_DU_PASSE + COURS_DU_17 + SEANCE_NOUVELLE_DU_18, {"programmes/calcul_de_k.py": "K = 128\n"}),
        lambda r: len(r) == 1 and "E5-K-CALIBRAGE-VERT" in r[0] and "aucun résultat" in r[0] and "même code" in r[0])


def c16(racine):
    """C16 — A-1535, le contenu du maître (au commit joué : une séance du 2026-06-08 et une du 2026-12-17) :
    ① une séance du PASSÉ réécrite (le cas réel du commit 519cedd01 du 08-10-2026 : une ligne corrigée à la main dans
    la période de la fiche) → refus ; ② une séance ANCIENNE ajoutée en fin de fichier (un rattrapage) → refus ;
    ③ une séance du passé SUPPRIMÉE seule, sans aucun ajout (pré-relecture du 19-12-2026, I1 : seule la branche des
    retraits l'attrape) → refus ; ④ une séance ajoutée AU DERNIER JOUR déjà présent, pour une autre valeur (p3 : la
    règle « date strictement plus grande ») → refus. Tous peuvent changer k : le calibrage est à rejouer.
    [rend: 2] [sort: non]"""
    attendu = (lambda r: len(r) == 1 and "E5-K-CALIBRAGE-VERT" in r[0] and "aucun résultat" in r[0])
    v1, d1 = _cas_calibrage(racine, lambda d, c: _robots_apres_le_calibrage(
        d, ENTETE_DES_COURS + COURS_DU_PASSE + COURS_DU_17.replace("49.50", "51.50") + SEANCE_NOUVELLE_DU_18), attendu)
    v2, d2 = _cas_calibrage(racine, lambda d, c: _robots_apres_le_calibrage(
        d, ENTETE_DES_COURS + COURS_DU_PASSE + COURS_DU_17 + "ACCOR,2026-06-09,40.00,41.00,39.00,40.50,900000,abc\n"),
        attendu)
    v3, d3 = _cas_calibrage(racine, lambda d, c: _robots_apres_le_calibrage(d, ENTETE_DES_COURS + COURS_DU_17), attendu)
    v4, d4 = _cas_calibrage(racine, lambda d, c: _robots_apres_le_calibrage(
        d, ENTETE_DES_COURS + COURS_DU_PASSE + COURS_DU_17 + "AIRBUS,2026-12-17,196.00,198.00,195.00,197.00,1500000,abc\n"),
        attendu)
    return v1 and v2 and v3 and v4, "① passé réécrit : %s · ② séance ancienne ajoutée : %s · ③ séance du passé " \
        "supprimée seule : %s · ④ séance du dernier jour ajoutée : %s" % (d1, d2, d3, d4)


CAS = (("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4), ("C5", c5), ("C6", c6), ("C7", c7), ("C8", c8), ("C9", c9), ("C10", c10), ("C11", c11), ("C12", c12), ("C13", c13), ("C14", c14), ("C15", c15), ("C16", c16),
       ("B1", b1), ("B2", b2), ("B3", b3), ("B4", b4), ("B5", b5), ("B6", b6), ("B7", b7), ("B8", b8), ("B9", b9), ("B10", b10), ("B11", b11), ("B12", b12), ("B13", b13),
       ("W1", w1), ("W2", w2), ("P1", p1),
       ("J1", j1), ("J2", j2))
P = "PORTES_DU_PREMIER_VERDICT.py"
# (nom, programme, texte exact, remplacement, cas visé) — chacun doit faire rougir SON cas
SABOTAGES = (
    ("S1_code_non_lu", P, "        if type(sortie) is not int or sortie != 0:\n", "        if False:\n", "C1"),
    ("S2_hors_histoire_admis", P, "            elif meme_code_du_calibrage(racine, pointe, head):",
     "            elif True:", "C4"),
    # A-1433 (12-12-2026) : l'ancienne propriété (« un ancêtre suffit ») revient à la place de meme_code → C12 rougit
    ("S36_ancetre_admis_sans_meme_code", P, "            elif meme_code_du_calibrage(racine, pointe, head):",
     '            elif git(racine, "merge-base", "--is-ancestor", pointe, head).returncode == 0:', "C12"),
    # A-1433 : `meme_code` remplacé par l'égalité exacte des commits → C13 rougit (la tolérance d'echanges/ est éprouvée)
    ("S37_egalite_stricte", P, "            elif meme_code_du_calibrage(racine, pointe, head):",
     "            elif pointe == head:", "C13"),
    # A-1433 : la tolérance retirée DANS INSTALLER (la définition unique) → C13 rougit : la porte lit bien celle-là
    ("S38_meme_code_d_installer_strict", "INSTALLER.py",
     "    return not code_entre(racine, jouee, relue, ecrits_sur_main=ecrits_sur_main)\n", "    return False\n", "C13"),
    # S3 recalé le 11-12-2026 (PA-1 de Cowork) : la désignation vit dans `resultat_qui_fait_foi`
    ("S3_le_plus_ancien", P, "    return max(rouges or derniers, key=lambda x: x[0])\n",
     "    return min(dans_l_histoire, key=lambda x: x[0])\n", "C3"),
    # PA-1 de Cowork : l'ancien choix par le seul numéro de passage revient → C11 rougit
    ("S3b_numero_au_lieu_du_code", P, "        passage, res = resultat_qui_fait_foi(racine, dans_l_histoire, git)\n",
     "        passage, res = max(dans_l_histoire, key=lambda x: x[0])\n", "C11"),
    ("S4_illisible_ignore", P, "        if plus_recents:\n", "        if False:\n", "C5"),
    ("S5_faux_vaut_zero", P, "        if type(sortie) is not int or sortie != 0:\n", "        if sortie != 0:\n", "C6"),
    ("S6_le_plus_ancien_constat", P, "        date, nom = dates[-1]\n", "        date, nom = dates[0]\n", "B3"),
    ("S7_remplie_en_texte", P, '            elif e["remplie"] is not True:\n', '            elif not e["remplie"]:\n', "B5"),
    ("S8_sans_source", P, '            elif not (isinstance(e["source"], str) and e["source"].strip()\n',
     '            elif False and (isinstance(e["source"], str) and e["source"].strip()\n', "B5"),
    ("S9_date_non_lue", P, '        if constat["forme"] != C.FORME_DU_CONSTAT_DU_BANC or constat["date"] != date:\n',
     '        if constat["forme"] != C.FORME_DU_CONSTAT_DU_BANC:\n', "B4"),
    ("S10_juge_sans_portes", "JUGER_UNE_FICHE.py",
     "        motifs += list(PV.motifs_des_portes_du_premier_verdict(racine))\n", "        pass\n", "J1"),
    ("S11_sans_constat_ouvert", P, "        if not dates:\n", "        if not dates:\n            return []\n", "B6"),
    ("S12_tous_les_codes", "RESULTATS_DES_EPREUVES_LONGUES.py",
     "        if len(morceaux) != 2 or morceaux[1] != code or not morceaux[0].isdigit():\n",
     "        if len(morceaux) != 2 or not morceaux[0].isdigit():\n", "C2"),
    ("S13_portes_ouvertes", P, "        motifs = refus_du_calibrage(racine) + refus_du_banc(racine)\n",
     "        motifs = []\n", "J1"),
    # superviseur R-759 du 18-12-2026 (22h55), J1 « RUSTINE, À REPRENDRE » : l'oubli du banc et la liste tronquée
    # laissaient J1 vert ; J2 (les deux portes refusent) doit rougir
    ("S59_portes_sans_le_banc", P, "        motifs = refus_du_calibrage(racine) + refus_du_banc(racine)\n",
     "        motifs = refus_du_calibrage(racine)\n", "J2"),
    ("S60_juge_garde_la_premiere_raison", "JUGER_UNE_FICHE.py",
     "        motifs += list(PV.motifs_des_portes_du_premier_verdict(racine))\n",
     "        motifs += list(PV.motifs_des_portes_du_premier_verdict(racine))[:1]\n", "J2"),
    # superviseur R-759 du 10-12-2026 : chaque réparation, retirée, doit faire rougir son cas
    ("S14_sommet_non_compare", P,
     "    if code != 0 or not sommet or os.path.realpath(sommet) != os.path.realpath(racine):\n", "    if False:\n", "C8"),
    ("S15_arbre_sale_admis_par_la_porte", P, '    if not propre:\n        return "arbre de travail',
     '    if False:\n        return "arbre de travail', "C9"),
    ("S16_arbre_sale_admis_par_le_juge", "JUGER_UNE_FICHE.py",
     '    if sortie.strip():\n        return False, "arbre de travail non propre',
     '    if False:\n        return False, "arbre de travail non propre', "C9"),
    ("S17_futur_admis", P, "        if quand > datetime.now(PARIS):\n", "        if False:\n", "B7"),
    ("S18_heure_non_lue", P,
     "            quand = datetime.strptime(date, FORMAT_DE_LA_DATE_D_UN_CONSTAT).replace(tzinfo=PARIS)\n",
     "            quand = datetime(2000, 1, 1, tzinfo=PARIS)\n", "B7"),
    # A-1381 (10-12-2026, 19h05) : le seuil du banc
    ("S19_seuil_non_compare", P, "        if haut > C.SEUIL_DE_LA_BORNE_DU_BANC:\n", "        if False:\n", "B8"),
    ("S20_borne_ecrite_crue", P, "        if abs(haut - borne) > C.TOLERANCE_DE_LA_BORNE_ECRITE:\n", "        if False:\n",
     "B8"),
    ("S21_chiffre_manquant_admis", P, "    if manquent:\n", "    if False:\n", "B8"),
    ("S22_tricheurs_non_lus", P, "    for b in C.BANCS_DU_CONSTAT_DU_BANC:\n        ch = bancs[b]\n",
     "    for b in C.BANCS_DU_CONSTAT_DU_BANC[:1]:\n        ch = bancs[b]\n", "B8"),
    ("S23_chiffres_non_lus", P, '            elif cond == "banc":\n', '            elif False:\n', "B8"),
    ("S24_banc_recopie_wilson", "BANC_DES_STRATEGIES_SIMULEES.py",
     "    bas, haut = _modules_de_l_ecrivain_d_essai()[1].bornes_de_wilson(x, n, z)\n    return \"%d/%d",
     "    bas, haut = 0.0, 0.038\n    return \"%d/%d", "W1"),
    ("S25_borne_basse_prise", P, "        haut = MJ.bornes_de_wilson(v, n, C.Z_DU_BANC)[1]\n        if abs",
     "        haut = MJ.bornes_de_wilson(v, n, C.Z_DU_BANC)[0]\n        if abs", "B8"),
    ("S26_entier_non_exige", P, "    if not (type(n) is int and n >= 1 and type(v) is int and 0 <= v <= n):\n",
     "    if not (n >= 1 and 0 <= v <= n):\n", "B8"),
    # superviseur R-759 du 10-12-2026 (DE FOND), points 1 à 3 : chaque réparation, retirée, fait rougir son cas
    ("S27_non_fini_admis", P, "    if non_finis:\n", "    if False:\n", "B9"),
    ("S28_vraies_non_exigees", P,
     "    if joue_des_vraies and not (type(j) is int and j >= 1 and type(r) is int and 0 <= r <= j):\n",
     "    if False:\n", "B10"),
    ("S29_contrat_sans_vraies", "CONTRATS_DES_FICHIERS.py", 'BANCS_QUI_JOUENT_DES_VRAIES = ("B1", "B2")\n',
     "BANCS_QUI_JOUENT_DES_VRAIES = ()\n", "B10"),
    ("S30_vraies_non_affichees", P, "% (r, j, 100 * r / j))\n", "% (0, 0, 0.0))\n", "B10"),
    ("S31_affichage_recopie_le_test", P,
     "            raison = _raison_contre_les_chiffres(ch, b)     # le même test que la porte (R-708)\n",
     '            raison = None if isinstance(ch, dict) and type(ch.get("n")) is int and type(ch.get("validees")) is '
     'int else "illisible"\n', "W2"),
    ("S32_porte_recopie_le_test", P,
     "        raison = _raison_contre_les_chiffres(ch, b)     # le seul test d'entrée (R-708)\n",
     '        raison = None if isinstance(ch, dict) and not set(C.CHIFFRES_D_UN_BANC) - set(ch) else "manquant"\n',
     "W2"),
    # 11-12-2026 (E5G rouge au passage 48658236985 ; recalé après le superviseur R-759, « RUSTINE, À REPRENDRE ») :
    # le remplacement CENTRAL du séparateur, retiré de `_refus_de_la_grille`, doit faire rougir C10
    ("S33_separateur_laisse", "JUGER_UNE_FICHE.py",
     "    return [raison_sans_le_separateur(x) for x in motifs]\n",
     "    return [str(x) for x in motifs]\n", "C10"),
    # 11-12-2026, PC-4 (RELU PRÉPARATOIRE de Cowork) : chaque moitié de la réparation, retirée, fait rougir B11
    ("S34_vraies_inventees_admises", P, "    if en_trop:\n", "    if False:\n", "B11"),
    ("S35_vraies_exigees_partout", P, "    joue_des_vraies = banc in C.BANCS_QUI_JOUENT_DES_VRAIES\n",
     "    joue_des_vraies = True\n", "B11"),
    # 16-12-2026, A-1477 (le dénominateur de chaque banc, les chiffres par dérive) : chaque garde, retirée, fait rougir B12
    ("S39_denominateur_non_lu", P,
     '    if attendu_den is None or ch["denominateur"] != attendu_den:\n', "    if False:\n", "B12"),
    ("S40_contrat_un_seul_denominateur", "CONTRATS_DES_FICHIERS.py",
     'DENOMINATEUR_DU_BANC = {"B1": "toutes_les_idees_sans_talent", "B2": "toutes_les_idees_sans_talent",\n',
     'DENOMINATEUR_DU_BANC = {"B1": "arrivees_au_juge", "B2": "toutes_les_idees_sans_talent",\n', "B12"),
    ("S41_derives_non_exigees", P,
     "    if banc in C.BANCS_CHIFFRES_PAR_DERIVE:        # A-1477 ① : les chiffres par type de marché, exigés\n",
     "    if False:\n", "B12"),
    ("S42_somme_non_verifiee", P, "    if somme_n != n or somme_v != validees:\n", "    if False:\n", "B12"),
    ("S43_derives_non_affichees", P,
     "                if C.CHIFFRE_PAR_DERIVE in ch:             # A-1477 ① : par type de marché, SANS seuil\n",
     "                if False:\n", "B12"),
    ("S44_denominateur_hors_contrat", "CONTRATS_DES_FICHIERS.py",
     'CHIFFRES_D_UN_BANC = ("n", "validees", "borne_haute", "reglage", "denominateur")\n',
     'CHIFFRES_D_UN_BANC = ("n", "validees", "borne_haute", "reglage")\n', "B12"),
    # 16-12-2026, A-1481 (B1 ET B2 exigés ensemble, PB-1 de Cowork) : retirer l'exigence d'un des deux, au contrat ou
    # dans la porte, doit faire rougir B13
    ("S45_contrat_sans_B2", "CONTRATS_DES_FICHIERS.py", 'BANCS_DU_CONSTAT_DU_BANC = ("B1", "B2", "tricheurs")\n',
     'BANCS_DU_CONSTAT_DU_BANC = ("B1", "tricheurs")\n', "B13"),
    ("S46_contrat_sans_B1", "CONTRATS_DES_FICHIERS.py", 'BANCS_DU_CONSTAT_DU_BANC = ("B1", "B2", "tricheurs")\n',
     'BANCS_DU_CONSTAT_DU_BANC = ("B2", "tricheurs")\n', "B13"),
    ("S47_porte_saute_B2", P, "    for b in C.BANCS_DU_CONSTAT_DU_BANC:\n        ch = bancs[b]\n",
     '    for b in [x for x in C.BANCS_DU_CONSTAT_DU_BANC if x != "B2"]:\n        ch = bancs[b]\n', "B13"),
    ("S48_porte_saute_B1", P, "    for b in C.BANCS_DU_CONSTAT_DU_BANC:\n        ch = bancs[b]\n",
     '    for b in [x for x in C.BANCS_DU_CONSTAT_DU_BANC if x != "B1"]:\n        ch = bancs[b]\n', "B13"),
    ("S49_un_seul_banc_suffit", P,
     "    if not isinstance(bancs, dict) or set(bancs) != set(C.BANCS_DU_CONSTAT_DU_BANC):\n",
     "    if not isinstance(bancs, dict) or not set(bancs) & {\"B1\", \"B2\"}:\n", "B13"),
    ("S50_B2_sans_derives", "CONTRATS_DES_FICHIERS.py", 'BANCS_CHIFFRES_PAR_DERIVE = ("B1", "B2")\n',
     'BANCS_CHIFFRES_PAR_DERIVE = ("B1",)\n', "B13"),
    ("S51_B2_sans_vraies", "CONTRATS_DES_FICHIERS.py", 'BANCS_QUI_JOUENT_DES_VRAIES = ("B1", "B2")\n',
     'BANCS_QUI_JOUENT_DES_VRAIES = ("B1",)\n', "B13"),
    ("S52_B2_sur_les_arrivees", "CONTRATS_DES_FICHIERS.py",
     '                        "tricheurs": "arrivees_au_juge"}\n',
     '                        "tricheurs": "arrivees_au_juge", "B2": "arrivees_au_juge"}\n', "B13"),
    # 16-12-2026, garde des bancs identiques (relecture à mandat inversé d'A-1481) : la retirer doit faire rougir
    # B13 k et k2 (le vrai B1 recopié sous « B2 » ouvrirait la porte)
    ("S53_bancs_identiques_admis", P, "            if comptes[a] == comptes[b]:\n",
     "            if False:\n", "B13"),
    # 16-12-2026, réparation PB-7 (RELU de Cowork 6f407f898) : remettre la borne écrite (et tout chiffre qui n'est pas
    # du texte) dans la comparaison doit faire rougir B13 k3 (la copie de B1 à la borne retouchée 0.02891 passerait)
    # (recalé le 16-12-2026 sur la liste du contrat : y ajouter la borne écrite)
    ("S54_borne_dans_la_garde", "CONTRATS_DES_FICHIERS.py",
     'COMPTES_COMPARES_ENTRE_BANCS = ("n", "validees", "vraies_jugees", "vraies_reconnues", CHIFFRE_PAR_DERIVE)\n',
     'COMPTES_COMPARES_ENTRE_BANCS = ("n", "validees", "borne_haute", "vraies_jugees", "vraies_reconnues", '
     'CHIFFRE_PAR_DERIVE)\n', "B13"),
    # 16-12-2026, superviseur R-759 sur PB-7 (« RUSTINE, À REPRENDRE ») : retirer le refus des clés de dérive de même
    # valeur doit faire rougir B13 k4 et k5 ; retirer un compte de la liste du contrat doit faire rougir B13 l ou m
    # 16-12-2026, superviseur R-759 tour 7, correction (a) : remettre les clés de dérive dans la comparaison doit
    # faire rougir B13 k6 et k7 (clé renommée, comptes permutés) — S58
    ("S58_cles_dans_la_garde", P,
     '                comptes[b][k] = sorted((e["n"], e["validees"]) for e in bancs[b][k].values())   # SANS les clés\n',
     '                comptes[b][k] = sorted((_cle_de_derive(cle), e["n"], e["validees"])\n'
     '                                       for cle, e in bancs[b][k].items())\n', "B13"),
    ("S55_derive_doublee_admise", P, "        if valeur in deja_lues:\n", "        if False:\n", "B13"),
    ("S56_contrat_sans_vraies_reconnues", "CONTRATS_DES_FICHIERS.py",
     'COMPTES_COMPARES_ENTRE_BANCS = ("n", "validees", "vraies_jugees", "vraies_reconnues", CHIFFRE_PAR_DERIVE)\n',
     'COMPTES_COMPARES_ENTRE_BANCS = ("n", "validees", "vraies_jugees", CHIFFRE_PAR_DERIVE)\n', "B13"),
    ("S57_contrat_sans_detail_par_derive", "CONTRATS_DES_FICHIERS.py",
     'COMPTES_COMPARES_ENTRE_BANCS = ("n", "validees", "vraies_jugees", "vraies_reconnues", CHIFFRE_PAR_DERIVE)\n',
     'COMPTES_COMPARES_ENTRE_BANCS = ("n", "validees", "vraies_jugees", "vraies_reconnues")\n', "B13"),
    # A-1535 (19-12-2026) : la tolérance des fichiers des robots retirée de la porte → C14 rougit
    ("S61_robots_perimant_le_calibrage", P, "    if not INS.meme_code(racine, pointe, head, ecrits_sur_main=True):  # A-1535 : plus les fichiers des robots\n",
     "    if not INS.meme_code(racine, pointe, head, ecrits_sur_main=False):\n", "C14"),
    # A-1535 : la tolérance ouverte À TOUT (un ancêtre suffit) → C15 rougit (un vrai programme changé passerait)
    ("S62_tolerance_sans_le_code", P, "    if not INS.meme_code(racine, pointe, head, ecrits_sur_main=True):  # A-1535 : plus les fichiers des robots\n",
     '    if INS.L.git(racine, "merge-base", "--is-ancestor", pointe, head).returncode != 0:\n', "C15"),
    # A-1535 : le contenu du maître n'est plus vérifié → C16 rougit (une séance du passé réécrite passerait)
    ("S63_cours_non_verifies", P, "    return not _cours_reecrits(racine, pointe, head)\n",
     "    return True\n", "C16"),
    # A-1535 : une séance ancienne ajoutée passe pour nouvelle → C16 rougit (son second sous-cas)
    ("S64_seance_ancienne_admise", P, " or champs[1] <= derniere:\n", ":\n", "C16"),
    # I1 de la pré-relecture du 19-12-2026 : la branche des retraits retirée → C16 ③ rougit (une séance supprimée passe)
    ("S65_retraits_ignores", P, "    if retraits:\n", "    if False:\n", "C16"),
    # p3 de la pré-relecture : « strictement plus grande » relâché en « au moins égale » → C16 ④ rougit
    ("S66_date_egale_admise", P, "champs[1] <= derniere:", "champs[1] < derniere:", "C16"),
)


def un_cas(nom, racine):
    """Joue un cas, rend (vert, détail). ①jouer ②main ③nom, racine ④— ⑤DEUX valeurs ⑥appel ⑦— ⑧une exception est
    un rouge (R-734) ⑨— ⑩celui du cas ⑪rend. [rend: 2] [sort: non]"""
    try:
        return dict(CAS)[nom](racine)
    except Exception as e:  # noqa: BLE001 — une exception est un rouge (R-734)
        return False, "EXCEPTION %s: %s" % (type(e).__name__, e)


def main(argv):
    """Verdict. ①cas puis sabotages ②ligne de commande ③argv ④— ⑤0, 1 ou 2 ⑥processus neufs ⑦— ⑧R-731 ⑨—
    ⑩dossiers temporaires ⑪rend. [rend: 1] [sort: non]"""
    if argv[1:2] == ["--un-cas"]:
        if len(argv) != 4 or argv[2] not in dict(CAS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        ok, d = un_cas(argv[2], os.path.abspath(argv[3]))
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", argv[2], d[:700]))
        return 0 if ok else 1
    pos = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--saboter"} or not os.path.isdir(os.path.join(pos[0], "programmes")):
        print(__doc__.split("LE SENS")[0])
        return 2
    racine = os.path.abspath(pos[0])
    rouge = False
    for nom, _f in CAS:
        p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", nom, racine],
                           capture_output=True, text=True, timeout=900)
        rouge |= p.returncode != 0
        print((p.stdout + p.stderr).strip()[-800:])
    if rouge or "--saboter" not in opts:
        print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert"))
        return 1 if rouge else 0
    travail = tempfile.mkdtemp(prefix="portes_pv_sab_")
    try:
        for nom, prog, avant, apres, vise in SABOTAGES:
            sab = os.path.join(travail, nom)
            shutil.copytree(os.path.join(racine, "programmes"), os.path.join(sab, "programmes"),
                            ignore=shutil.ignore_patterns("__pycache__"))
            if vise in ("B1", "J1", "J2", "C10"):     # ces cas lisent aussi la grille, son reçu, la loi en attente et les constats
                for rel in ("gouvernance", "etudes/R505_V2/EN_ATTENTE_D_I1", "tests"):
                    shutil.copytree(os.path.join(racine, rel), os.path.join(sab, rel),
                                    ignore=shutil.ignore_patterns("__pycache__"))
                for rel in ("donnees/GRILLE_R505_V2.csv", "donnees/RECU_DES_LIGNES_BRANCHEES.json", "BACKLOG_DECISIONS.md"):
                    if os.path.exists(os.path.join(racine, rel)):
                        os.makedirs(os.path.dirname(os.path.join(sab, rel)), exist_ok=True)
                        shutil.copyfile(os.path.join(racine, rel), os.path.join(sab, rel))
            f = os.path.join(sab, "programmes", prog)
            texte = open(f, encoding="utf-8").read()
            if texte.count(avant) != 1:
                print("NON APPLICABLE %s (texte visé présent %d fois)" % (nom, texte.count(avant)))
                rouge = True
                continue
            open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
            p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", vise, sab],
                               capture_output=True, text=True, timeout=900)
            mord = p.returncode == 1
            rouge |= not mord
            print("%s %-28s vise %s · %s" % ("MORD       " if mord else "NE MORD PAS", nom, vise,
                                             (p.stdout + p.stderr).strip()[-260:]))
            shutil.rmtree(sab, ignore_errors=True)
    finally:
        shutil.rmtree(travail, ignore_errors=True)
    print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert, chaque sabotage mord"))
    return 1 if rouge else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
