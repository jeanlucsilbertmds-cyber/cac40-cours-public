#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DECOUPER_LA_MOULINETTE.py — Ven 27-11-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. L'étape ② de la moulinette (JOUER, A-541) se découpe en tranches (`JOUER_LES_VERSIONS.tranche`, la
seule découpe, R-708) ; A-965 (Jean-Luc, 21-11-2026 à 14h43, réponse « 1 ») veut ces tranches réparties sur les
machines de GitHub. Ce programme porte les deux BOUTS de ce trajet, et la mesure qui le dimensionne ; il ne transporte
rien lui-même (le transport est le circuit de GitHub) et ne calcule aucun résultat (il appelle l'enchaîneur
programmes/ENCHAINER_LA_MOULINETTE.py, qui appelle JOUER) :
  ① CHRONOMÉTRER : jouer la fiche d'essai ESSAI-C5-2000-2026 (A-853, A-861, A-863) sur les 20 ans, chaque ligne de sa
    sortie datée en secondes depuis le départ, puis le coût de chaque phase (lecture des cours, calibrage, un jeu).
  ② PLANIFIER : à partir de CETTE mesure (lue dans la sortie du chronométrage, jamais tapée, R-728), dire en combien de
    tranches découper une fiche de V versions, combien de vagues sur P places, combien d'exécutions, et le temps.
  ③ TRANCHE (le bout « machine ») : dans une copie sans .git, faire ⓪ preparer, ① decliner et ② « jouer k N » par
    l'enchaîneur, puis écrire sur la sortie UN bloc qui porte la tranche jouée, son empreinte, les témoins du journal
    ET les SÉRIES QUOTIDIENNES de la tranche (lot SERIESTR, 02-12-2026 : le fichier
    `CONTRATS.chemin_des_series_a_cote` que JOUER écrit à côté de la tranche depuis le lot SERIESK, compressé sans
    perte et empreint ; sans elles, l'assemblage du centre refuse : « séries des versions envoyées au juge absentes »,
    panne trouvée par l'agent M1PREP le 02-12-2026 à 16h03).
  ④ RASSEMBLER (le bout « centre ») : recevoir les blocs de plusieurs machines dans la chaîne locale, en refusant tout
    bloc qui n'est pas de CETTE chaîne (mêmes cours, mêmes réglages validés, même combinatoire, même découpage),
    écrire chaque tranche, ses séries à côté d'elle, et son témoin « 2-tranche-k », et dire les tranches qui manquent
    (la REPRISE). L'assemblage reste celui de l'enchaîneur (« assembler »), qui refuse une tranche jouée sur d'autres
    cours (propriété de L1) et une tranche sans séries (lot SERIESK).

USAGE
    python3 -B programmes/DECOUPER_LA_MOULINETTE.py chronometrer <copie>
    python3 -B programmes/DECOUPER_LA_MOULINETTE.py planifier <sortie_du_chronometrage> <versions> <budget_s> <places>
        <surcout_s>
    python3 -B programmes/DECOUPER_LA_MOULINETTE.py tranche <copie> <STRATÉGIE> <ESSAI> <k> <N> [--cours-du-maitre]
    python3 -B programmes/DECOUPER_LA_MOULINETTE.py tranche-generique <copie> <k> <N_de_la_table>
    python3 -B programmes/DECOUPER_LA_MOULINETTE.py rassembler <racine> <STRATÉGIE> <ESSAI> <N> <sortie> [<sortie> …]
    python3 -B programmes/DECOUPER_LA_MOULINETTE.py tranche-essai <copie> <k> <N>
    python3 -B programmes/DECOUPER_LA_MOULINETTE.py preparer-essai <racine> <N>

① RÔLE — Mesurer le coût d'une tranche, dimensionner le découpage, jouer une tranche sur une machine, et recevoir
  les tranches au centre avec reprise de celles qui manquent.
② CONTEXTE D'APPEL — À la main, par le Chat. « chronometrer » : aussi comme épreuve longue sur GitHub (code
  ChronoEssai de tests/LANCEMENT_DES_EPREUVES.json). « tranche » : sur une machine (aujourd'hui, à la main ou par une
  épreuve ; le circuit de la moulinette n'existe pas, voir ⑨). « tranche-generique » : sur une machine de GitHub, par
  la famille MoulGen de tests/LANCEMENT_DES_EPREUVES.json (A-1559, 19-12-2026), la stratégie lue dans
  <copie>/donnees/combinatoires/STRATEGIE_A_JOUER.json. Aucune tâche automatique.
③ ENTRÉE — Voir USAGE. `<copie>`, `<racine>` : une COPIE du dépôt sans .git (A-861). `<sortie>` : un fichier texte
  (par exemple SORTIE.txt rapatrié d'une épreuve longue) qui porte un ou plusieurs blocs de tranche.
④ CONDITIONS D'ENTRÉE — Voir chaque fonction. Pour « tranche » et « rassembler » : les réglages validés
  (donnees/combinatoires/VARIABLES_DE_DECLINAISON_<S>_<E>.csv, mention de Jean-Luc) sont les MÊMES octets sur la
  machine et au centre.
⑤ SORTIE — UNE valeur, le code : 0 fait · 1 refus (bloc étranger, tranche déjà reçue autrement, étape en échec) ·
  2 un contrôle n'a pas pu tourner, usage faux (R-734) · 3 « rassembler » : tout ce qui est reçu est bon, mais des
  tranches manquent (leur liste est écrite : « À REJOUER ») · 4 (CODE_HORS_DU_DECOUPAGE) « tranche-generique » : k au
  delà du découpage du fichier STRATEGIE_A_JOUER.json, rien n'est joué, aucun bloc.
⑥ TRAITEMENT — Voir `main` et chaque mode.
⑦ UNITÉ — Secondes ; versions ; tranches ; places (machines de GitHub en même temps).
⑧ POURQUOI — Mesure de L1 (27-11-2026, machine du Chat) : une tranche d'une version sur 20 ans prend 75 s, dont
  lecture 26 s et calibrage 40 s, payés à CHAQUE tranche ; sous le délai de 580 s qu'avait alors l'enchaîneur, 60 à 80 versions
  par tranche ; IND-001-RETEST compte environ 21 000 versions (A-1076). La lecture et le calibrage ne se partagent
  PAS entre machines proprement (il faudrait transporter les cours lus, hors du lecteur unique A-577) : ils se paient
  une fois PAR TRANCHE, et la seule façon propre de les payer moins souvent est d'avoir MOINS de tranches, plus
  grosses — ce que dit le mode « planifier », pour chaque budget de tranche.
⑨ CE QUI CLOCHE — ① LE TRANSPORT N'EXISTE PAS : le circuit des épreuves longues (epreuves_longues.yml) ne joue qu'un
  CODE de sa table, aux arguments FIGÉS, au plus 64 codes (EPREUVES_AU_PLUS du fabricant, 61 pris le 27-11-2026), et
  ne rapporte que SORTIE.txt et RESULTAT.json : un bloc de tranche voyage dans SORTIE.txt, mais une tranche par code
  ne tient pas pour 21 000 versions. Le circuit propre (« circuit=moulinette » au relais, matrice des k) est une
  extension du fabricant, proposée, non écrite. ② « chronometrer » repère les phases par des TEXTES recopiés de
  JOUER_LES_VERSIONS.main (MARQUES) : si l'un change là-bas, le chronométrage rend 2 (« marque absente »), jamais un
  faux chiffre. ③ La fiche d'essai n'a qu'UNE version (A-863 : l'essai sans regard refuse plus d'une version et refuse
  « --tranche= ») : le coût par version est celui d'UN jeu de la fiche, mesuré sur C5 (6 valeurs) ; le coût d'une
  version d'une autre famille (IND, 1 ou 39 valeurs) n'est pas mesuré. ④ « rassembler » ne compare pas le témoin
  « 0-proposition » (la proposition de ⓪ peut porter l'heure de sa fabrication) : la combinatoire de ①, qui en
  découle, est comparée. ⑤ Le bloc porte la tranche en texte dans la sortie de la machine : une tranche de plusieurs
  mégaoctets alourdit SORTIE.txt d'autant ; les séries y voyagent compressées (gzip puis base64 : environ 46 Mo de
  séries par tranche prévus pour IND-001-RETEST en 8 tranches, preuve M1PREP_LIVRE.md ; un fichier poussé sur GitHub
  est refusé au-delà de 100 Mo). ⑥ Les séries ne sont PAS au journal de la chaîne (l'enchaîneur ne les témoigne
  pas) : leur intégrité en transport tient à leur empreinte dans le bloc, et leur contenu est contrôlé par
  l'assemblage (versions de la tranche, frontière 70/30, calendrier commun).
⑩ EFFET — « chronometrer » : comme PREPARER_LA_MOULINETTE_D_ESSAI --jouer (la copie). « tranche » : sous
  <copie>/CHAINE_<S>_<E>/ (l'enchaîneur). « rassembler » : e2/tranche_<k>.csv, e2/tranche_<k>_SERIES_QUOTIDIENNES.csv
  et des lignes du journal de la chaîne locale. « planifier » : aucun.
⑪ TERMINAISON — Sort par sys.exit. Les programmes lancés sont bornés (voir chaque fonction).
[sort: oui]
"""
import base64
import csv
import gzip
import hashlib
import io
import json
import math
import os
import re
import subprocess
import sys
import threading
import time

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import ENCHAINER_LA_MOULINETTE as E  # noqa: E402  les étapes, leurs témoins et leurs exigences vivent là (R-708)
import VERIFIER_LA_CHAINE as V  # noqa: E402  le journal et la garde vivent là (R-708)
import PREPARER_LA_MOULINETTE_D_ESSAI as P  # noqa: E402  la fiche d'essai et sa commande vivent là (R-708)
import CONTRATS_DES_FICHIERS as C  # noqa: E402  le nom du fichier des séries d'une tranche vit là (R-708)

ESSAI_PROGRAMME = os.path.join("programmes", "PREPARER_LA_MOULINETTE_D_ESSAI.py")
# LES MARQUES DE PHASE : textes écrits par JOUER_LES_VERSIONS.main (et, pour la fin, par PREPARER_LA_MOULINETTE_D_ESSAI),
# dans l'ordre où ils sortent. Recopiés (⑨ ②) : un texte changé là-bas fait rendre 2 au chronométrage. Une ligne de
# l'essai déclaré porte en tête la marque d'essai du juge (« ESSAI — NI RÉSULTAT NI SÉLECTION · ») : une marque compte
# en tête de ligne ou juste après « · » (`porte_la_marque`).
MARQUES = (("contrat", "CONTRAT DE STRATÉGIE"), ("cours_lus", "COURS LUS"),
           ("calibrage", "CALIBRAGE PAR LE JUGE SEUL"), ("fiche_jouee", "  ce programme :"),
           ("identique", "  version identique"), ("reglage", "PARTIE DE RÉGLAGE"),
           ("fin", "CODE DE LA MOULINETTE"))
DEBUT_DU_BLOC, FIN_DU_BLOC = "=== BLOC DE TRANCHE (DECOUPER_LA_MOULINETTE) ===", "=== FIN DU BLOC DE TRANCHE ==="
# Les témoins de la chaîne qu'une machine et le centre doivent porter À L'IDENTIQUE (⑨ ④ : pas « 0-proposition »).
TEMOINS_COMPARES = (E.TEMOIN_DES_COURS, "0-variables-validees", E.FAITE["decliner"])
# LE DÉLAI D'UNE ÉTAPE de l'enchaîneur lancée par `enchainer` : toujours AU-DESSUS du délai que l'enchaîneur laisse à
# JOUER (ENCHAINER_LA_MOULINETTE.DELAI_DE_JOUER, LU et non recopié, R-708), pour que ce soit l'enchaîneur qui coupe
# d'abord et dise pourquoi (« CONTRÔLE IMPOSSIBLE (R-734) … délai … »). La marge, 320 s, est celle de l'ancien couple
# (900 s ici pour 580 s à JOUER, jusqu'au 04-12-2026) : le démarrage de Python, la garde et l'écriture du témoin.
# Jusqu'au 04-12-2026 au soir, ce délai était écrit 900 en clair : relevé de JOUER à 1 440 s, il aurait coupé avant lui.
DELAI_D_UNE_ETAPE = E.DELAI_DE_JOUER + 320
DELAI_DU_CHRONOMETRAGE = 1800   # secondes : 75 s mesurées par L1 sur la machine du Chat ; borne large, sous 30 min
TEMOIN_DE_TRANCHE = "2-tranche-%d"   # la forme que l'enchaîneur écrit (`faire`, étape jouer) ; vérifiée en tête de main
# LE CODE D'UNE TRANCHE GÉNÉRIQUE HORS DU DÉCOUPAGE (A-1559, 19-12-2026) : k ≥ le N du fichier STRATEGIE_A_JOUER.json.
# Distinct de 0 (rien n'a été joué : jamais un vert), de 1 (rien n'est refusé) et de 2 (le contrôle a tourné). Le
# lanceur n'envoie pas ces k ; si l'un tourne quand même (famille envoyée entière), le code le dit.
CODE_HORS_DU_DECOUPAGE = 4
# LA COMMANDE GÉNÉRIQUE (A-1559, Jean-Luc, 19-12-2026 à 22h22 : lancer une vraie stratégie d'une seule commande) : le
# premier argument de la famille « MoulGen » de la table et le mode de `main` qui la joue sur une machine. La famille
# porte une CAPACITÉ de tranches ; la stratégie, l'essai et le nombre de tranches viennent du fichier
# donnees/combinatoires/STRATEGIE_A_JOUER.json de la copie (`lire_la_strategie_a_jouer`). Écrite ICI une fois (R-708,
# superviseur R-759 du 20-12-2026, N4) : TRANSPORTER_LA_MOULINETTE et LANCER_UNE_STRATEGIE la lisent.
COMMANDE_GENERIQUE = "tranche-generique"
# L'IDENTITÉ D'UNE MESURE (superviseur R-759 du 20-12-2026, B1) : la ligne que le mode « chronometrer » écrit AVANT de
# lancer l'essai, pour que la sortie dise QUELLE fiche elle a mesurée. Format : « CHRONO MESURE DE <stratégie> <essai> ».
# Une sortie plus ancienne ne la porte pas : `identite_d_un_chronometrage` lit alors la ligne que la fiche d'essai
# écrit elle-même (« FICHE D'ESSAI <P.IDENTIFIANT> : … », PREPARER_LA_MOULINETTE_D_ESSAI.main).
LIGNE_D_IDENTITE = "CHRONO MESURE DE %s %s"


def porte_la_marque(texte, marque):
    """Rend vrai si la ligne commence par la marque, ou la porte juste après « · » (ligne marquée d'essai).

    ① RÔLE — Reconnaître une phase dans une ligne de sortie.
    ② CONTEXTE D'APPEL — `chronometrer`, `lire_un_chronometrage`.
    ③ ENTRÉE — `texte` : une ligne de sortie ; `marque` : un texte de MARQUES.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur, booléenne.
    [rend: 1]
    ⑥ TRAITEMENT — `startswith`, ou « · <marque> » dans la ligne.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Mesuré le 27-11-2026 : sans la seconde forme, aucune marque n'était vue (toutes les lignes de JOUER
      portent la marque d'essai « ESSAI — NI RÉSULTAT NI SÉLECTION · »).
    ⑨ CE QUI CLOCHE — Une ligne qui citerait une marque après « · » ailleurs compterait (aucune vue).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    return texte.startswith(marque) or (" · " + marque) in texte


def empreinte(texte):
    """Rend le sha256 hexadécimal des octets UTF-8 d'un texte.

    ① RÔLE — Une seule façon d'empreindre une tranche transportée, la même que celle du journal (V.sha, sur le fichier).
    ② CONTEXTE D'APPEL — `bloc_de_tranche`, `lire_les_blocs`.
    ③ ENTRÉE — `texte` : le contenu d'un fichier de tranche.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 64 caractères hexadécimaux.
    [rend: 1]
    ⑥ TRAITEMENT — hashlib.sha256 sur l'encodage UTF-8.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — le journal empreint les OCTETS du fichier : le texte est lu et réécrit en octets identiques
      (`newline=""`), donc les deux empreintes se comparent.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — rend la
    main.
    [sort: non]
    """
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def chronometrer(copie):
    """Joue la fiche d'essai avec chaque ligne datée ; rend (code, {phase: secondes depuis le départ}).

    ① RÔLE — Mesurer, sur la machine où il tourne, le coût réel des phases d'une tranche sur 20 ans.
    ② CONTEXTE D'APPEL — `main`, mode « chronometrer » ; l'épreuve longue ChronoEssai sur GitHub.
    ③ ENTRÉE — `copie` : une copie du dépôt sans .git (PREPARER_LA_MOULINETTE_D_ESSAI le refuse sinon, code 2).
    ④ CONDITIONS D'ENTRÉE — celles de PREPARER_LA_MOULINETTE_D_ESSAI (registre, fichier des 20 ans).
    ⑤ SORTIE — DEUX valeurs : le code de l'essai ; le dictionnaire des marques vues (`noter_les_marques`), en
      secondes depuis le lancement.
    [rend: 2]
    ⑥ TRAITEMENT — « PREPARER_LA_MOULINETTE_D_ESSAI.py <copie> --jouer » lancé avec PYTHONUNBUFFERED=1 (sinon la
      moulinette, sa fille, écrit par blocs et toutes les lignes arrivent à la fin) ; chaque ligne lue est affichée
      précédée de « [+<s> s] » ; chaque ligne passe par `noter_les_marques` (une phase n'est datée qu'après les phases
      précédentes de MARQUES). Au-delà de
      DELAI_DU_CHRONOMETRAGE, le processus est tué et le code est 124.
    ⑦ UNITÉ — secondes (horloge monotone).
    ⑧ POURQUOI — A-965 et le mandat du lot W2f : MESURER sur GitHub, pas extrapoler ; la fiche d'essai est la seule
      fiche que la moulinette peut jouer sur 2000-2023 sans regard (A-853, A-863).
    ⑨ CE QUI CLOCHE — voir l'en-tête, ⑨ ② et ⑨ ③. La sortie affichée porte aussi les résultats de l'essai (famille C5,
      déjà jouée, A-853) : la machine les écrit, ce programme ne les lit pas.
    ⑩ EFFET — celui de l'essai ; affiche.
    ⑪ TERMINAISON — rend la main ; l'essai est tué au délai.
    [sort: non]
    """
    env = dict(os.environ, PYTHONUNBUFFERED="1")
    t0 = time.monotonic()
    p = subprocess.Popen([sys.executable, "-B", os.path.join(copie, ESSAI_PROGRAMME), copie, "--jouer"], cwd=copie,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
    vus = {}
    minuteur = threading.Timer(DELAI_DU_CHRONOMETRAGE, p.kill)   # tue aussi un essai muet (aucune ligne)
    minuteur.start()
    try:
        for ligne in p.stdout:
            t = time.monotonic() - t0
            print("[+%7.1f s] %s" % (t, ligne.rstrip("\n")), flush=True)
            noter_les_marques(vus, ligne, round(t, 1))
            if t > DELAI_DU_CHRONOMETRAGE:
                p.kill()
                break
        code = p.wait(timeout=60)
    finally:
        minuteur.cancel()
        if p.poll() is None:
            p.kill()
    if time.monotonic() - t0 > DELAI_DU_CHRONOMETRAGE:
        code = 124
    vus["total"] = round(time.monotonic() - t0, 1)
    return code, vus


def couts(vus):
    """Rend les coûts d'une tranche tirés des marques : (fixe_s, par_version_s, détail) ; lève ValueError si une marque manque.

    ① RÔLE — Traduire les instants des marques en coûts : ce qu'une tranche paie une fois, et ce qu'elle paie par
      version.
    ② CONTEXTE D'APPEL — `main` (modes chronometrer et planifier).
    ③ ENTRÉE — `vus` : {phase: secondes depuis le départ}, avec « total ».
    ④ CONDITIONS D'ENTRÉE — toutes les marques de MARQUES et « total » présentes (sinon ValueError, qui fait rendre 2).
    ⑤ SORTIE — TROIS valeurs : le coût fixe (s), le coût d'une version (s), le détail {lecture, calibrage, un_jeu,
      fixe, par_version, total}.
    [rend: 3]
    ⑥ TRAITEMENT — lecture = cours_lus − contrat ; calibrage = calibrage − cours_lus ; un_jeu = fiche_jouee −
      calibrage ; fixe = reglage (tout ce qui précède la boucle des versions : démarrage, préparation, contrat,
      lecture, calibrage, jeux de la fiche, de la version identique et, si la fin est recalculée, de la fiche sur la
      période jouée — la ligne « PARTIE DE RÉGLAGE » est écrite juste avant la boucle) ; par_version = fin − reglage
      (l'essai n'a qu'une version : la boucle en joue une ; plus l'écriture et la recopie des résultats).
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — la tranche paie le fixe UNE fois, puis chaque version (`main` de JOUER_LES_VERSIONS).
    ⑨ CE QUI CLOCHE — par_version est celui d'UNE version de la fiche d'essai (6 valeurs, C5) : voir l'en-tête ⑨ ③.
      Une version jouée sous deux barèmes (témoin de résultats, `rejouer`) coûte deux jeux : non compté.
    ⑩ EFFET — —
    ⑪ TERMINAISON — rend la main, ou lève.
    [sort: non]
    """
    manque = [n for n, _ in MARQUES if n not in vus] + ([] if "total" in vus else ["total"])
    if manque:
        raise ValueError("marque(s) absente(s) de la sortie : %s" % ", ".join(manque))
    d = {"lecture": vus["cours_lus"] - vus["contrat"], "calibrage": vus["calibrage"] - vus["cours_lus"],
         "un_jeu": vus["fiche_jouee"] - vus["calibrage"], "fixe": vus["reglage"],
         "par_version": vus["fin"] - vus["reglage"], "total": vus["total"]}
    d = {k: round(v, 1) for k, v in d.items()}
    return d["fixe"], d["par_version"], d


def noter_les_marques(vus, texte, t):
    """Date, dans `vus`, la phase dont la ligne `texte` porte la marque, si c'est la prochaine phase non encore datée.

    ① RÔLE — LA règle qui date une phase, une fois pour les deux lecteurs d'une sortie chronométrée (R-708 : deux
      implémentations d'une même chose divergent toujours).
    ② CONTEXTE D'APPEL — `chronometrer` (chaque ligne lue de l'essai, sur la machine) ; `lire_un_chronometrage`
      (chaque ligne relue d'une sortie, au centre).
    ③ ENTRÉE — `vus` : {phase: secondes} déjà datées ; `texte` : une ligne de la sortie (exemple réel, passage GitHub
      47004665087 : « ESSAI — NI RÉSULTAT NI SÉLECTION · PARTIE DE RÉGLAGE : signaux avant la frontière … ») ; `t` :
      l'instant de la ligne.
    ④ CONDITIONS D'ENTRÉE — `vus` ne porte que des phases de MARQUES (et « total »).
    ⑤ SORTIE — aucune.
    [rend: rien]
    ⑥ TRAITEMENT — pour chaque marque de MARQUES, dans l'ordre : une phase non datée dont TOUTES les phases
      précédentes de MARQUES sont datées, et que la ligne porte (`porte_la_marque`), reçoit `t`.
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — la sortie de la réunion 3 (ChronoEssai, pointe 7b5897445) porte DEUX lignes « PARTIE DE RÉGLAGE », à
      +10,1 s (la frontière, AVANT le calibrage) et à +23,3 s (le réglage, après « version identique ») ; « la première
      ligne qui porte la marque » donnait fixe 10,1 s et 14,8 s par version au lieu de 23,3 s et 1,6 s, et « planifier »
      83 tranches au lieu de 18 pour 3 150 versions (A-1194 ③, lot M1 du 03-12-2026).
    ⑨ CE QUI CLOCHE — l'ordre de MARQUES est supposé être celui de la sortie : une sortie qui écrirait deux phases
      dans un autre ordre laisserait la seconde non datée, et `couts` la dirait absente (refus, jamais un chiffre faux).
    ⑩ EFFET — modifie `vus`.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    for i, (nom, marque) in enumerate(MARQUES):
        if nom not in vus and all(n in vus for n, _m in MARQUES[:i]) and porte_la_marque(texte, marque):
            vus[nom] = t


def lire_un_chronometrage(chemin):
    """Rend {phase: secondes} relu dans une sortie du mode « chronometrer » (par exemple SORTIE.txt de GitHub).

    ① RÔLE — Que « planifier » parte de la MESURE écrite par la machine, jamais d'un chiffre tapé (R-728).
    ② CONTEXTE D'APPEL — `main`, mode planifier.
    ③ ENTRÉE — `chemin` : le fichier de sortie.
    ④ CONDITIONS D'ENTRÉE — le fichier se lit en UTF-8.
    ⑤ SORTIE — UN dictionnaire.
    [rend: 1]
    ⑥ TRAITEMENT — chaque ligne « [+<s> s] <texte> » passe par `noter_les_marques` : une phase est datée par la
      première ligne qui porte sa marque APRÈS que toutes les marques précédentes de MARQUES ont été vues ;
      « total » = la ligne « CHRONO total= » écrite par `main`, sinon l'instant de la dernière ligne.
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — R-728. L'ordre : la sortie de la réunion 3 (passage GitHub 47004665087, ChronoEssai, pointe
      7b5897445) porte DEUX lignes « PARTIE DE RÉGLAGE », à +10,1 s (la frontière, AVANT le calibrage) et à +23,3 s (le
      réglage, après « version identique ») ; la première prise donnait fixe 10,1 s et par version 14,8 s, au lieu de
      23,3 s et 1,6 s, et « planifier » 83 tranches au lieu de 18 (A-1194 ③, lot M1 du 03-12-2026).
    ⑨ CE QUI CLOCHE — sans la ligne CHRONO, le total est l'instant de la
      dernière ligne (au plus la seconde d'avant la fin). Une sortie où une marque manque ne date plus AUCUNE phase
      suivante : `couts` les dit toutes absentes (refus, jamais un chiffre faux).
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    vus, dernier = {}, None
    with open(chemin, encoding="utf-8", errors="replace") as fh:
        for ligne in fh:
            m = re.match(r"\[\+\s*([0-9.]+) s\] (.*)$", ligne.rstrip("\n"))
            if m:
                t, texte = float(m.group(1)), m.group(2)
                dernier = t
                noter_les_marques(vus, texte, t)
            m2 = re.match(r"CHRONO total=([0-9.]+)", ligne)
            if m2:
                vus["total"] = float(m2.group(1))
    if "total" not in vus and dernier is not None:
        vus["total"] = dernier
    return vus


def identite_d_un_chronometrage(chemin):
    """Rend (stratégie, essai) de la fiche mesurée par une sortie du mode « chronometrer », ou None si elle ne le dit pas.

    ① RÔLE — Qu'une mesure porte l'IDENTITÉ de ce qu'elle a mesuré : un lanceur ne calcule pas le découpage d'une
      stratégie sur la mesure d'une autre sans le savoir (superviseur R-759 du 20-12-2026, B1).
    ② CONTEXTE D'APPEL — Aucun appelant depuis le 20-12-2026 (B1-bis du superviseur R-759 : le lanceur tire N de la
      capacité de MoulGen et n'accepte plus de mesure) ; gardée pour le jour où un mode mesurera une tranche de LA
      stratégie lancée (à consigner au BACKLOG).
    ③ ENTRÉE — `chemin` : la sortie (exemple : le SORTIE.txt de l'épreuve longue ChronoEssai).
    ④ CONDITIONS D'ENTRÉE — le fichier se lit en UTF-8 (octets illisibles remplacés).
    ⑤ SORTIE — DEUX valeurs, (stratégie, essai), quand l'identité est lue ; UNE valeur, None, quand la sortie ne la
      dit pas. Le second retour du code est une seule expression qui rend soit le couple de la fiche d'essai, soit
      None : la marque calculée compte donc « 1 ou 2 ».
    [rend: 1 ou 2]
    ⑥ TRAITEMENT — la première ligne « CHRONO MESURE DE <S> <E> » (LIGNE_D_IDENTITE, écrite par `main` depuis le
      20-12-2026) donne (S, E) ; sinon une ligne datée « [+<s> s] FICHE D'ESSAI <P.IDENTIFIANT> : » donne
      (P.IDENTIFIANT, P.ESSAI) : la fiche d'essai n'a qu'un essai ; sinon None.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — B1 du superviseur : « une mesure qui porte l'identité de la stratégie mesurée, refusée si ce n'est
      pas celle qu'on lance ». Le mode « chronometrer » ne mesure QUE la fiche d'essai (`chronometrer`).
    ⑨ CE QUI CLOCHE — La seconde forme lit un texte recopié de PREPARER_LA_MOULINETTE_D_ESSAI (« FICHE D'ESSAI %s : ») :
      s'il change là-bas, une ancienne sortie sans la première ligne rend None (refus, jamais une fausse identité).
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main, ou lève OSError. Un de mes appels peut-il ne pas revenir ? Non.
    [sort: non]
    """
    motif = re.compile("^" + re.escape(LIGNE_D_IDENTITE).replace(re.escape("%s"), r"(\S+)") + r"\s*$")
    essai = re.compile(r"^\[\+\s*[0-9.]+ s\] FICHE D'ESSAI %s : " % re.escape(P.IDENTIFIANT))
    vu_essai = False
    with open(chemin, encoding="utf-8", errors="replace") as fh:
        for ligne in fh:
            m = motif.match(ligne.rstrip("\n"))
            if m:
                return m.group(1), m.group(2)
            vu_essai = vu_essai or bool(essai.match(ligne))
    return (P.IDENTIFIANT, P.ESSAI) if vu_essai else None


def planifier(versions, fixe, par_version, budget, places, surcout):
    """Rend le plan de découpage d'une fiche de `versions` versions : un dictionnaire, ou lève ValueError.

    ① RÔLE — Dire, avant de lancer, combien de tranches, de vagues, d'exécutions et de temps une fiche coûtera.
    ② CONTEXTE D'APPEL — `main`, mode planifier ; les épreuves.
    ③ ENTRÉE — `versions` (≥ 1) ; `fixe`, `par_version` : secondes mesurées (`couts`) ; `budget` : secondes qu'un
      lancement de JOUER peut durer (E.DELAI_DE_JOUER sous l'enchaîneur ; jusqu'à 19 200 sous un job de GitHub) ; `places` (≥ 1) :
      machines en même temps ; `surcout` : secondes d'un job hors JOUER (démarrage, clone, copie, preparer, decliner,
      dépôt du résultat), mesurées sur un passage.
    ④ CONDITIONS D'ENTRÉE — par_version > 0 ; budget > fixe (sinon aucune version ne tient : ValueError).
    ⑤ SORTIE — UN dictionnaire : versions_par_tranche, tranches, vagues, executions, secondes_machine,
      secondes_au_mur, part_du_fixe (fraction du temps machine payée en fixe).
    [rend: 1]
    ⑥ TRAITEMENT — versions_par_tranche = ⌊(budget − fixe) / par_version⌋ ; tranches = ⌈versions /
      versions_par_tranche⌉, porté à min(places, versions) s'il est plus petit (mesuré le 27-11-2026 : sans cela, un
      budget de 19 200 s donnait 3 tranches pour 8 places, 18 300 s au mur au lieu de 6 925), puis la taille RÉELLE de tranche de JOUER (⌈versions / tranches⌉, `tranche`) ; vagues =
      ⌈tranches / places⌉ ; une vague dure surcout + fixe + taille × par_version ; au mur = vagues × cette durée ;
      machine = tranches × (surcout + fixe) + versions × par_version.
    ⑦ UNITÉ — secondes, versions, tranches, vagues.
    ⑧ POURQUOI — voir l'en-tête ⑧ : le fixe se paie par tranche ; le plan montre ce qu'il coûte.
    ⑨ CE QUI CLOCHE — les vagues sont supposées se suivre sans attente (relais, file de GitHub) ; la dernière vague
      peut être incomplète (comptée pleine : borne haute).
    ⑩ EFFET — —
    ⑪ TERMINAISON — rend la main, ou lève.
    [sort: non]
    """
    if versions < 1 or places < 1 or par_version <= 0 or budget <= fixe:
        raise ValueError("plan impossible : versions %s, places %s, par version %s s, budget %s s, fixe %s s"
                         % (versions, places, par_version, budget, fixe))
    vpt = int((budget - fixe) // par_version)
    if vpt < 1:
        raise ValueError("budget %s s : aucune version ne tient après le fixe de %s s" % (budget, fixe))
    n = max(-(-versions // vpt), min(places, versions))   # au moins une tranche par place : aucune machine oisive
    taille = -(-versions // n)
    vagues = -(-n // places)
    une_vague = surcout + fixe + taille * par_version
    machine = n * (surcout + fixe) + versions * par_version
    return {"versions_par_tranche": taille, "tranches": n, "vagues": vagues, "executions": n,
            "secondes_machine": round(machine), "secondes_au_mur": round(vagues * une_vague),
            "part_du_fixe": round(n * (surcout + fixe) / machine, 3)}


def emballer_les_series(octets):
    """Rend le texte ASCII qui transporte, compressés sans perte, les octets d'un fichier de séries quotidiennes.

    ① RÔLE — Faire tenir les séries d'une tranche dans la ligne JSON du bloc, sans perte et sans gonfler SORTIE.txt.
    ② CONTEXTE D'APPEL — `bloc_de_tranche` (machine) ; les épreuves de tests/EPREUVES_DE_DECOUPER_LA_MOULINETTE_….py.
    ③ ENTRÉE — `octets` : le contenu exact du fichier `…_SERIES_QUOTIDIENNES.csv` de la tranche (bytes).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un texte base64 (ASCII).
    [rend: 1]
    ⑥ TRAITEMENT — gzip niveau 9, date d'en-tête mise à 0 (mêmes octets → même texte, quelle que soit l'heure),
      puis base64 standard.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le volume : environ 46 Mo de séries par tranche prévus pour IND-001-RETEST en 8 tranches (preuve
      M1PREP_LIVRE.md du 02-12-2026), à transporter dans un SORTIE.txt poussé sur GitHub, qui refuse tout fichier de
      plus de 100 Mo ; les séries sont du texte très répétitif (identifiant de version et date à chaque ligne), que
      gzip réduit fortement (mesure en livraison). base64, parce que la ligne JSON doit rester du texte.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    return base64.b64encode(gzip.compress(octets, compresslevel=9, mtime=0)).decode("ascii")


def deballer_les_series(texte):
    """Rend les octets d'un fichier de séries transportés par `emballer_les_series` ; lève ValueError si illisibles.

    ① RÔLE — L'inverse exact de `emballer_les_series`, au centre.
    ② CONTEXTE D'APPEL — `lire_les_blocs` ; les épreuves.
    ③ ENTRÉE — `texte` : le champ « series_gz_b64 » d'un bloc.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : les octets (bytes).
    [rend: 1]
    ⑥ TRAITEMENT — base64 strict (`validate=True` : un caractère étranger refuse), puis gzip ; toute erreur de l'un ou
      de l'autre (texte coupé, corrompu) devient ValueError.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un bloc tronqué ou abîmé est REFUSÉ par `rassembler`, jamais reçu à moitié (R-734).
    ⑨ CE QUI CLOCHE — La taille décompressée n'est pas bornée : un bloc fabriqué exprès pour exploser à la
      décompression épuiserait la mémoire du centre ; les blocs viennent des machines de ce dépôt.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
    [sort: non]
    """
    try:
        return gzip.decompress(base64.b64decode(texte.encode("ascii"), validate=True))
    except (ValueError, OSError, EOFError, UnicodeEncodeError) as e:   # binascii.Error est une ValueError
        raise ValueError("séries illisibles (%s: %s)" % (type(e).__name__, e))


def bloc_de_tranche(ch, sid, essai, k, n, series_exigees):
    """Rend le texte du bloc qui transporte la tranche k/N jouée dans la chaîne `ch` ; lève V.Impossible si elle manque.

    ① RÔLE — Ce que la machine renvoie : la tranche, son empreinte, les témoins qui disent de QUELLE chaîne elle est,
      et les séries quotidiennes de la tranche (lot SERIESTR).
    ② CONTEXTE D'APPEL — `faire_une_tranche` (séries exigées) et `faire_une_tranche_d_essai` (séries non exigées),
      après le jeu réussi de la tranche.
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `sid`, `essai`, `k`, `n` ; `series_exigees` : vrai si la tranche a été
      jouée hors essai déclaré (JOUER écrit alors toujours ses séries à côté d'elle).
    ④ CONDITIONS D'ENTRÉE — le témoin « 2-tranche-k » est au journal.
    ⑤ SORTIE — UN texte : DEBUT_DU_BLOC, une ligne JSON, FIN_DU_BLOC.
    [rend: 1]
    ⑥ TRAITEMENT — le fichier de tranche lu en texte (`newline=""` : octets gardés) ; son empreinte doit être celle du
      journal (sinon Impossible) ; le fichier des séries à côté (`C.chemin_des_series_a_cote`) : présent → lu en
      octets, champs « series_gz_b64 » (`emballer_les_series`) et « series_sha256 » (sha256 des octets) ; absent et
      exigé → Impossible ; absent et non exigé → aucun champ de séries. JSON {strategie, essai, k, n, temoins:
      {étape: sha256} pour TEMOINS_COMPARES et la tranche, tranche: le texte, sha256, [series_gz_b64, series_sha256],
      [partie_jouee]}. « partie_jouee » (CONTRATS.CHAMP_DE_LA_PARTIE_JOUEE, 31-12-2026) : les bornes de la partie de réglage
      lues dans la sortie de JOUER (`E.partie_dite`), que l'étape ④ du centre passe au juge ; absentes, le champ manque.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — le circuit ne rapporte que la sortie (en-tête ⑨ ①) ; JSON pour que le texte (virgules,
      guillemets, sauts de ligne) passe sans échappement à la main. Les séries : sans elles l'assemblage du centre
      refuse (panne M1PREP du 02-12-2026 à 16h03, « séries des versions envoyées au juge absentes ») ; une machine
      qui ne les a pas alors qu'elle devrait les avoir s'arrête ICI, avant d'envoyer un bloc inutilisable.
    ⑨ CE QUI CLOCHE — en-tête ⑨ ⑤ et ⑨ ⑥.
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main, ou lève.
    [sort: non]
    """
    t = V.temoins(ch)
    cle = TEMOIN_DE_TRANCHE % k
    if cle not in t:
        raise V.Impossible("la tranche %d n'a pas de témoin au journal de %s" % (k, ch))
    f_tranche = os.path.join(ch, t[cle][0])
    with open(f_tranche, encoding="utf-8", newline="") as fh:
        texte = fh.read()
    if empreinte(texte) != t[cle][1]:
        raise V.Impossible("la tranche %d ne porte pas l'empreinte de son témoin" % k)
    temoins = {e: t[e][1] for e in TEMOINS_COMPARES if e in t}
    temoins[cle] = t[cle][1]
    corps = {"strategie": sid, "essai": essai, "k": k, "n": n, "temoins": temoins, "tranche": texte,
             "sha256": empreinte(texte)}
    partie = E.partie_dite(ch, k)
    if partie is not None:
        corps[C.CHAMP_DE_LA_PARTIE_JOUEE] = partie
    f_series = C.chemin_des_series_a_cote(f_tranche)
    if os.path.isfile(f_series):
        with open(f_series, "rb") as fh:
            octets = fh.read()
        corps["series_gz_b64"] = emballer_les_series(octets)
        corps["series_sha256"] = hashlib.sha256(octets).hexdigest()
    elif series_exigees:
        raise V.Impossible("la tranche %d n'a pas ses séries quotidiennes (%s) : JOUER les écrit hors essai déclaré "
                           "(lot SERIESK) ; sans elles, l'assemblage du centre refuse — aucun bloc" % (k, f_series))
    return "%s\n%s\n%s" % (DEBUT_DU_BLOC, json.dumps(corps, ensure_ascii=True, sort_keys=True), FIN_DU_BLOC)


def enchainer(copie, sid, essai, *args):
    """Lance une étape de l'enchaîneur dans la copie ; rend son code. Borné.

    ① RÔLE — Faire jouer les étapes par l'enchaîneur, qui garde l'ordre et écrit les témoins (A-919) — jamais ici.
    ② CONTEXTE D'APPEL — `faire_une_tranche`.
    ③ ENTRÉE — `copie`, `sid`, `essai` ; `*args` : l'étape et ses arguments.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le code de l'enchaîneur (124 au délai).
    [rend: 1]
    ⑥ TRAITEMENT — « python3 -B <ce dossier>/ENCHAINER_LA_MOULINETTE.py <copie> <S> <E> <étape…> », sortie
      affichée telle quelle. Délai : DELAI_D_UNE_ETAPE (au-dessus des délais propres de l'enchaîneur — DELAI_DE_JOUER
      pour JOUER, 300 s sinon : c'est lui qui coupe d'abord).
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — R-708 : l'enchaîneur VOISIN de ce programme — celui que `E` importe, donc
      celui de la version jouée quand ce programme est lancé depuis la copie (sur GitHub : <copie>/programmes/).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — celui de l'étape.
    ⑪ TERMINAISON — bornée.
    [sort: non]
    """
    try:
        p = subprocess.run([sys.executable, "-B", os.path.join(ICI, "ENCHAINER_LA_MOULINETTE.py"),
                            copie, sid, essai] + list(args), cwd=copie, capture_output=True, text=True, timeout=DELAI_D_UNE_ETAPE)
    except subprocess.TimeoutExpired:
        print("ÉTAPE %s : délai de %d s dépassé" % (" ".join(args), DELAI_D_UNE_ETAPE))
        return 124
    sys.stdout.write(p.stdout + p.stderr)
    return p.returncode


def faire_une_tranche(copie, sid, essai, k, n, maitre=False):
    """Le bout « machine » : ⓪ ① puis « jouer k N », et le bloc ; rend le code.

    ① RÔLE — Jouer UNE tranche sur une machine qui n'a que la copie, et en renvoyer la preuve.
    ② CONTEXTE D'APPEL — `main`, mode tranche.
    ③ ENTRÉE — `copie` (sans .git), `sid`, `essai`, `k`, `n` ; `maitre` : « --cours-du-maitre » passé à ⓪.
    ④ CONDITIONS D'ENTRÉE — la copie porte les réglages validés de la fiche ; aucune chaîne n'y est commencée, ou
      seulement ⓪ ① (reprise sur la même machine).
    ⑤ SORTIE — UNE valeur : 0 la tranche est jouée et son bloc écrit ; sinon le code de la première étape en échec.
      Lève V.Impossible si la tranche jouée n'a pas ses séries quotidiennes (`bloc_de_tranche`) : `main` rend 2.
    [rend: 1]
    ⑥ TRAITEMENT — preparer (sauf si « 0-proposition » est déjà au journal), decliner (de même), « jouer k N »,
      chacun par `enchainer` ; puis `bloc_de_tranche` affiché, séries EXIGÉES (la vraie chaîne joue hors essai
      déclaré : JOUER écrit les séries à côté de la tranche, lot SERIESK).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — ⓪ ① sont rejoués sur chaque machine (quelques secondes) : la machine ne reçoit que la
      copie ; « rassembler » vérifie au centre que ⓪ ① y ont donné les mêmes octets.
    ⑨ CE QUI CLOCHE — si ⓪ ① ne sont pas déterministes (ils devraient l'être : mêmes fichiers d'entrée), toutes les
      tranches sont refusées au centre — visible, jamais silencieux.
    ⑩ EFFET — écrit sous <copie>/CHAINE_<S>_<E>/ ; affiche.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    if os.path.lexists(os.path.join(copie, ".git")):
        print("ARRÊT (DECOUPER) : %s porte .git — la moulinette ne tourne que sur une copie (A-861) ; rien n'est lancé"
              % copie)
        return 2
    t = V.temoins(V.dossier(copie, sid, essai)) if os.path.isdir(V.dossier(copie, sid, essai)) else {}
    etapes = [] if E.FAITE["preparer"] in t else [["preparer"] + (["--cours-du-maitre"] if maitre else [])]
    etapes += [] if E.FAITE["decliner"] in t else [["decliner"]]
    for etape in etapes + [["jouer", str(k), str(n)]]:
        code = enchainer(copie, sid, essai, *etape)
        if code:
            print("TRANCHE %d/%d : l'étape %s a rendu %d — aucun bloc" % (k, n, etape[0], code))
            return code
    print(bloc_de_tranche(V.dossier(copie, sid, essai), sid, essai, k, n, series_exigees=True))
    return 0


# LA CHAÎNE D'ESSAI (lot TRANSPORT du plan R505, A-965, 27-11-2026). La fiche d'essai ESSAI-C5-2000-2026 (A-853, A-861,
# A-863) n'a qu'une version et JOUER refuse « --tranche= » avec « --essai-sans-regard » : elle ne passe pas par
# l'enchaîneur. Pour éprouver le TRANSPORT de bout en bout sur GitHub, elle est DÉCLINÉE ARTIFICIELLEMENT en N versions
# identiques (mêmes réglages, identifiants <fiche>-E01-0001 … -000N) : la tranche k du découpage en N (JOUER.tranche,
# taille ⌈N/N⌉ = 1) est la version k, jouée seule par la commande de l'essai déclaré. La chaîne porte les mêmes témoins
# que celle de l'enchaîneur (cours, réglages, proposition, combinatoire) : `rassembler` la reçoit sans rien savoir de
# l'essai. Ses fichiers : e0/FICHE_D_ESSAI.txt (la ligne de la fiche au registre de la copie, et l'empreinte du fichier
# des cours), e0/PROPOSITION_D_ESSAI.txt, e1/COMBINATOIRE_D_ESSAI_EN_<N>.csv, e2/combinatoire_<k>.csv (la version k).
TEXTE_DE_LA_PROPOSITION_D_ESSAI = ("proposition : aucune — fiche d'essai %s (A-853, A-861, A-863), déclinée "
                                   "artificiellement en N versions identiques par DECOUPER_LA_MOULINETTE (lot TRANSPORT, "
                                   "A-965) ; réglages = ceux de la fiche\n" % P.IDENTIFIANT)


def chaine_d_essai(copie, n):
    """Fait (ou relit) la chaîne d'essai déclinée en n versions dans la copie ; rend le dossier de la chaîne.

    ① RÔLE — Donner à la fiche d'essai une chaîne aux mêmes témoins que celle de l'enchaîneur, pour que le transport
      s'éprouve sur GitHub sans regard (commentaire ci-dessus).
    ② CONTEXTE D'APPEL — `faire_une_tranche_d_essai` (machine) ; `main`, mode preparer-essai (centre, avant
      `rassembler`) ; programmes/TRANSPORTER_LA_MOULINETTE.py (centre).
    ③ ENTRÉE — `copie` : une copie du dépôt sans .git ; `n` : le nombre de tranches (≥ 2).
    ④ CONDITIONS D'ENTRÉE — Celles de PREPARER_LA_MOULINETTE_D_ESSAI.preparer, si la chaîne n'existe pas encore.
    ⑤ SORTIE — UNE valeur : le dossier de la chaîne (V.dossier). Lève V.Impossible si une chaîne existe déjà avec
      une autre combinatoire (un autre n), ValueError ou OSError si la préparation tombe.
    [rend: 1]
    ⑥ TRAITEMENT — Chaîne déjà commencée (témoin « 1-decliner » au journal) : son fichier doit être
      e1/COMBINATOIRE_D_ESSAI_EN_<n>.csv, sinon Impossible ; rendue telle quelle (la garde des empreintes est celle de
      V.motifs, appelée par `rassembler` et par la tranche). Sinon : ① P.preparer(copie) (registre de la copie et
      combinatoire d'une version) ; ② E.ecrire_les_cours(ch, False) (les 20 ans, témoin « 0-cours-de-la-chaine ») ;
      ③ e0/FICHE_D_ESSAI.txt : l'en-tête et la ligne de la fiche d'essai du registre de la copie, puis « cours <chemin>
      sha256 <empreinte du fichier> » → témoin « 0-variables-validees » ; ④ e0/PROPOSITION_D_ESSAI.txt →
      « 0-proposition » ; ⑤ la combinatoire d'une version, répétée n fois, identifiants -0001 … -<n> sur 4 chiffres
      → « 1-decliner ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — TEMOINS_COMPARES : la machine et le centre doivent porter les mêmes octets ; tout est fabriqué depuis
      les fichiers de la copie, sans heure ni hasard, donc deux machines sur la même pointe donnent les mêmes
      empreintes. L'empreinte du fichier des cours entre dans le témoin des réglages : le témoin des cours de
      l'enchaîneur ne porte que le CHEMIN (deux contenus sous un même nom passeraient).
    ⑨ CE QUI CLOCHE — Les n versions sont IDENTIQUES : la chaîne d'essai éprouve le transport et l'accueil, pas un
      résultat ; elle n'est jamais triée ni jugée (aucun programme de la chaîne ne la lit après `rassembler`).
      L'assemblage de JOUER sur elle n'est pas éprouvé ici.
    ⑩ EFFET — Écrit dans la copie : registre, combinatoire d'essai (P.preparer), dossier de la chaîne.
    ⑪ TERMINAISON — Rend la main, ou lève.
    [sort: non]
    """
    ch = V.dossier(copie, P.IDENTIFIANT, P.ESSAI)
    nom_comb = "e1/COMBINATOIRE_D_ESSAI_EN_%d.csv" % n
    t = V.temoins(ch) if os.path.isdir(ch) else {}
    if E.FAITE["decliner"] in t:
        if t[E.FAITE["decliner"]][0] != nom_comb:
            raise V.Impossible("la chaîne d'essai de %s est déclinée en %s, pas en %d tranches"
                               % (copie, t[E.FAITE["decliner"]][0], n))
        return ch
    P.preparer(copie)
    os.makedirs(os.path.join(ch, "e0"))
    os.makedirs(os.path.join(ch, "e1"))
    E.ecrire_les_cours(ch, False)
    with open(os.path.join(copie, P.REGISTRE), encoding="utf-8-sig", newline="") as fh:
        lignes = list(csv.reader(fh))
    i_id = lignes[0].index("id")
    fiche = [r for r in lignes[1:] if len(r) > i_id and r[i_id] == P.IDENTIFIANT]
    if len(fiche) != 1:
        raise V.Impossible("la fiche d'essai est %d fois au registre de la copie" % len(fiche))
    sortie = io.StringIO()
    csv.writer(sortie, lineterminator="\n").writerows([lignes[0], fiche[0]])
    with open(os.path.join(copie, P.COURS_DES_VINGT_ANS), "rb") as fh:
        cours = hashlib.sha256(fh.read()).hexdigest()
    with open(os.path.join(ch, "e0", "FICHE_D_ESSAI.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(sortie.getvalue() + "cours %s sha256 %s\n" % (P.COURS_DES_VINGT_ANS, cours))
    V.temoigner(ch, "0-variables-validees", "e0/FICHE_D_ESSAI.txt")
    with open(os.path.join(ch, "e0", "PROPOSITION_D_ESSAI.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXTE_DE_LA_PROPOSITION_D_ESSAI)
    V.temoigner(ch, "0-proposition", "e0/PROPOSITION_D_ESSAI.txt")
    with open(os.path.join(copie, P.COMBINATOIRE), encoding="utf-8", newline="") as fh:
        une = list(csv.DictReader(fh))
    if len(une) != 1:
        raise V.Impossible("la combinatoire d'essai porte %d versions, une attendue" % len(une))
    with open(os.path.join(ch, nom_comb), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(une[0]), lineterminator="\n")
        w.writeheader()
        for k in range(n):
            w.writerow(dict(une[0], id_version="%s-%s-%04d" % (P.IDENTIFIANT, P.ESSAI, k + 1)))
    V.temoigner(ch, E.FAITE["decliner"], nom_comb)
    return ch


def faire_une_tranche_d_essai(copie, k, n):
    """Le bout « machine » de la chaîne d'essai : la version k jouée seule par l'essai déclaré, puis le bloc ; rend le code.

    ① RÔLE — Jouer UNE tranche de la fiche d'essai déclinée en n (commentaire de TEXTE_DE_LA_PROPOSITION_D_ESSAI) et en
      renvoyer la preuve, comme `faire_une_tranche` pour une vraie chaîne.
    ② CONTEXTE D'APPEL — `main`, mode tranche-essai ; sur GitHub, la famille « MoulEssai » de
      tests/LANCEMENT_DES_EPREUVES.json (circuit des épreuves longues, lot TRANSPORT).
    ③ ENTRÉE — `copie` (sans .git) ; `k`, `n` (0 ≤ k < n, n ≥ 2).
    ④ CONDITIONS D'ENTRÉE — Celles de `chaine_d_essai`.
    ⑤ SORTIE — UNE valeur : 0 la tranche est jouée et son bloc écrit ; 2 copie avec .git, ou n < 2 ; 1 refus de la
      garde, tranche déjà jouée, découpage mêlé, ou moulinette en échec (son code, s'il est non nul) ; 124 au délai.
    [rend: 1]
    ⑥ TRAITEMENT — .git refusé ; `chaine_d_essai` ; V.motifs (étapes ⓪ ① intactes) ; tranche déjà témoignée →
      refus ; V.decoupage_mele ; e2/combinatoire_<k>.csv = l'en-tête et la ligne de JOUER.tranche(combinatoire, k, n) ;
      la commande P.commande_de_jeu (option d'essai lue au contrat, CONTRATS_DES_FICHIERS) vers e2/tranche_<k>.csv,
      sortie gardée dans e2/sortie_<k>.txt, bornée à DELAI_DU_CHRONOMETRAGE ; code 0 → témoin « 2-tranche-k » et
      `bloc_de_tranche` affiché, séries NON exigées (l'essai déclaré n'en écrit pas : il ne va jamais au juge) ;
      sinon les six dernières lignes de la sortie (les erreurs) et le code.
    ⑦ UNITÉ — Secondes (délai).
    ⑧ POURQUOI — Le transport s'éprouve sur la seule fiche qui joue les 20 ans sans regard (A-853, A-863). Le découpage
      est celui de JOUER (R-708), pour que `rassembler` et sa garde (`V.decoupage_mele`) le reconnaissent.
    ⑨ CE QUI CLOCHE — La sortie de la moulinette n'est pas affichée quand elle réussit (elle porte les chiffres de
      l'essai ; le bloc porte de toute façon le fichier de résultats) : elle reste dans la copie. Le délai de
      DELAI_DU_CHRONOMETRAGE (30 min) vaut pour UNE version ; il n'est pas celui d'une vraie tranche.
    ⑩ EFFET — Écrit dans la copie (chaîne d'essai) ; affiche le bloc.
    ⑪ TERMINAISON — Rend la main ; la moulinette est bornée.
    [sort: non]
    """
    if os.path.lexists(os.path.join(copie, ".git")):
        print("ARRÊT (DECOUPER) : %s porte .git — la moulinette ne tourne que sur une copie (A-861) ; rien n'est lancé"
              % copie)
        return 2
    if n < 2:
        print("ARRÊT (DECOUPER) : une tranche d'essai exige au moins 2 tranches (lu %d)" % n)
        return 2
    ch = chaine_d_essai(copie, n)
    m = V.motifs(copie, P.IDENTIFIANT, P.ESSAI, E.EXIGEES["jouer"])
    if TEMOIN_DE_TRANCHE % k in V.temoins(ch):
        m.append("la tranche %d est déjà jouée" % k)
    m += V.decoupage_mele(ch, n)
    if m:
        print("REFUS de la tranche d'essai %d/%d :\n  %s" % (k, n, "\n  ".join(m)))
        return 1
    import JOUER_LES_VERSIONS as JOUER
    import CONTRATS_DES_FICHIERS as CE
    with open(os.path.join(ch, V.temoins(ch)[E.FAITE["decliner"]][0]), encoding="utf-8", newline="") as fh:
        lignes = list(csv.DictReader(fh))
    part = JOUER.tranche(lignes, k, n)
    os.makedirs(os.path.join(ch, "e2"), exist_ok=True)
    comb = os.path.join(ch, "e2", "combinatoire_%d.csv" % k)
    with open(comb, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(lignes[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(part)
    rel = "e2/tranche_%d.csv" % k
    commande = P.commande_de_jeu(copie, os.path.relpath(comb, copie), os.path.join(ch, rel),
                                 CE.OPTION_D_ESSAI_SANS_REGARD)
    try:
        p = subprocess.run(commande, cwd=copie, capture_output=True, text=True, timeout=DELAI_DU_CHRONOMETRAGE)
    except subprocess.TimeoutExpired:
        print("TRANCHE D'ESSAI %d/%d : délai de %d s dépassé — aucun bloc" % (k, n, DELAI_DU_CHRONOMETRAGE))
        return 124
    with open(os.path.join(ch, "e2", "sortie_%d.txt" % k), "w", encoding="utf-8") as fh:
        fh.write(p.stdout + p.stderr)
    if p.returncode:
        print("TRANCHE D'ESSAI %d/%d : la moulinette a rendu %d — aucun bloc\n%s" % (
            k, n, p.returncode, "\n".join("  " + l for l in (p.stdout + p.stderr).splitlines()[-6:])))
        return p.returncode
    V.temoigner(ch, TEMOIN_DE_TRANCHE % k, rel)
    print("TRANCHE D'ESSAI %d/%d : jouée (sortie de la moulinette gardée dans la copie, non affichée)" % (k, n))
    print(bloc_de_tranche(ch, P.IDENTIFIANT, P.ESSAI, k, n, series_exigees=False))
    return 0


def lire_la_strategie_a_jouer(racine):
    """Rend la stratégie que la famille générique « MoulGen » doit jouer, lue dans la copie ; lève ValueError sinon.

    ① RÔLE — Lire et valider LE fichier de données qui dit à une tranche générique quelle chaîne jouer, et en combien
      de tranches (A-1559) : la seule lecture de ce fichier (R-708), appelée par le mode « tranche-generique », par
      `chaine_de_la_commande` et par le lanceur.
    ② CONTEXTE D'APPEL — `main`, mode tranche-generique (sur une machine de GitHub) ; `chaine_de_la_commande` (centre,
      par TRANSPORTER_LA_MOULINETTE.recevoir) ; programmes/LANCER_UNE_STRATEGIE.py (lot B de la conception du
      19-12-2026) ; les épreuves. CONTRAT D'INTERFACE FIGÉ : ce nom et cette signature sont appelés par d'autres lots.
    ③ ENTRÉE — `racine` : la racine d'une copie du dépôt (texte, chemin).
    ④ CONDITIONS D'ENTRÉE — <racine>/C.STRATEGIE_A_JOUER (donnees/combinatoires/STRATEGIE_A_JOUER.json) existe, se lit
      en UTF-8, est un objet JSON aux champs EXACTEMENT C.CHAMPS_DE_LA_STRATEGIE_A_JOUER, chacun du type de
      C.TYPES_DE_LA_STRATEGIE_A_JOUER ; sinon ValueError.
    ⑤ SORTIE — UNE valeur : un dictionnaire {"strategie": texte non vide, "essai": texte non vide, "tranches": entier
      ≥ 1, "cours_du_maitre": booléen}. Lève ValueError, message nommant le fichier et le défaut : fichier absent,
      illisible, JSON invalide, pas un objet, champ manquant, champ hors contrat, mauvais type, texte vide ou portant
      « / », « \\ » ou commençant par « . », tranches < 1.
    [rend: 1]
    ⑥ TRAITEMENT — ① chemin = racine + C.STRATEGIE_A_JOUER ; ② lecture et json.loads (FileNotFoundError, OSError,
      UnicodeDecodeError, JSONDecodeError → ValueError) ; ③ objet ; ④ champs manquants, puis champs hors contrat ;
      ⑤ chaque type : bool pour bool, int sans bool pour int, str non vide sans séparateur de chemin pour str ;
      ⑥ tranches ≥ 1 ; ⑦ rendu dans l'ordre du contrat.
    ⑦ UNITÉ — « tranches » : nombre de tranches du découpage.
    ⑧ POURQUOI — La table des épreuves longues n'admet que des arguments figés et est pleine (A-1559, conception du
      19-12-2026 §2) : une famille unique lit la stratégie dans la branche jouée. Un champ faux doit arrêter la machine
      (R-734), jamais jouer une autre chaîne : un booléen pris pour un entier (True = 1) ou une stratégie « ../x »
      (qui sortirait du dossier CHAINE_<S>_<E>) sont refusés pour cela. Un champ en trop (« cours_du_maître »
      accentué, par exemple) est refusé plutôt qu'ignoré : il dit une intention que le programme ne lirait pas.
    ⑨ CE QUI CLOCHE — L'existence de la stratégie au registre de la copie n'est PAS contrôlée ici : c'est l'enchaîneur
      (⓪ preparer) qui la refuse s'il ne la trouve pas. La borne haute de « tranches » (le N de la table) n'est pas
      connue ici : `main` la compare.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
    [sort: non]
    """
    chemin = os.path.join(racine, C.STRATEGIE_A_JOUER)
    try:
        with open(chemin, encoding="utf-8") as fh:
            d = json.loads(fh.read())
    except FileNotFoundError:
        raise ValueError("%s absent : la famille générique ne sait pas quelle stratégie jouer (A-1559)" % chemin)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
        raise ValueError("%s illisible : %s: %s" % (chemin, type(e).__name__, e))
    if not isinstance(d, dict):
        raise ValueError("%s : un objet JSON est attendu, lu %s" % (chemin, type(d).__name__))
    manquent = [c for c in C.CHAMPS_DE_LA_STRATEGIE_A_JOUER if c not in d]
    if manquent:
        raise ValueError("%s : champ(s) manquant(s) %s (contrat : %s)" % (
            chemin, ", ".join(manquent), ", ".join(C.CHAMPS_DE_LA_STRATEGIE_A_JOUER)))
    hors = sorted(c for c in d if c not in C.CHAMPS_DE_LA_STRATEGIE_A_JOUER)
    if hors:
        raise ValueError("%s : champ(s) hors contrat %s (contrat : %s)" % (
            chemin, ", ".join(hors), ", ".join(C.CHAMPS_DE_LA_STRATEGIE_A_JOUER)))
    for c in C.CHAMPS_DE_LA_STRATEGIE_A_JOUER:
        t, v = C.TYPES_DE_LA_STRATEGIE_A_JOUER[c], d[c]
        bon = isinstance(v, t) and (t is bool or not isinstance(v, bool))
        if bon and t is str:
            bon = bool(v.strip()) and "/" not in v and "\\" not in v and not v.startswith(".")
        if not bon:
            raise ValueError("%s : champ « %s » : %s attendu%s, lu %r" % (
                chemin, c, t.__name__, " non vide, sans « / », « \\ » ni « . » de tête" if t is str else "", v))
    if d["tranches"] < 1:   # 1 depuis le 25-12-2026 (A-1656) : une grille d'un seul réglage se joue en une tranche
        raise ValueError("%s : « tranches » doit valoir au moins 1, lu %d" % (chemin, d["tranches"]))
    return {c: d[c] for c in C.CHAMPS_DE_LA_STRATEGIE_A_JOUER}


def chaine_de_la_commande(arguments, racine=None):
    """Rend (stratégie, essai) de la chaîne qu'une commande de tranche joue ; lève ValueError si ce n'en est pas une.

    ① RÔLE — Dire au centre (programmes/TRANSPORTER_LA_MOULINETTE.py) dans quelle chaîne recevoir les tranches d'une
      famille de la table, sans recopier la forme des commandes de ce programme (R-708).
    ② CONTEXTE D'APPEL — TRANSPORTER_LA_MOULINETTE (recevoir) ; les épreuves.
    ③ ENTRÉE — `arguments` : les arguments d'une famille de tests/LANCEMENT_DES_EPREUVES.json (avec « {k} », « {n} »
      remplacés ou non) ; `racine` : la racine de la copie où lire C.STRATEGIE_A_JOUER, exigée pour la forme
      « tranche-generique » seulement (None par défaut : les appels d'avant le 19-12-2026 restent valides).
    ④ CONDITIONS D'ENTRÉE — Forme « tranche-generique » : `racine` donnée et son fichier lisible
      (`lire_la_strategie_a_jouer`).
    ⑤ SORTIE — DEUX valeurs : l'identifiant de la stratégie, l'essai.
    [rend: 2]
    ⑥ TRAITEMENT — « tranche-essai {copie} k n » → (P.IDENTIFIANT, P.ESSAI) ; « tranche {copie} S E k n
      [--cours-du-maitre] » → (S, E) ; « tranche-generique {copie} k n » → (strategie, essai) de
      `lire_la_strategie_a_jouer(racine)`, ValueError si `racine` est None ; tout autre forme → ValueError.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir ①. La forme générique ne porte pas la chaîne dans ses arguments (A-1559) : le centre la lit
      dans le MÊME fichier que les machines, par la même fonction (R-708).
    ⑨ CE QUI CLOCHE — Pour la forme générique, le centre lit le fichier de SA copie : si la branche jouée en portait
      un autre, les blocs reçus seraient d'une autre chaîne — `rassembler` les refuse alors (stratégie, essai et n
      comparés), visiblement.
    ⑩ EFFET — Forme générique : lit un fichier. Sinon aucun.
    ⑪ TERMINAISON — Rend la main, ou lève.
    [sort: non]
    """
    a = list(arguments)
    if len(a) == 4 and a[0] == COMMANDE_GENERIQUE:
        if racine is None:
            raise ValueError("commande « tranche-generique » : la racine de la copie est exigée pour lire %s"
                             % C.STRATEGIE_A_JOUER)
        s = lire_la_strategie_a_jouer(racine)
        return s["strategie"], s["essai"]
    if len(a) == 4 and a[0] == "tranche-essai":
        return P.IDENTIFIANT, P.ESSAI
    if len(a) in (6, 7) and a[0] == "tranche" and (len(a) == 6 or a[6] == "--cours-du-maitre"):
        return a[2], a[3]
    raise ValueError("commande de tranche inconnue : %r" % a[:2])


def lire_les_blocs(chemins):
    """Rend la liste des blocs lus dans les fichiers, chacun vérifié en lui-même ; lève ValueError sinon.

    ① RÔLE — Ne rien accepter d'illisible, de tronqué, ou dont le contenu ne porte pas son empreinte.
    ② CONTEXTE D'APPEL — `rassembler`.
    ③ ENTRÉE — `chemins` : des fichiers de sortie.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE liste de dictionnaires (le JSON du bloc, plus « source », et « series » : les octets des séries
      quotidiennes, ou None si le bloc n'en porte pas ; le champ compressé est retiré, une fois lu).
    [rend: 1]
    ⑥ TRAITEMENT — entre chaque DEBUT_DU_BLOC et le FIN_DU_BLOC suivant, une ligne JSON ; champs exigés ; k et n
      entiers, 0 ≤ k < n ; empreinte du texte = sha256 = témoin de la tranche. Un début sans fin → refus. Séries
      (lot SERIESTR) : « series_gz_b64 » et « series_sha256 » vont ensemble (l'un sans l'autre → refus), sont des
      textes, se décompressent (`deballer_les_series`) et leurs octets portent « series_sha256 » (sinon refus).
      « partie_jouee », si elle est là : bien formée (`E.partie_bien_formee`), sinon refus.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — une sortie coupée au délai (code 124) peut porter un bloc tronqué ; des séries abîmées en route
      fausseraient k (A-1082) sans que l'assemblage, qui ne contrôle que leur forme, le voie.
    ⑨ CE QUI CLOCHE — Un bloc sans aucun champ de séries est accepté ici (la chaîne d'essai n'en a pas) : pour une
      vraie chaîne, c'est l'assemblage qui le refuse, et `rassembler` l'annonce.
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main, ou lève.
    [sort: non]
    """
    blocs = []
    for chemin in chemins:
        with open(chemin, encoding="utf-8") as fh:
            lignes = fh.read().split("\n")
        i = 0
        while i < len(lignes):
            if lignes[i].strip() == DEBUT_DU_BLOC:
                if i + 2 >= len(lignes) or lignes[i + 2].strip() != FIN_DU_BLOC:
                    raise ValueError("%s : bloc de tranche tronqué (ligne %d)" % (chemin, i + 1))
                b = json.loads(lignes[i + 1])
                if not isinstance(b, dict) or not isinstance(b.get("temoins"), dict) or not all(
                        isinstance(b.get(c), str) for c in ("strategie", "essai", "tranche", "sha256")):
                    raise ValueError("%s : bloc mal formé (ligne %d)" % (chemin, i + 2))
                if not (isinstance(b["k"], int) and isinstance(b["n"], int) and 0 <= b["k"] < b["n"]):
                    raise ValueError("%s : tranche %r/%r hors découpage" % (chemin, b["k"], b["n"]))
                if empreinte(b["tranche"]) != b["sha256"] or b["temoins"].get(TEMOIN_DE_TRANCHE % b["k"]) != b["sha256"]:
                    raise ValueError("%s : la tranche %d ne porte pas son empreinte" % (chemin, b["k"]))
                b["series"] = None
                if "series_gz_b64" in b or "series_sha256" in b:
                    if not (isinstance(b.get("series_gz_b64"), str) and isinstance(b.get("series_sha256"), str)):
                        raise ValueError("%s : séries de la tranche %d mal formées (les deux champs, en texte)"
                                         % (chemin, b["k"]))
                    try:
                        octets = deballer_les_series(b.pop("series_gz_b64"))
                    except ValueError as e:
                        raise ValueError("%s : tranche %d : %s" % (chemin, b["k"], e))
                    if hashlib.sha256(octets).hexdigest() != b["series_sha256"]:
                        raise ValueError("%s : les séries de la tranche %d ne portent pas leur empreinte" % (chemin, b["k"]))
                    b["series"] = octets
                if C.CHAMP_DE_LA_PARTIE_JOUEE in b:
                    try:
                        E.partie_bien_formee(b[C.CHAMP_DE_LA_PARTIE_JOUEE])
                    except ValueError as e:
                        raise ValueError("%s : tranche %d : %s" % (chemin, b["k"], e))
                b["source"] = chemin
                blocs.append(b)
                i += 3
            else:
                i += 1
    return blocs


def rassembler(racine, sid, essai, n, chemins):
    """Le bout « centre » : reçoit les blocs dans la chaîne locale ; rend (code, tranches manquantes).

    ① RÔLE — Recevoir les tranches jouées ailleurs comme si l'enchaîneur les avait jouées ici, mais seulement si elles
      sont de CETTE chaîne, et dire ce qui manque.
    ② CONTEXTE D'APPEL — `main`, mode rassembler, après le rapatriement des sorties.
    ③ ENTRÉE — `racine` (copie sans .git, où ⓪ ① ont été faits par l'enchaîneur), `sid`, `essai`, `n`, `chemins`.
    ④ CONDITIONS D'ENTRÉE — la garde de l'étape jouer passe (`V.motifs` avec E.EXIGEES["jouer"]) et le découpage en n
      ne mêle rien (`V.decoupage_mele`).
    ⑤ SORTIE — DEUX valeurs : 0 toutes les tranches sont là · 1 refus (rien n'est écrit) · 3 reçues, mais il en manque ;
      la liste des k manquants.
    [rend: 2]
    ⑥ TRAITEMENT — TOUT est vérifié AVANT d'écrire : ① garde et découpage ; ② `lire_les_blocs` (un bloc illisible :
      refus, code 1) ; ③ chaque bloc : même
      stratégie, même essai, même n, et chaque témoin de TEMOINS_COMPARES égal à celui du journal local ; ④ deux blocs
      d'un même k : refus s'ils diffèrent (tranche OU séries), un seul gardé s'ils sont identiques ; ⑤ un k déjà
      témoigné ici : ignoré s'il a la même empreinte (une reprise qui renvoie tout), refus sinon ; ⑥ (lot SERIESTR)
      les séries : un fichier de séries déjà présent à côté de la tranche locale doit avoir les octets du bloc, sinon
      refus ; ⑦ (31-12-2026) une seule partie de réglage jouée parmi les blocs qui la portent et les tranches déjà là, sinon
      refus. Puis, pour chaque k, dans l'ordre : cette partie, écrite dans e2/partie_jouee_<k>.txt pour l'étape ④ ; les séries du bloc écrites à côté de la tranche si elles n'y sont
      pas (fichier créé, jamais écrasé — y compris pour un k déjà reçu sans elles : la REPRISE complète ce qu'un
      centre d'avant ce lot a reçu sans séries) ; pour un k neuf, e2/tranche_k.csv créé (jamais écrasé) aux octets
      du bloc, puis `V.temoigner(ch, "2-tranche-k", …)`. Enfin les tranches reçues qui n'ont pas de séries sont
      nommées (« SANS SÉRIES »).
    ⑦ UNITÉ — tranches.
    ⑧ POURQUOI — A-919 (une étape n'existe que par son témoin) ; A-1076 (une tranche jouée sur d'autres cours ne
      s'assemble pas : l'empreinte du témoin des cours est comparée ici, et l'assemblage de JOUER compare encore la
      colonne cours_joues) ; reprise : une tranche tombée est simplement absente, et rejouée. Les séries : sans
      elles l'assemblage refuse (panne trouvée par l'agent M1PREP le 02-12-2026 à 16h03) ; elles sont écrites AVANT
      la tranche et son témoin, pour qu'un arrêt entre les deux laisse une tranche absente (rejouée), jamais une
      tranche témoignée sans séries.
    ⑨ CE QUI CLOCHE — en-tête ⑨ ④ et ⑨ ⑥. Le témoin est écrit par CE programme (par la fonction de l'enchaîneur,
      V.temoigner), pas par l'enchaîneur : l'enchaîneur ne sait pas recevoir une tranche jouée ailleurs. Une tranche
      sans séries ne change pas le code rendu (la chaîne d'essai n'en a jamais) : elle est nommée, et l'assemblage la
      refuse.
    ⑩ EFFET — écrit e2/tranche_<k>.csv, e2/tranche_<k>_SERIES_QUOTIDIENNES.csv, e2/partie_jouee_<k>.txt et le journal.
    ⑪ TERMINAISON — rend la main ; lève V.Impossible ou ValueError
      (convertis en 2 par `main`).
    [sort: non]
    """
    ch = V.dossier(racine, sid, essai)
    m = V.motifs(racine, sid, essai, E.EXIGEES["jouer"]) + V.decoupage_mele(ch, n)
    if m:
        print("REFUS — la chaîne locale ne peut pas recevoir de tranche :\n  %s" % "\n  ".join(m))
        return 1, []
    local = V.temoins(ch)
    refus, recus = [], {}

    def series_de(k):
        """Rend le chemin, au centre, du fichier des séries de la tranche k (à côté de son fichier de tranche).

        ① RÔLE — Nommer les séries d'une tranche du centre par LA fonction du contrat (R-708).
        ② CONTEXTE D'APPEL — `rassembler`, pour chaque bloc et chaque tranche reçue.
        ③ ENTRÉE — `k` : le numéro de tranche.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : un chemin absolu.
        [rend: 1]
        ⑥ TRAITEMENT — le fichier de tranche du journal local si k y est (`local`), sinon e2/tranche_<k>.csv (celui que
          `rassembler` écrira) ; puis `C.chemin_des_series_a_cote`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — l'assemblage lit les séries à côté du fichier de tranche témoigné : c'est là qu'elles doivent être.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
        [sort: non]
        """
        cle = TEMOIN_DE_TRANCHE % k
        rel = local[cle][0] if cle in local else "e2/tranche_%d.csv" % k
        return C.chemin_des_series_a_cote(os.path.join(ch, rel))
    try:
        blocs = lire_les_blocs(chemins)
    except ValueError as e:   # un bloc tronqué, mal formé ou qui ne porte pas son empreinte est REFUSÉ, pas « impossible »
        print("REFUS — rien n'est écrit :\n  %s" % e)
        return 1, []
    for b in blocs:
        ou = "%s (tranche %s)" % (b["source"], b["k"])
        if (b["strategie"], b["essai"], b["n"]) != (sid, essai, n):
            refus.append("%s : bloc de %s %s en %s tranches, attendu %s %s en %d" % (ou, b["strategie"], b["essai"],
                                                                                     b["n"], sid, essai, n))
            continue
        for e in TEMOINS_COMPARES:
            if e not in local or b["temoins"].get(e) != local[e][1]:
                refus.append("%s : témoin %s différent de la chaîne locale — tranche d'une autre chaîne" % (ou, e))
        cle = TEMOIN_DE_TRANCHE % b["k"]
        if cle in local and local[cle][1] != b["sha256"]:
            refus.append("%s : la tranche %d est déjà reçue avec une autre empreinte" % (ou, b["k"]))
        if b["k"] in recus and (recus[b["k"]]["sha256"], recus[b["k"]]["series_sha256"]) != (
                b["sha256"], b.get("series_sha256")):
            refus.append("%s : deux blocs différents pour la tranche %d" % (ou, b["k"]))
        b.setdefault("series_sha256", None)
        recus.setdefault(b["k"], b)
        # LES SÉRIES DÉJÀ PRÉSENTES AU CENTRE (lot SERIESTR) : jamais écrasées ; elles doivent être celles du bloc.
        f_s = series_de(b["k"])
        if b["series"] is not None and os.path.isfile(f_s):
            with open(f_s, "rb") as fh:
                if hashlib.sha256(fh.read()).hexdigest() != b["series_sha256"]:
                    refus.append("%s : les séries de la tranche %d sont déjà au centre avec d'autres octets (%s)"
                                 % (ou, b["k"], f_s))
    # LA PARTIE DE RÉGLAGE JOUÉE (31-12-2026) : la même pour tous les blocs reçus et pour les tranches déjà là
    parties = {b[C.CHAMP_DE_LA_PARTIE_JOUEE] for b in blocs if C.CHAMP_DE_LA_PARTIE_JOUEE in b}
    try:
        parties |= {E.partie_dite(ch, k) for k in range(n) if TEMOIN_DE_TRANCHE % k in local} - {None}
    except ValueError as e:
        refus.append(str(e))
    if len(parties) > 1:
        refus.append("les tranches n'ont pas joué la même partie de réglage : %s" % " ; ".join(sorted(parties)))
    if refus:
        print("REFUS — rien n'est écrit :\n  %s" % "\n  ".join(refus))
        return 1, []
    os.makedirs(os.path.join(ch, "e2"), exist_ok=True)
    for k in sorted(recus):
        b, cle = recus[k], TEMOIN_DE_TRANCHE % k
        if C.CHAMP_DE_LA_PARTIE_JOUEE in b and E.partie_dite(ch, k) is None:   # AVANT le témoin de la tranche, comme les séries
            f_p = os.path.join(ch, "e2", C.FICHIER_DE_LA_PARTIE_RECUE % k)
            with open(f_p + ".en_cours", "w", encoding="utf-8") as fh:   # à côté, puis renommé : une coupure se reprend
                fh.write("%s%s\n" % (C.LIGNE_DE_LA_PARTIE_JOUEE, b[C.CHAMP_DE_LA_PARTIE_JOUEE]))
            os.replace(f_p + ".en_cours", f_p)
        f_s = series_de(k)
        ajout = ""
        if b["series"] is not None and not os.path.isfile(f_s):
            with open(f_s, "xb") as fh:   # AVANT la tranche et son témoin (⑧)
                fh.write(b["series"])
            ajout = " · séries : %d octets" % len(b["series"])
        if cle in local:
            if ajout:
                print("SÉRIES COMPLÉTÉES : tranche %d/%d déjà reçue (%s)%s" % (k, n, b["source"], ajout))
            continue
        rel = "e2/tranche_%d.csv" % k
        with open(os.path.join(ch, rel), "x", encoding="utf-8", newline="") as fh:
            fh.write(b["tranche"])
        V.temoigner(ch, cle, rel)
        print("REÇUE : tranche %d/%d (%s)%s" % (k, n, b["source"], ajout or " · SANS SÉRIES dans le bloc"))
    t = V.temoins(ch)
    sans = [k for k in range(n) if TEMOIN_DE_TRANCHE % k in t and not os.path.isfile(series_de(k))]
    if sans:
        print("SANS SÉRIES QUOTIDIENNES : tranche(s) %s — l'assemblage les refusera (lot SERIESK) ; une chaîne d'essai "
              "n'en a jamais" % " ".join(str(k) for k in sans))
    manquent = [k for k in range(n) if TEMOIN_DE_TRANCHE % k not in t]
    if manquent:
        print("À REJOUER : %s (sur %d)" % (" ".join(str(k) for k in manquent), n))
        return 3, manquent
    print("TOUTES LES TRANCHES SONT LÀ : %d — l'assemblage est « ENCHAINER_LA_MOULINETTE.py … assembler »" % n)
    return 0, []


def entier(texte, nom, minimum):
    """Rend int(texte) si c'est un entier ASCII ≥ minimum, sinon lève ValueError.

    ① RÔLE — Lire un argument entier de la ligne de commande.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `texte` : l'argument ; `nom` : son nom, pour le message ; `minimum` : la plus petite valeur permise.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : l'entier.
    [rend: 1]
    ⑥ TRAITEMENT — Chiffres ASCII seuls, sans zéro de tête (comme l'enchaîneur, L-10 du RELU Cowork du 25-11-2026).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un argument faux arrête, jamais une valeur devinée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève.
    [sort: non]
    """
    if not (texte.isascii() and texte.isdigit() and texte == str(int(texte)) and int(texte) >= minimum):
        raise ValueError("%s : entier ≥ %d attendu, lu %r" % (nom, minimum, texte))
    return int(texte)


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — aiguiller vers le mode.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` (voir USAGE).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : voir l'en-tête ⑤.
    [rend: 1]
    ⑥ TRAITEMENT — ⓪ la forme du témoin de tranche est vérifiée contre l'enchaîneur (`E.faire` doit l'écrire telle
      quelle : son texte porte « "2-tranche-%s" % k ») · ① le mode et ses arguments · ② le mode · ③ ValueError,
      OSError, V.Impossible → 2. Mode « tranche-generique » (A-1559, 19-12-2026) : k < N de la table (sinon 2) ;
      `lire_la_strategie_a_jouer(copie)` (fichier faux → 2) ; N du fichier > N de la table → 2 ; k ≥ N du fichier →
      CODE_HORS_DU_DECOUPAGE sans bloc ; sinon `faire_une_tranche(copie, S, E, k, N du fichier,
      maitre=cours_du_maitre)`, le chemin même du mode « tranche ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734. Le mode générique : la table n'admet que des arguments figés et la stratégie vient d'un
      fichier de la branche jouée (conception du 19-12-2026 §2.3 : le N de la table, 64, n'est qu'une capacité).
    ⑨ CE QUI CLOCHE — ⓪ est une recherche de texte dans l'enchaîneur : elle ne prouve
      que la présence de la forme.
    ⑩ EFFET — celui du mode.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    import inspect
    if '"2-tranche-%s" % k' not in inspect.getsource(E.faire):
        print("CONTRÔLE IMPOSSIBLE (R-734) : l'enchaîneur n'écrit plus le témoin de tranche « 2-tranche-<k> »")
        return 2
    try:
        mode, a = (argv[1] if len(argv) > 1 else ""), argv[2:]
        if mode == "chronometrer" and len(a) == 1:
            print(LIGNE_D_IDENTITE % (P.IDENTIFIANT, P.ESSAI), flush=True)   # la mesure dit ce qu'elle mesure (B1)
            code, vus = chronometrer(os.path.abspath(a[0]))
            fixe, pv, d = couts(vus)
            print("CHRONO total=%.1f · " % d["total"] + " · ".join("%s=%.1f s" % (k, v) for k, v in d.items()
                                                                if k != "total") + " · code de l'essai %d" % code)
            return code
        if mode == "planifier" and len(a) == 5:
            fixe, pv, d = couts(lire_un_chronometrage(a[0]))
            p = planifier(entier(a[1], "versions", 1), fixe, pv, float(a[2]), entier(a[3], "places", 1), float(a[4]))
            print("MESURE LUE (%s) : fixe %.1f s · par version %.1f s · lecture %.1f s · calibrage %.1f s · un jeu %.1f s"
                  % (a[0], fixe, pv, d["lecture"], d["calibrage"], d["un_jeu"]))
            print("PLAN : " + " · ".join("%s=%s" % kv for kv in p.items()))
            return 0
        if mode == "tranche" and len(a) in (5, 6) and (len(a) == 5 or a[5] == "--cours-du-maitre"):
            k, n = entier(a[3], "k", 0), entier(a[4], "N", 1)
            if k >= n:
                raise ValueError("k = %d hors du découpage en %d" % (k, n))
            return faire_une_tranche(os.path.abspath(a[0]), a[1], a[2], k, n, maitre=len(a) == 6)
        if mode == COMMANDE_GENERIQUE and len(a) == 3:
            # LA FAMILLE GÉNÉRIQUE « MoulGen » (A-1559, 19-12-2026) : le N de la table est une CAPACITÉ, le N du
            # découpage vient du fichier ; la tranche se joue par le MÊME chemin que « tranche » (R-708).
            copie = os.path.abspath(a[0])
            k, n_table = entier(a[1], "k", 0), entier(a[2], "N de la table", 2)
            if k >= n_table:
                raise ValueError("k = %d hors de la capacité de la table (%d)" % (k, n_table))
            s = lire_la_strategie_a_jouer(copie)
            if s["tranches"] > n_table:
                print("CONTRÔLE IMPOSSIBLE (R-734) : %s demande %d tranches, la table n'en porte que %d — rien n'est joué"
                      % (C.STRATEGIE_A_JOUER, s["tranches"], n_table))
                return 2
            if k >= s["tranches"]:
                print("TRANCHE GÉNÉRIQUE %d HORS DU DÉCOUPAGE : %s %s se joue en %d tranches (%s) — rien n'est joué, "
                      "aucun bloc" % (k, s["strategie"], s["essai"], s["tranches"], C.STRATEGIE_A_JOUER))
                return CODE_HORS_DU_DECOUPAGE
            return faire_une_tranche(copie, s["strategie"], s["essai"], k, s["tranches"], maitre=s["cours_du_maitre"])
        if mode == "tranche-essai" and len(a) == 3:
            k, n = entier(a[1], "k", 0), entier(a[2], "N", 1)
            if k >= n:
                raise ValueError("k = %d hors du découpage en %d" % (k, n))
            return faire_une_tranche_d_essai(os.path.abspath(a[0]), k, n)
        if mode == "preparer-essai" and len(a) == 2:
            racine = os.path.abspath(a[0])
            if os.path.lexists(os.path.join(racine, ".git")):
                print("ARRÊT : %s porte .git (A-861)" % racine)
                return 2
            ch = chaine_d_essai(racine, entier(a[1], "N", 2))
            print("CHAÎNE D'ESSAI PRÊTE : %s · " % ch + " · ".join(
                "%s %s…" % (e, h[:12]) for e, (_f, h) in sorted(V.temoins(ch).items())))
            return 0
        if mode == "rassembler" and len(a) >= 5:
            racine = os.path.abspath(a[0])
            if os.path.lexists(os.path.join(racine, ".git")):
                print("ARRÊT : %s porte .git (A-861)" % racine)
                return 2
            return rassembler(racine, a[1], a[2], entier(a[3], "N", 1), a[4:])[0]
        print(__doc__.split("① RÔLE")[0])
        return 2
    except (ValueError, OSError, V.Impossible) as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
