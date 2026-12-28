#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_JUGE_QUAND_JOUER_Mer_02-12-2026.py — Mer 02-12-2026 (Paris). Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. A-1163 ① (décision déléguée au Chat le 02-12-2026 à 18h24) : rendre JUGEABLE une version retenue par
la moulinette dont le réglage « quand jouer » n'est pas « toujours ». Avant la réparation, l'enchaîneur ajoutait au
registre de la copie la fiche de la version sans son `quand_jouer` (le registre n'a pas cette colonne), et le juge
refusait à voix haute : « les réglages de la fiche … ne sont pas ceux que ② a joués : empreinte f22b…, ② a joué 2ab9… »
(mesure de l'agent QUAND, 02-12-2026). La réparation choisie : le juge lit `quand_jouer` dans la COMBINATOIRE DE LA
CHAÎNE pour une fiche MARQUÉE (marque de moulinette, A-921), sans colonne nouvelle au registre. Le juge doit alors
jouer la version sur les 30 % AVEC ce même réglage : une version « BAISSE_CALME » jugée comme « toujours » serait une
autre stratégie que celle qui a été choisie.

Ce programme fabrique une COPIE JETABLE du dépôt (sans .git, sous /dev/shm), y ajoute une fiche FICTIVE (signal tiré au
hasard à graine parmi les séances gagnantes — talent planté depuis le 10-12-2026, voir TEXTE_DU_MODULE —, module écrit
dans la copie seulement ; la ligne de départ est la VRAIE dernière ligne de
C5E10-QA-V1 du registre, R-732), un tableau de réglages « validé » FICTIF (quand_jouer = « toujours » et BAISSE_CALME :
deux valeurs, douze versions avec les sœurs), abaisse le seuil du GAIN du tri DANS LA COPIE (les conditions de LOI
E4-2 et E4-3 restent entières : c'est le talent planté qui les passe, pas le seuil), puis passe la chaîne
officielle ⓪ ① ② ③ ④ par programmes/ENCHAINER_LA_MOULINETTE.py, sur le fichier maître (2024 et après, jamais avant :
option « --cours-du-maitre »).

ÉPREUVES (chacune VERTE ou ROUGE, affichée) :
  Q1 la chaîne ⓪ ① ② ③ tient (codes 0), la combinatoire porte « toujours » et BAISSE_CALME, et la version
     BAISSE_CALME est retenue par le tri.
  Q2 le juge rend un verdict : l'étape juger rend 0 (avant la réparation : 1, refus d'empreinte).
  Q3 le juge DIT le réglage lu : la ligne « QUAND JOUER (A-1163) … BAISSE_CALME … » est dans sa sortie.
  Q4 le juge a JOUÉ avec ce réglage : le nombre d'opérations qu'il annonce sur la partie de réglage (les 70 % moins la
     bande, seuls lus à l'étape ④ depuis le 18-12-2026) est celui que
     `JUGE_DES_STRATEGIES.jouer` rend avec le découpage du jour même (`decoupage_pour_la_fiche`) et quand_jouer =
     BAISSE_CALME, et il DIFFÈRE de celui rendu sous « toujours » (sinon l'épreuve ne distinguerait rien).
  Q5 la fiche marquée portant déjà un AUTRE réglage que sa chaîne (HAUSSE_CALME contre BAISSE_CALME) fait lever
     `Impossible` (code 2) : aucun des deux n'est choisi en silence ; sous un identifiant absent de la combinatoire,
     la fonction rend None (la porte du juge refuse alors seule, motif « absente du tri »).
  Q6 CAS TIRÉ D'UNE VRAIE LIGNE : la dernière ligne réelle de C5E10-QA-V1 (non marquée) rend `None` à
     `VERIFIER_LA_CHAINE.quand_jouer_de_la_chaine` : une fiche non marquée n'est pas touchée.
SABOTAGES (« --saboter », une passe chacun) : ① la lecture du réglage est retirée du juge (l'ancien comportement : rien n'est
recopié) ; Q2, Q3 et Q4 DOIVENT rougir ; ② la moulinette coupée à 45 % des séances ; Q4 DOIT rougir ; s'ils restent verts, l'épreuve est une décoration et le code est 1.

① RÔLE — Éprouver de bout en bout la réparation d'A-1163 ①.
② CONTEXTE D'APPEL — À la main, ou par la certification : `python3 -B tests/EPREUVES_DU_JUGE_QUAND_JOUER_Mer_02-12-2026.py
  <racine> [--saboter]`.
③ ENTRÉE — `<racine>` : un clone ou worktree (jamais modifié) ; `--saboter` : voir plus haut.
④ CONDITIONS D'ENTRÉE — /dev/shm (ou le dossier temporaire) a la place d'une copie du dépôt sans .git.
⑤ SORTIE — UNE valeur, le code : 0 toutes vertes (sous --saboter : le sabotage a fait rougir Q2, Q3 et Q4) · 1 une
  rouge · 2 l'épreuve n'a pas pu tourner. [rend: 1]
⑥ TRAITEMENT — `copier`, `fabriquer`, `chaine`, puis les épreuves ; la copie est effacée à la fin.
⑦ UNITÉ — euros simulés (100 000 € par opération) ; secondes (délais).
⑧ POURQUOI — R-731 (boucle d'épreuves avec sabotage) ; R-732 (un cas tiré d'une vraie ligne) ; A-1163.
⑨ CE QUI CLOCHE — ① La mention « Jean-Luc le … » du tableau de réglages est FICTIVE (copie jetable). ② Le seuil du GAIN
  du tri est abaissé dans la copie (les conditions de LOI E4-2 et E4-3 ne le sont pas ; le talent planté les passe,
  10-12-2026) : le tri n'est pas éprouvé ici. ③ Le découpage des types de marché lit l'indice depuis 2000
  (c'est ainsi que le juge le calcule, `decoupage_pour_la_fiche`) ; aucune stratégie n'est jouée avant 2024. ④ Une
  seule valeur de quand_jouer (BAISSE_CALME) est éprouvée ; les mélanges (« HAUSSE+BAISSE ») ne le sont pas ici.
⑩ EFFET — Écrit sous le dossier de travail seulement, effacé à la fin.
⑪ TERMINAISON — Chaque programme lancé est borné (580 s). [sort: oui — code]
"""

# LA GARDE DE « JOUER » (lot P, ligne E3-SUR-GITHUB ; posée à la réunion 2 du 03-12-2026) : l'enchaîneur refuse l'étape
# « jouer » hors de GitHub sans exception DITE AVEC SA RAISON (A-835 : « chaque exception se dit avec sa raison »). Cette
# épreuve la pose pour tout son processus et ses enfants, ici ET sur GitHub (elle retire, ou peut retirer, GITHUB_* de
# l'environnement de l'enchaîneur). Le NOM de la variable est lu dans l'enchaîneur, jamais recopié (R-708) ; introuvable,
# l'épreuve s'arrête au chargement (R-734).
import os as _os_garde, re as _re_garde  # noqa: E402
_os_garde.environ[_re_garde.search(r'^VARIABLE_D_EXCEPTION = "([A-Z_]+)"', open(_os_garde.path.join(
    _os_garde.path.dirname(_os_garde.path.abspath(__file__)), "..", "programmes", "ENCHAINER_LA_MOULINETTE.py"),
    encoding="utf-8").read(), _re_garde.M).group(1)] = "épreuve du juge « quand jouer » : fiche d'épreuve, copie jetable (lot P, réunion 2)"
import csv
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "outils"))
import PREPARER_UNE_CHAINE_D_EPREUVE as OUTIL  # noqa: E402 — réunion 3, l'outil commun de l'enchaîneur
# LE CHEMIN DU REGISTRE DES STRATÉGIES SE LIT AU CONTRAT, jamais recopié ici (R-708 : deux écritures d'une même chose
# divergent toujours ; garde-fou G1 de tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py, réparé le
# 21-12-2026). Le contrat du dépôt de cette épreuve est chargé sous un nom propre, sans toucher sys.path ni
# sys.modules : un `import CONTRATS_DES_FICHIERS` fait plus loin depuis une copie reste celui de la copie.
import importlib.util as _iu_du_registre  # noqa: E402
_spec_du_registre = _iu_du_registre.spec_from_file_location("_contrat_du_registre", os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "programmes", "CONTRATS_DES_FICHIERS.py"))
_contrat_du_registre = _iu_du_registre.module_from_spec(_spec_du_registre)
_spec_du_registre.loader.exec_module(_contrat_du_registre)

SID, ESSAI = "FICT-JQUAND", "E01"
MODELE = "C5E10-QA-V1"                       # la vraie ligne qui sert de modèle (R-732)
QUAND = "BAISSE_CALME"
REG = _contrat_du_registre.REGISTRE_DES_STRATEGIES      # « donnees/<nom du registre> », lu au contrat
MODULE = "programmes/SIGNAL_FACTICE_DE_JQUAND.py"
UNIVERS = "AI,BNP,MC,OR,SAN,TTE"
PERIODE = "2024-01-02 -> 2026-10-30"
# LE TABLEAU DES RÉGLAGES DE LA FICHE FICTIVE (paramètre, valeur de la fiche, valeurs à essayer, unité), avant les sœurs
# qu'ajoute `OUTIL.tableau_avec_les_soeurs` : écrit par `fabriquer`, LU par tests/EPREUVES_DU_SIGNAL_FACTICE_DE_JQUAND
# (R-708 : une seule écriture). Une valeur ajoutée ici entre dans l'épreuve du talent sans autre geste.
LIGNES_DU_TABLEAU = (("tp", "4", "4", "pourcents"), ("sl", "2.5", "2.5", "pourcents"),
                     ("horizon", "20", "20", "seances"), ("univers", UNIVERS, UNIVERS, "mnemoniques"),
                     ("quand_jouer", "toujours", "toujours;" + QUAND, "—"))
# LES MARGES DU TALENT PLANTÉ (10-12-2026, voir TEXTE_DU_MODULE) : objectif touché (fraction du prix d'achat), stop
# jamais touché (fraction), en au plus TALENT_SEANCES séances. Écrites ICI seulement ; le module les reçoit par format.
TALENT_HAUT, TALENT_BAS, TALENT_SEANCES = 0.045, 0.02, 15
SEUIL = "donnees/combinatoires/SEUIL_DU_TRI_PROVISOIRE.csv"
ENCH = "programmes/ENCHAINER_LA_MOULINETTE.py"
# LE TALENT PLANTÉ (10-12-2026) : jusqu'au 09-12-2026 le signal était tiré au hasard seul. Depuis les conditions de LOI
# du tri (E4-3, réunion 2 du 03-12-2026 ; E4-2, p70 < 1/N et filtre large, A-781, A-1301, 05-12-2026), aucune version
# au hasard n'est retenue (mesuré le 10-12-2026 sur 28b2ef5a9 : p70 de 0,65 à 1 pour une barre de 1/12, « RETENUES : 0 »)
# et les deux épreuves « quand jouer » s'arrêtaient sur « versions retenues [] ». La barre ne s'abaisse pas (répétition
# générale, condition E2 : « renforcer son talent, JAMAIS élargir la barre ni la largeur ») : le signal reste tiré à
# graine fixe, mais ne garde qu'une séance dont l'achat à l'ouverture du lendemain touche l'objectif (+4,5 %, au-dessus
# des +4 % de la fiche) avant le stop (−2 %, au-dessus des −2,5 %) dans les 15 séances (sous l'horizon 20). Épreuve de
# cette propriété : tests/EPREUVES_DU_SIGNAL_FACTICE_DE_JQUAND_Jeu_10-12-2026.py.
TEXTE_DU_MODULE = '''"""Signal factice de l'épreuve du juge « quand jouer » (A-1163) : vit dans une copie jetable, jamais au dépôt.
EN ESSAI · module de signal · Rôle : rendre des séances d'achat tirées au hasard à graine fixe, parmi celles dont
l'achat du lendemain gagne (talent planté : le signal lit l'avenir de la série reçue, à dessein).
"""
import random


def signal(serie, k=3, graine=11):
    """Rend la liste des {"i": rang} des séances tirées et gagnantes ; aucune lecture de fichier, aucun effet.

    Gagnante : l'ouverture de la séance i + 1 (le prix d'achat) est suivie, dans les %(seances)d séances qui commencent
    avec elle, d'un plus haut à + %(haut)r (fraction) avant tout plus bas à − %(bas)r ou moins (une séance qui touche les
    deux ne compte pas).
    """
    alea = random.Random(graine)
    rendu = []
    for i in range(len(serie)):
        if alea.random() >= 1.0 / k or i + 1 >= len(serie):
            continue
        pe = float(serie[i + 1]["open"])
        for m in range(i + 1, min(len(serie), i + 1 + %(seances)d)):
            if float(serie[m]["low"]) <= pe * (1 - %(bas)r):
                break
            if float(serie[m]["high"]) >= pe * (1 + %(haut)r):
                rendu.append({"i": i})
                break
    return rendu


def memoire_signal(k=3, graine=11):
    """Mémoire déclarée : aucune séance avant le jour J."""
    return 1
''' % {"haut": TALENT_HAUT, "bas": TALENT_BAS, "seances": TALENT_SEANCES}
# Le sabotage : la ligne qui recopie le réglage lu dans la chaîne est neutralisée dans le juge DE LA COPIE.
SABOT_AVANT = "            _f[\"quand_jouer\"] = _qj_chaine\n"
SABOT_APRES = "            pass  # SABOTAGE : le réglage de la chaîne n'est pas recopié\n"
# LES SABOTAGES : nom → (programme, texte, remplacement, épreuves qui DOIVENT toutes rougir). « court » (28-12-2026, relecture
# neuve) : la moulinette coupée à 45 % des séances au lieu des 70 % moins la bande — Q4 restait verte.
SABOTAGES = {
    "reglage_non_recopie": ("JUGE_DES_STRATEGIES.py", SABOT_AVANT, SABOT_APRES, ("Q2", "Q3", "Q4")),
    "partie_de_reglage_a_45_pour_cent": (
        "JOUER_LES_VERSIONS.py", "    if derniere is None:\n        return arreter(\"aucune séance des 70",
        "    derniere = sorted(seances_fiche)[int(0.45 * len(seances_fiche))]\n"
        "    if derniere is None:\n        return arreter(\"aucune séance des 70", ("Q4",)),
}


def lancer(racine, *args, delai=580):
    """Lance `python3 -B <args>` dans `racine` ; rend (code, texte).

    ① RÔLE — Emprunter le chemin réel, en ligne de commande. ② CONTEXTE D'APPEL — `chaine`, `main`.
    ③ ENTRÉE — la racine de la copie, le programme et ses arguments, un délai en secondes. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le code (124 au-delà du délai), la sortie et les erreurs. [rend: 2]
    ⑥ TRAITEMENT — subprocess.run borné, environnement sans GITHUB_* ni DEPOT_* (DEPOT_CAC40 = la copie).
    ⑦ UNITÉ — secondes. ⑧ POURQUOI — un DEPOT_CAC40 hérité ferait lire le vrai dépôt (relecteur du 19-11-2026, I4).
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — le programme écrit dans la copie. ⑪ TERMINAISON — rend la main dans le délai.
    [sort: non]
    """
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GITHUB_", "DEPOT_"))}
    env.update(DEPOT_CAC40=racine, PYTHONDONTWRITEBYTECODE="1")
    try:
        p = subprocess.run([sys.executable, "-B"] + list(args), cwd=racine, capture_output=True, text=True,
                           timeout=delai, env=env)
        return p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired as e:
        return 124, "DÉLAI DÉPASSÉ (%d s) : %s" % (delai, str(e)[-300:])


def copier(racine, travail):
    """Copie le dépôt sans .git ; rend le chemin de la copie.

    ① RÔLE — La copie jetable (A-861 : la moulinette ne tourne jamais dans un dépôt). ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — la racine, le dossier de travail (vide). ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1]
    ⑥ TRAITEMENT — copytree sans .git ni __pycache__. ⑦ UNITÉ — — ⑧ POURQUOI — A-861. ⑨ CE QUI CLOCHE — — ⑩ EFFET —
    écrit sous `travail`. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    depot = os.path.join(travail, "depot")
    shutil.copytree(racine, depot, ignore=shutil.ignore_patterns(".git", "__pycache__"), symlinks=True)
    return depot


def lire_csv(chemin):
    """Rend (en-tête, lignes) d'un CSV. ①–⑪ : ① lire · ② `fabriquer`, épreuves · ③ un chemin · ④ — · ⑤ DEUX valeurs ·
    ⑥ csv.DictReader, BOM ôté · ⑦ — · ⑧ — · ⑨ — · ⑩ lit · ⑪ rend la main. [rend: 2] [sort: non]"""
    with open(chemin, encoding="utf-8-sig", newline="") as fh:
        r = csv.DictReader(fh)
        return r.fieldnames, list(r)


def ligne_modele(depot):
    """Rend la DERNIÈRE ligne réelle de C5E10-QA-V1 du registre (R-732).

    ① RÔLE — un modèle réel. ② CONTEXTE D'APPEL — `fabriquer`, Q6. ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — la
    ligne existe. ⑤ SORTIE — UNE valeur : un dictionnaire. [rend: 1] ⑥ TRAITEMENT — lire. ⑦ UNITÉ — —
    ⑧ POURQUOI — R-732. ⑨ CE QUI CLOCHE — — ⑩ EFFET — lit. ⑪ TERMINAISON — lève LookupError si absente. [sort: non]
    """
    _e, lignes = lire_csv(os.path.join(depot, REG))
    m = [l for l in lignes if l.get("id") == MODELE]
    if not m:
        raise LookupError("%s absente du registre" % MODELE)
    return dict(m[-1])


def fabriquer(depot):
    """Pose dans la copie la fiche fictive, son module, son tableau validé et le seuil du tri abaissé.

    ① RÔLE — Préparer la chaîne. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — ① le module factice · ② la fiche, copie de la vraie ligne de
    C5E10-QA-V1 changée en id, réglages, période, module, marque vide · ③ le tableau des réglages : tp 4, sl 2.5,
    horizon 20, univers, quand_jouer BAISSE_CALME, chacun à UNE valeur, mention FICTIVE · ④ le seuil du tri à
    −1 000 000 € dans la copie. ⑦ UNITÉ — pourcents, séances, euros. ⑧ POURQUOI — une version, jugeable, en peu de
    temps. ⑨ CE QUI CLOCHE — voir ⑨ ① ② du fichier. ⑩ EFFET — écrit dans la copie. ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    with open(os.path.join(depot, MODULE), "w", encoding="utf-8") as fh:
        fh.write(TEXTE_DU_MODULE)
    f = ligne_modele(depot)
    f.update(id=SID, nom="factice " + SID, indicateurs="factice (épreuve du juge quand jouer, A-1163)",
             univers=UNIVERS, tp="+4.0%", sl="-2.5%", horizon="20", periode=PERIODE, module_signal=MODULE,
             fonction_signal="signal", reglages_signal=json.dumps({"k": 3, "graine": 11}), entree="DÉFAUT",
             donnees_demandees="cours", etat_vie="LABO", statut="", origine="",
             note="FACTICE — épreuve A-1163, copie jetable")
    chemin = os.path.join(depot, REG)
    texte = open(chemin, encoding="utf-8").read()
    entete = next(csv.reader([texte.lstrip("\ufeff").split("\n", 1)[0]]))
    tampon = io.StringIO()
    csv.DictWriter(tampon, fieldnames=entete, lineterminator="\n", extrasaction="ignore").writerow(f)
    with open(chemin, "a", encoding="utf-8") as fh:
        fh.write(("" if texte.endswith("\n") else "\n") + tampon.getvalue())
    quand = time.strftime("%d-%m-%Y")
    with open(os.path.join(depot, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI)),
              "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["strategie", "essai", "parametre", "valeur_fiche", "valeurs_a_essayer", "unite", "jouable",
                    "raison", "valide_par", "prepare_le"])
        # valeur_fiche : ce que dit le registre (aucune colonne quand_jouer : « toujours ») ; DECLINER exige qu'elle soit
    # parmi les valeurs essayées : DEUX versions, « toujours » et BAISSE_CALME
        for p, vf, v, u in LIGNES_DU_TABLEAU:
            w.writerow([SID, ESSAI, p, vf, v, u, "OUI", "FACTICE — épreuve A-1163, copie jetable : aucune validation "
                        "réelle", "Jean-Luc le " + quand, time.strftime("%Y-%m-%d %Hh%M Paris")])
    # RÉUNION 3 (03-12-2026) : l'outil commun ajoute les sœurs exigées depuis le lot M (durée « aucune », A-1099) :
    # et « sans stop », A-1225) : HUIT versions, autant sous « toujours » que sous BAISSE_CALME
    OUTIL.tableau_avec_les_soeurs(os.path.join(depot, "donnees", "combinatoires",
                                               "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI)), depot)
    entete_s, seuil = lire_csv(os.path.join(depot, SEUIL))
    for l in seuil:
        if l.get("colonne") == "gain_net_euros_70":
            l["valeur"] = "-1000000"
    with open(os.path.join(depot, SEUIL), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=entete_s, lineterminator="\n")
        w.writeheader()
        w.writerows(seuil)


def chaine(depot):
    """Passe ⓪ ① ② ③ par l'enchaîneur ; rend (code, texte, id de la version retenue ou None).

    ① RÔLE — la chaîne officielle jusqu'au tri. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie.
    ④ CONDITIONS D'ENTRÉE — `fabriquer` fait. ⑤ SORTIE — TROIS valeurs. [rend: 3] ⑥ TRAITEMENT — preparer
    (--cours-du-maitre), decliner, jouer 0 1, assembler, trier, arrêt au premier code non nul ; puis la version du
    tri dont la combinatoire porte quand_jouer = BAISSE_CALME. ⑦ UNITÉ — — ⑧ POURQUOI — A-919 : aucune étape sautée. ⑨ CE QUI CLOCHE — — ⑩ EFFET — écrit sous
    la chaîne de la copie. ⑪ TERMINAISON — chaque étape bornée. [sort: non]
    """
    journal = []
    for etape in (["preparer", "--cours-du-maitre"], ["decliner"], ["jouer", "0", "1"], ["assembler"], ["trier"]):
        code, out = lancer(depot, ENCH, depot, SID, ESSAI, *etape)
        journal.append("%s → %d\n%s" % (" ".join(etape), code, out[-1500:]))
        if code:
            return code, "\n".join(journal), None
    ch = os.path.join(depot, "CHAINE_%s_%s" % (SID, ESSAI))
    _e, lignes = lire_csv(os.path.join(ch, "e3", "TRI_%s_%s.csv" % (SID, ESSAI)))
    _e, comb = lire_csv(os.path.join(ch, "e1", "COMBINATOIRE_%s_%s.csv" % (SID, ESSAI)))
    qj = {l["id_version"]: l.get("quand_jouer") for l in comb}
    retenues = [l["id_version"] for l in lignes if qj.get(l["id_version"]) == QUAND]
    return 0, "\n".join(journal), (retenues[0] if retenues else None)


def operations_annoncees(texte):
    """Rend le nombre d'opérations que le juge annonce pour la fiche, ou None.

    ① RÔLE — Q4. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la sortie du juge. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE
    valeur. [rend: 1] ⑥ TRAITEMENT — la ligne « OPERATIONS JOUEES (A-1163) : N » que le juge écrit. ⑦ UNITÉ —
    opérations. ⑧ POURQUOI — une mesure, pas une impression. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend
    la main. [sort: non]
    """
    m = re.search(r"OPERATIONS JOUEES \(A-1163\) : (\d+)", texte)
    return int(m.group(1)) if m else None


def operations_attendues(depot, version):
    """Rend (opérations sous BAISSE_CALME, opérations sous « toujours ») sur la partie de réglage, calculées en direct.

    ① RÔLE — la vérité de Q4. ② CONTEXTE D'APPEL — `main`, dans un python neuf (la copie importée).
    ③ ENTRÉE — la copie, l'id de la version. ④ CONDITIONS D'ENTRÉE — le juge a tourné (fiche marquée au registre).
    ⑤ SORTIE — TROIS valeurs (la troisième : la sortie brute). [rend: 3] ⑥ TRAITEMENT — le programme `_attendu.py`
    écrit dans la copie : il lit la fiche comme le juge, les bornes de sa période (`porte_0`) ramenées à la partie de
    réglage que JOUER a dite, comparée à celle que compte à part tests/outils/PARTIE_DE_REGLAGE_A_PART.py, les cours par `charger_cours`, puis appelle
    `jouer` deux fois. ⑦ UNITÉ — opérations. ⑧ POURQUOI — Q4 sépare les deux réglages. ⑨ CE QUI CLOCHE — il refait le
    chemin de chargement du juge en abrégé (`charger_cours`, `table_mnemoniques`), sans le lecteur unique ni le
    voisinage. ⑩ EFFET — écrit un fichier dans la copie. ⑪ TERMINAISON — borné. [sort: non]
    """
    prog = "HORIZON = %d\n" % max(int(l[1]) for l in LIGNES_DU_TABLEAU if l[0] == "horizon") + r'''
import os, sys, json
sys.path.insert(0, "programmes")
import JUGE_DES_STRATEGIES as J, CONTRATS_DES_FICHIERS as C, MODULE_QUAND_JOUER as Q
racine = os.getcwd()
f = dict(C.fiches_du_registre(os.path.join(racine, C.REGISTRE_DES_STRATEGIES))[sys.argv[1]])
f["quand_jouer"] = sys.argv[2]
# LA PARTIE DE RÉGLAGE (28-12-2026) : l'étape ④ juge depuis le 18-12-2026 (ee36705a9) sur les 70 % moins la bande, jamais
# sur les 30 %. Les bornes que JOUER a DITES doivent ÊTRE celles que compte à part tests/outils/PARTIE_DE_REGLAGE_A_PART.py :
# ni plus longues, ni plus courtes ; sinon rien n'est rendu, et Q4 rougit.
import re
sys.path.insert(0, sys.argv[4])
import PARTIE_DE_REGLAGE_A_PART as A_PART
texte = open(sys.argv[3], encoding="utf-8").read()
derniere, fin = re.search(re.escape(C.LIGNE_DE_LA_PARTIE_JOUEE) + r"(\S{10}),(\S{10})", texte).groups()
r = {}
for qj in (sys.argv[2], Q.TOUJOURS):
    g = dict(f, quand_jouer=qj)
    ok = J.porte_0(g)
    bornes = ok[2]
    cours = J.charger_cours(J.fichiers_de_cours(racine)[0])
    ecarts = A_PART.ecarts_de_la_partie_jouee((derniere, fin), {b["date"] for s in cours.values() for b in s}, bornes, HORIZON)
    if ecarts:
        print("PARTIE DE RÉGLAGE FAUSSE : " + ecarts[0])
        sys.exit(1)
    cours = {v: [b for b in s if b["date"] <= derniere] for v, s in cours.items()}
    bornes = (bornes[0], fin)
    mnemo = J.table_mnemoniques(J.trouver(racine, "REFERENTIEL_VALEURS"))
    sig = J.signal_de_la_fiche(racine, g)
    pos = J.charger_module(J.trouver(racine, "MODULE_POSITIONS.py"), "pos")
    ops, _i = J.jouer(g, cours, mnemo, sig, pos, periode=bornes, types_de_marche=J.decoupage_pour_la_fiche(racine, g))
    r[qj] = len(ops)
print(json.dumps(r))
'''
    with open(os.path.join(depot, "_attendu.py"), "w", encoding="utf-8") as fh:
        fh.write(prog)
    code, out = lancer(depot, "_attendu.py", version, QUAND,
                       os.path.join(depot, "CHAINE_%s_%s" % (SID, ESSAI), "e2", "sortie_0.txt"),
                       os.path.join(os.path.dirname(os.path.abspath(__file__)), "outils"))
    try:
        r = json.loads(out.strip().splitlines()[-1])
        return r[QUAND], r["toujours"], out
    except Exception:          # noqa: BLE001 — l'épreuve dit qu'elle n'a pas pu tourner
        return None, None, out


def main(argv):
    """Rend le code : une passe simple, ou une passe par sabotage (« --saboter »), l'une après l'autre. [rend: 1] [sort: non]

    ① RÔLE — Le chef d'orchestre. ② CONTEXTE D'APPEL — ligne de commande. ③ ENTRÉE — `argv`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le plus grand code des passes. ⑥ TRAITEMENT — `passe` pour chaque sabotage, ou une fois sans.
    ⑦ UNITÉ — — ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — — ⑩ EFFET — celui de `passe`. ⑪ TERMINAISON — rend la main."""
    if "--saboter" not in argv[1:]:
        return passe(argv, None)
    return max(passe(argv, nom) for nom in SABOTAGES)


def passe(argv, sabotage):
    """Rend le code de sortie d'une passe ; `sabotage` : None ou un nom de SABOTAGES.

    ① RÔLE — Enchaîner copie, fabrication, chaîne, juge, épreuves Q1-Q6, sabotage. ② CONTEXTE D'APPEL — ligne de
    commande. ③ ENTRÉE — `argv`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — voir
    l'en-tête. ⑦ UNITÉ — — ⑧ POURQUOI — A-1163. ⑨ CE QUI CLOCHE — voir l'en-tête. ⑩ EFFET — écrit sous le dossier de
    travail, effacé. ⑪ TERMINAISON — rend la main. [sort: oui — code]
    """
    args = [a for a in argv[1:] if not a.startswith("--")]
    saboter = sabotage is not None
    if len(args) != 1 or any(a.startswith("--") and a != "--saboter" for a in argv[1:]):
        print("USAGE : %s <racine> [--saboter]" % argv[0])
        return 2
    racine = os.path.abspath(args[0])
    base = "/dev/shm" if os.path.isdir("/dev/shm") else None
    travail = tempfile.mkdtemp(prefix="jquand_", dir=base)
    t0 = time.time()
    try:
        depot = copier(racine, travail)
        fabriquer(depot)
        if saboter:
            programme, avant, apres, visees = SABOTAGES[sabotage]
            cible = os.path.join(depot, "programmes", programme)
            src = open(cible, encoding="utf-8").read()
            if src.count(avant) != 1:
                print("SABOTAGE NON JOUÉ : texte à saboter présent %d fois" % src.count(avant))
                return 1
            open(cible, "w", encoding="utf-8").write(src.replace(avant, apres))
        res = {}
        code, texte, version = chaine(depot)
        comb = os.path.join(depot, "CHAINE_%s_%s" % (SID, ESSAI), "e1", "COMBINATOIRE_%s_%s.csv" % (SID, ESSAI))
        qj_comb = [l.get("quand_jouer") for l in lire_csv(comb)[1]] if os.path.exists(comb) else []
        res["Q1"] = (code == 0 and version is not None and set(qj_comb) == {"toujours", QUAND}
                     and qj_comb.count("toujours") == qj_comb.count(QUAND),
                     "chaîne code %d, version %s, quand_jouer de la combinatoire %s" % (code, version, qj_comb))
        if code or version is None:
            print(texte)
            print("ARRÊT : la chaîne n'a pas tenu, rien n'est jugé.")
            return 2
        cj, sortie = lancer(depot, ENCH, depot, SID, ESSAI, "juger", version)
        f_juge = os.path.join(depot, "CHAINE_%s_%s" % (SID, ESSAI), "e4", "juge_%s.txt" % version)
        texte_juge = open(f_juge, encoding="utf-8").read() if os.path.exists(f_juge) else ""
        res["Q2"] = (cj == 0, "juger → code %d" % cj)
        _l3 = [l.strip() for l in texte_juge.splitlines() if "QUAND JOUER (A-1163)" in l]
        res["Q3"] = (bool(re.search(r"QUAND JOUER \(A-1163\).*%s" % QUAND, texte_juge)),
                     "attendu « … %s … », lu : %s" % (QUAND, _l3 or "aucune ligne « QUAND JOUER (A-1163) »"))
        # ce que le juge a écrit du jeu et du jugement (lu, pas compté) : la ligne du réglage et celles des 30 %
        for l in texte_juge.splitlines():
            if re.search(r"quand jouer|30 ?%|VERDICT|verdict|=== ", l):
                print("  JUGE · " + l.strip()[:220])
        annoncees = operations_annoncees(texte_juge)
        att, toujours, brut = operations_attendues(depot, version)
        if att is None:
            print(brut[-2000:])
        res["Q4"] = (annoncees is not None and att is not None and annoncees == att and att != toujours,
                     "annoncées par le juge %s · attendues sous %s %s · sous « toujours » %s"
                     % (annoncees, QUAND, att, toujours))
        # Q5 : la fiche marquée jugée, portant déjà un AUTRE réglage que celui de sa chaîne → Impossible (aucun choix
        # silencieux) ; et la même fiche sous un identifiant absent de la combinatoire → None (la porte refuse seule).
        _e, reg = lire_csv(os.path.join(depot, REG))
        marquee = [l for l in reg if l.get("id") == version][-1]
        code5, out5 = lancer(depot, "-c", "import sys; sys.path.insert(0,'programmes'); import VERIFIER_LA_CHAINE "
                             "as V\nf=dict(%r); g=dict(f, id='%s-9999')\nprint('ABSENTE', V.quand_jouer_de_la_chaine("
                             "%r, g))\nf['quand_jouer']='HAUSSE_CALME'\ntry:\n print('RENDU', V.quand_jouer_de_la_chaine("
                             "%r, f))\nexcept V.Impossible as e:\n print('IMPOSSIBLE', e); sys.exit(2)"
                             % (marquee, SID, depot, depot))
        res["Q5"] = (code5 == 2 and "ABSENTE None" in out5 and "IMPOSSIBLE" in out5,
                     "absente → %s · réglage en conflit → code %d · %s"
                     % ("None" if "ABSENTE None" in out5 else "?", code5, out5.strip().splitlines()[-1][-200:]))
        code6, out6 = lancer(depot, "-c", "import sys; sys.path.insert(0,'programmes'); import VERIFIER_LA_CHAINE "
                             "as V; print('RENDU', V.quand_jouer_de_la_chaine(%r, %r))" % (depot, ligne_modele(depot)))
        res["Q6"] = (code6 == 0 and "RENDU None" in out6, "vraie ligne %s → code %d · %s"
                     % (MODELE, code6, out6.strip()[-200:]))
        for k in sorted(res):
            print("%s %s — %s" % ("VERTE" if res[k][0] else "ROUGE", k, res[k][1]))
        print("DURÉE : %.0f s" % (time.time() - t0))
        if saboter:
            vu = all(not res[k][0] for k in visees)
            print("SABOTAGE %s : rougies %s, visées %s — %s" % (sabotage, [k for k in sorted(res) if not res[k][0]],
                  list(visees), "le sabotage est VU" if vu else "DÉCORATION : le sabotage n'est pas vu"))
            return 0 if vu else 1
        if not all(v[0] for v in res.values()):
            print(texte_juge[-3000:] or sortie[-3000:])
            return 1
        return 0
    except Exception as e:      # noqa: BLE001 — R-734 : une épreuve qui n'a pas pu tourner le dit
        print("ÉPREUVE IMPOSSIBLE : %s: %s" % (type(e).__name__, e))
        return 2
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
