#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EPREUVES_DE_LA_MOULINETTE_Mar_20-10-2026.py — Mar 20-10-2026 (Paris)
DÉCIDÉ · outil · Rôle : éprouver les refus des quatre programmes de la moulinette (A-541) et son rejeu complet.
Quand l'appeler : à la main avant toute modification de la moulinette ; et chaque nuit par le certificateur.

USAGE
    python3 tests/EPREUVES_DE_LA_MOULINETTE_Mar_20-10-2026.py <racine_du_depot>
    exemple : python3 tests/EPREUVES_DE_LA_MOULINETTE_Mar_20-10-2026.py .
    python3 tests/EPREUVES_DE_LA_MOULINETTE_Mar_20-10-2026.py <racine> --saboter-la-correction : le cas « période
    différente » rejoué sur le faux juge (correction M1 du 05-12-2026 retirée) ; code 0 seulement s'il rougit.
    Rien n'est écrit dans le dépôt : chaque cas travaille dans un dossier temporaire, effacé à la fin.

① RÔLE — Provoquer, un par un, les refus de PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES,
  DECLINER_LES_STRATEGIES, JOUER_LES_VERSIONS et EPREUVES_DE_LA_DECLINAISON (tous dans `programmes/`), et
  exiger de chacun le code de sortie et la partie FIXE du message que son code annonce ; puis rejouer une
  fois les 2 695 versions de l'essai E01 de C5E10-OBS-V1 contre le témoin de résultats du 08-10-2026.
  Trois familles de cas :
  · EN SOUS-PROCESSUS, avec de vraies données (lignes réelles du registre, de la combinatoire et du témoin,
    R-732) : les refus atteignables de l'extérieur, et deux rejeux réduits à trois versions — l'un sans
    témoin, l'autre avec un témoin abîmé d'un euro, qui doit arrêter le programme sans rien écrire (cassure
    K1 de la relecture de Cowork du 20-10-2026, `80b04a2`) ;
  · PAR IMPORT, avec un FAUX JUGE qui fabrique chaque situation : les refus de JOUER_LES_VERSIONS que de
    vraies données ne peuvent pas atteindre (juge importé d'ailleurs, fiche en double, porte 0 qui refuse,
    valeurs absentes des cours, fiche sans opération, juge et programme en désaccord, période différente,
    écart d'horizon ou d'univers dans `controler_fusion`) ; et les deux fonctions de DECLINER qui rendent
    « rien » sur un paramètre inconnu ;
  · le REJEU COMPLET, une seule fois.
② CONTEXTE D'APPEL — À la main ; et par `programmes/CERTIFIER_LA_VERSION.py`, qui lance chaque épreuve de
  `tests/` depuis la racine d'une copie, avec la racine en argument, sous la mesure de ce qui est exécuté.
③ ENTRÉE — Un argument : la racine du dépôt.
④ CONDITIONS D'ENTRÉE — Sous la racine : les quatre programmes, `programmes/JUGE_DES_STRATEGIES.py`,
  `donnees/cac40_strategies.csv` et son référentiel des valeurs, et les fichiers de `donnees/combinatoires/`.
⑤ SORTIE — Un code de sortie : 0 si tous les cas passent · 1 si un cas échoue · 2 sans argument ou si un
  fichier attendu manque (R-734 : un contrôle qui n'a pas pu tourner ne rend jamais 0). Une ligne par cas.
⑥ TRAITEMENT — ① vérifier les fichiers · ② cas de PREPARER · ③ cas de DECLINER · ④ cas
  d'EPREUVES_DE_LA_DECLINAISON · ⑤ cas de JOUER_LES_VERSIONS en sous-processus · ⑥ cas de
  JOUER_LES_VERSIONS par import, avec le faux juge · ⑦ rejeu complet · ⑧ bilan.
⑦ UNITÉ — Des codes de sortie ; des euros dans le témoin abîmé ; des secondes pour les délais.
⑧ POURQUOI — Le certificateur de nuit refuse un programme nouveau tant qu'une de ses instructions n'est
  exécutée par aucune épreuve ; mesuré le 20-10-2026 par Cowork puis par le Chat avec les fonctions du
  certificateur : 70 instructions, dont les 20 refus de JOUER_LES_VERSIONS. Jean-Luc a choisi le 20-10-2026
  à 17h51 de les éprouver plutôt que de les accepter à la référence (« 1 », voie A). Une épreuve qui
  n'exige que le code laisserait passer un refus pour une autre raison : chaque cas exige aussi la partie
  fixe de son message (avis du superviseur du 20-10-2026).
⑨ CE QUI CLOCHE — ① Les cas par import éprouvent la LOGIQUE de JOUER_LES_VERSIONS avec un faux juge : ils ne
  prouvent pas que le vrai juge produit ces situations. ② Un changement de libellé d'un refus fait tomber
  le cas : c'est voulu, le changement devient visible. ③ Le rejeu complet prend environ deux minutes, cinq
  sous la mesure. ④ Le témoin ne vaut que tant que les cours de la période jouée (02-01-2024 → 10-07-2026)
  ne sont pas corrigés.
⑩ EFFET — Lance des programmes ; écrit seulement dans des dossiers temporaires, effacés ; n'écrit aucun fichier compilé
  (`sys.dont_write_bytecode`, et `-B` pour chaque sous-processus).
⑪ TERMINAISON — Sort lui-même. Chaque sous-processus a un délai ; un délai dépassé compte comme un échec.
  Un de ses appels peut-il ne pas revenir ? Non : délai sur chaque sous-processus.
"""
import contextlib
import csv
import importlib.util
import io
import os
import shutil
import subprocess
import sys
import tempfile
import types

sys.dont_write_bytecode = True   # l'épreuve importe des programmes de la racine : rien ne doit s'écrire dans le dépôt

DELAI_SECONDES = 1500
SID, ESSAI = "C5E10-OBS-V1", "E01"
P_PREP = "programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py"
P_DECL = "programmes/DECLINER_LES_STRATEGIES.py"
P_JOUER = "programmes/JOUER_LES_VERSIONS.py"
P_EPDE = "programmes/EPREUVES_DE_LA_DECLINAISON.py"
# LE CHEMIN DU REGISTRE DES STRATÉGIES vit au contrat (n°83, 05-11-2026), jamais ici : pris dans le dépôt de ce fichier.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "programmes"))
from CONTRATS_DES_FICHIERS import REGISTRE_DES_STRATEGIES as REGISTRE, NOM_DU_REGISTRE_DES_STRATEGIES
VARIABLES = "donnees/combinatoires/VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI)
VOISINAGE = "donnees/combinatoires/VOISINAGE.csv"
COMBINATOIRE = "donnees/combinatoires/COMBINATOIRE_%s_%s.csv" % (SID, ESSAI)
TEMOIN = "donnees/combinatoires/TEMOIN_RESULTATS_%s_%s.csv" % (SID, ESSAI)
ATTENDUS = (P_PREP, P_DECL, P_JOUER, P_EPDE, "programmes/JUGE_DES_STRATEGIES.py", REGISTRE, VARIABLES,
            VOISINAGE, COMBINATOIRE, TEMOIN)
# Trois versions réelles de la combinatoire : celle qui est identique à la fiche, et deux autres.
TROIS = ("%s-%s-0914" % (SID, ESSAI), "%s-%s-0001" % (SID, ESSAI), "%s-%s-0500" % (SID, ESSAI))

RESULTATS = []
DOSSIERS = []
OPTION_DU_SABOTAGE_DE_LA_CORRECTION = "--saboter-la-correction"
SABOTER_LA_CORRECTION = OPTION_DU_SABOTAGE_DE_LA_CORRECTION in sys.argv


def noter(nom, ok, detail=""):
    """Retient le verdict d'un cas et l'affiche.

    ① RÔLE — Garder une trace de chaque cas.
    ② CONTEXTE D'APPEL — Chaque cas, une fois.
    ③ ENTRÉE — `nom` : le cas · `ok` : vrai s'il passe · `detail` : ce qui a été vu.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur.
      [rend: 0]
    ⑥ TRAITEMENT — Ajouter à RESULTATS et afficher une ligne.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un bilan qui ne nomme pas le cas tombé ne se relit pas.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Affiche ; remplit RESULTATS.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    RESULTATS.append((nom, bool(ok)))
    print(("  OK     " if ok else "  ÉCHEC  ") + nom + (("  — " + detail) if (detail and not ok) else ""))


def dossier():
    """Crée un dossier temporaire, effacé à la fin.

    ① RÔLE — Donner à chaque cas un endroit à lui.
    ② CONTEXTE D'APPEL — Les cas qui fabriquent des fichiers.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le chemin du dossier.
      [rend: 1]
    ⑥ TRAITEMENT — Créer, retenir pour l'effacement final.
    ⑦ UNITÉ — Un chemin.
    ⑧ POURQUOI — Ne rien écrire dans le dépôt.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Crée un dossier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    d = tempfile.mkdtemp(prefix="epreuve_moulinette_")
    DOSSIERS.append(d)
    return d


def lancer(racine, *arguments):
    """Lance un programme de la racine en sous-processus et rend son code et sa sortie.

    ① RÔLE — Exécuter un programme comme le ferait quelqu'un en ligne de commande.
    ② CONTEXTE D'APPEL — Les cas en sous-processus.
    ③ ENTRÉE — `racine` : la racine du dépôt · `arguments` : le chemin relatif du programme, puis ses arguments.
    ④ CONDITIONS D'ENTRÉE — Le programme existe sous la racine.
    ⑤ SORTIE — DEUX valeurs : le code de sortie (124 si le délai est dépassé) et la sortie entière (texte).
      [rend: 2]
    ⑥ TRAITEMENT — Lancer avec l'interpréteur courant et l'environnement courant, depuis la racine.
    ⑦ UNITÉ — Un code ; un texte.
    ⑧ POURQUOI — `sys.executable` et `os.environ` : le certificateur suit la mesure dans les sous-processus
      par son interpréteur et une variable d'environnement ; un autre interpréteur ou un environnement vidé
      la perdrait sans rien dire (avis du superviseur du 20-10-2026).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance un programme.
    ⑪ TERMINAISON — Rend la main ; le délai empêche un appel de ne jamais revenir.
      [sort: non]
    """
    try:
        r = subprocess.run([sys.executable, "-B"] + list(arguments), cwd=racine, capture_output=True,
                           text=True, timeout=DELAI_SECONDES, env=dict(os.environ))
    except subprocess.TimeoutExpired:
        return 124, "délai dépassé"
    return r.returncode, r.stdout + "\n" + r.stderr


def attendre(nom, code, sortie, code_attendu, fragment):
    """Note un cas en exigeant un code ET un fragment fixe du message.

    ① RÔLE — Juger un cas lancé en sous-processus.
    ② CONTEXTE D'APPEL — Les cas en sous-processus.
    ③ ENTRÉE — `nom` · `code`, `sortie` : ce qu'a rendu `lancer` · `code_attendu` · `fragment` : texte qui
      doit figurer dans la sortie, ou tuple de textes qui doivent TOUS y figurer.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur.
      [rend: 0]
    ⑥ TRAITEMENT — Comparer le code, chercher le fragment, noter.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un code seul laisserait passer un refus venu d'ailleurs.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Note.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    fragments = fragment if isinstance(fragment, tuple) else (fragment,)
    vus = all(f in sortie for f in fragments)
    ok = code == code_attendu and vus
    noter(nom, ok, "code %s (attendu %s), fragment %s" % (code, code_attendu, "vu" if vus else "ABSENT")
          + " · fin : " + " | ".join(l for l in sortie.strip().splitlines()[-3:]))


def lire(chemin):
    """Lit un CSV en liste de dictionnaires, avec ses colonnes.

    ① RÔLE — Prendre de vraies lignes des fichiers du dépôt.
    ② CONTEXTE D'APPEL — Les cas qui fabriquent une combinatoire, un témoin ou un tableau réduits.
    ③ ENTRÉE — `chemin` : un fichier CSV.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe et se lit en UTF-8 (une marque d'ordre en tête est retirée).
    ⑤ SORTIE — DEUX valeurs : les colonnes (liste) et les lignes (liste de dictionnaires).
      [rend: 2]
    ⑥ TRAITEMENT — Lire.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-732 : au moins un cas vient d'une vraie ligne du fichier.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        return list(r.fieldnames), list(r)


def ecrire(chemin, colonnes, lignes):
    """Écrit un CSV.

    ① RÔLE — Fabriquer une entrée de cas.
    ② CONTEXTE D'APPEL — Les cas qui fabriquent des fichiers.
    ③ ENTRÉE — `chemin` · `colonnes` · `lignes` : liste de dictionnaires.
    ④ CONDITIONS D'ENTRÉE — Le dossier existe.
    ⑤ SORTIE — UNE valeur : le chemin écrit.
      [rend: 1]
    ⑥ TRAITEMENT — Écrire l'en-tête et les lignes.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit un fichier temporaire.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=colonnes)
        w.writeheader()
        w.writerows(lignes)
    return chemin


def importer(racine, rel, nom):
    """Importe un programme de la racine comme module.

    ① RÔLE — Appeler une fonction d'un programme sans passer par la ligne de commande.
    ② CONTEXTE D'APPEL — Les cas par import.
    ③ ENTRÉE — `racine` · `rel` : chemin relatif du programme · `nom` : nom du module.
    ④ CONDITIONS D'ENTRÉE — Le programme existe.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — Charger depuis le fichier de la racine.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La mesure crédite le fichier exécuté ; il doit donc être celui de la racine.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le haut du programme (pas son bloc principal).
    ⑪ TERMINAISON — Rend la main ; l'import peut lever.
      [sort: non]
    """
    sys.path.insert(0, os.path.join(racine, "programmes"))
    spec = importlib.util.spec_from_file_location(nom, os.path.join(racine, rel))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def cas_preparer(racine):
    """Provoque les refus de PREPARER.

    ① RÔLE — Éprouver les refus de PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES en ligne de commande.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — Le registre, son référentiel et le voisinage existent.
    ⑤ SORTIE — Aucune valeur.
      [rend: 0]
    ⑥ TRAITEMENT — Sans argument (code 2) · registre absent à côté d'un référentiel (lecture ratée) ·
      voisinage illisible (pas « abc ») · voisinage invalide (pas négatif) · pas d'horizon non numérique.
      Exemple réel de départ : le voisinage du 08-10-2026, ligne `sl,0.5,4,1.5,4.5,…`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Instructions mesurées non exécutées le 20-10-2026 : 159, 220-224, 299-300, 429-430,
      447-449, 457-459, 489.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance le programme ; écrit dans des dossiers temporaires.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    c, s = lancer(racine, P_PREP)
    attendre("PREPARER sans argument : son mode d'emploi, code 2", c, s, 2, "USAGE")
    d = dossier()
    refs = [f for f in os.listdir(os.path.join(racine, "donnees")) if f.startswith("REFERENTIEL_VALEURS") and f.endswith(".csv")]
    shutil.copy(os.path.join(racine, "donnees", refs[0]), d)
    c, s = lancer(racine, P_PREP, os.path.join(d, "registre_absent.csv"), SID, os.path.join(racine, VOISINAGE), "E99", d)
    attendre("PREPARER, registre absent : lecture ratée, code 1", c, s, 1, "REFUS : lecture ratée de")
    col, vois = lire(os.path.join(racine, VOISINAGE))
    for nom, champ, valeur, fragment in (
            ("pas illisible", "pas", "abc", "règle de voisinage illisible"),
            ("pas négatif", "pas", "-1", "règle de voisinage invalide")):
        # RECALÉ LE 11-11-2026 (mission VENTE) sur la ligne de l'OBJECTIF, même intention : la ligne du stop porte
        # désormais une `liste` (A-541, grille du 19-10-2026), qui remplace son pas ; un pas abîmé n'y est plus lu.
        lignes = [dict(l, **({champ: valeur} if l["parametre"] == "tp" else {})) for l in vois]
        f = ecrire(os.path.join(dossier(), "VOISINAGE.csv"), col, lignes)
        c, s = lancer(racine, P_PREP, os.path.join(racine, REGISTRE), SID, f, "E99", dossier())
        attendre("PREPARER, voisinage de l'objectif au %s : code 1" % nom, c, s, 1, "REFUS : " + fragment)
    # RECALÉ LE 27-11-2026 (lot W2e-FIX) : depuis le lot L2 (27-11-2026, A-1099), la ligne de l'HORIZON porte une
    # `liste` (« 5;10;15;20;25;aucune »), qui remplace son pas : un pas abîmé n'y était plus lu, et ce cas rougissait
    # depuis la fusion L1+L2. Même intention : la liste est vidée, le pas « cinq » redevient lu et doit être refusé.
    lignes = [dict(l, **({"pas": "cinq", "liste": ""} if l["parametre"] == "horizon" else {})) for l in vois]
    f = ecrire(os.path.join(dossier(), "VOISINAGE.csv"), col, lignes)
    c, s = lancer(racine, P_PREP, os.path.join(racine, REGISTRE), SID, f, "E99", dossier())
    attendre("PREPARER, pas d'horizon « cinq » : code 1", c, s, 1, "le pas de voisinage de l'horizon doit être un nombre entier")
    # LA MÊME INTENTION SUR LA LISTE (lot W2e-FIX) : une durée illisible écrite DANS la liste de l'horizon est refusée.
    lignes = [dict(l, **({"liste": "5;cinq;aucune"} if l["parametre"] == "horizon" else {})) for l in vois]
    f = ecrire(os.path.join(dossier(), "VOISINAGE.csv"), col, lignes)
    c, s = lancer(racine, P_PREP, os.path.join(racine, REGISTRE), SID, f, "E99", dossier())
    attendre("PREPARER, liste d'horizon « 5;cinq;aucune » : code 1", c, s, 1,
             "liste du voisinage de « horizon » : élément illisible")
    # « QUAND JOUER » (lot W2e-FIX, A-1079) : un mot inconnu dans sa liste est refusé, jamais joué « jamais » en silence.
    lignes = [dict(l, **({"liste": "toujours;TEMPETE"} if l["parametre"] == "quand_jouer" else {})) for l in vois]
    f = ecrire(os.path.join(dossier(), "VOISINAGE.csv"), col, lignes)
    c, s = lancer(racine, P_PREP, os.path.join(racine, REGISTRE), SID, f, "E99", dossier())
    attendre("PREPARER, quand_jouer « TEMPETE » : code 1", c, s, 1, "valeur « quand_jouer » illisible")


def cas_decliner(racine):
    """Provoque les refus de DECLINER.

    ① RÔLE — Éprouver les refus de DECLINER_LES_STRATEGIES, en ligne de commande et par import.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — Le registre et le tableau des variables de l'essai E01 existent.
    ⑤ SORTIE — Aucune valeur.
      [rend: 0]
    ⑥ TRAITEMENT — Sans argument · registre seul, sans référentiel · tableau absent · tableau vide · ligne du
      stop sans valeur (tableau réel du 08-10-2026, ligne `sl` vidée) · par import, `normaliser` et
      `valeur_au_registre` sur un paramètre inconnu.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Instructions mesurées non exécutées le 20-10-2026 : 187, 212, 261, 343, 413-414, 418-419,
      425-427, 459.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance le programme ; écrit dans des dossiers temporaires.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    c, s = lancer(racine, P_DECL)
    attendre("DECLINER sans argument : son mode d'emploi, code 2", c, s, 2, "USAGE")
    d = dossier()
    shutil.copy(os.path.join(racine, REGISTRE), d)
    c, s = lancer(racine, P_DECL, os.path.join(d, os.path.basename(REGISTRE)), os.path.join(racine, VARIABLES), dossier())
    attendre("DECLINER, registre sans référentiel à côté : code 1", c, s, 1, "il faut exactement un référentiel")
    c, s = lancer(racine, P_DECL, os.path.join(racine, REGISTRE), os.path.join(dossier(), "absent.csv"), dossier())
    attendre("DECLINER, tableau absent : lecture ratée, code 1", c, s, 1, "REFUS : lecture ratée de")
    col, var = lire(os.path.join(racine, VARIABLES))
    f = ecrire(os.path.join(dossier(), "vide.csv"), col, [])
    c, s = lancer(racine, P_DECL, os.path.join(racine, REGISTRE), f, dossier())
    attendre("DECLINER, tableau vide : code 1", c, s, 1, "le tableau est vide")
    lignes = [dict(l, **({"valeurs_a_essayer": ""} if l["parametre"] == "sl" else {})) for l in var]
    f = ecrire(os.path.join(dossier(), "sans_valeur.csv"), col, lignes)
    c, s = lancer(racine, P_DECL, os.path.join(racine, REGISTRE), f, dossier())
    attendre("DECLINER, ligne du stop sans valeur : code 1", c, s, 1, "ligne « sl » sans valeur à essayer")
    decl = importer(racine, P_DECL, "decliner_epreuve")
    noter("DECLINER.normaliser sur un paramètre inconnu : rien", decl.normaliser("inconnu", "4") is None)
    noter("DECLINER.valeur_au_registre sur un paramètre inconnu : rien", decl.valeur_au_registre("inconnu", {"inconnu": "4"}) is None)


def cas_epreuves_de_la_declinaison(racine):
    """Provoque les refus d'EPREUVES_DE_LA_DECLINAISON.

    ① RÔLE — Éprouver l'épreuve de la déclinaison elle-même : sans argument, et devant un sabotage
      inapplicable (texte absent du programme), qui doit la faire conclure en DÉFAUT.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — Le registre existe.
    ⑤ SORTIE — Aucune valeur.
      [rend: 0]
    ⑥ TRAITEMENT — Sous-processus sans argument (code 2) ; par import, la liste des sabotages remplacée par un
      seul sabotage dont le texte n'existe pas : code 1 et « INAPPLICABLE ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Instructions mesurées non exécutées le 20-10-2026 : 509-510, 523-525. Un sabotage dont le
      texte a disparu du programme ne prouve plus rien : l'épreuve doit le dire, pas le compter vert.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance l'épreuve ; joue ses épreuves une fois de plus par import (quelques secondes).
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    c, s = lancer(racine, P_EPDE)
    attendre("EPREUVES_DE_LA_DECLINAISON sans argument : code 2", c, s, 2, "USAGE")
    ep = importer(racine, P_EPDE, "epreuves_declinaison_epreuve")
    ep.SABOTAGES = [(ep.P_PREP, "texte introuvable", "CE TEXTE N'EXISTE DANS AUCUN PROGRAMME", "x")]
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        code = ep.main([os.path.join(racine, REGISTRE)])
    s = tampon.getvalue()
    attendre("EPREUVES_DE_LA_DECLINAISON, sabotage inapplicable : DÉFAUT, code 1", code, s, 1, "INAPPLICABLE  sabotage « texte introuvable »")


def combinatoire_reduite(racine, d, changer=None, fiche="%s-%s-0914" % (SID, ESSAI)):
    """Fabrique une combinatoire de trois versions réelles.

    ① RÔLE — Donner à JOUER_LES_VERSIONS une entrée courte, faite de vraies lignes.
    ② CONTEXTE D'APPEL — Les cas de JOUER en sous-processus.
    ③ ENTRÉE — `racine` · `d` : le dossier · `changer` : fonction qui modifie la liste des lignes, ou rien ·
      `fiche` : l'identifiant marqué identique à la fiche.
    ④ CONDITIONS D'ENTRÉE — Les trois versions de TROIS existent dans la combinatoire du dépôt.
    ⑤ SORTIE — UNE valeur : le chemin de la combinatoire écrite.
      [rend: 1]
    ⑥ TRAITEMENT — Garder les trois lignes, annoncer 3 versions, marquer `fiche`, appliquer `changer`, écrire.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un rejeu de trois versions dure quelques secondes ; le rejeu complet n'est joué qu'une fois.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit un fichier temporaire.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    col, toutes = lire(os.path.join(racine, COMBINATOIRE))
    lignes = [dict(l) for l in toutes if l["id_version"] in TROIS]
    for l in lignes:
        l["versions_dans_l_essai"] = str(len(lignes))
        l["version_de_la_fiche"] = "OUI" if l["id_version"] == fiche else ""
    if changer:
        lignes = changer(lignes)
    return ecrire(os.path.join(d, "COMBINATOIRE_%s_%s.csv" % (SID, ESSAI)), col, lignes)


def cas_jouer_dehors(racine):
    """Provoque, en ligne de commande, les refus de JOUER_LES_VERSIONS atteignables avec de vraies données.

    ① RÔLE — Éprouver les contrôles d'entrée, le calibrage, la marge de cours, la fusion, et les deux issues
      de la comparaison au témoin sur une combinatoire réduite.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — La combinatoire et le témoin de l'essai E01 existent.
    ⑤ SORTIE — Aucune valeur.
      [rend: 0]
    ⑥ TRAITEMENT — Un cas par refus ; puis le rejeu réduit sans témoin (code 0, « AUCUN TÉMOIN ») et avec un
      témoin réel abîmé d'un euro sur la version 0500 (code 1, « rien n'est écrit », aucun fichier écrit).
    ⑦ UNITÉ — Des euros pour le témoin abîmé.
    ⑧ POURQUOI — Les 20 refus de JOUER_LES_VERSIONS n'étaient exécutés par aucune épreuve (mesure du
      20-10-2026) ; et l'ancienne épreuve restait verte quand on retirait la comparaison au témoin (K1).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance le programme ; écrit dans des dossiers temporaires.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    c, s = lancer(racine, P_JOUER)
    attendre("JOUER sans argument : son mode d'emploi, code 1", c, s, 1, "USAGE")

    def un_cas(nom, changer, fragment, code_attendu=1, fiche="%s-%s-0914" % (SID, ESSAI), sortie_existante=False,
               temoin=None):
        """Lance JOUER_LES_VERSIONS sur une combinatoire réduite et juge le cas.

        ① RÔLE — Jouer un refus de JOUER_LES_VERSIONS en ligne de commande, sur trois versions réelles.
        ② CONTEXTE D'APPEL — `cas_jouer_dehors`, une fois par cas.
        ③ ENTRÉE — `nom` · `changer` : fonction qui modifie les lignes, ou rien · `fragment` : texte fixe exigé ·
          `code_attendu` · `fiche` : la version marquée identique à la fiche · `sortie_existante` : vrai pour créer
          d'avance le fichier de résultats · `temoin` : fonction qui écrit un témoin dans le dossier, ou rien.
        ④ CONDITIONS D'ENTRÉE — Les trois versions de TROIS existent dans la combinatoire du dépôt.
        ⑤ SORTIE — TROIS valeurs : le dossier du cas, le chemin du fichier de résultats, le code de sortie.
          [rend: 3]
        ⑥ TRAITEMENT — ① fabriquer la combinatoire · ② écrire le témoin s'il y a lieu · ③ créer le fichier de
          résultats s'il y a lieu · ④ lancer · ⑤ juger par `attendre`.
        ⑦ UNITÉ — Un code de sortie.
        ⑧ POURQUOI — Un dossier par cas : un cas ne voit jamais les fichiers d'un autre.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit dans un dossier temporaire ; lance un programme ; note.
        ⑪ TERMINAISON — Rend la main ; `lancer` borne la durée.
          [sort: non]
        """
        d = dossier()
        f = combinatoire_reduite(racine, d, changer, fiche)
        if temoin is not None:
            temoin(d)
        f_out = os.path.join(d, "RESULTATS.csv")
        if sortie_existante:
            open(f_out, "w").close()
        c, s = lancer(racine, P_JOUER, ".", f, f_out)
        attendre(nom, c, s, code_attendu, fragment)
        return d, f_out, c

    def sur_0500(**changements):
        """Rend une fonction qui modifie la version 0500 de la combinatoire réduite.

        ① RÔLE — Viser une version qui n'est pas celle de la fiche.
        ② CONTEXTE D'APPEL — `cas_jouer_dehors`, pour les cas qui doivent passer le contrôle de la version identique.
        ③ ENTRÉE — `changements` : les colonnes à remplacer et leurs nouvelles valeurs.
        ④ CONDITIONS D'ENTRÉE — La version 0500 fait partie de TROIS.
        ⑤ SORTIE — UNE valeur : la fonction, qui prend la liste des lignes et rend la liste modifiée.
          [rend: 1]
        ⑥ TRAITEMENT — Remplacer les colonnes de la seule ligne dont l'identifiant finit par « -0500 ».
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Le 20-10-2026, la première écriture modifiait la dernière ligne, qui est la version 0914 de la
          fiche : le programme s'arrêtait plus tôt, pour une autre raison.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        # La version 0500 n'est pas celle de la fiche : la modifier n'arrête pas le programme au contrôle de
        # la version identique (le 20-10-2026, la première écriture modifiait la dernière ligne, qui est 0914).
        return lambda L: [dict(l, **changements) if l["id_version"].endswith("-0500") else l for l in L]

    def sur_0914(**changements):
        """Rend une fonction qui modifie la version 0914, celle de la fiche.

        ① RÔLE — Viser la version identique à la fiche, jouée avant le contrôle de la marge de cours.
        ② CONTEXTE D'APPEL — `cas_jouer_dehors`, pour les refus que seule cette version atteint (porte 0, valeurs absentes).
        ③ ENTRÉE — `changements` : les colonnes à remplacer et leurs nouvelles valeurs.
        ④ CONDITIONS D'ENTRÉE — La version 0914 fait partie de TROIS.
        ⑤ SORTIE — UNE valeur : la fonction, qui prend la liste des lignes et rend la liste modifiée.
          [rend: 1]
        ⑥ TRAITEMENT — Remplacer les colonnes de la seule ligne dont l'identifiant finit par « -0914 ».
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Lu dans JOUER_LES_VERSIONS : la version identique est jouée avant la marge ; un défaut posé
          sur une autre version est arrêté d'abord par la marge.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        return lambda L: [dict(l, **changements) if l["id_version"].endswith("-0914") else l for l in L]

    un_cas("JOUER, fichier de résultats déjà présent", None, "le fichier de résultats existe déjà", sortie_existante=True)
    un_cas("JOUER, combinatoire vide", lambda L: [], "la combinatoire est vide")
    un_cas("JOUER, deux stratégies", lambda L: L[:-1] + [dict(L[-1], strategie="AUTRE")], "plusieurs stratégies ou essais")
    un_cas("JOUER, identifiant en double", lambda L: L[:-1] + [dict(L[-1], id_version=L[0]["id_version"])], "identifiants de version en double")
    un_cas("JOUER, nombre annoncé faux", lambda L: [dict(l, versions_dans_l_essai="4") for l in L], "la combinatoire annonce")
    un_cas("JOUER, univers vide", lambda L: L[:-1] + [dict(L[-1], univers="")], "univers vide pour")
    un_cas("JOUER, valeur écrite deux fois", lambda L: L[:-1] + [dict(L[-1], univers="TTE,TTE")], "valeur écrite deux fois dans l'univers")
    un_cas("JOUER, aucune version identique à la fiche", None, "0 versions marquées identiques à la fiche", fiche="aucune")
    # (20-11-2026, M4 du RELU e77edfacf) la fiche est lue et passée au contrat AVANT le calibrage : une stratégie absente
    # du registre s'arrête là, avant le juge. Le refus « le juge ne se calibre pas » est éprouvé par le faux juge
    # (`cas_jouer_dedans`, ligne de juge absente).
    un_cas("JOUER, stratégie inconnue : absente du registre, arrêt avant le calibrage",
           lambda L: [dict(l, strategie="STRATEGIE-INCONNUE", id_version="STRATEGIE-INCONNUE-" + l["id_version"]) for l in L],
           ("fiche STRATEGIE-INCONNUE absente du registre",))
    un_cas("JOUER, version marquée identique qui ne l'est pas", None, "identique à la fiche, ne retrouve pas la fiche",
           fiche="%s-%s-0001" % (SID, ESSAI))
    # LA FIN DE LA PÉRIODE SE CALCULE (plan V7, bloc 5g, 11-11-2026) : un horizon de 500 séances la ramène de près
    # de deux ans. Jusqu'au 27-11-2026, le recul était borné par donnees/combinatoires/RECUL_MAXIMUM_DE_LA_FIN.csv (26,
    # provisoire) : refus. Depuis A-1100 (Jean-Luc, 27-11-2026 à 19h29, « 1 »), le recul permis est CALCULÉ = délai le
    # plus long + 1 = 501 : la fin recule SANS refus (mesuré le 27-11-2026 sur le maître : 402 séances de recul, code 0).
    # La protection D6 contre un horizon faux disparaît : signalé dans la note du lot L1. Un horizon que les cours ne
    # peuvent pas porter du tout refuse toujours, « pas assez de cours ».
    # (27-11-2026, lot L1-CORR, A-1078) LA MOULINETTE NE LIT PLUS QUE LES 70 % MOINS LA BANDE, et la bande vaut au moins
    # l'horizon (`coupure_70_30`) : sur les 644 séances de la fiche, 500 séances de bande ne laissent rien. Le recul
    # calculé s'éprouve donc à 100 séances (bande 100, recul permis 101 : un recul fixe de 26 refuserait) ; la marge
    # insuffisante à 300 (bande 300 : 150 séances lues, moins que 301 + 1) ; et 5000 refuse par la bande.
    un_cas("JOUER, horizon de 100 séances : recul permis CALCULÉ (101, A-1100), la fin recule sans refus",
           sur_0500(horizon="100"), ("au plus 101 (calculé", "ramenée par"), code_attendu=0)
    un_cas("JOUER, horizon de 300 séances : aucune fin possible, marge de cours insuffisante dans les 70 %",
           sur_0500(horizon="300"), "pas assez de cours après la période")
    un_cas("JOUER, horizon de 5000 séances : la bande retirée mange toute la partie de réglage, refus",
           sur_0500(horizon="5000"), "aucune séance des 70 % ne reste avant la bande retirée")
    # DEPUIS LE 02-12-2026 (A-1150, lot SORTIR) : « 1.5 » dans une combinatoire est une FRACTION légitime (+150 % pour
    # l'objectif) ; la fusion l'écrit « 150.0% » (COMMUN.seuil_de_version_pour_la_fiche) et la « fusion fausse » d'avant
    # n'est plus atteinte par une valeur de fiche. Le cas éprouve désormais le STOP de 150 % : impossible (critère A5),
    # refusé par le contrat avant tout jeu, version et case nommées.
    d, f_out, _ = un_cas("JOUER, stop écrit 1.5 (150 %) : le contrat refuse la version (A5)",
                         sur_0500(sl="1.5"),
                         ("ne suivent pas le contrat de stratégie", "%s-%s-0500 — sl" % (SID, ESSAI), "critère A5"))
    noter("JOUER, version refusée : aucun fichier provisoire ni de résultats", not os.path.exists(f_out + ".en_cours") and not os.path.exists(f_out))
    # (20-11-2026, M5 du RELU e77edfacf) CHAQUE VERSION fusionnée passe le contrat de stratégie AVANT le calibrage et
    # avant tout jeu : un horizon 0 ou un code inconnu du référentiel y est refusé, la version et la case nommées.
    # Jusqu'au 20-11-2026, ces quatre cas atteignaient plus loin la fusion fausse (« horizon lu '0' »), « valeurs
    # absentes des cours », la marge de cours et la porte 0 : ces refus restent éprouvés par le cas « objectif écrit
    # 1.5 » (fusion fausse), le cas « horizon de 5000 séances » (marge) et le faux juge (valeurs absentes, porte 0).
    un_cas("JOUER, horizon 0 sur une version : le contrat la refuse, version et case nommées", sur_0500(horizon="0"),
           ("ne suivent pas le contrat de stratégie", "%s-%s-0500 — horizon" % (SID, ESSAI), "Rien n'est joué"))
    un_cas("JOUER, un code inconnu dans la version identique à la fiche : le contrat la refuse, case univers nommée",
           sur_0914(univers="ZZZ"), ("%s-%s-0914 — univers : mnémonique(s) absent(s) du référentiel : ZZZ" % (SID, ESSAI),))
    un_cas("JOUER, un code inconnu dans une autre version : le contrat la refuse, case univers nommée",
           sur_0500(univers="ZZZ"), ("%s-%s-0500 — univers : mnémonique(s) absent(s) du référentiel : ZZZ" % (SID, ESSAI),))
    un_cas("JOUER, horizon 0 sur la version identique à la fiche : le contrat la refuse", sur_0914(horizon="0"),
           ("%s-%s-0914 — horizon" % (SID, ESSAI),))
    d, f_out, c = un_cas("JOUER, combinatoire réduite sans témoin : écrit, code 0", None, "AUCUN TÉMOIN DE RÉSULTATS", code_attendu=0)
    noter("JOUER, sans témoin : le fichier de résultats est écrit", c == 0 and os.path.exists(f_out))
    # (27-11-2026, lot L1-CORR, A-1078) LES TROIS VRAIES LIGNES JOUÉES SUR LA PARTIE DE RÉGLAGE : elles servent de témoin
    # au cas « abîmé d'un euro » — le témoin du dépôt (08-10-2026) porte la période ENTIÈRE et n'est plus comparable.
    f_trois = os.path.join(dossier(), "TROIS_JOUEES.csv")
    if c == 0 and os.path.exists(f_out):
        shutil.copyfile(f_out, f_trois)
    _col_r, _jouees = lire(f_trois) if os.path.exists(f_trois) else ([], [])
    # RECALÉ LE 04-12-2026 (réunion 5, R6-3 et R6-4 du RELU Cowork c2db2c4d5) : depuis le lot V (A-1068 (c)), les
    # colonnes « _70 » portent le gain JUGÉ, glissement payé, et celles de la période le gain frais et taxe seuls (comparé
    # au témoin) ; l'égalité des gains ne peut plus tenir. Ce qui prouve « rien des 30 % » reste : la fin jouée avant la
    # frontière et le MÊME nombre d'opérations ; le gain jugé est PLUS BAS (le glissement se paie, il ne se reçoit pas).
    noter("JOUER, sans témoin : rien des 30 % — fin jouée avant la frontière, mêmes opérations que les « _70 », gain "
          "« _70 » plus bas (glissement payé)",
          len(_jouees) == 3 and all(l["periode_fin"] < l["frontiere_70_30"] and l["operations"] == l["operations_70"]
                                    and float(l["gain_net_euros_70"]) < float(l["gain_net_euros"])
                                    for l in _jouees), str([(l["periode_fin"], l["frontiere_70_30"], l["operations"], l["operations_70"], l["gain_net_euros"], l["gain_net_euros_70"]) for l in _jouees]))

    def temoin_abime(d):
        """Écrit dans un dossier un témoin réel réduit, abîmé d'un euro.

        ① RÔLE — Fabriquer le témoin qui doit faire arrêter JOUER_LES_VERSIONS (cassure K1).
        ② CONTEXTE D'APPEL — `cas_jouer_dehors`, par `un_cas`, après la combinatoire.
        ③ ENTRÉE — `d` : le dossier du cas.
        ④ CONDITIONS D'ENTRÉE — Le témoin du dépôt porte les trois versions de TROIS.
        ⑤ SORTIE — Aucune valeur.
          [rend: 0]
        ⑥ TRAITEMENT — Garder les trois lignes réelles du témoin, ajouter 1 euro au gain net de la version 0500,
          écrire sous le nom que JOUER cherche à côté de la combinatoire.
        ⑦ UNITÉ — Des euros.
        ⑧ POURQUOI — Un témoin bâti de vraies lignes ne peut échouer que par l'euro ajouté (R-732).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit un fichier temporaire.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        # (27-11-2026, A-1078) le témoin est fait des trois lignes RÉELLEMENT jouées sur la partie de réglage par le cas
        # « sans témoin » (même période) ; celui du dépôt, de la période entière, ne se compare plus (cas suivant).
        col, tem = _col_r, _jouees
        garde = [dict(l) for l in tem if l["id_version"] in TROIS]
        for l in garde:
            if l["id_version"].endswith("-0500"):
                l["gain_net_euros"] = "%.2f" % (float(l["gain_net_euros"]) + 1)
        ecrire(os.path.join(d, os.path.basename(TEMOIN)), col, garde)

    # Le détail de l'écart est exigé aussi (cassure M2 de Cowork, 9702048) ; le montant est relu dans le témoin,
    # jamais recopié (R-708 : un chiffre qui existe ailleurs ne se recopie pas).
    vrai = ([l for l in _jouees if l["id_version"].endswith("-0500")] or [{"id_version": "?", "gain_net_euros": "nan"}])[0]
    detail = "%s gain_net_euros : %s au lieu de %.2f" % (vrai["id_version"], vrai["gain_net_euros"], float(vrai["gain_net_euros"]) + 1)
    d, f_out, _ = un_cas("JOUER, témoin réel abîmé d'un euro : arrêt",
                         None, ("les résultats ne retrouvent pas le témoin : rien n'est écrit", detail), temoin=temoin_abime)
    noter("JOUER, témoin abîmé : aucun fichier de résultats", not os.path.exists(f_out) and not os.path.exists(f_out + ".en_cours"))

    # (27-11-2026, lot L1-CORR, A-1078) LE TÉMOIN DU DÉPÔT, fait le 08-10-2026 sur la période ENTIÈRE de la fiche, n'est
    # plus comparable : la moulinette ne joue que les 70 % moins la bande. Arrêt, la raison nommée, rien n'est écrit.
    def temoin_du_depot(d):
        col, tem = lire(os.path.join(racine, TEMOIN))
        ecrire(os.path.join(d, os.path.basename(TEMOIN)), col, [dict(l) for l in tem if l["id_version"] in TROIS])
    d, f_out, _ = un_cas("JOUER, témoin du dépôt (période entière) : NON COMPARABLE, arrêt", None,
                         ("TÉMOIN NON COMPARABLE : 3 version(s)", "témoin à refaire sur la partie de réglage",
                          "rien n'est écrit"), temoin=temoin_du_depot)

    # LE TÉMOIN SE COMPARE SOUS SON BARÈME (A-550, superviseur R-759, C15, 29-10-2026). Deux témoins FAUX, faits des trois
    # vraies lignes : ① sans étiquette de barème -> arrêt ; ② étiqueté d'un autre barème (le forfait de 300 €) -> l'écart
    # entre les deux barèmes n'est plus la taxe -> arrêt. Le témoin intact, lui, passe : le cas « témoin abîmé d'un euro »
    # ne rougit que sur l'euro ajouté (son détail est exigé).
    def temoin_etiquete(etiquette):
        def ecrire_le(d):
            col, tem = lire(os.path.join(racine, TEMOIN))
            garde = [dict(l) for l in tem if l["id_version"] in TROIS]
            if etiquette is None:
                col = [c for c in col if c != "bareme"]
                for l in garde:
                    l.pop("bareme", None)
            else:
                for l in garde:
                    l["bareme"] = etiquette
            ecrire(os.path.join(d, os.path.basename(TEMOIN)), col, garde)
        return ecrire_le

    d, f_out, _ = un_cas("JOUER, témoin sans barème : arrêt", None,
                         "ne dit pas sous quel barème des frais il a été fait", temoin=temoin_etiquete(None))
    d, f_out, _ = un_cas("JOUER, témoin étiqueté d'un autre barème : l'écart n'est pas la taxe, arrêt", None,
                         "l'écart au témoin n'est pas expliqué par la taxe : rien n'est écrit",
                         temoin=temoin_etiquete("HIST_FORFAIT_300"))
    noter("JOUER, témoin d'un autre barème : aucun fichier de résultats",
          not os.path.exists(f_out) and not os.path.exists(f_out + ".en_cours"))


def faux_juge(base, racine, **reglages):
    """Fabrique un faux juge des stratégies, pour atteindre les refus internes de JOUER_LES_VERSIONS.

    ① RÔLE — Remplacer le module `JUGE_DES_STRATEGIES` par un objet qui rend des situations choisies.
    ② CONTEXTE D'APPEL — `cas_jouer_dedans`.
    ③ ENTRÉE — `base` : la racine que JOUER croira être le dépôt · `racine` : le dépôt éprouvé, dont le VRAI juge
      prête ses fonctions de traduction de l'univers · `reglages` : `ailleurs` (vrai : le faux juge
      dit venir d'un autre dossier), `porte` (ok, manques, bornes) ou une fonction de la fiche, `inconnus`,
      `n` (nombre d'opérations), `registre` (chemin du registre à lire), `refus_lecture` (vrai : le lecteur
      refuse la lecture, comme le vrai juge quand des lignes sont mises à part, 27-10-2026).
      Les situations que de vraies données atteignent (porte 0, valeurs absentes) sont AUSSI jouées en
      sous-processus par `cas_jouer_dehors` ; elles restent ici pour éprouver la logique seule.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le module fabriqué.
      [rend: 1]
    ⑥ TRAITEMENT — Créer un module, poser chaque fonction que JOUER appelle. La lecture de la case univers
      (`est_la_composition_du_jour`) RENVOIE à la fonction du vrai juge de `racine`, jamais recopiée.
    ⑦ UNITÉ — Les opérations, la réussite en pourcents, le gain en euros, comme le vrai juge.
    ⑧ POURQUOI — Ces refus protègent contre un juge ou des données incohérents ; de vraies données
      cohérentes ne peuvent pas les produire. On éprouve donc la logique de JOUER, pas le juge.
    ⑨ CE QUI CLOCHE — Le faux juge ne prouve pas que le vrai produit ces situations. Une fonction du juge que JOUER
      appelle sans que le faux juge la pose interrompt la famille (AttributeError) : mesuré le 02-12-2026 sur 403141ea4,
      passage 46970904919. `valeurs_jouees`, `dans_l_indice` et `jeton_de_reglage` ne sont pas posés : aucun cas de la
      famille ne les atteint (univers « TTE », jamais la composition du jour ; hors de la fenêtre du regard unique).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    J = types.ModuleType("JUGE_DES_STRATEGIES")
    dossier_j = os.path.join(dossier(), "programmes") if reglages.get("ailleurs") else os.path.join(base, "programmes")
    J.__file__ = os.path.join(dossier_j, "JUGE_DES_STRATEGIES.py")
    bornes = ("2024-01-02", "2026-07-10")
    # (12-11-2026) JOUER hache les séances du fichier de cours jusqu'à la fin de la fiche : le faux fichier existe
    J.fichiers_de_cours = lambda b: [os.path.join(b, "cours")]
    # (27-11-2026, A-1076) le contrôle de couverture exige des séances aux deux bouts de la période de la fiche : la
    # première et la dernière séance de ses bornes s'ajoutent aux 30 séances d'août 2026 (la marge après la fin).
    # (27-11-2026, lot L1-CORR, A-1078) la moulinette ne lit plus que les cours de la partie de réglage : la marge après
    # la fin des achats vient de juin 2026, AVANT la fin de la fiche (la dernière séance lue, rendue plus bas).
    J.charger_cours = lambda f: {"TTE": [{"date": bornes[0]}] + [{"date": "2026-06-%02d" % k} for k in range(1, 31)] +
                                        [{"date": bornes[1]}]}
    # JOUER_LES_VERSIONS lit les cours par le lecteur unique, comme le juge, depuis le 27-10-2026 (A-577, étape 1) :
    # le faux juge rend les mêmes séances et une lecture neutre — aucun passage, aucun trou, aucun défaut.
    def lire_par_le_lecteur(b, f, m, jusqu_au=None):
        if reglages.get("refus_lecture"):
            raise ValueError("le lecteur unique a mis 1 ligne(s) de cours à part dans %s : rien n'est jugé" % f)
        return J.charger_cours(f), {"passages": {}, "trous": {}, "composition": False}
    J.lire_par_le_lecteur = lire_par_le_lecteur
    J.table_mnemoniques = lambda f: {"TTE": "TTE"}
    J.cle_valeur = lambda m: m
    # le module de jugement (coupure 70/30, mission TRI du 11-11-2026) : le faux juge rend une coupure fixe
    # (12-11-2026) : la frontière vient de `frontiere_de_la_fiche`, que la coupure reçoit
    J.charger_module = lambda f, nom: types.SimpleNamespace(
        frontiere_de_la_fiche=lambda fiche, seances, bornes: "2025-06-02",
        # (27-11-2026, A-1078) la dernière séance lue de la partie de réglage : fixe, la fin de la fiche
        fin_de_la_partie_de_reglage=lambda sea, horizon, frontiere: (bornes[1], 21),
        # (04-12-2026, réunion 5) `partie_de_reglage` convertit au gain jugé (lot V) : les « op » du faux jeu, telles quelles
        operations_au_gain_juge=lambda ops, exiger=True: ops,
        coupure_70_30=lambda ops, sea, horizon=None, frontiere=None: {
            "frontiere": frontiere, "embargo_seances": 21, "res_70": {"n": 1, "wr_exact": 100.0, "net": 10.0}}) \
        if nom == "jug" else (types.SimpleNamespace(       # (19-11-2026, I2) JOUER lit le CONTENU du barème par ce module
            _lire_un_tableau=lambda f, c: [{"nom_bareme": "HIST_COURTAGE_SANS_TTF", "taux_fraction": "0.0015"}])
            if nom == "pos" else None)
    J.lire_horizon = lambda x: int(x)
    J.empreinte = lambda chemin: "0000000000000000"
    # le signal que la fiche nomme (A-542, 30-10-2026) : le faux juge n'en lit pas, son faux `jouer` n'en a pas besoin
    J.signal_de_la_fiche = lambda b, f: None
    # (28-11-2026, réunion I1) JOUER demande au juge le découpage du jour même d'une fiche « quand jouer » (A-1105,
    # lot W2e-FIX) ; la fiche du faux juge joue « toujours » : aucun découpage, comme le vrai juge le rend (None).
    J.decoupage_pour_la_fiche = lambda b, f: None
    # (27-11-2026, lot L1-CORR) la fenêtre du regard unique : le faux juge joue 2024-2026, hors fenêtre, sans reçu
    J.touche_la_fenetre_du_regard_unique = lambda premiere, derniere: False
    # le barème des verdicts (A-550, 29-10-2026) : le faux juge n'a pas de module des positions, il en donne le nom
    J.bareme_des_verdicts = lambda bareme, mod: bareme or "HIST_COURTAGE_SANS_TTF"
    J.trouver = lambda b, motif: reglages.get("registre") if motif == NOM_DU_REGISTRE_DES_STRATEGIES else "fichier"
    porte = reglages.get("porte", (True, [], bornes))
    J.porte_0 = porte if callable(porte) else (lambda f: porte)
    def jouer(f, cours, mnemo, sig, pos, periode=None, lecture=None):
        # JOUER doit jouer comme `main` du juge, avec la lecture (superviseur du 27-10-2026 : un `lecture=` oublié ne
        # se voyait qu'au calibrage sur le maître, jamais ici).
        if lecture is None:
            raise RuntimeError("faux juge : jouer appelé sans la lecture")
        return ["op"], reglages.get("inconnus", [])
    J.jouer = jouer
    n = reglages.get("n", 1)
    J.resumer = lambda ops: {"n": n, "wr": 100.0, "net": 10.0, "wr_exact": 100.0}
    J.pourcent = lambda t: float(t)
    J.lire_horizon = lambda t: int(t)
    # (14-11-2026, CARNET partie 1) JOUER écrit l'empreinte des réglages de chaque version, par le juge : le faux juge
    # en rend une fixe — c'est la logique de JOUER qu'on éprouve ici, l'empreinte l'est par
    # tests/EPREUVES_UN_IDENTIFIANT_UNE_EMPREINTE_Sam_14-11-2026.py et par T1e de l'épreuve du tri
    J.lire_module_du_jour = lambda b: (lambda chemin, rang=None: None)
    J.empreinte_des_reglages = lambda ligne, lire_module: ("0" * 16, True)
    # (02-12-2026, lot UNIVERS2, passage 46970904919) JOUER lit la case univers par le juge (`valeurs_de_l_univers`,
    # le contrôle de la fin) : le faux juge RENVOIE à la fonction du vrai juge du dépôt éprouvé — deux implémentations
    # d'une même chose divergent toujours (R-708). Le vrai juge n'est pas posé dans `sys.modules` : importé à part.
    vrai = importer(racine, "programmes/JUGE_DES_STRATEGIES.py", "juge_vrai_pour_le_faux_juge")
    J.est_la_composition_du_jour = vrai.est_la_composition_du_jour
    return J


def cas_jouer_dedans(racine):
    """Provoque, par import et avec un faux juge, les refus internes de JOUER_LES_VERSIONS.

    ① RÔLE — Éprouver les refus que de vraies données ne peuvent pas atteindre.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur.
      [rend: 0]
    ⑥ TRAITEMENT — Pour chaque cas : une combinatoire de deux versions, un registre d'une ou deux fiches, un
      faux juge, puis `main` de JOUER appelé dans ce processus ; on exige le code 1 et le message, ou
      l'erreur levée et son message, et qu'aucun fichier ne reste. Enfin `controler_fusion` appelé seul.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Instructions mesurées non exécutées le 20-10-2026 : 194, 196, 352, 360, 389, 393, 398, 402, 442.
    ⑨ CE QUI CLOCHE — Voir `faux_juge`, ⑨.
    ⑩ EFFET — Écrit dans des dossiers temporaires ; modifie `sys.modules` et `sys.argv` le temps d'un cas.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    jouer = importer(racine, P_JOUER, "jouer_les_versions_epreuve")
    colonnes = ["id_version", "strategie", "essai", "tp", "sl", "horizon", "univers", "versions_dans_l_essai", "version_de_la_fiche"]
    deux = [{"id_version": "F-E01-1", "strategie": "F", "essai": "E01", "tp": "0.04", "sl": "0.025", "horizon": "20",
             "univers": "TTE", "versions_dans_l_essai": "2", "version_de_la_fiche": "OUI"},
            {"id_version": "F-E01-2", "strategie": "F", "essai": "E01", "tp": "0.05", "sl": "0.025", "horizon": "20",
             "univers": "TTE", "versions_dans_l_essai": "2", "version_de_la_fiche": ""}]
    fiche = {"id": "F", "tp": "0.04", "sl": "0.025", "horizon": "20", "univers": "TTE"}

    def un_cas(nom, fragment, nb_fiches=1, ligne_juge="1 operations . 100.0 % de reussite . +10.00 EUR", leve=False,
               derniere=None, code_attendu=1, **reglages):
        """Appelle `main` de JOUER_LES_VERSIONS dans ce processus, avec un faux juge, et juge le cas.

        ① RÔLE — Jouer un refus interne de JOUER_LES_VERSIONS.
        ② CONTEXTE D'APPEL — `cas_jouer_dedans`, une fois par cas.
        ③ ENTRÉE — `nom` · `fragment` : texte fixe exigé · `nb_fiches` : nombre de fois où la fiche figure au registre ·
          `ligne_juge` : ce que le calibrage du juge est censé avoir affiché · `leve` : vrai si le refus est une
          erreur levée et non un code · `derniere` : None, ou les cases qui changent dans la DERNIÈRE ligne de la
          fiche (n°83, 05-11-2026 : une ligne ajoutée au registre, la dernière fait foi) · `reglages` : passés à
          `faux_juge`.
        ④ CONDITIONS D'ENTRÉE — `jouer` est le module importé de la racine.
        ⑤ SORTIE — Aucune valeur.
          [rend: 0]
        ⑥ TRAITEMENT — ① fabriquer un dépôt factice, un registre, une combinatoire de deux versions · ② poser le
          faux juge dans `sys.modules`, les arguments dans `sys.argv`, un calibrage qui rend `ligne_juge` ·
          ③ appeler `main` · ④ TOUT rétablir dans un `finally` · ⑤ exiger le code `code_attendu` (1 ; 4 pour le
          résultat « aucune opération », 02-12-2026) ou l'erreur, le fragment, et qu'aucun fichier ne reste.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Ces refus ne s'atteignent pas avec de vraies données cohérentes.
        ⑨ CE QUI CLOCHE — Voir `faux_juge`, ⑨.
        ⑩ EFFET — Écrit dans un dossier temporaire ; modifie `sys.modules`, `sys.argv`, `jouer.calibrer_par_le_juge` et
          `CONTRATS_DES_FICHIERS.manques_du_contrat` (neutralisé, 20-11-2026) le temps du cas.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        d = dossier()
        base = os.path.join(d, "depot")
        os.makedirs(os.path.join(base, "programmes"))
        open(os.path.join(base, "cours"), "w", encoding="utf-8").write("valeur,date\n")   # le faux fichier de cours
        # (le réglage du recul maximum n'est plus recopié ici : JOUER le calcule depuis le 27-11-2026, A-1100)
        f_reg = ecrire(os.path.join(d, "registre.csv"), list(fiche),
                       [fiche] * (nb_fiches - 1) + [dict(fiche, **(derniere or {}))])
        f_comb = ecrire(os.path.join(d, "COMBINATOIRE_F_E01.csv"), colonnes, deux)
        f_out = os.path.join(d, "RESULTATS.csv")
        J = faux_juge(os.path.abspath(base), racine, registre=f_reg, **reglages)
        avant_mod, avant_argv, avant_cal = sys.modules.get("JUGE_DES_STRATEGIES"), sys.argv, jouer.calibrer_par_le_juge
        sys.modules["JUGE_DES_STRATEGIES"] = J
        sys.argv = ["JOUER_LES_VERSIONS.py", base, f_comb, f_out]
        # `cours` : --cours=, 11-11-2026 ; `essai`, `partie` (la partie de réglage, 27-11-2026)
        jouer.calibrer_par_le_juge = lambda b, i, cours=None, essai=False, partie=None: (True, ligne_juge)
        # LE CONTRAT DE STRATÉGIE EST NEUTRALISÉ (20-11-2026) : JOUER l'appelle avec le juge reçu, et le faux juge n'en
        # porte pas les fonctions (mesuré le 20-11-2026 sur e77edfacf : « AttributeError … no attribute 'VIDE' », la
        # famille interrompue au deuxième cas). Le contrat dans JOUER est éprouvé par
        # tests/EPREUVES_DU_CONTRAT_DE_STRATEGIE_Jeu_19-11-2026.py (E15, E16, E20) ; ici, la logique de JOUER seule.
        import CONTRATS_DES_FICHIERS as _CT
        avant_contrat = _CT.manques_du_contrat
        _CT.manques_du_contrat = lambda *a, **k: []
        # LES TYPES DE MARCHÉ ET LES MESURES PAR TYPE SONT NEUTRALISÉS (lot M, 03-12-2026) : la base factice n'a ni figé
        # ni indice, et le faux `jouer` rend des opérations « op » sans dates. Ils sont éprouvés par
        # tests/EPREUVES_DU_LOT_M_Jeu_03-12-2026.py (M1, M2, M3, M7) ; ici, la logique de JOUER seule, comme le contrat.
        avant_lot_m = (jouer.lire_les_types_de_marche, jouer.mesures_par_type, jouer.operations_au_dela_de_l_alerte)
        # (04-12-2026, réunion 5, R6-4 du RELU Cowork c2db2c4d5) LA MÊME NEUTRALISATION pour ce que la réunion 2 (E4-3 :
        # seuil lu dans la loi, types perdants) et le lot R3B (retirées par la purge) ont ajouté au jeu : le faux juge
        # n'a ni loi ni opérations datées. Éprouvés par tests/EPREUVES_DE_LA_REUNION_2_E4_Jeu_03-12-2026.py et le lot R3B.
        avant_reu2 = (jouer.seuil_du_type_perdant, jouer.types_perdants_70, jouer.retirees_par_la_purge_70)
        jouer.seuil_du_type_perdant = lambda base, mj: 0.05
        jouer.types_perdants_70 = lambda *a, **k: {}
        jouer.retirees_par_la_purge_70 = lambda *a, **k: 0
        jouer.lire_les_types_de_marche = lambda b, mj, case, seances: {"apres_coup": {}, "jour_meme": {}}
        jouer.mesures_par_type = lambda *a, **k: {}
        jouer.operations_au_dela_de_l_alerte = lambda *a, **k: 0
        tampon, code, erreur = io.StringIO(), None, ""
        try:
            with contextlib.redirect_stdout(tampon):
                code = jouer.main()
        except ValueError as e:
            erreur = str(e)
        finally:
            _CT.manques_du_contrat = avant_contrat
            jouer.lire_les_types_de_marche, jouer.mesures_par_type, jouer.operations_au_dela_de_l_alerte = avant_lot_m
            jouer.seuil_du_type_perdant, jouer.types_perdants_70, jouer.retirees_par_la_purge_70 = avant_reu2
            jouer.calibrer_par_le_juge = avant_cal
            sys.argv = avant_argv
            if avant_mod is None:
                sys.modules.pop("JUGE_DES_STRATEGIES", None)
            else:
                sys.modules["JUGE_DES_STRATEGIES"] = avant_mod
        texte = tampon.getvalue() + erreur
        reste = os.path.exists(f_out) or os.path.exists(f_out + ".en_cours")
        ok = (bool(erreur) if leve else code == code_attendu) and fragment in texte and not reste
        noter(nom, ok, "code %s · erreur %r · fragment %s · fichier restant %s" % (code, erreur[:80], "vu" if fragment in texte else "ABSENT", reste))

    un_cas("JOUER (faux juge), juge importé d'ailleurs", "le juge importé n'est pas celui du dépôt", ailleurs=True)
    # n°83 (décision de Jean-Luc du 01-11-2026 à 12h33, « La dernière ligne ajoutée fait foi ») : jusqu'au 05-11-2026,
    # une fiche écrite deux fois arrêtait JOUER (« trouvée 2 fois au registre ») et ce cas l'exigeait. Désormais la
    # DERNIÈRE ligne est jouée : elle seule porte un horizon de 21, et la porte 0 du faux juge ne refuse qu'elle ; si
    # JOUER prenait la première, la porte passerait et le cas rougirait.
    un_cas("JOUER (faux juge), fiche deux fois au registre : la DERNIÈRE ligne est jouée (n°83)",
           "la porte 0 refuse : ['ligne ajoutée lue']", nb_fiches=2, derniere={"horizon": "21"},
           porte=lambda f: (False, ["ligne ajoutée lue"], None) if f.get("horizon") == "21"
           else (True, [], ("2024-01-02", "2026-07-10")))
    # (27-11-2026, lot L1-CORR) la porte 0 refuse AVANT tout jeu (la partie de réglage se calcule sur ses bornes) : un
    # arrêt en 1, plus une erreur levée par le premier jeu
    un_cas("JOUER (faux juge), la porte 0 refuse", "la porte 0 refuse", porte=(False, ["tp illisible"], None))
    un_cas("JOUER (faux juge), valeurs absentes des cours", "valeurs absentes des cours", leve=True, inconnus=["XYZ"])
    un_cas("JOUER (faux juge), la fiche ne produit aucune opération", "la fiche elle-même ne produit aucune opération", n=0)
    un_cas("JOUER (faux juge), le lecteur refuse la lecture", "le lecteur unique a mis 1 ligne(s)", refus_lecture=True)
    # (27-11-2026, A-1076 ②) la fiche déclare 2000-01-03 → 2026-07-10, les cours lus commencent le 2024-01-02 : refus
    # AVANT le calibrage (le cas réel du 26-11-2026 : IND-001-RETEST, déclarée 2000-2026, jouée sur 2024-2026).
    un_cas("JOUER (faux juge), cours qui ne couvrent pas la période déclarée : refus de couverture",
           "COUVERTURE DES COURS INSUFFISANTE : la fiche commence le 2000-01-03, les cours lus le 2024-01-02",
           porte=(True, [], ("2000-01-03", "2026-07-10")))
    # DEPUIS LE 02-12-2026 (E1-D5, lot SORTIR) : un juge calibré sans ligne de résultat n'est plus « ne se calibre pas » ;
    # si ce programme trouve des opérations, l'arrêt le dit (sans opération des deux côtés : résultat nommé, code 4).
    un_cas("JOUER (faux juge), le juge n'affiche aucune ligne de résultat, ce programme joue des opérations",
           "le juge des stratégies n'a affiché aucune ligne de résultat", ligne_juge=None)
    # E1-D5 (02-12-2026) : le juge calibré sans ligne ET ce programme sans opération = un RÉSULTAT nommé, code 4.
    un_cas("JOUER (faux juge), aucune opération des deux côtés : résultat nommé, code 4",
           "RÉSULTAT : AUCUNE OPÉRATION", ligne_juge=None, n=0, code_attendu=4)
    un_cas("JOUER (faux juge), le juge seul dit autre chose", "ne rendent pas la même chose pour la fiche",
           ligne_juge="2 operations . 50.0 % de reussite . +5.00 EUR")
    # LE CAS « PÉRIODE DIFFÉRENTE » QUITTE LE FAUX JUGE (M1, 05-12-2026 ; superviseur R-759 du 05-12-2026 : « ARRÊTER ET
    # SIMPLIFIER ») : depuis dda81d236 (E4-2, A-1301), JOUER appelle `MODULE_QUAND_JOUER.decoupage_par_defaut(base)` puis
    # `mecanique_du_tirage(...)` sur le dépôt qu'il joue, et le dépôt vide du faux juge n'y répond pas. Le cas se joue
    # désormais sur une COPIE ENTIÈRE du dépôt (`cas_periode_sur_copie`). Il n'est rejoué ici, tel qu'avant, que sous
    # « --saboter-la-correction » : la correction retirée, il doit rougir.
    if SABOTER_LA_CORRECTION:
        un_cas(NOM_DU_CAS_RETIRE, "période différente pour F-E01-2", leve=True,
               porte=lambda f: (True, [], ("2024-01-02", "2026-07-10") if f.get("tp") == "0.04" else ("2024-01-03", "2026-07-10")))
    J = faux_juge("x", racine)
    e_h = jouer.controler_fusion(J, {"tp": "0.04", "sl": "0.025", "horizon": "20", "univers": "TTE"},
                                 {"tp": "0.04", "sl": "0.025", "horizon": "25", "univers": "TTE"})
    noter("JOUER.controler_fusion, horizon différent : un écart « horizon lu »", len(e_h) == 1 and e_h[0].startswith("horizon lu"), str(e_h))
    e_u = jouer.controler_fusion(J, {"tp": "0.04", "sl": "0.025", "horizon": "20", "univers": "TTE"},
                                 {"tp": "0.04", "sl": "0.025", "horizon": "20", "univers": "ENGI"})
    noter("JOUER.controler_fusion, univers différent : un écart « univers lu »", len(e_u) == 1 and e_u[0].startswith("univers lu"), str(e_u))


# LA MARQUE DU DÉCALAGE DE PÉRIODE (`cas_periode_sur_copie`) : la version 0500 reçoit l'horizon de 100 séances, que
# JOUER joue sans refus (cas « horizon de 100 séances » de `cas_jouer_dehors`, code 0) ; la porte 0 de la COPIE, et
# d'elle seule, décale d'une séance le début rendu pour une fiche qui porte cet horizon.
HORIZON_MARQUE = "100"
TEXTE_DU_DECALAGE = '''

# ═══ AJOUT DE L'ÉPREUVE DE LA MOULINETTE, DANS UNE COPIE JETABLE SEULEMENT (cas_periode_sur_copie, M1 du 05-12-2026) ═══
_porte_0_de_l_epreuve = porte_0


def porte_0(fiche):
    ok, manques, bornes = _porte_0_de_l_epreuve(fiche)
    if ok and bornes and str(fiche.get("horizon", "")).strip() == %r:
        import datetime as _dt
        bornes = ((_dt.date.fromisoformat(bornes[0]) + _dt.timedelta(days=1)).isoformat(), bornes[1])
    return ok, manques, bornes
''' % HORIZON_MARQUE
NOM_DU_CAS_RETIRE = "JOUER (faux juge), période différente pour une version"


def copie_entiere(racine):
    """Fabrique une copie jetable ENTIÈRE du dépôt et rend son chemin.

    ① RÔLE — Donner à `cas_periode_sur_copie` un vrai dépôt, où JOUER trouve tout ce qu'il lit.
    ② CONTEXTE D'APPEL — `cas_periode_sur_copie`.
    ③ ENTRÉE — `racine` : le dépôt éprouvé.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le chemin de la copie (dans un dossier de `dossier`, effacé à la fin).
      [rend: 1]
    ⑥ TRAITEMENT — `programmes/` COPIÉ (vrais fichiers : un seul y sera réécrit) ; tout le reste, hors .git, par
      LIENS PHYSIQUES (aucune place), une copie si le lien est impossible (autre disque).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — W13 de l'épreuve de la vente réglable fait de même (liens physiques, `programmes/` copié).
    ⑨ CE QUI CLOCHE — Un programme qui RÉÉCRIRAIT EN PLACE un fichier lié abîmerait le dépôt : JOUER n'écrit que son
      fichier de résultats, dans un dossier temporaire.
    ⑩ EFFET — Crée un dossier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    def lier(src, dst):
        try:
            os.link(src, dst)
        except OSError:
            shutil.copy2(src, dst)
    c = os.path.join(dossier(), "depot")
    os.makedirs(c)
    for x in sorted(os.listdir(racine)):
        if x == ".git":
            continue
        src, dst = os.path.join(racine, x), os.path.join(c, x)
        if x == "programmes":
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__"))
        elif os.path.isdir(src) and not os.path.islink(src):
            shutil.copytree(src, dst, copy_function=lier, symlinks=True)
        elif os.path.islink(src):
            os.symlink(os.readlink(src), dst)
        else:
            lier(src, dst)
    return c


def cas_periode_sur_copie(racine):
    """Le refus « période différente » de JOUER_LES_VERSIONS, sur une copie ENTIÈRE du dépôt et le VRAI juge.

    ① RÔLE — Éprouver le contrôle de JOUER qui refuse une version dont la porte 0 rend d'autres bornes que la fiche.
    ② CONTEXTE D'APPEL — `main`, après `cas_jouer_dedans`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — La combinatoire réelle porte les trois versions de TROIS ; le juge de la racine définit
      `porte_0(fiche)` une fois.
    ⑤ SORTIE — Aucune valeur.
      [rend: 0]
    ⑥ TRAITEMENT — ① copie entière (`copie_entiere`) · ② dans SA copie de programmes/JUGE_DES_STRATEGIES.py, le
      fichier RETIRÉ puis réécrit (jamais en place), ajouter TEXTE_DU_DECALAGE : la porte 0 vraie, enveloppée, décale
      d'un jour le début rendu pour une fiche d'horizon HORIZON_MARQUE · ③ combinatoire réduite à trois vraies versions,
      la 0500 portant cet horizon · ④ lancer JOUER dans la copie · ⑤ exiger un code non nul, « période différente pour
      C5E10-OBS-V1-E01-0500 », et aucun fichier de résultats ni provisoire.
    ⑦ UNITÉ — Dates AAAA-MM-JJ ; séances.
    ⑧ POURQUOI — Superviseur R-759 du 05-12-2026 (« ARRÊTER ET SIMPLIFIER ») : le faux juge imitait JOUER fonction par
      fonction, et chaque mesure ajoutée à JOUER (dda81d236 : découpage du tirage, mécanique du tirage) le cassait.
      Ici, tout est vrai sauf UN défaut injecté, nommé, dans la copie.
    ⑨ CE QUI CLOCHE — De vraies données cohérentes n'atteignent pas ce refus (les bornes viennent de la fiche, la
      version ne porte que tp, sl, horizon, univers) : le défaut reste fabriqué, mais dans le vrai juge et le vrai
      dépôt. Code attendu « non nul » : la sortie exacte (arrêt nommé ou erreur levée) n'est pas fixée par JOUER.
    ⑩ EFFET — Écrit dans un dossier temporaire ; lance JOUER.
    ⑪ TERMINAISON — Rend la main ; `lancer` borne la durée.
      [sort: non]
    """
    c = copie_entiere(racine)
    pj = os.path.join(c, "programmes", "JUGE_DES_STRATEGIES.py")
    texte = open(pj, encoding="utf-8").read()
    if texte.count("\ndef porte_0(fiche):") != 1:
        noter("JOUER (copie entière), période différente pour une version", False,
              "porte_0(fiche) définie %d fois dans le juge" % texte.count("\ndef porte_0(fiche):"))
        return
    os.remove(pj)                         # jamais réécrire en place
    open(pj, "w", encoding="utf-8").write(texte + TEXTE_DU_DECALAGE)
    d = dossier()
    f = combinatoire_reduite(c, d, lambda L: [dict(l, horizon=HORIZON_MARQUE) if l["id_version"].endswith("-0500")
                                              else l for l in L])
    f_out = os.path.join(d, "RESULTATS.csv")
    code, s = lancer(c, P_JOUER, ".", f, f_out)
    fragment = "période différente pour %s-%s-0500" % (SID, ESSAI)
    reste = os.path.exists(f_out) or os.path.exists(f_out + ".en_cours")
    noter("JOUER (copie entière, vrai juge), période différente pour une version : refus nommé, rien d'écrit",
          code not in (0, None) and fragment in s and not reste,
          "code %s · fragment %s · fichier restant %s · %s" % (code, "vu" if fragment in s else "ABSENT", reste,
                                                               s.strip()[-300:]))


def cas_rejeu_complet(racine):
    """Rejoue les 2 695 versions de l'essai E01 contre le témoin, une fois.

    ① RÔLE — Prouver que la moulinette refait exactement les résultats du 08-10-2026.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — La combinatoire et le témoin de l'essai E01 existent.
    ⑤ SORTIE — Aucune valeur.
      [rend: 0]
    ⑥ TRAITEMENT — Lancer JOUER_LES_VERSIONS sur la vraie combinatoire, résultats dans un dossier temporaire ;
      exiger le code 0 et « 2695 versions comparées, 0 écarts ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — C'est la preuve de fond ; les cas réduits n'en sont que les refus.
    ⑨ CE QUI CLOCHE — Environ deux minutes, cinq sous la mesure du certificateur.
    ⑩ EFFET — Lance le programme ; écrit dans un dossier temporaire.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    # (27-11-2026, lot L1-CORR, A-1078) la moulinette ne joue plus que les 70 % moins la bande. (28-11-2026, lot I1FIX)
    # LE TÉMOIN REFAIT SUR LA PARTIE DE RÉGLAGE (L1CORR2, 0bff87bee : 2 695 versions, 2024-01-02 -> 2025-07-24) EST
    # VALIDÉ PAR JEAN-LUC (A-1124, 28-11-2026 à 18h21) : le rejeu complet doit de nouveau le refaire à l'identique —
    # code 0, 0 écart (avant A-1124 : « NON COMPARABLE » contre l'ancien témoin de la période entière).
    c, s = lancer(racine, P_JOUER, ".", COMBINATOIRE, os.path.join(dossier(), "RESULTATS.csv"))
    attendre("JOUER, rejeu complet contre le témoin de la partie de réglage (A-1124) : 0 écart", c, s, 0,
             "TÉMOIN DE RÉSULTATS : 2695 versions comparées, 0 écarts")


def main(argv):
    """Joue tous les cas et sort sur un seul verdict.

    ① RÔLE — Rendre le verdict des épreuves de la moulinette.
    ② CONTEXTE D'APPEL — Le bas de ce fichier.
    ③ ENTRÉE — `argv` : les arguments de la ligne de commande.
    ④ CONDITIONS D'ENTRÉE — Un argument, la racine du dépôt.
    ⑤ SORTIE — Aucune valeur rendue : sort avec 0, 1 ou 2.
      [rend: 0]
    ⑥ TRAITEMENT — ① vérifier les fichiers · ② jouer les familles de cas · ③ effacer les dossiers · ④ sortir.
    ⑦ UNITÉ — Des codes de sortie.
    ⑧ POURQUOI — Un seul geste pour savoir si la moulinette tient.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance des programmes ; affiche ; efface ses dossiers temporaires.
    ⑪ TERMINAISON — Sort lui-même.
      [sort: oui]
    """
    argv = [a for a in argv if a != OPTION_DU_SABOTAGE_DE_LA_CORRECTION]
    if len(argv) != 2:
        print(__doc__)
        sys.exit(2)
    racine = os.path.abspath(argv[1])
    manquants = [f for f in ATTENDUS if not os.path.isfile(os.path.join(racine, f))]
    if manquants:
        print("ARRÊT : fichiers attendus absents : " + " · ".join(manquants))
        sys.exit(2)
    # « --saboter-la-correction » (décision de Jean-Luc du 05-12-2026 à 12h34, réponse « 1 ») : la correction M1 retirée,
    # le cas « période différente » se rejoue sur le faux juge, seul avec sa famille ; il doit ROUGIR.
    familles = (cas_jouer_dedans,) if SABOTER_LA_CORRECTION else (
        cas_preparer, cas_decliner, cas_epreuves_de_la_declinaison, cas_jouer_dehors, cas_jouer_dedans,
        cas_periode_sur_copie, cas_rejeu_complet)
    interruptions = {}
    try:
        for famille in familles:
            try:
                famille(racine)
            except Exception as e:
                interruptions[famille.__name__] = "%s : %s" % (type(e).__name__, e)
                noter("famille %s interrompue" % famille.__name__, False, "%s : %s" % (type(e).__name__, e))
    finally:
        for d in DOSSIERS:
            shutil.rmtree(d, ignore_errors=True)
    tombes = [n for n, ok in RESULTATS if not ok]
    print("CAS : %d / %d tenus" % (len(RESULTATS) - len(tombes), len(RESULTATS)))
    if SABOTER_LA_CORRECTION:          # MORD si le cas retiré, rejoué sur le faux juge, tombe
        # D13-1 (RELU de Cowork, 05-12-2026 13h48 ; décision de Jean-Luc du 05-12-2026 à 13h52, réponse « 1 ») : sur le
        # faux juge, l'ancien cas n'atteint même plus « période différente » : sa famille s'interrompt AVANT, sur la
        # lecture que dda81d236 a ajoutée à JOUER (donnees/REGLAGES_DES_TYPES_DE_MARCHE.csv absent du dépôt vide). C'est
        # exactement la panne que la correction supprime : elle MORD aussi, si et seulement si le cas n'a pas été tenu.
        cas_tenu = any(n == NOM_DU_CAS_RETIRE and ok for n, ok in RESULTATS)
        panne_d_origine = "REGLAGES_DES_TYPES_DE_MARCHE.csv" in interruptions.get("cas_jouer_dedans", "")
        mord = NOM_DU_CAS_RETIRE in tombes or (panne_d_origine and not cas_tenu)
        print("SABOTAGE DE LA CORRECTION : %s (cas « %s » : %s ; cas tombés : %s)" % (
            "MORD" if mord else "NE MORD PAS", NOM_DU_CAS_RETIRE, "ÉCHEC" if mord else "tenu ou absent", tombes))
        sys.exit(0 if mord else 1)
    if tombes:
        print("VERDICT : LA MOULINETTE NE TIENT PAS")
        sys.exit(1)
    print("VERDICT : LA MOULINETTE TIENT")
    sys.exit(0)


if __name__ == "__main__":
    main(sys.argv)
