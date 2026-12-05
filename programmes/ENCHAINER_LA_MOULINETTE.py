#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ENCHAINER_LA_MOULINETTE.py — Jeu 19-11-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. La moulinette (A-541) : ⓪ PREPARER propose des réglages, Jean-Luc les valide · ① DECLINER les croise
en versions · ② JOUER rejoue chaque version (par tranches, puis assemblées, le tout DANS JOUER_LES_VERSIONS) ·
③ TRIER écarte les versions sous le seuil · ④ le juge examine UNE version retenue. Ce programme ne fait QU'APPELER ces
programmes dans l'ordre et écrire, après chaque étape réussie, son témoin au journal de la chaîne. La garde vit dans
programmes/VERIFIER_LA_CHAINE.py, que le JUGE appelle lui-même (A-919 ; superviseur R-759 du 19-11-2026).

USAGE
    python3 -B programmes/ENCHAINER_LA_MOULINETTE.py <racine> <STRATÉGIE> <ESSAI> <étape> [arguments]
    étapes dans l'ordre : preparer [--cours-du-maitre] · decliner · jouer <k> <N> (k = 0 … N-1) · assembler · trier ·
    juger <id_version>
    LES COURS DE LA CHAÎNE (A-1076, 27-11-2026) : fixés UNE fois, à preparer, et écrits au journal (témoin
    « 0-cours-de-la-chaine ») ; jouer, assembler et juger les reçoivent tous par « --cours= ». Par défaut, LES 20 ANS
    (PREPARER_LA_MOULINETTE_D_ESSAI.COURS_DES_VINGT_ANS, lu et non recopié) ; « --cours-du-maitre » (à preparer
    seulement) : le fichier maître, défaut du juge et de JOUER, pour les épreuves qui ne lisent que 2024 et après
    (A-952).
    à tout moment avant juger : declarer "<qui, quand, mots de la décision>" — la déclaration explicite qui permet de
    juger une famille déjà jouée sur 2000-2023 (A-777, C12 ; VERIFIER_LA_CHAINE.garde_de_famille)

① RÔLE — Lancer les étapes de la moulinette dans l'ordre, sans en sauter, et en garder la trace.
② CONTEXTE D'APPEL — À la main, une étape par appel (chacune sous 10 minutes). Aucune tâche automatique.
③ ENTRÉE — `<racine>` : une COPIE du dépôt sans .git ; `<STRATÉGIE>` `<ESSAI>` : exemple réel C5E10-OBS-V1 E01 ;
  l'étape et ses arguments ; à preparer seulement, l'option « --cours-du-maitre ». Lus dans la racine : donnees/combinatoires/VARIABLES_DE_DECLINAISON_<STRATÉGIE>_<ESSAI>.csv
  (les réglages validés), VOISINAGE.csv, TEMOIN_RESULTATS_<STRATÉGIE>_<ESSAI>.csv s'il existe, le registre.
④ CONDITIONS D'ENTRÉE — La racine ne porte pas .git (l'étape juger ajoute une fiche au registre ; jamais dans un dépôt,
  A-861). Avant chaque étape, `VERIFIER_LA_CHAINE.motifs` exige les témoins intacts des étapes précédentes. La
  validation des réglages est exigée par DECLINER (colonne `valide_par`) puis par la porte du juge — c'est une
  mention écrite, rien de plus. La version jugée est donnée par l'appelant : la règle du choix n'est pas décidée
  (A-775) ; une version absente du tri est refusée ; une version d'une famille déjà jouée sur 2000-2023 est refusée
  sans déclaration (`V.motifs`, garde de famille). « jouer k N » est refusé si une tranche déjà témoignée n'est pas
  celle du découpage en N (`V.decoupage_mele`, L-3 du RELU Cowork du 25-11-2026).
⑤ SORTIE — UNE valeur, le code : 0 l'étape a tenu · 1 refus ou programme de la chaîne en échec · 2 un contrôle n'a
  pas pu tourner (R-734) · 4 (CONTRATS.CODE_RESULTAT_AUCUNE_OPERATION, depuis le 02-12-2026, E1-D5) à l'étape jouer :
  la fiche ne produit aucune opération — un résultat nommé, pas une panne. Fichiers sous <racine>/CHAINE_<STRATÉGIE>_<ESSAI>/ (journal, e0 … e4, sorties .txt).
⑥ TRAITEMENT — garde · lancement du programme de l'étape · témoin si et seulement si le programme a rendu 0.
⑦ UNITÉ — secondes (délais ; DELAI_DE_JOUER : son calcul est écrit à côté de lui).
⑧ POURQUOI — A-919 : le 19-11-2026, le juge a été lancé sans ① ② ③. Rien n'est recalculé ici (R-708). A-1076 (⛔,
  27-11-2026) : le 26-11-2026, JOUER (l.~194-196), l'assemblage et le juge étaient lancés SANS « --cours= » et lisaient
  donc donnees/cours_maitre.csv (2024-01-02 → 2026-11-25) : IND-001-RETEST, déclarée 2000-2026, a été jouée sur 742
  séances. La loi R-505 version 2, étape 3 : « la moulinette joue toutes les versions […] sur les 70 % les plus anciens
  des 20 ans ».
⑨ CE QUI CLOCHE — ① Trois gestes de fichier restent ici : recopier le tableau validé dans le dossier de la chaîne
  (pour le figer par son empreinte), poser le témoin de résultats à côté de la combinatoire (JOUER le cherche là),
  ajouter au registre de la copie la fiche de la version jugée, MARQUÉE (CONTRATS.MARQUE_DE_MOULINETTE, A-921 ; une
  fois : rien si la dernière ligne de l'identifiant est déjà celle-là) ; et, à preparer, écrire le fichier des cours de
  la chaîne. ② La période jouée est celle de la fiche : aucun regard consommé. ③ Une chaîne commencée avant le
  27-11-2026 n'a pas de témoin des cours : jouer, assembler et juger la refusent (code 2), elle est à refaire.
  ④ L'enchaîneur ne vérifie pas que le fichier des 20 ans existe dans la racine : JOUER le refuse s'il manque.
  ⑤ Le délai du juge (580 s, écrit à l'appel de l'étape juger) n'est pas DELAI_DE_JOUER : il n'a pas été mesuré
  le 04-12-2026 et reste l'ancien chiffre. Deux bornes AU-DESSUS de DELAI_DE_JOUER le lisent ici :
  DECOUPER_LA_MOULINETTE.DELAI_D_UNE_ETAPE et LANCER_UNE_STRATEGIE.DELAI.
⑩ EFFET — Écrit sous le dossier de la chaîne ; juger ajoute au plus une ligne au registre de la racine et, depuis le
  28-11-2026 (lot SERIESK), écrit au chemin CONTRATS.SERIES_DES_VERSIONS_ENVOYEES de la version jugée — depuis A-1294
  (05-12-2026), le RELEVÉ des morceaux de séries de la chaîne (`COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.
  ecrire_le_releve_des_morceaux`), et non plus une copie de l'assemblé (écrase un relevé antérieur de la même version).
⑪ TERMINAISON — Chaque programme est borné (DELAI_DE_JOUER pour JOUER, son calcul écrit à côté de lui — 580 s
  avant le 04-12-2026 au soir ; 580 s le juge ; 300 s les autres). [sort: oui — code]
"""
import csv
import io
import os
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import VERIFIER_LA_CHAINE as V  # noqa: E402  la garde et le journal vivent là (R-708)

import CONTRATS_DES_FICHIERS as C  # noqa: E402  le registre est nommé au contrat, une fois (R-708)
import PREPARER_LA_MOULINETTE_D_ESSAI as P  # noqa: E402  le chemin des 20 ans y vit, une fois (R-708)

REG = C.REGISTRE_DES_STRATEGIES
FAITE = {"preparer": "0-proposition", "decliner": "1-decliner", "assembler": "2-assembler", "trier": "3-trier"}
EXIGEES = {"preparer": 0, "decliner": 2, "jouer": 3, "assembler": 3, "trier": 4, "juger": 5, "declarer": 0}
NB_ARGS = {"jouer": 2, "juger": 1, "declarer": 1}
# LES COURS DE LA CHAÎNE (A-1076) : le fichier des 20 ans, défini à UN endroit (PREPARER_LA_MOULINETTE_D_ESSAI) ; le mot
# écrit au journal quand la chaîne joue le fichier maître (aucun « --cours= » : le défaut du juge et de JOUER).
COURS_DES_VINGT_ANS = P.COURS_DES_VINGT_ANS
OPTION_DU_MAITRE = "--cours-du-maitre"
MOT_DU_MAITRE = "MAITRE (aucune option --cours= : le fichier maître, défaut de JUGE_DES_STRATEGIES.fichiers_de_cours)"
TEMOIN_DES_COURS = "0-cours-de-la-chaine"
FICHIER_DES_COURS = "cours_de_la_chaine.txt"
# LE CALCUL DE LA MOULINETTE PASSE SUR GITHUB (ligne E3-SUR-GITHUB de la grille R-505 v2 ; lot P, 03-12-2026).
# La loi R-505 v2, étape 3 : « les calculs doivent passer sur GitHub (A-835, A-840, A-965) ». A-835 (Jean-Luc,
# 15-11-2026 à 22h09) : « Donc ça veut dire qu'il faut mettre tout au maximum des possibilités sur GitHub » ; le
# même texte : « chaque exception se dit avec sa raison ». A-965 (Jean-Luc, 21-11-2026 à 14h43, « 1 ») : le lanceur
# « répartit l'étape "jouer" sur la file des 18 places ». A-1120 (Jean-Luc, 28-11-2026 à 17h10) : on reprend le
# circuit qui a déjà tourné — les tranches de DECOUPER_LA_MOULINETTE jouées sur les machines de GitHub.
# GitHub pose VARIABLE_DE_GITHUB à « true » sur chacune de ses machines ; le joueur des épreuves longues
# (tests/outils/jouer_une_epreuve_longue.py) et DECOUPER_LA_MOULINETTE.enchainer la transmettent telle quelle.
VARIABLE_DE_GITHUB = "GITHUB_ACTIONS"
VALEUR_SUR_GITHUB = "true"
# L'exception DITE (A-835) : hors de GitHub, l'étape de calcul ne tourne que si cette variable porte la RAISON, en
# toutes lettres ; elle est affichée en tête de la sortie. Exemple : une épreuve courte de relecture sur une fiche
# factice de quelques versions, jouée en local par R-731.
VARIABLE_D_EXCEPTION = "MOULINETTE_HORS_GITHUB"
# L'étape de calcul : celle que le circuit décidé répartit sur les machines de GitHub (A-965, A-1120). Les autres
# étapes (assembler, trier, juger) se font au centre dans ce circuit : voir ⑨ de `motif_hors_github`.
ETAPE_DE_CALCUL = "jouer"
# LE DÉLAI DE JOUER — en secondes, écrit ICI une fois (R-708 : deux implémentations d'une même chose divergent
# toujours) ; DECOUPER_LA_MOULINETTE et LANCER_UNE_STRATEGIE le LISENT pour borner leur propre appel à l'enchaîneur
# au-dessus de lui (c'est l'enchaîneur qui doit couper d'abord : il dit « CONTRÔLE IMPOSSIBLE (R-734) … délai … »).
# POURQUOI CE CHIFFRE (mesure du 04-12-2026, passages publics 47431824317 et 47440521445, 175 versions par tranche,
# IND-001-RETEST E01, 18 tranches) : l'ancien délai, 580 s, a fait tomber 13 tranches sur 17 (T1, T3 à T6, T9 à T14,
# T16, T17 : toutes à 580-581 s de « duree_secondes » dans RESULTAT.json, sortie de T6 : « délai de 580 s dépassé »).
# Les tranches tenues ont duré, préparer et décliner compris (environ 1 s : 581 − 580 sur les rouges) : T0 432 s,
# T2 449 s, T7 522 s, T8 431 s, T15 576 s. JOUER n'affiche pas sa propre durée : ces chiffres la bornent par au-dessus.
# Calcul : 2,5 × 576 s (la plus longue tenue) = 1 440 s. Plafond : la tranche entière (préparer ≤ 300 s, décliner
# ≤ 300 s, jouer ≤ DECOUPER_LA_MOULINETTE.DELAI_D_UNE_ETAPE = 1 440 + 320 s) reste ≤ 2 360 s, très sous les
# 19 144 s que le joueur des épreuves longues laissait à T6 (« delai_secondes », soit 330 min du job − 10 min
# d'écriture − le démarrage). LIMITE : 13 tranches sur 17 ont été coupées, leur vraie durée n'est pas connue — les
# vertes sont les plus rapides ; l'écart mesuré entre machines (431 → 576 s, × 1,34) laisse la marge de 2,5 large,
# mais une tranche qui dépasserait 1 440 s tomberait de la même façon (code 2, « délai … dépassé »).
DELAI_DE_JOUER = 1440


def motif_hors_github(etape, environ):
    """Rend les motifs de refus d'une étape de calcul lancée hors de GitHub sans exception dite : [] ou [une phrase].

    ① RÔLE — Garder la règle « les calculs de la moulinette passent sur GitHub, jamais en local » (R-505 v2, étape 3 ;
      ligne E3-SUR-GITHUB de la grille).
    ② CONTEXTE D'APPEL — `main`, avant toute écriture (aucun dossier de chaîne n'est créé pour une étape refusée).
    ③ ENTRÉE — `etape` : le nom de l'étape (« jouer », « assembler »…) ; `environ` : un dictionnaire de variables
      d'environnement (os.environ dans `main`). Exemple réel : sur une machine de GitHub, {"GITHUB_ACTIONS": "true", …}.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste, vide si l'étape peut tourner, sinon une phrase de refus.
      [rend: 1]
    ⑥ TRAITEMENT — ① une étape autre que ETAPE_DE_CALCUL → [] · ② VARIABLE_DE_GITHUB vaut exactement
      VALEUR_SUR_GITHUB → [] · ③ VARIABLE_D_EXCEPTION porte un texte non blanc → la ligne « EXCEPTION HORS GITHUB
      DITE (A-835) : <raison> » est affichée, puis [] · ④ sinon → [la phrase de refus, qui nomme la variable à poser].
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Cas fondateur d'A-1067 (grille) : le 26-11-2026, le lanceur tournait en local. A-835 : « chaque
      exception se dit avec sa raison » — une variable vide ou faite d'espaces n'est pas une raison.
    ⑨ CE QUI CLOCHE — ① La garde protège de l'ERREUR, pas d'un agent qui tricherait : poser GITHUB_ACTIONS=true à la
      main la passe (même limite que le registre des essais, A-708). ② Seule l'étape « jouer » est gardée : le circuit
      décidé (A-1120, programmes/TRANSPORTER_LA_MOULINETTE.py) rassemble, trie et juge au centre ; A-835 cite aussi
      « juge sur l'historique » parmi les calculs lourds — question posée dans la note du lot P. ③ JOUER_LES_VERSIONS
      lancé directement, sans l'enchaîneur, n'est pas gardé. ④ Les épreuves locales qui lancent « jouer » par
      l'enchaîneur doivent désormais poser VARIABLE_D_EXCEPTION avec leur raison (liste dans la note du lot P) ; celles
      qui retirent les variables GITHUB_* de l'environnement de l'enchaîneur le doivent aussi sur GitHub.
    ⑩ EFFET — Affiche la ligne de l'exception dite, s'il y en a une.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if etape != ETAPE_DE_CALCUL or environ.get(VARIABLE_DE_GITHUB) == VALEUR_SUR_GITHUB:
        return []
    raison = (environ.get(VARIABLE_D_EXCEPTION) or "").strip()
    if raison:
        print("EXCEPTION HORS GITHUB DITE (A-835) : %s" % raison)
        return []
    return ["l'étape %s est un calcul de la moulinette : elle passe sur GitHub, jamais en local (R-505 v2 étape 3 ; "
            "A-835, A-840, A-965) — ici %s ne vaut pas « %s ». Une exception se dit avec sa raison : poser %s=<raison>"
            % (etape, VARIABLE_DE_GITHUB, VALEUR_SUR_GITHUB, VARIABLE_D_EXCEPTION)]


def ecrire_les_cours(ch, maitre):
    """Fixe les cours de la chaîne : écrit leur fichier et son témoin au journal, une fois, à preparer.

    ① RÔLE — Établir UNE fois, pour toute la chaîne, le fichier de cours que jouer, assembler et juger recevront.
    ② CONTEXTE D'APPEL — `faire`, à l'étape preparer, après la réussite de PREPARER.
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `maitre` : vrai si l'option « --cours-du-maitre » a été donnée.
    ④ CONDITIONS D'ENTRÉE — `ch` existe ; le témoin des cours n'est pas encore au journal (preparer ne se refait pas).
    ⑤ SORTIE — aucune.
    [rend: rien]
    ⑥ TRAITEMENT — une ligne écrite dans `<ch>/cours_de_la_chaine.txt` : COURS_DES_VINGT_ANS, ou MOT_DU_MAITRE ; puis
      `V.temoigner` (empreinte au journal : tout changement ultérieur du fichier fait refuser `V.motifs`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1076 : les étapes sont des appels séparés ; une option répétée à chaque appel pourrait changer d'un
      appel à l'autre et mêler deux fichiers de cours dans une même chaîne. Écrit une fois et gardé par son empreinte,
      il ne le peut pas.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — écrit un fichier et une ligne du journal de la chaîne.
    ⑪ TERMINAISON — rend la main ; lève V.Impossible si le témoin ne peut pas s'écrire.
    [sort: non]
    """
    with open(os.path.join(ch, FICHIER_DES_COURS), "w", encoding="utf-8") as fh:
        fh.write((MOT_DU_MAITRE if maitre else COURS_DES_VINGT_ANS) + "\n")
    V.temoigner(ch, TEMOIN_DES_COURS, FICHIER_DES_COURS)


def options_de_cours(ch):
    """Rend la liste des options de cours à passer à jouer, assembler et juger : [« --cours=<20 ans> »] ou [].

    ① RÔLE — Lire, au journal de la chaîne, les cours fixés à preparer.
    ② CONTEXTE D'APPEL — `faire`, aux étapes jouer, assembler et juger ; LANCER_UNE_STRATEGIE, à la reprise.
    ③ ENTRÉE — `ch` : le dossier de la chaîne.
    ④ CONDITIONS D'ENTRÉE — `V.motifs` a vérifié l'empreinte des témoins (le fichier des cours n'a pas changé).
    ⑤ SORTIE — UNE liste : [« --cours=temoins/TEMOIN_VINGT_ANS_…_Mer_02-12-2026_18h50.csv »] pour les 20 ans, [] pour le maître.
    [rend: 1]
    ⑥ TRAITEMENT — témoin cherché au journal ; contenu lu ; comparé aux deux seules valeurs permises.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1076 : « --cours= » manquait à jouer, à l'assemblage et au juge.
    ⑨ CE QUI CLOCHE — une chaîne commencée avant le 27-11-2026 n'a pas ce témoin : refus (⑨ ③ de l'en-tête).
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main ; lève V.Impossible (témoin absent, contenu inconnu).
    [sort: non]
    """
    t = V.temoins(ch)
    if TEMOIN_DES_COURS not in t:
        raise V.Impossible("aucun témoin %s au journal de %s : les cours de la chaîne n'ont pas été fixés à preparer "
                           "(chaîne commencée avant le 27-11-2026, A-1076) — la chaîne est à refaire"
                           % (TEMOIN_DES_COURS, ch))
    with open(os.path.join(ch, t[TEMOIN_DES_COURS][0]), encoding="utf-8") as fh:
        texte = fh.read().strip()
    if texte == MOT_DU_MAITRE:
        return []
    if texte == COURS_DES_VINGT_ANS:
        return ["--cours=" + COURS_DES_VINGT_ANS]
    raise V.Impossible("cours de la chaîne inconnus dans %s : %r" % (FICHIER_DES_COURS, texte))


def afficher_les_cours_lus(ch, nom):
    """Affiche la ligne « COURS LUS » que JOUER a écrite dans sa sortie (période et séances réellement lues).

    ① RÔLE — Montrer à chaque lancement de jouer la période et le nombre de séances réellement lus (A-1076 ②).
    ② CONTEXTE D'APPEL — `faire`, après chaque tranche jouée (réussie ou non).
    ③ ENTRÉE — `ch` ; `nom` : la sortie relative à `ch`, sans .txt (exemple : « e2/sortie_0 »).
    ④ CONDITIONS D'ENTRÉE — `lancer` a écrit `<ch>/<nom>.txt`.
    ⑤ SORTIE — aucune.
    [rend: rien]
    ⑥ TRAITEMENT — les lignes commençant par « COURS LUS » ou contenant « COUVERTURE DES COURS », affichées ; aucune →
      « COURS LUS : ligne absente de la sortie de JOUER ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `lancer` n'affiche que les six dernières lignes : la ligne des cours lus, écrite tôt, n'y est pas.
    ⑨ CE QUI CLOCHE — le texte « COURS LUS » est recopié de JOUER_LES_VERSIONS.main ; s'il change là-bas, l'affichage
      dit « ligne absente », jamais un faux.
    ⑩ EFFET — affiche.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    with open(os.path.join(ch, nom + ".txt"), encoding="utf-8") as fh:
        lignes = [l.rstrip("\n") for l in fh if l.startswith("COURS LUS") or "COUVERTURE DES COURS" in l]
    print("\n".join("  " + l for l in lignes) if lignes else "  COURS LUS : ligne absente de la sortie de JOUER")


def lancer(racine, ch, nom, *args, delai=300):
    """Lance un programme de la racine ; rend son code de sortie.

    ① RÔLE — Lancer un programme de la chaîne par son chemin réel dans la racine, et garder sa sortie.
    ② CONTEXTE D'APPEL — `faire`, une fois par étape (preparer, decliner, jouer, assembler, trier, juger).
    ③ ENTRÉE — `racine` : la copie ; `ch` : le dossier de la chaîne ; `nom` : la sortie, relative à `ch`, sans .txt ;
      `args` : le programme, relatif à la racine, et ses arguments ; `delai` : en secondes (300 ; DELAI_DE_JOUER pour
      JOUER ; 580 pour le juge). Exemple réel : `lancer(racine, ch, "e3/sortie", "programmes/TRIER_LES_VARIANTES.py", …)`.
    ④ CONDITIONS D'ENTRÉE — le sous-dossier de `nom` existe sous `ch` (créé par `faire` avant l'appel).
    ⑤ SORTIE — UNE valeur : le code de sortie du programme lancé.
    [rend: 1]
    ⑥ TRAITEMENT — ① environnement nettoyé des variables GITHUB_* et DEPOT_*, puis DEPOT_CAC40 pointé sur la racine et
      GITHUB_OUTPUT dans le dossier de la chaîne · ② `python3 -B`, dans la racine, sous le délai · ③ sortie et erreurs
      écrites dans `<ch>/<nom>.txt` · ④ les six dernières lignes affichées.
    ⑦ UNITÉ — secondes (le délai).
    ⑧ POURQUOI — un programme lancé depuis la copie lit la copie, jamais le dépôt (relecteur du 19-11-2026, I4 : sans
      ce nettoyage, DEPOT_CAC40 hérité aurait fait lire le vrai dépôt).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — le programme lancé écrit ce qu'il écrit ; ici, `<ch>/<nom>.txt`.
    ⑪ TERMINAISON — rend la main ; lève V.Impossible au-delà du délai (le processus est alors tué par `subprocess.run`) ;
      aucun appel ne peut ne pas revenir.
    [sort: non]
    """
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GITHUB_", "DEPOT_"))}
    env.update(DEPOT_CAC40=racine, GITHUB_OUTPUT=os.path.join(ch, "github_output"))
    try:
        p = subprocess.run([sys.executable, "-B"] + list(args), cwd=racine, capture_output=True, text=True,
                           timeout=delai, env=env)
    except subprocess.TimeoutExpired:
        raise V.Impossible("%s : délai de %d s dépassé" % (args[0], delai))
    with open(os.path.join(ch, nom + ".txt"), "w", encoding="utf-8") as fh:
        fh.write(p.stdout + p.stderr)
    print("%s → code %d\n%s" % (args[0], p.returncode,
                                "\n".join("  " + l for l in (p.stdout + p.stderr).splitlines()[-6:])))
    return p.returncode


def ajouter_la_fiche(racine, sid, essai, v):
    """Ajoute au registre de la copie la fiche de la version `v` (ligne du tri), une fois, MARQUÉE.

    ① RÔLE — Écrire la fiche que le juge lira pour la version retenue.
    ② CONTEXTE D'APPEL — `faire`, à l'étape juger, juste avant de lancer le juge.
    ③ ENTRÉE — `racine` : la copie ; `sid`, `essai` : exemple réel C5E10-OBS-V1, E01 ; `v` : une ligne du fichier trié
      ③ (id_version, tp, sl, horizon, univers).
    ④ CONDITIONS D'ENTRÉE — la racine ne porte pas .git (vérifié par `main`) ; le registre porte une ligne de `sid`.
    ⑤ SORTIE — aucune.
    [rend: rien]
    ⑥ TRAITEMENT — ① la dernière ligne de la stratégie (décision n°83 : la dernière ligne d'un identifiant fait foi) ·
      ② huit cases changées : id, tp, sl, horizon, univers, etat_vie, statut, et LA MARQUE DE MOULINETTE
      (CONTRATS.COLONNE_DE_LA_MARQUE_DE_MOULINETTE ← « MARQUE_DE_MOULINETTE <STRATÉGIE> <ESSAI> ») · ③ rien si la
      dernière ligne de la version est déjà celle-là (M2) · ④ sinon, une ligne ajoutée, fin de ligne du fichier gardée.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-921 (décision de Jean-Luc du 19-11-2026 à 12h31) : la porte du juge reconnaît une version à cette
      marque, écrite ici et nulle part à la main.
    ⑨ CE QUI CLOCHE — voir ⑨ ① de l'en-tête : un geste de fichier reste ici, hors des programmes de la moulinette.
    ⑩ EFFET — écrit (ajoute une ligne) au registre de la copie.
    ⑪ TERMINAISON — rend la main ; lève IndexError si le registre n'a aucune ligne de `sid` (`main` la convertit en
      code 2).
    [sort: non]
    """
    reg = os.path.join(racine, REG)
    with open(reg, "rb") as fh:
        octets = fh.read()
    lignes = list(csv.reader(io.StringIO(octets.decode("utf-8-sig"), newline="")))
    ent = lignes[0]
    neuve = list([l for l in lignes[1:] if l and l[ent.index("id")] == sid][-1])
    import COMMUN   # un seuil de 100 % ou plus garde sa valeur dans la fiche (02-12-2026, A-1150)
    for col, val in (("id", v["id_version"]), ("tp", COMMUN.seuil_de_version_pour_la_fiche(v["tp"])),
                     ("sl", COMMUN.seuil_de_version_pour_la_fiche(v["sl"])), ("horizon", v["horizon"]),
                     ("univers", v["univers"]), ("etat_vie", "LABO"),
                     ("statut", "ESSAI (A-919) : version retenue par la moulinette, copie jetable"),
                     (C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE, "%s %s %s" % (C.MARQUE_DE_MOULINETTE, sid, essai))):
        neuve[ent.index(col)] = val
    deja = [l for l in lignes[1:] if l and l[ent.index("id")] == v["id_version"]]
    if deja and deja[-1] == neuve:
        return
    with open(reg, "a", encoding="utf-8", newline="") as fh:
        csv.writer(fh, lineterminator="\r\n" if octets.endswith(b"\r\n") else "\n").writerow(neuve)


def faire(racine, sid, essai, etape, args, maitre=False):
    """Fait une étape de la chaîne ; rend son code.

    ① RÔLE — L'aiguillage : lancer le programme de l'étape, puis écrire son témoin s'il a rendu 0.
    ② CONTEXTE D'APPEL — `main`, une fois, après la garde.
    ③ ENTRÉE — `racine`, `sid`, `essai` ; `etape` : preparer, decliner, jouer, assembler, trier, juger ou declarer ;
      `args` : (k, N) pour jouer, (id_version,) pour juger, (texte,) pour declarer, vide sinon ; `maitre` : l'option
      « --cours-du-maitre » (preparer seulement).
    ④ CONDITIONS D'ENTRÉE — la garde de `main` (`V.motifs`) n'a rien rendu.
    ⑤ SORTIE — UNE valeur : 0 l'étape a tenu, 1 le programme de l'étape a échoué ou la tranche est déjà jouée.
      [rend: 1]
    ⑥ TRAITEMENT — selon l'étape : preparer (e0, le tableau validé recopié dans valide/, et LES COURS DE LA CHAÎNE
      fixés, `ecrire_les_cours`) · decliner (e1, et le témoin de résultats recopié s'il existe) · jouer (une tranche,
      e2, avec `options_de_cours`, puis la ligne « COURS LUS » affichée) · assembler (e2, avec `options_de_cours` :
      JOUER refuse une tranche jouée sur d'autres cours) · trier (e3) · juger (la fiche ajoutée au registre, MARQUÉE,
      le relevé des morceaux de séries de la chaîne posé pour elle au chemin du contrat — lot SERIESK, A-1294 —, puis le juge sur cette fiche avec `options_de_cours`, e4) · declarer (`V.declarer_la_famille`, une
      fois : une seconde déclaration ne change rien et le dit) ; le témoin au journal après un code 0.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-919 : une étape n'existe pour la suite que si son témoin est écrit, et il ne l'est qu'après réussite.
    ⑨ CE QUI CLOCHE — ① la version jugée est donnée par l'appelant (A-775 non décidée) · ② l'étape juger se relance
      tant que son témoin n'existe pas, et peut se relancer après : deux lignes « 4-juger-… » au journal, la dernière
      fait foi (M1 du relecteur du 19-11-2026, consigné).
    ⑩ EFFET — écrit sous le dossier de la chaîne ; juger ajoute au plus une ligne au registre de la copie.
    ⑪ TERMINAISON — rend la main, ou lève V.Impossible (délai, témoin impossible) ; chaque programme lancé est borné
      par `lancer`.
    [sort: non]
    """
    ch = V.dossier(racine, sid, essai)
    t = V.temoins(ch)
    variables, comb = "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (sid, essai), "COMBINATOIRE_%s_%s.csv" % (sid, essai)
    if etape == "declarer":
        print("DÉCLARATION DE FAMILLE %s : %s" % ("écrite" if V.declarer_la_famille(ch, args[0]) else
                                                 "déjà au journal, inchangée (la première fait foi)",
                                                 open(os.path.join(ch, V.FICHIER_DE_FAMILLE), encoding="utf-8").read().strip()))
    elif etape == "preparer":
        for d in ("e0", "valide"):
            os.makedirs(os.path.join(ch, d))
        if lancer(racine, ch, "e0/sortie", "programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py", REG,
                  sid, "donnees/combinatoires/VOISINAGE.csv", essai, os.path.join(ch, "e0")):
            return 1
        shutil.copyfile(os.path.join(racine, "donnees/combinatoires", variables), os.path.join(ch, "valide", variables))
        ecrire_les_cours(ch, maitre)
        print("COURS DE LA CHAÎNE : %s" % (" ".join(options_de_cours(ch)) or MOT_DU_MAITRE))
        V.temoigner(ch, "0-variables-validees", "valide/" + variables)
        V.temoigner(ch, "0-proposition", "e0/" + variables)
    elif etape == "decliner":
        os.makedirs(os.path.join(ch, "e1"))
        if lancer(racine, ch, "e1/sortie", "programmes/DECLINER_LES_STRATEGIES.py", REG,
                  os.path.join(ch, t["0-variables-validees"][0]), os.path.join(ch, "e1")):
            return 1
        tem = "TEMOIN_RESULTATS_%s_%s.csv" % (sid, essai)
        if os.path.exists(os.path.join(racine, "donnees/combinatoires", tem)):
            shutil.copyfile(os.path.join(racine, "donnees/combinatoires", tem), os.path.join(ch, "e1", tem))
            V.temoigner(ch, "1-temoin-de-resultats", "e1/" + tem)
        V.temoigner(ch, "1-decliner", "e1/" + comb)
    elif etape == "jouer":
        k, n = args
        if "2-tranche-%s" % k in t:
            print("REFUS : la tranche %s est déjà jouée" % k)
            return 1
        os.makedirs(os.path.join(ch, "e2"), exist_ok=True)
        code = lancer(racine, ch, "e2/sortie_%s" % k, "programmes/JOUER_LES_VERSIONS.py", ".",
                      os.path.join(ch, t["1-decliner"][0]), os.path.join(ch, "e2", "tranche_%s.csv" % k),
                      "--tranche=%s/%s" % (k, n), *options_de_cours(ch),
                      # lot R3A (A-1197, E2-5) : le figé des types de marché est celui que nomme la déclaration de la
                      # mère, la case que le juge lit ; sans case, JOUER refuse (DÉLÉGUÉ — À REVOIR PAR JEAN-LUC)
                      C.OPTION_TYPES_DE_LA_DECLARATION, delai=DELAI_DE_JOUER)
        afficher_les_cours_lus(ch, "e2/sortie_%s" % k)
        if code == C.CODE_RESULTAT_AUCUNE_OPERATION:   # E1-D5 (02-12-2026) : un résultat nommé, pas une panne
            print("RÉSULTAT : AUCUNE OPÉRATION — la fiche ne produit aucune opération dans la partie de réglage ; la "
                  "chaîne de %s s'arrête là, la fiche est au fichier des mises à part (%s)" % (sid, C.FICHES_MISES_A_PART))
            return code
        if code:
            return 1
        V.temoigner(ch, "2-tranche-%s" % k, "e2/tranche_%s.csv" % k)
    elif etape == "assembler":
        noms = sorted((e for e in t if e.startswith("2-tranche-")), key=lambda e: int(e[len("2-tranche-"):]))
        if lancer(racine, ch, "e2/sortie_assembler", "programmes/JOUER_LES_VERSIONS.py", "--assembler",
                  os.path.join(ch, t["1-decliner"][0]), os.path.join(ch, "e2", "RESULTATS_%s_%s.csv" % (sid, essai)),
                  *[os.path.join(ch, t[e][0]) for e in noms], *options_de_cours(ch)):
            return 1
        V.temoigner(ch, "2-assembler", "e2/RESULTATS_%s_%s.csv" % (sid, essai))
    elif etape == "trier":
        os.makedirs(os.path.join(ch, "e3"))
        if lancer(racine, ch, "e3/sortie", "programmes/TRIER_LES_VARIANTES.py", ".",
                  os.path.join(ch, "e3", "TRI_%s_%s.csv" % (sid, essai)), os.path.join(ch, t["2-assembler"][0])):
            return 1
        V.temoigner(ch, "3-trier", "e3/TRI_%s_%s.csv" % (sid, essai))
    else:   # juger : la garde a déjà dit que la version est parmi les retenues ; le juge le revérifie lui-même
        ident = args[0]
        retenue = [r for r in V.lire(os.path.join(ch, t["3-trier"][0])) if V.norme(r["id_version"]) == V.norme(ident)]
        ajouter_la_fiche(racine, sid, essai, retenue[0])
        # LES SÉRIES QUOTIDIENNES DES VERSIONS ENVOYÉES AU JUGE (lot SERIESK, 28-11-2026 ; A-1082) : depuis A-1294
        # (05-12-2026 ; superviseur R-759, §1 point 4), le chemin du contrat porte le RELEVÉ des morceaux de séries de la
        # chaîne (les séries à côté des tranches), écrit par LA fonction que PREPARER_J1PREP appelle aussi (R-708) ;
        # avant, l'assemblé y était recopié. Jamais refaites ; un morceau absent ou mal formé → refus.
        import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as KR
        try:
            KR.ecrire_le_releve_des_morceaux(racine, ch, [ident])
        except (ValueError, OSError) as e:
            print("REFUS ④ : séries quotidiennes des tranches en morceaux impossibles à relever (%s) — k par "
                  "ressemblance incalculable" % e)
            return 1
        os.makedirs(os.path.join(ch, "e4"), exist_ok=True)
        if lancer(racine, ch, "e4/juge_%s" % ident, "programmes/JUGE_DES_STRATEGIES.py", racine, ident,
                  *options_de_cours(ch), delai=580):
            print("REFUS ④ : le juge a échoué — aucun témoin ④ n'est écrit")
            return 1
        V.temoigner(ch, "4-juger-%s" % ident, "e4/juge_%s.txt" % ident)
    return 0


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — Lire les arguments, refuser un dépôt, garder, aiguiller.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` : exemple réel `[…, "/dev/shm/x/depot", "C5E10-OBS-V1", "E01", "jouer", "0", "5"]` ; l'option
      « --cours-du-maitre », à preparer seulement, n'importe où après le programme.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0 l'étape a tenu · 1 refus · 2 usage faux, racine avec .git, ou contrôle impossible
      (R-734).
    [rend: 1]
    ⑥ TRAITEMENT — ⓪ l'option « --cours-du-maitre » ôtée de la ligne, refusée (usage, 2) hors de preparer ou écrite
      deux fois · ① arguments (nombre, étape connue ; pour « jouer » : k et N entiers ASCII écrits sans zéro de tête,
      0 ≤ k < N — L-10 et L-7 du RELU Cowork du 25-11-2026) · ② .git refusé (A-861) · ②bis l'étape de calcul hors
      de GitHub sans exception dite est refusée (`motif_hors_github`, code 1, rien n'est écrit ; lot P) · ③ garde :
      `V.motifs` exige les témoins des étapes précédentes (et, à juger, la garde de famille), une étape déjà faite est
      refusée, et « jouer k N » est refusé si les tranches déjà jouées sont d'un autre découpage (`V.decoupage_mele`)
      · ④ `faire` · ⑤ les erreurs de fichier et de contrôle converties en code 2.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-919 : la chaîne ⓪ ① ② ③ ④ ne se saute pas. L-10 du RELU Cowork du 25-11-2026 (14h20) : `k` était
      le TEXTE de l'argument ; « jouer 0 3 » puis « jouer 00 3 » écrivaient deux témoins (2-tranche-0, 2-tranche-00),
      la tranche 0 jouée deux fois, puis l'assemblage refusait et la chaîne était perdue (cas B2). Une seule graphie
      par nombre ferme ce chemin. L-7 du même RELU : « jouer 5 3 » passait le contrôle et ne tombait qu'au vrai JOUER
      (`JOUER_LES_VERSIONS.lire_la_tranche` exige 0 ≤ k < N) ; refusé ici, avant tout écrit.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — voir l'en-tête du fichier ; affiche.
    ⑪ TERMINAISON — rend la main ; c'est `__main__` qui passe le code à `sys.exit`.
    [sort: non]
    """
    maitre = argv.count(OPTION_DU_MAITRE)
    argv = [a for a in argv if a != OPTION_DU_MAITRE]
    if maitre > 1 or (maitre and argv[4:5] != ["preparer"]) or \
            len(argv) < 5 or argv[4] not in EXIGEES or len(argv) != 5 + NB_ARGS.get(argv[4], 0) or \
            (argv[4] == "jouer" and not (all(a.isascii() and a.isdigit() and a == str(int(a)) for a in argv[5:]) and
                                         0 <= int(argv[5]) < int(argv[6]))):
        print(__doc__.split("① RÔLE")[0])
        return 2
    racine, sid, essai, etape, args = os.path.abspath(argv[1]), argv[2], argv[3], argv[4], argv[5:]
    if os.path.lexists(os.path.join(racine, ".git")):
        print("ARRÊT : %s porte .git — la moulinette ne tourne que sur une copie (A-861)" % racine)
        return 2
    hors_github = motif_hors_github(etape, os.environ)
    if hors_github:
        print("REFUS de l'étape %s — le calcul passe sur GitHub :\n  %s" % (etape, "\n  ".join(hors_github)))
        return 1
    try:
        os.makedirs(V.dossier(racine, sid, essai), exist_ok=True)
        m = V.motifs(racine, sid, essai, EXIGEES[etape], args[0] if etape == "juger" else None)
        if FAITE.get(etape) in V.temoins(V.dossier(racine, sid, essai)):
            m.append("étape %s déjà faite : un essai ne se refait pas" % etape)
        if etape == "jouer" and not m:
            m += V.decoupage_mele(V.dossier(racine, sid, essai), int(args[1]))
        if m:
            print("REFUS de l'étape %s — la chaîne ⓪ ① ② ③ ④ ne se saute pas (A-919) :\n  %s" % (etape, "\n  ".join(m)))
            return 1
        return faire(racine, sid, essai, etape, args, maitre=bool(maitre))
    except (V.Impossible, OSError, ValueError, KeyError, IndexError) as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
