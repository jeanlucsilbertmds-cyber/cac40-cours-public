#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_DECOUPER_LA_MOULINETTE_Ven_27-11-2026.py — Ven 27-11-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Éprouve programmes/DECOUPER_LA_MOULINETTE.py (lot W2f du plan R505, A-965) : le plan de découpage,
la relecture d'un chronométrage, le bout « machine » (tranche) et le bout « centre » (rassembler, reprise, refus), de
bout en bout par le VRAI enchaîneur et sa VRAIE garde, sur des copies FABRIQUÉES par la fonction `fabriquer` de
tests/EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py (importée, R-708 : fiche factice, cours fabriqués de 2024,
doublures de PREPARER, DECLINER, JOUER — 7 versions). Aucun cours réel n'est joué, aucune date d'avant 2024 regardée.
Puis des SABOTAGES de DECOUPER_LA_MOULINETTE.py : chacun doit faire tomber au moins un cas.

USAGE
    python3 -B tests/EPREUVES_DE_DECOUPER_LA_MOULINETTE_Ven_27-11-2026.py <source> [--sans-sabotages]

① RÔLE — Prouver : le plan couvre toutes les versions sous le budget ; la mesure se relit d'une sortie au format réel ;
  trois machines jouent trois tranches que le centre reçoit et que l'enchaîneur assemble ; une tranche manquante est
  dite « À REJOUER » puis reçue ; un bloc d'une autre chaîne (réglages, cours, découpage), corrompu, ou en conflit est
  refusé SANS RIEN ÉCRIRE ; une copie avec .git est refusée. Depuis le lot SERIESTR (02-12-2026) : les SÉRIES
  QUOTIDIENNES de chaque tranche voyagent dans son bloc et arrivent au centre à l'octet ; abîmées, à moitié déclarées,
  en conflit ou différentes de celles déjà reçues, elles sont refusées ; la reprise complète celles qui manquent
  (D3s, D12 à D18, `les_cas_des_series`). Depuis le lot M1 (03-12-2026, A-1194 ③) : une sortie à DEUX lignes « PARTIE
  DE RÉGLAGE » (la vraie sortie de la réunion 3) date le réglage par la SECONDE (D2r, sabotage S20). Depuis le
  19-12-2026 (A-1559, famille générique « MoulGen ») : le mode « tranche-generique » lit la chaîne et son N dans
  donnees/combinatoires/STRATEGIE_A_JOUER.json et rend le même bloc que « tranche » ; fichier absent, champ manquant,
  N au-delà de la table refusés (code 2) ; k au-delà du découpage du fichier : code 4, aucun bloc ; le centre lit
  (S, E) dans le même fichier (G1 à G3, `les_cas_de_la_porte_generique`, sabotages SG1 à SG8). Depuis le 31-12-2026 :
  « calculé ailleurs, reçu, JUGÉ » de bout en bout, avec et sans la partie de réglage dans les blocs (D19 à D26,
  `les_cas_du_juge`, sabotages SJ1 à SJ10, dont des sabotages de l'enchaîneur).
② CONTEXTE D'APPEL — À la main, ou par la certification (chaque tests/*.py avec la seule copie).
③ ENTRÉE — `<source>` : racine d'une copie du dépôt ; `--sans-sabotages` : les cas seulement.
④ CONDITIONS D'ENTRÉE — `<source>/programmes/DECOUPER_LA_MOULINETTE.py` et l'épreuve du lanceur existent.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 un cas tombe ou un sabotage ne mord pas · 2 l'épreuve n'a pas pu
  tourner (ancre absente, usage faux — R-734).
⑥ TRAITEMENT — ① dossier de travail sous /dev/shm (sinon /tmp) · ② cas D1 à D11 (dont D2r), puis D3s et D12 à D18,
  puis G1 à G3 · ③ chaque sabotage : dossier de
  programmes fait de liens, DECOUPER remplacé par son texte saboté, cas rejoués, au moins un doit tomber · ④ ménage.
⑦ UNITÉ — secondes (délais).
⑧ POURQUOI — R-731, R-732 (D2 porte des lignes réelles du chronométrage du 27-11-2026, machine du Chat ; D2r celles du
  passage GitHub 47004665087, ChronoEssai de la réunion 3, résultats chiffrés retirés ; D18 des lignes
  réelles d'un fichier de séries écrit par le vrai JOUER le 02-12-2026).
⑨ CE QUI CLOCHE — La doublure de JOUER ne lit pas les cours : la propriété « l'assemblage refuse une tranche jouée sur
  d'autres cours » de JOUER (L1) n'est pas rejouée ici ; c'est le témoin des cours, comparé par « rassembler », qui
  l'est (D7). Le transport par GitHub n'est pas éprouvé (le circuit n'existe pas).
⑩ EFFET — écrit sous le dossier de travail, effacé.
⑪ TERMINAISON — chaque lancement borné à 120 s. [sort: oui]
"""
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
PROG = "DECOUPER_LA_MOULINETTE.py"
EPREUVE_DU_LANCEUR = os.path.join("tests", "EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py")
N = 3
# LIGNES RÉELLES (R-732) du chronométrage de la fiche d'essai, machine du Chat, 27-11-2026 vers 20h50 (sans résultat).
CHRONO_REEL = """[+    1.7 s] ESSAI — NI RÉSULTAT NI SÉLECTION · CONTRAT DE STRATÉGIE : la fiche et les 1 versions le suivent
[+   15.8 s] ESSAI — NI RÉSULTAT NI SÉLECTION · COURS LUS : temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Ven_13-11-2026_10h59.csv
[+   47.7 s] ESSAI — NI RÉSULTAT NI SÉLECTION · CALIBRAGE PAR LE JUGE SEUL : OK
[+   52.5 s] ESSAI — NI RÉSULTAT NI SÉLECTION ·   ce programme : (chiffres retirés de l'épreuve)
[+   57.9 s] ESSAI — NI RÉSULTAT NI SÉLECTION ·   version identique ESSAI-C5-2000-2026-E01-0001 : même résultat
[+   63.1 s] ESSAI — NI RÉSULTAT NI SÉLECTION · PARTIE DE RÉGLAGE : signaux avant la frontière 2018-10-15
[+   69.3 s] CODE DE LA MOULINETTE : 0
CHRONO total=69.5 · fin
"""
# LA VRAIE SORTIE DE LA RÉUNION 3 (passage GitHub 47004665087, tranche ChronoEssai, pointe 7b5897445, lue le 03-12-2026 au
# dépôt : origin/epreuves-longues/47004665087/ChronoEssai, rapports/epreuves_longues/47004665087/ChronoEssai/SORTIE.txt),
# lignes de résultats chiffrés retirées comme pour CHRONO_REEL. Elle porte DEUX « PARTIE DE RÉGLAGE » (+10,1 s, +23,3 s) :
# la bonne est la seconde (A-1194 ③, lot M1).
CHRONO_REUNION3 = """[+    0.7 s] FICHE D'ESSAI ESSAI-C5-2000-2026 : recopie de C5E10-QA-V1 · période 2000-01-03 -> 2026-10-29 · ESSAI (A-853, A-861) : copie jetable, hors de tout compte et de toute sélection
[+    0.7 s] COMBINATOIRE donnees/combinatoires/COMBINATOIRE_ESSAI-C5-2000-2026_E01.csv : 1 version, tp 0.04 · sl 0.025 · horizon 20 · univers EN,BVI,FGR,RNO,URW,VIE
[+    0.9 s] ESSAI — NI RÉSULTAT NI SÉLECTION · ESSAI DÉCLARÉ (A-863) : ESSAI-C5-2000-2026, une version ; rien n'est inscrit ni compté, le fichier écrit porte la colonne statut_d_essai et le tri le refuse
[+    1.1 s] ESSAI — NI RÉSULTAT NI SÉLECTION · CONTRAT DE STRATÉGIE : la fiche et les 1 versions le suivent
[+   10.0 s] ESSAI — NI RÉSULTAT NI SÉLECTION · COURS LUS : temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Mer_02-12-2026_18h50.csv · 2000-01-03 -> 2026-11-11 · 6872 séance(s) lues, dont 6863 dans la période de la fiche 2000-01-03 -> 2026-10-29
[+   10.1 s] ESSAI — NI RÉSULTAT NI SÉLECTION · PARTIE DE RÉGLAGE : frontière 70/30 2018-10-15 · bande retirée de 21 séances (horizon chiffré le plus long 20) · cours lus jusqu'au 2018-09-13, rien après : ni la bande ni les 30 % ne sont lus (R-505 v2, étape 3 ; A-1078)
[+   10.1 s] ESSAI — NI RÉSULTAT NI SÉLECTION · RECUL DE LA FIN : 21 séance(s) · au plus 21 (calculé : délai chiffré le plus long 20 + 1 ; A-1100, Jean-Luc, 27-11-2026 à 19h29, « 1 » : le recul est calculé = le délai le plus long de la liste des versions + 1 (la séance d'achat))
[+   10.1 s] ESSAI — NI RÉSULTAT NI SÉLECTION · PÉRIODE ÉCRITE DANS LA FICHE : 2000-01-03 -> 2026-10-29 · FIN CALCULÉE : 2018-08-15 (fin des achats, dans les 70 %, ramenée par BVI et l'horizon 20 ; la fiche n'est pas modifiée)
[+   10.1 s] ESSAI — NI RÉSULTAT NI SÉLECTION · PÉRIODE JOUÉE : 2000-01-03 -> 2018-08-15 · cours : temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Mer_02-12-2026_18h50.csv · marge la plus courte : BVI, 21 séances après la fin · horizon max 20
[+   21.1 s] ESSAI — NI RÉSULTAT NI SÉLECTION · CALIBRAGE PAR LE JUGE SEUL : OK
[+   22.3 s] ESSAI — NI RÉSULTAT NI SÉLECTION ·   ce programme : (chiffres retirés de l'épreuve)
[+   23.3 s] ESSAI — NI RÉSULTAT NI SÉLECTION ·   version identique ESSAI-C5-2000-2026-E01-0001 : même résultat
[+   23.3 s] ESSAI — NI RÉSULTAT NI SÉLECTION · PARTIE DE RÉGLAGE : signaux avant la frontière 2018-10-15 moins la bande ; les colonnes de la période jouée et les colonnes « _70 » portent la MÊME partie de réglage, rien des 30 %
[+   24.8 s] ESSAI — NI RÉSULTAT NI SÉLECTION · AUCUN TÉMOIN DE RÉSULTATS (TEMOIN_RESULTATS_ESSAI-C5-2000-2026_E01.csv) : seuls les réglages de la fiche sont protégés par le calibrage.
[+   24.8 s] ESSAI — NI RÉSULTAT NI SÉLECTION · ÉCRIT : /home/runner/work/_temp/moulinette_essai_ey_6zrv_/RESULTATS.csv · 1 versions
[+   24.9 s] CODE DE LA MOULINETTE : 0
CHRONO total=24.9 · (le reste de la ligne retiré : il recopiait la lecture fausse)
"""
L = None   # le module de l'épreuve du lanceur (sa `fabriquer`), chargé par `main`


def lancer(prog_dir, *args):
    """Lance DECOUPER ; rend (code, sortie). Borné à 120 s.

    ① RÔLE — Lancer le programme éprouvé.
    ② CONTEXTE D'APPEL — Chaque cas.
    ③ ENTRÉE — `prog_dir` : le dossier des programmes éprouvés (la source, ou une copie sabotée) ; `args` : le mode
      et ses arguments.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le code de sortie, la sortie et les erreurs.
    [rend: 2]
    ⑥ TRAITEMENT — subprocess, 120 s.
    ⑦ UNITÉ — Secondes.
    ⑧ POURQUOI — Le programme est lancé comme sur une machine, jamais importé (son `main` est éprouvé).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ce qu'écrit le mode lancé.
    ⑪ TERMINAISON — Borné à 120 s.
    [sort: non]
    """
    p = subprocess.run([sys.executable, "-B", os.path.join(prog_dir, PROG)] + list(args), capture_output=True,
                       text=True, timeout=120)
    return p.returncode, p.stdout + p.stderr


def ench(prog_dir, racine, *args):
    """Lance l'enchaîneur voisin des programmes éprouvés ; rend (code, sortie). Borné à 120 s.

    ① RÔLE — Faire ⓪ ① au centre et l'assemblage par le VRAI enchaîneur.
    ② CONTEXTE D'APPEL — `centre`, `les_cas` (D3).
    ③ ENTRÉE — `prog_dir` : le dossier des programmes ; `racine` : la copie fabriquée ; `args` : l'étape et ses
      arguments.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le code, la sortie.
    [rend: 2]
    ⑥ TRAITEMENT — subprocess dans la racine, 120 s.
    ⑦ UNITÉ — Secondes.
    ⑧ POURQUOI — R-708 : l'assemblage est celui de l'enchaîneur, pas un double.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ce qu'écrit l'étape.
    ⑪ TERMINAISON — Borné.
    [sort: non]
    """
    p = subprocess.run([sys.executable, "-B", os.path.join(prog_dir, "ENCHAINER_LA_MOULINETTE.py"), racine, L.SID,
                        L.ESSAI] + list(args), capture_output=True, text=True, timeout=120, cwd=racine)
    return p.returncode, p.stdout + p.stderr


def machine(prog_dir, travail, nom, k, n=N, modifier=None, maitre=False):
    """Fabrique une copie « machine », y joue la tranche k/n par DECOUPER ; rend (code, chemin de la sortie).

    ① RÔLE — Le bout machine, sur une copie fabriquée.
    ② CONTEXTE D'APPEL — Les cas D3, D6, D7, D8.
    ③ ENTRÉE — `prog_dir` : les programmes ; `travail` : le dossier de travail ; `nom` : le nom de la copie ; `k`,
      `n` : la tranche ; `modifier` : fonction appliquée à la copie avant le jeu, ou None ; `maitre` : « --cours-du-
      maitre ».
    ④ CONDITIONS D'ENTRÉE — `L` chargé par `main`.
    ⑤ SORTIE — DEUX valeurs : le code de DECOUPER, le chemin du fichier où sa sortie est écrite.
    [rend: 2]
    ⑥ TRAITEMENT — `L.fabriquer`, `modifier`, DECOUPER tranche, sortie écrite.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La sortie joue le rôle de SORTIE.txt rapatrié d'une machine.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `travail`.
    ⑪ TERMINAISON — Borné (`lancer`).
    [sort: non]
    """
    copie = L.fabriquer(os.path.join(travail, nom))
    if modifier:
        modifier(copie)
    code, out = lancer(prog_dir, "tranche", copie, L.SID, L.ESSAI, str(k), str(n),
                       *(["--cours-du-maitre"] if maitre else []))
    chemin = os.path.join(travail, nom + ".txt")
    with open(chemin, "w", encoding="utf-8") as fh:
        fh.write(out)
    return code, chemin


def centre(prog_dir, travail, nom):
    """Fabrique la copie « centre » et y fait preparer puis decliner par l'enchaîneur ; rend son chemin.

    ① RÔLE — Le bout centre, prêt à recevoir.
    ② CONTEXTE D'APPEL — Les cas D3, D4, D10, `refuse`.
    ③ ENTRÉE — `prog_dir` : les programmes ; `travail` : le dossier de travail ; `nom` : le nom de la copie.
    ④ CONDITIONS D'ENTRÉE — `L` chargé par `main`.
    ⑤ SORTIE — UNE valeur : le chemin de la copie.
    [rend: 1]
    ⑥ TRAITEMENT — `L.fabriquer` puis `ench` deux fois.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le centre doit avoir ses propres ⓪ ① pour comparer les témoins des machines.
    ⑨ CE QUI CLOCHE — Une étape en échec lève RuntimeError : le cas plante, l'épreuve rougit.
    ⑩ EFFET — Écrit sous `travail`.
    ⑪ TERMINAISON — Borné (`ench`).
    [sort: non]
    """
    c = L.fabriquer(os.path.join(travail, nom))
    for etape in ("preparer", "decliner"):
        code, out = ench(prog_dir, c, etape)
        if code:
            raise RuntimeError("centre : %s a rendu %d : %s" % (etape, code, out[-300:]))
    return c


def journal(c):
    """Rend le texte du journal de la chaîne (vide s'il manque).

    ① RÔLE — Voir si quelque chose a été écrit.
    ② CONTEXTE D'APPEL — `les_cas`, `refuse`.
    ③ ENTRÉE — `c` : la copie.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte.
    [rend: 1]
    ⑥ TRAITEMENT — Lecture du fichier.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « rien n'est écrit » se mesure au journal.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    j = os.path.join(c, L.CH, "JOURNAL_DE_LA_CHAINE.csv")
    return open(j, encoding="utf-8").read() if os.path.exists(j) else ""


def changer_un_bloc(src, dst, transforme):
    """Recopie une sortie en appliquant `transforme` au JSON de son premier bloc.

    ① RÔLE — Fabriquer un bloc faux à partir d'un vrai.
    ② CONTEXTE D'APPEL — D5, D9.
    ③ ENTRÉE — `src` : la sortie d'origine ; `dst` : le fichier écrit ; `transforme` : fonction qui modifie le
      dictionnaire.
    ④ CONDITIONS D'ENTRÉE — `src` porte un bloc.
    ⑤ SORTIE — Rien.
    [rend: rien]
    ⑥ TRAITEMENT — Lecture, JSON, transformation, réécriture.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un faux réaliste part d'un vrai bloc.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit `dst`.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    lignes = open(src, encoding="utf-8").read().split("\n")
    i = next(i for i, l in enumerate(lignes) if l.startswith("=== BLOC DE TRANCHE"))
    b = json.loads(lignes[i + 1])
    transforme(b)
    lignes[i + 1] = json.dumps(b, ensure_ascii=True, sort_keys=True)
    open(dst, "w", encoding="utf-8").write("\n".join(lignes))


def bloc_de(texte):
    """Rend le dictionnaire du premier bloc de tranche d'une sortie, ou None.

    ① RÔLE — Lire le bloc qu'une machine a écrit, pour le comparer.
    ② CONTEXTE D'APPEL — `les_cas_de_la_porte_generique` (G1, G2).
    ③ ENTRÉE — `texte` : la sortie d'un lancement de DECOUPER.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le JSON de la ligne qui suit « === BLOC DE TRANCHE », ou None s'il n'y en a pas.
    [rend: 1]
    ⑥ TRAITEMENT — Première ligne qui commence par « === BLOC DE TRANCHE », JSON de la suivante.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « Pas de bloc » et « le même bloc que le mode tranche » se mesurent sur la sortie, comme le centre.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    lignes = texte.split("\n")
    for i, l in enumerate(lignes[:-1]):
        if l.startswith("=== BLOC DE TRANCHE"):
            return json.loads(lignes[i + 1])
    return None


def les_cas_de_la_porte_generique(D, prog_dir, travail, sorties):
    """Rend la liste (nom, tenu, détail) des cas G1 à G3 de la famille générique « MoulGen » (A-1559, 19-12-2026).

    ① RÔLE — Éprouver le mode « tranche-generique » de DECOUPER, `lire_la_strategie_a_jouer` et la forme générique
      de `chaine_de_la_commande` : la stratégie, l'essai, le N du découpage et « cours_du_maitre » viennent du fichier
      donnees/combinatoires/STRATEGIE_A_JOUER.json de la copie ; le N de la table n'est qu'une capacité.
    ② CONTEXTE D'APPEL — `les_cas`, après D3 (dont il compare le bloc de la machine 1).
    ③ ENTRÉE — `D` : le module DECOUPER éprouvé (chargé de `prog_dir`) ; `prog_dir` : les programmes éprouvés ;
      `travail` : le dossier de travail ; `sorties` : les sorties des trois machines de D3 (mode « tranche »).
    ④ CONDITIONS D'ENTRÉE — `L` chargé par `main` ; D3 a tourné.
    ⑤ SORTIE — UNE liste de triplets.
    [rend: 1]
    ⑥ TRAITEMENT — G1 : le fichier dit la chaîne de D3 en N = 3 ; « tranche-generique <copie> 1 64 » rend 0 et le
      MÊME bloc que la machine 1 de D3 (même k, même n = 3 et non 64, même empreinte) · G1a fichier absent, G1b champ
      manquant, G1c N du fichier (65) > N de la table (64) : code 2, message dit, aucune chaîne commencée · G1d
      types (booléen pour « tranches », « ../ » dans la stratégie, champ hors contrat) refusés par la fonction · G2 :
      k = 3 ≥ N du fichier (3) → code D.CODE_HORS_DU_DECOUPAGE, aucun bloc, aucune chaîne · G3 :
      `chaine_de_la_commande` générique rend (S, E) du fichier, pour DEUX fichiers différents ; sans racine, ValueError.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731 ; chaque cas a son sabotage dans SABOTAGES (SG1 à SG8) ; G1 compare au mode « tranche » parce
      que le générique doit en être le même chemin (R-708), pas une recopie.
    ⑨ CE QUI CLOCHE — G1 suppose ⓪ ① et la doublure de JOUER déterministes sur deux copies fabriquées (ils le sont
      dans D3 ; sinon G1 rougit, visiblement). La borne de 64 est passée en argument, comme le fait le circuit ; la
      table elle-même (tests/LANCEMENT_DES_EPREUVES.json) n'est pas relue ici.
    ⑩ EFFET — Écrit sous `travail`.
    ⑪ TERMINAISON — Borné (chaque lancement, 120 s).
    [sort: non]
    """
    cas = []
    bon = {"strategie": L.SID, "essai": L.ESSAI, "tranches": N, "cours_du_maitre": False}

    def copie_avec(nom, contenu):
        """Fabrique une copie et y pose STRATEGIE_A_JOUER.json ; rend son chemin.

        ① RÔLE — Une machine générique fabriquée. ② CONTEXTE D'APPEL — Les cas G. ③ ENTRÉE — `nom` : la copie ;
        `contenu` : un dictionnaire écrit en JSON, ou None (aucun fichier). ④ CONDITIONS D'ENTRÉE — `L` chargé.
        ⑤ SORTIE — UNE valeur : le chemin. [rend: 1] ⑥ TRAITEMENT — `L.fabriquer`, puis le fichier au chemin du
        contrat (D.C.STRATEGIE_A_JOUER, R-708). ⑦ UNITÉ — — ⑧ POURQUOI — Le fichier vit là où la branche jouée le pose.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit sous `travail`. ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        c = L.fabriquer(os.path.join(travail, nom))
        if contenu is not None:
            f = os.path.join(c, D.C.STRATEGIE_A_JOUER)
            os.makedirs(os.path.dirname(f), exist_ok=True)
            with open(f, "w", encoding="utf-8") as fh:
                json.dump(contenu, fh)
        return c

    def chaines(c):
        """Rend les dossiers CHAINE_* de la copie. ① RÔLE — Dire si une chaîne a été commencée. ② CONTEXTE D'APPEL —
        Les cas G. ③ ENTRÉE — `c` : la copie. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE liste triée. [rend: 1]
        ⑥ TRAITEMENT — listdir. ⑦ UNITÉ — — ⑧ POURQUOI — « rien n'est joué » se mesure à l'absence de chaîne.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        return sorted(f for f in os.listdir(c) if f.startswith("CHAINE_"))

    # G1 — le bon cas : le même bloc que la machine 1 de D3, joué en N = 3 (le fichier), pas en 64 (la table)
    c = copie_avec("g1", bon)
    code, out = lancer(prog_dir, "tranche-generique", c, "1", "64")
    b, ref = bloc_de(out), bloc_de(open(sorties[1], encoding="utf-8").read())
    ok = (code == 0 and b is not None and ref is not None and (b["k"], b["n"]) == (1, N)
          and (b["strategie"], b["essai"], b["sha256"], b["temoins"]) == (ref["strategie"], ref["essai"], ref["sha256"],
                                                                            ref["temoins"]))
    cas.append(("G1 tranche-generique = le bloc du mode tranche (k 1, n du fichier 3)", ok,
                "code %d · bloc %s" % (code, "absent" if b is None else "k %s n %s" % (b["k"], b["n"]))))
    # G1a — fichier absent
    c = copie_avec("g1a", None)
    code, out = lancer(prog_dir, "tranche-generique", c, "1", "64")
    cas.append(("G1a fichier absent : code 2, rien de joué", code == 2 and "absent" in out and not chaines(c),
                "code %d · chaînes %s" % (code, chaines(c))))
    # G1b — champ manquant
    c = copie_avec("g1b", {k: v for k, v in bon.items() if k != "essai"})
    code, out = lancer(prog_dir, "tranche-generique", c, "1", "64")
    cas.append(("G1b champ manquant : code 2, rien de joué", code == 2 and "manquant" in out and not chaines(c),
                "code %d · chaînes %s" % (code, chaines(c))))
    # G1c — le fichier demande plus de tranches que la table n'en porte
    c = copie_avec("g1c", dict(bon, tranches=65))
    code, out = lancer(prog_dir, "tranche-generique", c, "1", "64")
    cas.append(("G1c N du fichier 65 > N de la table 64 : code 2, rien de joué",
                code == 2 and "la table n'en porte que 64" in out and not chaines(c),
                "code %d · chaînes %s" % (code, chaines(c))))
    # G1d — les types et les champs, par la fonction (un booléen n'est pas un entier ; « ../ » sortirait de la chaîne)
    refus = []
    for nom, contenu in (("tranches booléen", dict(bon, tranches=True)), ("stratégie ../x", dict(bon, strategie="../x")),
                         ("champ hors contrat", dict(bon, cours_du_maître=False)), ("tranches 0", dict(bon, tranches=0)),
                         ("essai vide", dict(bon, essai=" ")), ("cours_du_maitre 0", dict(bon, cours_du_maitre=0))):
        c = copie_avec("g1d_" + str(len(refus)), contenu)
        try:
            D.lire_la_strategie_a_jouer(c)
            refus.append("%s ACCEPTÉ" % nom)
        except ValueError:
            refus.append("%s refusé" % nom)
    cas.append(("G1d types et champs du contrat exigés", not any("ACCEPTÉ" in r for r in refus), " · ".join(refus)))
    # G2 — k au-delà du découpage du fichier : code distinct, aucun bloc, aucune chaîne
    c = copie_avec("g2", bon)
    code, out = lancer(prog_dir, "tranche-generique", c, str(N), "64")
    cas.append(("G2 k 3 ≥ N du fichier 3 : code %d, aucun bloc" % D.CODE_HORS_DU_DECOUPAGE,
                code == D.CODE_HORS_DU_DECOUPAGE and code not in (0, 1, 2, 3) and bloc_de(out) is None
                and "=== FIN DU BLOC" not in out and not chaines(c),
                "code %d · bloc %s · chaînes %s" % (code, "présent" if bloc_de(out) else "absent", chaines(c))))
    # G3 — le centre lit (S, E) dans le fichier de SA copie, par la même fonction
    forme = ["tranche-generique", "{copie}", "{k}", "{n}"]
    c1 = copie_avec("g3a", bon)
    c2 = copie_avec("g3b", dict(bon, strategie="AUTRE-FICHE-G3", essai="E09"))
    try:
        r1, r2 = D.chaine_de_la_commande(forme, racine=c1), D.chaine_de_la_commande(forme, racine=c2)
    except ValueError as e:
        r1 = r2 = ("ValueError", str(e))
    try:
        D.chaine_de_la_commande(forme)
        sans = "accepté"
    except ValueError:
        sans = "ValueError"
    cas.append(("G3 chaine_de_la_commande générique = (S, E) du fichier ; sans racine refusée",
                r1 == (L.SID, L.ESSAI) and r2 == ("AUTRE-FICHE-G3", "E09") and sans == "ValueError"
                and D.chaine_de_la_commande(["tranche", "{copie}", "S", "E", "{k}", "{n}"]) == ("S", "E"),
                "%r · %r · sans racine : %s" % (r1, r2, sans)))
    return cas


def les_cas(prog_dir, travail, juge=True):
    """Rend la liste (nom, tenu, détail) des cas.

    ① RÔLE — Les propriétés de DECOUPER_LA_MOULINETTE.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `prog_dir` : le dossier des programmes éprouvés ; `travail` : un dossier de travail qui n'existe pas
      encore ; `juge` : jouer aussi D19 à D26 (faux pour les sabotages qui ne les visent pas : 8 s de moins chacun).
    ④ CONDITIONS D'ENTRÉE — `L` chargé par `main`.
    ⑤ SORTIE — UNE liste de triplets.
    [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête ⑥ et les cas D1 à D11.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731.
    ⑨ CE QUI CLOCHE — D2 porte des chiffres réels dans une sortie réduite (les lignes de résultats en sont
      retirées).
    ⑩ EFFET — Écrit sous `travail`.
    ⑪ TERMINAISON — Borné (chaque lancement).
    [sort: non]
    """
    os.makedirs(travail)
    cas = []
    spec = importlib.util.spec_from_file_location("decouper_eprouve", os.path.join(prog_dir, PROG))
    D = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(D)
    # D1 — le plan couvre, sous le budget, et compte les vagues
    p = D.planifier(21000, 63.1, 6.2, 580, 8, 70)
    t = p["versions_par_tranche"]
    ok = (p["tranches"] * t >= 21000 and (p["tranches"] - 1) * t < 21000 and 63.1 + t * 6.2 <= 580
          and p["vagues"] * 8 >= p["tranches"] > (p["vagues"] - 1) * 8)
    cas.append(("D1 plan couvrant sous le budget", ok, str(p)))
    p = D.planifier(21000, 33.2, 2.6, 19200, 8, 67)   # la mesure de GitHub du 27-11-2026 (passage 46061063608)
    cas.append(("D1c une tranche au moins par place", p["tranches"] == 8 and p["vagues"] == 1, str(p)))
    try:
        D.planifier(10, 63.1, 6.2, 60, 8, 70)
        cas.append(("D1b budget sous le fixe refusé", False, "accepté"))
    except ValueError:
        cas.append(("D1b budget sous le fixe refusé", True, "ValueError"))
    # D2 — la mesure relue d'une sortie au format réel
    f = os.path.join(travail, "chrono.txt")
    open(f, "w", encoding="utf-8").write(CHRONO_REEL)
    fixe, pv, d = D.couts(D.lire_un_chronometrage(f))
    ok = (fixe, pv, d["lecture"], d["calibrage"], d["un_jeu"], d["total"]) == (63.1, 6.2, 14.1, 31.9, 4.8, 69.5)
    cas.append(("D2 mesure relue (lignes réelles)", ok, str(d)))
    # D2r — la VRAIE sortie de la réunion 3, à deux lignes « PARTIE DE RÉGLAGE » : la seconde date le réglage
    f3 = os.path.join(travail, "chrono_reunion3.txt")
    open(f3, "w", encoding="utf-8").write(CHRONO_REUNION3)
    fixe3, pv3, d3 = D.couts(D.lire_un_chronometrage(f3))
    ok = (fixe3, pv3, d3["lecture"], d3["calibrage"], d3["un_jeu"], d3["total"]) == (23.3, 1.6, 8.9, 11.1, 1.2, 24.9)
    cas.append(("D2r réunion 3 : la seconde PARTIE DE RÉGLAGE (passage 47004665087)", ok, str(d3)))
    try:
        D.couts({k: v for k, v in D.lire_un_chronometrage(f).items() if k != "calibrage"})
        cas.append(("D2b marque absente refusée", False, "accepté"))
    except ValueError:
        cas.append(("D2b marque absente refusée", True, "ValueError"))
    # D3 — bout en bout : trois machines, le centre reçoit, l'enchaîneur assemble
    sorties = []
    for k in range(N):
        code, s = machine(prog_dir, travail, "m%d" % k, k)
        sorties.append(s)
        cas.append(("D3 machine %d" % k, code == 0 and "=== FIN DU BLOC" in open(s).read(), "code %d" % code))
    c = centre(prog_dir, travail, "centre")
    code, out = lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), *sorties)
    ca, oa = ench(prog_dir, c, "assembler")
    res = os.path.join(c, L.CH, "e2", "RESULTATS_%s_%s.csv" % (L.SID, L.ESSAI))
    lignes = open(res).read().strip().split("\n") if os.path.exists(res) else []
    cas.append(("D3 rassemblé puis assemblé", code == 0 and ca == 0 and len(lignes) == 8,
                "rassembler %d, assembler %d, %d lignes" % (code, ca, len(lignes))))
    # D4 — reprise : une tranche manque, dite, puis reçue ; tout renvoyer est sans effet
    c = centre(prog_dir, travail, "reprise")
    c1, o1 = lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), sorties[0], sorties[2])
    c2, o2 = lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), *sorties)
    cas.append(("D4 reprise", c1 == 3 and "À REJOUER : 1 " in o1 and c2 == 0 and journal(c).count("2-tranche-") == 3,
                "codes %d puis %d" % (c1, c2)))

    def refuse(nom, *fichiers):
        """Fait recevoir des fichiers par un centre neuf ; rend (tenu, détail) : refus, et rien d'écrit.

        ① RÔLE — Une forme commune aux cas de refus.
        ② CONTEXTE D'APPEL — D5 à D9.
        ③ ENTRÉE — `nom` : le nom du centre ; `fichiers` : les sorties à recevoir.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — DEUX valeurs : tenu, détail.
        [rend: 2]
        ⑥ TRAITEMENT — `centre`, journal avant, DECOUPER rassembler, journal après, absence de e2/.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Un refus qui écrit quand même est un faux refus (S6).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit sous `travail`.
        ⑪ TERMINAISON — Borné.
        [sort: non]
        """
        cc = centre(prog_dir, travail, nom)
        avant = journal(cc)
        code, out = lancer(prog_dir, "rassembler", cc, L.SID, L.ESSAI, str(N), *fichiers)
        ok = code == 1 and journal(cc) == avant and not os.path.exists(os.path.join(cc, L.CH, "e2"))
        return ok, "code %d · %s" % (code, out.strip().split("\n")[-1][:120])

    # D5 — bloc corrompu (texte changé, empreinte non recalculée)
    f5 = os.path.join(travail, "corrompu.txt")
    changer_un_bloc(sorties[1], f5, lambda b: b.update(tranche=b["tranche"] + "x"))
    cas.append(("D5 bloc corrompu refusé",) + refuse("c5", sorties[0], f5))

    # D6 — réglages validés différents sur la machine
    def autres_reglages(copie):
        """Change les réglages validés d'une copie (un mot de la colonne raison).

        ① RÔLE — Faire une machine d'une AUTRE chaîne.
        ② CONTEXTE D'APPEL — D6, par `machine`.
        ③ ENTRÉE — `copie` : la copie fabriquée.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien.
        [rend: rien]
        ⑥ TRAITEMENT — Remplace « factice » par « factice bis » dans le fichier des réglages.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Change l'empreinte du témoin « 0-variables-validees », rien d'autre.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit le fichier.
        ⑪ TERMINAISON — Rend la main.
        [sort: non]
        """
        v = os.path.join(copie, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (L.SID, L.ESSAI))
        texte = open(v, encoding="utf-8").read()
        open(v, "w", encoding="utf-8").write(texte.replace("factice", "factice bis"))
    _, f6 = machine(prog_dir, travail, "m6", 1, modifier=autres_reglages)
    cas.append(("D6 autres réglages refusés",) + refuse("c6", sorties[0], f6))
    # D7 — autres cours (la machine a joué le maître)
    _, f7 = machine(prog_dir, travail, "m7", 1, maitre=True)
    cas.append(("D7 autres cours refusés",) + refuse("c7", sorties[0], f7))
    # D8 — autre découpage
    _, f8 = machine(prog_dir, travail, "m8", 1, n=4)
    cas.append(("D8 autre découpage refusé",) + refuse("c8", sorties[0], f8))
    # D9 — deux blocs différents pour une même tranche (empreintes recalculées : chacun est sain en lui-même)

    def autre_texte(b):
        """Change le texte d'une tranche et recalcule ses empreintes : un bloc sain en lui-même, mais autre.

        ① RÔLE — Le conflit de D9 et D10.
        ② CONTEXTE D'APPEL — `changer_un_bloc`.
        ③ ENTRÉE — `b` : le dictionnaire du bloc.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien.
        [rend: rien]
        ⑥ TRAITEMENT — Un saut de ligne ajouté ; sha256 et témoin de tranche recalculés.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Sinon `lire_les_blocs` le refuserait déjà (D5) et le conflit ne serait pas éprouvé.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Modifie `b`.
        ⑪ TERMINAISON — Rend la main.
        [sort: non]
        """
        b["tranche"] += "\n"
        b["sha256"] = D.empreinte(b["tranche"])
        b["temoins"]["2-tranche-%d" % b["k"]] = b["sha256"]
    f9 = os.path.join(travail, "conflit.txt")
    changer_un_bloc(sorties[1], f9, autre_texte)
    cas.append(("D9 conflit sur une tranche refusé",) + refuse("c9", sorties[1], f9))
    # D10 — tranche déjà reçue, renvoyée autrement
    c = centre(prog_dir, travail, "c10")
    lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), sorties[1])
    av = journal(c)
    code, out = lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), f9)
    cas.append(("D10 déjà reçue autrement refusée", code == 1 and journal(c) == av, "code %d" % code))
    # D11 — une copie avec .git est refusée par le bout machine
    g = L.fabriquer(os.path.join(travail, "git"))
    os.makedirs(os.path.join(g, ".git"))
    code, out = lancer(prog_dir, "tranche", g, L.SID, L.ESSAI, "0", str(N))
    cas.append(("D11 .git refusé avant tout lancement", code == 2 and "ARRÊT (DECOUPER)" in out, "code %d" % code))
    cas.extend(les_cas_des_series(D, prog_dir, travail, sorties, refuse))
    cas += les_cas_du_juge(prog_dir, travail, sorties, refuse) if juge else []   # D19 à D26 (31-12-2026)
    cas += les_cas_de_la_porte_generique(D, prog_dir, travail, sorties)   # G1 à G3 (A-1559, 19-12-2026)
    return cas


# LIGNES RÉELLES (R-732) d'un fichier de séries quotidiennes écrit par le VRAI JOUER_LES_VERSIONS (tranche 0/2 de la
# fiche FICTIVE FICT-SERIESTR, signal au hasard, cours du fichier maître 2024 et après, copie jetable, 02-12-2026 vers
# 16h11, lot SERIESTR) : l'en-tête du contrat, une séance à 0 et trois gains au flottant exact (repr).
SERIES_REELLES = (b"id_version,date,gain_eur\n"
                  b"FICT-SERIESTR-E01-0001,2024-01-02,0.0\n"
                  b"FICT-SERIESTR-E01-0001,2024-01-08,1447.4512271869025\n"
                  b"FICT-SERIESTR-E01-0001,2024-01-09,-5304.2779979047045\n"
                  b"FICT-SERIESTR-E01-0001,2024-01-10,1048.9466707374959\n")


def les_cas_des_series(D, prog_dir, travail, sorties, refuse):
    """Rend la liste (nom, tenu, détail) des cas des SÉRIES QUOTIDIENNES transportées avec les tranches (lot SERIESTR).

    ① RÔLE — Prouver que le bloc de tranche emporte les séries, que le centre les écrit à côté de chaque tranche à
      l'octet près et que l'assemblage passe ; qu'une machine sans séries ne rend aucun bloc ; que des séries
      abîmées, à moitié déclarées, en conflit, ou différentes de celles déjà au centre sont REFUSÉES sans rien écrire ;
      que la reprise complète des séries manquantes ; que l'emballage rend les octets exacts d'un vrai fichier.
    ② CONTEXTE D'APPEL — `les_cas`, en fin (après D11), avec ses objets.
    ③ ENTRÉE — `D` : le module DECOUPER éprouvé ; `prog_dir` : ses programmes ; `travail` : le dossier de travail de
      `les_cas` ; `sorties` : les trois sorties des machines de D3 ; `refuse` : la fonction de refus de `les_cas`.
    ④ CONDITIONS D'ENTRÉE — D3 a tourné (les machines m0, m1, m2 existent sous `travail`).
    ⑤ SORTIE — UNE liste de triplets.
    [rend: 1]
    ⑥ TRAITEMENT — D3s (octets des séries au centre = ceux des machines ; séries assemblées pour les 7 versions) ·
      D12 (machine sans séries : code 2, aucun bloc) · D13 (séries changées sous la même empreinte) · D13b (séries
      tronquées) · D14 (empreinte des séries sans les séries) · D15 (deux blocs d'une même tranche, séries
      différentes) · D16 (reçue sans séries : annoncée, assemblage refusé, puis la reprise complète et l'assemblage
      passe) · D17 (séries déjà au centre, autres octets : refus) · D18 (lignes RÉELLES : emballées puis déballées à
      l'identique, emballage stable).
    ⑦ UNITÉ — octets.
    ⑧ POURQUOI — Panne trouvée par l'agent M1PREP le 02-12-2026 à 16h03 : le bloc ne portait pas les séries, et rien
      dans ces épreuves ne le voyait (la doublure de JOUER n'en écrivait pas).
    ⑨ CE QUI CLOCHE — La doublure de JOUER écrit une séance par version : le calendrier commun des vraies séries est
      contrôlé par le VRAI assemblage, joué sur les vraies données hors de cette épreuve (passe ③ du lot).
    ⑩ EFFET — Écrit sous `travail`.
    ⑪ TERMINAISON — Borné (chaque lancement).
    [sort: non]
    """
    cas = []
    nom_s = "tranche_%d_SERIES_QUOTIDIENNES.csv"

    def octets(chemin):
        """Rend les octets d'un fichier, ou None s'il n'existe pas.

        ① RÔLE — Comparer des fichiers de séries à l'octet. ② CONTEXTE D'APPEL — Les cas des séries.
        ③ ENTRÉE — `chemin`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : bytes ou None.
        [rend: 1]
        ⑥ TRAITEMENT — Lecture binaire. ⑦ UNITÉ — octets. ⑧ POURQUOI — « identique » se mesure à l'octet.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main.
        [sort: non]
        """
        return open(chemin, "rb").read() if os.path.exists(chemin) else None

    def sans_series(b):
        """Retire les deux champs des séries d'un bloc (un bloc d'avant le lot SERIESTR).

        ① RÔLE — Fabriquer un bloc sans séries. ② CONTEXTE D'APPEL — D16, par `changer_un_bloc`.
        ③ ENTRÉE — `b` : le dictionnaire du bloc. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien.
        [rend: rien]
        ⑥ TRAITEMENT — `pop` des deux champs. ⑦ UNITÉ — — ⑧ POURQUOI — Le cas d'un centre qui a reçu une tranche
          sans ses séries (avant ce lot). ⑨ CE QUI CLOCHE — — ⑩ EFFET — Modifie `b`. ⑪ TERMINAISON — Rend la main.
        [sort: non]
        """
        b.pop("series_gz_b64", None)
        b.pop("series_sha256", None)

    def autres_series(b):
        """Change les séries d'un bloc (une ligne ajoutée) et recalcule leur empreinte : bloc sain, mais autre.

        ① RÔLE — Le conflit de D15 et D17. ② CONTEXTE D'APPEL — `changer_un_bloc`.
        ③ ENTRÉE — `b` : le dictionnaire du bloc. ④ CONDITIONS D'ENTRÉE — le bloc porte des séries.
        ⑤ SORTIE — Rien.
        [rend: rien]
        ⑥ TRAITEMENT — Déballées, une ligne réelle ajoutée, remballées, empreinte recalculée. ⑦ UNITÉ — octets.
        ⑧ POURQUOI — Sinon `lire_les_blocs` refuserait déjà (D13) et le conflit ne serait pas éprouvé.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Modifie `b`. ⑪ TERMINAISON — Rend la main.
        [sort: non]
        """
        neuves = ((D.deballer_les_series(b["series_gz_b64"]) if "series_gz_b64" in b else b"")
                  + SERIES_REELLES.split(b"\n")[2] + b"\n")
        b["series_gz_b64"] = D.emballer_les_series(neuves)
        b["series_sha256"] = hashlib.sha256(neuves).hexdigest()

    # D3s — les séries arrivent au centre aux octets des machines, et l'assemblage les réunit
    c = centre(prog_dir, travail, "s3")
    code, out = lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), *sorties)
    pareilles = [octets(os.path.join(c, L.CH, "e2", nom_s % k)) is not None and
                 octets(os.path.join(c, L.CH, "e2", nom_s % k)) == octets(os.path.join(travail, "m%d" % k, L.CH, "e2",
                                                                                       nom_s % k)) for k in range(N)]
    ca, oa = ench(prog_dir, c, "assembler")
    f_as = os.path.join(c, L.CH, "e2", "RESULTATS_%s_%s_SERIES_QUOTIDIENNES.csv" % (L.SID, L.ESSAI))
    n_as = len((octets(f_as) or b"").strip().split(b"\n")) - 1
    cas.append(("D3s séries reçues à l'octet, puis assemblées", code == 0 and all(pareilles) and ca == 0 and n_as == 7,
                "rassembler %d, pareilles %s, assembler %d, %d lignes de séries · %s" % (code, pareilles, ca, n_as,
                                                                                         oa.strip()[-120:])))
    # D12 — la machine qui n'a pas ses séries ne rend aucun bloc
    cs, fs = machine(prog_dir, travail, "m12", 1,
                     modifier=lambda copie: open(os.path.join(copie, "SANS_SERIES_JOUER_1"), "w").close())
    t12 = open(fs, encoding="utf-8").read()
    cas.append(("D12 machine sans séries : code 2, aucun bloc",
                cs == 2 and D.DEBUT_DU_BLOC not in t12 and "séries quotidiennes" in t12, "code %d" % cs))
    # D13 — séries changées, empreinte d'origine gardée
    f13 = os.path.join(travail, "series_changees.txt")
    changer_un_bloc(sorties[1], f13, lambda b: b.update(series_gz_b64=D.emballer_les_series(SERIES_REELLES)))
    ok, det = refuse("c13", sorties[0], f13)
    cas.append(("D13 séries qui ne portent pas leur empreinte refusées", ok and "empreinte" in det, det))
    # D13b — séries tronquées en route
    f13b = os.path.join(travail, "series_tronquees.txt")
    changer_un_bloc(sorties[1], f13b, lambda b: b.update(series_gz_b64=b.get("series_gz_b64", "")[:-8]))
    ok, det = refuse("c13b", sorties[0], f13b)
    cas.append(("D13b séries tronquées refusées", ok and "illisibles" in det, det))
    # D14 — l'empreinte des séries sans les séries
    f14 = os.path.join(travail, "series_a_moitie.txt")
    changer_un_bloc(sorties[1], f14, lambda b: b.pop("series_gz_b64", None))
    ok, det = refuse("c14", sorties[0], f14)
    cas.append(("D14 séries à moitié déclarées refusées", ok and "mal formées" in det, det))
    # D15 — deux blocs d'une même tranche, mêmes résultats, séries différentes
    f15 = os.path.join(travail, "series_en_conflit.txt")
    changer_un_bloc(sorties[1], f15, autres_series)
    ok, det = refuse("c15", sorties[1], f15)
    cas.append(("D15 deux blocs aux séries différentes refusés", ok and "deux blocs différents" in det, det))
    # D16 — reçue sans séries : annoncée, l'assemblage refuse ; la reprise complète, l'assemblage passe
    c = centre(prog_dir, travail, "c16")
    f16 = os.path.join(travail, "sans_series.txt")
    changer_un_bloc(sorties[1], f16, sans_series)
    c1, o1 = lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), sorties[0], f16, sorties[2])
    a1, _ = ench(prog_dir, c, "assembler")
    c2, o2 = lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), *sorties)
    a2, _ = ench(prog_dir, c, "assembler")
    ok = (c1 == 0 and "SANS SÉRIES QUOTIDIENNES : tranche(s) 1" in o1 and a1 == 1 and c2 == 0 and
          "SÉRIES COMPLÉTÉES : tranche 1/3" in o2 and a2 == 0 and journal(c).count("2-tranche-1") == 1)
    cas.append(("D16 reprise : séries complétées, puis assemblées", ok,
                "rassembler %d puis %d, assembler %d puis %d" % (c1, c2, a1, a2)))
    # D17 — séries déjà au centre, renvoyées autrement : refus, rien n'est écrasé
    c = centre(prog_dir, travail, "c17")
    lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), sorties[1])
    f_loc = os.path.join(c, L.CH, "e2", nom_s % 1)
    avant = (octets(f_loc), journal(c))
    code, out = lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), f15)
    cas.append(("D17 séries déjà reçues autrement refusées", code == 1 and avant[0] is not None and
                (octets(f_loc), journal(c)) == avant and "d'autres octets" in out, "code %d" % code))
    # D18 — lignes RÉELLES (R-732) : emballées puis déballées à l'identique ; l'emballage ne dépend pas de l'heure
    e1 = D.emballer_les_series(SERIES_REELLES)
    cas.append(("D18 lignes réelles : aller-retour à l'octet, emballage stable",
                D.deballer_les_series(e1) == SERIES_REELLES and D.emballer_les_series(SERIES_REELLES) == e1,
                "%d octets → %d caractères" % (len(SERIES_REELLES), len(e1))))
    return cas


def les_cas_du_juge(prog_dir, travail, sorties, refuse):
    """Rend la liste (nom, tenu, détail) des cas « calculé ailleurs, reçu, jugé » (31-12-2026).

    ① RÔLE — Prouver que l'étape ④ juge une stratégie dont les tranches viennent d'autres machines, sur la partie de réglage
      exacte du jeu, et qu'elle refuse quand cette partie manque ou se contredit.
    ② CONTEXTE D'APPEL — `les_cas`, après les séries.
    ③ ENTRÉE — `prog_dir` ; `travail` ; `sorties` : les trois sorties de D3 ; `refuse` : la fonction de refus de `les_cas`.
    ④ CONDITIONS D'ENTRÉE — D3 a tourné.
    ⑤ SORTIE — UNE liste de triplets.
    [rend: 1]
    ⑥ TRAITEMENT — D19 blocs d'aujourd'hui : jugé, le juge reçoit les bornes du bloc, JOUER n'est pas relancé · D20 blocs d'avant
      (sans le champ) : JOUER redit les bornes, une fois pour deux versions · D21 deux tranches, deux parties : refus à l'accueil,
      rien d'écrit · D22 partie mal formée : de même · D23 partie d'accord entre les blocs mais pas avec les résultats : refus ④ ·
      D24 blocs d'avant et JOUER muet : refus ④ · D25 bornes RÉELLES de C-104 (R-732), par la fonction de l'enchaîneur ·
      D26 réception coupée pendant l'écriture des bornes, puis reprise.
    ⑦ UNITÉ — dates.
    ⑧ POURQUOI — Le 31-12-2026 à 00h25, C-104, première stratégie à avoir des versions retenues après un calcul sur GitHub,
      n'a pas pu être jugée : « la partie de réglage jouée est introuvable ». Aucune épreuve n'allait du calcul ailleurs au juge.
    ⑨ CE QUI CLOCHE — Le juge et JOUER sont des doublures ; le vrai couple a été joué à la main sur la chaîne de C-104.
    ⑩ EFFET — Écrit sous `travail`.
    ⑪ TERMINAISON — Borné (chaque lancement).
    [sort: non]
    """
    cas = []
    sans = []      # les mêmes blocs, tels que les machines les rendaient avant le 31-12-2026
    for k, s in enumerate(sorties):
        sans.append(os.path.join(travail, "juge_sans_%d.txt" % k))
        changer_un_bloc(s, sans[k], lambda b: b.pop("partie_jouee", None))

    def jusqu_au_tri(nom, fichiers):
        """Rend (centre, versions retenues, code) après réception, assemblage et tri. [rend: 3]

        ①–⑪ : ① l'état d'avant ④ · ② les cas D19, D20, D23, D24 · ③ `nom`, `fichiers` · ④ — · ⑤ TROIS valeurs · ⑥ rassembler,
        assembler, trier · ⑦ — · ⑧ une seule suite d'étapes · ⑨ — · ⑩ écrit sous `travail` · ⑪ borné. [sort: non]
        """
        c = centre(prog_dir, travail, nom)
        code = lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), *fichiers)[0]
        code = code or ench(prog_dir, c, "assembler")[0] or ench(prog_dir, c, "trier")[0]
        tri = os.path.join(c, L.CH, "e3", "TRI_%s_%s.csv" % (L.SID, L.ESSAI))
        ids = [l.split(",")[0] for l in open(tri).read().strip().split("\n")[1:]] if os.path.exists(tri) else ["", ""]
        return c, ids, code

    def vu_par_le_juge(c, ident):
        """Rend les options reçues par la doublure du juge, ou "". [rend: 1]

        ①–⑪ : ① ce que le juge a reçu · ② D19, D20 · ③ `c`, `ident` · ④ — · ⑤ UNE valeur, texte · ⑥ lit e4/juge_<version>.txt ·
        ⑦ — · ⑧ un code 0 ne dit pas quelles bornes sont passées · ⑨ — · ⑩ lit · ⑪ rend la main. [sort: non]
        """
        f = os.path.join(c, L.CH, "e4", "juge_%s.txt" % ident)
        return open(f, encoding="utf-8").read() if os.path.exists(f) else ""

    bornes = "--partie-de-reglage=2024-"
    # D19
    c, ids, code = jusqu_au_tri("j19", sorties)
    cj, oj = ench(prog_dir, c, "juger", ids[0])
    redite = os.path.join(c, L.CH, "e2", "sortie_partie.txt")
    cas.append(("D19 calculé ailleurs, reçu, jugé", code == 0 and cj == 0 and bornes in vu_par_le_juge(c, ids[0])
                and "4-juger-%s" % ids[0] in journal(c) and not os.path.exists(redite)
                and not os.path.exists(os.path.join(c, L.CH, "e2", "sortie_0.txt")),
                "avant ④ %d, juger %d · %s" % (code, cj, oj.strip()[-90:])))
    # D20
    c, ids, code = jusqu_au_tri("j20", sans)
    c1, o1 = ench(prog_dir, c, "juger", ids[0])
    c2, o2 = ench(prog_dir, c, "juger", ids[1])
    cas.append(("D20 blocs d'avant : bornes redites par JOUER, une seule fois", (code, c1, c2) == (0, 0, 0)
                and bornes in vu_par_le_juge(c, ids[0]) and bornes in vu_par_le_juge(c, ids[1])
                and "redemandée à JOUER" in o1 and "redemandée à JOUER" not in o2
                and journal(c).count("2-partie-de-reglage") == 1, "avant ④ %d, juger %d puis %d · %s" % (code, c1, c2, o1.strip()[-90:])))
    # D21
    f21 = os.path.join(travail, "partie_autre.txt")
    changer_un_bloc(sorties[1], f21, lambda b: b.update(partie_jouee="2024-01-03,2024-01-02"))
    ok, det = refuse("j21", sorties[0], f21, sorties[2])
    cas.append(("D21 deux parties de réglage différentes refusées", ok and "2024-01-03" in det, det))
    # D22
    f22 = os.path.join(travail, "p22.txt")
    tenus = []
    for faux in ("2024-01-02", "2024-01-02,2024-01-03", "2024-13-02,2024-01-02", 7):
        changer_un_bloc(sorties[0], f22, lambda b: b.update(partie_jouee=faux))
        tenus.append(refuse("j22_%d" % len(tenus), f22))
    cas.append(("D22 partie mal formée refusée", all(ok and "mal formée" in d for ok, d in tenus), tenus[-1][1]))
    # D23
    faux = []
    for k, s in enumerate(sorties):
        faux.append(os.path.join(travail, "partie_ailleurs_%d.txt" % k))
        changer_un_bloc(s, faux[k], lambda b: b.update(partie_jouee="2024-01-03,2024-01-02"))
    c, ids, code = jusqu_au_tri("j23", faux)
    cj, oj = ench(prog_dir, c, "juger", ids[0])
    cas.append(("D23 partie en désaccord avec les résultats : ④ refuse", code == 0 and cj == 1 and "ne s'accorde pas" in oj
                and not vu_par_le_juge(c, ids[0]) and "4-juger" not in journal(c), "avant ④ %d, juger %d" % (code, cj)))
    # D24
    c, ids, code = jusqu_au_tri("j24", sans)
    open(os.path.join(c, "SANS_PARTIE_JOUER"), "w").close()
    cj, oj = ench(prog_dir, c, "juger", ids[0])
    cas.append(("D24 partie introuvable : ④ refuse toujours", code == 0 and cj == 1 and "introuvable" in oj
                and not vu_par_le_juge(c, ids[0]) and "2-partie-de-reglage" not in journal(c), "avant ④ %d, juger %d" % (code, cj)))
    # D25 : les bornes que le VRAI JOUER (commit 6d9c1cfc1) a dites pour C-104, CONNORS-RSI-CUMULE-LIVRE E02, le 31-12-2026 ;
    # la fin et la frontière sont celles que portent ses 450 versions calculées sur GitHub.
    spec = importlib.util.spec_from_file_location("enchaineur_eprouve", os.path.join(prog_dir, "ENCHAINER_LA_MOULINETTE.py"))
    E = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(E)
    ch = os.path.join(travail, "j25")
    os.makedirs(os.path.join(ch, "e2"))
    vu = []
    for dite, fin in (("2018-09-07,2018-08-02", "2018-08-02"), ("2018-09-07,2018-08-02", "2018-08-03"),
                      ("2018-10-15,2018-08-02", "2018-08-02")):
        open(os.path.join(ch, "e2", "partie_jouee_0.txt"), "w", encoding="utf-8").write(
            "PARTIE DE RÉGLAGE JOUÉE (pour l'étape ④) : %s\n" % dite)
        open(os.path.join(ch, "e2", "R.csv"), "w").write("periode_fin,frontiere_70_30\n%s,2018-10-15\n" % fin)
        try:
            vu.append(E.partie_de_reglage_jouee(ch, ch, {"2-tranche-0": ("-", "-"), "2-assembler": ("e2/R.csv", "-")}))
        except ValueError:
            vu.append("refus")
    cas.append(("D25 bornes réelles de C-104 rendues ; autre fin, ou lecture jusqu'à la frontière : refus",
                vu == ["2018-09-07,2018-08-02", "refus", "refus"], str(vu)))
    # D26 : la réception coupée AU MILIEU de l'écriture de e2/partie_jouee_1.txt (l'ouverture de DECOUPER est remplacée par
    # une qui écrit la moitié du texte puis lève), puis relancée telle quelle
    c = centre(prog_dir, travail, "j26")
    p = subprocess.run([sys.executable, "-B", "-c", RECEPTION_COUPEE, prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N)] + sorties,
                       capture_output=True, text=True, timeout=120)
    coupee = "COUPURE SIMULÉE" in p.stdout + p.stderr and "2-tranche-1" not in journal(c)
    code, out = lancer(prog_dir, "rassembler", c, L.SID, L.ESSAI, str(N), *sorties)
    f26 = os.path.join(c, L.CH, "e2", "partie_jouee_1.txt")
    texte = open(f26, encoding="utf-8").read() if os.path.exists(f26) else ""
    cas.append(("D26 réception coupée pendant l'écriture de la partie de réglage : reprise complète", coupee and code == 0
                and journal(c).count("2-tranche-") == 3 and texte.endswith("2024-03-20,2024-03-20\n"),
                "coupée %s, reprise %d · %s" % (coupee, code, out.strip()[-90:])))
    return cas


RECEPTION_COUPEE = """
import builtins, sys
sys.path.insert(0, sys.argv[1])
import DECOUPER_LA_MOULINETTE as D
def ouvrir(chemin, *a, **k):
    f = builtins.open(chemin, *a, **k)
    if "partie_jouee_1" in str(chemin) and a and a[0] in ("w", "x"):
        vrai = f.write
        def moitie(texte):
            vrai(texte[:len(texte) // 2]); f.flush()
            raise OSError("COUPURE SIMULÉE")
        class Coupe:
            def __enter__(self): return self
            def __exit__(self, *e): f.close()
            write = staticmethod(moitie)
        return Coupe()
    return f
D.open = ouvrir
sys.exit(D.main(["DECOUPER"] + sys.argv[2:]))
"""


ENCHAINEUR = "ENCHAINER_LA_MOULINETTE.py"
# (nom, ce qui est cassé, ancre, remplacement[, fichier saboté ; DECOUPER_LA_MOULINETTE.py par défaut])
SABOTAGES = [
    # SJ1 à SJ10 — « calculé ailleurs, reçu, jugé » (31-12-2026) ; SJ1 et SJ5 ensemble sont la panne de C-104
    ("SJ1", "bloc sans la partie de réglage", "    if partie is not None:\n", "    if False:\n"),
    ("SJ2", "partie reçue non écrite au centre", "if C.CHAMP_DE_LA_PARTIE_JOUEE in b and E.partie_dite(ch, k) is None:", "if False:"),
    ("SJ3", "deux parties différentes acceptées", "    if len(parties) > 1:", "    if False:"),
    ("SJ4", "partie mal formée acceptée", "                if C.CHAMP_DE_LA_PARTIE_JOUEE in b:\n", "                if False:\n"),
    ("SJ5", "bornes jamais redemandées à JOUER", "    if a_demander:\n        muettes", "    if False:\n        muettes", ENCHAINEUR),
    ("SJ6", "fin des achats non confrontée aux résultats", "if fins != {fin} or", "if", ENCHAINEUR),
    ("SJ7", "lecture jusqu'à la frontière acceptée", "not all(derniere < f for f in frontieres)", "False", ENCHAINEUR),
    ("SJ8", "bornes redemandées à chaque version", "V.temoigner(ch, TEMOIN_DE_LA_PARTIE, \"e2/sortie_partie.txt\")", "pass",
     ENCHAINEUR),
    ("SJ10", "bornes reçues écrites en place",
     '            with open(f_p + ".en_cours", "w", encoding="utf-8") as fh:   # à côté, puis renommé : une coupure se reprend\n'
     '                fh.write("%s%s\\n" % (C.LIGNE_DE_LA_PARTIE_JOUEE, b[C.CHAMP_DE_LA_PARTIE_JOUEE]))\n'
     '            os.replace(f_p + ".en_cours", f_p)\n',
     '            with open(f_p, "x", encoding="utf-8") as fh:\n'
     '                fh.write("%s%s\\n" % (C.LIGNE_DE_LA_PARTIE_JOUEE, b[C.CHAMP_DE_LA_PARTIE_JOUEE]))\n'),
    ("SJ9", "juge lancé sans la partie de réglage", ", C.OPTION_DE_LA_PARTIE_DE_REGLAGE + partie", "", ENCHAINEUR),
    ("S1", "aucun témoin comparé", "TEMOINS_COMPARES = (E.TEMOIN_DES_COURS, \"0-variables-validees\", E.FAITE[\"decliner\"])",
     "TEMOINS_COMPARES = ()"),
    ("S2", "empreinte du bloc non vérifiée", "if empreinte(b[\"tranche\"]) != b[\"sha256\"] or", "if False and"),
    ("S3", "découpage du bloc non comparé", "if (b[\"strategie\"], b[\"essai\"], b[\"n\"]) != (sid, essai, n):",
     "if (b[\"strategie\"], b[\"essai\"]) != (sid, essai):"),
    ("S4", "conflit entre blocs non vu", "if b[\"k\"] in recus and (", "if False and ("),
    ("S5", "manquantes jamais dites", "manquent = [k for k in range(n) if TEMOIN_DE_TRANCHE % k not in t]",
     "manquent = []"),
    ("S6", "écrit avant de tout vérifier", "    if refus:\n        print(\"REFUS — rien n'est écrit :\\n  %s\" % \"\\n  \".join(refus))\n        return 1, []\n",
     ""),
    ("S7", "budget sans le fixe", "vpt = int((budget - fixe) // par_version)", "vpt = int(budget // par_version)"),
    ("S8", "déjà reçue autrement non vue", "if cle in local and local[cle][1] != b[\"sha256\"]:", "if False:"),
    # S20 : la panne trouvée par la préparation de l'après-installation (03-12-2026, A-1194 ③), telle quelle — la
    # première « PARTIE DE RÉGLAGE » prise, même avant le calibrage. Doit faire tomber D2r.
    ("S20", "marque prise hors de son ordre (la panne de la réunion 3)",
     "if nom not in vus and all(n in vus for n, _m in MARQUES[:i]) and porte_la_marque(texte, marque):",
     "if nom not in vus and porte_la_marque(texte, marque):"),
    # S21 : le second lecteur, `chronometrer`, revenu à sa propre règle (R-708) — sans effet sur les cas d'ici, qui ne
    # lancent pas l'essai : il ne PEUT pas mordre ; il n'est PAS listé, et l'épreuve longue ChronoEssai le couvre (voir
    # la note du lot M1, passe ④).
    ("S10", "places oisives", "n = max(-(-versions // vpt), min(places, versions))", "n = -(-versions // vpt)"),
    # S11 : la panne trouvée par M1PREP, telle quelle — le bloc part sans séries, et personne ne l'exige.
    ("S11", "séries non emportées (la panne M1PREP)",
     "    if os.path.isfile(f_series):\n        with open(f_series, \"rb\") as fh:\n            octets = fh.read()\n"
     "        corps[\"series_gz_b64\"] = emballer_les_series(octets)\n"
     "        corps[\"series_sha256\"] = hashlib.sha256(octets).hexdigest()\n    elif series_exigees:",
     "    if False:\n        pass\n    elif False:"),
    ("S12", "absence des séries non exigée", "    elif series_exigees:", "    elif False:"),
    ("S13", "empreinte des séries non vérifiée", "if hashlib.sha256(octets).hexdigest() != b[\"series_sha256\"]:",
     "if False:"),
    ("S14", "séries à moitié déclarées acceptées",
     "if not (isinstance(b.get(\"series_gz_b64\"), str) and isinstance(b.get(\"series_sha256\"), str)):",
     "if False:"),
    ("S15", "conflit de séries entre blocs non vu",
     "(recus[b[\"k\"]][\"sha256\"], recus[b[\"k\"]][\"series_sha256\"]) != (\n                b[\"sha256\"], b.get(\"series_sha256\"))",
     "recus[b[\"k\"]][\"sha256\"] != b[\"sha256\"]"),
    ("S16", "séries déjà au centre écrasables",
     "if hashlib.sha256(fh.read()).hexdigest() != b[\"series_sha256\"]:", "if False:"),
    ("S17", "reprise qui ne complète pas",
     "        if b[\"series\"] is not None and not os.path.isfile(f_s):",
     "        if b[\"series\"] is not None and not os.path.isfile(f_s) and cle not in local:"),
    ("S18", "tranche sans séries tue", "    if sans:", "    if False:"),
    ("S19", "emballage avec perte", "gzip.compress(octets, compresslevel=9, mtime=0)",
     "gzip.compress(octets[:-1], compresslevel=9, mtime=0)"),
    # S9 : ancre propre au bout « machine » `faire_une_tranche` (lot SERIESTR, 02-12-2026) ; l'ancre d'avant
    # (« if os.path.lexists(… .git …) » suivi de « print("ARRÊT (DECOUPER) ») était DEUX fois dans le programme depuis
    # le lot TRANSPORT (le bout d'essai la porte aussi) : l'épreuve rendait 2 avec ses sabotages.
    # SG1 à SG8 — la famille générique « MoulGen » (A-1559, 19-12-2026) : chacun doit faire tomber son cas G.
    ("SG1", "fichier absent remplacé par une stratégie par défaut (G1a)",
     "        with open(chemin, encoding=\"utf-8\") as fh:\n            d = json.loads(fh.read())\n    except FileNotFoundError:",
     "        d = json.loads(open(chemin, encoding=\"utf-8\").read()) if os.path.exists(chemin) else {\"strategie\": "
     "\"DEFAUT\", \"essai\": \"E01\", \"tranches\": 3, \"cours_du_maitre\": False}\n    except FileNotFoundError:"),
    ("SG2", "champ manquant non vu (G1b)", "    if manquent:\n        raise ValueError(\"%s : champ(s) manquant(s)",
     "    if False:\n        raise ValueError(\"%s : champ(s) manquant(s)"),
    ("SG3", "N du fichier au-delà de la table accepté (G1c)", "if s[\"tranches\"] > n_table:", "if False:"),
    ("SG4", "types non contrôlés (G1d)", "bon = isinstance(v, t) and (t is bool or not isinstance(v, bool))", "bon = True"),
    ("SG5", "bloc émis hors du découpage (G2)", "                return CODE_HORS_DU_DECOUPAGE\n",
     "                return faire_une_tranche(copie, s[\"strategie\"], s[\"essai\"], k % s[\"tranches\"], "
     "s[\"tranches\"])\n"),
    ("SG6", "hors du découpage rendu vert (G2)", "                return CODE_HORS_DU_DECOUPAGE\n", "                return 0\n"),
    ("SG7", "chaîne générique constante (G3)", "        return s[\"strategie\"], s[\"essai\"]\n",
     "        return \"IND-001-RETEST\", \"E01\"\n"),
    ("SG8", "découpage pris dans la table, pas dans le fichier (G1)",
     "k, s[\"tranches\"], maitre=s[\"cours_du_maitre\"])", "k, n_table, maitre=s[\"cours_du_maitre\"])"),
    ("S9", ".git accepté", "              % copie)\n        return 2\n    t = V.temoins(V.dossier(copie, sid, essai))",
     "              % copie if False else \"\")\n    t = V.temoins(V.dossier(copie, sid, essai))"),
]


def main(argv):
    """Rend le code de sortie.

    ① RÔLE — Jouer les cas, puis les sabotages.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` : la ligne de commande, `<source>` [--sans-sabotages].
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
    [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête ⑥.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731 : une épreuve se sabote contre sa propre correction.
    ⑨ CE QUI CLOCHE — Un sabotage qui fait planter les cas compte comme mordant.
    ⑩ EFFET — Dossier de travail, effacé à la fin.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    global L
    opts = [a for a in argv[1:] if a.startswith("--")]
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--sans-sabotages"}:
        print("usage : %s <source> [--sans-sabotages]" % argv[0])
        return 2
    source = os.path.abspath(pos[0])
    prog_dir = os.path.join(source, "programmes")
    if not os.path.exists(os.path.join(prog_dir, PROG)) or not os.path.exists(os.path.join(source, EPREUVE_DU_LANCEUR)):
        print("❌ IMPOSSIBLE — %s ou %s absent" % (PROG, EPREUVE_DU_LANCEUR))
        return 2
    spec = importlib.util.spec_from_file_location("epreuve_du_lanceur", os.path.join(source, EPREUVE_DU_LANCEUR))
    L = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(L)
    L.SOURCE_DES_PROGRAMMES = prog_dir
    travail = tempfile.mkdtemp(prefix="decouper_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    rouge = False
    try:
        for nom, ok, detail in les_cas(prog_dir, os.path.join(travail, "vrai")):
            print("%s %s : %s" % ("✅" if ok else "❌", nom, detail))
            rouge |= not ok
        if "--sans-sabotages" in opts:
            return 1 if rouge else 0
        # la garde de famille de l'étape ④ importe emp.py, à côté de programmes/ : sans lui, D19 à D24 tombaient sous TOUT
        # sabotage, donc ne prouvaient rien (vu le 31-12-2026)
        os.symlink(os.path.join(source, "emp.py"), os.path.join(travail, "emp.py"))
        for nom, quoi, avant, apres, *autre in SABOTAGES:
            prog = autre[0] if autre else PROG
            texte = open(os.path.join(prog_dir, prog), encoding="utf-8").read()
            if texte.count(avant) != 1:
                print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois" % (nom, texte.count(avant)))
                return 2
            sab = os.path.join(travail, "prog_" + nom)
            os.makedirs(sab)
            for f in os.listdir(prog_dir):
                if f.endswith(".py") and f != prog:
                    os.symlink(os.path.join(prog_dir, f), os.path.join(sab, f))
            with open(os.path.join(sab, prog), "w", encoding="utf-8") as fh:
                fh.write(texte.replace(avant, apres))
            try:
                tombes = [c for c, ok, _ in les_cas(sab, os.path.join(travail, nom), nom.startswith("SJ"))
                          if not ok]
            except Exception as e:   # noqa: BLE001 — un sabotage qui fait planter l'épreuve la fait tomber
                tombes = ["plantage %s" % type(e).__name__]
            print("%s %s %s → %s" % ("✅" if tombes else "❌", nom, quoi,
                                     ("tombe(nt) : " + " · ".join(c.split()[0] for c in tombes)) if tombes
                                     else "AUCUN CAS NE TOMBE"))
            rouge |= not tombes
            shutil.rmtree(os.path.join(travail, nom), ignore_errors=True)
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
