#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_PUBLIC_ET_DE_MAIN — Sam 05-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Dans la nuit du 04 au 05-12-2026 (A-1316), main a été modifié sans republier le dépôt public : le
circuit du soir a refusé de tourner toute la nuit. Le radar (programmes/audit_ecosysteme.py) porte désormais un
maillon 20 « PUBLIC DIFFÉRENT DE MAIN » qui lance programmes/REPUBLIER.py --verifier sur le clone public que le
circuit lui annonce par GARDE_CODE. Ces épreuves prouvent que le maillon rougit quand il le doit, qu'il ne passe
jamais au vert sans vérification, et qu'elles-mêmes rougissent quand on retire ou affaiblit le maillon.

① RÔLE — Lancer le radar ENTIER sur le dépôt donné, avec un clone public FABRIQUÉ localement (aucun réseau), et lire
  la ligne « [20-Public] » de son rapport.
② CONTEXTE D'APPEL — À la main, avant toute livraison qui touche le maillon 20 du radar ou programmes/REPUBLIER.py :
  python3 -B tests/EPREUVES_DU_PUBLIC_ET_DE_MAIN_Sam_05-12-2026.py <racine du dépôt privé> [--saboter]
③ ENTRÉE — La ligne de commande : la racine d'un dépôt privé (clone ou worktree, sur une branche nommée, OU détachée
  et propre : voir RACINE DÉTACHÉE) ; « --saboter » joue les sabotages au lieu des épreuves (les deux ensemble
  dépassent deux minutes, A-1268) ; « --seulement=S1,D2,… » restreint les sabotages joués.
  RACINE DÉTACHÉE (A-1356, décision de Jean-Luc du 09-12-2026 à 22h51, « Ok » à la petite réparation) : la nuit,
  la certification clone un commit précis, donc HEAD détaché, et l'épreuve s'arrêtait sur « la racine n'est pas sur
  une branche nommée » (certificat du 09-12-2026 à 09h55, deux lancements). Sur une racine détachée, l'épreuve exige
  une racine PROPRE (`git status --porcelain --untracked-files=no` vide), en fait un clone local au commit de HEAD
  sur la branche BRANCHE_DE_L_EPREUVE (« version-de-l-epreuve », jamais « main » : le nom dit que c'est une copie de
  l'épreuve), vérifie que le commit du clone est celui de la racine, et y fait tourner le fabricant ET le radar
  (`racine_nommee`). Sinon : IMPOSSIBLE, code 2, avec sa raison, pour cette seule épreuve. L'épreuve n'exige que
  l'ÉGALITÉ des noms de branche entre la racine et ses publics fabriqués : le nom lui-même est indifférent.
④ CONDITIONS D'ENTRÉE — La racine porte programmes/audit_ecosysteme.py, programmes/REPUBLIER.py,
  programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py et le fichier d'épreuve réel du cas A-1316
  (tests/EPREUVES_DE_LA_BOUCLE_DE_CHECK_Ven_16-10-2026.py) ; git est installé.
⑤ SORTIE — UNE valeur : le code de sortie. Sans --saboter : 0 si E1 à E4 sont vertes, 1 sinon. Avec --saboter : 0 si
  CHAQUE sabotage fait rougir l'épreuve qu'il vise, 1 si l'un d'eux la laisse verte, 2 si l'ancre d'un sabotage est
  introuvable (le sabotage ne prouverait plus rien).
⑥ TRAITEMENT — ① fabriquer un clone public « égal » : dépôt git vide sur la branche de la racine, rempli par
  FABRIQUER_LE_CIRCUIT_PUBLIC.py, commité · ② en dériver, par clone local, les variantes : « différent » (le fichier
  d'épreuve réel du cas A-1316 modifié au public) et « autre branche » (même contenu, branche renommée : le fabricant
  refuse, REPUBLIER rend 2) · ③ épreuves :
  E1 public différent → une ligne « ❌ [20-Public] PUBLIC DIFFÉRENT DE MAIN » qui nomme le fichier ;
  E2 public égal → « ✅ [20-Public] » ;
  E3 aucun GARDE_CODE → « ⚠️ [20-Public] PUBLIC NON VÉRIFIABLE », aucun ✅ du maillon ;
  E4 clone public sur une autre branche → « ⚠️ [20-Public] PUBLIC NON VÉRIFIABLE », ni ✅ ni ❌ ;
  ④ sabotages, chacun sur une COPIE du radar sous un dossier temporaire, posée à côté de liens vers les autres
  programmes (le vrai fichier n'est jamais touché) ; d'abord un TÉMOIN, la copie non sabotée, qui doit être verte
  sur E1 et E4 (sinon code 2) :
  S1 l'appel du maillon retiré → E1 doit rougir ; S2 le code 1 compté comme égal → E1 doit rougir ; S3 un code
  inattendu compté comme égal (vert par défaut) → E4 doit rougir.
  ⑤ sabotages de la RACINE DÉTACHÉE (A-1356), chacun sur une copie de CE fichier jouée dans un processus neuf, sur un
  clone détaché et propre de la racine (DERIVATIONS) : D1 dérivation retirée → IMPOSSIBLE (code 2) ; D2 clone sans
  « -b » → le fabricant refuse : code 2 ET « aucune branche » (E2 n'est jamais verte) ; D3 dérivation à HEAD~1 → IMPOSSIBLE (code 2) ; D4 (cas, pas un
  sabotage du code) un fichier suivi modifié dans la racine détachée → IMPOSSIBLE (code 2) ; D2z (contre-sabotage)
  la même ancre que D2 remplacée par une division par zéro → le contrôle de D2 ne doit PAS y voir une morsure ;
  D5 S1 à S3 joués sur la
  racine détachée → chacun mord encore (code 0). Le témoin D0 : la copie non sabotée sur la racine détachée → 0.
⑦ UNITÉ — —
⑧ POURQUOI — R-731 (tout code passe la boucle : épreuves avec sabotages) ; R-732 (un cas vient d'une vraie ligne :
  le fichier d'épreuve réellement en retard au public le 05-12-2026, nommé par REPUBLIER --verifier dans A-1316).
  Un jeu d'épreuves se sabote contre sa propre correction : une épreuve qui reste verte quand on retire ce qu'elle
  teste est une décoration.
⑨ CE QUI CLOCHE — ① Le cas exact d'A-1316 côté programmes/ (BOUCLE_DE_CHECK.py) n'atteint jamais le radar dans le
  circuit (le pas « Poser les programmes publics » arrête le passage avant) ; E1 éprouve donc le fichier tests/, qui
  est l'écart que le radar peut réellement voir. ② Le clone public est fabriqué depuis l'ARBRE DE TRAVAIL de la
  racine, pas depuis un commit : des modifications non commitées entrent au public fabriqué (c'est le comportement
  du fabricant). ③ L'épreuve n'est pas inscrite à tests/LANCEMENT_DES_EPREUVES.json : elle ne tourne pas sur GitHub.
⑩ EFFET — Écrit puis efface des dossiers temporaires (clones publics, copies du radar). Le radar, lancé avec une
  sortie en tuyau, n'écrit aucun rapport au dépôt (`_sortie_mene_au_rituel` rend faux). Ne touche pas au réseau.
⑪ TERMINAISON — Sort du programme par sys.exit. Chaque commande lancée est bornée (git 60 s, fabricant 300 s, radar
  300 s) : aucun appel ne peut ne pas revenir.
"""
import ast
import os
import shutil
import subprocess
import sys
import tempfile

RADAR = "programmes/audit_ecosysteme.py"
FABRICANT = "programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py"
CAS_REEL = "tests/EPREUVES_DE_LA_BOUCLE_DE_CHECK_Ven_16-10-2026.py"   # nommé par REPUBLIER --verifier, A-1316
APPEL = '_maillon_du_public_et_de_main(PROJ, os.environ.get("GARDE_CODE", ""))\n'
SABOTAGES = {
    "S1": ("E1", APPEL, "pass\n"),
    "S2": ("E1", "    if r.returncode == 0:\n", "    if r.returncode in (0, 1):\n"),
    "S3": ("E4", "    if r.returncode == 0:\n", "    if r.returncode != 1:\n"),
}
IDENTITE = ["-c", "user.name=epreuve", "-c", "user.email=epreuve@local"]
BRANCHE_DE_L_EPREUVE = "version-de-l-epreuve"     # A-1356 : jamais « main », le nom dit ce qu'est ce clone
ANCRE_DE_LA_DERIVATION = "            racine, branche = racine_nommee(racine, base)\n"
ANCRE_DU_CLONE = '["git", "-C", clone, "checkout", "-q", "-b", BRANCHE_DE_L_EPREUVE, sha]):\n'
# Les sabotages de la racine détachée : (nom, remplacements dans ce fichier, état de la racine, code attendu de
# l'épreuve sabotée, ce qu'elle doit dire). « attendu » None : tout code NON NUL mord.
DERIVATIONS = [
    ("D0_temoin", [], "detachee", 0, ""),
    ("D1_derivation_retiree", [(ANCRE_DE_LA_DERIVATION,
                                "            branche = lancer([\"git\", \"-C\", racine, \"rev-parse\", \"--abbrev-ref\", "
                                "\"HEAD\"]).stdout.strip()\n            if branche == \"HEAD\":\n"
                                "                raise Impossible(\"la racine n'est pas sur une branche nommée\")\n")],
     "detachee", 2, "IMPOSSIBLE"),
    # D2 : le fabricant refuse un public d'une branche quand le privé n'en a pas (mesuré le 09-12-2026) ; exigés :
    # code 2 ET « aucune branche » (relecteur neuf du 09-12-2026 : « tout code non nul » comptait n'importe quel
    # plantage). D2z, le CONTRE-SABOTAGE : la même ancre remplacée par une division par zéro — un plantage — ne doit
    # PAS compter comme une morsure de D2.
    ("D2_clone_sans_b", [(ANCRE_DU_CLONE, '["git", "-C", clone, "checkout", "-q", sha]):\n')], "detachee", 2,
     "aucune branche"),
    ("D2z_division_par_zero", [(ANCRE_DU_CLONE, '["git", "-C", clone, "checkout", "-q", sha][1 // 0]):\n')],
     "detachee", 2, "aucune branche"),
    ("D3_derivation_a_HEAD_1", [(ANCRE_DU_CLONE,
                                 '["git", "-C", clone, "checkout", "-q", "-b", BRANCHE_DE_L_EPREUVE, sha + "~1"]):\n')],
     "detachee", 2, "IMPOSSIBLE"),
    ("D4_fichier_suivi_modifie", [], "detachee_sale", 2, "IMPOSSIBLE"),
    # 28-12-2026 : la racine de la nuit, privée des .py non publiés, est jouée (D6, un témoin qui doit être VERT) ; un .py
    # PUBLIÉ supprimé est toujours refusé (D7), et D8 — toute suppression admise — ferait passer D7 : il doit le montrer
    ("D6_code_prive_retire", [], "detachee_sans_prive", 0, ""),
    ("D7_code_publie_supprime", [], "detachee_sans_public", 2, "IMPOSSIBLE"),
    ("D8z_toute_suppression_admise", [("    return os.path.dirname(ligne[3:]) not in dossiers\n", "    return True\n")],
     "detachee_sans_public", 2, "IMPOSSIBLE"),
    # 30-12-2026 (A-1690) : origin/main effacé du clone au lieu d'y être posé → le fabricant s'arrête, et l'épreuve le dit
    ("D9_sans_origin_main", [('"update-ref", "refs/remotes/origin/main", sha],\n',
                              '"update-ref", "-d", "refs/remotes/origin/main"],\n')],
     "detachee", 2, "origin/main illisible"),
    ("D5_S1_a_S3_sur_racine_detachee", [], "detachee", 0, "MORD"),
]


class Impossible(Exception):
    """L'épreuve ne peut pas tourner (R-734) : code 2, avec sa raison, pour cette seule épreuve (A-1356)."""


def lancer(commande, dossier=None, borne=60, env=None):
    """Lance une commande, sortie capturée, bornée ; rend le CompletedProcess.

    ① RÔLE — Le seul lanceur de ces épreuves.
    ② CONTEXTE D'APPEL — Toutes les fonctions.
    ③ ENTRÉE — `commande` (liste) · `dossier` · `borne` (s) · `env`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le CompletedProcess.
      [rend: 1]
    ⑥ TRAITEMENT — subprocess.run.
    ⑦ UNITÉ — `borne` en secondes.
    ⑧ POURQUOI — Aucun appel sans borne.
    ⑨ CE QUI CLOCHE — Un dépassement lève TimeoutExpired, qui arrête les épreuves (code non nul).
    ⑩ EFFET — Celui de la commande.
    ⑪ TERMINAISON — Rend la main après `borne` secondes au plus.
      [sort: non]
    """
    return subprocess.run(commande, cwd=dossier, capture_output=True, text=True, timeout=borne, env=env)


def depot_de_la_copie(racine, base):
    """Rend la racine telle quelle si elle porte .git ; sinon un dépôt jetable de DEUX commits fait de ses fichiers.

    ① RÔLE — Jouer l'épreuve par le circuit des épreuves longues, dont la copie n'a pas de .git (28-12-2026).
    ② CONTEXTE D'APPEL — `main`, une fois, avant tout. ③ ENTRÉE — `racine` · `base` : un dossier temporaire.
    ④ CONDITIONS D'ENTRÉE — git. ⑤ SORTIE — UNE valeur : le chemin du dépôt à jouer. [rend: 1]
    ⑥ TRAITEMENT — copier les fichiers, `git init`, un premier commit vide (D3 demande un parent), tout commiter, détacher la
      tête. Un .py fictif est posé hors des dossiers publiés : ce circuit a déjà retiré les vrais, et D6 en exige un.
    ⑦ UNITÉ — — ⑧ POURQUOI — L'épreuve compare deux arbres de fichiers, jamais une histoire : un dépôt neuf la vaut.
    ⑨ CE QUI CLOCHE — Une copie entière de plus. ⑩ EFFET — Écrit sous `base`. ⑪ TERMINAISON — Rend la main, ou lève
      Impossible ; chaque commande git est bornée (300 s). [sort: non]
    """
    if os.path.lexists(os.path.join(racine, ".git")):
        return racine
    d = os.path.join(base, "depot_de_la_copie")
    shutil.copytree(racine, d, symlinks=True, ignore=shutil.ignore_patterns("__pycache__"))
    prive = os.path.join(d, "etudes", "fichier_prive_de_l_epreuve")
    os.makedirs(prive)
    with open(os.path.join(prive, "PRIVE.py"), "w", encoding="utf-8") as f:
        f.write("# fichier fictif : un .py que le fabricant ne publie pas\n")
    for c in (["init", "-q", "-b", "copie-jouee"], ["commit", "-q", "--allow-empty", "-m", "parent"],
              ["add", "-A", "-f"], ["commit", "-q", "-m", "copie jouee"], ["checkout", "-q", "--detach", "HEAD"]):
        r = lancer(["git", "-C", d] + IDENTITE + c, borne=300)
        if r.returncode != 0:
            raise Impossible("dépôt de la copie refusé (git %s) : %s" % (c[0], (r.stdout + r.stderr).strip()[-200:]))
    return d


def code_prive_retire(racine, ligne):
    """Dit si une ligne de `git status` n'est QUE la suppression d'un .py que le fabricant ne publie pas.

    ① RÔLE — Reconnaître l'état normal d'une racine de la nuit : le pas « poser le code » du circuit public efface de la
      machine tout .py privé non publié (décision de Jean-Luc du 15-10-2026 à 15h29).
    ② CONTEXTE D'APPEL — `racine_nommee`, une fois par ligne.
    ③ ENTRÉE — `racine` · `ligne` : « XY chemin » de `git status --porcelain`.
    ④ CONDITIONS D'ENTRÉE — Le fabricant de la racine porte DOSSIERS_DE_CODE, un tuple écrit tel quel.
    ⑤ SORTIE — UNE valeur : un booléen. [rend: 1]
    ⑥ TRAITEMENT — supprimé du disque seulement (« D » en seconde place, rien d'indexé), nom en .py, dossier absent de
      DOSSIERS_DE_CODE (lu à l'arbre du fabricant, jamais recopié : R-708).
    ⑦ UNITÉ — — ⑧ POURQUOI — Un tel fichier n'entre dans aucun public fabriqué : le clone au commit de HEAD fabrique le même
      public avec ou sans lui. Un fichier MODIFIÉ, ou un .py PUBLIÉ supprimé, reste un refus (D4, D7).
    ⑨ CE QUI CLOCHE — Un chemin que git écrit entre guillemets (caractère de contrôle) n'est pas reconnu : refusé.
    ⑩ EFFET — Lit le fabricant. ⑪ TERMINAISON — Rend la main, ou lève StopIteration (tuple absent). [sort: non]
    """
    if ligne[:2] != " D" or not ligne.endswith(".py"):
        return False
    with open(os.path.join(racine, FABRICANT), encoding="utf-8") as f:
        dossiers = next(ast.literal_eval(n.value) for n in ast.parse(f.read()).body if isinstance(n, ast.Assign)
                        and getattr(n.targets[0], "id", "") == "DOSSIERS_DE_CODE")
    return os.path.dirname(ligne[3:]) not in dossiers


def racine_nommee(racine, base):
    """Rend la racine sur laquelle l'épreuve tourne, et son nom de branche : la racine elle-même si elle est sur une
    branche nommée ; sinon un clone local propre au même commit, sur BRANCHE_DE_L_EPREUVE.

    ① RÔLE — Faire tourner l'épreuve sur une racine détachée (la nuit) sans rien inventer (A-1356).
    ② CONTEXTE D'APPEL — `main`, une fois.
    ③ ENTRÉE — `racine` : le dépôt privé · `base` : un dossier temporaire.
    ④ CONDITIONS D'ENTRÉE — git est installé.
    ⑤ SORTIE — DEUX valeurs : le chemin de la racine jouée, son nom de branche.
      [rend: 2]
    ⑥ TRAITEMENT — branche nommée : rien ne change. Détachée : ① `git status --porcelain --untracked-files=no` doit
      être vide, suppressions de .py non publiés exceptées (`code_prive_retire`, 28-12-2026) (un fichier suivi modifié n'entrerait pas dans le clone : l'épreuve jugerait une autre version) ;
      ② « git clone --no-checkout » de la racine, puis origin/main posé et checkout du commit de HEAD sur BRANCHE_DE_L_EPREUVE ; ③ le
      commit du clone doit être celui de la racine. Tout refus lève Impossible, avec sa raison.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1356 (décision de Jean-Luc du 09-12-2026 à 22h51) ; voir l'en-tête, RACINE DÉTACHÉE.
    ⑨ CE QUI CLOCHE — Les fichiers NON SUIVIS de la racine n'entrent pas dans le clone (ils sont permis par la
      règle de propreté) : un fichier non suivi que le fabricant publierait manquerait au public fabriqué.
    ⑩ EFFET — Écrit le clone sous `base`.
    ⑪ TERMINAISON — Rend la main, ou lève Impossible ; chaque commande git est bornée (300 s).
      [sort: non]
    """
    branche = lancer(["git", "-C", racine, "rev-parse", "--abbrev-ref", "HEAD"]).stdout.strip()
    if branche and branche != "HEAD":
        return racine, branche
    etat = lancer(["git", "-C", racine, "-c", "core.quotepath=off", "status", "--porcelain", "--untracked-files=no"])
    ecarts = [l for l in etat.stdout.splitlines() if l.strip() and not code_prive_retire(racine, l)]
    if etat.returncode != 0 or ecarts:
        raise Impossible("racine détachée et non propre (git status : code %d, %s)"
                         % (etat.returncode, (" | ".join(ecarts) + etat.stderr).strip()[:200] or "illisible"))
    sha = lancer(["git", "-C", racine, "rev-parse", "HEAD"]).stdout.strip()
    clone = os.path.join(base, "racine_nommee")
    # origin/main est posé au commit joué : le fabricant l'exige sur une branche depuis le 30-12-2026 (`main_du_prive`, A-1690), et
    # une copie sans .git, ou une racine sans branche main, n'en donne aucun à son clone (superviseur K)
    for c in (["git", "clone", "-q", "--no-checkout", racine, clone],
              ["git", "-C", clone, "update-ref", "refs/remotes/origin/main", sha],
              ["git", "-C", clone, "checkout", "-q", "-b", BRANCHE_DE_L_EPREUVE, sha]):
        r = lancer(c, borne=300)
        if r.returncode != 0:
            raise Impossible("dérivation de la racine détachée refusée (%s) : %s"
                             % (" ".join(c[:4]), (r.stdout + r.stderr).strip()[-200:]))
    vu = lancer(["git", "-C", clone, "rev-parse", "HEAD"]).stdout.strip()
    if not sha or vu != sha:
        raise Impossible("le commit du clone (%s) n'est pas celui de la racine (%s)" % (vu[:12], sha[:12]))
    return clone, BRANCHE_DE_L_EPREUVE


def fabriquer_les_publics(racine, base, branche):
    """Fabrique les trois clones publics : égal, différent, autre branche ; rend leurs chemins.

    ① RÔLE — Donner au radar des clones publics connus sans réseau.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` : le dépôt privé joué (de `racine_nommee`) · `base` : un dossier temporaire vide ·
      `branche` : le nom de branche rendu par `racine_nommee`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le dictionnaire {« egal », « different », « branche »} → chemin.
      [rend: 1]
    ⑥ TRAITEMENT — git init sur la branche de la racine ; fabricant ; commit ; deux clones locaux, l'un avec le cas réel
      modifié et commité, l'autre passé sur une branche « autre-branche ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le fabricant refuse un clone public d'une autre branche (`refus_de_branche`) : c'est le cas «
      invérifiable » réel le plus sûr.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `base`.
    ⑪ TERMINAISON — Rend la main, ou lève RuntimeError si une étape refuse.
      [sort: non]
    """
    egal = os.path.join(base, "egal")
    os.makedirs(egal)
    for c in (["git", "init", "-q", "-b", branche, egal],
              [sys.executable, "-B", os.path.join(racine, FABRICANT), racine, egal],
              ["git", "-C", egal, "add", "-A"],
              ["git", "-C", egal] + IDENTITE + ["commit", "-qm", "public fabrique"]):
        r = lancer(c, borne=300)
        if r.returncode != 0:
            raise RuntimeError(f"{' '.join(c[:3])} : {(r.stdout + r.stderr)[-300:]}")
    different = os.path.join(base, "different")
    autre = os.path.join(base, "branche")
    for d in (different, autre):
        if lancer(["git", "clone", "-q", "-b", branche, egal, d]).returncode != 0:
            raise RuntimeError("clone local refusé")
    with open(os.path.join(different, CAS_REEL), "a", encoding="utf-8") as f:
        f.write("# le public n'est plus celui de main (épreuve A-1316)\n")
    if lancer(["git", "-C", different] + IDENTITE + ["commit", "-qam", "public en retard"]).returncode != 0:
        raise RuntimeError("commit du public en retard refusé")
    if lancer(["git", "-C", autre, "checkout", "-q", "-b", "autre-branche"]).returncode != 0:
        raise RuntimeError("branche du public refusée")
    return {"egal": egal, "different": different, "branche": autre}


def lignes_du_maillon(racine, radar, public):
    """Lance le radar sur `racine`, GARDE_CODE = `public` (absent si None) ; rend ses lignes « [20-Public] ».

    ① RÔLE — Un passage du radar entier.
    ② CONTEXTE D'APPEL — `epreuves`.
    ③ ENTRÉE — `racine` · `radar` : le chemin du radar à lancer (le vrai, ou une copie sabotée) · `public` : un chemin
      ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes du rapport qui contiennent « [20-Public] ».
      [rend: 1]
    ⑥ TRAITEMENT — environnement copié, GARDE_CODE posé ou retiré, radar lancé en tuyau.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le radar est un script de module : on l'éprouve tel qu'il tourne le soir.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui du radar (aucun rapport écrit, sortie en tuyau).
    ⑪ TERMINAISON — Rend la main après 300 s au plus.
      [sort: non]
    """
    env = dict(os.environ)
    env.pop("GARDE_CODE", None)
    if public:
        env["GARDE_CODE"] = public
    r = lancer([sys.executable, "-B", radar, racine], borne=300, env=env)
    return [l for l in (r.stdout + r.stderr).splitlines() if "[20-Public]" in l]


def epreuves(racine, radar, publics, lesquelles):
    """Joue les épreuves demandées ; rend {nom : (vert ?, lignes)}.

    ① RÔLE — Le verdict de E1 à E4.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` · `radar` · `publics` (de `fabriquer_les_publics`) · `lesquelles` : noms d'épreuves.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le dictionnaire.
      [rend: 1]
    ⑥ TRAITEMENT — voir l'en-tête, élément ⑥, point ③ (E1 à E4).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Chaque épreuve exige EXACTEMENT une ligne du maillon : zéro ligne (maillon retiré) rougit.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance le radar.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    cas = {"E1": publics["different"], "E2": publics["egal"], "E3": None, "E4": publics["branche"]}
    res = {}
    for nom in lesquelles:
        lignes = lignes_du_maillon(racine, radar, cas[nom])
        un = len(lignes) == 1
        l = lignes[0] if un else ""
        if nom == "E1":
            vert = un and l.startswith("❌ [20-Public] PUBLIC DIFFÉRENT DE MAIN") and CAS_REEL in l
        elif nom == "E2":
            vert = un and l.startswith("✅ [20-Public]")
        else:
            vert = un and l.startswith("⚠️ [20-Public] PUBLIC NON VÉRIFIABLE")
        res[nom] = (vert, lignes)
    return res


def copie_du_radar(racine, base, nom, texte):
    """Pose `texte` comme radar dans base/nom/programmes/, à côté de liens vers les autres programmes ; rend son chemin.

    ① RÔLE — Une copie du radar qui tourne comme l'original, sans toucher au vrai fichier.
    ② CONTEXTE D'APPEL — `main`, pour le témoin et chaque sabotage.
    ③ ENTRÉE — `racine` · `base` · `nom` : sous-dossier · `texte` : le radar (sabotés ou non).
    ④ CONDITIONS D'ENTRÉE — base/nom n'existe pas.
    ⑤ SORTIE — UNE valeur : le chemin de la copie.
      [rend: 1]
    ⑥ TRAITEMENT — liens symboliques vers chaque fichier de racine/programmes/ sauf le radar ; radar écrit.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le radar importe des modules posés à côté de lui (programmes/COMMUN.py) : une copie seule plante, et un
      sabotage « mordrait » sur ce plantage.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `base`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    dossier = os.path.join(base, nom, "programmes")
    os.makedirs(dossier)
    source = os.path.join(racine, "programmes")
    for n in os.listdir(source):
        if n != os.path.basename(RADAR) and os.path.isfile(os.path.join(source, n)):
            os.symlink(os.path.join(source, n), os.path.join(dossier, n))
    copie = os.path.join(dossier, os.path.basename(RADAR))
    with open(copie, "w", encoding="utf-8") as f:
        f.write(texte)
    return copie


def jouer_une_derivation(racine, base, nom, remplacements, etat, attendu, dit):
    """Joue un sabotage de la racine détachée (DERIVATIONS) et rend 0 s'il mord, 1 s'il ne mord pas, 2 sans ancre.

    ① RÔLE — Saboter la dérivation de `racine_nommee` contre sa propre correction (R-731).
    ② CONTEXTE D'APPEL — `main`, en mode « --saboter », une fois par entrée de DERIVATIONS.
    ③ ENTRÉE — `racine` : la racine donnée à l'épreuve · `base` : dossier temporaire · `nom` (« D2z… » : un
      contre-sabotage, qui réussit quand le contrôle NE compte PAS la morsure), `remplacements`,
      `etat` (« detachee » ou « detachee_sale »), `attendu` (code attendu, ou None : tout code non nul), `dit` (texte
      que la sortie doit porter).
    ④ CONDITIONS D'ENTRÉE — La racine est un dépôt git dont HEAD a un parent (D3).
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
      [rend: 1]
    ⑥ TRAITEMENT — un clone de la racine, détaché à son commit (sali pour D4 : une ligne ajoutée à CAS_REEL) ; une
      copie de CE fichier, ancres remplacées, sous base/<nom>/tests/ ; lancée dans un processus neuf sur ce clone
      (« --saboter --seulement=S1,S2,S3 » pour D5) ; comparée à `attendu` et `dit`.
    ⑦ UNITÉ — secondes (borne de 1 200 s par lancement).
    ⑧ POURQUOI — A-1356 : sabotages exigés de la réparation de la racine détachée.
    ⑨ CE QUI CLOCHE — Le clone porte le dernier COMMIT de la racine, pas son arbre de travail.
    ⑩ EFFET — Écrit sous `base` ; lance l'épreuve copiée.
    ⑪ TERMINAISON — Rend la main ; bornée.
      [sort: non]
    """
    texte = open(os.path.abspath(__file__), encoding="utf-8").read()
    for ancre, remplacement in remplacements:
        if texte.count(ancre) != 1:
            print(f"ANCRE ABSENTE {nom} : le sabotage ne prouverait rien")
            return 2
        texte = texte.replace(ancre, remplacement)
    ici = os.path.join(base, nom)
    os.makedirs(os.path.join(ici, "tests"))
    copie = os.path.join(ici, "tests", os.path.basename(__file__))
    with open(copie, "w", encoding="utf-8") as f:
        f.write(texte)
    detachee = os.path.join(ici, "racine")
    for c in (["git", "clone", "-q", racine, detachee], ["git", "-C", detachee, "checkout", "-q", "--detach", "HEAD"]):
        if lancer(c, borne=300).returncode != 0:
            print(f"IMPOSSIBLE {nom} : clone détaché refusé")
            return 2
    if etat == "detachee_sale":
        with open(os.path.join(detachee, CAS_REEL), "a", encoding="utf-8") as f:
            f.write("# fichier suivi modifié (sabotage D4, A-1356)\n")
    if etat in ("detachee_sans_prive", "detachee_sans_public"):
        suivis = lancer(["git", "-C", detachee, "-c", "core.quotepath=off", "ls-files", "*.py"]).stdout.splitlines()
        prives = [f for f in suivis if code_prive_retire(detachee, " D " + f)]
        a_retirer = prives if etat == "detachee_sans_prive" else [CAS_REEL]
        if not a_retirer:
            print(f"IMPOSSIBLE {nom} : aucun fichier à retirer")
            return 2
        for f in a_retirer:
            os.remove(os.path.join(detachee, f))
    options = ["--saboter", "--seulement=S1,S2,S3"] if nom.startswith("D5") else []
    r = lancer([sys.executable, "-B", copie, detachee] + options, borne=1200)
    shutil.rmtree(detachee, ignore_errors=True)      # une copie entière du dépôt : jamais plusieurs à la fois (28-12-2026)
    sortie = (r.stdout + r.stderr).strip()
    bon = (r.returncode != 0 if attendu is None else r.returncode == attendu) and dit in sortie
    if nom.startswith("D5"):
        bon = bon and sortie.count("MORD ") == 3
    if nom.startswith("D8z"):    # la règle élargie à toute suppression : le refus de D7 doit disparaître
        print(f"{'MORD ' if not bon else 'MUET '} {nom} : code {r.returncode} (le refus de D7 {'tombe' if not bon else 'tient seul'})")
        return 0 if not bon else 1
    if nom.startswith("D2z"):    # le contre-sabotage : le contrôle de D2 ne doit pas compter ce plantage
        print(f"{'VU   ' if not bon else 'AVEUGLE'} {nom} : code {r.returncode} · le contrôle de D2 "
              f"{'refuse ce plantage' if not bon else 'COMPTE CE PLANTAGE COMME UNE MORSURE'}")
        return 0 if not bon else 1
    marque = ("TÉMOIN VERT " if bon else "TÉMOIN ROUGE") if nom.startswith(("D0", "D6")) else ("MORD " if bon else "MUET ")
    print(f"{marque} {nom} : code {r.returncode} (attendu {attendu if attendu is not None else 'non nul'})"
          f" · {(sortie.splitlines() or [''])[-1][:200]}")
    return 0 if bon else 1


def main():
    """Épreuves ou sabotages ; sort avec le code (voir l'en-tête, ⑤).

    ① RÔLE — Voir l'en-tête.
    ② CONTEXTE D'APPEL — La ligne de commande.
    ③ ENTRÉE — sys.argv.
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — Rien : sort.
      [rend: rien]
    ⑥ TRAITEMENT — fabriquer les publics ; épreuves, ou pour chaque sabotage : copie du radar, ancre remplacée, épreuve
      visée rejouée.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un sabotage dont l'ancre manque ne prouve rien : code 2.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Voir l'en-tête.
    ⑪ TERMINAISON — Sort par sys.exit.
      [sort: oui]
    """
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    racine = os.path.abspath(args[0] if args else ".")
    seulement = next((a.split("=", 1)[1].split(",") for a in sys.argv if a.startswith("--seulement=")), None)
    connus = set(SABOTAGES) | {d[0].split("_")[0] for d in DERIVATIONS}
    inconnus = [n for n in (seulement or []) if n not in connus]
    if inconnus:   # un nom mal écrit ne jouerait rien et rendrait 0 (relecteur neuf du 09-12-2026)
        print(f"ARRÊT — sabotage(s) inconnu(s) : {inconnus} (connus : {', '.join(sorted(connus))})")
        sys.exit(2)
    base = tempfile.mkdtemp(prefix="epreuve_public_main_")
    try:
        try:
            racine = racine_depart = depot_de_la_copie(racine, base)
            racine, branche = racine_nommee(racine, base)
            publics = fabriquer_les_publics(racine, base, branche)
        except (Impossible, RuntimeError) as e:
            print(f"❌ IMPOSSIBLE (R-734, A-1356) — {e}")
            sys.exit(2)
        vrai_radar = os.path.join(racine, RADAR)
        if "--saboter" not in sys.argv:
            res = epreuves(racine, vrai_radar, publics, ["E1", "E2", "E3", "E4"])
            for nom, (vert, lignes) in res.items():
                print(f"{'VERT ' if vert else 'ROUGE'} {nom} : {' / '.join(lignes) or '(aucune ligne [20-Public])'}"[:400])
            sys.exit(0 if all(v for v, _ in res.values()) else 1)
        texte = open(vrai_radar, encoding="utf-8").read()
        # LE TÉMOIN : la copie NON sabotée, posée de la même façon, doit être verte sur les épreuves visées ; sinon
        # un sabotage « mordrait » pour une autre raison (premier essai du 05-12-2026 : la copie seule, sans
        # programmes/COMMUN.py à côté d'elle, plantait — les trois sabotages « mordaient » sur zéro ligne).
        temoin = copie_du_radar(racine, base, "temoin", texte)
        visees = sorted({v for v, _, _ in SABOTAGES.values()})
        res = epreuves(racine, temoin, publics, visees)
        for nom, (vert, lignes) in res.items():
            print(f"{'VERT ' if vert else 'ROUGE'} témoin {nom} : {' / '.join(lignes) or '(aucune ligne)'}"[:300])
        if not all(v for v, _ in res.values()):
            print("TÉMOIN ROUGE : la copie non sabotée échoue, les sabotages ne prouveraient rien")
            sys.exit(2)
        code = 0
        for s, (visee, ancre, remplacement) in SABOTAGES.items():
            if seulement is not None and s not in seulement:
                continue
            if texte.count(ancre) != 1:
                print(f"ANCRE ABSENTE {s} : le sabotage ne prouverait rien")
                code = max(code, 2)
                continue
            copie = copie_du_radar(racine, base, "sabotage_" + s, texte.replace(ancre, remplacement, 1))
            vert, lignes = epreuves(racine, copie, publics, [visee])[visee]
            print(f"{'MORD ' if not vert else 'MUET '} {s} → {visee} {'rougit' if not vert else 'RESTE VERTE'} : "
                  f"{' / '.join(lignes) or '(aucune ligne [20-Public])'}"[:400])
            if vert:
                code = max(code, 1)
        for nom, remplacements, etat, attendu, dit in DERIVATIONS:
            if seulement is None or any(nom.startswith(x + "_") for x in seulement):
                code = max(code, jouer_une_derivation(racine_depart, base, nom, remplacements, etat, attendu, dit))
        sys.exit(code)
    finally:
        shutil.rmtree(base, ignore_errors=True)


if __name__ == "__main__":
    main()
