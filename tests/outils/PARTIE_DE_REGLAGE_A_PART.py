#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PARTIE_DE_REGLAGE_A_PART — Lun 28-12-2026 (Paris) · outil d'épreuve. Simulation uniquement : aucun ordre réel.

① RÔLE — Dire, SANS AUCUN PROGRAMME DU CIRCUIT, où la partie de réglage d'une fiche doit s'arrêter : la dernière séance que
  la moulinette a le droit de lire, et la dernière qu'elle DOIT lire.
② CONTEXTE D'APPEL — Trois épreuves : EPREUVES_DE_LA_PARTIE_DE_REGLAGE, EPREUVES_DU_JUGE_QUAND_JOUER (Q4) et
  EPREUVES_DU_SIGNAL_NOMME (E3).
③ ENTRÉE — Voir `partie_de_reglage`.
④ CONDITIONS D'ENTRÉE — Les dates s'écrivent AAAA-MM-JJ.
⑤ SORTIE — Voir `partie_de_reglage`.
⑥ TRAITEMENT — Des rangs dans une liste de dates ; aucun import du dépôt, aucun cours lu, aucune stratégie jouée.
⑦ UNITÉ — Des séances de bourse.
⑧ POURQUOI — Relecture neuve du 28-12-2026 : les épreuves reprenaient les bornes que la moulinette ANNONCE et ne refusaient
  qu'un dépassement ; une moulinette coupée à 45 % des séances restait verte trois fois. L'attendu se calcule donc ici, à
  part, et les épreuves exigent l'ÉGALITÉ. C'est une seconde écriture de la règle, voulue : un témoin indépendant.
⑨ CE QUI CLOCHE — Si la loi change la bande ou la part de 70 %, cet outil rougit partout : c'est voulu, il se change avec elle.
⑩ EFFET — Aucun.
⑪ TERMINAISON — Rend la main.
  [sort: non]
"""
FRONTIERE_DECIDEE = "2018-10-15"   # Jean-Luc, 02-12-2026 à 17h07 (BACKLOG A-1155) ; recopiée exprès : témoin indépendant
BANDE_MINIMALE = 21                # séances (A-305 ②, validé par Jean-Luc le 28-08-2026)


def partie_de_reglage(seances, bornes, horizon_le_plus_long):
    """Rend (dernière séance à lire, frontière) d'une fiche, comptées à la main sur le calendrier des cours.

    ① RÔLE — L'attendu des trois épreuves. ② CONTEXTE D'APPEL — voir l'en-tête.
    ③ ENTRÉE — `seances` : les dates des cours lus, toutes valeurs réunies · `bornes` : (début, fin) de la fiche ·
      `horizon_le_plus_long` : le plus long des délais CHIFFRÉS des versions, en séances (0 si toutes sont « aucune »).
    ④ CONDITIONS D'ENTRÉE — Assez de séances avant la frontière pour la bande (sinon IndexError ou ValueError).
    ⑤ SORTIE — DEUX valeurs : la dernière séance à lire ; la frontière 70/30. [rend: 2]
    ⑥ TRAITEMENT — la frontière est la date DÉCIDÉE si la fiche commence avant elle ; sinon (fiche de 2024 et après, que la
      date décidée ne peut pas couper) la séance de rang int(0,70 × nombre), la règle dont la date décidée est sortie ;
      la dernière séance à lire précède les max(21, délai) séances retirées avant la frontière.
    ⑦ UNITÉ — séances. ⑧ POURQUOI — voir l'en-tête. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou
      lève. [sort: non]
    """
    cal = sorted({d for d in seances if bornes[0] <= d <= bornes[1]})
    rang = cal.index(FRONTIERE_DECIDEE) if bornes[0] < FRONTIERE_DECIDEE <= bornes[1] else int(0.70 * len(cal))
    dernier = rang - max(BANDE_MINIMALE, horizon_le_plus_long) - 1
    if dernier < 0:
        raise ValueError("pas assez de séances avant la frontière %s" % cal[rang])
    return cal[dernier], cal[rang]


def ecarts_de_la_partie_jouee(annoncee, seances, bornes, horizon_le_plus_long):
    """Rend la liste des écarts entre la partie de réglage annoncée par la moulinette et l'attendu ; vide si elle est juste.

    ① RÔLE — La comparaison des trois épreuves, écrite une fois. ② CONTEXTE D'APPEL — voir l'en-tête.
    ③ ENTRÉE — `annoncee` : (dernière séance lue, dernier jour d'achat), ou None · le reste : voir `partie_de_reglage`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : une liste de textes. [rend: 1]
    ⑥ TRAITEMENT — la dernière séance lue ÉGALE l'attendu ; les achats s'arrêtent avant elle, au plus « délai + 1 »
      séances plus tôt (A-1100 : le recul est le délai le plus long + 1), donc ni trop tard ni trop tôt.
    ⑦ UNITÉ — séances. ⑧ POURQUOI — voir l'en-tête. ⑨ CE QUI CLOCHE — le recul exact dépend des cours de chaque valeur :
      seul son maximum est exigé. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    if not annoncee:
        return ["la moulinette n'annonce aucune partie de réglage"]
    lue, fin = annoncee
    attendue, frontiere = partie_de_reglage(seances, bornes, horizon_le_plus_long)
    if lue != attendue:
        return ["dernière séance lue %s, attendue %s (frontière %s)" % (lue, attendue, frontiere)]
    cal = sorted({d for d in seances if bornes[0] <= d <= bornes[1]})
    if fin not in cal or not 0 <= cal.index(lue) - cal.index(fin) <= horizon_le_plus_long + 1:
        return ["achats arrêtés le %s pour des cours lus jusqu'au %s : plus de %d séances" % (fin, lue, horizon_le_plus_long + 1)]
    return []
