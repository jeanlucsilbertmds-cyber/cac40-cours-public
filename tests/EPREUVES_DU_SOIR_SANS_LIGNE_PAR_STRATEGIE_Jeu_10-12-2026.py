#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SOIR_SANS_LIGNE_PAR_STRATEGIE_Jeu_10-12-2026.py — Jeu 10-12-2026 (Paris) — le soir suit une stratégie
NEUVE sans ligne de code ajoutée pour elle : causes 4 et 5 du test d'arrivée (BACKLOG A-1372). Simulation uniquement.

LE SENS EN TÊTE. Jean-Luc a décidé le 10-12-2026 à 09h32 (A-1372, « Oui ») qu'un seul test définit « fini » : une
stratégie factice neuve, déclarée par sa seule fiche, va jusqu'au circuit du soir SANS AUCUNE LIGNE DE CODE AJOUTÉE
POUR ELLE (méthode A-923, décision du 19-11-2026 à 19h09). Le test d'arrivée a mesuré deux manques au soir :
CAUSE 4 — « mnémonique(s) absent(s) du référentiel : COMPOSITION DU JOUR » (détecteur et teneur), alors que la
moulinette connaît ce mot ; CAUSE 5 — « CALIBRAGE IMPOSSIBLE : aucun signal connu pour le module … » parce que
l'étalon du calibrage (`ETALONS`, programmes/DETECTER_LES_SIGNAUX_GITHUB.py) est écrit dans le code pour deux modules.
Le superviseur R-759 du 10-12-2026 a jugé la première réparation de la cause 5 « RUSTINE » : un repère (étalon)
RECALCULÉ chaque soir glisse en silence quand du code chargé par chemin change. Jean-Luc a décidé le 10-12-2026 à 12h55
(BACKLOG A-1374 ; règle R-768) : le repère d'une stratégie neuve est calculé UNE SEULE FOIS, à sa déclaration datée
(`DECLARER_UNE_STRATEGIE.repere_du_soir`), sur le témoin du golden, et RANGÉ DANS CETTE DÉCLARATION (case
`repere_du_soir`) ; chaque soir il est LU tel quel et le module doit le retrouver ; une déclaration sans repère met la
stratégie à part. Ce fichier prouve, sur une copie du dépôt et ses vrais cours (cours maître depuis 2024 ; témoin du
golden 2024-01-02 → 2026-07-10 ; rien d'avant 2024), que : ① une fiche neuve à l'univers « COMPOSITION DU JOUR » et une
fiche à univers écrit, au module RÉEL `programmes/MODULE_SIGNAL_RSI2_CONNORS.py` (sans étalon écrit, sans fiche au
registre), déclarées par l'écrivain réel, passent le soir, et chaque signal va aux seules fiches dont l'univers porte
la valeur ; ② la garde tient : déclaration sans repère, repère « AUCUN », fiche sans déclaration, repère d'une
seconde fiche non retrouvé, repère que les cours ne reproduisent plus, repère qui aurait GLISSÉ (l'enveloppe du
superviseur), mot mêlé à des codes : la fiche est MISE À PART, nommée ; ③ le fichier des déclarations à l'ancien
en-tête se lit encore, et les empreintes des déclarations déjà écrites ne changent pas (R-727) ; ④ la table nom → mnémonique connaît les huit valeurs qui arrêtaient le teneur (L'OREAL,
SCHNEIDER_ELECTRIC…) ; ⑤ la correction des comptes un jeton (`rejouer_la_decision`) lit l'univers par les fonctions
de la moulinette et ne perd plus en silence un signal sans mnémonique.

① RÔLE — Les cas E0 à E3, G1 à G6, D1, D2, K1 à K3 ; avec `--saboter`, prouver que chaque cas MORD : chaque sabotage retire une
  partie de la réparation dans la copie et doit faire rougir au moins un des cas qu'il vise.
② CONTEXTE D'APPEL — À la main : `python3 -I tests/EPREUVES_DU_SOIR_SANS_LIGNE_PAR_STRATEGIE_Jeu_10-12-2026.py
  <racine> [--saboter]` ; sur GitHub, épreuve longue `SoirSansLigne` (tests/LANCEMENT_DES_EPREUVES.json).
③ ENTRÉE — `<racine>` : un dépôt git complet (clone ou dossier de travail), jamais modifié : tout se joue sur une copie.
④ CONDITIONS D'ENTRÉE — La racine porte programmes/, donnees/ (registre avec IND-001-RETEST et C5E10-OBS-V1,
  déclaration datée d'IND-001-RETEST, référentiel, cours maître avec la séance du 2026-11-19), temoins/, emp.py,
  tests/outils/, et les deux témoins figés TEMOIN_DECLARATIONS (D2) et TEMOIN_SIGNAUX_A801 (K1 à K3) ; AUCUNE histoire
  git n'est lue (une copie jouée sur GitHub n'en a pas, passage 48555721947).
⑤ SORTIE — UNE valeur, le code de sortie : 0 si tous les cas passent (et, avec --saboter, si chaque sabotage fait
  rougir au moins un cas visé) ; 1 sinon ; 2 si l'usage est faux ou si la copie n'a pas pu se faire. [rend: 1]
⑥ TRAITEMENT — ① copier la racine sans .git, etudes/, archives/, prompts_taches/, preuves/ ; en faire un dépôt git
  local, pour remettre la copie à l'octet entre deux cas · ② pour chaque cas : remettre, poser les fiches (dernière
  ligne d'IND-001-RETEST recopiée, R-732), les déclarer par l'écrivain réel (`declarer_une_fiche_factice`, qui calcule
  le repère), appliquer le geste du cas, jouer le détecteur puis le teneur en ligne de commande comme le circuit,
  variable ETALONNAGE_DU_DEPOT retirée · ③ avec
  --saboter, chaque sabotage puis ses cas visés.
⑦ UNITÉ — Des dates AAAA-MM-JJ ; prix en euros.
⑧ POURQUOI — Boucle R-731 : une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration. VRAIES
  LIGNES (R-732), mesurées le 10-12-2026 : la fiche IND-001-RETEST et sa déclaration du 2026-12-06 (qui nomme
  MODULE_SIGNAL_RSI_REBOND.py) ; la décision A-801 (C5E10-OBS-V1, signaux du 2026-10-20) ; au cours maître, le
  2026-11-19, le module RSI2 (2, 10, 200) signale L'OREAL (univers écrit AI,DG,MC,OR,SU) et ACCOR, AXA, DANONE, SANOFI,
  TOTALENERGIES (composition seulement) ; sur le témoin, son repère dans l'univers écrit est AIR_LIQUIDE le 2026-07-09
  (dans la composition : VEOLIA le 2026-07-10), et avec un seuil abaissé de 1 il glisse à SCHNEIDER_ELECTRIC le
  2026-07-08 (la preuve du superviseur) ; au seuil 0,0001 il ne rend aucun signal (repère « AUCUN »).
⑨ CE QUI CLOCHE — ① La fiche passe directement en QA : verdict et étage 6 non joués. ② Le circuit GitHub n'est pas
  lancé : les sorties de pas sont lues dans le fichier `GITHUB_OUTPUT`. ③ Le choix « le plus récent » du repère n'est
  mordu par aucun sabotage. ④ E3 coupe le cours maître au 2026-11-19 : la séance réelle du 2026-12-09
  n'a aucun signal RSI2. ⑤ K1 à K3 remplacent deux fonctions du rejeu (lecture des signaux par git, fiche de la
  décision) : la copie n'a pas d'histoire git.
⑩ EFFET — Écrit seulement dans son dossier temporaire, qu'il efface à la fin.
⑪ TERMINAISON — Rend la main ; chaque programme lancé est borné (DELAI s). [sort: oui — code]
"""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

# LE CHEMIN DU REGISTRE DES STRATÉGIES SE LIT AU CONTRAT, jamais recopié ici (R-708 : deux écritures d'une même chose
# divergent toujours ; garde-fou G1 de tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py, réparé le
# 21-12-2026). Le contrat du dépôt de cette épreuve est chargé sous un nom propre, sans toucher sys.path ni
# sys.modules : un `import CONTRATS_DES_FICHIERS` fait plus loin depuis une copie reste celui de la copie.
import importlib.util as _iu_du_registre  # noqa: E402
_spec_du_registre = _iu_du_registre.spec_from_file_location("_contrat_du_registre", os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "programmes", "CONTRATS_DES_FICHIERS.py"))
_contrat_du_registre = _iu_du_registre.module_from_spec(_spec_du_registre)
_spec_du_registre.loader.exec_module(_contrat_du_registre)
REGISTRE_DES_STRATEGIES = _contrat_du_registre.REGISTRE_DES_STRATEGIES     # « donnees/<nom du registre> »

DET = "programmes/DETECTER_LES_SIGNAUX_GITHUB.py"
TEN = "programmes/TENIR_LES_POSITIONS.py"
JUGE = "programmes/JUGE_DES_STRATEGIES.py"
CORR = "programmes/CORRIGER_LES_COMPTES_UN_JETON.py"
DECL = "programmes/DECLARER_UNE_STRATEGIE.py"
CONTRAT = "programmes/CONTRATS_DES_FICHIERS.py"
MODELE = "IND-001-RETEST"
MODULE = "programmes/MODULE_SIGNAL_RSI2_CONNORS.py"
FONCTION = "signaux_rsi2"
REGLAGES = {"periode": 2, "seuil": 10, "tendance": 200}
FIXE, COMPO = "NEUVE-SOIR-FIXE", "NEUVE-SOIR-COMPO"
UNIVERS = {FIXE: "AI,DG,MC,OR,SU", COMPO: "COMPOSITION DU JOUR"}
SEANCE_A_SIGNAUX = "2026-11-19"
ENVELOPPE = "programmes/MODULE_SIGNAL_ENVELOPPE_DE_L_EPREUVE.py"
REGLAGE_ENVELOPPE = "programmes/REGLAGE_DE_L_ENVELOPPE_DE_L_EPREUVE.py"
DELAI = 600
# LES TÉMOINS FIGÉS (10-12-2026) : une copie jouée sur GitHub n'a PAS l'histoire git (passage 48555721947, pointe
# f6ab0bbdd : « git show … » → code 128 pour D2 et K1 à K3). Les octets attendus sont donc FIGÉS au dépôt, sous temoins/,
# avec leur origine et leur sha256 ; l'épreuve refuse un témoin dont le sha256 a changé.
# ① Le fichier des déclarations tel que main le portait au commit 8d00d06a1 (BACKLOG A-1374), AVANT la case du repère :
#    `git show 8d00d06a1:donnees/DECLARATIONS_DATEES.csv`.
TEMOIN_DECLARATIONS = "temoins/TEMOIN_DECLARATIONS_DATEES_AVANT_LE_REPERE_Jeu_10-12-2026.csv"
SHA_TEMOIN_DECLARATIONS = "bc648da85304339e239ef7000af73a1863de85061a9a5a19746fb8992c060330"
# ② Les signaux du soir de la décision A-801 (CONTRATS.CORRECTIONS_UN_JETON_DECIDEES[0], champ `signaux_du_soir`) :
#    `git show 553c2fd26aaf9be3e12e3e3347a46a791fbd84d3:donnees/signaux_du_jour.json`.
TEMOIN_SIGNAUX_A801 = "temoins/TEMOIN_SIGNAUX_DE_LA_DECISION_A-801_Jeu_10-12-2026.json"
TRACE_DU_TEMOIN_A801 = "553c2fd26aaf9be3e12e3e3347a46a791fbd84d3:donnees/signaux_du_jour.json"
SHA_TEMOIN_SIGNAUX_A801 = "0eb86aa5589c312e693375672f2e235d624c1e3622bb694b207beddcbb8db504"
IGNORES = (".git", "etudes", "archives", "prompts_taches", "preuves", "__pycache__")

# L'ENVELOPPE DU SUPERVISEUR R-759 (10-12-2026) : un module de signal qui CHARGE PAR CHEMIN le module RSI2 et lit un
# réglage dans un autre fichier. Son empreinte ne couvre pas ce qu'il charge (⑨ ④ de emp.py) : seul un étalon FIGÉ voit
# le changement du fichier chargé.
TEXTE_ENVELOPPE = '''"""MODULE_SIGNAL_ENVELOPPE_DE_L_EPREUVE.py — écrit par l'épreuve du soir sans ligne (A-1372), copie jetable seulement.
EN ESSAI · module de signal · Rôle : enveloppe qui charge par chemin le module RSI2 de Connors et un décalage de seuil.
SIMULATION UNIQUEMENT. ① RÔLE — l'enveloppe du superviseur. ② CONTEXTE D'APPEL — le juge, le soir. ③ ENTRÉE — voir
les fonctions. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — deux fonctions. [rend: 2] ⑥ TRAITEMENT — déléguer. ⑦ UNITÉ — —.
⑧ POURQUOI — R-759. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — charge deux fichiers. ⑪ TERMINAISON — rend la main. [sort: non]
"""
import importlib.util
import os

_ICI = os.path.dirname(os.path.abspath(__file__))


def _charger(nom):
    """Charge un fichier voisin par son chemin. [rend: 1] [sort: non]"""
    s = importlib.util.spec_from_file_location(nom, os.path.join(_ICI, nom + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def signaux_enveloppe(ohlcv, periode, seuil, tendance):
    """Les signaux RSI2, au seuil diminué du décalage lu à côté. [rend: 1] [sort: non]"""
    d = _charger("REGLAGE_DE_L_ENVELOPPE_DE_L_EPREUVE").DECALAGE
    return _charger("MODULE_SIGNAL_RSI2_CONNORS").signaux_rsi2(ohlcv, periode, seuil - d, tendance)


def memoire_signaux_enveloppe(periode, seuil, tendance):
    """La mémoire du RSI2. [rend: 1] [sort: non]"""
    return _charger("MODULE_SIGNAL_RSI2_CONNORS").memoire_signaux_rsi2(periode, seuil, tendance)
'''

# LES SABOTAGES (R-731) : (fichier, texte exact, remplacement, cas visés). Chacun retire une partie de la réparation.
SABOTAGES = {
    "S1 le juge ne reconnaît plus la composition": (
        JUGE, '        composition = est_la_composition_du_jour(fiche["univers"])\n', "        composition = False\n",
        ("E2",)),
    "S2 le détecteur ne passe plus les cours à la garde": (
        DET, "    suivi = fiches_du_soir(racine, B, mnemo, cours, lecture)\n",
        "    suivi = fiches_du_soir(racine, B, mnemo)\n", ("E2",)),
    "S3 le teneur ne passe plus les cours au juge": (
        TEN, "juge.fiche_suivie(base, ligne, _mnemo_du_juge, cours, lecture)",
        "juge.fiche_suivie(base, ligne, _mnemo_du_juge)", ("E2",)),
    "S4 le teneur donne un univers vide à la composition": (
        TEN, "strategies.append((ligne[\"id\"], {mnemo[v.strip().upper()] for v in _valeurs_j",
        "strategies.append((ligne[\"id\"], {mnemo[v.strip().upper()] for v in []", ("E3",)),
    "S5 LE REPÈRE GLISSE : le soir le recalcule au lieu de le lire": (
        DET, "        reperes, pourquoi = reperes_de_la_declaration(racine, groupe, instant or datetime.now(PARIS))\n",
        "        import DECLARER_UNE_STRATEGIE as _DS, CONTRATS_DES_FICHIERS as _CS\n"
        "        reperes, pourquoi = [dict(json.loads(_DS.repere_du_soir(racine, _CS.lire_les_fiches(racine)[i])), nom=i)"
        " for i, _u in groupe.fiches], None\n", ("G6",)),
    "S6 une déclaration sans repère est acceptée sur un repère inventé": (
        DET, "        if not texte or not texte.startswith(\"{\"):\n",
        "        if not texte or not texte.startswith(\"{\"):\n"
        "            texte = '{\"valeur\": \"AIR_LIQUIDE\", \"date\": \"2026-07-09\", \"reglages\": %s}' % json.dumps(groupe.signal.reglages)\n"
        "        if False:\n", ("E0", "G1")),
    "S7 la déclaration ne calcule plus le repère": (
        DECL, "    repere = repere_du_soir(racine, fiche)\n", "    repere = \"\"\n", ("E1",)),
    "S8 la lecture refuse l'ancien en-tête des déclarations": (
        CONTRAT, "        if lecteur.fieldnames not in (DECLARATION_DATEE, DECLARATION_DATEE_AVANT_LE_REPERE):\n",
        "        if lecteur.fieldnames != DECLARATION_DATEE:\n", ("D1",)),
    "S9 le repère d'une seconde fiche n'est plus exigé": (
        DET, "        for autre in reperes[1:]:\n", "        for autre in []:\n", ("G4",)),
    "S10 le signal connu n'est plus exigé sur les cours du soir": (
        DET, "    if not trouve:\n", "    if False:\n", ("G2",)),
    "S11 la table nom → mnémonique n'est plus complétée par le juge": (
        TEN, "            mnemo.setdefault(str(_k_j).strip().upper(), str(_m_j).strip().upper())\n",
        "            pass\n", ("E3",)),
    "S12 le rejeu oublie un signal sans mnémonique": (
        CORR, "    if _sans:\n", "    if False:\n", ("K1",)),
    "S14 une ligne sans repère s'écrit sur le nouvel en-tête (les empreintes changent)": (
        DECL, "    champs = C.DECLARATION_DATEE if (ligne.get(\"repere_du_soir\") or \"\").strip() else "
              "C.DECLARATION_DATEE_AVANT_LE_REPERE\n", "    champs = C.DECLARATION_DATEE\n", ("D2",)),
    "S15 le témoin des signaux de la décision est retouché": (
        "temoins/TEMOIN_SIGNAUX_DE_LA_DECISION_A-801_Jeu_10-12-2026.json", '"seance": "2026-10-20"',
        '"seance": "2026-10-21"', ("K3",)),
    "S16 le témoin des déclarations est retouché": (
        "temoins/TEMOIN_DECLARATIONS_DATEES_AVANT_LE_REPERE_Jeu_10-12-2026.csv", "fiche_id,date_declaration,",
        "fiche_id,date_declaration ,", ("D2",)),
    "S13 le rejeu découpe l'univers sans la composition": (
        CORR, "        if juge.est_la_composition_du_jour(fiche.get(\"univers\") or \"\"):\n", "        if False:\n",
        ("K2",)),
}


class Copie:
    """La copie jetable du dépôt, remise à l'octet entre deux cas.

    ① RÔLE — Porter le dossier de la copie et la remettre dans son état de départ. ② CONTEXTE D'APPEL — `main`, une
    fois ; chaque cas appelle `remettre`. ③ ENTRÉE — `racine` : le dépôt source · `base` : un dossier temporaire vide.
    ④ CONDITIONS D'ENTRÉE — git est installé. ⑤ SORTIE — un objet. [rend: rien] ⑥ TRAITEMENT — copier sans IGNORES,
    `git init`, tout commiter. ⑦ UNITÉ — —.
    ⑧ POURQUOI — les programmes du soir écrivent des fichiers : un cas ne doit rien laisser au suivant. ⑨ CE QUI
    CLOCHE — —. ⑩ EFFET — écrit sous `base`. ⑪ TERMINAISON — rend la main ou lève subprocess.CalledProcessError.
    [sort: non]
    """

    def __init__(self, racine, base):
        """Copie et commite. ① RÔLE — construire. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `self`, `racine`, `base`.
        ④ CONDITIONS D'ENTRÉE — voir la classe. ⑤ SORTIE — aucune. [rend: rien] ⑥ TRAITEMENT — copytree, git init,
        add, commit. ⑦ UNITÉ — —. ⑧ POURQUOI — voir la classe. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit `base`.
        ⑪ TERMINAISON — rend la main ou lève. [sort: non]"""
        self.racine = racine
        self.D = os.path.join(base, "depot")
        shutil.copytree(racine, self.D, symlinks=False, ignore=shutil.ignore_patterns(*IGNORES))
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "copie de l'épreuve")

    def git(self, *a):
        """Lance git dans la copie. ① RÔLE — un appel git. ② CONTEXTE D'APPEL — la classe. ③ ENTRÉE — `self`, les
        arguments. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : la sortie texte. [rend: 1] ⑥ TRAITEMENT —
        subprocess, identité posée. ⑦ UNITÉ — —. ⑧ POURQUOI — un commit exige une identité. ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — celui de git. ⑪ TERMINAISON — bornée à DELAI s ; lève si git échoue. [sort: non]"""
        env = dict(os.environ, GIT_AUTHOR_NAME="epreuve", GIT_AUTHOR_EMAIL="epreuve@local",
                   GIT_COMMITTER_NAME="epreuve", GIT_COMMITTER_EMAIL="epreuve@local")
        return subprocess.run(["git", "-C", self.D] + list(a), check=True, capture_output=True, text=True,
                              timeout=DELAI, env=env).stdout

    def remettre(self):
        """Remet la copie à l'octet. ① RÔLE — isoler les cas. ② CONTEXTE D'APPEL —
        `jouer_un_cas`. ③ ENTRÉE — `self`. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune. [rend: rien]
        ⑥ TRAITEMENT — checkout, clean. ⑦ UNITÉ — —. ⑧ POURQUOI — voir la classe. ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — réécrit la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
        self.git("checkout", "-q", "--", ".")
        self.git("clean", "-qfdx")


def lancer(D, args):
    """Lance un programme dans la copie, comme le circuit ; rend (code, sortie, sortie du pas).
    ① RÔLE — jouer un pas du soir. ② CONTEXTE D'APPEL — `soir`, `declarer`, `recalculer_le_repere`, `rejouer`, D1.
    ③ ENTRÉE — `D` : la copie · `args` : la ligne de commande après l'interpréteur. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — TROIS valeurs : le code, la sortie (stdout et stderr), le dictionnaire des lignes « clé=valeur » écrites
    dans GITHUB_OUTPUT. [rend: 3] ⑥ TRAITEMENT — environnement sans PYTHON* ni ETALONNAGE_DU_DEPOT ; GITHUB_OUTPUT neuf.
    ⑦ UNITÉ — —. ⑧ POURQUOI — le test d'arrivée retire cette variable : aucun étalon désigné ne doit aider (A-1372).
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du programme. ⑪ TERMINAISON — bornée à DELAI s (délai dépassé : code 124).
    [sort: non]"""
    env = {k: v for k, v in os.environ.items() if k != "ETALONNAGE_DU_DEPOT" and not k.startswith("PYTHON")}
    sortie_du_pas = os.path.join(os.path.dirname(D), "github_output.txt")
    open(sortie_du_pas, "w").close()
    env["GITHUB_OUTPUT"] = sortie_du_pas
    try:
        p = subprocess.run([sys.executable, "-B"] + args, cwd=D, capture_output=True, text=True, timeout=DELAI,
                           env=env)
        code, dit = p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired:
        code, dit = 124, "DÉLAI DÉPASSÉ"
    pas = dict(l.split("=", 1) for l in open(sortie_du_pas, encoding="utf-8").read().splitlines() if "=" in l)
    return code, dit, pas


def poser_les_fiches(D, quelles, changer=None):
    """Ajoute au registre de la copie une fiche neuve en QA par identifiant ; rend rien.
    ① RÔLE — la stratégie neuve, déclarée par sa seule fiche. ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — `D` ;
    `quelles` : {identifiant : univers} ; `changer` : {case : valeur} posé en plus sur chaque fiche, ou None.
    ④ CONDITIONS D'ENTRÉE — MODELE au registre. ⑤ SORTIE — aucune. [rend: rien] ⑥ TRAITEMENT — dernière ligne de
    MODELE recopiée (R-732), id, univers, module RSI2, fonction, réglages, état QA ; ajout en fin de registre.
    ⑦ UNITÉ — —. ⑧ POURQUOI — A-923 : une fiche conforme au contrat, et rien d'autre. ⑨ CE QUI CLOCHE — la fiche passe
    directement en QA : le verdict et l'étage 6 ne sont pas joués ici. ⑩ EFFET — écrit le registre.
    ⑪ TERMINAISON — rend la main ; lève si MODELE manque. [sort: non]"""
    reg = os.path.join(D, *REGISTRE_DES_STRATEGIES.split("/"))
    with open(reg, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f)
        entete, lignes = lecteur.fieldnames, list(lecteur)
    modele = [l for l in lignes if l["id"] == MODELE][-1]
    with open(reg, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=entete, lineterminator="\n")
        for sid, univers in quelles.items():
            fiche = dict(modele, id=sid, nom="NEUVE — épreuve du soir sans ligne (A-1372)", univers=univers,
                         module_signal=MODULE, fonction_signal=FONCTION, reglages_signal=json.dumps(REGLAGES),
                         etat_vie="QA", statut="⭐ VIVANTE", origine="", version="",
                         note="FACTICE — épreuve A-1372 causes 4 et 5, copie jetable")
            fiche.update(changer or {})
            w.writerow(fiche)


def declarer(D, sid):
    """Déclare la fiche par l'écrivain réel, dans un processus neuf ; rend (code, sortie).
    ① RÔLE — la déclaration datée qui fige le module (R-505 ①). ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — `D`, `sid`.
    ④ CONDITIONS D'ENTRÉE — la fiche est au registre. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT —
    `declarer_une_fiche_factice` de tests/outils/PREPARER_UNE_CHAINE_D_EPREUVE.py (R-708), case « epoques » lue au
    contrat de la copie. ⑦ UNITÉ — —. ⑧ POURQUOI — un processus neuf : les programmes de la copie, sabotés ou non, ne
    restent pas chargés dans l'épreuve. ⑨ CE QUI CLOCHE — la grille déclarée est minimale (tp seul). ⑩ EFFET — écrit
    donnees/DECLARATIONS_DATEES.csv de la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    code, dit, _p = lancer(D, ["-c", (
        "import sys, importlib.util; sys.path.insert(0, 'programmes')\n"
        "import CONTRATS_DES_FICHIERS as C\n"
        "s = importlib.util.spec_from_file_location('outil', 'tests/outils/PREPARER_UNE_CHAINE_D_EPREUVE.py')\n"
        "o = importlib.util.module_from_spec(s); s.loader.exec_module(o)\n"
        "l = o.declarer_une_fiche_factice('.', %r, 'FACTICE — épreuve A-1372', {'tp': ['4']}, "
        "C.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE, '2000-01-03..2018-10-14', '2018-10-15..2023-12-29')\n"
        "print('DECLAREE', l['empreinte_code_signal'])") % sid])
    return code, dit


def lire_les_declarations(D):
    """Rend l'en-tête et les lignes du fichier des déclarations de la copie. ① RÔLE — lire la case du repère.
    ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — `D`. ④ CONDITIONS D'ENTRÉE — le fichier existe. ⑤ SORTIE — DEUX valeurs :
    la liste des champs, la liste des lignes (dictionnaires). [rend: 2] ⑥ TRAITEMENT — `csv.DictReader`. ⑦ UNITÉ — —.
    ⑧ POURQUOI — voir ce que la déclaration a figé. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit un fichier.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    with open(os.path.join(D, "donnees", "DECLARATIONS_DATEES.csv"), encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f)
        return lecteur.fieldnames, list(lecteur)


def reecrire_les_declarations(D, entete, lignes):
    """Réécrit le fichier des déclarations de la copie. ① RÔLE — poser un état ancien ou abîmé. ② CONTEXTE D'APPEL —
    E0, D1. ③ ENTRÉE — `D`, l'en-tête, les lignes. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune. [rend: rien]
    ⑥ TRAITEMENT — `csv.DictWriter`, champs hors en-tête ignorés. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — réécrit le fichier DE LA COPIE. ⑪ TERMINAISON — rend la main. [sort: non]"""
    with open(os.path.join(D, "donnees", "DECLARATIONS_DATEES.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=entete, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(lignes)


def repere_declare(D, sid):
    """Rend le repère du soir de la dernière déclaration d'une fiche (texte). ① RÔLE — lire ce que la déclaration a
    figé. ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — `D`, `sid`. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le
    texte, ou None. [rend: 1] ⑥ TRAITEMENT — dernière ligne de la fiche. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI
    CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main. [sort: non]"""
    lignes = [l for l in lire_les_declarations(D)[1] if l["fiche_id"] == sid]
    return lignes[-1].get("repere_du_soir") if lignes else None


def recalculer_le_repere(C, sid):
    """Recalcule le repère d'une fiche par `DECLARER_UNE_STRATEGIE.repere_du_soir`, dans un processus neuf ; rend le
    texte. ① RÔLE — MESURER un glissement (G6), jamais utilisé par le soir. ② CONTEXTE D'APPEL — G6. ③ ENTRÉE — la
    copie, l'identifiant. ④ CONDITIONS D'ENTRÉE — la fiche est au registre. ⑤ SORTIE — UNE valeur. [rend: 1]
    ⑥ TRAITEMENT — ligne « RESULTAT ». ⑦ UNITÉ — —. ⑧ POURQUOI — prouver que le cas G6 a un glissement à cacher.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun écrit. ⑪ TERMINAISON — bornée ; lève RuntimeError. [sort: non]"""
    code, dit, _p = lancer(C.D, ["-c", (
        "import sys; sys.path.insert(0, 'programmes'); import DECLARER_UNE_STRATEGIE as D, CONTRATS_DES_FICHIERS as C\n"
        "print('RESULTAT ' + D.repere_du_soir('.', C.lire_les_fiches('.')[%r]))") % sid])
    m = [l for l in dit.splitlines() if l.startswith("RESULTAT ")]
    if code or not m:
        raise RuntimeError("repere_du_soir a planté : %s" % dit[-400:])
    return m[-1][len("RESULTAT "):]


def soir(C):
    """Joue le détecteur puis le teneur ; rend un dictionnaire de ce qu'ils ont dit et écrit.
    ① RÔLE — un soir. ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE
    valeur : {cd, od, ct, ot, pas, sig, pos}. [rend: 1] ⑥ TRAITEMENT — DET puis TEN, la racine en argument.
    ⑦ UNITÉ — —. ⑧ POURQUOI — la ligne de commande du circuit (collecte_abc.yml l.217 et l.262). ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — ceux des programmes. ⑪ TERMINAISON — bornée. [sort: non]"""
    cd, od, _p = lancer(C.D, [DET, C.D])
    ct, ot, pas = lancer(C.D, [TEN, C.D])
    f = os.path.join(C.D, "donnees", "signaux_du_jour.json")
    sig = json.load(open(f, encoding="utf-8")) if os.path.isfile(f) else {}
    fp = os.path.join(C.D, "donnees", "claude_positions_ouvertes.csv")
    pos = list(csv.DictReader(open(fp, encoding="utf-8"))) if os.path.isfile(fp) else []
    return {"cd": cd, "od": od, "ct": ct, "ot": ot, "pas": pas, "sig": sig, "pos": pos}


def a_part(r, sid):
    """Rend le motif de mise à part d'une fiche par le détecteur, ou None. ① RÔLE — lire le fichier des signaux.
    ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — le rendu de `soir`, l'identifiant. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — chercher dans `fiches_mises_a_part` et `garde_du_soir`.
    ⑦ UNITÉ — —. ⑧ POURQUOI — les deux endroits où le détecteur écrit un refus. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    for x in (r["sig"].get("fiches_mises_a_part") or []) + ((r["sig"].get("garde_du_soir") or {}).get("fiches") or []):
        if x.get("fiche") == sid:
            return x.get("motif") or ""
    return None


def refusee_par_le_teneur(r, sid):
    """Dit si le teneur a écarté la fiche. ① RÔLE — lire la sortie du teneur. ② CONTEXTE D'APPEL — les cas.
    ③ ENTRÉE — le rendu de `soir`, l'identifiant. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : la ligne, ou
    « ». [rend: 1] ⑥ TRAITEMENT — ligne « FICHE <sid> REFUSEE » ou « FICHE <sid> MISE A PART ». ⑦ UNITÉ — —.
    ⑧ POURQUOI — les deux messages de `tenir_pour_de_vrai`. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — rend
    la main. [sort: non]"""
    return next((l.strip() for l in r["ot"].splitlines()
                 if re.search(r"FICHE %s (REFUSEE|MISE A PART)" % re.escape(sid), l)), "")


def poser_et_declarer(C, quelles, changer=None):
    """Pose les fiches et les déclare ; rend None, ou le motif d'un refus. ① RÔLE — le début commun des cas.
    ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — la copie, {identifiant : univers}, `changer` (voir `poser_les_fiches`).
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — `poser_les_fiches`, puis `declarer`
    pour chacune (le repère du soir s'y calcule). ⑦ UNITÉ — —. ⑧ POURQUOI — R-708 dans l'épreuve. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    poser_les_fiches(C.D, quelles, changer)
    for sid in quelles:
        code, dit = declarer(C.D, sid)
        if code:
            return "déclaration refusée pour %s : %s" % (sid, dit[-300:])
    return None


def cas_E0(C):
    """E0 — une déclaration SANS repère (case vide, forme d'avant le 10-12-2026) : les deux fiches neuves sont mises à
    part, nommées, et la fiche « composition » ne l'est plus pour son univers.
    ① RÔLE — A-1374 : « déclaration sans repère → stratégie mise à part, nommée ». ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : vrai si tenu, et le détail. [rend: 2]
    ⑥ TRAITEMENT — poser, déclarer, VIDER la case du repère de leurs lignes, soir ; exiger : détecteur 0 (C5 tourne), les
    deux fiches à part avec « CALIBRAGE IMPOSSIBLE » et « ne porte pas de repère », aucune pour « mnémonique » ;
    teneur `fiches_mises_a_part=2`. ⑦ UNITÉ — —. ⑧ POURQUOI — la garde stricte. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    refus = poser_et_declarer(C, UNIVERS)
    if refus:
        return False, refus
    entete, lignes = lire_les_declarations(C.D)
    for l in lignes:
        if l["fiche_id"] in UNIVERS:
            l["repere_du_soir"] = ""
    reecrire_les_declarations(C.D, entete, lignes)
    r = soir(C)
    m = {sid: a_part(r, sid) or "" for sid in UNIVERS}
    ok = (r["cd"] == 0 and all("CALIBRAGE IMPOSSIBLE" in x and "ne porte pas de repère" in x
                               and "mnémonique" not in x for x in m.values())
          and r["ct"] == 0 and r["pas"].get("fiches_mises_a_part") == "2")
    return ok, (r["cd"], r["ct"], m, r["pas"])


def cas_E1(C):
    """E1 — les deux fiches neuves (composition et univers écrit), déclarées par l'écrivain réel, passent le soir : le
    repère est calculé à la déclaration et LU le soir.
    ① RÔLE — causes 4 et 5 ensemble, comme au test d'arrivée. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — poser, déclarer, soir ; exiger : le
    repère déclaré de FIXE est AIR_LIQUIDE 2026-07-09, détecteur 0, aucune des deux à part, « repère du soir LU », un
    calibrage du module RSI2 portant les deux fiches, le groupe à 39 valeurs ; teneur 0, aucune écartée,
    `fiches_mises_a_part=0` ; le module absent de la table `ETALONS` écrite dans le détecteur (aucune ligne ajoutée).
    ⑦ UNITÉ — —. ⑧ POURQUOI — A-1372, A-1374. ⑨ CE QUI CLOCHE — la séance réelle n'a aucun signal RSI2 (voir E3).
    ⑩ EFFET — la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    refus = poser_et_declarer(C, UNIVERS)
    if refus:
        return False, refus
    rep = json.loads(repere_declare(C.D, FIXE) or "null") if (repere_declare(C.D, FIXE) or "").startswith("{") else None
    r = soir(C)
    cal = [x for x in r["sig"].get("calibrages") or [] if x.get("module", "").startswith(MODULE)]
    code_du_detecteur = open(os.path.join(C.D, DET), encoding="utf-8").read()
    table_ecrite = code_du_detecteur[code_du_detecteur.index("ETALONS = {"):]
    table_ecrite = table_ecrite[:table_ecrite.index("\n}\n")]
    ok = (rep is not None and (rep["valeur"], rep["date"]) == ("AIR_LIQUIDE", "2026-07-09") and r["cd"] == 0
          and a_part(r, FIXE) is None and a_part(r, COMPO) is None and "repère du soir LU" in r["od"]
          and len(cal) == 1 and sorted(cal[0].get("fiches", [])) == sorted(UNIVERS)
          and re.search(r"fiches suivies : %s, %s .* 39 valeur\(s\)" % (COMPO, FIXE), r["od"]) is not None
          and r["ct"] == 0 and not refusee_par_le_teneur(r, FIXE) and not refusee_par_le_teneur(r, COMPO)
          and r["pas"].get("fiches_mises_a_part") == "0" and MODULE not in table_ecrite)
    return ok, (rep, r["cd"], r["ct"], r["pas"], cal, r["od"][-600:])


def cas_E2(C):
    """E2 — la fiche « COMPOSITION DU JOUR » seule passe le détecteur et le teneur (cause 4 isolée).
    ① RÔLE — que la cause 4 ne soit pas cachée par l'autre fiche. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — poser COMPO seule, déclarer (le repère
    se calcule sur la composition), soir ; exiger détecteur 0 sans mise à part, groupe à 39 valeurs, teneur 0 sans
    refus, `fiches_mises_a_part=0`. ⑦ UNITÉ — —. ⑧ POURQUOI — cause 4. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — la copie.
    ⑪ TERMINAISON — bornée. [sort: non]"""
    refus = poser_et_declarer(C, {COMPO: UNIVERS[COMPO]})
    if refus:
        return False, refus
    r = soir(C)
    ok = (r["cd"] == 0 and a_part(r, COMPO) is None
          and re.search(r"fiches suivies : %s .* 39 valeur\(s\)" % COMPO, r["od"]) is not None
          and r["ct"] == 0 and not refusee_par_le_teneur(r, COMPO) and r["pas"].get("fiches_mises_a_part") == "0")
    return ok, (repere_declare(C.D, COMPO), r["cd"], r["ct"], r["pas"], a_part(r, COMPO))


def couper_le_maitre(D, jusqu_au):
    """Coupe le cours maître de la copie après une date. ① RÔLE — fabriquer un soir passé. ② CONTEXTE D'APPEL — E3.
    ③ ENTRÉE — `D`, la date. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune. [rend: rien] ⑥ TRAITEMENT — garder
    l'en-tête et les lignes dont la date (2e colonne) ≤ la date. ⑦ UNITÉ — AAAA-MM-JJ. ⑧ POURQUOI — la séance réelle
    du 2026-12-09 n'a aucun signal RSI2. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — réécrit le cours maître DE LA COPIE.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    p = os.path.join(D, "donnees", "cours_maitre.csv")
    lignes = open(p, encoding="utf-8").read().splitlines(True)
    open(p, "w", encoding="utf-8").write(lignes[0] + "".join(x for x in lignes[1:] if x.split(",")[1] <= jusqu_au))


def relever_au_maitre(D, valeur, date):
    """Relève de 20 % la clôture et le plus haut d'une valeur à une date, au cours maître de la copie ; rend le nombre
    de lignes touchées. ① RÔLE — effacer un signal RSI(2) ce jour-là. ② CONTEXTE D'APPEL — G2, G4. ③ ENTRÉE — `D`, la
    clé de la valeur (« AIR_LIQUIDE »), la date. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1]
    ⑥ TRAITEMENT — nom du maître en majuscules, espaces → « _ », comparé à la clé. ⑦ UNITÉ — euros. ⑧ POURQUOI — le
    maître écrit « AIR LIQUIDE ». ⑨ CE QUI CLOCHE — —. ⑩ EFFET — réécrit le maître DE LA COPIE. ⑪ TERMINAISON — rend la
    main. [sort: non]"""
    p = os.path.join(D, "donnees", "cours_maitre.csv")
    with open(p, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f)
        entete, lignes = lecteur.fieldnames, list(lecteur)
    touchees = 0
    for l in lignes:
        if l["date"] == date and l["valeur"].upper().replace(" ", "_") == valeur:
            l["close"] = "%.4f" % (float(l["close"]) * 1.2)
            l["high"] = "%.4f" % max(float(l["high"]), float(l["close"]))
            touchees += 1
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=entete, lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)
    return touchees


def cas_E3(C):
    """E3 — un soir AVEC signaux : chaque signal va aux seules fiches dont l'univers porte la valeur.
    ① RÔLE — l'attribution de bout en bout (détecteur → teneur), L'OREAL compris (une des huit valeurs que la table du
    teneur ignorait). ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — le cours maître a la
    séance SEANCE_A_SIGNAUX. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — poser, déclarer, couper le maître à
    SEANCE_A_SIGNAUX, soir ; exiger : ACCOR nommé pour COMPO seule, L'OREAL pour les deux, teneur 0 et des positions pour
    les deux fiches. ⑦ UNITÉ — —. ⑧ POURQUOI — vraies lignes du ⑧ de l'en-tête. ⑨ CE QUI CLOCHE — un jeton par
    stratégie. ⑩ EFFET — la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    refus = poser_et_declarer(C, UNIVERS)
    if refus:
        return False, refus
    couper_le_maitre(C.D, SEANCE_A_SIGNAUX)
    r = soir(C)
    nommees = {s["valeur"]: sorted(s.get("fiches") or []) for s in r["sig"].get("signaux") or []}
    strategies = {p.get("strategie") for p in r["pos"]}
    ok = (r["cd"] == 0 and r["sig"].get("seance") == SEANCE_A_SIGNAUX and nommees.get("ACCOR") == [COMPO]
          and nommees.get("L'OREAL") == sorted(UNIVERS) and r["ct"] == 0 and {FIXE, COMPO} <= strategies)
    return ok, (r["cd"], r["ct"], nommees, sorted(strategies - {None}), r["ot"][-400:])


def cas_G1(C):
    """G1 — le module ne rend aucun signal sur le témoin : la déclaration porte « AUCUN — … », la fiche est mise à part.
    ① RÔLE — un repère qui ne se calcule pas s'écrit, et le soir le refuse. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la
    copie. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — FIXE au seuil 0,0001 (aucun
    RSI(2) n'y descend), déclarer, soir ; exiger la case « AUCUN — … », la mise à part « CALIBRAGE IMPOSSIBLE » qui
    recopie « AUCUN ». ⑦ UNITÉ — —. ⑧ POURQUOI — A-1374. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — la copie.
    ⑪ TERMINAISON — bornée. [sort: non]"""
    regl = dict(REGLAGES, seuil=0.0001)
    refus = poser_et_declarer(C, {FIXE: UNIVERS[FIXE]}, {"reglages_signal": json.dumps(regl)})
    if refus:
        return False, refus
    texte = repere_declare(C.D, FIXE) or ""
    r = soir(C)
    m = a_part(r, FIXE) or ""
    return (texte.startswith("AUCUN") and "CALIBRAGE IMPOSSIBLE" in m and "AUCUN" in m), (texte, r["cd"], m)


def cas_G2(C):
    """G2 — les cours du soir ne reproduisent plus le repère déclaré : la fiche est mise à part (« EN ÉCHEC »).
    ① RÔLE — le calibrage rejoue le repère LU. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie. ④ CONDITIONS
    D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — poser, déclarer FIXE ; relever la valeur du repère
    à sa date au maître (`relever_au_maitre`) ; soir ; exiger « CALIBRAGE EN ÉCHEC » et « n'est pas retrouvé ».
    ⑦ UNITÉ — euros. ⑧ POURQUOI — R-720. ⑨ CE QUI CLOCHE — mesuré : AIR_LIQUIDE 2026-07-09. ⑩ EFFET — la copie.
    ⑪ TERMINAISON — bornée. [sort: non]"""
    refus = poser_et_declarer(C, {FIXE: UNIVERS[FIXE]})
    if refus:
        return False, refus
    rep = json.loads(repere_declare(C.D, FIXE))
    if relever_au_maitre(C.D, rep["valeur"], rep["date"]) != 1:
        return False, ("ligne du repère introuvable au maître", rep)
    r = soir(C)
    m = a_part(r, FIXE) or ""
    return (r["cd"] in (0, 1) and "CALIBRAGE EN ÉCHEC" in m and "n'est pas retrouvé" in m), (rep, r["cd"], m)


def cas_G3(C):
    """G3 — une fiche neuve SANS déclaration datée : pas de repère, mise à part.
    ① RÔLE — pas de repère sans déclaration (R-505 ①, A-1374). ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — poser FIXE sans la déclarer, soir ;
    exiger « CALIBRAGE IMPOSSIBLE » et « aucune déclaration datée », `fiches_mises_a_part=1`. ⑦ UNITÉ — —.
    ⑧ POURQUOI — la garde ne s'affaiblit pas. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — la copie. ⑪ TERMINAISON — bornée.
    [sort: non]"""
    poser_les_fiches(C.D, {FIXE: UNIVERS[FIXE]})
    r = soir(C)
    m = a_part(r, FIXE) or ""
    return ("CALIBRAGE IMPOSSIBLE" in m and "aucune déclaration datée" in m and r["cd"] == 0
            and r["pas"].get("fiches_mises_a_part") == "1"), (r["cd"], m, r["pas"])


def cas_G4(C):
    """G4 — deux fiches du même module, deux repères : celui de la SECONDE fiche du groupe n'est plus retrouvé, le groupe
    est mis à part en nommant cette fiche.
    ① RÔLE — chaque fiche a son repère, chacun est exigé. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie.
    ④ CONDITIONS D'ENTRÉE — les deux repères diffèrent (mesuré : COMPO VEOLIA 2026-07-10, FIXE AIR_LIQUIDE 2026-07-09) ;
    sinon NON JUGÉ, rouge. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — poser, déclarer les deux, relever au maître
    la valeur du repère de FIXE (seconde du groupe, l'univers le plus grand passe d'abord) ; soir ; exiger « CALIBRAGE
    EN ÉCHEC » et « de la fiche NEUVE-SOIR-FIXE » pour les deux. ⑦ UNITÉ — —. ⑧ POURQUOI — sans ce contrôle, seul le
    premier repère serait rejoué. ⑨ CE QUI CLOCHE — le groupe entier est mis à part. ⑩ EFFET — la copie.
    ⑪ TERMINAISON — bornée. [sort: non]"""
    refus = poser_et_declarer(C, UNIVERS)
    if refus:
        return False, refus
    rf, rc = json.loads(repere_declare(C.D, FIXE)), json.loads(repere_declare(C.D, COMPO))
    if (rf["valeur"], rf["date"]) == (rc["valeur"], rc["date"]):
        return False, ("NON JUGÉ : repères identiques", rf, rc)
    if relever_au_maitre(C.D, rf["valeur"], rf["date"]) != 1:
        return False, ("ligne du repère introuvable au maître", rf)
    r = soir(C)
    m = {sid: a_part(r, sid) or "" for sid in UNIVERS}
    return all("CALIBRAGE EN ÉCHEC" in x and "de la fiche %s" % FIXE in x for x in m.values()), (rf, rc, m)


def cas_G5(C):
    """G5 — le mot mêlé à des codes (« COMPOSITION DU JOUR,AI ») reste refusé au soir, par le détecteur et le teneur.
    ① RÔLE — le soir n'accepte que ce que la moulinette accepte (le mot SEUL, A-780). ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — poser une fiche
    à cet univers, soir ; exiger le refus « s'écrit SEUL » des deux côtés. ⑦ UNITÉ — —. ⑧ POURQUOI —
    `est_la_composition_du_jour`. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    poser_les_fiches(C.D, {COMPO: "COMPOSITION DU JOUR,AI"})
    r = soir(C)
    m = a_part(r, COMPO) or ""
    t = refusee_par_le_teneur(r, COMPO)
    return ("s'écrit SEUL" in m and "s'écrit SEUL" in t), (r["cd"], m, t)


def cas_G6(C):
    """G6 — LE REPÈRE GLISSE (l'enveloppe du superviseur) : le fichier qu'un module charge par chemin change après la
    déclaration ; un repère recalculé glisserait (2026-07-09 → 2026-07-08), le repère DÉCLARÉ n'est plus reproduit : la
    fiche est mise à part.
    ① RÔLE — prouver que le repère est lu tel quel, jamais recalculé. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — écrire l'enveloppe et son réglage
    (DECALAGE = 0), poser et déclarer FIXE au module enveloppe ; passer DECALAGE à 1 ; RECALCULER le repère pour MESURER
    le glissement (sans glissement le cas ne prouve rien : rouge, « NON JUGÉ ») ; soir ; exiger « CALIBRAGE EN ÉCHEC » sur
    la date déclarée. ⑦ UNITÉ — —. ⑧ POURQUOI — superviseur R-759 du 10-12-2026 ; A-1374. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    open(os.path.join(C.D, ENVELOPPE), "w", encoding="utf-8").write(TEXTE_ENVELOPPE)
    reglage = os.path.join(C.D, REGLAGE_ENVELOPPE)
    open(reglage, "w", encoding="utf-8").write('"""Réglage de l\'enveloppe de l\'épreuve."""\nDECALAGE = 0\n')
    refus = poser_et_declarer(C, {FIXE: UNIVERS[FIXE]}, {"module_signal": ENVELOPPE,
                                                         "fonction_signal": "signaux_enveloppe"})
    if refus:
        return False, refus
    avant = json.loads(repere_declare(C.D, FIXE))
    open(reglage, "w", encoding="utf-8").write('"""Réglage de l\'enveloppe de l\'épreuve."""\nDECALAGE = 1\n')
    apres = recalculer_le_repere(C, FIXE)
    if not apres.startswith("{") or json.loads(apres)["date"] == avant["date"]:
        return False, ("NON JUGÉ : aucun glissement mesuré", avant, apres)
    r = soir(C)
    m = a_part(r, FIXE) or ""
    return ("CALIBRAGE EN ÉCHEC" in m and avant["date"] in m), (avant, apres, r["cd"], m)


def cas_D1(C):
    """D1 — le fichier des déclarations à l'ANCIEN en-tête (sans la case du repère, état d'un commit d'avant le
    10-12-2026) se lit encore ; sa case se lit vide.
    ① RÔLE — `declaration_engagee` et la porte du juge relisent des états anciens du fichier. ② CONTEXTE D'APPEL —
    `main`. ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — réécrire
    le fichier de la copie à l'en-tête DECLARATION_DATEE_AVANT_LE_REPERE (vraies lignes d'IND-001-RETEST, R-732) ; lire par
    `declarations_du_fichier` dans un processus neuf ; exiger le même nombre de lignes et la case vide. ⑦ UNITÉ — —.
    ⑧ POURQUOI — A-1374 ouvre le contrat pour une case ; le passé reste lisible. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — la
    copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    entete, lignes = lire_les_declarations(C.D)
    reecrire_les_declarations(C.D, [c for c in entete if c != "repere_du_soir"], lignes)
    code, dit, _p = lancer(C.D, ["-c", (
        "import sys; sys.path.insert(0, 'programmes'); import CONTRATS_DES_FICHIERS as C\n"
        "l = C.declarations_du_fichier('.')\n"
        "print('LU %d %s' % (len(l), all(x['repere_du_soir'] == '' for x in l)))")])
    return ("LU %d True" % len(lignes)) in dit, (code, len(lignes), dit[-300:])


def lire_un_temoin(C, chemin, sha):
    """Rend les octets d'un témoin figé de la copie, après contrôle de son sha256 ; lève ValueError sinon.
    ① RÔLE — remplacer `git show` (la copie GitHub n'a pas l'histoire). ② CONTEXTE D'APPEL — D2, `rejouer`.
    ③ ENTRÉE — la copie, le chemin relatif, le sha256 attendu (64 hexadécimaux). ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : des octets. [rend: 1] ⑥ TRAITEMENT — lire, hacher, comparer. ⑦ UNITÉ — octets.
    ⑧ POURQUOI — passage GitHub 48555721947 : « git show » rendait 128 ; un témoin retouché ne doit pas passer en
    silence. ⑨ CE QUI CLOCHE — le sha prouve l'identité au témoin figé le 10-12-2026, pas au commit : la correspondance
    au commit a été mesurée une fois (commandes écrites au-dessus des constantes). ⑩ EFFET — lit un fichier.
    ⑪ TERMINAISON — rend la main ; lève OSError ou ValueError. [sort: non]"""
    import hashlib
    with open(os.path.join(C.D, chemin), "rb") as f:
        octets = f.read()
    if hashlib.sha256(octets).hexdigest() != sha:
        raise ValueError("témoin %s retouché : sha256 %s, figé %s" % (chemin, hashlib.sha256(octets).hexdigest(), sha))
    return octets


def cas_D2(C):
    """D2 — les empreintes des déclarations déjà écrites NE CHANGENT PAS : chaque ligne d'avant la case du repère se
    réécrit à l'octet comme avant (R-727 ; superviseur R-759 du 10-12-2026 sur 3be37c850).
    ① RÔLE — protéger l'empreinte de la déclaration (`empreinte_de_la_declaration`, sha256 de la ligne CSV). ② CONTEXTE
    D'APPEL — `main`. ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — la copie porte TEMOIN_DECLARATIONS au sha256 figé.
    ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — lire le témoin figé (le fichier tel que main le portait au commit
    8d00d06a1, avant la case ; sha256 contrôlé) et écrire chaque ligne sur SON en-tête par `csv.DictWriter` (l'écriture
    d'alors, écrite ici sans le programme) ; dans la copie, `ligne_csv_de_la_declaration` des mêmes lignes lues par
    `declarations_du_fichier` ; exiger les mêmes octets, ligne à ligne. ⑦ UNITÉ — octets. ⑧ POURQUOI — mesuré par le
    superviseur : avant la réparation, 770d988554b4c681 devenait 4eecfda9f2bbaa90. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit.
    ⑪ TERMINAISON — bornée ; lève si le témoin manque ou a changé. [sort: non]"""
    import io
    vieux = lire_un_temoin(C, TEMOIN_DECLARATIONS, SHA_TEMOIN_DECLARATIONS).decode("utf-8")
    lecteur = csv.DictReader(io.StringIO(vieux))
    attendues = []
    for l in lecteur:
        b = io.StringIO()
        csv.DictWriter(b, fieldnames=lecteur.fieldnames, lineterminator="\n").writerow(l)
        attendues.append(b.getvalue())
    code, dit, _p = lancer(C.D, ["-c", (
        "import sys, json; sys.path.insert(0, 'programmes'); import CONTRATS_DES_FICHIERS as C, DECLARER_UNE_STRATEGIE as D\n"
        "print('LIGNES ' + json.dumps([D.ligne_csv_de_la_declaration(l).decode('utf-8') "
        "for l in C.declarations_du_fichier('.')][:%d]))") % len(attendues)])
    m = [l for l in dit.splitlines() if l.startswith("LIGNES ")]
    lues = json.loads(m[-1][len("LIGNES "):]) if m else None
    return bool(attendues) and lues == attendues, (len(attendues), code, dit[-200:] if lues is None else
                                                   [i for i, (x, y) in enumerate(zip(attendues, lues)) if x != y])


def rejouer(C, extra_signal=False, univers=None):
    """Rejoue la vraie décision A-801 dans la copie ; rend (code, sortie, valeur nommée par la décision).
    ① RÔLE — éprouver `rejouer_la_decision`. ② CONTEXTE D'APPEL — K1 à K3. ③ ENTRÉE — la copie ; `extra_signal` :
    ajouter un signal sur une valeur inconnue du référentiel ; `univers` : remplacer l'univers de la fiche de la
    décision, ou None. ④ CONDITIONS D'ENTRÉE — la copie porte TEMOIN_SIGNAUX_A801 au sha256 figé. ⑤ SORTIE — TROIS
    valeurs. [rend: 3] ⑥ TRAITEMENT — lire la décision au contrat de la copie ; exiger que sa trace soit celle du témoin
    figé, puis lire ses signaux dans le témoin (`lire_un_temoin` : une copie GitHub n'a pas l'histoire git) ; un processus neuf dans la copie remplace `signaux_du_soir` (et, si demandé,
    `fiche_de_la_decision`), appelle `rejouer_la_decision` et écrit « TRADES n valeurs » ou « IMPOSSIBLE motif ».
    ⑦ UNITÉ — —. ⑧ POURQUOI — le vrai chemin du rejeu, sur une vraie décision (R-732). ⑨ CE QUI CLOCHE — deux fonctions
    remplacées. ⑩ EFFET — écrit un fichier à côté de la copie. ⑪ TERMINAISON — bornée ; lève si le témoin manque ou a changé.
    [sort: non]"""
    tete = ("import sys, json; sys.path.insert(0, 'programmes')\n"
            "import CONTRATS_DES_FICHIERS as C; import CORRIGER_LES_COMPTES_UN_JETON as K\n"
            "d = C.CORRECTIONS_UN_JETON_DECIDEES[0]\n")
    _c, dit, _p = lancer(C.D, ["-c", tete + "print('TRACE ' + d['signaux_du_soir'] + ' ' + "
                                             "d['valeur_nommee_par_la_decision'])\n"])
    trace, nommee = [l for l in dit.splitlines() if l.startswith("TRACE ")][-1].split()[1:3]
    if trace != TRACE_DU_TEMOIN_A801:
        raise ValueError("la décision nomme %s, le témoin figé est %s" % (trace, TRACE_DU_TEMOIN_A801))
    sig = json.loads(lire_un_temoin(C, TEMOIN_SIGNAUX_A801, SHA_TEMOIN_SIGNAUX_A801).decode("utf-8"))
    if extra_signal:
        sig["signaux"] = list(sig["signaux"]) + [{"valeur": "VALEUR_INCONNUE_DE_L_EPREUVE",
                                                   "date_signal": sig["seance"], "cmf": 0.0, "cci": -150.0,
                                                   "close": 10.0}]
    f = os.path.join(os.path.dirname(C.D), "signaux_de_la_decision.json")
    json.dump(sig, open(f, "w", encoding="utf-8"))
    code = tete + "K.signaux_du_soir = lambda r, t: json.load(open(%r, encoding='utf-8'))\n" % f
    if univers is not None:
        code += ("_vraie = K.fiche_de_la_decision\n"
                 "K.fiche_de_la_decision = lambda r, d: dict(_vraie(r, d), univers=%r)\n" % univers)
    code += ("try:\n    t, _i, _o = K.rejouer_la_decision('.', d)\n"
             "    print('TRADES %d %s' % (len(t), ','.join(sorted({x['valeur'] for x in t}))))\n"
             "except K.CalculImpossible as e:\n    print('IMPOSSIBLE ' + str(e))\n")
    c, dit, _p = lancer(C.D, ["-c", code])
    return c, dit, nommee


def cas_K1(C):
    """K1 — le rejeu d'une décision ne perd plus en silence un signal sans mnémonique : il s'arrête et le dit.
    ① RÔLE — la correction des comptes un jeton. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie. ④ CONDITIONS
    D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — `rejouer` avec un signal en plus sur une valeur
    inconnue ; exiger « IMPOSSIBLE » et « sans mnémonique ». ⑦ UNITÉ — —. ⑧ POURQUOI — superviseur R-759 du 10-12-2026.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    c, dit, _n = rejouer(C, extra_signal=True)
    return ("IMPOSSIBLE" in dit and "sans mnémonique" in dit), (c, dit[-300:])


def cas_K2(C):
    """K2 — le rejeu lit l'univers par les fonctions de la moulinette : la fiche de la décision passée en
    « COMPOSITION DU JOUR » reçoit encore son remplacement.
    ① RÔLE — R-708 dans le rejeu. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — `rejouer` avec l'univers « COMPOSITION DU JOUR » ; exiger
    « TRADES » portant la valeur nommée par la décision (EIFFAGE). ⑦ UNITÉ — —. ⑧ POURQUOI — l'ancienne découpe à la
    virgule ne connaissait pas le mot. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    c, dit, nommee = rejouer(C, univers="COMPOSITION DU JOUR")
    m = [l for l in dit.splitlines() if l.startswith("TRADES ")]
    return bool(m) and nommee in m[-1], (c, nommee, dit[-300:])


def cas_K3(C):
    """K3 — témoin : la vraie décision, inchangée, se rejoue et porte la valeur qu'elle nomme.
    ① RÔLE — que K1 et K2 ne cassent pas le cas réel. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — `rejouer` sans geste. ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-732. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    c, dit, nommee = rejouer(C)
    m = [l for l in dit.splitlines() if l.startswith("TRADES ")]
    return bool(m) and nommee in m[-1], (c, nommee, dit[-300:])


CAS = {"E0": cas_E0, "E1": cas_E1, "E2": cas_E2, "E3": cas_E3, "G1": cas_G1, "G2": cas_G2, "G3": cas_G3,
       "G4": cas_G4, "G5": cas_G5, "G6": cas_G6, "D1": cas_D1, "D2": cas_D2, "K1": cas_K1, "K2": cas_K2, "K3": cas_K3}


def jouer_un_cas(C, nom):
    """Remet la copie et joue un cas ; rend (tenu, détail). ① RÔLE — isoler. ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — la copie, le nom. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT —
    remettre, jouer ; une exception est un échec dit. ⑦ UNITÉ — —. ⑧ POURQUOI — un cas qui plante ne passe pas.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
    C.remettre()
    try:
        return CAS[nom](C)
    except Exception as e:  # noqa: BLE001 — un cas qui lève est rouge, avec sa cause
        return False, "%s : %s" % (type(e).__name__, e)


def saboter(C, fichier, avant, apres):
    """Applique un sabotage dans la copie et le commite ; rend vrai s'il s'applique une fois exactement.
    ① RÔLE — retirer une partie de la réparation. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie, le fichier, le
    texte exact, le remplacement. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT —
    remplacer une occurrence, commiter (pour que `remettre` garde le sabotage). ⑦ UNITÉ — —. ⑧ POURQUOI — un sabotage
    qui ne s'applique pas ne prouve rien (S23 d'A-956 ⑥). ⑨ CE QUI CLOCHE — —. ⑩ EFFET — la copie.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    p = os.path.join(C.D, fichier)
    t = open(p, encoding="utf-8").read()
    if t.count(avant) != 1:
        return False
    open(p, "w", encoding="utf-8").write(t.replace(avant, apres, 1))
    C.git("commit", "-qam", "sabotage")
    return True


def main(argv):
    """Joue les cas, puis, avec --saboter, chaque sabotage ; rend le code de sortie.
    ① RÔLE — l'épreuve entière. ② CONTEXTE D'APPEL — la ligne de commande. ③ ENTRÉE — `argv`. ④ CONDITIONS
    D'ENTRÉE — voir l'en-tête. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — copier, jouer les cas,
    dire chacun ; avec --saboter, pour chaque sabotage : l'appliquer, jouer ses cas visés, exiger au moins un rouge,
    revenir au commit de départ. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — les sabotages ne jouent que
    leurs cas visés, pas tous. ⑩ EFFET — dossier temporaire, effacé. ⑪ TERMINAISON — bornée. [sort: oui — code]"""
    args = [a for a in argv[1:] if not a.startswith("--")]
    if len(args) != 1 or not os.path.isdir(os.path.join(args[0], "programmes")) or any(
            a not in ("--saboter",) for a in argv[1:] if a.startswith("--")):
        print("NON JUGÉ — usage : %s <racine> [--saboter]" % os.path.basename(argv[0]))
        return 2
    base = tempfile.mkdtemp(prefix="soir_sans_ligne_")
    try:
        try:
            C = Copie(os.path.abspath(args[0]), base)
        except (OSError, subprocess.CalledProcessError, shutil.Error) as e:
            print("NON JUGÉ — copie impossible : %s" % e)
            return 2
        depart = C.git("rev-parse", "HEAD").strip()
        rouges = 0
        for nom in CAS:
            ok, detail = jouer_un_cas(C, nom)
            print("%s %s%s" % ("OK " if ok else "KO ", nom, "" if ok else " — %r" % (detail,)), flush=True)
            rouges += not ok
        if "--saboter" in argv:
            for nom, (fichier, avant, apres, vises) in SABOTAGES.items():
                C.git("reset", "-q", "--hard", depart)
                if not saboter(C, fichier, avant, apres):
                    print("SABOTAGE %s : NE S'APPLIQUE PAS (texte absent ou multiple)" % nom)
                    rouges += 1
                    continue
                verts = [v for v in vises if jouer_un_cas(C, v)[0]]
                mord = len(verts) < len(vises)
                print("SABOTAGE %s : %s (cas visés %s, restés verts %s)" % (nom, "MORD" if mord else "NE MORD PAS",
                                                                           ",".join(vises), ",".join(verts) or "aucun"),
                      flush=True)
                rouges += not mord
            C.git("reset", "-q", "--hard", depart)
        print("VERDICT : %s" % ("TOUT TIENT" if not rouges else "%d ROUGE(S)" % rouges))
        return 1 if rouges else 0
    finally:
        shutil.rmtree(base, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
