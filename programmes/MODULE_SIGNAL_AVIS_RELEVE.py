#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_AVIS_RELEVE.py — Jeu 24-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat de l'idée C-128 du catalogue, « une banque relève son avis » : une banque qui ne conseillait pas l'action se met à la conseiller.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

ÉTAT AU 01-01-2027 : PRÉPARÉ, NON JOUÉ. Aucun gain n'a été calculé ni regardé pour cette idée. La fiche AVIS-RELEVE-540 est
préparée sur la branche travail-reserve-1. L'accord avant chaque test, demandé par A-1647 ⑦, ne l'est plus pour les étapes
normales du circuit sur 2000-2018 (Jean-Luc, 30-12-2026, A-1697) ; l'examen final le demande toujours. Reste à répondre avant
le premier test : la question sur R-207, au ⑨ ④.

COMMENT UNE FICHE LE NOMME (A-542, 30-10-2026) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_AVIS_RELEVE.py
    fonction_signal   = signaux_avis_releve
    reglages_signal   = {"memoire_jours": 540}
    donnees_demandees = cours + cours de toutes les valeurs + avis des banques

① RÔLE — Signaler le soir où l'on apprend qu'une banque passe à l'achat, si son avis d'avant était neutre ou à la vente, est
  daté, et a `memoire_jours` jours au plus (déclaration du 24-12-2026, version 3, 03h37, écrite avant tout calcul de gain).
  L'achat est à l'ouverture du lendemain ; c'est le juge qui le fait (R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; appelé par `jouer` du juge,
  une fois par morceau de série de chaque valeur. Épreuves : tests/EPREUVES_DES_SIGNAUX_DES_AVIS_Jeu_24-12-2026.py.
③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : un `MarcheVuParUneValeur` du juge, qui rend les avis soir par
  soir · un réglage lu dans la fiche, sans valeur par défaut : `memoire_jours`.
④ CONDITIONS D'ENTRÉE — `memoire_jours` entier ≥ 1 ; la fiche demande les avis des banques. Tout manquement LÈVE ValueError.
⑤ SORTIE — Le module expose `signaux_avis_releve` et `memoire_signaux_avis_releve`. [rend: 2]
⑥ TRAITEMENT — Chaque soir de la série : les avis devenus connus CE soir-là ; signaler s'il en est un qui convient.
⑦ UNITÉ — `memoire_jours` en jours de calendrier.
⑧ POURQUOI —
  L'IDÉE. Une banque conseille une action qu'elle ne conseillait pas ; ses clients suivent peu à peu. Celui qui perd vend
  pendant qu'ils achètent encore.
  ON LIT LES CASES DE LA TABLE, ON NE REFAIT PAS LA SUITE DES AVIS : `avis_apres`, `avis_avant`, `jours_depuis_l_avis_avant`,
  `seance_connue`. La refaire donnait 693 ou 721 achats au lieu de 651 selon la façon de couper la suite (R-708).
  LE SOIR EST CELUI OÙ L'AVIS EST CONNU, pas celui de sa publication : sans heure, un avis du jour J a pu paraître après la
  clôture ; il est connu au soir de la séance suivante.
  L'AVIS D'AVANT DATÉ, 540 JOURS AU PLUS : quand un titre dit « relève », l'avis d'avant le confirme 247 fois sur 255 s'il a
  trois mois au plus, 95 fois sur 188 au-delà d'un an. 540 est repris de l'expert.
  PAS DE COURS CE SOIR-LÀ, PAS DE SIGNAL : la séance n'est pas dans la série, l'avis connu ce jour-là n'est pas repris plus tard.
  LES BANQUES : BNP Paribas, Société Générale, Crédit Agricole et AXA sont exclues (R-204). Le juge ne les écarte pas. Leur
  liste vient de la LOI et non de la fiche : la moulinette ne doit pas pouvoir la faire varier. R-204 EST SUIVIE À LA LETTRE :
  NATIXIS N'EST PAS ÉCARTÉE, puisque R-204 ne la nomme pas, comme dans MODULE_SIGNAL_NOUVELLE_VENDUE.py. Jusqu'au 01-01-2027
  ce module l'écartait, par un choix du Chat ; les 651 achats sont les mêmes (recompté ce jour). L'écarter reste une décision
  ouverte de Jean-Luc (BACKLOG A-1647 ⑪).
⑨ CE QUI CLOCHE — ① Un relèvement que les sources ont manqué est vu en retard, à l'avis suivant. ② La table s'arrête en
  octobre 2026 et n'est pas remplie chaque soir : le signal ne sait pas vivre en direct. ③ L'appartenance à l'indice est
  vérifiée par le juge au jour de l'achat, pas ici. ④ Que R-207 (« jamais de lien consensus dans les stratégies
  quantitatives ») vise la moyenne des analystes et non l'avis daté d'une banque est une lecture du Chat, à confirmer par
  Jean-Luc avant le premier test (A-1647).
⑩ EFFET — Aucun : bibliothèque standard seule ; n'ouvre aucun fichier.
⑪ TERMINAISON — Rend la main. [sort: non]
"""

# Les quatre valeurs de R-204, sous la clé que le juge donne à chaque valeur ; l'épreuve les confronte à la ligne du REGISTRE.
EXCLUES_PAR_R204 = frozenset({"BNP_PARIBAS", "SOCIETE_GENERALE", "CREDIT_AGRICOLE_SA", "AXA"})


def _controler_reglages(memoire_jours):
    """Refuse un réglage mal formé.

    ① RÔLE — La seule écriture du contrôle.
    ② CONTEXTE D'APPEL — `signaux_avis_releve`, `memoire_signaux_avis_releve`.
    ③ ENTRÉE — `memoire_jours`.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — entier ≥ 1 ; un booléen est refusé (en Python, vrai vaut 1).
    ⑦ UNITÉ — Jours de calendrier.
    ⑧ POURQUOI — Une valeur mal tapée doit arrêter le jeu, pas être devinée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    if isinstance(memoire_jours, bool) or not isinstance(memoire_jours, int) or memoire_jours < 1:
        raise ValueError("signaux_avis_releve : memoire_jours doit être un entier d'au moins 1 (lu %r)" % (memoire_jours,))


def signaux_avis_releve(ohlcv, marche, memoire_jours):
    """Rend les séances au soir desquelles on apprend qu'une banque passe à l'achat.

    ① RÔLE — Décider les achats de l'idée C-128.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche` ; les épreuves.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : `MarcheVuParUneValeur`, horloge ouverte sur cette série ·
      `memoire_jours` : l'âge maximal de l'avis d'avant.
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête ; `marche` n'est pas None.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang, "banques": celles qui relèvent ce soir-là}, vide si aucune.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler · ② une valeur exclue : liste vide · ③ chaque soir, garder les avis connus ce soir-là dont
      `avis_apres` est acheter, `avis_avant` conserver ou vendre, et l'âge connu et ≤ `memoire_jours` ; plusieurs banques
      le même soir : un seul signal.
    ⑦ UNITÉ — `i` : rang dans la série reçue.
    ⑧ POURQUOI — Voir l'en-tête.
    ⑨ CE QUI CLOCHE — Voir l'en-tête.
    ⑩ EFFET — Avance l'horloge du marché.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(memoire_jours)
    if marche is None:
        raise ValueError("signaux_avis_releve : les avis des banques manquent (marche vaut None)")
    if marche.valeur in EXCLUES_PAR_R204:
        return []
    for i in marche.soirs():
        banques = [a["banque"] for a in marche.avis(ohlcv[i]["date"])
                   if a["avis_apres"] == "acheter" and a["avis_avant"] in ("conserver", "vendre")
                   and a["jours_depuis_l_avis_avant"] is not None and a["jours_depuis_l_avis_avant"] <= memoire_jours]
        if banques:
            marche.signaler(banques=sorted(banques))
    return marche.signaux


def memoire_signaux_avis_releve(memoire_jours):
    """Rend le nombre de séances de cours, jour décidé compris, que la décision lit.

    ① RÔLE — Déclarer la mémoire du signal, pour l'épreuve d'arrivée des signaux (décision de Jean-Luc du 06-11-2026 à 19h41).
    ② CONTEXTE D'APPEL — `memoire_declaree` de cette épreuve, qui la trouve par son nom.
    ③ ENTRÉE — `memoire_jours`.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : 1, le soir décidé.
      [rend: 1]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — L'âge de l'avis d'avant est écrit dans la table ; aucun cours passé n'est lu.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(memoire_jours)
    return 1
