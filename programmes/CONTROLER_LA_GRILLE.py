#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONTROLER_LA_GRILLE — chaque critère décidé de R-505 v2 est-il BRANCHÉ dans le code ? Écrit le Ven 27-11-2026 (Paris),
lot L4 du plan R505. Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE — POUR LE RELECTEUR ET POUR « LE MARÉCHAL » (l'agent qui surveille que les actions du projet restent
conformes à ses objectifs). Jean-Luc, 27-11-2026 à 13h25 (BACKLOG A-1067) : « toutes les décisions qu'on prend, là,
elles seront bien documentées en autoportant, n'est-ce pas? Et surtout, elles seront bien branchées sur le circuit.
Parce que si on fait tout ça et qu'à la fin, le circuit ne fonctionne pas et que tu me reposes la question et que tu
me dis "Ah oui, c'est vrai, on l'a noté, mais on ne l'a pas fait", ça n'a pas de sens. » La veille, deux décisions
notées n'avaient jamais été exécutées : le lanceur devait tourner sur GitHub (A-965) et tournait en local ; la
correction pour le nombre d'essais devait être branchée avant la première moulinette (A-654) et ne l'était pas.
La réponse est une MATRICE DE TRAÇABILITÉ exécutable : décision → code → épreuve, contrôlée par programme et non par
la mémoire (R-754 : ce qu'un programme peut faire, un programme le fait).

COMMENT SE LIT LA GRILLE — `donnees/GRILLE_R505_V2.csv`, séparateur « ; », une ligne par critère ou affichage de la loi
R-505 version 2 (la règle qui dit si l'on peut se fier à une stratégie, et laquelle joue en direct). Ses colonnes sont
déclarées UNE fois dans programmes/CONTRATS_DES_FICHIERS.py (`GRILLE_R505_V2`) :
  identifiant      E5-3, AFF-7, DIR-2… (numérotés : le numéro que la loi porte) ou E3-GLISSEMENT… (nommés)
  libelle          ce que le critère exige, en une ligne
  role             DÉCIDE (le critère fait le verdict ou le choix) ou AFFICHE (montré, ne décide jamais)
  etape            PRINCIPE, 1 à 6, VERDICT, AFFICHAGE, DIRECT
  decisions        les décisions dont il vient : A-nnn (BACKLOG), n°nn (relevé du 31-10-2026), DÉL-Dnn, R-nnn
  phrase_de_la_loi un extrait COPIÉ TEL QUEL du texte de la loi : il doit s'y retrouver, mot pour mot
  seuils_de_la_loi les clés de la table « LES SEUILS DE CETTE LOI » que ce critère applique (séparées par « , »)
  fonction         `MODULE:fonction` (programmes/MODULE.py) qui l'applique, ou vide ; plusieurs : séparées par « , »
  epreuve          `FICHIER.py:CAS` (tests/FICHIER.py, cas CAS) qui le prouve, ou vide ; plusieurs : « , »
  etat             DÉCIDÉ_NON_BRANCHÉ · BRANCHÉ · PLUS_TARD (la loi dit elle-même « plus tard »)
  constat          ce qui existe aujourd'hui, ce qui manque, l'écart relevé avec la loi (texte libre, ne décide rien)

① RÔLE — Dire, par un code de sortie et une liste lisible, si chaque critère décidé de R-505 v2 est branché : une
  fonction du code qui l'applique et une épreuve qui le prouve, toutes deux EXISTANTES ; et offrir au juge la fonction
  `motifs_de_refus_du_verdict`, qui rend la liste des raisons de REFUSER un verdict (vide seulement si tout ce qui
  retient le verdict est branché), et `motifs_de_refus_de_la_mise_en_direct` (vide seulement si tout est branché).
② CONTEXTE D'APPEL — À la main ou par une relecture : `python3 programmes/CONTROLER_LA_GRILLE.py [--racine D]
  [--grille F] [--loi SOURCE] [--backlog SOURCE] [--voir-les-lots]` ; par l'épreuve tests/EPREUVES_DE_LA_GRILLE_R505_Ven_27-11-2026.py ;
  par le juge à l'installation (étape I1 du plan R505) : `motifs_de_refus_du_verdict(racine)`, appelée là où le
  verdict se rend (aujourd'hui `MODULE_JUGEMENT.grille_de_validation`, appelée par `JUGER_UNE_FICHE.juger_une_fiche`),
  et `motifs_de_refus_de_la_mise_en_direct(racine)` là où une stratégie passerait en direct (étape 6). Au 27-11-2026,
  AUCUN programme du circuit ne les appelle (voir ⑨). DEPUIS LE 03-12-2026 (lot M1FUS8, branche essai-m1-fusion8) : la
  porte appelle `motifs_de_refus_du_verdict` (`JUGER_UNE_FICHE._refus_de_la_grille`), avant tout regard, avec la loi et
  le BACKLOG en copies datées de travail-carte (CONTRATS.LOI_R505_V2_EN_ATTENTE_D_I1) ; la mise en direct n'a toujours
  aucun appelant.
  LES DEUX PORTES (A-1109, application d'A-1067 intégrée à la loi le 27-11-2026, point ⓗ) : « le VERDICT attend que
  toutes les lignes des étapes 1 à 5 soient branchées, la MISE EN DIRECT attend en plus celles de l'étape 6 et du suivi
  en direct ». Lecture de ce programme : les lignes des étapes « 6 » et « DIRECT » ne retiennent que la mise en direct ;
  toutes les autres (PRINCIPE, 1 à 5, VERDICT, AFFICHAGE) retiennent les deux portes. Une FAUTE de la grille ferme les
  deux portes, quelle que soit la ligne : une grille fausse ne dit plus rien de sûr.
③ ENTRÉE — La ligne de commande. `--racine` : le dépôt (défaut : le dossier parent de programmes/). `--grille` : défaut
  `donnees/GRILLE_R505_V2.csv` (CONTRATS_DES_FICHIERS.GRILLE_R505). `--loi` : défaut `gouvernance/REGISTRE_REGLES.md`,
  où la loi vivra après l'installation ; une SOURCE est un chemin (absolu ou sous la racine) ou une référence git
  `REF:CHEMIN`, par exemple `origin/travail-carte:etudes/R505_V2/R505_v2_corps.md`. `--backlog` : défaut
  `BACKLOG_DECISIONS.md`, même forme. `--voir-les-lots` : avant que le Chat réunisse les lots, une fonction ou une
  épreuve absente du dépôt est cherchée aussi sur la branche que le `constat` de la ligne cite (« branche
  origin/lot-r505-… ») ; ce mode ne sert QU'À la relecture : les deux portes ne l'emploient jamais, car le juge ne
  tourne que sur le code qui est dans son dépôt.
④ CONDITIONS D'ENTRÉE — La loi lue doit porter le bloc « R-505 — VERSION 2 » ; la grille doit exister ; le BACKLOG
  doit se lire. Sinon : code 3, la raison à l'écran (R-734 : un contrôle qui n'a pas pu tourner ne rend pas 0).
⑤ SORTIE — Le programme : UN code de sortie. 0 = aucune faute et toute ligne décidée est BRANCHÉE ; 1 = aucune faute,
  mais au moins une ligne DÉCIDÉ_NON_BRANCHÉ (la vérité du 27-11-2026) ; 2 = au moins une FAUTE (fonction ou épreuve
  nommée qui n'existe pas, ligne BRANCHÉE sans fonction ou sans épreuve, critère de la loi sans ligne, ligne sans
  critère dans la loi, extrait introuvable dans la loi, décision absente du BACKLOG, case decisions sans aucun A-nnn,
  rôle contraire à la loi, seuil retiré réclamé par une ligne qui décide, seuil non réclamé, grille sans ligne,
  empreinte de la loi ou des lignes changée depuis le dernier recalage, forme fausse) ;
  3 = le contrôle n'a pas pu tourner. À l'écran : les comptes, chaque faute, les lignes non branchées.
⑥ TRAITEMENT — Voir `controler` (le contrôle) et `identifiants_de_la_loi` (le lien mécanique loi → grille).
⑦ UNITÉ — Des lignes de grille et des identifiants ; aucune grandeur physique.
⑧ POURQUOI — Une décision notée n'est pas une décision exécutée (A-1067, ci-dessus). Le lien entre la loi et la grille
  est MÉCANIQUE dans les deux sens : chaque ligne cite un extrait que le programme retrouve dans la loi (grille → loi),
  et chaque critère NUMÉROTÉ par la loi (étape 2 ① à ⑤, sortie ① à ⑤ de l'étape 3, conditions 1 à 4 de l'étape 4,
  contrôles 1 à 6 de l'étape 5, étape 6 ① à ⑤, affichages ① à ⑪, en direct ① à ⑥, les quatre verdicts, et chaque
  seuil non retiré de la table) doit avoir sa ligne (loi → grille) : retirer une ligne rougit. Ce lien se fait
  TOUJOURS, même sur une grille réduite à son en-tête (défaut D1 de la relecture du 27-11-2026 : une grille vidée
  rendait « TOUT CRITÈRE DÉCIDÉ EST BRANCHÉ — code 0 »).
  LA LOI CHANGE → LA GRILLE ROUGIT (défaut D4) : la ligne LOI-EMPREINTE porte, dans son `constat`, deux empreintes
  sha256 prises au dernier recalage — « loi=… » celle du bloc entier de la loi ramené à ses mots, « lignes=… » celle de
  la liste triée des lignes de la grille, « identifiant;état » (lot M1FUS10, B3 : l'ÉTAT y entre, une ligne passée
  BRANCHÉ à la main rougit). Toute différence est une FAUTE (code 2) jusqu'à ce qu'un relecteur ait
  relu chaque ligne contre la loi nouvelle et recopié les deux empreintes que la faute affiche. Ainsi une phrase
  NOUVELLE de la loi, même sans numéro, et une ligne supprimée, même sans numéro, rougissent.
  Une fonction est cherchée dans l'ARBRE SYNTAXIQUE du programme, sans l'importer : importer exécute du code, et un
  programme du circuit écrit des fichiers (R-752 : on relance sur une copie, jamais sur le dépôt).
⑨ CE QUI CLOCHE — (1) BRANCHÉ veut dire « une fonction NOMMÉE qui existe (arbre syntaxique) et une épreuve NOMMÉE qui
  existe et qui l'APPELLE, directement ou par les programmes qu'elle appelle (arbre syntaxique, `fonctions_atteintes`,
  lot M1FUS10, B3) » : le programme ne prouve ni que la fonction applique EXACTEMENT la phrase (A-1083), ni que le juge l'appelle.
  QUE LE CAS ROUGISSE SANS ELLE se prouve depuis le lot M1FUS12 par programmes/PROUVER_LES_LIGNES_BRANCHEES.py, dont
  la PORTE (`motifs_de_refus_du_verdict`, `motifs_du_recu`) lit le reçu et refuse les lignes qu'il dit REFUSÉES
  (A-1230, 03-12-2026 : le prouveur est une alarme, il ne suffit jamais seul à ouvrir ; les autres lignes non prouvées
  sont affichées pour Cowork) ; `controler` et le code de sortie de `main` ne le lisent pas (ils disent l'état de la
  grille). Le sens reste au relecteur et à la revue de bout en bout (A-1077). (2) Les critères
  NON NUMÉROTÉS par la loi (étape 1, contrôles nommés de l'étape 3, k…) ne sont liés que dans un sens : leur extrait est
  retrouvé ; une phrase NOUVELLE de la loi rougit désormais par l'empreinte, mais l'empreinte ne dit pas QUELLE ligne
  manque : le relecteur le cherche à la main. Proposition pour l'installation (I1) : poser dans la loi une marque par
  critère, par exemple « ⟦G:E3-GLISSEMENT⟧ », et remplacer l'extraction par numéros par la lecture de ces marques (une
  seule lecture, jamais les deux : R-708). L'empreinte rougit aussi sur une retouche qui ne change pas le sens (une
  virgule) : c'est voulu, le recalage est alors une relecture courte. (3) L'extraction suit la forme du texte du
  27-11-2026 (paragraphes « *Ce qu'elle fait* », numéros « 1. », chiffres cerclés) : une réécriture de forme peut la
  tromper ; l'épreuve la calibre sur le texte réel et sur des textes sabotés, mais pas sur une forme future.
  (4) Un extrait copié reste vrai si la loi ajoute ailleurs une condition à ce critère. (5) Le texte libre `constat`
  n'est pas contrôlé, sauf la ligne LOI-EMPREINTE. (6) Un cas d'épreuve est cherché dans l'ARBRE SYNTAXIQUE (défaut
  D2) : une fonction de ce nom, ou ce nom écrit comme premier argument d'un appel ou premier élément d'un couple ; un
  mot en commentaire ne suffit plus, mais une chaîne posée là sans être un cas suffirait encore. (7) Le rôle attendu
  est déduit des MOTS de l'extrait (« affich », « ne décide », « ne bloque »), du préfixe AFF- et des seuils retirés :
  un extrait mal choisi peut tromper ce contrôle, que les lignes PLUS_TARD ne passent pas (elles ne bloquent rien).
⑩ EFFET — Lit la grille, la loi, le BACKLOG et les programmes et épreuves nommés ; lance `git show` en lecture si une
  source est une référence, ou avec --voir-les-lots. N'écrit rien.
⑪ TERMINAISON — `main` sort du programme ; les autres fonctions rendent la main. `git show` est borné à 60 secondes.
"""
import ast
import csv
import functools
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))

ENTETE_DE_LA_LOI = "R-505 — VERSION 2"
LOI_PAR_DEFAUT = "gouvernance/REGISTRE_REGLES.md"
BACKLOG_PAR_DEFAUT = "BACKLOG_DECISIONS.md"
CERCLES = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳"
# A-1109 : les lignes de ces étapes ne retiennent que la mise en direct ; toutes les autres retiennent aussi le verdict.
ETAPES_DE_LA_MISE_EN_DIRECT = ("6", "DIRECT")
# D4 : la ligne qui porte les empreintes du dernier recalage, dans sa case constat (« loi=<64 hex> lignes=<64 hex> »).
LIGNE_D_EMPREINTE = "LOI-EMPREINTE"
# D3 : mots de l'extrait qui disent que le critère s'AFFICHE sans décider.
MOTS_D_AFFICHAGE = re.compile(r"affich|ne décide|ne bloque", re.IGNORECASE)
# L4-1 (lot I1FIX3, 29-11-2026) : les références qu'une case `decisions` peut citer, et que la LOI doit citer aussi.
REFERENCES_CITEES = re.compile(r"A-\d+|n°\s?\d+|DÉL-D\d+|R-\d+")
# L4FIX2 N1 (lot I1FIX3) : les paragraphes de la loi qui portent la mise en direct — ceux de l'« ÉTAPE 6 » jusqu'au
# titre suivant, et celui qui commence par « EN DIRECT ». Une ligne de la grille est des étapes de la mise en direct
# (ETAPES_DE_LA_MISE_EN_DIRECT) SI ET SEULEMENT SI son extrait est dans l'un d'eux (mesuré vrai sur la grille réelle :
# 17 lignes, 0 écart).
TITRES_DE_LA_MISE_EN_DIRECT = (re.compile(r"\*\*ÉTAPE 6\b"), re.compile(r"\*\*EN DIRECT\b"))


def sections_de_la_mise_en_direct(paras):
    """Rend, pour chaque paragraphe de la loi, vrai s'il porte la mise en direct (étape 6 ou « EN DIRECT »).

    ① RÔLE — Rattacher un extrait à sa partie de la loi, pour confronter la case `etape` (L4FIX2 N1 de Cowork : la case
      choisit la porte d'A-1109 et rien ne la confrontait ; passer une ligne de l'étape 5 en « 6 » la retirait de la
      porte du verdict sans aucune faute).
    ② CONTEXTE D'APPEL — `controler`, une fois.
    ③ ENTRÉE — `paras` : les paragraphes non vides du bloc de la loi, dans l'ordre.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste de booléens, un par paragraphe.
      [rend: 1]
    ⑥ TRAITEMENT — un paragraphe qui commence (après « - » et espaces) par « ** » ouvre une partie, sauf l'« ÉPREUVE
      D'ARRIVÉE » de l'étape 3 (un encadré de l'étape) ; la partie est « de la mise en direct » si son titre est l'un de
      TITRES_DE_LA_MISE_EN_DIRECT.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1109 : « le VERDICT attend que toutes les lignes des étapes 1 à 5 soient branchées ; la MISE EN
      DIRECT attend en plus celles de l'étape 6 et du suivi en direct ».
    ⑨ CE QUI CLOCHE — Lit la FORME du texte du 27-11-2026 (titres en gras) ; une réécriture de forme peut la tromper :
      l'épreuve la calibre sur le texte réel.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    rendu, courant = [], False
    for p in paras:
        tete = p.strip().lstrip("- ").strip()
        if tete.startswith("**") and not tete.startswith("**ÉPREUVE D'ARRIVÉE"):
            courant = any(t.match(tete) for t in TITRES_DE_LA_MISE_EN_DIRECT)
        rendu.append(courant)
    return rendu


class ErreurDeLecture(Exception):
    """Le contrôle ne peut pas tourner : une entrée manque ou ne se lit pas (code 3)."""


def _contrat():
    """Charge programmes/CONTRATS_DES_FICHIERS.py comme module, depuis le dossier de ce programme.

    ① RÔLE — Lire les colonnes, les états, les rôles, les étapes et le chemin de la grille là où ils sont déclarés, une
      fois (R-708 : deux écritures d'une même chose divergent toujours).
    ② CONTEXTE D'APPEL — `controler` et `main`, une fois chacun.
    ③ ENTRÉE — Aucune.
    ④ CONDITIONS D'ENTRÉE — CONTRATS_DES_FICHIERS.py est à côté de ce programme.
    ⑤ SORTIE — UNE valeur : le module chargé.
      [rend: 1]
    ⑥ TRAITEMENT — Charger le fichier par son chemin, sans passer par sys.path.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le contrat ne fait que déclarer : le charger n'écrit rien (son ⑤).
    ⑨ CE QUI CLOCHE — Le contrat est un grand fichier ; une faute de syntaxe y fait lever ici, et `main` rend alors 3.
    ⑩ EFFET — Exécute le corps du contrat (déclarations seulement).
    ⑪ TERMINAISON — Rend la main ; lève si le fichier manque ou ne se charge pas.
      [sort: non]
    """
    sp = importlib.util.spec_from_file_location("CONTRATS_DES_FICHIERS_grille",
                                                os.path.join(ICI, "CONTRATS_DES_FICHIERS.py"))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def lire_une_source(racine, source):
    """Rend le texte d'une source : un chemin, ou une référence git « REF:CHEMIN ».

    ① RÔLE — Lire la loi ou le BACKLOG là où ils sont, y compris sur une branche non fusionnée (la loi du 27-11-2026
      vit sur origin/travail-carte), sans copier de fichier.
    ② CONTEXTE D'APPEL — `controler`, deux fois (la loi, le BACKLOG).
    ③ ENTRÉE — `racine` : le dépôt · `source` : un chemin absolu, un chemin sous la racine, ou « REF:CHEMIN ».
    ④ CONDITIONS D'ENTRÉE — Pour une référence, la racine est un dépôt git qui la connaît.
    ⑤ SORTIE — UNE valeur : le texte, en UTF-8.
      [rend: 1]
    ⑥ TRAITEMENT — ① un fichier qui existe (absolu, ou sous la racine) est lu · ② sinon, une source qui porte « : » est
      passée à `git -C racine show` · ③ sinon : ErreurDeLecture.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le Chat réunit les lots sur une branche ; le contrôle doit pouvoir lire la loi avant son installation.
    ⑨ CE QUI CLOCHE — Un chemin de fichier qui contiendrait « : » et n'existerait pas serait tenté comme référence ;
      git échoue alors, et c'est ErreurDeLecture.
    ⑩ EFFET — Lit un fichier ou lance `git show` en lecture.
    ⑪ TERMINAISON — Rend la main ; `git show` est borné à 60 secondes ; lève ErreurDeLecture.
      [sort: non]
    """
    for chemin in (source, os.path.join(racine, source)):
        if os.path.isfile(chemin):
            with open(chemin, encoding="utf-8") as f:
                return f.read()
    if ":" in source:
        try:
            r = subprocess.run(["git", "-C", racine, "show", source], capture_output=True, timeout=60)
        except (OSError, subprocess.TimeoutExpired) as ex:
            raise ErreurDeLecture("git show %s impossible : %s" % (source, ex))
        if r.returncode == 0:
            return r.stdout.decode("utf-8")
        raise ErreurDeLecture("git show %s : %s" % (source, r.stderr.decode("utf-8", "replace").strip()[:200]))
    raise ErreurDeLecture("source introuvable : %s" % source)


def bloc_de_la_loi(texte):
    """Rend le seul bloc de R-505 version 2 dans un texte (le fichier de la loi, ou le REGISTRE entier).

    ① RÔLE — Isoler la loi, pour que les extraits et les numéros ne soient cherchés que dans elle.
    ② CONTEXTE D'APPEL — `controler`, une fois.
    ③ ENTRÉE — `texte` : le texte lu.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte du bloc, de sa ligne d'ouverture à la règle suivante du REGISTRE (ligne qui
      commence par « - **R- ») ou à la fin.
      [rend: 1]
    ⑥ TRAITEMENT — Chercher ENTETE_DE_LA_LOI ; remonter au début de sa ligne ; couper à la règle suivante.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Après l'installation, la loi vit au REGISTRE parmi d'autres règles : un extrait trouvé dans une autre
      règle ne prouverait rien.
    ⑨ CE QUI CLOCHE — Si le REGISTRE portait deux fois l'en-tête, seul le premier bloc serait lu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ErreurDeLecture si l'en-tête manque.
      [sort: non]
    """
    i = texte.find(ENTETE_DE_LA_LOI)
    if i < 0:
        raise ErreurDeLecture("la loi lue ne porte pas « %s »" % ENTETE_DE_LA_LOI)
    debut = texte.rfind("\n", 0, i) + 1
    m = re.search(r"\n- \*\*R-", texte[i:])
    return texte[debut:i + m.start()] if m else texte[debut:]


def _nu(texte):
    """Ramène un texte à ses mots séparés d'une seule espace.

    ① RÔLE — Comparer un extrait à la loi aux espaces près.
    ② CONTEXTE D'APPEL — `controler`, pour chaque extrait et chaque paragraphe.
    ③ ENTRÉE — `texte` : un texte.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte ramené.
      [rend: 1]
    ⑥ TRAITEMENT — Découper aux blancs, recoller par une espace.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un retour à la ligne de plus ou de moins n'est pas un changement de la loi.
    ⑨ CE QUI CLOCHE — Une espace insécable compte comme un blanc (`split` de Python la coupe) ; un tiret ou une
      apostrophe différents restent, eux, une différence.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return " ".join(texte.split())


def identifiants_de_la_loi(bloc):
    """Rend les critères NUMÉROTÉS que la loi porte, et les clés de sa table des seuils.

    ① RÔLE — Le lien loi → grille : la liste de ce que la loi exige sous un numéro, pour que chaque numéro ait sa ligne.
    ② CONTEXTE D'APPEL — `controler`, une fois ; l'épreuve, pour la calibrer sur le texte réel et sur des sabotages.
    ③ ENTRÉE — `bloc` : le bloc rendu par `bloc_de_la_loi`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : {identifiant : paragraphe où il est numéroté} et {clé de seuil : vrai si RETIRÉE (valeur
      « — »)}. Exemple réel (27-11-2026) : 46 identifiants (E2-1…E2-5, E3-S1…E3-S5, E4-1…E4-4, E5-1…E5-6, E6-1…E6-5,
      AFF-1…AFF-11, DIR-1…DIR-6, VERDICT-1…VERDICT-4) et 20 clés, dont 3 retirées.
      [rend: 2]
    ⑥ TRAITEMENT — Les paragraphes sont les lignes non vides. ① Le paragraphe « *Ce qu'elle fait* » qui suit l'en-tête
      « **ÉTAPE n » : étapes 2 et 6, les chiffres cerclés suivis d'une espace puis de « ** » ou d'une lettre, sauf
      « ① à ④ » (une mention, pas un critère) ; étape 3, les mêmes, après « LA SORTIE, CE QUI EST DÉCIDÉ » (E3-S1…) ;
      étapes 4 et 5, les « n. » précédés d'un début, d'une espace ou de « : » et suivis de « ** » ou d'une minuscule.
      ② Le paragraphe « **CE QUE LE VERDICT AFFICHE » : chiffres cerclés suivis d'une majuscule (AFF-n). ③ « **EN
      DIRECT, APRÈS LA VALIDATION** » : chiffres cerclés, sauf mention « ① à ⑥ » (DIR-n). ④ « **LES QUATRE
      VERDICTS** » : chaque passage en gras après le titre (VERDICT-n, dans l'ordre). ⑤ La table qui suit « **LES
      SEUILS DE CETTE LOI** » : chaque ligne « | clé | valeur | … » hors en-tête et filet.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La loi du 27-11-2026 ne porte pas de marque par critère ; ses NUMÉROS en sont une, déjà là, que
      Jean-Luc a validée étape par étape. Les lire évite d'inventer une seconde numérotation.
    ⑨ CE QUI CLOCHE — Dépend de la forme du texte (⑨ (3) du programme). Une mention d'un numéro qui n'existe pas
      (« l'étape 6 ⑦ ») créerait un identifiant de trop : la grille rougirait, ce qui est le sens prudent.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    paras = [p for p in bloc.split("\n") if p.strip()]
    ids, seuils = {}, {}
    cercle_item = re.compile(r"([%s]) (?![àÀ] [%s])(?=\*\*|[^\W\d_])" % (CERCLES, CERCLES))
    numero_item = re.compile(r"(?:^|[\s:])([1-9])\. (?=\*\*|[a-zàâçéèêëîïôûù])")
    etape = None
    for i, p in enumerate(paras):
        s = p.strip()
        m = re.match(r"\*\*ÉTAPE (\d) ", s)
        if m:
            etape = int(m.group(1))
            continue
        if s.startswith("**") and not s.startswith("**ÉPREUVE D'ARRIVÉE") and not s.startswith("**LE JUGE DOIT"):
            etape = None
        if etape and s.startswith("*Ce qu'elle fait*"):
            if etape in (2, 6):
                for c in cercle_item.findall(s):
                    ids["E%d-%d" % (etape, CERCLES.index(c) + 1)] = p
            elif etape == 3:
                j = s.find("LA SORTIE, CE QUI EST DÉCIDÉ")
                if j >= 0:
                    for c in cercle_item.findall(s[j:]):
                        ids["E3-S%d" % (CERCLES.index(c) + 1)] = p
            elif etape in (4, 5):
                for n in numero_item.findall(s):
                    ids["E%d-%s" % (etape, n)] = p
        if s.startswith("**CE QUE LE VERDICT AFFICHE"):
            for c in re.findall(r"([%s]) (?=[A-ZÀ-Ý])" % CERCLES, s):
                ids["AFF-%d" % (CERCLES.index(c) + 1)] = p
        if s.startswith("**EN DIRECT, APRÈS LA VALIDATION**"):
            for c in cercle_item.findall(s):
                ids["DIR-%d" % (CERCLES.index(c) + 1)] = p
        if s.startswith("**LES QUATRE VERDICTS**"):
            gras = re.findall(r"\*\*(.+?)\*\*", s)[1:]
            for n, _g in enumerate(gras, 1):
                ids["VERDICT-%d" % n] = p
        if s.startswith("**LES SEUILS DE CETTE LOI**"):
            for q in paras[i + 1:]:
                q = q.strip()
                if not q.startswith("|"):
                    break
                cases = [x.strip() for x in q.strip("|").split("|")]
                if len(cases) < 2 or cases[0] in ("clé", "") or set(cases[0]) <= set("-: "):
                    continue
                seuils[cases[0]] = (cases[1] == "—")
    return ids, seuils


def _texte_du_depot(racine, chemin_rel, branche=None):
    """Rend le texte d'un fichier du dépôt, dans l'arbre de travail ou sur une branche ; None s'il n'y est pas.

    ① RÔLE — Lire un programme ou une épreuve nommés par la grille, là où on les cherche.
    ② CONTEXTE D'APPEL — `fonction_existe` et `epreuve_existe`, une fois par référence.
    ③ ENTRÉE — `racine` : le dépôt · `chemin_rel` : « programmes/M.py » ou « tests/F.py » · `branche` : None (l'arbre de
      travail) ou une référence git (« origin/lot-r505-W2b ») lue par `git show`.
    ④ CONDITIONS D'ENTRÉE — Pour une branche, la racine est un dépôt git qui la connaît.
    ⑤ SORTIE — UNE valeur : le texte (UTF-8), ou None si le fichier n'existe pas là.
      [rend: 1]
    ⑥ TRAITEMENT — ① sans branche : ouvrir racine/chemin_rel s'il existe · ② avec branche : `git -C racine show
      branche:chemin_rel` ; un refus de git vaut « absent ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Avant que le Chat réunisse les lots, la fonction d'un lot n'est que sur sa branche (--voir-les-lots).
    ⑨ CE QUI CLOCHE — Un fichier illisible en UTF-8 lève UnicodeDecodeError : l'appelant en fait une faute. Un git
      absent vaut « absent » : sens prudent (la ligne rougit).
    ⑩ EFFET — Lit un fichier ou lance `git show` en lecture.
    ⑪ TERMINAISON — Rend la main ; `git show` est borné à 60 secondes.
      [sort: non]
    """
    if branche is None:
        chemin = os.path.join(racine, chemin_rel)
        if not os.path.isfile(chemin):
            return None
        with open(chemin, encoding="utf-8") as f:
            return f.read()
    return _git_show_memorise(racine, branche, chemin_rel)


@functools.lru_cache(maxsize=512)
def _git_show_memorise(racine, branche, chemin_rel):
    """Rend `git -C racine show branche:chemin_rel` décodé en UTF-8, ou None ; mémorisé le temps du processus.

    ① RÔLE — Lire un fichier d'une branche de lot une seule fois par processus.
    ② CONTEXTE D'APPEL — `_texte_du_depot`, avec une branche.
    ③ ENTRÉE — `racine` : le dépôt · `branche` : la référence git · `chemin_rel` : le chemin dans l'arbre.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte, ou None si git refuse (fichier ou branche absents, git introuvable).
      [rend: 1]
    ⑥ TRAITEMENT — `git show`, borné à 60 secondes ; mémoire de 512 entrées.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — L'épreuve contrôle la grille des dizaines de fois : sans mémoire, chaque contrôle relançait git
      pour chacune des quelque 70 références des lots.
    ⑨ CE QUI CLOCHE — Une branche poussée de nouveau pendant le processus n'est pas relue : sans effet sur un
      contrôle, qui dure quelques secondes.
    ⑩ EFFET — Lance `git show` en lecture.
    ⑪ TERMINAISON — Rend la main ; `git show` est borné à 60 secondes.
      [sort: non]
    """
    try:
        r = subprocess.run(["git", "-C", racine, "show", "%s:%s" % (branche, chemin_rel)], capture_output=True,
                           timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout.decode("utf-8") if r.returncode == 0 else None


def fonction_existe(racine, ref, branche=None):
    """Dit si `MODULE:fonction` (ou `MODULE:Classe.methode`) est défini dans programmes/MODULE.py.

    ① RÔLE — Vérifier qu'une fonction nommée par la grille existe vraiment.
    ② CONTEXTE D'APPEL — `controler`, pour chaque fonction nommée (une seconde fois sur la branche citée, avec
      --voir-les-lots).
    ③ ENTRÉE — `racine` : le dépôt · `ref` : « MODULE:fonction » · `branche` : None (l'arbre de travail) ou une
      référence git.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une phrase qui dit pourquoi la fonction n'existe pas, ou "" si elle existe.
      [rend: 1]
    ⑥ TRAITEMENT — ① exiger la forme · ② lire programmes/MODULE.py (`_texte_du_depot`) · ③ chercher, au premier
      niveau de son arbre syntaxique, une définition de fonction (ou une classe puis sa méthode) de ce nom.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — L'arbre syntaxique, et non l'import : importer exécute le programme (⑧ du programme).
    ⑨ CE QUI CLOCHE — Une fonction définie à l'intérieur d'une autre, ou créée à l'exécution, n'est pas vue : elle
      rougit, sens prudent. Une fonction qui existe mais ne fait rien (« return 1 ») passe : le fond est au relecteur.
    ⑩ EFFET — Lit un fichier, ou lance `git show`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    m = re.fullmatch(r"([A-Za-z_][\w-]*):([A-Za-z_]\w*)(?:\.([A-Za-z_]\w*))?", ref)
    if not m:
        return "forme fausse « %s » (attendu MODULE:fonction)" % ref
    ou = "programmes/%s.py%s" % (m.group(1), " sur %s" % branche if branche else "")
    try:
        texte = _texte_du_depot(racine, "programmes/%s.py" % m.group(1), branche)
        if texte is None:
            return "%s n'existe pas" % ou
        arbre = ast.parse(texte)
    except (SyntaxError, UnicodeDecodeError) as ex:
        return "%s illisible (%s)" % (ou, type(ex).__name__)
    for n in arbre.body:
        if m.group(3) is None and isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == m.group(2):
            return ""
        if m.group(3) is not None and isinstance(n, ast.ClassDef) and n.name == m.group(2):
            if any(isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef)) and x.name == m.group(3) for x in n.body):
                return ""
    return "%s n'est pas défini dans %s" % (ref.split(":", 1)[1], ou)


def cas_dans_l_arbre(arbre, cas):
    """Dit si l'arbre syntaxique d'une épreuve DÉFINIT le cas `cas` (défaut D2 de la relecture du 27-11-2026).

    ① RÔLE — Reconnaître un vrai cas d'épreuve, et refuser un mot qui n'est qu'un commentaire ou un texte.
    ② CONTEXTE D'APPEL — `epreuve_existe`, une fois par épreuve nommée.
    ③ ENTRÉE — `arbre` : l'arbre de `ast.parse` du fichier d'épreuve · `cas` : le nom du cas (« E3 », « G6 », « F10 »,
      « e06_cycles_regle_des_auteurs »).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai si le cas est défini.
      [rend: 1]
    ⑥ TRAITEMENT — Parcourir tout l'arbre ; le cas est défini si l'on trouve ① une définition de fonction dont le nom
      est le cas, sans tenir compte des majuscules (« def e3 » pour E3 : les épreuves du projet nomment ainsi leurs cas) ;
      ou ② un appel, autre que print, dont le PREMIER argument est la chaîne exacte du cas (« essai("E3", e3) »,
      « voulu("F10") », « @cas("G1") ») ; ou ③ un couple ou une liste d'au moins deux éléments dont le premier est la
      chaîne exacte du cas (« ("E1", e1) »).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un commentaire « # CAS1 » n'est dans aucun arbre : il ne prouve rien. Le défaut D2 : toute la grille
      BRANCHÉE sur une épreuve faite d'un seul commentaire ouvrait le verrou. Les trois formes ① ② ③ sont celles que
      les épreuves des lots du 27-11-2026 emploient réellement (mesuré sur W2b, W2c, W2d, W2e, L2, L3FIX, L5CORR et le
      tri du 11-11).
    ⑨ CE QUI CLOCHE — Une chaîne écrite comme premier élément d'un couple de données, sans être un cas, passe encore ;
      un nom de fonction quelconque (« main ») passe aussi : le relecteur juge si c'est le bon cas.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    for n in ast.walk(arbre):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.lower() == cas.lower():
            return True
        if isinstance(n, ast.Call) and n.args and isinstance(n.args[0], ast.Constant) and n.args[0].value == cas:
            if not (isinstance(n.func, ast.Name) and n.func.id == "print"):
                return True
        if isinstance(n, (ast.Tuple, ast.List)) and len(n.elts) >= 2 and isinstance(n.elts[0], ast.Constant) \
                and n.elts[0].value == cas:
            return True
    return False


def epreuve_existe(racine, ref, branche=None):
    """Dit si `FICHIER.py:CAS` existe : tests/FICHIER.py présent, et CAS défini dans son arbre syntaxique.

    ① RÔLE — Vérifier qu'une épreuve nommée par la grille existe vraiment.
    ② CONTEXTE D'APPEL — `controler`, pour chaque épreuve nommée (une seconde fois sur la branche citée, avec
      --voir-les-lots).
    ③ ENTRÉE — `racine` : le dépôt · `ref` : « FICHIER.py:CAS » (« tests/ » devant est admis) · `branche` : None ou
      une référence git.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une phrase qui dit pourquoi l'épreuve n'existe pas, ou "" si elle existe.
      [rend: 1]
    ⑥ TRAITEMENT — ① exiger la forme, le cas étant un nom (lettres, chiffres, « _ ») · ② lire tests/FICHIER.py · ③ le
      cas doit être défini dans l'arbre (`cas_dans_l_arbre`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une épreuve sans cas désigné ne dit pas ce qu'elle prouve ; un fichier seul ne suffit pas ; un mot
      en commentaire non plus (défaut D2).
    ⑨ CE QUI CLOCHE — Voir ⑨ de `cas_dans_l_arbre`. Que le cas ROUGISSE sans la fonction n'est pas prouvé ici.
    ⑩ EFFET — Lit un fichier, ou lance `git show`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    m = re.fullmatch(r"(?:tests/)?([\w.-]+\.py):([A-Za-z_]\w*)", ref)
    if not m:
        return "forme fausse « %s » (attendu FICHIER.py:CAS, CAS étant un nom)" % ref
    ou = "tests/%s%s" % (m.group(1), " sur %s" % branche if branche else "")
    try:
        texte = _texte_du_depot(racine, "tests/" + m.group(1), branche)
        if texte is None:
            return "%s n'existe pas" % ou
        arbre = ast.parse(texte)
    except (SyntaxError, UnicodeDecodeError) as ex:
        return "%s illisible (%s)" % (ou, type(ex).__name__)
    if not cas_dans_l_arbre(arbre, m.group(2)):
        return "le cas %s n'est pas défini dans %s (ni fonction, ni cas nommé)" % (m.group(2), ou)
    return ""


def _appels(noeud):
    """Rend les noms appelés sous un nœud de l'arbre syntaxique.
    ① RÔLE — Lire « qui appelle quoi » sans exécuter.
    ② CONTEXTE D'APPEL — `fonctions_atteintes`.
    ③ ENTRÉE — `noeud` : un nœud de `ast.parse`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : l'ensemble des noms appelés (`f(...)` → « f » ; `M.f(...)` → « f »).
    [rend: 1]
    ⑥ TRAITEMENT — parcourir le sous-arbre, garder le nom de chaque appel.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — B3 (lot M1FUS10) : « l'épreuve nommée appelle cette fonction ».
    ⑨ CE QUI CLOCHE — Un appel par une chaîne (`getattr`, une table du contrat comme MESUREURS_DU_JUGE) ou dans un
      processus lancé n'est pas vu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    noms = set()
    for n in ast.walk(noeud):
        if isinstance(n, ast.Call):
            if isinstance(n.func, ast.Name):
                noms.add(n.func.id)
            elif isinstance(n.func, ast.Attribute):
                noms.add(n.func.attr)
    return noms


def fonctions_atteintes(racine, fichier_d_epreuve, graphe=None):
    """Rend les noms de fonctions qu'une épreuve atteint par ses appels, directement ou par les programmes du dépôt.

    ① RÔLE — Exigence B3 du superviseur R-759 du 03-12-2026 : une ligne ne passe plus BRANCHÉ sur un simple nom ; son
      épreuve doit APPELER la fonction nommée.
    ② CONTEXTE D'APPEL — `controler`, une fois par fichier d'épreuve d'une ligne BRANCHÉE.
    ③ ENTRÉE — `racine` : le dépôt · `fichier_d_epreuve` : « tests/F.py » · `graphe` : le rendu de
      `_graphe_des_appels(racine)`, ou None (il est alors lu ici).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : l'ensemble des noms atteints, ou None si le fichier n'est pas dans l'arbre de travail.
      [rend: 1]
    ⑥ TRAITEMENT — ① les noms appelés dans tout le fichier d'épreuve (`_appels`) · ② le graphe des appels des
      programmes de racine/programmes/ : nom de fonction → noms qu'elle appelle (toutes les définitions de ce nom,
      tous fichiers confondus) · ③ la fermeture : tout nom appelé par un nom atteint est atteint.
    ⑦ UNITÉ — Des noms de fonctions.
    ⑧ POURQUOI — L'appel direct seul refusait des lignes vraiment éprouvées à travers la grille (mesuré sur 92fab6ac7 :
      7 épreuves n'appellent leur fonction qu'à travers `grille_de_validation`) ; la fermeture les admet, et un mot en
      commentaire n'appelle rien.
    ⑨ CE QUI CLOCHE — ① Par NOM : deux fonctions homonymes de programmes différents se confondent (sens permissif).
      ② Le fichier entier compte, pas le seul cas nommé. ③ Un appel par une chaîne (MESUREURS_DU_JUGE,
      `getattr`) ou dans un processus lancé (la répétition générale juge en processus neuf) n'est pas vu (sens prudent :
      la ligne rougit). ④ Que l'épreuve ROUGISSE sans la fonction n'est pas prouvé ici. ⑤ Le graphe se relit à chaque
      contrôle (environ une seconde : `controler` le lit une fois et le passe ; une fois par fichier d'épreuve).
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    texte = _texte_du_depot(racine, fichier_d_epreuve)
    if texte is None:
        return None
    try:
        depart = _appels(ast.parse(texte))
    except SyntaxError:
        return set()
    graphe = _graphe_des_appels(racine) if graphe is None else graphe
    vus, pile = set(), list(depart)
    while pile:
        x = pile.pop()
        if x not in vus:
            vus.add(x)
            pile.extend(graphe.get(x, ()))
    return vus


def _graphe_des_appels(racine):
    """Rend le graphe des appels des programmes : {nom de fonction : noms qu'elle appelle}.
    ① RÔLE — Base de `fonctions_atteintes`.
    ② CONTEXTE D'APPEL — `fonctions_atteintes`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le dictionnaire.
    [rend: 1]
    ⑥ TRAITEMENT — chaque racine/programmes/*.py lisible ; chaque définition de fonction (à tout niveau) ajoute ses
      appels à son nom. Un programme illisible est sauté (il ne fait atteindre rien : sens prudent).
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — B3 ; le graphe est gardé (_GRAPHES_LUS) tant qu'aucun programme ne change de date ni de
      taille : l'épreuve de la grille appelle le contrôle des dizaines de fois (2 min dépassées sans cela, mesuré).
    ⑨ CE QUI CLOCHE — voir `fonctions_atteintes` ; un programme réécrit à la même nanoseconde et à la même taille
      garderait l'ancien graphe.
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    dossier = os.path.join(racine, "programmes")
    noms = [n for n in sorted(os.listdir(dossier)) if n.endswith(".py")] if os.path.isdir(dossier) else []
    cle = (os.path.abspath(dossier), tuple((n, os.stat(os.path.join(dossier, n)).st_mtime_ns,
                                            os.stat(os.path.join(dossier, n)).st_size) for n in noms))
    if cle in _GRAPHES_LUS:
        return _GRAPHES_LUS[cle]
    graphe = {}
    for nom in noms:
        try:
            with open(os.path.join(dossier, nom), encoding="utf-8") as f:
                arbre = ast.parse(f.read())
        except (OSError, SyntaxError, UnicodeDecodeError):
            continue
        for n in ast.walk(arbre):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                graphe.setdefault(n.name, set()).update(_appels(n))
    _GRAPHES_LUS.clear()
    _GRAPHES_LUS[cle] = graphe
    return graphe


# Le dernier graphe lu, sous la clé (dossier, (nom, date de modification, taille) de chaque programme) : un programme
# changé change la clé. Rien n'est gardé d'un processus à l'autre.
_GRAPHES_LUS = {}


def empreintes(bloc, identifiants, etats=None):
    """Rend les deux empreintes du recalage : celle de la loi et celle des lignes, ÉTAT compris (défaut D4 ; B3).

    ① RÔLE — La propriété « la loi change → la grille rougit », « une ligne disparaît → la grille rougit », et (lot
      M1FUS10, exigence B3 du superviseur R-759 du 03-12-2026) « une ligne CHANGE D'ÉTAT → la grille rougit ».
    ② CONTEXTE D'APPEL — `controler`, une fois ; l'épreuve.
    ③ ENTRÉE — `bloc` : le bloc de la loi (`bloc_de_la_loi`) · `identifiants` : les identifiants des lignes de la grille
      · `etats` : {identifiant : `cle_d_empreinte(ligne)`} — « état;fonction;épreuve » depuis le lot M1FUS12 (N7 du
      superviseur R-759 de fusion11 : l'état seul laissait changer la fonction et l'épreuve d'une ligne BRANCHÉE sans
      rougir, attaque A3) — ou None (l'ancienne empreinte, identifiants seuls, gardée
      pour les épreuves qui la recalculent sans grille).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : l'empreinte sha256 (64 caractères hexadécimaux) du bloc ramené à ses mots (`_nu`), et
      celle des lignes triées, une par ligne : « identifiant;état;fonction;épreuve » (ou l'identifiant seul si
      `etats` est None),
      jointes par un retour à la ligne.
      [rend: 2]
    ⑥ TRAITEMENT — sha256 sur l'UTF-8 de chaque texte.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — L'extraction par numéros ne voit pas une phrase nouvelle sans numéro (D4, S8 de la relecture), ni une
      ligne non numérotée supprimée (S7) ; une empreinte du TOUT les voit, quelle que soit la forme (R-505 v2 n'a pas
      encore de marque par critère). Le bloc est ramené à ses mots : un retour à la ligne n'est pas un changement de la
      loi, comme pour les extraits.
    ⑨ CE QUI CLOCHE — L'empreinte dit QU'il y a un changement, pas lequel : le relecteur compare les deux textes. La
      faute AFFICHE la valeur à recopier : l'empreinte n'atteste donc AUCUNE relecture (superviseur R-759 de fusion11,
      attaques A1, A1bis, A2 : recopier suffisait à ouvrir la porte) ; depuis le lot M1FUS12, une ligne BRANCHÉE se
      PROUVE par le reçu du prouveur (`motifs_du_recu`), et l'empreinte ne sert plus qu'à signaler. Celui
      qui passe une ligne BRANCHÉ doit recopier l'empreinte : c'est voulu (attaque N1 du superviseur R-759 du
      03-12-2026 : 57 lignes passées BRANCHÉ à la main, même fonction, même épreuve, ouvraient la porte) ; un lot qui
      change des états sur une autre branche verra cette faute à la réunion, et recopiera l'empreinte après relecture.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    loi = hashlib.sha256(_nu(bloc).encode("utf-8")).hexdigest()
    if etats is None:
        lignes = hashlib.sha256("\n".join(sorted(identifiants)).encode("utf-8")).hexdigest()
    else:
        lignes = hashlib.sha256("\n".join("%s;%s" % (i, etats.get(i, "")) for i in sorted(identifiants))
                                .encode("utf-8")).hexdigest()
    return loi, lignes


def cle_d_empreinte(ligne):
    """Rend ce qu'une ligne apporte à l'empreinte des lignes : « état;fonction;épreuve ».
    ① RÔLE — Un seul endroit pour cette clé (R-708) : `controler` et l'épreuve qui recale une grille d'épreuve.
    ② CONTEXTE D'APPEL — `controler`, une fois par ligne ; l'épreuve.
    ③ ENTRÉE — `ligne` : une ligne de la grille (dictionnaire).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le texte.
    [rend: 1]
    ⑥ TRAITEMENT — joindre par « ; ».
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — N7 (superviseur R-759 de fusion11) : changer la fonction ou l'épreuve d'une ligne
    BRANCHÉE sans changer son état ne rougissait pas (attaque A3).
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    return "%s;%s;%s" % (ligne.get("etat", ""), ligne.get("fonction", ""), ligne.get("epreuve", ""))


def empreinte_d_un_fichier(chemin):
    """Rend le sha256 des octets d'un fichier, ou "" s'il ne se lit pas.
    ① RÔLE — Lier le reçu du prouveur à l'état EXACT de la grille, du prouveur et des fichiers d'épreuve.
    ② CONTEXTE D'APPEL — `motifs_du_recu` ; le prouveur (qui l'emprunte ici : un seul calcul, R-708).
    ③ ENTRÉE — `chemin` : un chemin.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : 64 caractères hexadécimaux, ou "".
    [rend: 1]
    ⑥ TRAITEMENT — sha256.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — exigence 1 du superviseur R-759 de fusion11.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    try:
        with open(chemin, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except OSError:
        return ""


def fichier_de_l_epreuve(epreuve):
    """Rend « tests/F.py » pour « F.py:CAS » ou « tests/F.py:CAS ».
    ① RÔLE — Nommer le fichier d'un cas, une fois.
    ② CONTEXTE D'APPEL — `motifs_du_recu`, le prouveur.
    ③ ENTRÉE — `epreuve` : la référence.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur.
    [rend: 1]
    ⑥ TRAITEMENT — couper au
    premier « : ».
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    f = epreuve.split(":", 1)[0].strip()
    return f if f.startswith("tests/") else "tests/" + f


def empreinte_d_une_fonction(racine, ref):
    """Rend le sha256 du texte de la définition de « MODULE:fonction » (ou « MODULE:Classe.methode »), ou "".
    ① RÔLE — Lier le reçu à l'état exact de chaque fonction nommée : une fonction changée refait tomber la porte.
    ② CONTEXTE D'APPEL — `motifs_du_recu` ; le prouveur.
    ③ ENTRÉE — `racine` : la racine, `ref` : la référence.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : 64 caractères hexadécimaux, ou "" si introuvable.
    [rend: 1]
    ⑥ TRAITEMENT — lire programmes/MODULE.py ; la définition au premier niveau (ou la méthode de la classe) ; son texte
    exact (`ast.get_source_segment`, du `def` à sa dernière ligne) ; sha256.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — exigence 1 du superviseur R-759 de fusion11.
    ⑨ CE QUI CLOCHE — les fonctions qu'elle appelle ne sont
    pas couvertes (⑨ (2) du prouveur).
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    m = re.fullmatch(r"([A-Za-z_][\w-]*):([A-Za-z_]\w*)(?:\.([A-Za-z_]\w*))?", ref.strip())
    if not m:
        return ""
    try:
        with open(os.path.join(racine, "programmes", m.group(1) + ".py"), encoding="utf-8") as f:
            texte = f.read()
        arbre = ast.parse(texte)
    except (OSError, SyntaxError, UnicodeDecodeError):
        return ""
    for n in arbre.body:
        cible = None
        if m.group(3) is None and isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == m.group(2):
            cible = n
        elif m.group(3) is not None and isinstance(n, ast.ClassDef) and n.name == m.group(2):
            cible = next((x for x in n.body if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef))
                          and x.name == m.group(3)), None)
        if cible is not None:
            return hashlib.sha256((ast.get_source_segment(texte, cible) or "").encode("utf-8")).hexdigest()
    return ""


def sceau_du_recu(recu):
    """Rend le sceau du reçu : sha256 du JSON canonique du reçu privé de sa clé `sceau`.
    ① RÔLE — Refuser un reçu retouché à la main (un verdict changé, une empreinte recopiée).
    ② CONTEXTE D'APPEL — le
    prouveur, qui scelle ; `motifs_du_recu`, qui vérifie.
    ③ ENTRÉE — `recu` : le reçu (dictionnaire).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : 64 caractères hexadécimaux.
    [rend: 1]
    ⑥ TRAITEMENT — json.dumps(clés triées, ensure_ascii,
    séparateurs fixes).
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — CONTRATS.RECU_DES_LIGNES_BRANCHEES : fabriqué, jamais écrit à la
    main.
    ⑨ CE QUI CLOCHE — un sceau n'est pas une signature : un programme qui le recalcule contrefait le reçu (⑨ (3)
    du prouveur).
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    sans = {k: v for k, v in recu.items() if k != "sceau"}
    return hashlib.sha256(json.dumps(sans, sort_keys=True, ensure_ascii=True, separators=(",", ":"))
                          .encode("utf-8")).hexdigest()


def empreinte_de_la_ligne(racine, ligne):
    """Rend l'empreinte d'UNE ligne BRANCHÉE : son état, sa fonction, son épreuve, le texte de ses fonctions, les
    octets de ses fichiers d'épreuve.
    ① RÔLE — Lier le reçu du prouveur et les relectures du sens LIGNE PAR LIGNE (superviseur R-759 de fusion12, §1.4 :
      « lier le reçu ligne par ligne […] et non aux octets de toute la grille — aujourd'hui, retoucher un constat […]
      invalide les 38 lignes »).
    ② CONTEXTE D'APPEL — Le prouveur (il l'écrit) ; `motifs_du_recu` (elle la recalcule) ; Cowork (il la recopie du
      reçu dans RELECTURES_DU_SENS).
    ③ ENTRÉE — `racine` ; `ligne` : une ligne de la grille (dictionnaire).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 64 caractères hexadécimaux.
    [rend: 1]
    ⑥ TRAITEMENT — Le texte « identifiant;état;fonction;épreuve » (`cle_d_empreinte`), puis « phrase=<case
      phrase_de_la_loi> » et « seuils=<case seuils_de_la_loi> », puis une ligne « fonction=<sha256 du texte de sa
      définition> » par fonction nommée (triées), puis une ligne « epreuve=<tests/F.py>=<sha256 des octets> » par
      fichier d'épreuve (triés) ; sha256 de l'ensemble.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : un seul calcul, lu par la porte, le prouveur et le fichier des relectures. Le LIBELLÉ et le
      CONSTAT n'y entrent pas : les retoucher ne refait tomber aucune ligne. La PHRASE DE LA LOI et les SEUILS y
      entrent (N14 du superviseur R-759 de fusion13, mesuré : la phrase d'AFF-4 remplacée par celle de VERDICT-3 laissait
      l'empreinte identique) : ce que Cowork relit, c'est « ce cas prouve CETTE phrase avec CES seuils » ; une relecture
      ne doit pas survivre à un changement de phrase (décision de Jean-Luc du 03-12-2026 à 19h48, A-1230).
    ⑨ CE QUI CLOCHE — Comme `empreinte_d_une_fonction` : le texte des fonctions APPELÉES n'est pas couvert.
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    parts = ["%s;%s" % (ligne.get("identifiant", ""), cle_d_empreinte(ligne))]
    parts += ["phrase=%s" % ligne.get("phrase_de_la_loi", ""), "seuils=%s" % ligne.get("seuils_de_la_loi", "")]
    parts += ["fonction=%s=%s" % (f, empreinte_d_une_fonction(racine, f)) for f in sorted(_liste(ligne.get("fonction")))]
    fichiers = sorted({fichier_de_l_epreuve(e) for e in _liste(ligne.get("epreuve"))})
    parts += ["epreuve=%s=%s" % (f, empreinte_d_un_fichier(os.path.join(racine, f))) for f in fichiers]
    return hashlib.sha256("\n".join(parts).encode("utf-8")).hexdigest()


def motif_de_l_origine(racine, recu, C):
    """Rend "" si le reçu vient du circuit des épreuves longues (verrou ①), sinon la raison.
    ① RÔLE — Verrou ① du superviseur R-759 de fusion12 (E2) : « le reçu n'est fabriqué QUE par le circuit GitHub ».
      ÉTEINT PAR DÉFAUT (CONTRATS.VERROUS_DE_LA_PORTE) jusqu'à l'accord de Jean-Luc (J1).
    ② CONTEXTE D'APPEL — `motifs_du_recu`, si le verrou est allumé.
    ③ ENTRÉE — `racine` : la racine, `recu` : le reçu, `C` : le contrat.
    ④ CONDITIONS D'ENTRÉE — le reçu est déjà reconnu au contrat (clés, sceau).
    ⑤ SORTIE — UNE valeur : "" ou une phrase.
    [rend: 1]
    ⑥ TRAITEMENT — ① `origine.passage` est fait de chiffres et `origine.pointe` de 40 caractères hexadécimaux ;
      ② sous CONTRATS.RESULTATS_DES_EPREUVES_LONGUES/<passage>/<CODE_DU_PROUVEUR_AU_CIRCUIT>/ (le rangement de
      tests/outils/rapatrier_les_epreuves_longues.py) : RESULTAT.json se lit, son `chemin` est le prouveur, sa
      `pointe_jouee` est la pointe du reçu ; ③ SORTIE.txt (la sortie capturée par le joueur du circuit) contient le
      sceau du reçu.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La preuve la plus simple qui tienne avec ce qui existe (A-1120 : pas de nouveau circuit). Le
      superviseur proposait « le dernier commit du reçu est celui du robot » ; écarté : le circuit des épreuves longues
      ne pousse pas le reçu au dépôt privé, il pousse SA sortie sur une branche epreuves-longues/<passage>/<code>, que le
      Chat rapatrie ; le commit qui pose le reçu est donc celui du Chat, jamais celui du robot. La sortie rapatriée,
      elle, est la trace du passage.
    ⑨ CE QUI CLOCHE — Contournable volontairement : écrire RESULTAT.json et SORTIE.txt à la main ouvre le verrou. Il
      arrête l'inadvertance (un prouveur relancé sur la machine du Chat n'a ni passage ni pointe), pas la fraude.
      THÉORIQUE — à tester au premier passage réel : que GITHUB_RUN_ID et POINTE_JOUEE atteignent bien le prouveur
      (le joueur retire seulement les fichiers de commandes de GitHub de l'environnement).
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    o = recu.get("origine") if isinstance(recu.get("origine"), dict) else {}
    passage, pointe = str(o.get("passage", "")), str(o.get("pointe", ""))
    if not re.fullmatch(r"\d+", passage) or not re.fullmatch(r"[0-9a-f]{40}", pointe):
        return "reçu fabriqué hors du circuit des épreuves longues (aucun passage ni pointe) — verrou ①"
    d = os.path.join(racine, C.RESULTATS_DES_EPREUVES_LONGUES, passage, C.CODE_DU_PROUVEUR_AU_CIRCUIT)
    try:
        with open(os.path.join(d, "RESULTAT.json"), encoding="utf-8") as f:
            res = json.load(f)
        with open(os.path.join(d, "SORTIE.txt"), encoding="utf-8", errors="replace") as f:
            sortie = f.read()
    except (OSError, ValueError) as ex:
        return "sortie du passage %s non rapatriée (%s) — verrou ①" % (passage, type(ex).__name__)
    if res.get("chemin") != "programmes/PROUVER_LES_LIGNES_BRANCHEES.py" or res.get("pointe_jouee") != pointe:
        return "le passage %s rapatrié n'est pas celui du prouveur à cette pointe — verrou ①" % passage
    if recu.get("sceau", "") not in sortie:
        return "la sortie rapatriée du passage %s ne porte pas ce reçu — verrou ①" % passage
    return ""


def relectures_du_sens(racine, C):
    """Rend les relectures du sens : {(identifiant, empreinte) : verdicts}, ou une raison si le fichier ne se lit pas.
    ① RÔLE — Lire le fichier du verrou ② (CONTRATS.RELECTURES_DU_SENS).
    ② CONTEXTE D'APPEL — `motifs_du_recu`.
    ③ ENTRÉE — `racine` : la racine, `C` : le contrat.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs : le dictionnaire (ou None), la raison ("" si lu).
    [rend: 2]
    ⑥ TRAITEMENT — csv « ; » ; en-tête égal au contrat ; ne garde que les lignes dont le relecteur est de
      RELECTEURS_DU_SENS et le verdict de VERDICTS_DU_SENS ; un SENS_REFUSÉ sans motif est ignoré.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Fermé par défaut (R-734) : un fichier absent ou faux ne couvre aucune ligne.
    ⑨ CE QUI CLOCHE — La colonne `relecteur` est écrite par celui qui écrit le fichier : elle dit QUI a relu, elle ne
      le prouve pas (même limite que le verrou ①).
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    try:
        with open(os.path.join(racine, C.RELECTURES_DU_SENS), encoding="utf-8", newline="") as f:
            lecteur = csv.DictReader(f, delimiter=";")
            if list(lecteur.fieldnames or []) != list(C.COLONNES_DES_RELECTURES_DU_SENS):
                return None, "fichier des relectures du sens hors du contrat (en-tête) — verrou ②"
            vus = {}
            for r in lecteur:
                if r.get("relecteur") in C.RELECTEURS_DU_SENS and r.get("verdict") in C.VERDICTS_DU_SENS \
                        and (r["verdict"] != "SENS_REFUSÉ" or (r.get("motif") or "").strip()):
                    vus.setdefault((r["identifiant"], r["empreinte_de_la_ligne"]), set()).add(r["verdict"])
            return vus, ""
    except OSError as ex:
        return None, "fichier des relectures du sens absent ou illisible (%s) — verrou ②" % type(ex).__name__


def motifs_du_recu(racine, chemin_grille=None, chemin_recu=None, toutes_les_etapes=False, verrous=None, a_relire=None):
    """Rend une raison par ligne BRANCHÉE que le dernier reçu du prouveur dit REFUSÉE (ou que le reçu ne laisse pas lire).
    ① RÔLE — Le prouveur est une ALARME (décision de Jean-Luc du 03-12-2026 à 19h48, A-1230 : « on arrête de
      perfectionner le prouveur des lignes ; la preuve qu'une règle est branchée reste la relecture de Cowork, déjà
      obligatoire avant toute installation. Le prouveur reste une alarme : il refuse une ligne qu'il prouve mal
      construite, mais ne suffit jamais seul à l'ouvrir »). La porte REFUSE une ligne BRANCHÉE que le reçu dit REFUSÉE ;
      une ligne NON_ÉPROUVÉE, absente du reçu ou changée depuis le reçu n'est PAS refusée pour ce seul motif : elle est
      AFFICHÉE, pour Cowork (liste `a_relire`).
    ② CONTEXTE D'APPEL — `motifs_de_refus_du_verdict` (toutes_les_etapes=False : hors étapes 6 et DIRECT, A-1109) et
      `motifs_de_refus_de_la_mise_en_direct` (True) ; `main` (avec `a_relire`) ; l'épreuve du prouveur.
    ③ ENTRÉE — `racine` ; `chemin_grille` (défaut CONTRATS.GRILLE_R505) ; `chemin_recu` (défaut
      CONTRATS.RECU_DES_LIGNES_BRANCHEES, sous la racine) ; `toutes_les_etapes` ; `verrous` : None (le réglage
      CONTRATS.VERROUS_DE_LA_PORTE, éteint) ou un dictionnaire de même forme (l'épreuve seule s'en sert) ; `a_relire` :
      None, ou une liste où sont AJOUTÉES les phrases des lignes affichées pour Cowork.
    ④ CONDITIONS D'ENTRÉE — Aucune : toute impossibilité devient une raison.
    ⑤ SORTIE — UNE valeur : une liste de phrases, « ligne BRANCHÉE non prouvée : <identifiant> — <raison> ». Vide = aucune
      ligne BRANCHÉE de la portée n'est refusée par le reçu. Effet de bord voulu : `a_relire` reçoit « ligne BRANCHÉE à
      relire par Cowork : <identifiant> — <raison> ».
    [rend: 1]
    ⑥ TRAITEMENT — Raisons COMMUNES : fichier du reçu ABSENT → chaque ligne affichée (aucun refus : rien n'a été éprouvé,
      rien n'est prouvé mal construit) ; reçu illisible, hors du contrat (clés ou forme), sceau faux, dépôt sali pendant
      le passage, verrou ① allumé et reçu hors du circuit → chaque ligne REFUSÉE (fermé par défaut, R-734 : un reçu qu'on
      ne peut pas croire ne dit pas lesquelles sont REFUSÉES) ; prouveur changé depuis le reçu → les verdicts sont
      périmés : une REFUSÉE reste refusée, les autres sont affichées. PAR LIGNE : absente du reçu → affichée ; entrée
      hors du contrat ou verdict inconnu → refusée ; REFUSÉE → refusée, même si la ligne a changé depuis (il faut
      relancer le prouveur pour lever l'alarme) ; NON_ÉPROUVÉE → affichée ; PROUVÉE mais empreinte d'aujourd'hui
      (`empreinte_de_la_ligne`) différente de celle du reçu → affichée, la raison nomme ce qui a changé. Enfin, verrou
      ② allumé (éteint, A-1230) : sur toute ligne non refusée, aucune relecture SENS_CONFIRMÉ à cette empreinte, ou une
      SENS_REFUSÉ → refusée.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Le superviseur R-759 de fusion13 (/tmp/sup13_rapport.md, §1, §2) : le prouveur mesure qu'un cas DÉPEND
      d'une fonction, jamais qu'il vérifie le SENS de la phrase de la loi ; chaque tour fermait une attaque et la
      suivante passait par une modification de la grille (le seuil de carrefour N = lignes ÷ étapes, retiré ici,
      disparaissait dès qu'on ajoutait trois lignes). Un programme peut dire qu'une ligne est MAL construite (un cas qui
      n'atteint pas sa fonction, rouge sans sabotage) ; il ne peut pas dire qu'elle est BIEN construite.
    ⑨ CE QUI CLOCHE — (1) Une ligne PROUVÉE n'est pas pour autant juste : l'attaque A2 (toutes les lignes sur une même
      fonction) et l'attaque A4 (VERDICT-2 « prouvée » par le cas de référence) ouvrent la porte ; ce qui les arrête est
      la relecture de Cowork AVANT l'installation, que ce programme n'exige pas (verrou ② éteint). (2) Une ligne jamais
      éprouvée n'est pas refusée : c'est voulu (A-1230), elle est seulement affichée. (3) Le sceau refuse la retouche à
      la main, pas la contrefaçon par programme.
    ⑩ EFFET — Lit des fichiers ; ajoute à `a_relire`.
    ⑪ TERMINAISON — Rend la main, toujours.
    [sort: non]"""
    affiches = a_relire if a_relire is not None else []
    try:
        C = _contrat()
        chemin_grille = chemin_grille or os.path.join(racine, C.GRILLE_R505)
        with open(chemin_grille, encoding="utf-8", newline="") as f:
            toutes = list(csv.DictReader(f, delimiter=";"))
        verrous = dict(C.VERROUS_DE_LA_PORTE) if verrous is None else dict(verrous)
    except Exception as ex:                     # fermé par défaut
        return ["reçu de la preuve non contrôlé (%s) : %s" % (type(ex).__name__, ex)]
    lignes = [l for l in toutes if l.get("etat") == "BRANCHÉ"
              and (toutes_les_etapes or l.get("etape") not in ETAPES_DE_LA_MISE_EN_DIRECT)]
    if not lignes:
        return []
    chemin_recu = chemin_recu or os.path.join(racine, C.RECU_DES_LIGNES_BRANCHEES)
    commune, absent, perime, recu = "", "", "", {}
    try:
        with open(chemin_recu, encoding="utf-8") as f:
            recu = json.load(f)
    except FileNotFoundError:
        absent = "reçu du prouveur absent : jamais éprouvée"
    except (OSError, ValueError) as ex:
        commune = "reçu du prouveur illisible (%s) : relancer programmes/PROUVER_LES_LIGNES_BRANCHEES.py" \
                  % type(ex).__name__
    if not commune and not absent:
        if not isinstance(recu, dict) or set(recu) != set(C.CLES_DU_RECU) or recu.get("forme") != C.FORME_DU_RECU \
                or not isinstance(recu.get("lignes"), dict):
            commune = "reçu hors du contrat (clés ou forme)"
        elif recu.get("sceau") != sceau_du_recu(recu):
            commune = "reçu retouché depuis sa fabrication (sceau faux) : un reçu ne s'écrit pas à la main"
        elif not isinstance(recu.get("depot"), dict) or recu["depot"].get("avant") != recu["depot"].get("apres"):
            commune = "le dépôt a changé pendant le passage du prouveur : reçu sans valeur"
        elif verrous.get("RECU_DU_CIRCUIT"):
            commune = motif_de_l_origine(racine, recu, C)
        if not commune and recu.get("prouveur") != empreinte_d_un_fichier(
                os.path.join(ICI, "PROUVER_LES_LIGNES_BRANCHEES.py")):
            perime = "le prouveur a changé depuis le reçu : verdict périmé, relancer le prouveur"
    relus, pourquoi_relus = (relectures_du_sens(racine, C) if verrous.get("RELECTURE_DU_SENS") else ({}, ""))
    motifs = []
    for l in lignes:
        ident = l["identifiant"]
        pourquoi, note = commune, absent
        e = {} if (commune or absent) else recu["lignes"].get(ident)
        if not pourquoi and not note and not isinstance(e, dict):
            note = "absente du reçu (portée du dernier passage : %s) : jamais éprouvée" % (
                recu.get("portee") if recu.get("portee") == "TOUTES" else "sous-ensemble")
        elif not pourquoi and not note and set(C.CLES_D_UNE_LIGNE_DU_RECU) - set(e):
            pourquoi = "entrée du reçu hors du contrat"
        elif not pourquoi and not note and e["verdict"] not in C.VERDICTS_DU_RECU:
            pourquoi = "verdict du reçu inconnu : %s" % e["verdict"]
        elif not pourquoi and not note and e["verdict"] == "REFUSÉE":
            pourquoi = "REFUSÉE par le prouveur : %s" % str(e.get("raison", ""))[:300]
        elif not pourquoi and not note and e["verdict"] != "PROUVÉE":
            note = "%s par le prouveur : %s" % (e["verdict"], str(e.get("raison", ""))[:300])
        elif not pourquoi and not note and perime:
            note = perime
        empreinte = "" if pourquoi else empreinte_de_la_ligne(racine, l)
        if not pourquoi and not note and e.get("empreinte_de_la_ligne") != empreinte:
            if (e["etat"], e["fonction"], e["epreuve"]) != (l["etat"], l["fonction"], l["epreuve"]):
                note = "état, fonction ou épreuve changés depuis le reçu"
            else:
                note = "la ligne a changé depuis le reçu (phrase de la loi ou seuils)"
                for ref in _liste(l["fonction"]):
                    if e["empreintes_des_fonctions"].get(ref) != empreinte_d_une_fonction(racine, ref):
                        note = "la fonction %s a changé depuis le reçu" % ref
                        break
                else:
                    for ep in _liste(l["epreuve"]):
                        fe = fichier_de_l_epreuve(ep)
                        if e["empreintes_des_epreuves"].get(fe) != empreinte_d_un_fichier(os.path.join(racine, fe)):
                            note = "l'épreuve %s a changé depuis le reçu" % fe
                            break
        if not pourquoi and verrous.get("RELECTURE_DU_SENS"):
            if relus is None:
                pourquoi = pourquoi_relus
            else:
                v = relus.get((ident, empreinte), set())
                if "SENS_REFUSÉ" in v:
                    pourquoi = "sens REFUSÉ par le relecteur à cette empreinte — verrou ②"
                elif "SENS_CONFIRMÉ" not in v:
                    pourquoi = "aucune relecture du sens à l'empreinte d'aujourd'hui — verrou ②"
        if pourquoi:
            motifs.append("ligne BRANCHÉE non prouvée : %s — %s" % (ident, pourquoi))
        elif note:
            affiches.append("ligne BRANCHÉE à relire par Cowork : %s — %s" % (ident, note))
    return motifs


def _liste(case):
    """Découpe une case à plusieurs valeurs séparées par « , ».

    ① RÔLE — Lire les cases `fonction`, `epreuve` et `seuils_de_la_loi`.
    ② CONTEXTE D'APPEL — `controler`, trois fois par ligne.
    ③ ENTRÉE — `case` : le texte de la case, ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des valeurs non vides.
      [rend: 1]
    ⑥ TRAITEMENT — Couper aux virgules, ôter les blancs, écarter les vides.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un critère peut être appliqué par deux fonctions et prouvé par deux cas.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return [x.strip() for x in (case or "").split(",") if x.strip()]


def _existe_ici_ou_sur_le_lot(racine, ref, verifier, constat, voir_les_lots):
    """Vérifie une fonction ou une épreuve dans le dépôt, puis, avec --voir-les-lots, sur la branche que cite le constat.

    ① RÔLE — Dire si une référence existe, et où elle a été vue.
    ② CONTEXTE D'APPEL — `controler`, pour chaque fonction et chaque épreuve nommées.
    ③ ENTRÉE — `racine` : le dépôt · `ref` : la référence · `verifier` : `fonction_existe` ou `epreuve_existe` ·
      `constat` : la case constat de la ligne · `voir_les_lots` : vrai pour chercher aussi sur la branche citée.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la raison de l'absence ("" si elle existe), et la branche où elle a été vue (None si
      elle est dans le dépôt, ou absente).
      [rend: 2]
    ⑥ TRAITEMENT — ① dans le dépôt · ② sinon, si voir_les_lots, sur chaque « branche origin/… » citée par le constat,
      dans l'ordre · ③ sinon la raison du dépôt.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les lots du 27-11-2026 vivent sur des branches à part tant que le Chat ne les a pas réunis ; la
      relecture doit pouvoir vérifier la grille avant la réunion, sans jamais ouvrir le verrou du juge (les portes
      n'emploient pas ce mode).
    ⑨ CE QUI CLOCHE — Une branche supprimée après la réunion n'est plus lue : la fonction doit alors être dans le dépôt.
    ⑩ EFFET — Lit des fichiers ; peut lancer `git show`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    r = verifier(racine, ref)
    if not r or not voir_les_lots:
        return r, None
    for branche in re.findall(r"branche (origin/[\w./-]+[\w])", constat or ""):
        if not verifier(racine, ref, branche):
            return "", branche
    return r, None


def seuils_en_double_differents(racine, bloc, C):
    """Rend une faute par seuil que la loi et le fichier des seuils en attente portent tous deux, sous deux valeurs.

    ① RÔLE — Empêcher qu'un seuil changé dans la loi soit ignoré par le juge, qui lit encore le fichier (R-708).
    ② CONTEXTE D'APPEL — `controler` (③bis), donc la porte du juge, le recalage de la grille et l'épreuve de la grille.
    ③ ENTRÉE — `racine` : le dépôt · `bloc` : le texte de R-505 v2 · `C` : le contrat.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des phrases ; vide si aucune clé commune ne diffère, ou si le fichier n'existe plus.
      [rend: 1]
    ⑥ TRAITEMENT — Lire les lignes « | clé | valeur | … » sous « LES SEUILS DE CETTE LOI » ; lire le fichier (lignes « # »
      sautées) ; comparer les textes des deux valeurs, espaces du bord retirés, pour chaque clé présente des deux côtés.
    ⑦ UNITÉ — Des textes, jamais convertis : « 0,3 » et « 0,30 » diffèrent, côté strict.
    ⑧ POURQUOI — LR-2 du RELU de Cowork du 01-01-2027 : 0,30 changé en 0,10 dans la loi, le juge lisait toujours 0,30.
      Les clés communes sont trouvées, jamais énumérées : une clé ajoutée des deux côtés est gardée aussitôt.
    ⑨ CE QUI CLOCHE — Les deux copies demeurent ; ce contrôle les empêche de diverger, il ne les réunit pas.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ; lève OSError ou UnicodeDecodeError si le fichier existe et ne se lit pas (la porte refuse).
      [sort: non]
    """
    chemin = os.path.join(racine, C.SEUILS_EN_ATTENTE_DU_REGISTRE)
    if not os.path.exists(chemin):
        return []
    loi, dedans = {}, False
    for ligne in bloc.split("\n"):
        s = ligne.strip()
        if s.startswith("**LES SEUILS DE CETTE LOI**"):
            dedans = True
        elif dedans and s.startswith("|"):
            cases = [x.strip() for x in s.strip("|").split("|")]
            if len(cases) >= 2:
                loi[cases[0]] = cases[1]
        elif dedans and s and loi:
            break
    with open(chemin, encoding="utf-8", newline="") as f:
        rangs = [r for r in csv.reader(x for x in f if x.strip() and not x.lstrip().startswith("#")) if len(r) >= 2]
    return ["le seuil « %s » vaut « %s » dans la loi et « %s » dans %s, que lit le juge : mettre la même valeur aux deux "
            "endroits" % (r[0].strip(), loi[r[0].strip()], r[1].strip(), C.SEUILS_EN_ATTENTE_DU_REGISTRE)
            for r in rangs if r[0].strip() in loi and loi[r[0].strip()] != r[1].strip()]


def controler(racine, chemin_grille=None, source_loi=None, source_backlog=None, voir_les_lots=False):
    """Confronte la grille à la loi, au BACKLOG, aux programmes et aux épreuves.

    ① RÔLE — Le contrôle entier, rendu en données pour `main` et pour les deux portes.
    ② CONTEXTE D'APPEL — `main` ; `motifs_de_refus_du_verdict` ; `motifs_de_refus_de_la_mise_en_direct` ; l'épreuve.
    ③ ENTRÉE — `racine` : le dépôt · `chemin_grille` : la grille (défaut : CONTRATS.GRILLE_R505 sous la racine) ·
      `source_loi` : la loi (défaut LOI_PAR_DEFAUT) · `source_backlog` : le BACKLOG (défaut BACKLOG_PAR_DEFAUT) ·
      `voir_les_lots` : vrai pour chercher aussi les références absentes sur la branche citée (③ du programme).
    ④ CONDITIONS D'ENTRÉE — Voir ④ du programme.
    ⑤ SORTIE — UNE valeur : un dictionnaire de huit clés — `fautes` (liste de phrases), `non_branchees` (identifiants
      DÉCIDÉ_NON_BRANCHÉ), `non_branchees_du_verdict` (les mêmes, hors étapes 6 et DIRECT : A-1109), `pretes` (non
      branchées dont fonction et épreuve existent déjà : à passer BRANCHÉ après relecture), `plus_tard` (identifiants
      PLUS_TARD), `vus_sur_un_lot` (« identifiant : référence sur branche », avec voir_les_lots), `empreintes`
      ({loi, lignes} : celles du texte lu, à recopier au recalage), `comptes` ({lignes, branchees, ids_de_la_loi,
      seuils}).
      [rend: 1]
    ⑥ TRAITEMENT — ① lire le contrat, la grille (en-tête égal au contrat, sinon faute), la loi (bloc R-505 v2) et le
      BACKLOG · ② par ligne : identifiant unique et non vide ; role, etape, etat dans les valeurs du contrat ; decisions
      portant au moins un A-nnn (D5), et chaque A-nnn présent au BACKLOG en tête de ligne de table ; extrait non vide et
      retrouvé dans la loi aux espaces près ; pour un identifiant numéroté, extrait dans LE paragraphe où la loi le
      numérote ; hors PLUS_TARD, rôle égal au rôle que dit la loi (D3 : AFFICHE si l'identifiant commence par AFF-, si
      l'extrait porte un mot d'affichage, ou si tous ses seuils sont retirés ; DÉCIDE sinon) ; chaque seuil réclamé
      dans la table, et jamais un seuil retiré par une ligne qui DÉCIDE ; chaque fonction et épreuve nommées
      existantes ; BRANCHÉ exige au moins une fonction et une épreuve ; PLUS_TARD exige « plus tard » dans le même
      paragraphe de la loi, avant ou dans l'extrait · ③ TOUJOURS (D1) : une grille sans ligne est une faute ; chaque
      identifiant numéroté de la loi a sa ligne ; chaque seuil non retiré est réclamé · ④ les empreintes de la loi et
      des lignes égales à celles de la ligne LOI-EMPREINTE (D4).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir ⑧ du programme. D1 à D6 : relecture neuve du lot L4, 27-11-2026 (fichier de preuve V1_RELU_L4).
    ⑨ CE QUI CLOCHE — Voir ⑨ du programme.
    ⑩ EFFET — Lit des fichiers ; peut lancer `git show`.
    ⑪ TERMINAISON — Rend la main ; lève ErreurDeLecture si une entrée manque.
      [sort: non]
    """
    C = _contrat()
    colonnes = list(C.GRILLE_R505_V2)
    chemin_grille = chemin_grille or os.path.join(racine, C.GRILLE_R505)
    if not os.path.isfile(chemin_grille):
        raise ErreurDeLecture("grille introuvable : %s" % chemin_grille)
    bloc = bloc_de_la_loi(lire_une_source(racine, source_loi or LOI_PAR_DEFAUT))
    backlog = lire_une_source(racine, source_backlog or BACKLOG_PAR_DEFAUT)
    actions = set(re.findall(r"(?m)^\| (A-\d+) \|", backlog))
    if not actions:
        raise ErreurDeLecture("le BACKLOG lu ne porte aucune action « | A-nnn | »")
    ids_loi, seuils_loi = identifiants_de_la_loi(bloc)
    paras = [p for p in bloc.split("\n") if p.strip()]
    paras_nus = [_nu(p) for p in paras]
    bloc_nu = _nu(bloc)
    du_direct = sections_de_la_mise_en_direct(paras)                       # L4FIX2 N1 (lot I1FIX3)
    refs_de_la_loi = {x.replace(" ", "") for x in REFERENCES_CITEES.findall(bloc)}   # L4-1 (lot I1FIX3)
    fautes, non_branchees, pretes, plus_tard, vus, reclames = [], [], [], [], set(), set()
    du_verdict, sur_un_lot, constat_d_empreinte = [], [], None
    etats_lus = {}                     # B3 (lot M1FUS10) : l'état de chaque ligne entre dans l'empreinte des lignes
    atteintes_par = {}                 # B3 : épreuve → noms de fonctions atteintes par ses appels (calculé une fois)
    with open(chemin_grille, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f, delimiter=";")
        if list(lecteur.fieldnames or []) != colonnes:
            fautes.append("en-tête de la grille différent du contrat GRILLE_R505_V2 : %s" % lecteur.fieldnames)
            lignes = []
        else:
            lignes = list(lecteur)
    forme_numerotee = re.compile(r"(E[2-6]-S?\d+|AFF-\d+|DIR-\d+|VERDICT-\d+)")
    branchees = 0
    for n, l in enumerate(lignes, 2):
        ident = (l.get("identifiant") or "").strip()
        ou = "ligne %d (%s)" % (n, ident or "sans identifiant")
        if None in l or any(v is None for v in l.values()):
            fautes.append("%s : nombre de cases différent de l'en-tête" % ou)
            continue
        if not ident:
            fautes.append("%s : identifiant vide" % ou)
            continue
        if ident in vus:
            fautes.append("%s : identifiant écrit deux fois" % ou)
        vus.add(ident)
        etats_lus[ident] = cle_d_empreinte(l)          # N7 (lot M1FUS12) : état, fonction et épreuve
        if ident == LIGNE_D_EMPREINTE:
            constat_d_empreinte = l["constat"]
        if l["role"] not in C.ROLES_DE_LA_GRILLE:
            fautes.append("%s : role « %s » hors contrat %s" % (ou, l["role"], C.ROLES_DE_LA_GRILLE))
        if l["etape"] not in C.ETAPES_DE_LA_GRILLE:
            fautes.append("%s : etape « %s » hors contrat" % (ou, l["etape"]))
        if l["etat"] not in C.ETATS_DE_LA_GRILLE:
            fautes.append("%s : etat « %s » hors contrat %s" % (ou, l["etat"], C.ETATS_DE_LA_GRILLE))
        if not l["decisions"].strip():
            fautes.append("%s : aucune décision citée" % ou)
        elif not re.search(r"A-\d+", l["decisions"]):
            fautes.append("%s : aucune décision du BACKLOG (A-nnn) dans « %s »" % (ou, l["decisions"]))
        for a in re.findall(r"A-\d+", l["decisions"]):
            if a not in actions:
                fautes.append("%s : %s absente du BACKLOG lu" % (ou, a))
        # L4-1 (Cowork ; lot I1FIX3) : toute référence citée par la ligne est citée par la loi (mesuré vrai sur la
        # grille réelle, 0 écart) : un numéro recopié faux (A-1059, n°999, DÉL-D99) rougit
        for x in REFERENCES_CITEES.findall(l["decisions"]):
            if x.replace(" ", "") not in refs_de_la_loi:
                fautes.append("%s : %s citée par la ligne, absente de la loi" % (ou, x))
        extrait = _nu(l["phrase_de_la_loi"])
        if not extrait:
            fautes.append("%s : phrase_de_la_loi vide" % ou)
        elif extrait not in bloc_nu:
            fautes.append("%s : l'extrait n'est pas dans la loi, mot pour mot : « %s »" % (ou, extrait[:80]))
        elif forme_numerotee.fullmatch(ident):
            if ident not in ids_loi:
                fautes.append("%s : la loi ne numérote pas ce critère" % ou)
            elif extrait not in _nu(ids_loi[ident]):
                fautes.append("%s : l'extrait n'est pas dans le paragraphe où la loi numérote %s" % (ou, ident))
        if extrait and extrait in bloc_nu and l["etape"] in C.ETAPES_DE_LA_GRILLE:
            # L4FIX2 N1 (lot I1FIX3) : la case `etape` choisit la porte (A-1109) ; elle est confrontée à la partie de
            # la loi où se trouve l'extrait
            ou_dans_la_loi = {du_direct[i] for i, q in enumerate(paras_nus) if extrait in q}
            if ou_dans_la_loi and ou_dans_la_loi != {l["etape"] in ETAPES_DE_LA_MISE_EN_DIRECT}:
                fautes.append("%s : étape « %s », mais l'extrait est %s de la loi (A-1109 : la case étape choisit la "
                              "porte)" % (ou, l["etape"], "dans l'étape 6 ou « EN DIRECT »" if True in ou_dans_la_loi
                                          else "hors de l'étape 6 et d'« EN DIRECT »"))
        if l["etat"] == "PLUS_TARD" and extrait and extrait in bloc_nu:
            para = next((q for q in paras_nus if extrait in q), "")
            if "plus tard" not in para[:para.find(extrait) + len(extrait)].lower():
                fautes.append("%s : PLUS_TARD sans « plus tard » dans la loi, avant ou dans l'extrait" % ou)
        seuils = _liste(l["seuils_de_la_loi"])
        for s in seuils:
            reclames.add(s)
            if s not in seuils_loi:
                fautes.append("%s : seuil « %s » absent de la table de la loi" % (ou, s))
            elif seuils_loi[s] and l["role"] == "DÉCIDE":
                fautes.append("%s : DÉCIDE avec le seuil « %s », que la loi a retiré (valeur « — »)" % (ou, s))
        if l["etat"] != "PLUS_TARD" and l["role"] in C.ROLES_DE_LA_GRILLE:
            affiche = (ident.startswith("AFF-") or bool(MOTS_D_AFFICHAGE.search(extrait))
                       or bool(seuils and all(seuils_loi.get(s) for s in seuils)))
            attendu = "AFFICHE" if affiche else "DÉCIDE"
            if l["role"] != attendu:
                fautes.append("%s : role %s, la loi dit %s (préfixe AFF-, mots d'affichage de l'extrait, seuils "
                              "retirés)" % (ou, l["role"], attendu))
        fonctions, epreuves = _liste(l["fonction"]), _liste(l["epreuve"])
        trouvees = []
        for ref, verifier, quoi in ([(x, fonction_existe, "fonction") for x in fonctions]
                                    + [(x, epreuve_existe, "épreuve") for x in epreuves]):
            r, branche = _existe_ici_ou_sur_le_lot(racine, ref, verifier, l["constat"], voir_les_lots)
            if r:
                fautes.append("%s : %s %s" % (ou, quoi, r))
            else:
                trouvees.append(ref)
                if branche:
                    sur_un_lot.append("%s : %s sur %s" % (ident, ref, branche))
        if l["etat"] == "BRANCHÉ":
            if not fonctions or not epreuves:
                fautes.append("%s : BRANCHÉ sans %s" % (ou, "fonction" if not fonctions else "épreuve"))
            else:
                branchees += 1
                # B3 (lot M1FUS10, superviseur R-759 du 03-12-2026 ; remplace L4-4 « l'épreuve NOMME une de ses
                # fonctions », qu'un mot en commentaire satisfaisait) : chaque épreuve d'une ligne BRANCHÉE APPELLE au
                # moins une des fonctions de sa ligne, directement ou par les programmes qu'elle appelle — lu dans les
                # ARBRES SYNTAXIQUES (`fonctions_atteintes`), jamais par recherche de mot. Mesuré sur la grille de
                # 92fab6ac7 : 35 couples (ligne, épreuve), 1 seul n'atteint aucune fonction (AFF-EPOQUES-GAGNANTES, L5).
                voulus = {f.rpartition(":")[2].split(".")[-1] for f in fonctions}
                for e in epreuves:
                    if e not in trouvees:
                        continue                  # déjà une faute (épreuve introuvable)
                    fichier = e.split(":", 1)[0]
                    fichier = fichier if fichier.startswith("tests/") else "tests/" + fichier
                    if fichier not in atteintes_par:
                        if "" not in atteintes_par:                # le graphe des programmes, lu une fois
                            atteintes_par[""] = _graphe_des_appels(racine)
                        atteintes_par[fichier] = fonctions_atteintes(racine, fichier, atteintes_par[""])
                    atteintes = atteintes_par[fichier]
                    if atteintes is None:
                        continue                  # sur un lot seulement (--voir-les-lots) : rien à lire ici
                    if not (atteintes & voulus):
                        fautes.append("%s : l'épreuve %s n'appelle aucune de ses fonctions (%s), ni directement ni par "
                                      "les programmes qu'elle appelle (arbre syntaxique)"
                                      % (ou, e, ", ".join(sorted(voulus))))
        elif l["etat"] == "DÉCIDÉ_NON_BRANCHÉ":
            non_branchees.append(ident)
            if l["etape"] not in ETAPES_DE_LA_MISE_EN_DIRECT:
                du_verdict.append(ident)
            if fonctions and epreuves and len(trouvees) == len(fonctions) + len(epreuves):
                pretes.append(ident)
        elif l["etat"] == "PLUS_TARD":
            plus_tard.append(ident)
    # ③ le lien loi → grille se fait TOUJOURS, même sur une grille vide (défaut D1)
    if not lignes:
        fautes.append("la grille ne porte aucune ligne : le lien loi → grille ne se saute jamais")
    for ident in sorted(set(ids_loi) - vus):
        fautes.append("la loi porte %s, la grille n'a pas sa ligne" % ident)
    for s in sorted(k for k, retire in seuils_loi.items() if not retire and k not in reclames):
        fautes.append("le seuil « %s » de la loi n'est réclamé par aucune ligne" % s)
    # ③bis un seuil écrit dans la loi ET dans le fichier que lit le juge : deux valeurs différentes → la porte se ferme (LR-2)
    fautes += seuils_en_double_differents(racine, bloc, C)
    # ④ la loi change → la grille rougit (défaut D4)
    e_loi, e_lignes = empreintes(bloc, vus, etats_lus)
    if constat_d_empreinte is None:
        fautes.append("la grille n'a pas de ligne %s : la loi peut changer sans que la grille rougisse"
                      % LIGNE_D_EMPREINTE)
    else:
        portee = dict(re.findall(r"\b(loi|lignes)=([0-9a-f]{64})\b", constat_d_empreinte))
        if portee.get("loi") != e_loi:
            fautes.append("la loi a changé depuis le dernier recalage de la grille (empreinte du texte lu : loi=%s) :"
                          " relire chaque ligne contre la loi, puis recopier l'empreinte dans %s" % (e_loi,
                                                                                       LIGNE_D_EMPREINTE))
        if portee.get("lignes") != e_lignes:
            fautes.append("les lignes de la grille ont changé depuis le dernier recalage (empreinte de « identifiant;"
                          "état;fonction;épreuve » de chaque ligne lue : lignes=%s) : une ligne retirée, ajoutée, ou "
                          "dont l'état, la fonction ou l'épreuve a changé se relit, puis l'empreinte se recopie dans "
                          "%s — recopier ne prouve rien : une ligne BRANCHÉE se prouve par le reçu du prouveur "
                          "(motifs_de_refus_du_verdict)" % (e_lignes, LIGNE_D_EMPREINTE))
    return {"fautes": fautes, "non_branchees": non_branchees, "non_branchees_du_verdict": du_verdict,
            "pretes": pretes, "plus_tard": plus_tard, "vus_sur_un_lot": sur_un_lot,
            "empreintes": {"loi": e_loi, "lignes": e_lignes},
            "comptes": {"lignes": len(lignes), "branchees": branchees, "ids_de_la_loi": len(ids_loi),
                        "seuils": len(seuils_loi)}}


def motifs_de_refus_du_verdict(racine, chemin_grille=None, source_loi=None, source_backlog=None, chemin_recu=None):
    """Rend les raisons de REFUSER un verdict de R-505 v2 ; une liste vide seulement si les étapes 1 à 5 sont branchées.

    ① RÔLE — Le verrou que Jean-Luc a demandé (A-1067 ②) : « le juge REFUSE de rendre un verdict tant qu'un critère
      décidé n'est pas branché », réglé PAR ÉTAPE par A-1109 : le verdict attend les lignes des étapes 1 à 5 (et les
      lignes PRINCIPE, VERDICT, AFFICHAGE), pas celles de l'étape 6 ni du suivi en direct.
    ② CONTEXTE D'APPEL — Le juge, avant tout regard : `JUGER_UNE_FICHE._refus_de_la_grille` (lot M1FUS8, 03-12-2026,
      avant l'installation I1, avec la loi et le BACKLOG en copies datées) ; si la liste n'est pas vide, la porte rend
      NON TRANCHÉE, « MESURE MANQUANTE grille », et la liste est écrite dans ses raisons. L'épreuve.
    ③ ENTRÉE — `racine`, `chemin_grille`, `source_loi`, `source_backlog` : comme `controler` · `chemin_recu` : le
      reçu du prouveur, passé tel quel à `motifs_du_recu` (None : celui du contrat).
    ④ CONDITIONS D'ENTRÉE — Aucune : toute impossibilité devient un motif.
    ⑤ SORTIE — UNE valeur : une liste de phrases. Vide = le verdict peut sortir.
      [rend: 1]
    ⑥ TRAITEMENT — Appeler `controler` (jamais en mode --voir-les-lots) ; motifs = chaque faute, puis une phrase par
      ligne DÉCIDÉ_NON_BRANCHÉ hors étapes 6 et DIRECT, puis (lot M1FUS12) une phrase par ligne BRANCHÉE hors étapes 6
      et DIRECT que le reçu du prouveur dit REFUSÉE (`motifs_du_recu` ; `chemin_recu` : défaut du contrat) ; une
      exception, quelle qu'elle soit, devient un motif.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Fermé par défaut : une grille illisible, absente, vide ou fausse ne laisse jamais passer un verdict
      (R-734).
    ⑨ CE QUI CLOCHE — Les lignes PLUS_TARD ne bloquent pas : c'est la loi qui les dit « plus tard », et le programme
      l'exige mot pour mot ; décider qu'une ligne passe en PLUS_TARD reste un changement de la grille, relu, et qui
      change l'empreinte des lignes.
    ⑩ EFFET — Celui de `controler`.
    ⑪ TERMINAISON — Rend la main, toujours.
      [sort: non]
    """
    try:
        r = controler(racine, chemin_grille, source_loi, source_backlog)
    except Exception as ex:  # fermé par défaut : toute panne refuse
        return ["grille non contrôlée (%s) : %s" % (type(ex).__name__, ex)]
    return (list(r["fautes"]) + ["critère décidé non branché : %s" % i for i in r["non_branchees_du_verdict"]]
            + motifs_du_recu(racine, chemin_grille, chemin_recu))


def motifs_de_refus_de_la_mise_en_direct(racine, chemin_grille=None, source_loi=None, source_backlog=None,
                                         chemin_recu=None):
    """Rend les raisons de REFUSER une mise en direct ; une liste vide seulement si TOUTES les lignes sont branchées.

    ① RÔLE — La seconde porte d'A-1109 : « la MISE EN DIRECT attend en plus celles de l'étape 6 et du suivi en
      direct ».
    ② CONTEXTE D'APPEL — Le programme qui ferait passer une stratégie validée en direct (étape 6), avant de le faire
      (appel à poser à l'installation, étape I1). L'épreuve.
    ③ ENTRÉE — `racine` : le dépôt · `chemin_grille` : la grille (défaut : celle du contrat) · `source_loi` : la loi ·
      `source_backlog` : le BACKLOG — comme `controler` · `chemin_recu` : le reçu du prouveur, passé tel quel à
      `motifs_du_recu` (None : celui du contrat).
    ④ CONDITIONS D'ENTRÉE — Aucune : toute impossibilité devient un motif.
    ⑤ SORTIE — UNE valeur : une liste de phrases. Vide = la mise en direct peut se faire.
      [rend: 1]
    ⑥ TRAITEMENT — Appeler `controler` ; motifs = chaque faute, puis une phrase par ligne DÉCIDÉ_NON_BRANCHÉ, quelle
      que soit son étape, puis une par ligne BRANCHÉE que le reçu du prouveur dit REFUSÉE (lot M1FUS12, A-1230) ; une
      exception devient un motif.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « Rien ne passe en direct sans l'étape 6 branchée » (A-1109).
    ⑨ CE QUI CLOCHE — Comme `motifs_de_refus_du_verdict`.
    ⑩ EFFET — Celui de `controler`.
    ⑪ TERMINAISON — Rend la main, toujours.
      [sort: non]
    """
    try:
        r = controler(racine, chemin_grille, source_loi, source_backlog)
    except Exception as ex:  # fermé par défaut : toute panne refuse
        return ["grille non contrôlée (%s) : %s — aucune mise en direct" % (type(ex).__name__, ex)]
    return (list(r["fautes"]) + ["critère décidé non branché : %s" % i for i in r["non_branchees"]]
            + motifs_du_recu(racine, chemin_grille, chemin_recu, toutes_les_etapes=True))


def main():
    """Lance le contrôle depuis la ligne de commande et sort avec son code.

    ① RÔLE — Rendre le contrôle visible au relecteur, au maréchal et au circuit.
    ② CONTEXTE D'APPEL — La ligne de commande (② du programme).
    ③ ENTRÉE — sys.argv : `--racine`, `--grille`, `--loi`, `--backlog`, `--voir-les-lots` (③ du programme).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur : le code de sortie 0, 1, 2 ou 3 (⑤ du programme).
      [rend: rien]
    ⑥ TRAITEMENT — Lire les options ; appeler `controler` ; afficher les comptes, les fautes, les lignes non branchées
      (et celles qui retiennent le verdict), les lignes prêtes, PLUS_TARD et vues sur un lot, les empreintes ; sortir.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Quatre codes, pour que « pas encore branché » (1) ne se confonde ni avec une grille fausse (2) ni avec
      un contrôle qui n'a pas tourné (3).
    ⑨ CE QUI CLOCHE — Une option inconnue est une faute d'usage : code 3. Le code 0 dit « tout est branché » au sens de
      la mise en direct ; le verdict peut être permis avant (A-1109), ce que la ligne « PORTE DU VERDICT » affiche.
    ⑩ EFFET — Écrit à l'écran.
    ⑪ TERMINAISON — Sort du programme, toujours.
      [sort: oui]
    """
    args, opts = sys.argv[1:], {}
    while args:
        a = args.pop(0)
        if a in ("--racine", "--grille", "--loi", "--backlog") and args:
            opts[a[2:]] = args.pop(0)
        elif a == "--voir-les-lots":
            opts["lots"] = True
        else:
            print("CONTROLER_LA_GRILLE : option inconnue ou sans valeur « %s »" % a)
            sys.exit(3)
    racine = os.path.abspath(opts.get("racine") or os.path.dirname(ICI))
    try:
        r = controler(racine, opts.get("grille"), opts.get("loi"), opts.get("backlog"), bool(opts.get("lots")))
    except Exception as ex:
        print("CONTROLER_LA_GRILLE : LE CONTRÔLE N'A PAS PU TOURNER (%s) : %s" % (type(ex).__name__, ex))
        sys.exit(3)
    c = r["comptes"]
    print("CONTROLER_LA_GRILLE — %d ligne(s) · %d BRANCHÉE(S) · %d DÉCIDÉE(S) NON BRANCHÉE(S) · %d PLUS_TARD · "
          "%d critère(s) numéroté(s) par la loi · %d seuil(s) dans sa table"
          % (c["lignes"], c["branchees"], len(r["non_branchees"]), len(r["plus_tard"]), c["ids_de_la_loi"],
             c["seuils"]))
    for x in r["fautes"]:
        print("  FAUTE : " + x)
    if r["non_branchees"]:
        print("  NON BRANCHÉES : " + " ".join(r["non_branchees"]))
    print("  PORTE DU VERDICT (A-1109, étapes 1 à 5) : %s" % (
        "FERMÉE — %d ligne(s) non branchée(s)" % len(r["non_branchees_du_verdict"]) if r["non_branchees_du_verdict"]
        else ("FERMÉE PAR LES FAUTES" if r["fautes"] else "OUVERTE")))
    # lot M1FUS12 : la porte lit aussi le reçu du prouveur ; affiché ici, sans changer le code de sortie (le code dit
    # l'état de la grille ; la porte, elle, appelle `motifs_du_recu`). A-1230 : elle ne refuse que les REFUSÉES ; les
    # autres lignes non prouvées sont affichées pour Cowork.
    a_relire = []
    non_prouvees = motifs_du_recu(racine, opts.get("grille"), a_relire=a_relire)
    print("  REÇU DU PROUVEUR : %d ligne(s) BRANCHÉE(S) des étapes 1 à 5 refusée(s) par le reçu — la porte les refuse "
          "aussi" % len(non_prouvees))
    for x in non_prouvees:
        print("    " + x)
    print("  À RELIRE PAR COWORK (affiché, la porte ne les refuse pas — A-1230) : %d ligne(s)" % len(a_relire))
    for x in a_relire:
        print("    " + x)
    if r["pretes"]:
        print("  PRÊTES (fonction et épreuve existent, à relire puis passer BRANCHÉ) : " + " ".join(r["pretes"]))
    if r["plus_tard"]:
        print("  PLUS TARD (la loi le dit) : " + " ".join(r["plus_tard"]))
    for x in r["vus_sur_un_lot"]:
        print("  VU SUR UN LOT SEULEMENT (--voir-les-lots ; absent du dépôt) : " + x)
    print("  EMPREINTES DU TEXTE LU : loi=%s lignes=%s" % (r["empreintes"]["loi"], r["empreintes"]["lignes"]))
    if r["fautes"]:
        print("VERDICT DU CONTRÔLE : GRILLE FAUSSE — code 2")
        sys.exit(2)
    if r["non_branchees"]:
        print("VERDICT DU CONTRÔLE : %d CRITÈRE(S) DÉCIDÉ(S) NON BRANCHÉ(S) — AUCUN VERDICT NE PEUT SORTIR — code 1"
              % len(r["non_branchees"]) if r["non_branchees_du_verdict"] else
              "VERDICT DU CONTRÔLE : %d CRITÈRE(S) DE L'ÉTAPE 6 OU DU DIRECT NON BRANCHÉ(S) — VERDICT PERMIS, AUCUNE "
              "MISE EN DIRECT — code 1" % len(r["non_branchees"]))
        sys.exit(1)
    print("VERDICT DU CONTRÔLE : TOUT CRITÈRE DÉCIDÉ EST BRANCHÉ — code 0")
    sys.exit(0)


if __name__ == "__main__":
    main()
