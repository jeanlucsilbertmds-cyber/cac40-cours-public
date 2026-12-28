#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_QUAND_JOUER_PARTOUT_Mer_02-12-2026.py — Mer 02-12-2026 (Paris). Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. A-1079 (Jean-Luc, 27-11-2026 à 16h30) a fait du réglage « quand jouer » (toujours, HAUSSE_CALME,
HAUSSE_AGITEE, BAISSE_CALME, BAISSE_AGITEE) une partie de la stratégie ; A-754 (Jean-Luc, 13-11-2026 à 16h30) : « s'il
y a un changement de paramètre, […] c'est une autre stratégie ». A-1163 ① (décision déléguée au Chat le 02-12-2026 à
18h24) : le réglage d'une version de moulinette se lit dans la COMBINATOIRE DE SA CHAÎNE, par une seule fonction,
`VERIFIER_LA_CHAINE.quand_jouer_de_la_chaine`. Le lot JQUAND l'a branchée dans le juge ; sa passe ② a relevé le MÊME
défaut ailleurs : d'autres lecteurs d'une fiche MARQUÉE la lisent encore SANS son réglage. Le lot JQUAND2 les répare
en appelant la même fonction (R-708 : deux implémentations d'une même chose divergent toujours). Ce programme
éprouve chaque réparation, avec une autre valeur que BAISSE_CALME : HAUSSE_CALME.

Il réutilise la fabrication de l'épreuve du lot JQUAND (tests/EPREUVES_DU_JUGE_QUAND_JOUER_Mer_02-12-2026.py, même
dossier : copie jetable sans .git sous /dev/shm, fiche FICTIVE à signal au hasard à graine — parmi les séances gagnantes depuis le 10-12-2026, talent planté pour
passer les conditions de loi du tri, voir TEXTE_DU_MODULE de cette épreuve —, chaîne officielle sur le fichier maître,
2024 et après), et ajoute HAUSSE_CALME aux valeurs déclinées : trois valeurs (douze versions avec les sœurs).

ÉPREUVES (chacune VERTE ou ROUGE, affichée) :
  P1a k À LA DATE (`JUGE_DES_STRATEGIES.k_a_la_date`, priorité : une barre de preuve trop basse fausse un verdict) —
      dans un petit dépôt git fabriqué, deux lignes du même identifiant, la première sans marque (« toujours »), la
      seconde marquée, que sa chaîne a jouée HAUSSE_CALME : DEUX versions (avant : une, k trop bas).
  P1b la même ligne marquée, chaîne absente : k INCONNU, avec la raison « A-1163 » (avant : compté « toujours »).
  P1c `versions_du_registre` reçoit une ligne marquée sans racine : ValueError (avant : comptée sans réglage).
  P2  `jeton_d_essai` : une fiche d'essai MARQUÉE, identique à C5E10-QA-V1 sauf que sa chaîne l'a jouée HAUSSE_CALME,
      est REFUSÉE (avant : jeton accordé — une autre stratégie passait pour C5E10-QA-V1) ; la même, chaîne
      « toujours », reçoit le jeton (témoin : seul le réglage diffère) ; réglage en conflit → refus motivé A-1163.
  P2b `JUGER_UNE_FICHE.juger_une_fiche` : la fiche que la porte d'entrée (`_avant_le_regard`) rend à la suite du
      jugement porte HAUSSE_CALME (avant : sans) ; chaîne absente → tout INCONNU, raison « quand_jouer », rien n'est
      préenregistré. L'ESPION (10-12-2026) : depuis le lot M1FUS6 (03-12-2026, bloquant B1 (b) du superviseur R-759),
      une fiche MARQUÉE ne se juge que par envoi : `juger_une_fiche` la refuse à `_se_juge_par_envoi`, AVANT
      l'empreinte des réglages où l'espion d'origine attendait (P2b rougissait « reçue avec [] », mesuré le 10-12-2026
      sur 28b2ef5a9). L'espion est posé sur `_se_juge_par_envoi`, qui reçoit `etat["fiche"]` ; celui de
      l'empreinte reste, pour un chemin qui l'atteindrait sans passer par cette porte. CE QUE P2b MESURE, ET RIEN DE
      PLUS : la porte `_avant_le_regard` recopie le réglage de la chaîne sur la fiche. Elle NE mesure PAS l'empreinte
      que `juger_un_envoi` calcule pour l'hypothèse du regard (JUGER_UNE_FICHE, `reglages = sorted(...)`), qu'aucune
      épreuve n'exerce : la mutation `dict(etats[v]["fiche"], quand_jouer=None)` à cet endroit laisse P2b VERTE
      (mesuré le 10-12-2026, « DÉCORATION »). Manque consigné : echanges/A_RELIRE.md, « À CONSIGNER AU BACKLOG ».
  P3  `VERIFIER_LA_CHAINE.main` (la vérification à la main) accepte les versions BAISSE_CALME et HAUSSE_CALME
      (avant : refus d'empreinte) ; P3b le juge, par l'enchaîneur, juge la version HAUSSE_CALME (code 0, ligne
      « QUAND JOUER … HAUSSE_CALME », « OPERATIONS JOUEES »).
  P4  la combinatoire falsifiée (la case de la version HAUSSE_CALME devient HAUSSE_AGITEE) : la porte refuse, et AUCUNE
      ligne « QUAND JOUER (A-1163) » n'est écrite (avant : écrite, avec le réglage falsifié, avant le refus).
  P4b (10-12-2026) la combinatoire INTACTE et la fiche changée au registre (tp 0.04 → 0.05) : le réglage se lit,
      la porte refuse (code 1, « ARRET (A-919) », motif « les réglages de la fiche … ne sont pas ceux que ② a
      joués »), et AUCUNE ligne « QUAND JOUER (A-1163) » n'est écrite avant ce
      refus. Visée de S4 depuis que P4 ne la voit plus (la combinatoire falsifiée ne se lit plus depuis P6u, lot M1).
  P5 une marque de moulinette MAL FORMÉE : `quand_jouer_de_la_chaine` rend None (sous `exiger`, Impossible) et le
      juge s'arrête à SA porte, « ARRET (A-919) … mal formée », code 2 (avant : « ARRET (A-1163) », hors de la porte).
  P6u (lot M1, 03-12-2026, JQ-2 du RELU Cowork de JQUAND) : une combinatoire changée APRÈS son témoin :
      `quand_jouer_de_la_chaine` rend None (sous `exiger`, Impossible « … a changé depuis son témoin ») et la porte
      d'entrée du jugement rend INCONNU, raison « quand_jouer », sans rien préenregistrer (avant : le réglage falsifié
      était lu et entrait dans l'hypothèse du regard). Sabotage S6.
SABOTAGES (« --saboter=<S> ») : chacun défait UNE réparation dans les programmes de la copie ; l'épreuve qu'il vise
DOIT rougir, sinon elle est une décoration et le code est 1. Liste : SABOTAGES, plus bas. « --saboter » seul (A-1356,
décision de Jean-Luc du 09-12-2026 à 22h51) : TOUS les sabotages, l'un après l'autre (`jouer_tous_les_sabotages`),
une ligne « <nom> mord » ou « <nom> NE MORD PAS » chacun ; rouge si un seul ne mord pas, ou si aucun n'est joué. La
table QUAND_JOUER (A-1317) ne change pas. Durée attendue : environ 8 × 582 s. CE MODE NE TOURNE PAS LA NUIT (A-1362,
décision du 09-12-2026 vers 23h20 : la coupure du certificateur, 4 500 s au plus, est sous le besoin de 8 × 583 s) :
les 8 sabotages sont la famille de tranches « QuandJouerSab » de tests/LANCEMENT_DES_EPREUVES.json, une tranche par
sabotage, lancée par « --saboter-rang <k> <n> » : la tranche k joue le k-ième sabotage de SABOTAGES (rang compté depuis
0, dans l'ordre du dictionnaire), exige n = le nombre de sabotages, et écrit « <S> mord » ou « <S> NE MORD PAS ».

① RÔLE — Éprouver les réparations du lot JQUAND2.
② CONTEXTE D'APPEL — À la main : `python3 -B tests/EPREUVES_QUAND_JOUER_PARTOUT_Mer_02-12-2026.py <racine>
  [--saboter=<S> | --saboter | --saboter-rang <k> <n>]` ; GitHub lance « --saboter-rang » (famille QuandJouerSab,
  A-1362) ; le certificateur de la nuit ne lance PAS « --saboter » (la famille le déclare, A-1362).
③ ENTRÉE — `<racine>` : un clone ou worktree, jamais modifié ; `--saboter=<S>` : un nom de SABOTAGES.
④ CONDITIONS D'ENTRÉE — /dev/shm (ou le dossier temporaire) a la place d'une copie du dépôt ; git est installé.
⑤ SORTIE — UNE valeur, le code : 0 toutes vertes (sous --saboter : l'épreuve visée a rougi) · 1 une rouge (sous
  --saboter : l'épreuve visée est restée verte) · 2 l'épreuve n'a pas pu tourner. [rend: 1]
⑥ TRAITEMENT — copie, fabrication (trois valeurs), sabotage éventuel, chaîne ⓪ ① ② ③, puis P3, P3b, P1, P2, P2b,
  P6u, P5, P4b, P4 (P5, P4b et P4 changent la copie, en dernier) ; la copie est effacée à la fin.
⑦ UNITÉ — opérations, versions, secondes.
⑧ POURQUOI — R-731 (épreuve rouge avant, verte après, sabotage) ; R-732 (la fiche d'essai de P2 est la VRAIE dernière
  ligne de C5E10-QA-V1, changée en identifiant, période et marque) ; A-1163, A-1079.
⑨ CE QUI CLOCHE — ① P2b n'emprunte pas tout le chemin réel : la branche, le registre des fiches, la déclaration, les
  seuils et l'empreinte sont REMPLACÉS dans le processus de l'épreuve (aucune déclaration ni regard n'est écrit) ;
  l'épreuve regarde seulement la fiche que la porte `_avant_le_regard` rend (à `_se_juge_par_envoi`, ou à
  l'empreinte des réglages) ; `juger_un_envoi`, qui calcule l'empreinte de l'hypothèse d'une fiche marquée, n'est
  pas joué ici (il exige le commit J1PREP et les séries) et n'est exercé par aucune épreuve sur ce point (P2b en tête). ② P1 lit la chaîne AU JOUR (⑨ ⑥ de
  `quand_jouer_de_la_chaine`). ③ HAUSSE_AGITEE, BAISSE_AGITEE et les mélanges ne sont pas jugés. ④ Aucune stratégie
  n'est jouée avant 2024 ; la période « 2000-01-03 -> 2026-10-29 » de P2 n'est qu'une case de l'empreinte (aucun cours
  lu). ⑤ La mention « Jean-Luc le … » du tableau de réglages est FICTIVE (copie jetable).
⑩ EFFET — Écrit sous le dossier de travail seulement, effacé à la fin.
⑪ TERMINAISON — Chaque programme lancé est borné (580 s). [sort: oui — code]
"""
import csv
import importlib.util
import io
import json
import os
import shutil
import sys
import tempfile
import time

sys.dont_write_bytecode = True
_ICI = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "_jquand1", os.path.join(_ICI, "EPREUVES_DU_JUGE_QUAND_JOUER_Mer_02-12-2026.py"))
E1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E1)       # la fabrication du lot JQUAND, réutilisée (une seule définition)

SID, ESSAI, REG, ENCH = E1.SID, E1.ESSAI, E1.REG, E1.ENCH
VERIF, JUGE = "programmes/VERIFIER_LA_CHAINE.py", "programmes/JUGE_DES_STRATEGIES.py"
HAUSSE, BAISSE = "HAUSSE_CALME", E1.QUAND
MARQUE = "MOULINETTE (A-919)"      # lue au contrat par les programmes ; ici seulement pour fabriquer des fiches

# Chaque sabotage : (fichier de la copie, texte de la réparation, texte qui la défait, épreuves qui DOIVENT rougir).
SABOTAGES = {
    "S1_k_sans_reglage": (JUGE, "                ligne = dict(ligne, quand_jouer=qj)\n",
                          "                pass  # SABOTAGE S1\n", ["P1a"]),
    "S1c_k_sans_racine_admis": (JUGE, "        elif _VC.marque_de(ligne) is not None:\n", "        elif False:\n",
                                ["P1c"]),
    "S2_jeton_sans_reglage": (JUGE, "        propre[\"quand_jouer\"] = qj\n", "        pass  # SABOTAGE S2\n", ["P2"]),
    "S2b_juger_une_fiche_sans_reglage": ("programmes/JUGER_UNE_FICHE.py",
                                         "        fiche = dict(fiche, quand_jouer=_qj)\n",
                                         "        pass  # SABOTAGE S2b\n", ["P2b"]),
    "S3_verification_sans_reglage": (VERIF, "            fiche[\"quand_jouer\"] = qj\n",
                                     "            pass  # SABOTAGE S3\n", ["P3"]),
    "S4_ligne_avant_la_porte": (JUGE, "    if _visee is not None and id(_visee) in _qj_refus:\n",
                                "    [_dire_le_reglage(_g) for _g in ([_visee] if _visee is not None else [])]\n"
                                "    if _visee is not None and id(_visee) in _qj_refus:\n", ["P4b"]),
    "S6_combinatoire_sans_temoin": (VERIF, "            if vu != t[\"1-decliner\"][1]:\n",
                                    "            if False:\n", ["P6u"]),
    "S5_marque_mal_formee_leve": (VERIF, "        return None     # marque mal formée", "        raise  # SABOTAGE S5",
                                  ["P5"]),
}

# Le sous-processus des épreuves unitaires : il importe les programmes DE LA COPIE (sabotés ou non) et rend un JSON
# {épreuve : [vrai/faux, texte]}.
UNITE = r'''
import csv, hashlib, io, json, os, subprocess, sys, time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
depot, version_h, travail = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, os.path.join(depot, "programmes"))
import JUGE_DES_STRATEGIES as JS, CONTRATS_DES_FICHIERS as C, VERIFIER_LA_CHAINE as V
res = {}
def lire(p):
    with open(p, encoding="utf-8-sig", newline="") as fh:
        r = csv.DictReader(fh)
        return r.fieldnames, list(r)
entete, reg = lire(os.path.join(depot, C.REGISTRE_DES_STRATEGIES))
def ecrire_registre(chemin, lignes):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=entete, lineterminator="\n", extrasaction="ignore")
        w.writeheader(); w.writerows(lignes)
def chaine_fabriquee(racine, sid, essai, lignes_comb):
    ch = V.dossier(racine, sid, essai)
    os.makedirs(os.path.join(ch, "e1"), exist_ok=True)
    rel = "e1/COMBINATOIRE_%s_%s.csv" % (sid, essai)
    with open(os.path.join(ch, rel), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["id_version", "quand_jouer"], lineterminator="\n")
        w.writeheader(); w.writerows(lignes_comb)
    sha = hashlib.sha256(open(os.path.join(ch, rel), "rb").read()).hexdigest()
    with open(os.path.join(ch, V.JOURNAL), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(V.CHAMPS); w.writerow(["1-decliner", rel, sha, "2026-12-02 20h00"])
    # LES COURS DE LA CHAÎNE (10-12-2026, A-1375 et cause 7 d'A-1372) : la porte lit les cours que la chaîne a fixés,
    # gardés par leur témoin ; une chaîne sans ce témoin est refusée AVANT tout regard. Fixés ici par LA fonction de
    # l'enchaîneur (R-708), au défaut : les 20 ans (A-1076).
    import ENCHAINER_LA_MOULINETTE as ENCH
    ENCH.ecrire_les_cours(ch, False)
    return ch
def git(d, *a):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_AUTHOR_NAME="epreuve", GIT_AUTHOR_EMAIL="epreuve@exemple.invalid",
               GIT_COMMITTER_NAME="epreuve", GIT_COMMITTER_EMAIL="epreuve@exemple.invalid")
    return subprocess.run(["git", "-C", d] + list(a), capture_output=True, text=True, env=env, timeout=60)

# ---------- P1 : k à la date, dans un petit dépôt git fabriqué ----------
marquee = [l for l in reg if l.get("id") == version_h][-1]
assert (marquee.get(C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE) or "").strip(), "la version HAUSSE n'est pas marquée"
nue = dict(marquee, **{C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: ""})
def k_de(avec_chaine):
    d = os.path.join(travail, "k_%d" % avec_chaine)
    ecrire_registre(os.path.join(d, C.REGISTRE_DES_STRATEGIES), [nue, marquee])
    mod = marquee["module_signal"]
    os.makedirs(os.path.dirname(os.path.join(d, mod)), exist_ok=True)
    open(os.path.join(d, mod), "wb").write(open(os.path.join(depot, mod), "rb").read())
    for a in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "registre"], ["update-ref", "refs/remotes/origin/main", "HEAD"]):
        r = git(d, *a)
        if r.returncode:
            raise RuntimeError("git %s : %s" % (a, r.stderr))
    if avec_chaine:   # la chaîne vit sur le disque de la copie, jamais commitée (comme les chaînes réelles)
        shutil_src = V.dossier(depot, *V.marque_de(marquee))
        import shutil; shutil.copytree(shutil_src, V.dossier(d, *V.marque_de(marquee)))
    date = (datetime.now(ZoneInfo("Europe/Paris")) + timedelta(minutes=5)).strftime("%Y-%m-%dT%H:%M+01:00")
    return JS.k_a_la_date(d, date, "aucun")
k, r = k_de(True)
res["P1a"] = (k.get("versions_comptees") == 2 and not r,
              "k à la date, « toujours » puis HAUSSE_CALME sous le même id : versions %s (attendu 2), raison %r"
              % (k.get("versions_comptees"), r))
k, r = k_de(False)
res["P1b"] = (k.get("valeur") == "INCONNU" and "A-1163" in r,
              "ligne marquée, chaîne absente : k %s, raison %r" % (k.get("valeur"), r[:160]))
try:
    out = JS.versions_du_registre([nue, marquee], JS.lire_module_du_jour(depot))
    res["P1c"] = (False, "ligne marquée sans racine : comptée %r, aucune erreur" % (out,))
except ValueError as e:
    res["P1c"] = ("aucune racine" in str(e), "ligne marquée sans racine : ValueError %s" % str(e)[:120])

# ---------- P2 : jeton d'essai (racine sans .git) ----------
qa = dict(C.fiches_du_registre(os.path.join(depot, C.REGISTRE_DES_STRATEGIES))["C5E10-QA-V1"])   # VRAIE ligne (R-732)
dj = os.path.join(travail, "jeton")
os.makedirs(os.path.join(dj, os.path.dirname(qa["module_signal"])), exist_ok=True)
open(os.path.join(dj, qa["module_signal"]), "wb").write(open(os.path.join(depot, qa["module_signal"]), "rb").read())
def essai(n, qj_chaine, **en_plus):
    sid = "ESSAI-QJ%d" % n
    vid = "%s-E01-0001" % sid
    chaine_fabriquee(dj, sid, "E01", [{"id_version": vid, "quand_jouer": qj_chaine}])
    f = dict(qa, id=vid, periode="2000-01-03 -> 2026-10-29",
             **{C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: "%s %s E01" % (C.MARQUE_DE_MOULINETTE, sid)})
    f.update(en_plus)
    return f
try:
    j_h, m_h = JS.jeton_d_essai(dj, essai(1, "HAUSSE_CALME"), 1)
    j_t, m_t = JS.jeton_d_essai(dj, essai(2, "toujours"), 1)
    j_c, m_c = JS.jeton_d_essai(dj, essai(3, "HAUSSE_CALME", quand_jouer="BAISSE_CALME"), 1)
    res["P2"] = (j_h is None and "identique à aucune" in (m_h or "") and j_t is not None
                 and j_c is None and "A-1163" in (m_c or ""),
                 "chaîne HAUSSE_CALME → %s · chaîne « toujours » → %s · conflit → %s"
                 % ("refusé" if j_h is None else "JETON ACCORDÉ", "jeton" if j_t is not None else "refusé : %s" % m_t,
                    "refusé : %s" % (m_c or "")[:90] if j_c is None else "JETON ACCORDÉ"))
except Exception as e:
    res["P2"] = (False, "panne : %s: %s" % (type(e).__name__, str(e)[:200]))

# ---------- P2b : la porte d'entrée du jugement (chemin REMPLACÉ en partie, ⑨ ① du fichier) ----------
import JUGER_UNE_FICHE as JU, MODULE_JUGEMENT as MJ, DECLARER_UNE_STRATEGIE as D, TENIR_LE_REGISTRE_DES_ESSAIS as TR
os.makedirs(os.path.join(dj, "gouvernance"), exist_ok=True)
open(os.path.join(dj, JU.REGISTRE_DES_REGLES), "wb").write(open(os.path.join(depot, JU.REGISTRE_DES_REGLES), "rb").read())
class Arret(Exception):
    pass
vu = []
def espion(fiche, lire_module):
    vu.append(fiche.get("quand_jouer"))
    raise Arret()
pre = []
JU._head_est_la_branche = lambda racine: (True, "")
MJ.table_des_seuils_en_attente = lambda racine: {}
D.lire_la_declaration = lambda racine, fid, maintenant: {
    "etat": C.ETATS_DE_LA_LECTURE_DE_LA_DECLARATION[0], "raisons": [], "champs_en_defaut": [],
    "declaration": {"cas": "1", "annees_d_examen": "2024-01-02..2024-12-31", "epoques": "", "bareme": "REEL"}}
JS.empreinte_des_reglages = espion
# l'espion à la porte de l'envoi (10-12-2026, voir P2b en tête) : une fiche marquée s'y arrête depuis le lot M1FUS6 ;
# il reçoit la fiche que `_avant_le_regard` a posée dans l'état (l'empreinte de `juger_un_envoi` n'est pas mesurée)
JU._se_juge_par_envoi = lambda racine, fiche_id, fiche: espion(fiche, None)
# L'ESPION AUX COURS DE LA PORTE (10-12-2026, A-1375) : depuis la cause 7 (A-1372), `_avant_le_regard` prépare le jeu
# (`_preparer_le_jeu`) AVANT `_se_juge_par_envoi`, et lit les cours de la chaîne (`_cours_de_la_porte`) avec la fiche
# déjà munie de son réglage « quand jouer ». L'espion appelle la VRAIE lecture (la chaîne porte son témoin des cours,
# `chaine_fabriquee`), garde ce qu'elle rend, puis arrête : P2b vérifie la fiche ET que les cours lus sont ceux que la
# chaîne a fixés (les 20 ans) — ce dépôt n'a ni cours ni calendrier, la suite du jeu n'est pas éprouvée ici.
_vrais_cours = JU._cours_de_la_porte
cours_vus = []
def espion_cours(racine, fiche):
    cours_vus.append(_vrais_cours(racine, fiche))
    espion(fiche, None)
JU._cours_de_la_porte = espion_cours
TR.preenregistrer = lambda *a, **k: pre.append(a) or "regard"
# la garde 5b (lot M1FUS3, 03-12-2026) confronte la déclaration d'une version à celle de sa mère : elle fait partie de
# la lecture de la déclaration, REMPLACÉE ci-dessus ; ce dépôt n'a pas de fichier des déclarations
JU._declaration_de_version_refusee = lambda racine, fiche, decl: ([], "")
# le garde-fou de la grille (lot M1FUS8, 03-12-2026, A-1067) refuse tout verdict tant que la grille réelle a des lignes
# décidées non branchées ; ce dépôt n'a pas de grille : il est REMPLACÉ comme les autres portes, l'épreuve visant
# « quand jouer » (le garde-fou réel est éprouvé par la répétition générale, étape E5G)
JU._refus_de_la_grille = lambda racine: []
def juger(f):
    C.lire_les_fiches = lambda racine: {f["id"]: f}
    C.cases_ecrites_au_registre = lambda racine, i, colonne: []     # aucun registre dans ce dossier jeté : pas d'histoire (A-1647)
    try:
        return JU.juger_une_fiche(dj, f["id"], "1")
    except Arret:
        return None
vu.clear(); pre.clear(); cours_vus.clear()
r1 = juger(essai(4, "HAUSSE_CALME"))
vu1, cours1 = list(vu), list(cours_vus)
vu.clear(); pre.clear()
f5 = essai(5, "HAUSSE_CALME")
import shutil; shutil.rmtree(V.dossier(dj, "ESSAI-QJ5", "E01"))
r2 = juger(f5)
r2_raison = ((r2 or {}).get("lu") or {}).get("raisons", {}).get("quand_jouer", "")
import ENCHAINER_LA_MOULINETTE as ENCH
res["P2b"] = (vu1 == ["HAUSSE_CALME"] and cours1 == [(ENCH.COURS_DES_VINGT_ANS, "")] and r2 is not None
              and "A-1163" in r2_raison and not vu and not pre,
              "fiche rendue par la porte _avant_le_regard avec %r (attendu ['HAUSSE_CALME']), cours lus %r · "
              "chaîne absente → %s, préenregistré %d"
              % (vu1, [c[0] or c[1][:60] for c in cours1],
                 ("INCONNU, raison %r" % r2_raison[:80]) if r2 is not None else "joué jusqu'à l'empreinte", len(pre)))

# ---------- P6u : JQ-2 — une combinatoire changée après son témoin (lot M1, 03-12-2026) ----------
f6 = essai(6, "HAUSSE_CALME")
c6 = os.path.join(V.dossier(dj, "ESSAI-QJ6", "E01"), "e1", "COMBINATOIRE_ESSAI-QJ6_E01.csv")
open(c6, "w", encoding="utf-8").write(open(c6, encoding="utf-8").read().replace("HAUSSE_CALME", "HAUSSE_AGITEE"))
try:
    libre = V.quand_jouer_de_la_chaine(dj, f6)
    try:
        V.quand_jouer_de_la_chaine(dj, f6, exiger=True)
        ex6 = "rien levé"
    except V.Impossible as e:
        ex6 = "Impossible : %s" % e
    vu.clear(); pre.clear()
    r6 = juger(f6)
    r6_raison = ((r6 or {}).get("lu") or {}).get("raisons", {}).get("quand_jouer", "")
    res["P6u"] = (libre is None and ex6.startswith("Impossible") and "témoin" in ex6 and r6 is not None
                  and "témoin" in r6_raison and not vu and not pre,
                  "combinatoire changée → %r ; sous exiger → %s ; porte → %s, préenregistré %d"
                  % (libre, ex6[:90], ("INCONNU, %r" % r6_raison[:70]) if r6 is not None else "joué", len(pre)))
except Exception as e:
    res["P6u"] = (False, "panne : %s: %s" % (type(e).__name__, str(e)[:160]))

# ---------- P5 (unitaire) : marque mal formée ----------
mal = dict(marquee, **{C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: "%s %s %s X" % (C.MARQUE_DE_MOULINETTE, "FICT-JQUAND", "E01")})
try:
    rendu = V.quand_jouer_de_la_chaine(depot, mal)
    try:
        V.quand_jouer_de_la_chaine(depot, mal, exiger=True)
        ex = "rien levé"
    except V.Impossible as e:
        ex = "Impossible : %s" % str(e)[:80]
    res["P5u"] = (rendu is None and ex.startswith("Impossible") and "mal formée" in ex,
                  "marque mal formée → %r ; sous exiger → %s" % (rendu, ex))
except V.Impossible as e:
    res["P5u"] = (False, "marque mal formée → lève avant la porte : %s" % str(e)[:120])
print(json.dumps(res, ensure_ascii=False))
'''


def lignes_qj(depot):
    """Rend {id_version : quand_jouer} de la combinatoire de la chaîne et la liste des versions retenues par le tri.

    ① RÔLE — Trouver les versions BAISSE_CALME et HAUSSE_CALME. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie.
    ④ CONDITIONS D'ENTRÉE — la chaîne a tourné jusqu'au tri. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — lire
    les deux fichiers par `E1.lire_csv`. ⑦ UNITÉ — — ⑧ POURQUOI — une version se désigne par la chaîne, pas par son nom.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    ch = os.path.join(depot, "CHAINE_%s_%s" % (SID, ESSAI))
    _e, comb = E1.lire_csv(os.path.join(ch, "e1", "COMBINATOIRE_%s_%s.csv" % (SID, ESSAI)))
    _e, tri = E1.lire_csv(os.path.join(ch, "e3", "TRI_%s_%s.csv" % (SID, ESSAI)))
    return {l["id_version"]: l.get("quand_jouer") for l in comb}, [l["id_version"] for l in tri]


def trois_valeurs(depot):
    """Ajoute HAUSSE_CALME aux valeurs déclinées du tableau de réglages FICTIF de la copie.

    ① RÔLE — Couvrir une autre valeur que BAISSE_CALME. ② CONTEXTE D'APPEL — `main`, après `E1.fabriquer`.
    ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — le tableau porte la ligne quand_jouer « toujours;BAISSE_CALME ».
    ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — remplacer la case, une fois. ⑦ UNITÉ — — ⑧ POURQUOI — consigne du
    Chat (lot JQUAND2). ⑨ CE QUI CLOCHE — — ⑩ EFFET — écrit dans la copie. ⑪ TERMINAISON — lève AssertionError si la
    case n'y est pas une fois. [sort: non]
    """
    p = os.path.join(depot, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI))
    s = open(p, encoding="utf-8").read()
    avant = "toujours;%s" % BAISSE
    assert s.count(avant) == 1, s.count(avant)
    open(p, "w", encoding="utf-8").write(s.replace(avant, "%s;%s" % (avant, HAUSSE)))


def remplacer(chemin, avant, apres):
    """Remplace `avant` par `apres` dans un fichier ; rend le texte d'origine.

    ① RÔLE — Saboter ou falsifier, une fois. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — chemin, deux textes.
    ④ CONDITIONS D'ENTRÉE — `avant` y est exactement une fois. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — lire,
    compter, remplacer. ⑦ UNITÉ — — ⑧ POURQUOI — un sabotage dont le texte manque n'a rien saboté. ⑨ CE QUI CLOCHE —
    — ⑩ EFFET — écrit. ⑪ TERMINAISON — lève AssertionError si `avant` n'y est pas une fois. [sort: non]
    """
    s = open(chemin, encoding="utf-8").read()
    assert s.count(avant) == 1, "%s : texte présent %d fois : %r" % (chemin, s.count(avant), avant[:60])
    open(chemin, "w", encoding="utf-8").write(s.replace(avant, apres))
    return s


def jouer_tous_les_sabotages(racine, noms, lancer_un=None):
    """Joue chaque sabotage de `noms` dans un processus neuf (« --saboter=<S> ») et dit s'il mord.

    ① RÔLE — Le mode « --saboter » (A-1356). ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la racine, les noms des
    sabotages, `lancer_un` (None : ce fichier lancé par subprocess ; une fonction (nom) → (code, sortie) pour une
    épreuve). ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : 0 si chacun mord et qu'il y en a au moins un, 1
    sinon. [rend: 1] ⑥ TRAITEMENT — un lancement par sabotage, l'un après l'autre ; code 0 = mord (la forme
    « --saboter=<S> » rend 0 quand ses épreuves visées rougissent) ; une ligne par sabotage. ⑦ UNITÉ — secondes
    (borne de 1 800 s par sabotage). ⑧ POURQUOI — A-1356 : le lancement « --saboter » de la nuit ne jouait rien (code
    2, USAGE). ⑨ CE QUI CLOCHE — un sabotage coupé à la borne compte NE MORD PAS. ⑩ EFFET — lance des processus.
    ⑪ TERMINAISON — bornée. [sort: non]
    """
    import subprocess
    if lancer_un is None:
        def lancer_un(nom):
            try:
                r = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), racine, "--saboter=" + nom],
                                   capture_output=True, text=True, timeout=1800)
                return r.returncode, r.stdout + r.stderr
            except subprocess.TimeoutExpired:
                return 124, "coupé à 1 800 s"
    mordent = 0
    for nom in noms:
        code, sortie = lancer_un(nom)
        derniere = (sortie.strip().splitlines() or [""])[-1][:200]
        print("%s %s : code %d · %s" % (nom, "mord" if code == 0 else "NE MORD PAS", code, derniere), flush=True)
        mordent += code == 0
    print("SABOTAGES : %d joué(s), %d mordent" % (len(noms), mordent))
    return 0 if noms and mordent == len(noms) else 1


def main(argv):
    """Rend le code de sortie.

    ① RÔLE — Enchaîner copie, fabrication, chaîne, épreuves P1-P5, sabotage. ② CONTEXTE D'APPEL — ligne de commande.
    ③ ENTRÉE — `argv`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — voir l'en-tête.
    ⑦ UNITÉ — — ⑧ POURQUOI — lot JQUAND2. ⑨ CE QUI CLOCHE — voir l'en-tête. ⑩ EFFET — écrit sous le dossier de
    travail, effacé. ⑪ TERMINAISON — rend la main. [sort: oui — code]
    """
    args = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(args) == 1 and opts == ["--saboter"]:
        return jouer_tous_les_sabotages(os.path.abspath(args[0]), list(SABOTAGES))
    if opts == ["--saboter-rang"] and len(args) == 3:   # la tranche k sur n de la famille QuandJouerSab (A-1362)
        if not (args[1].isdigit() and args[2].isdigit() and int(args[2]) == len(SABOTAGES)
                and int(args[1]) < len(SABOTAGES)):
            print("USAGE : --saboter-rang <k> <n>, n = %d (le nombre de sabotages), 0 <= k < n ; reçu %s %s"
                  % (len(SABOTAGES), args[1], args[2]))
            return 2
        nom = list(SABOTAGES)[int(args[1])]
        code = main([argv[0], args[0], "--saboter=" + nom])
        print("%s %s : code %d" % (nom, "mord" if code == 0 else "NE MORD PAS", code))
        return code
    sab = [a.split("=", 1)[1] for a in opts if a.startswith("--saboter=")]
    if len(args) != 1 or len(opts) != len(sab) or len(sab) > 1 or (sab and sab[0] not in SABOTAGES):
        print("USAGE : %s <racine> [--saboter=<%s>]" % (argv[0], "|".join(SABOTAGES)))
        return 2
    racine = os.path.abspath(args[0])
    base = "/dev/shm" if os.path.isdir("/dev/shm") else None
    travail = tempfile.mkdtemp(prefix="jquand2_", dir=base)
    t0 = time.time()
    try:
        depot = E1.copier(racine, travail)
        E1.fabriquer(depot)
        trois_valeurs(depot)
        if sab:
            f, avant, apres, _vis = SABOTAGES[sab[0]]
            remplacer(os.path.join(depot, f), avant, apres)
        res = {}
        code, texte, _v = E1.chaine(depot)
        if code:
            print(texte)
            print("ARRÊT : la chaîne n'a pas tenu, rien n'est éprouvé.")
            return 2
        qj, retenues = lignes_qj(depot)
        v_b = [v for v in retenues if qj.get(v) == BAISSE]
        v_h = [v for v in retenues if qj.get(v) == HAUSSE]
        if not v_b or not v_h:
            print("ARRÊT : versions retenues %s, combinatoire %s" % (retenues, qj))
            return 2
        v_b, v_h = v_b[0], v_h[0]
        # P3 : la fiche d'une version entre au registre par l'enchaîneur, à l'étape juger ; la vérification à la main
        # la lit ensuite, comme le ferait une main
        out3 = {}
        cj_b, sortie_b = E1.lancer(depot, ENCH, depot, SID, ESSAI, "juger", v_b)
        cj_h, sortie_h = E1.lancer(depot, ENCH, depot, SID, ESSAI, "juger", v_h)
        for v in (v_b, v_h):
            out3[v] = E1.lancer(depot, VERIF, depot, v)
        res["P3"] = (all(c == 0 and "complète" in o for c, o in out3.values()),
                     " · ".join("%s (%s) → code %d : %s" % (v, qj[v], c, o.strip().splitlines()[-1][:150])
                                for v, (c, o) in out3.items()))
        f_juge = os.path.join(depot, "CHAINE_%s_%s" % (SID, ESSAI), "e4", "juge_%s.txt" % v_h)
        tj = open(f_juge, encoding="utf-8").read() if os.path.exists(f_juge) else ""
        res["P3b"] = (cj_h == 0 and ("QUAND JOUER (A-1163) : %s joue « %s »" % (v_h, HAUSSE)) in tj
                      and E1.operations_annoncees(tj) is not None,
                      "juger %s → code %d, ligne du réglage %s, opérations annoncées %s (BAISSE_CALME : juger → %d)"
                      % (v_h, cj_h, "présente" if HAUSSE in tj else "ABSENTE", E1.operations_annoncees(tj), cj_b))
        # P1, P2, P2b, P5u : dans un python neuf, sur les programmes de la copie
        with open(os.path.join(depot, "_partout.py"), "w", encoding="utf-8") as fh:
            fh.write(UNITE)
        cu, ou = E1.lancer(depot, "_partout.py", depot, v_h, travail)
        unitaire_en_panne = False
        try:
            for k, v in json.loads(ou.strip().splitlines()[-1]).items():
                res[k] = tuple(v)
        except Exception:      # noqa: BLE001 — l'épreuve unitaire n'a pas pu tourner : dit, et rouge
            print(ou[-3000:])
            unitaire_en_panne = True
            for k in ("P1a", "P1b", "P1c", "P2", "P2b", "P5u", "P6u"):
                res.setdefault(k, (False, "épreuve unitaire en panne (code %d)" % cu))
        # P5 : marque mal formée sur la version HAUSSE_CALME, ajoutée au registre de la copie (dernière ligne fait foi)
        reg = os.path.join(depot, REG)
        avant_reg = open(reg, encoding="utf-8").read()
        entete, lignes = E1.lire_csv(reg)
        mal = dict([l for l in lignes if l.get("id") == v_h][-1], origine="%s %s %s X" % (MARQUE, SID, ESSAI))
        tampon = io.StringIO()
        csv.DictWriter(tampon, fieldnames=entete, lineterminator="\n").writerow(mal)
        open(reg, "a", encoding="utf-8").write(("" if avant_reg.endswith("\n") else "\n") + tampon.getvalue())
        c5, o5 = E1.lancer(depot, JUGE, depot, v_h)
        open(reg, "w", encoding="utf-8").write(avant_reg)
        l5 = [l.strip() for l in o5.splitlines() if l.startswith("ARRET")]
        res["P5"] = (c5 == 2 and any(l.startswith("ARRET (A-919)") and "mal formée" in l for l in l5)
                     and not any("A-1163" in l for l in l5),
                     "juge sur la marque mal formée → code %d · %s" % (c5, (l5 or ["aucun ARRET"])[0][:200]))
        # P4b (10-12-2026) : la COMBINATOIRE INTACTE, la fiche changée au registre (tp de v_h 0.04 → 0.05, dernière
        # ligne) : le réglage se lit (témoin intact), la porte de la chaîne refuse (réglages qui ne sont pas ceux joués),
        # et la ligne « QUAND JOUER » ne doit pas être écrite avant ce refus. Raison : depuis le lot M1 (P6u, 03-12-2026)
        # une combinatoire falsifiée ne se LIT plus (témoin) : P4 ne voit plus S4, qui écrit la ligne avant la porte
        # (mesuré le 10-12-2026 : S4 « DÉCORATION », P4 verte). P4 reste : elle éprouve le témoin, P4b la place de la ligne.
        fausse = dict([l for l in lignes if l.get("id") == v_h][-1])
        assert fausse.get("tp") == "0.04", fausse.get("tp")     # la forme écrite au registre par l'enchaîneur
        fausse["tp"] = "0.05"
        tampon = io.StringIO()
        csv.DictWriter(tampon, fieldnames=entete, lineterminator="\n").writerow(fausse)
        open(reg, "a", encoding="utf-8").write(("" if avant_reg.endswith("\n") else "\n") + tampon.getvalue())
        c4b, o4b = E1.lancer(depot, JUGE, depot, v_h)
        open(reg, "w", encoding="utf-8").write(avant_reg)
        l4b = [l.strip() for l in o4b.splitlines() if "QUAND JOUER (A-1163)" in l]
        a4b = [l.strip() for l in o4b.splitlines() if l.startswith("ARRET (A-919)")]
        # LE MOTIF, pas seulement le code et le préfixe (relecteur neuf du 10-12-2026) : la porte doit refuser pour
        # les RÉGLAGES (empreinte), la cause posée ici ; un refus pour une autre raison ne prouverait pas la place de la ligne
        m4b = [l.strip() for l in o4b.splitlines()
               if "les réglages de la fiche '%s' ne sont pas ceux que ② a joués" % v_h in l]
        res["P4b"] = (c4b == 1 and bool(a4b) and bool(m4b) and not l4b,
                      "fiche changée au registre, combinatoire intacte → code %d, motif %s, lignes « QUAND JOUER » : %s"
                      % (c4b, (m4b or ["ABSENT (attendu : réglages qui ne sont pas ceux joués)"])[0][:110],
                         l4b or "aucune"))
        # P4 : la combinatoire falsifiée (HAUSSE_CALME → HAUSSE_AGITEE pour la version v_h)
        comb = os.path.join(depot, "CHAINE_%s_%s" % (SID, ESSAI), "e1", "COMBINATOIRE_%s_%s.csv" % (SID, ESSAI))
        entete_c, lc = E1.lire_csv(comb)
        for l in lc:
            if l["id_version"] == v_h:
                l["quand_jouer"] = "HAUSSE_AGITEE"
        with open(comb, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=entete_c, lineterminator="\n")
            w.writeheader()
            w.writerows(lc)
        c4, o4 = E1.lancer(depot, JUGE, depot, v_h)
        l4 = [l.strip() for l in o4.splitlines() if "QUAND JOUER (A-1163)" in l]
        res["P4"] = (c4 == 1 and "a changé depuis son témoin" in o4 and not l4,
                     "combinatoire falsifiée → code %d, refus %s, lignes « QUAND JOUER » : %s"
                     % (c4, "dit" if "a changé depuis son témoin" in o4 else "ABSENT", l4 or "aucune"))
        for k in sorted(res):
            print("%s %s — %s" % ("VERTE" if res[k][0] else "ROUGE", k, res[k][1]))
        print("DURÉE : %.0f s" % (time.time() - t0))
        if sab:
            vis = SABOTAGES[sab[0]][3]
            rougies = [k for k in vis if not res[k][0]]
            # relecteur neuf du 09-12-2026 : une épreuve unitaire EN PANNE met P1a…P6u en rouge ; ce rouge ne prouve
            # pas que le sabotage est vu (S1, S1c, S2, S2b, S6 passaient pour « VU » sur une panne)
            vu = rougies == vis and not unitaire_en_panne
            print("SABOTAGE %s : visées %s, rougies %s — %s" % (sab[0], vis, rougies, "le sabotage est VU" if vu
                  else "NE MORD PAS : l'épreuve unitaire est en panne" if unitaire_en_panne
                  else "DÉCORATION : le sabotage n'est pas vu"))
            return 0 if vu else 1
        return 0 if all(v[0] for v in res.values()) else 1
    except Exception as e:      # noqa: BLE001 — R-734 : une épreuve qui n'a pas pu tourner le dit
        print("ÉPREUVE IMPOSSIBLE : %s: %s" % (type(e).__name__, e))
        return 2
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
