#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DECLINER_LES_STRATEGIES.py — Mer 07-10-2026 (Paris)
DÉCIDÉ · outil · Rôle : fabriquer toutes les versions figées d'une stratégie à partir des réglages validés.
Quand l'appeler : à la main, après que Jean-Luc a validé le tableau VARIABLES_DE_DECLINAISON_<STRATÉGIE>_<ESSAI>.

USAGE
    python3 DECLINER_LES_STRATEGIES.py <registre> <tableau_des_variables> <dossier_sortie>
    exemple :
    python3 programmes/DECLINER_LES_STRATEGIES.py donnees/cac40_strategies.csv \
        donnees/combinatoires/VARIABLES_DE_DECLINAISON_C5E10-OBS-V1_E01.csv donnees/combinatoires

CE QUE CE PROGRAMME EST DANS LA CHAÎNE (action A-541 du BACKLOG)
    ⓪ PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES propose les réglages ; Jean-Luc valide ;
    ① CE PROGRAMME croise ces réglages en versions figées ; ② jouer les rejoue ;
    ③ TRIER_LES_VARIANTES écarte les plus faibles ; ④ juger examine le reste ; Jean-Luc décide.

① RÔLE — Transformer un ensemble de possibilités (pour chaque réglage, plusieurs
  valeurs à essayer) en une liste de versions entièrement figées, une par ligne,
  chaque réglage n'ayant plus qu'une valeur. Chaque version reçoit un identifiant
  unique : stratégie, essai, numéro — par exemple `C5E10-OBS-V1-E01-0003`
  (décision de Jean-Luc du 07-10-2026 à 17h59). Ce programme ne calcule aucun gain.
  COMMENT UNE VERSION SE JOUE ENSUITE : une version ne porte que les réglages qui
  varient. Pour la jouer, on prend la fiche d'origine au registre des stratégies
  (colonne `strategie` = son identifiant) et on y remplace les cases `tp`, `sl`,
  `horizon` et `univers` par celles de la version ; le reste de la fiche
  (indicateurs, période) est inchangé. La fiche ne nomme pas son programme de
  signal : tant qu'A-542 n'est pas faite, il faut y poser
  `_fonction_signal = signaux_c5etendu10`, comme le fait `main` du juge des
  stratégies, sans quoi `jouer` s'arrête sur « le module de signal n'expose pas
  'signaux' » (relevé à la relecture du 07-10-2026). C'est le travail de l'étape ②,
  faite depuis le 08-10-2026 par `programmes/JOUER_LES_VERSIONS.py`.
  Mesuré le 07-10-2026, deux fois et par deux chemins (le relecteur en appelant
  `jouer`, le Chat en lançant `python3 programmes/JUGE_DES_STRATEGIES.py .` sur
  une copie du dépôt dont le registre ne portait que la version fusionnée) : la
  version C5E10-OBS-V1-E01-0562, identique à la fiche, rend 100 opérations,
  61,0 % de réussite et +125 842,31 €, exactement comme la fiche d'origine.
  Le 08-10-2026, la grille élargie par Jean-Luc porte le numéro de cette
  version à C5E10-OBS-V1-E01-0914, avec le même résultat.
② CONTEXTE D'APPEL — À la main, par le Chat, après la validation de Jean-Luc.
  Aucune tâche automatique ne l'appelle. `programmes/EPREUVES_DE_LA_DECLINAISON.py`
  l'appelle pour l'éprouver.
③ ENTRÉE — La ligne de commande, trois arguments obligatoires :
  `<registre>` : le registre des stratégies, pour confronter le tableau à la
  fiche d'origine et au référentiel des valeurs rangé à côté ;
  `<tableau_des_variables>` : un fichier écrit par
  PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES, puis validé ;
  `<dossier_sortie>` : le dossier où écrire la combinatoire.
④ CONDITIONS D'ENTRÉE — Toutes les lignes portent la même stratégie (lettres,
  chiffres, point, tiret, tiret bas) et le même essai (E01 à E99). Chaque
  paramètre apparaît une fois et appartient à la liste connue. `tp`, `sl`,
  `horizon` et `univers` sont présents et JOUABLES ; les réglages du signal écrits en
  dur (CMF, CCI) sont NON jouables ; ceux que la fiche nomme varient par des lignes
  « signal.<nom> » (A-542, 25-12-2026 : `refus_du_signal`) ; le moment d'achat (`entree`) et
  les filtres (`filtres`), s'ils figurent au tableau, sont NON jouables tant
  qu'A-546 ⑤ ⑥ n'est pas faite, et portent exactement la valeur du registre. Une
  ligne NON ne porte aucune valeur à essayer. La colonne `jouable` vaut
  exactement « OUI » ou « NON ». Chaque ligne jouable porte un nom dans
  `valide_par` écrit exactement « Jean-Luc le JJ-MM-AAAA » (exemple : « Jean-Luc
  le 07-10-2026 ») : c'est lui seul qui valide, et toute autre mention — « à
  valider », « Jean-Luc : NON » — est refusée. Chaque
  valeur est lisible, sans doublon une fois normalisée ; objectif au moins 0,01 %
  sans borne haute, stop de 0,01 à 100 % (A-1150, 02-12-2026 ; avant : 50 %) ; durée entière ; depuis le 11-11-2026, le stop peut valoir « sans stop »
  et la durée « aucune » (A-541, A-645), écrits tels quels dans la combinatoire. DEPUIS LE 03-12-2026 (lot M, E3-S2,
  A-1099, A-1220 ①) : la durée porte « aucune » et le réglage « quand jouer » porte « toujours » (sans ligne
  « quand_jouer », la fiche dit « toujours ») — chaque combinaison a ses sœurs « sans délai » et « toujours »
  (`soeurs_manquantes`). La fiche existe une seule fois au registre, et la
  colonne `valeur_fiche` dit la même chose qu'elle. Chaque ensemble de valeurs
  ne contient que des codes de l'univers de la fiche, connus du référentiel et
  non marqués hors univers ; une fiche dont l'univers est le mot « composition du
  jour » (A-780, lot UNIVERS2 du 02-12-2026) n'admet que ce mot, seul, gardé tel
  quel dans la combinatoire. La valeur de la fiche figure parmi les valeurs à
  essayer. Le fichier de sortie n'existe pas déjà.
⑤ SORTIE — Un code de sortie et un fichier. 0 : la combinatoire
  `COMBINATOIRE_<STRATÉGIE>_<ESSAI>.csv` est écrite puis relue conforme ·
  1 : une condition manque, rien n'est écrit (un fichier dont la relecture
  échoue est effacé) · 2 : arguments absents.
⑥ TRAITEMENT — ① lire le tableau · ② vérifier tout ce que dit ④ · ③ normaliser
  les valeurs · ④ croiser · ⑤ numéroter · ⑥ marquer la version identique à la
  fiche · ⑦ écrire en mode exclusif · ⑧ relire : mêmes lignes, identifiants uniques.
⑦ UNITÉ — DANS LA COMBINAISON ÉCRITE, objectif et stop sont des FRACTIONS du
  prix d'entrée (4 % s'écrit 0.04, un stop de 2,5 % s'écrit 0.025) : c'est la
  seule écriture que `pourcent` du juge des stratégies lit sans erreur pour
  toutes les valeurs, y compris sous 1 % · durée en SÉANCES · univers en
  MNÉMONIQUES séparés par des virgules, comme au registre · le nombre de
  versions est un compte.
⑧ POURQUOI — Jean-Luc, 04-10-2026 à 17h45 : générer et vérifier « c'est deux
  choses différentes ». Ce programme ne fait que générer. Le nombre total de
  versions voyage avec chaque ligne, parce que le juge doit savoir combien de
  versions ont été essayées : plus on en essaie, plus l'une gagne par chance.
⑨ CE QUI CLOCHE — ① Le nombre de versions croît vite : mesuré le 07-10-2026 sur
  C5E10-OBS-V1, 5 objectifs × 5 stops × 4 durées × 11 ensembles de valeurs font
  1 100 versions ; le 08-10-2026, grille élargie par Jean-Luc, 7 × 7 × 5 × 11
  font 2 695 versions ; aucune limite n'est posée. ② Le compte total d'une stratégie,
  tous essais réunis, n'est pas tenu ici : c'est l'action A-226, non faite.
  ③ Le programme exige la forme « Jean-Luc le JJ-MM-AAAA », mais ne peut pas
  savoir qui l'a réellement écrite.
⑩ EFFET — Écrit UN fichier nouveau dans `<dossier_sortie>`, créé en mode
  exclusif, effacé si sa relecture échoue. Ne modifie rien d'autre.
⑪ TERMINAISON — SORT DU PROGRAMME avec 0, 1 ou 2. Aucun appel qui puisse ne pas revenir.
⑫ DÉFINITIONS —
  une version : une stratégie dont chaque réglage a une seule valeur, prête à être jouée.
  la combinatoire : la liste de toutes les versions d'une stratégie pour un essai.
  un essai : une recherche de meilleure version sur une stratégie, numérotée E01, E02….
  jouer : la fonction du juge des stratégies (`programmes/JUGE_DES_STRATEGIES.py`) qui rejoue une stratégie sur les cours.
  le registre des stratégies : `donnees/cac40_strategies.csv`, une ligne par stratégie.
"""
import csv
import glob
import itertools
import json
import os
import re
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import COMMUN  # noqa: E402  la lecture de tableau et d'horizon vit là (R-708)
import PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES as PREPARER  # noqa: E402  lecture des pourcents et bornes (R-708)
import CONTRATS_DES_FICHIERS as CONTRAT  # noqa: E402  la règle « la dernière ligne d'un identifiant fait foi » (n°83)

OBLIGATOIRES = ("tp", "sl", "horizon", "univers")
# LES RÉGLAGES JOUABLES FACULTATIFS (lot W2e-FIX du 27-11-2026, A-1079) : « quand jouer ». Un tableau qui ne porte pas
# sa ligne se décline comme avant (mêmes colonnes, mêmes numéros) ; s'il la porte, elle est JOUABLE, VALIDÉE comme les
# autres, et croisée APRÈS les obligatoires (les numéros d'un tableau sans elle ne bougent pas).
FACULTATIFS = ("quand_jouer",)
# LES RÉGLAGES DU SIGNAL (A-542, « temps 2 » d'A-1656, 25-12-2026) : une ligne « signal.<nom> » par réglage. Croisés EN
# DERNIER, ils s'écrivent dans UNE colonne, `reglages_signal`, le JSON complet que la version joue — la case même de la
# fiche : ce qui lit une fiche lit une version. Sans ligne « signal.… » jouable, pas de colonne, mêmes numéros qu'avant.
PREFIXE_DU_SIGNAL, COLONNE_DU_SIGNAL = PREPARER.PREFIXE_DU_SIGNAL, "reglages_signal"
# Les réglages non jouables viennent de PREPARER, qui les écrit : une seule liste (R-708).
DU_SIGNAL = tuple(p for p, _ in PREPARER.REGLAGES_DU_SIGNAL)
D_ACHAT = tuple(p for p, _ in PREPARER.REGLAGES_D_ACHAT)
# L'ACHAT À PRIX FIXÉ (A-1666, 27-12-2026) : la seule valeur d'« entree » que le juge lit comme un réglage. Sa ligne est alors
# JOUABLE, VALIDÉE comme les autres, et croisée après « quand jouer » : la combinatoire porte une colonne `entree`.
ACHAT = "entree"
VALIDATION = re.compile(r"^Jean-Luc le [0-9]{2}-[0-9]{2}-[0-9]{4}$")
FORME_ID = re.compile(r"^[A-Za-z0-9_.\-]+$")
FORME_ESSAI = re.compile(r"^E[0-9]{2}$")
FORME_NOMBRE = re.compile(r"^[0-9]+(\.[0-9]+)?$")
FORME_CODE = re.compile(r"^[A-Z0-9]+$")


def lire_tableau(chemin):
    """Lit un fichier de tableau par la lecture commune du dépôt, ou lève une erreur claire.

    ① RÔLE — Lire le tableau d'entrée et relire la sortie par `COMMUN.lire_csv` (R-708).
    ② CONTEXTE D'APPEL — `main`, deux fois.
    ③ ENTRÉE — `chemin` : un fichier CSV.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : la liste des lignes.
      [rend: 1]
    ⑥ TRAITEMENT — ① appeler `COMMUN.lire_csv` · ② si ce n'est pas une liste, lever OSError.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un fichier illisible ne doit jamais passer pour un tableau vide.
    ⑨ CE QUI CLOCHE — rien vu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève OSError.
      [sort: non]
    """
    lignes = COMMUN.lire_csv(chemin)
    if not isinstance(lignes, list):
        raise OSError("lecture ratée de %s : %s" % (chemin, getattr(lignes, "raison", lignes)))
    return lignes


def est_l_achat_a_prix_fixe(ligne):
    """Dit si une ligne du tableau porte l'achat à prix fixé de la fiche.

    ① RÔLE — Distinguer la ligne « entree » jouable (prix fixé) de celle qui ne l'est pas (tout autre moment d'achat).
    ② CONTEXTE D'APPEL — `verifier`.
    ③ ENTRÉE — `ligne` : une ligne du tableau.
    ④ CONDITIONS D'ENTRÉE — `verifier` confronte `valeur_fiche` au registre : un tableau retouché ne peut pas mentir sur elle.
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — `COMMUN.lire_achat_a_prix_fixe` sur `valeur_fiche`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1666.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return ligne.get("parametre") == ACHAT and COMMUN.lire_achat_a_prix_fixe(ligne.get("valeur_fiche")) is not None


def normaliser(parametre, texte):
    """Rend la forme unique d'une valeur à essayer, ou None si elle est illisible.

    ① RÔLE — Faire que « 2 », « 2.0 » et « 2 » avec espace soient reconnus comme
      la même valeur, et écrire chaque valeur sous la forme que `jouer` lit.
    ② CONTEXTE D'APPEL — `verifier` et `decliner`, pour chaque valeur.
    ③ ENTRÉE — `parametre` : tp, sl, horizon ou univers · `texte` : une valeur du tableau.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — DEUX valeurs quand la valeur est lisible : la clé de comparaison et
      le texte à écrire ; UNE seule, None, quand elle est illisible.
      [rend: 1 ou 2]
    ⑥ TRAITEMENT — ⓪ sl « sans stop » → (COMMUN.STOP_AUCUN, « sans stop ») ; horizon « aucune » →
      (COMMUN.HORIZON_AUCUNE, « aucune ») : depuis le 11-11-2026 (A-541, A-645) ; tp « clôture > MM5 » → (la vente
      sur signal, son mot) : depuis le 25-12-2026 (A-645) ; tp « sans objectif » → (COMMUN.OBJECTIF_AUCUN, son mot) : A-1666 ·
      tp et sl : nombre de 0,01 à 50 en pourcents → fraction écrite
      à six décimales au plus · horizon : entier ≥ 1 · univers : codes en majuscules,
      séparés par des virgules, sans doublon dans l'ensemble ; la clé de comparaison
      est la liste TRIÉE des codes, pour que « ENGI,TTE » et « TTE,ENGI » soient le
      même ensemble ; le mot « composition du jour » (lot UNIVERS2, 02-12-2026),
      reconnu par le juge via `PREPARER.univers_composition_du_jour` : clé (mot,),
      texte CONTRATS.UNIVERS_COMPOSITION_DU_JOUR ; mêlé à des codes : None · « signal.<nom> » : par
      `PREPARER.lire_valeur_du_signal`, texte en JSON · « entree » : un achat à prix fixé seulement (A-1666) · `reglages_signal` : le JSON entier, la clé est l'ensemble de ses
      réglages lus (25-12-2026, A-542).
    ⑦ UNITÉ — Entrée en pourcents ; sortie en fraction pour tp et sl ; les deux mots restent des mots.
    ⑧ POURQUOI — Un doublon masqué par un espace ou un « .0 » fabriquait des
      versions identiques sous deux numéros (relevé à la relecture du 07-10-2026).
    ⑨ CE QUI CLOCHE — rien vu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    t = (texte or "").strip()
    # LES DEUX MOTS DE LA VENTE RÉGLABLE (mission VENTE du 11-11-2026) : « sans stop » (A-541, décision de Jean-Luc du
    # 19-10-2026 à 20h22) et « aucune » (durée, plan V7 bloc 4, A-645). Reconnus dans COMMUN (R-708), jamais écrits
    # comme un grand nombre (A-541 ⑤) ; la clé de comparaison est la sentinelle, celle que rend `valeur_au_registre`.
    if parametre == "sl" and COMMUN.est_le_mot_du_stop_aucun(t):
        return COMMUN.STOP_AUCUN, COMMUN.MOT_DU_STOP_AUCUN
    if parametre == "tp" and COMMUN.est_le_mot_de_l_objectif_aucun(t):   # A-1666, 27-12-2026
        return COMMUN.OBJECTIF_AUCUN, COMMUN.MOT_DE_L_OBJECTIF_AUCUN
    if parametre == "tp" and COMMUN.lire_vente_sur_signal(t) is not None:   # A-645, 25-12-2026
        return COMMUN.lire_vente_sur_signal(t), str(COMMUN.lire_vente_sur_signal(t))
    if parametre == "horizon" and COMMUN.lire_horizon_ou_aucune(t) is COMMUN.HORIZON_AUCUNE:
        return COMMUN.HORIZON_AUCUNE, COMMUN.MOT_DE_L_HORIZON_AUCUNE
    if parametre in ("tp", "sl"):
        if not FORME_NOMBRE.match(t) or not PREPARER.POURCENT_MINIMUM <= float(t) <= COMMUN.pourcent_maximum_du_reglage(parametre):
            return None
        cle = round(float(t), 6)
        return cle, ("%.6f" % (cle / 100)).rstrip("0").rstrip(".")
    if parametre == "horizon":
        if not FORME_NOMBRE.match(t) or float(t) != int(float(t)) or int(float(t)) < 1:
            return None
        return int(float(t)), str(int(float(t)))
    if parametre == "univers":
        # LE MOT « COMPOSITION DU JOUR » (lot UNIVERS2, 02-12-2026) : reconnu par le juge, via PREPARER (R-708) ; sa
        # clé est le mot seul, son texte le mot du contrat ; mêlé à des codes, illisible.
        compo, motif_compo = PREPARER.univers_composition_du_jour(t)
        if motif_compo:
            return None
        if compo:
            return (CONTRAT.UNIVERS_COMPOSITION_DU_JOUR,), CONTRAT.UNIVERS_COMPOSITION_DU_JOUR
        codes = [c.strip().upper() for c in t.split(",") if c.strip()]
        if not codes or len(codes) != len(set(codes)) or not all(FORME_CODE.match(c) for c in codes):
            return None
        return tuple(sorted(codes)), ",".join(codes)
    if parametre == "quand_jouer":
        # LU PAR LE LECTEUR DU JUGE (MODULE_QUAND_JOUER, R-708) : la clé est l'ENSEMBLE des types de marché joués,
        # « toujours » à part ; deux écritures du même ensemble (« HAUSSE+BAISSE », « CALME+AGITE ») sont une même valeur.
        import MODULE_QUAND_JOUER
        try:
            ens = MODULE_QUAND_JOUER.lire_quand_jouer(t)
        except ValueError:
            return None
        if ens is None:
            return (MODULE_QUAND_JOUER.TOUJOURS,), MODULE_QUAND_JOUER.TOUJOURS
        return tuple(sorted(ens)), t.upper().replace(" ", "")
    if parametre == ACHAT:   # un achat à prix fixé seulement (A-1666, 27-12-2026) ; « Open J+1 » reste illisible ici
        achat = COMMUN.lire_achat_a_prix_fixe(t)
        return None if achat is None else (achat, str(achat))
    if parametre.startswith(PREFIXE_DU_SIGNAL):   # UN réglage du signal, au tableau (A-542, 25-12-2026)
        x = PREPARER.lire_valeur_du_signal(t)
        return None if x is None else (x[0], json.dumps(x[1], ensure_ascii=False))
    if parametre == COLONNE_DU_SIGNAL:   # TOUS les réglages du signal, dans une version : la clé est leur ensemble
        try:
            d = json.loads(t)
        except ValueError:
            return None
        return (tuple(sorted((k, PREPARER.lire_valeur_du_signal(json.dumps(v))[0]) for k, v in d.items())), t) if isinstance(
            d, dict) else None
    return None


def verifier(lignes, fiche, codes_connus):
    """Dit ce qui empêche de décliner un tableau de variables.

    ① RÔLE — Refuser AVANT tout croisement ce qui n'a pas été validé ou qui est mal formé.
    ② CONTEXTE D'APPEL — `main`, une fois ; les épreuves l'appellent aussi.
    ③ ENTRÉE — `lignes` : les lignes du tableau des variables · `fiche` : la
      ligne du registre que désigne la colonne `strategie` (sa DERNIÈRE ligne
      depuis n°83, 05-11-2026), ou None si elle est absente · `codes_connus` : les mnémoniques du référentiel, hors
      valeurs marquées hors univers.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : la liste des motifs de refus, vide si tout va bien.
      [rend: 1]
    ⑥ TRAITEMENT — Chaque condition de ④ de l'en-tête, dans l'ordre.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une version fabriquée à partir d'un tableau non validé serait
      jouée sans que Jean-Luc ait choisi ce qu'on essaie.
    ⑨ CE QUI CLOCHE — Le nom écrit dans `valide_par` n'est pas authentifié.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    if not lignes:
        return ["le tableau est vide"]
    motifs = []
    strategies = {l.get("strategie") for l in lignes}
    essais = {l.get("essai") for l in lignes}
    if len(strategies) != 1 or not FORME_ID.match(next(iter(strategies)) or ""):
        motifs.append("une seule stratégie, de forme simple, est attendue : %r" % sorted(map(str, strategies)))
    if len(essais) != 1 or not FORME_ESSAI.match(next(iter(essais)) or ""):
        motifs.append("un seul numéro d'essai, de forme E01 à E99, est attendu : %r" % sorted(map(str, essais)))
    params = [l.get("parametre") for l in lignes]
    if len(params) != len(set(params)):
        motifs.append("un paramètre apparaît deux fois")
    for p in params:
        if p not in OBLIGATOIRES + FACULTATIFS + DU_SIGNAL + D_ACHAT and not str(p).startswith(PREFIXE_DU_SIGNAL):
            motifs.append("paramètre inconnu : %r" % p)
    for l in lignes:
        p, j = l.get("parametre"), l.get("jouable")
        if j not in ("OUI", "NON"):
            motifs.append("ligne « %s » : jouable doit valoir OUI ou NON, pas %r" % (p, j))
        elif p in OBLIGATOIRES + FACULTATIFS and j != "OUI":
            motifs.append("ligne « %s » : ce réglage doit être jouable" % p)
        elif p in DU_SIGNAL and j != "NON":
            motifs.append("ligne « %s » : jouer ne sait pas encore faire varier le signal (A-542)" % p)
        elif est_l_achat_a_prix_fixe(l):
            if j != "OUI":
                motifs.append("ligne « %s » : un achat à prix fixé est un réglage, il doit être jouable et validé (A-1666)" % p)
        elif p in D_ACHAT and j != "NON":
            motifs.append("ligne « %s » : le juge ne lit pas encore le moment d'achat ni les filtres (A-546 ⑤ ⑥)" % p)
    for l in lignes:
        # UNE LIGNE NON NE PORTE AUCUNE VALEUR À ESSAYER : sinon le tableau laisserait
        # croire qu'elles sont essayées, alors qu'aucune ne l'est (relecture du 10-10-2026, D2).
        if l.get("jouable") == "NON" and (l.get("valeurs_a_essayer") or "").strip():
            motifs.append("ligne « %s » : NON jouable, elle ne peut pas porter de valeurs à essayer : %r"
                          % (l.get("parametre"), l.get("valeurs_a_essayer")))
        # LE MOMENT D'ACHAT ET LES FILTRES AFFICHÉS DOIVENT ÊTRE CEUX DU REGISTRE : Jean-Luc
        # validerait sinon un tableau qui montre une autre entrée que celle qui sera jouée
        # (relecture du 10-10-2026, D1).
        if l.get("parametre") in D_ACHAT and fiche is not None and \
                (l.get("valeur_fiche") or "").strip() != (fiche.get(l.get("parametre")) or "").strip():
            motifs.append("ligne « %s » : valeur_fiche %r ne dit pas ce que dit le registre (%r)"
                          % (l.get("parametre"), l.get("valeur_fiche"), fiche.get(l.get("parametre"))))
    for p in OBLIGATOIRES:
        if p not in params:
            motifs.append("réglage obligatoire absent : %s" % p)
    for l in lignes:
        p = l.get("parametre")
        if l.get("jouable") != "OUI" or p not in OBLIGATOIRES + FACULTATIFS and not str(p).startswith(PREFIXE_DU_SIGNAL) \
                and not est_l_achat_a_prix_fixe(l):
            continue
        if not validation_valable(l):
            motifs.append("ligne « %s » non validée (colonne valide_par : « Jean-Luc le JJ-MM-AAAA », date réelle, pas avant la préparation)" % p)
        brutes = [v for v in (l.get("valeurs_a_essayer") or "").split(";") if v.strip()]
        lues = [normaliser(p, v) for v in brutes]
        if not brutes:
            motifs.append("ligne « %s » sans valeur à essayer" % p)
        if any(x is None for x in lues):
            motifs.append("ligne « %s » : valeur illisible dans %r" % (p, l.get("valeurs_a_essayer")))
            continue
        cles = [x[0] for x in lues]
        if len(cles) != len(set(cles)):
            motifs.append("ligne « %s » : une valeur apparaît deux fois" % p)
        f = normaliser(p, l.get("valeur_fiche"))
        if f is None or f[0] not in cles:
            motifs.append("ligne « %s » : la valeur de la fiche %r manque parmi les valeurs à essayer" % (p, l.get("valeur_fiche")))
        if fiche is not None and f is not None and f[0] != valeur_au_registre(p, fiche):
            motifs.append("ligne « %s » : valeur_fiche %r ne dit pas ce que dit le registre" % (p, l.get("valeur_fiche")))
        if p == "univers" and fiche is not None and valeur_au_registre("univers", fiche) == (
                CONTRAT.UNIVERS_COMPOSITION_DU_JOUR,):
            # LA COMPOSITION DU JOUR (lot UNIVERS2, 02-12-2026) : une seule valeur permise, le mot de la fiche ; un code
            # ajouté changerait l'univers décidé (A-780)
            for x in lues:
                if x is not None and x[0] != (CONTRAT.UNIVERS_COMPOSITION_DU_JOUR,):
                    motifs.append("ligne « univers » : la fiche demande la composition du jour, seule (A-780) ; "
                                  "valeur refusée : %s" % ",".join(x[0]))
        elif p == "univers" and fiche is not None:
            permis = set(valeur_au_registre("univers", fiche) or ()) & codes_connus
            for x in lues:
                if x is not None and not set(x[0]) <= permis:
                    motifs.append("ligne « univers » : codes hors de l'univers de la fiche ou du référentiel : %s"
                                  % ",".join(sorted(set(x[0]) - permis)))
    if fiche is None:
        motifs.append("la stratégie du tableau est absente du registre")
    if fiche is not None and COMMUN.lire_achat_a_prix_fixe(fiche.get(ACHAT)) is not None and ACHAT not in params:
        motifs.append("ligne « %s » absente : la fiche achète à prix fixé, ce prix doit être validé (A-1666)" % ACHAT)
    if COMMUN.prix_fixe_avec_seuil(lignes):
        motifs.append(COMMUN.prix_fixe_avec_seuil(lignes))
    motifs.extend(refus_du_signal(lignes, fiche))
    # LES SŒURS « SANS DÉLAI » ET « TOUJOURS » DE CHAQUE COMBINAISON (lot M, E3-S2, A-1099, A-1220 ①)
    motifs.extend(soeurs_manquantes(lignes, fiche))
    return motifs


def refus_du_signal(lignes, fiche):
    """Dit ce qui empêche de faire varier les réglages du signal d'un tableau.

    ① RÔLE — Refuser AVANT de décliner un réglage que le signal n'a pas, ou une valeur que sa fonction refuserait en plein
      jeu.
    ② CONTEXTE D'APPEL — `verifier`, une fois.
    ③ ENTRÉE — `lignes` : le tableau · `fiche` : la ligne du registre, ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des motifs, vide sans ligne « signal.<nom> ».
      [rend: 1]
    ⑥ TRAITEMENT — ① les réglages de la fonction (`PREPARER.reglages_du_signal`) · ② un nom inconnu, ou un réglage de la
      fonction absent du tableau : refus · ③ une ligne NON qui ne montre pas la valeur de la fiche : refus · ④ s'il n'y a
      rien à redire, appeler la fonction sur zéro séance pour CHAQUE combinaison : une ValueError est un refus.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — ④ : un seuil de 200 s'accepterait ici et ferait tomber une tranche entière sur GitHub ; et « 50 séances
      au-dessus » sans moyenne ne se voit que sur la combinaison, pas valeur par valeur.
    ⑨ CE QUI CLOCHE — ④ n'est pas fait pour un signal qui lit les autres valeurs (`marche`), ni si la fonction refuse zéro
      séance avec les réglages mêmes de la fiche : ses valeurs ne se contrôlent alors qu'au jeu.
    ⑩ EFFET — Charge le juge et le module de signal.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    siennes = {l["parametre"][len(PREFIXE_DU_SIGNAL):]: l for l in lignes if str(l.get("parametre")).startswith(PREFIXE_DU_SIGNAL)}
    if not siennes or fiche is None:
        return []
    try:
        lus, signal = PREPARER.reglages_du_signal(fiche)
    except ValueError as e:
        return [str(e)]
    motifs = ["le signal de la fiche n'a pas de réglage « %s » ; il a : %s" % (n, ", ".join(lus)) for n in siennes if n not in lus]
    motifs += ["ligne « %s%s » absente : le tableau montre TOUS les réglages du signal, variés ou non" % (PREFIXE_DU_SIGNAL, n)
               for n in lus if n not in siennes]
    for n, l in siennes.items():
        if n in lus and (normaliser(PREFIXE_DU_SIGNAL + n, l.get("valeur_fiche")) or (None,))[0] != valeur_au_registre(
                PREFIXE_DU_SIGNAL + n, fiche):
            motifs.append("ligne « %s%s » : valeur_fiche %r ne dit pas ce que dit le registre (%r)" % (
                PREFIXE_DU_SIGNAL, n, l.get("valeur_fiche"), lus[n]))
    listes = {n: [normaliser(PREFIXE_DU_SIGNAL + n, v) for v in (l.get("valeurs_a_essayer") or "").split(";") if v.strip()]
              for n, l in siennes.items() if l.get("jouable") == "OUI"}
    if motifs or any(None in x for x in listes.values()):   # une valeur illisible est déjà refusée par `verifier`
        return motifs
    try:
        signal.fonction([], **lus)
    except Exception:   # noqa: BLE001  voir ⑨ : cette fonction-là ne s'éprouve pas sur zéro séance
        return motifs
    for combinaison in itertools.product(*listes.values()):
        essai = dict(lus, **{n: json.loads(x[1]) for n, x in zip(listes, combinaison)})
        try:
            signal.fonction([], **essai)
        except (ValueError, TypeError) as e:
            motifs.append("réglages du signal refusés par sa fonction, %s : %s" % (json.dumps(essai, ensure_ascii=False), e))
    return motifs


def soeurs_manquantes(lignes, fiche):
    """Dit si le tableau ne donnerait pas, à CHAQUE combinaison, sa sœur « sans délai » et sa sœur « toujours ».

    ① RÔLE — E3-S2 et A-1220 ① (lot M) : la combinatoire contient TOUJOURS la version « SANS DÉLAI » (A-1099) et la
      version « toujours » de chaque combinaison (A-1220).
    ② CONTEXTE D'APPEL — `verifier`, une fois ; l'épreuve tests/EPREUVES_DU_LOT_M_Jeu_03-12-2026.py (M4).
    ③ ENTRÉE — `lignes` : les lignes du tableau des variables · `fiche` : la fiche du registre, ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des motifs (vide si les deux sœurs existent).
      [rend: 1]
    ⑥ TRAITEMENT — ⓪ une combinaison sans aucune vente est refusée (`COMMUN.combinaison_sans_vente`) · ① la ligne « horizon » doit
      porter « aucune » parmi ses valeurs à essayer, sauf si la durée est la seule façon de vendre (A-1666) ; un
      objectif ou un signal essayé à côté fait tomber cette exception · ② la ligne
      « quand_jouer », si elle existe, doit porter « toujours » ; sans elle, chaque version garde le réglage de la
      fiche, qui doit alors être « toujours » (absent au registre = « toujours », comme `valeur_au_registre`).
      La lecture des mots passe par `normaliser` (COMMUN et MODULE_QUAND_JOUER, R-708).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — DECLINER croise TOUTES les valeurs (produit cartésien) : une valeur présente dans le tableau donne sa
      sœur à chaque combinaison ; absente, aucune. A-1099 (Jean-Luc, 27-11-2026 à 19h27) : « la liste d'IND-001-RETEST
      ne l'avait pas » ; A-1220 (Jean-Luc, 03-12-2026 à 14h23) : ce qu'une version restreinte « aurait fait ailleurs »
      est ce que fait sa sœur « toujours », qui doit donc être jouée. Refuser AVANT de décliner : une combinatoire sans
      sœur ne se rattrape pas après le jeu.
    ⑨ CE QUI CLOCHE — ① La combinatoire de C5E10-OBS-V1 (E01, 08-10-2026) n'a pas de durée « aucune » : son tableau
      serait refusé aujourd'hui ; la combinatoire écrite reste jouable (JOUER ne refait pas ce contrôle) — un fichier
      écrit à la main échappe donc à ce refus. ② « sans stop » n'est pas exigé ici (A-1099 et A-1220 ne le disent
      pas) ; il l'est par PREPARER (grille commune, A-1225). ③ Un STOP essayé dans une règle qui ne vend que par sa durée ne
      fait pas tomber l'exception : la grille commune en porte toujours, voir `COMMUN.seule_la_duree_vend`.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    import MODULE_QUAND_JOUER
    motifs = []
    par = {l.get("parametre"): l for l in lignes}

    def cles(parametre):
        """Rend les clés lues des valeurs à essayer d'une ligne du tableau.
        ① RÔLE — lire une ligne.
        ② CONTEXTE D'APPEL — `soeurs_manquantes`.
        ③ ENTRÉE — `parametre` : le paramètre.
        ④ CONDITIONS D'ENTRÉE — —.
        ⑤ SORTIE — UNE valeur : l'ensemble des clés (illisibles ignorées : `verifier` les
        refuse).
        [rend: 1]
        ⑥ TRAITEMENT — `normaliser`.
        ⑦ UNITÉ — —.
        ⑧ POURQUOI — R-708.
        ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
        [sort: non]"""
        brutes = [v for v in (par[parametre].get("valeurs_a_essayer") or "").split(";") if v.strip()]
        return {x[0] for x in (normaliser(parametre, v) for v in brutes) if x is not None}

    # L'EXCEPTION D'A-1666 (décision de Jean-Luc du 27-12-2026 à 19h00) : une règle qui ne vend QUE par sa durée n'a pas de sœur
    # « sans délai », elle ne vendrait jamais ; et aucune grille ne croise une version sans aucune vente.
    sans_vente = COMMUN.combinaison_sans_vente(lignes)
    if sans_vente:
        motifs.append("la grille croise une version " + sans_vente)
    if "horizon" in par and COMMUN.HORIZON_AUCUNE not in cles("horizon"):
        if not COMMUN.seule_la_duree_vend(lignes):
            motifs.append("ligne « horizon » : la version SANS DÉLAI (« %s ») manque — elle est TOUJOURS dans la liste "
                          "(A-1099, loi R-505 v2 étape 3, « LA SORTIE » ②)" % COMMUN.MOT_DE_L_HORIZON_AUCUNE)
        else:   # l'exception vaut pour CHAQUE version, pas pour la fiche seule (superviseur du 29-12-2026, P1)
            autres = [v for v in COMMUN.valeurs_du_tableau(lignes, "tp") if not COMMUN.est_le_mot_de_l_objectif_aucun(v)]
            if autres:
                motifs.append("ligne « tp » : %s dans une règle qui ne vend que par sa durée — ces versions-là vendraient autrement, "
                              "et la version SANS DÉLAI (« %s ») leur manque (A-1099, A-1666)" % (
                                  " ; ".join(autres), COMMUN.MOT_DE_L_HORIZON_AUCUNE))
    toujours = (MODULE_QUAND_JOUER.TOUJOURS,)
    if "quand_jouer" in par:
        if toujours not in cles("quand_jouer"):
            motifs.append("ligne « quand_jouer » : la version « %s » manque — chaque combinaison garde sa sœur "
                          "« toujours » (A-1220 ①)" % MODULE_QUAND_JOUER.TOUJOURS)
    elif fiche is not None and valeur_au_registre("quand_jouer", fiche) != toujours:
        motifs.append("pas de ligne « quand_jouer » et la fiche porte %r : aucune version « %s » ne serait jouée "
                      "(A-1220 ①)" % (fiche.get("quand_jouer"), MODULE_QUAND_JOUER.TOUJOURS))
    return motifs


def versions_hors_de_la_declaration(versions, grille, fiche=None):
    """Rend les versions d'une combinatoire dont un réglage n'est pas dans la grille DÉCLARÉE.

    ① RÔLE — Dire, à UN seul endroit (la normalisation de ce programme, R-708), si une version figure dans la
      combinatoire déclarée : chacun de ses réglages doit être une valeur de la grille de la déclaration datée.
    ② CONTEXTE D'APPEL — `JOUER_LES_VERSIONS.versions_non_declarees`, avant tout jeu (E1-VERSIONS-DECLAREES) ; les
      épreuves du lot M2 (M2-D).
    ③ ENTRÉE — `versions` : les lignes d'une combinatoire (tp et sl en FRACTION, comme `decliner` les écrit ; horizon ;
      univers ; quand_jouer s'il y a la colonne) · `grille` : le dictionnaire `grille` de la déclaration (tp et sl en
      POURCENTS ; « sans stop », « aucune » ; quand_jouer ; univers en liste ou en texte). Exemple réel (déclaration
      d'IND-001-RETEST du 02-12-2026 19h45) : tp [2, …, 8], sl [1.5, …, 15, « sans stop »], horizon [5, …, 25,
      « aucune »], quand_jouer [« toujours », « HAUSSE_CALME », …], univers « COMPOSITION DU JOUR ensemble, puis … » ·
      `fiche` : la fiche de la stratégie AU REGISTRE ; elle ne sert qu'au prix d'achat fixé (A-1666).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des refus « identifiant — motif », vide si toutes les versions sont déclarées.
      [rend: 1]
    ⑥ TRAITEMENT — ① pour tp, sl, horizon, quand_jouer : les clés de `normaliser` des valeurs déclarées ; une liste
      absente ou une valeur illisible → chaque version refusée (on ne devine pas une grille) ; quand_jouer absent de la
      grille vaut « toujours » seul · ② univers : une liste → clés de `normaliser` ; un texte → seule la composition du
      jour, si le texte commence par ce mot · ③ pour chaque version : tp et sl ramenés en pourcents (fraction × 100,
      six décimales), « quand jouer » absent → « toujours » ; chaque clé doit appartenir aux clés déclarées · ④ les
      réglages du signal, si la version les porte, par `signal_hors_de_la_declaration` (25-12-2026) · ⑤ le prix d'achat fixé, si la
      version le porte : dans la liste « entree » de la grille ; sans cette liste, celui de `fiche`, et lui seul ; sans fiche, refusé.
    ⑦ UNITÉ — Pourcents pour la comparaison de tp et sl ; séances pour horizon.
    ⑧ POURQUOI — Voir ⑧ de `JOUER_LES_VERSIONS.versions_non_declarees` (A-1199, A-541) ; les CLÉS de `normaliser`
      et non les textes : « 0.02 » et « 0.020 » sont la même valeur, « HAUSSE+BAISSE » et « BAISSE+HAUSSE » aussi.
    ⑨ CE QUI CLOCHE — ① L'univers déclaré en TEXTE (« puis chacune des 39 valeurs d'aujourd'hui seule ») ne se lit
      pas : seule la composition du jour y est reconnue ; une version à une valeur seule est refusée (sens prudent ;
      le tableau d'IND-001-RETEST E01 ne garde que la composition du jour, choix D-U4). ② Seuls les réglages que la
      combinatoire porte sont comparés.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not isinstance(grille, dict):
        return ["%s — grille déclarée illisible" % v.get("id_version") for v in versions]
    cles, defauts = {}, []
    for p in ("tp", "sl", "horizon", "quand_jouer"):
        declare = grille.get(p, ["toujours"] if p == "quand_jouer" else None)
        if not isinstance(declare, list) or not declare:
            defauts.append("%s : la grille déclarée n'en porte pas de liste" % p)
            continue
        lues = [normaliser(p, str(x)) for x in declare]
        if any(x is None for x in lues):
            defauts.append("%s : une valeur déclarée est illisible (%r)" % (p, declare))
            continue
        cles[p] = {x[0] for x in lues}
    u = grille.get("univers")
    if isinstance(u, list):
        lus = [normaliser("univers", str(x)) for x in u]
        if any(x is None for x in lus):
            defauts.append("univers : une valeur déclarée est illisible")
        else:
            cles["univers"] = {x[0] for x in lus}
    elif isinstance(u, str) and u.strip().upper().startswith(CONTRAT.UNIVERS_COMPOSITION_DU_JOUR.upper()):
        cles["univers"] = {(CONTRAT.UNIVERS_COMPOSITION_DU_JOUR,)}
    else:
        defauts.append("univers : la grille déclarée n'en porte ni liste ni la composition du jour")
    if defauts:
        return ["%s — %s" % (v.get("id_version"), " ; ".join(defauts)) for v in versions]
    refus = []
    # L'ACHAT À PRIX FIXÉ (A-1666) : déclaré sous « entree » ; sinon, seul celui de la fiche DU REGISTRE est permis. Avant la relecture du
    # 27-12-2026 (D2), il se lisait dans la version marquée « de la fiche » : le fichier des versions était comparé à lui-même.
    declare = grille.get(ACHAT)
    permis = [x for x in ([normaliser(ACHAT, str(x)) for x in declare] if isinstance(declare, list) else
                          [normaliser(ACHAT, str((fiche or {}).get(ACHAT) or ""))]) if x is not None]
    for v in versions:
        motifs = []
        for p in ("tp", "sl", "horizon", "quand_jouer", "univers"):
            brut, lu = reglage_d_une_version(v, p)
            if lu is None or lu[0] not in cles[p]:
                motifs.append("%s=%s hors de la grille déclarée" % (p, brut))
        if ACHAT in v:   # illisible (« Open J+1 », vide) : jamais permis
            lu = normaliser(ACHAT, v[ACHAT])
            if lu is None or lu not in permis:
                motifs.append("%s=%s hors de la grille déclarée" % (ACHAT, v[ACHAT]))
        if COLONNE_DU_SIGNAL in v:
            motifs.extend(signal_hors_de_la_declaration(v, versions, grille))
        if motifs:
            refus.append("%s — %s" % (v.get("id_version"), " ; ".join(motifs)))
    return refus


def signal_hors_de_la_declaration(v, versions, grille):
    """Dit quels réglages du signal d'une version ne sont pas dans la grille DÉCLARÉE.

    ① RÔLE — Étendre le contrôle E1 aux réglages du signal (A-542, 25-12-2026).
    ② CONTEXTE D'APPEL — `versions_hors_de_la_declaration`, pour une version qui porte `reglages_signal`.
    ③ ENTRÉE — `v` : la version · `versions` : toutes celles de la combinatoire · `grille` : la grille déclarée, qui liste
      chaque réglage du signal varié sous « signal.<nom> » : {"signal.seuil": [10, 5, 2, 1]}.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des motifs, vide si tout est déclaré.
      [rend: 1]
    ⑥ TRAITEMENT — ① la version de la fiche sert de repère · ② un réglage égal à celui du repère et non listé est fixe :
      accepté · ③ listé : sa valeur doit être dans la liste · ④ différent du repère et non listé : refus.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un réglage du signal varié sans être déclaré est un essai caché (A-1199).
    ⑨ CE QUI CLOCHE — Un réglage que la fiche ne nomme pas (gardé par défaut) est accepté sans relire sa valeur.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    repere = next((x for x in versions if (x.get("version_de_la_fiche") or "").strip()), None)
    lus = [normaliser(COLONNE_DU_SIGNAL, x.get(COLONNE_DU_SIGNAL)) if x else None for x in (v, repere)]
    if None in lus:
        return ["%s illisible, ou aucune version identique à la fiche pour le comparer" % COLONNE_DU_SIGNAL]
    sien, fiche = dict(lus[0][0]), dict(lus[1][0])
    motifs = []
    for nom in sorted(set(sien) | set(fiche)):
        declare = grille.get(PREFIXE_DU_SIGNAL + nom)
        permis = [x[0] for x in (PREPARER.lire_valeur_du_signal(json.dumps(d)) for d in declare) if x] if isinstance(declare, list) else None
        if (permis is not None and nom in sien and sien[nom] not in permis) or (permis is None and sien.get(nom) != fiche.get(nom)):
            motifs.append("%s%s=%s hors de la grille déclarée" % (PREFIXE_DU_SIGNAL, nom, sien[nom][1] if nom in sien else "(absent)"))
    return motifs


def reglage_d_une_version(v, p):
    """Rend le texte brut d'un réglage d'une version jouée et sa forme normalisée (`normaliser`).
    ① RÔLE — LA lecture d'un réglage d'une ligne de combinatoire ou de résultats (tp et sl écrits en FRACTION), à un
      seul endroit (R-708) : sortie le 03-12-2026 (lot R3B) de `versions_hors_de_la_declaration`, sans changer un geste,
      pour que la carte des réglages voisins (`AFFICHER_LE_VERDICT.carte_des_reglages_voisins`) lise les versions comme
      le contrôle de la déclaration.
    ② CONTEXTE D'APPEL — `versions_hors_de_la_declaration` ; `AFFICHER_LE_VERDICT.carte_des_reglages_voisins`.
    ③ ENTRÉE — `v` : une ligne (dictionnaire : tp, sl, horizon, quand_jouer, univers) · `p` : un de ces noms.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le texte brut (« toujours » pour un « quand jouer » vide) ; le rendu de `normaliser` sur
      ce texte, tp et sl ramenés en pourcents (fraction × 100, six décimales) — None si illisible. Exemple réel
      (RESULTATS_IND-001-RETEST_E01.csv) : tp « 0.02 » → (« 0.02 », (2.0, « 0.02 »)).
      [rend: 2]
    ⑥ TRAITEMENT — Celui des quatre lignes qu'elle remplace dans `versions_hors_de_la_declaration`.
    ⑦ UNITÉ — Pourcents pour la clé de tp et sl ; séances pour horizon.
    ⑧ POURQUOI — R-708 : deux lectures d'un même réglage divergent toujours.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    brut = (v.get(p) or "").strip() if p != "quand_jouer" else ((v.get(p) or "").strip() or "toujours")
    texte = brut
    if p in ("tp", "sl") and FORME_NOMBRE.match(brut):
        texte = ("%.6f" % (float(brut) * 100)).rstrip("0").rstrip(".")
    return brut, normaliser(p, texte)


def validation_valable(ligne):
    """Dit si la case `valide_par` d'une ligne porte une validation de Jean-Luc recevable.

    ① RÔLE — N'accepter comme validation qu'une mention datée, réelle et postérieure à la préparation.
    ② CONTEXTE D'APPEL — `verifier`, une fois par ligne jouable.
    ③ ENTRÉE — `ligne` : une ligne du tableau, avec `valide_par` et `prepare_le`.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — ① exiger la forme « Jean-Luc le JJ-MM-AAAA », espaces de bord
      retirés · ② exiger une date qui existe au calendrier · ③ exiger qu'elle ne
      soit pas antérieure au jour de `prepare_le` (forme « AAAA-MM-JJ … »).
    ⑦ UNITÉ — Des jours.
    ⑧ POURQUOI — Relecture du 07-10-2026 : « Jean-Luc le 99-99-0000 » passait. On
      ne valide pas un tableau avant qu'il existe.
    ⑨ CE QUI CLOCHE — Une date future est acceptée.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    texte = (ligne.get("valide_par") or "").strip()
    if not VALIDATION.match(texte):
        return False
    try:
        jour = datetime.strptime(texte[-10:], "%d-%m-%Y").date()
        prepare = datetime.strptime((ligne.get("prepare_le") or "")[:10], "%Y-%m-%d").date()
    except ValueError:
        return False
    return jour >= prepare


def valeur_au_registre(parametre, fiche):
    """Rend la valeur d'un réglage telle que la fiche du registre la porte, sous la clé de comparaison de `normaliser`.

    ① RÔLE — Confronter la colonne `valeur_fiche` du tableau à la fiche elle-même.
    ② CONTEXTE D'APPEL — `verifier`, une ou deux fois par réglage.
    ③ ENTRÉE — `parametre` : tp, sl, horizon ou univers · `fiche` : la ligne du registre.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : un nombre en pourcents (tp, sl), un entier (horizon), un
      tuple TRIÉ de codes (univers), COMMUN.STOP_AUCUN (sl « sans stop »), une COMMUN.VenteSurSignal ou COMMUN.OBJECTIF_AUCUN (tp), COMMUN.HORIZON_AUCUNE
      (horizon « aucune »), ou None si la fiche est illisible.
      [rend: 1]
    ⑥ TRAITEMENT — sl « sans stop » par `COMMUN.est_le_mot_du_stop_aucun` ; tp et sl par
      `PREPARER.pourcents_de` ; horizon par `COMMUN.lire_horizon_ou_aucune` ; univers en majuscules, découpé aux virgules ;
      le mot « composition du jour » (`PREPARER.univers_composition_du_jour`, depuis le 02-12-2026) → le tuple du seul
      mot, mêlé à des codes → None.
    ⑦ UNITÉ — Pourcents, séances, mnémoniques.
    ⑧ POURQUOI — Un tableau retouché à la main ne doit pas pouvoir prétendre que la
      fiche dit autre chose que ce qu'elle dit (relecture du 07-10-2026 : une
      « version de la fiche » à 3 % alors que la fiche dit 4 %).
    ⑨ CE QUI CLOCHE — rien vu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    if parametre == "sl" and COMMUN.est_le_mot_du_stop_aucun(fiche.get(parametre)):
        return COMMUN.STOP_AUCUN   # la clé que `normaliser` rend pour « sans stop » (11-11-2026)
    if parametre == "tp" and COMMUN.est_le_mot_de_l_objectif_aucun(fiche.get(parametre)):
        return COMMUN.OBJECTIF_AUCUN   # la clé que `normaliser` rend (A-1666)
    if parametre == "tp" and COMMUN.lire_vente_sur_signal(fiche.get(parametre)) is not None:
        return COMMUN.lire_vente_sur_signal(fiche.get(parametre))   # la clé que `normaliser` rend (A-645)
    if parametre in ("tp", "sl"):
        v = PREPARER.pourcents_de(fiche.get(parametre))
        return None if v is None else round(v, 6)
    if parametre == "horizon":
        # « aucune » compris (11-11-2026, A-645) : HORIZON_AUCUNE, la clé que `normaliser` rend pour ce mot
        return COMMUN.lire_horizon_ou_aucune(fiche.get(parametre))
    if parametre == "univers":
        # la composition du jour (lot UNIVERS2, 02-12-2026) : la clé que `normaliser` rend pour le mot ; mêlé : None
        compo, motif_compo = PREPARER.univers_composition_du_jour(fiche.get("univers") or "")
        if compo or motif_compo:
            return (CONTRAT.UNIVERS_COMPOSITION_DU_JOUR,) if compo else None
        return tuple(sorted(c.strip().upper() for c in (fiche.get("univers") or "").split(",") if c.strip()))
    if parametre == "quand_jouer":   # absent ou vide au registre : « toujours » (lot W2e-FIX)
        import MODULE_QUAND_JOUER
        x = normaliser("quand_jouer", (fiche.get("quand_jouer") or "").strip() or MODULE_QUAND_JOUER.TOUJOURS)
        return None if x is None else x[0]
    if parametre == ACHAT:   # l'achat à prix fixé (A-1666), ou None
        return COMMUN.lire_achat_a_prix_fixe(fiche.get(ACHAT))
    if parametre.startswith(PREFIXE_DU_SIGNAL):   # la valeur que la fiche nomme, ou celle par défaut de la fonction (A-542)
        try:
            lus = PREPARER.reglages_du_signal(fiche)[0]
        except ValueError:
            return None
        nom = parametre[len(PREFIXE_DU_SIGNAL):]
        return PREPARER.lire_valeur_du_signal(json.dumps(lus[nom], ensure_ascii=False))[0] if nom in lus else None
    return None


def croises_du_tableau(par):
    """Rend les réglages que le tableau fait varier, dans l'ordre du croisement.

    ① RÔLE — Dire, à UN SEUL endroit, quels réglages sont croisés : les obligatoires, puis les facultatifs présents.
    ② CONTEXTE D'APPEL — `decliner` ; `main` (le bilan affiché) ; `TRIER_LES_VARIANTES.essais_de_l_idee_non_rejoues`.
    ③ ENTRÉE — `par` : {parametre : ligne du tableau}.
    ④ CONDITIONS D'ENTRÉE — Le tableau a passé `verifier`.
    ⑤ SORTIE — UNE valeur : un tuple de noms de réglages.
      [rend: 1]
    ⑥ TRAITEMENT — OBLIGATOIRES, puis chaque FACULTATIFS, puis l'achat à prix fixé (A-1666), puis chaque « signal.<nom> » (ordre du tableau), dont la ligne
      existe et est jouable.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un tableau sans « quand jouer » doit rendre les mêmes colonnes et les mêmes numéros qu'avant.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return OBLIGATOIRES + tuple(p for p in FACULTATIFS + (ACHAT,) + tuple(q for q in par if str(q).startswith(PREFIXE_DU_SIGNAL))
                                if p in par and par[p].get("jouable") == "OUI")


def texte_du_signal(fiche, choisis):
    """Rend le texte `reglages_signal` d'une version : celui de la fiche, avec les réglages choisis.

    ① RÔLE — Écrire à un seul endroit la case du signal d'une version.
    ② CONTEXTE D'APPEL — `decliner`, une fois par version, quand un réglage du signal varie.
    ③ ENTRÉE — `fiche` : la ligne du registre · `choisis` : {nom : (clé, texte JSON)} rendus par `normaliser`.
    ④ CONDITIONS D'ENTRÉE — Le tableau a passé `verifier`.
    ⑤ SORTIE — UNE valeur : le JSON. Tous les choix égaux à la fiche → son texte même, à l'octet.
      [rend: 1]
    ⑥ TRAITEMENT — Une valeur égale à celle de la fiche garde l'écriture de la fiche ; un réglage que la fiche ne nomme pas
      et dont la valeur choisie est celle par défaut reste non nommé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — L'empreinte des réglages lit ce texte : « 5 » et « 5.0 », ou « achat » absent et « passage », joueraient
      la même chose sous deux empreintes, et la version identique à la fiche ne serait plus reconnue.
    ⑨ CE QUI CLOCHE — Deux FICHES qui diffèrent seulement par un défaut nommé ou tu gardent deux empreintes (déjà vrai avant).
    ⑩ EFFET — Celui de `PREPARER.reglages_du_signal`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import JUGE_DES_STRATEGIES as _J   # la seule lecture des colonnes du signal d'une fiche (A-542, R-708)
    texte = _J.declaration_du_signal(fiche)[2]
    changes = {n: json.loads(x[1]) for n, x in choisis.items() if x[0] != valeur_au_registre(PREFIXE_DU_SIGNAL + n, fiche)}
    return json.dumps(dict(_J.reglages_du_texte(texte), **changes), ensure_ascii=False) if changes else texte


def decliner(lignes, fiche_du_registre=None):
    """Croise les valeurs des réglages en versions figées.

    ① RÔLE — Le cœur du programme : toutes les combinaisons, chacune numérotée.
    ② CONTEXTE D'APPEL — `main`, une fois, après `verifier` ; les épreuves aussi.
    ③ ENTRÉE — `lignes` : un tableau qui a passé `verifier` · `fiche_du_registre` : la ligne du registre, EXIGÉE quand un
      réglage du signal varie (25-12-2026, A-542) : la colonne `reglages_signal` se bâtit sur la sienne.
    ④ CONDITIONS D'ENTRÉE — `verifier(lignes)` est vide.
    ⑤ SORTIE — DEUX valeurs : la liste des colonnes, et la liste des versions
      (identifiant, stratégie, essai, tp, sl, horizon, univers, nombre de versions
      de l'essai, et « OUI » pour la version identique à la fiche).
      [rend: 2]
    ⑥ TRAITEMENT — ① prendre tp, sl, horizon, univers dans cet ordre fixe ·
      ② produit cartésien des valeurs normalisées · ③ numéroter sur quatre
      chiffres, davantage si besoin · ④ marquer la version de la fiche · ⑤ les réglages du signal croisés s'écrivent
      ensemble, dans la colonne `reglages_signal` (`texte_du_signal`).
    ⑦ UNITÉ — Voir ⑦ de l'en-tête.
    ⑧ POURQUOI — L'ordre fixe des réglages et l'ordre des valeurs du tableau font
      que le même tableau donne toujours les mêmes identifiants.
    ⑨ CE QUI CLOCHE — Changer l'ordre des valeurs dans le tableau change les
      numéros : un tableau validé ne doit plus être modifié, un nouvel essai prend
      un nouveau numéro.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    par = {l["parametre"]: l for l in lignes}
    strat, essai = lignes[0]["strategie"], lignes[0]["essai"]
    croises = croises_du_tableau(par)
    du_signal = [p for p in croises if p.startswith(PREFIXE_DU_SIGNAL)]
    if du_signal and fiche_du_registre is None:
        raise ValueError("un réglage du signal varie : la fiche du registre est exigée pour écrire la colonne %s" % COLONNE_DU_SIGNAL)
    listes, fiche = [], []
    for p in croises:
        vals = [normaliser(p, v) for v in par[p]["valeurs_a_essayer"].split(";") if v.strip()]
        listes.append(vals)
        fiche.append(normaliser(p, par[p]["valeur_fiche"])[0])
    total = 1
    for v in listes:
        total *= len(v)
    largeur = max(4, len(str(total)))
    colonnes = ["id_version", "strategie", "essai"] + [p for p in croises if p not in du_signal] + (
        [COLONNE_DU_SIGNAL] if du_signal else []) + ["versions_dans_l_essai", "version_de_la_fiche"]
    versions = []
    for i, combo in enumerate(itertools.product(*listes), start=1):
        v = {"id_version": "%s-%s-%0*d" % (strat, essai, largeur, i), "strategie": strat, "essai": essai}
        v.update({p: x[1] for p, x in zip(croises, combo) if p not in du_signal})
        if du_signal:
            v[COLONNE_DU_SIGNAL] = texte_du_signal(fiche_du_registre, {
                p[len(PREFIXE_DU_SIGNAL):]: x for p, x in zip(croises, combo) if p in du_signal})
        v["versions_dans_l_essai"] = str(total)
        v["version_de_la_fiche"] = "OUI" if [x[0] for x in combo] == fiche else ""
        versions.append(v)
    return colonnes, versions


def main(argv):
    """Enchaîne lecture, vérification, croisement, écriture et relecture.

    ① RÔLE — Le point d'entrée du programme.
    ② CONTEXTE D'APPEL — Le lancement en ligne de commande ; les épreuves l'appellent aussi.
    ③ ENTRÉE — `argv` : les trois arguments, sans le nom du programme.
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête.
    ⑤ SORTIE — UNE valeur : le code de sortie 0, 1 ou 2.
      [rend: 1]
    ⑥ TRAITEMENT — ① arguments · ② lire le tableau, la fiche (sa DERNIÈRE ligne par
      `fiches_des_lignes` du contrat : n°83, depuis le 05-11-2026), le référentiel ·
      ③ vérifier, refuser au moindre motif ·
      ④ décliner · ⑤ écrire en mode exclusif · ⑥ relire : mêmes lignes,
      identifiants uniques, une seule version de la fiche · ⑦ afficher le bilan.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La relecture prouve que le fichier écrit porte toutes les versions.
    ⑨ CE QUI CLOCHE — rien vu.
    ⑩ EFFET — Écrit un fichier nouveau ; l'efface si sa relecture échoue.
    ⑪ TERMINAISON — Rend la main avec un code ; c'est le bloc final qui sort.
      [sort: non]
    """
    if len(argv) != 3:
        print(__doc__)
        return 2
    registre, entree, dossier = argv
    refs = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(registre)), "REFERENTIEL_VALEURS*.csv")))
    if len(refs) != 1:
        print("REFUS : il faut exactement un référentiel des valeurs à côté du registre — trouvé %d" % len(refs))
        return 1
    try:
        lignes = lire_tableau(entree)
        # LA DERNIÈRE LIGNE DE L'IDENTIFIANT FAIT FOI (décision de Jean-Luc n°83 du 01-11-2026 à 12h33) : la règle
        # vit au contrat ; avant le 05-11-2026, une fiche écrite deux fois était refusée par `verifier`.
        fiche = CONTRAT.fiches_des_lignes(lire_tableau(registre)).get(lignes[0].get("strategie")) if lignes else None
        codes_connus = {(l.get("mnemonique") or "").strip().upper() for l in lire_tableau(refs[0])
                        if not (l.get("hors_univers") or "").strip()} - {""}
    except OSError as e:
        print("REFUS : %s" % e)
        return 1
    motifs = verifier(lignes, fiche, codes_connus)
    if motifs:
        print("REFUS — rien n'est décliné :")
        for m in motifs:
            print("  · " + m)
        return 1
    colonnes, versions = decliner(lignes, fiche)
    sortie = os.path.join(dossier, "COMBINATOIRE_%s_%s.csv" % (lignes[0]["strategie"], lignes[0]["essai"]))
    os.makedirs(dossier, exist_ok=True)
    try:
        with open(sortie, "x", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=colonnes)
            w.writeheader()
            w.writerows(versions)
    except FileExistsError:
        print("REFUS : %s existe déjà — un essai ne se décline qu'une fois" % sortie)
        return 1
    relu = lire_tableau(sortie)
    ids = [r["id_version"] for r in relu]
    fiche = [r["id_version"] for r in relu if r["version_de_la_fiche"] == "OUI"]
    if relu != versions or len(set(ids)) != len(ids) or len(fiche) != 1:
        os.remove(sortie)
        print("ÉCHEC : le fichier relu ne portait pas exactement les versions calculées — il est effacé : %s" % sortie)
        return 1
    print("ÉCRIT : %s" % sortie)
    print("VERSIONS : %d · réglages croisés : %s" % (len(relu), ", ".join(
        croises_du_tableau({l["parametre"]: l for l in lignes}))))
    print("VERSION IDENTIQUE À LA FICHE : %s" % fiche[0])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
