#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_SIGNAUX_DES_AVIS — Jeu 24-12-2026 (Paris)
EN ESSAI · Rôle : éprouver les deux signaux qui lisent les avis des banques, `programmes/MODULE_SIGNAL_AVIS_RELEVE.py` (C-128)
et `programmes/MODULE_SIGNAL_NOUVELLE_VENDUE.py` (C-256), et la façon dont le juge leur donne ces avis ; prouver que
l'épreuve a des dents. SIMULATION UNIQUEMENT : aucun ordre réel.
Quand l'appeler : à chaque changement d'un des deux modules, de la vue du marché du juge, ou de la table des avis.

CE QUE CETTE ÉPREUVE NE FAIT JAMAIS (BACKLOG A-1647 ⑦ : aucun test sans l'accord de Jean-Luc) : elle ne calcule aucun gain, et
coupe tous les cours au 12-10-2018 dès leur lecture ; les années d'examen commencent plus tard. Elle n'appelle JAMAIS `jouer`
du juge sur de vrais cours : il le refuserait, à raison, sans reçu d'inscription (R-505 ③). E10 l'appelle sur des cours et des
avis inventés, datés de fin 2024 (hors de la fenêtre du regard unique, 2000-2023), en remplaçant l'achat et la vente par un simple relevé de la séance d'achat.
ELLE EST PUBLIÉE : aucun titre de presse, aucun avis réel n'y est écrit ; les cas réels sont lus dans etudes/, privé.

USAGE
    python3 tests/EPREUVES_DES_SIGNAUX_DES_AVIS_Jeu_24-12-2026.py <racine>             # les épreuves
    python3 tests/EPREUVES_DES_SIGNAUX_DES_AVIS_Jeu_24-12-2026.py <racine> --saboter   # + chaque sabotage doit rougir
    … --seules=E4,E5     # ces épreuves seulement, pour travailler ; le compte affiché le dit

LES ÉPREUVES
  E1 DEUX VRAIS CAS CALCULÉS À PART (R-732), un par signal : etudes/…/CAS_A_LA_MAIN.json, chaque chiffre avec son calcul.
  E2 C-128 : LES ACHATS UN PAR UN. Le module, appelé morceau par morceau comme le fait le juge, donne la liste même de la déclaration (651, dont 127 sans
     chevauchement) ; et tous ses signaux égalent ceux de `second_releve`, qui lit la table ligne par ligne sans son
     lecteur, refait la date où l'avis est connu, et ne passe ni par le module ni par la vue.
  E3 C-256 : pareil, 110 dont 51 ; `seconde_nouvelle` part du soir de la reprise et remonte au saut.
  E4 C-128, cas limites : 540 jours oui, 541 non ; âge inconnu, avis d'avant déjà à l'achat, arrivée à neutre : rien ; deux
     banques le même soir : un signal ; pas de cours le soir où l'avis est connu : rien, ni ce soir ni plus tard.
  E5 C-256, cas limites, sur un marché fabriqué : chaque condition, rendue fausse seule, éteint le signal ; dont l'avis
     connu un soir trop tard, 12 séances absentes admises et 13 non, 19 volumes sur 20
     admis et 18 non, 252 séances de passé admises et 251 non, deux sauts de suite.
  E6 AUCUNE CONNAISSANCE DE L'AVENIR (R-512, station ②) : sur chaque valeur, les 400 dernières séances avant le 12-10-2018 et
     400 réparties, coupées au jour décidé, donnent la même décision ; la mémoire déclarée est vérifiée par décalage. Ce
     sont les fonctions mêmes de l'épreuve d'arrivée des signaux ; seuls des cours déjà rendus par le juge y sont retenus d'une
     coupe à l'autre, jamais une réponse du signal (`marche_qui_retient`) ; deux tricheurs qui lisent demain y sont refusés.
  E7 L'HORLOGE DU JUGE : tous les soirs de toutes les valeurs, aucun avis reçu n'est connu après ce soir ; onze tricheurs
     sont refusés (lire hors de la boucle, la parcourir deux fois, signaler hier, changer la liste rendue, rouvrir l'horloge,
     …) ; les avis de deux mnémoniques réunis sous une valeur restent rangés par séance connue ; un avis
     changé par le module ne change pas la table.
  E8 LES BANQUES : la liste des deux modules est celle de R-204 au REGISTRE ; aucune ne signale ; Natixis, que R-204
     ne nomme pas, est gardée par les deux (01-01-2027 ; C-128 l'écartait avant).
  E9 réglages mal formés, marché absent : ValueError ; aucun réglage par défaut ; le réglage de la fiche commande.
  E10 LE JUGE : il accepte les deux fiches préparées ; il refuse les avis sans les cours des autres valeurs, et une donnée
     inconnue ; un signal qui lit les avis sans que la fiche les demande est refusé ; `jouer`, sur des cours
     inventés, donne les avis au signal, chargés jusqu'au dernier cours reçu et pas plus loin ; l'empreinte du
     juge que porte une déclaration datée reste calculable, et couvre le lecteur des avis.
LES SABOTAGES (--saboter) : voir SABOTAGES ; chacun change un programme en mémoire, et l'épreuve NOMMÉE doit rougir.
CODE DE SORTIE : 0 tout est vert (et chaque sabotage a mordu) ; 1 sinon ; 2 si l'épreuve ne peut pas tourner (R-734).
"""
import bisect
import collections
import csv
import datetime
import importlib.util
import inspect
import json
import os
import statistics
import sys
import types

sys.dont_write_bytecode = True
JUGE = "programmes/JUGE_DES_STRATEGIES.py"
RELEVE, NOUVELLE = "programmes/MODULE_SIGNAL_AVIS_RELEVE.py", "programmes/MODULE_SIGNAL_NOUVELLE_VENDUE.py"
ARRIVEE = "tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py"
DOSSIER = "etudes/SIGNAUX_DES_AVIS_Jeu_24-12-2026/"
TABLE = "donnees/AVIS_DES_BANQUES.csv"
DERNIERE = "2018-10-12"         # dernière séance lue
C128, C256 = "AVIS-RELEVE-540", "NOUVELLE-VENDUE-252"
COMPTES = {C128: (651, 127), C256: (110, 51)}

# Un calcul confié à `une_fois`, qui ne tient en main que le marché et le jour ; %s : la façon de savoir s'il y a un lendemain.
# Le « not » : le soir même il n'y en a pas, donc il signale ; seule la série entière, si elle recalcule, dit autrement.
TRICHEUR = """        def triche(marche, jour):
            def lire():
                %s
            return marche.une_fois(('triche', jour), lire)
        if banques and not triche(marche, ohlcv[i]['date']):"""

SABOTAGES = {
    # nom : (programme, texte, remplacement, épreuve qui doit rougir)
    "S1_avis_d_avant_ignore": (RELEVE, 'a["avis_avant"] in ("conserver", "vendre")', "True", "E4"),
    "S2_age_ignore": (RELEVE, ' and a["jours_depuis_l_avis_avant"] <= memoire_jours', "", "E4"),
    "S3_age_strict": (RELEVE, 'a["jours_depuis_l_avis_avant"] <= memoire_jours', 'a["jours_depuis_l_avis_avant"] < memoire_jours', "E4"),
    "S4_avis_repris_plus_tard": (RELEVE, 'marche.avis(ohlcv[i]["date"])', 'marche.avis(ohlcv[i - 1]["date"] if i else "")', "E4"),
    "S5_banques_admises_128": (RELEVE, "if marche.valeur in EXCLUES_PAR_R204:", "if False:", "E8"),
    "S6_natixis_ecartee": (RELEVE, "if marche.valeur in EXCLUES_PAR_R204:", 'if marche.valeur in EXCLUES_PAR_R204 or marche.valeur == "SORTIE71":', "E8"),
    "S7_arrivee_ignoree": (RELEVE, 'if a["avis_apres"] == "acheter" and', "if", "E4"),
    "S8_porteurs_ignores": (NOUVELLE, "    return c[avant[0]] > sum(", "    return True or c[avant[0]] > sum(", "E5"),
    "S10_marche_ignore": (NOUVELLE, "- 1 - medianes[jour]\n", "- 1\n", "E5"),
    "S11_volume_ignore": (NOUVELLE, " or w[jour] < volume * statistics.mean(volumes)", "", "E5"),
    "S12_sans_avis": (NOUVELLE, "if len(ont_parle) >= banques and _saut(", "if _saut(", "E5"),
    "S13_avis_du_lendemain_oublie": (NOUVELLE, "min(reprise + avis_seances_apres, i)", "reprise", "E5"),
    "S14_retour_au_depart_admis": (NOUVELLE, "or c[i] <= c[n - 1] ", "", "E5"),
    "S15_attente_sans_fin": (NOUVELLE, "i - n > attente or ", "", "E5"),
    "S16_depassement_admis": (NOUVELLE, " or (c[i] > c[n] and not recul)", "", "E5"),
    "S17_dans_la_serie_coupee": (NOUVELLE, "sienne = marche.membres(jour, periode + 1).get(marche.valeur)",
                                 "sienne = [b for b in marche.serie if b['date'] <= jour]", "E3"),
    "S18_seances_manquantes_admises": (NOUVELLE, "len(pleines) < seances_minimum or not ecart", "not ecart", "E5"),
    "S25_volumes_manquants_admis": (NOUVELLE, "len(volumes) < volumes_minimum or ", "", "E5"),
    "S26_un_jour_de_trop": (NOUVELLE, "    if len(avant) < periode:", "    if len(avant) <= periode:", "E5"),
    "S19_banques_admises_256": (NOUVELLE, "if marche.valeur in EXCLUES_PAR_R204:", "if False:", "E8"),
    "S20_ecart_type_de_l_echantillon": (NOUVELLE, "statistics.pstdev(ecart)", "statistics.stdev(ecart) * 1.02", "E3"),
    # S21 demande le lendemain du SAUT, déjà passé le soir décidé : tous les signaux s'éteignent, et E6 rougit sur leur nombre, pas
    # sur une date. Les vrais « demain » de C-256 sont U1 et U2 (superviseur du 28-12-2026, D4).
    "S21_lit_le_marche_de_demain": (NOUVELLE, "membres = marche.membres(jour, 2)",
                                    "membres = marche.membres((datetime.date.fromisoformat(jour) + datetime.timedelta(1)).isoformat(), 2)", "E6"),
    "S22_cours_de_demain": (RELEVE, "        if banques:", "        if banques and ohlcv[min(i + 1, len(ohlcv) - 1)]['close'] >= ohlcv[i]['close']:", "E6"),
    # U1 : C-256 lit la clôture du lendemain. U2 : il lit la FIN de la série par une méthode, sous une clé sans jour ; la mémoire
    # rapide d'avant, qui retenait des réponses du signal, laissait passer U2 (même superviseur, D1).
    "U1_256_lit_demain": (NOUVELLE, "            if len(ont_parle) >= banques and _saut(",
                          "            if ohlcv[min(i + 1, len(ohlcv) - 1)]['close'] >= c[i] and len(ont_parle) >= banques and _saut(", "E6"),
    "U2_256_lit_la_fin_par_une_methode": (NOUVELLE, "            if len(ont_parle) >= banques and _saut(", """            class Etat:
                def __init__(self, s): self.s = s
                def lire(self): return self.s[-1]['close'] <= 1.05 * self.s[-min(7, len(self.s))]['close']
            if len(ont_parle) >= banques and _saut(marche, saut, periode, ecarts, volume, moyenne_volume, seances_minimum, volumes_minimum) and marche.une_fois(('forme', marche.valeur), Etat(ohlcv).lire) and _saut(""", "E6"),
    # CINQ FAÇONS DE LIRE DEMAIN dans C-128, que la première mémoire rapide de E6 cachait (relecteur du 28-12-2026, C1)
    "T1_demain_refus_avale": (RELEVE, "        if banques:", TRICHEUR % (
        "try:\n                    return any(marche.membres((datetime.date.fromisoformat(jour) + datetime.timedelta(n)).isoformat(), 1) for n in range(1, 6))\n"
        "                except ValueError:\n                    return False"), "E6"),
    "T2_serie_posee_sur_le_marche": (RELEVE, "        if banques:", "        marche.serie = ohlcv\n" + TRICHEUR % "return marche.serie[-1]['date'] > jour", "E6"),
    "T3_lit_la_fin_du_marche": (RELEVE, "        if banques:", TRICHEUR % "return marche.fin > jour", "E6"),
    "T4_serie_posee_dans_le_module": (RELEVE, "        if banques:", "        globals()['_SERIE'] = ohlcv\n" + TRICHEUR % "return _SERIE[-1]['date'] > jour", "E6"),
    "T5_fin_glissee_dans_la_memoire": (RELEVE, "        if banques:", "        marche.faits['fin'] = ohlcv[-1]['date']\n" + TRICHEUR % "return marche.faits['fin'] > jour", "E6"),
    "S23_memoire_trop_courte": (NOUVELLE, "return periode + 1 + attente", "return 2", "E6"),
    "S24_seuil_en_dur": (RELEVE, "<= memoire_jours]", "<= 540]", "E9"),
    "J1_avis_de_demain": (JUGE, "bisect.bisect_right(dates, soir)]]", "bisect.bisect_right(dates, soir) + 1]]", "E7"),
    "J2_horloge_ignoree": (JUGE, "journal[\"avis_lus\"] and [x", "False and [x", "E7"),
    "J3_second_parcours_admis": (JUGE, "if self._dates is None or self._soir is not None:", "if self._dates is None:", "E7"),
    "J4_lecture_hors_de_la_boucle": (JUGE, "or self._soir >= len(self._dates):", "or False:", "E7"),
    "J5_avis_non_demandes_donnes": (JUGE, "if demande_les_avis(fiche) and _fins:", "if _vue is not None and _fins:", "E10"),
    "J6_avis_seuls_admis": (JUGE, "if demande_les_avis(fiche) and not demande_les_autres(fiche):", "if False:", "E10"),
    "J7_avis_non_coupes": (JUGE, "fn.racine, max(_fins), mnemo)", "fn.racine, '2026-10-01', mnemo)", "E10"),
    "J8_date_de_publication": (JUGE, 'return {v: ([r["seance_connue"] for r in avis], avis)', 'return {v: ([r["date_publication"] for r in avis], avis)', "E7"),
    "J10_seul_le_nombre_compte": (JUGE, "[x[\"i\"] for x in resultat] != journal[\"rangs\"]", "len(resultat) != len(journal[\"rangs\"])", "E7"),
    "J11_horloge_rouverte_admise": (JUGE, "marche._journal is not journal or", "False or", "E7"),
    "J12_avis_non_ranges": (JUGE, "        avis.sort(key=lambda r: r[\"seance_connue\"])\n", "        pass\n", "E7"),
    "J9_avis_non_copies": (JUGE, "return [dict(r) for r in lignes[", "return [r for r in lignes[", "E7"),
}


def charger(racine, chemin, nom, avant=None, apres=None):
    """Charge un programme depuis son texte, changé en mémoire si on le demande.

    ① RÔLE — jouer le vrai programme, ou une copie sabotée, sans écrire de fichier. ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine`, `chemin`, `nom` ; `avant`, `apres` : le morceau à remplacer. ④ CONDITIONS D'ENTRÉE — `avant` y est
    une fois. ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT — compiler, exécuter. ⑦ UNITÉ — —
    ⑧ POURQUOI — un sabotage qui ne s'applique plus doit se voir : LookupError, code 2. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — exécute le programme. ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    p = os.path.join(racine, chemin)
    with open(p, encoding="utf-8") as h:
        texte = h.read()
    if avant is not None:
        if texte.count(avant) != 1:
            raise LookupError("sabotage inapplicable : %r trouvé %d fois" % (avant, texte.count(avant)))
        texte = texte.replace(avant, apres)
    m = types.ModuleType(nom)
    m.__file__, m.datetime = p, datetime
    sys.modules[nom] = m
    exec(compile(texte, p, "exec"), m.__dict__)
    return m


def leve(f, genre=ValueError):
    """Dit si un appel lève l'erreur attendue. ① RÔLE — les refus en une ligne. ② CONTEXTE D'APPEL — E7, E9, E10.
    ③ ENTRÉE — `f` ; `genre`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai ou faux. [rend: 1]
    ⑥ TRAITEMENT — appeler. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — toute autre erreur compte comme « pas de refus ».
    ⑩ EFFET — celui de `f`. ⑪ TERMINAISON — rend la main. [sort: non]"""
    try:
        f()
    except genre:
        return True
    except Exception:
        return False
    return False


def sans_chevauchement(rangs, duree):
    """Compte les achats quand on n'en tient qu'un à la fois. ① RÔLE — les 127 et 51 de la déclaration. ② CONTEXTE D'APPEL — E2,
    E3. ③ ENTRÉE — `rangs` : séances de signal ; `duree` : 20. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1]
    ⑥ TRAITEMENT — passer au premier signal plus de `duree` séances après le précédent retenu. ⑦ UNITÉ — séances.
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — suppose que chaque position dure 20 séances. ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    compte, libre = 0, -1
    for r in sorted(set(rangs)):
        if r > libre:
            compte, libre = compte + 1, r + duree
    return compte


def avis_bruts(racine, cal, cle):
    """Lit la table sans son lecteur, et refait la séance où chaque avis est connu.

    ① RÔLE — La donnée du second chemin. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `racine` · `cal` : les séances officielles ·
    `cle` : mnémonique → clé de valeur. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : {clé : [(publié le, rang du soir où
    il est connu, ligne)]}. [rend: 1] ⑥ TRAITEMENT — sans heure ou après 17h30 : première séance APRÈS la publication ; sinon
    celle du jour. ⑦ UNITÉ — rangs. ⑧ POURQUOI — la colonne `seance_connue` n'est pas lue : une faute y serait vue.
    ⑨ CE QUI CLOCHE — la fermeture avancée des 24 et 31 décembre n'est pas refaite (aucune heure ces jours-là avant 2018).
    ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main. [sort: non]"""
    out = collections.defaultdict(list)
    with open(os.path.join(racine, TABLE), encoding="utf-8", newline="") as h:
        for r in csv.DictReader(h):
            d = r["date_publication"]
            tot = r["heure"] and r["heure"] < "17:30"
            k = (bisect.bisect_left if tot else bisect.bisect_right)(cal, d)
            if k < len(cal):
                out[cle(r["mnemonique"])].append((d, k, r))
    return out


def second_releve(series, bruts, exclues, g):
    """C-128 par un second chemin. ① RÔLE — référence d'E2. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `series` : clé → {rang : …} ·
    `bruts` · `exclues` · `g`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : l'ensemble des (rang, clé). [rend: 1]
    ⑥ TRAITEMENT — avis par avis, au lieu de soir par soir ; l'avis d'avant est aussi retrouvé dans la table, à sa date.
    ⑦ UNITÉ — rangs. ⑧ POURQUOI — l'ordre de lecture est l'inverse de celui du module. ⑨ CE QUI CLOCHE — les cases de la table
    sont crues ; leur fabrication a sa propre épreuve. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    trouves = set()
    for v, L in bruts.items():
        if v in exclues or v not in series:
            continue
        dates = {(r["banque"], d) for d, _k, r in L}
        for d, k, r in L:
            age = r["jours_depuis_l_avis_avant"]
            if r["avis_apres"] != "acheter" or r["avis_avant"] not in ("conserver", "vendre") or not age:
                continue
            hier = (datetime.date.fromisoformat(d) - datetime.timedelta(int(age))).isoformat()
            if int(age) <= g["memoire_jours"] and k in series[v] and (r["banque"], hier) in dates:
                trouves.add((k, v))
    return trouves


def seconde_nouvelle(series, dans, bruts, exclues, n, g):
    """C-256 par un second chemin.

    ① RÔLE — référence d'E3. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `series` : clé → {rang : (clôture, volume)} · `dans(v, k)` ·
    `bruts` · `exclues` · `n` : nombre de séances · `g`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : l'ensemble des
    (rang, clé). [rend: 1] ⑥ TRAITEMENT — à l'envers : partir de chaque soir, remonter au dernier saut dont il est la
    première reprise ; le calendrier est l'officiel ; pas de module ni de vue. ⑦ UNITÉ — rangs. ⑧ POURQUOI — le module avance,
    celui-ci recule. ⑨ CE QUI CLOCHE — même lecteur de cours que le juge. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    C = {v: [s.get(k, (0, 0))[0] for k in range(n)] for v, s in series.items()}
    W = {v: [s.get(k, (0, 0))[1] for k in range(n)] for v, s in series.items()}
    var = {v: [None] + [b / a - 1 if a and b else None for a, b in zip(c, c[1:])] for v, c in C.items()}
    med = []
    for k in range(n):
        z = [var[v][k] for v in C if var[v][k] is not None and dans(v, k)]
        med.append(statistics.median(z) if z else 0)
    p, trouves = g["periode"], set()

    def saut(v, i):
        """Dit si i est un saut : None, ou (porteurs gagnants). [rend: 1] [sort: non]"""
        c, w = C[v], W[v]
        if i < p or not (dans(v, i) and c[i] and c[i - 1] and w[i]):
            return None
        m = g["moyenne_volume"]
        z = [x for x in w[i - m:i] if x]
        if len(z) < g["volumes_minimum"] or w[i] * len(z) < g["volume"] * sum(z):
            return None
        ok = [k for k in range(i - p, i) if c[k] and w[k]]
        e = [var[v][k] - med[k] for k in range(i - p + 1, i) if var[v][k] is not None]
        if len(ok) < g["seances_minimum"] or var[v][i] - med[i] <= g["ecarts"] * statistics.pstdev(e):
            return None
        return c[i - 1] * sum(w[k] for k in ok) > sum(c[k] * w[k] for k in ok)
    for v, c in C.items():
        if v in exclues:
            continue
        for j in range(p + 2, n):
            if not c[j] or not c[j - 1] or c[j] <= c[j - 1]:
                continue
            for i in range(j - 2, max(p - 1, j - g["attente"] - 1), -1):
                m = c[i + 1:j + 1]
                if not c[i - 1] or min(m) <= c[i - 1]:
                    continue
                reculs = [k for k in range(i + 1, j) if c[k] < c[k - 1] and c[k] < c[i]]
                if not reculs or any(c[k] > c[i] for k in range(i + 1, reculs[0])) \
                        or any(c[k] > c[k - 1] for k in range(reculs[0] + 1, j)):
                    continue
                gagnants = saut(v, i)
                if gagnants is None:
                    continue
                parle = {r["banque"] for d, k, r in bruts.get(v, ()) if k <= j and CAL[i] <= d <= CAL[min(i + g["avis_seances_apres"], j)]}
                if gagnants and len(parle) >= g["banques"]:
                    trouves.add((j, v))
                break
    return trouves


CAL = []        # les séances officielles, posées par `main`


def relever(J, module, fonction, reel, reglages, racine, debut):
    """Appelle un signal morceau par morceau comme le juge, et rend ce qu'il décide.

    ① RÔLE — les achats possibles, sans jouer. ② CONTEXTE D'APPEL — E2, E3. ③ ENTRÉE — `J` · `module`, `fonction` · `reel` ·
    `reglages` · `racine` · `debut` : la première séance de la fiche. ④ CONDITIONS D'ENTRÉE — cours coupés à DERNIERE.
    ⑤ SORTIE — DEUX valeurs : tous les signaux, puis les achats possibles, {(date du signal, valeur)}. [rend: 2]
    ⑥ TRAITEMENT — les gestes de `jouer` : `couper_aux_trous`, `SignalNomme`, la vue neuve par morceau, les avis par
    `avis_pour_le_signal`. Un achat est possible si le signal est dans la période, si la séance d'après a une ouverture et si
    la valeur y est dans l'indice (`achat_admis` du juge ; R-601, R-114). ⑦ UNITÉ — dates. ⑧ POURQUOI — A-1647 ⑦ : aucun test.
    ⑨ CE QUI CLOCHE — recopie l'ordre des gestes de `jouer` ; E10 éprouve `jouer` lui-même sur des cours inventés.
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    cours, lecture, signaux, achats = reel["cours"], reel["lecture"], set(), set()
    vue = J.VueDuMarche(cours, reel["univers"], lecture)
    vue.avis_connus = J.avis_pour_le_signal(racine, DERNIERE, reel["mnemo"])

    def espion(ohlcv, marche, **g):
        """Donne au sabotage S17 la série coupée. [rend: 1] [sort: non]"""
        marche.serie = ohlcv
        return getattr(module, fonction)(ohlcv, marche, **g)
    sig = J.SignalNomme(espion, reglages, "épreuve", racine=racine)
    for v in reel["univers"]:
        rang = {b["date"]: k for k, b in enumerate(cours[v])}
        for s in J.couper_aux_trous(cours[v], lecture["trous"].get(v, [])):
            for x in sig(s, vue.pour(v)):
                d = s[x["i"]]["date"]
                signaux.add((d, v))
                j, k = rang[d] + 1, bisect.bisect_right(CAL, d)
                if d >= debut and j < len(cours[v]) and cours[v][j]["date"] == CAL[k] and cours[v][j].get("open") \
                        and J.achat_admis(v, cours[v], j, lecture):
                    achats.add((d, v))
    return signaux, achats


def jours(n, fin="2014-03-12"):
    """Rend n jours de semaine finissant à `fin`. ① RÔLE — un calendrier fabriqué. ② CONTEXTE D'APPEL — E4, E5, E7, E9. ③ ENTRÉE — `n`,
    `fin`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — reculer. ⑦ UNITÉ — jours. ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    d, out = datetime.date.fromisoformat(fin), []
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d -= datetime.timedelta(1)
    return out[::-1]


def un_avis(publie, connu, banque="Banque Alpha", avant="conserver", apres="acheter", age=100):
    """Fabrique un avis inventé. ① RÔLE — E4, E5, E7. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — les cases. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un avis tel que le lecteur le rend. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — rend la main. [sort: non]"""
    return {"banque": banque, "date_publication": publie, "seance_connue": connu, "avis_avant": avant, "avis_apres": apres,
            "jours_depuis_l_avis_avant": age}


def poser(vue, avis):
    """Pose des avis inventés sur la valeur X d'une vue. ① RÔLE — E4, E5, E7, E9. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — `vue`,
    `avis`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la vue. [rend: 1] ⑥ TRAITEMENT — trier par séance connue.
    ⑦ UNITÉ — — ⑧ POURQUOI — la forme même de `avis_pour_le_signal`. ⑨ CE QUI CLOCHE — — ⑩ EFFET — change la vue.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    avis = sorted(avis, key=lambda a: a["seance_connue"])
    vue.avis_connus = {"X": ([a["seance_connue"] for a in avis], avis)}
    return vue


def marche_qui_retient(A):
    """Rend la classe `SignalDansLeMarche` de l'épreuve d'arrivée, qui en plus retient les COURS déjà rendus par le juge.

    ① RÔLE — Jouer E6 plus vite : la médiane du marché demande, à chaque coupe, les deux mêmes séances de toutes les valeurs.
    ② CONTEXTE D'APPEL — E6. ③ ENTRÉE — `A` : l'épreuve d'arrivée. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la classe. [rend: 1]
    ⑥ TRAITEMENT — Seul `membres(jour, 2)` est retenu, par vue du marché et par jour. ① Un jour après la dernière séance reçue est
      refusé AVANT de regarder ce qui est retenu, par le contrôle même de l'épreuve d'arrivée. ② Sinon, les cours que le juge a
      rendus la première fois sont resservis, dans des listes neuves. Tout autre appel va au juge, et `une_fois` n'est pas touché :
      AUCUNE RÉPONSE DU SIGNAL n'est retenue d'un appel à l'autre, chaque coupe et la série entière refont leurs calculs.
    ⑦ UNITÉ — — ⑧ POURQUOI — Ces cours ne dépendent que de la vue et du jour, jamais de la série reçue : les resservir rend ce que
      le juge aurait rendu, donc le même verdict que sans mémoire, sauf si le signal truque exprès les objets du juge (⑨ ④). Deux versions retenaient les réponses du signal en essayant de
      deviner lesquelles étaient sûres ; chacune laissait passer un signal qui lit demain (relecteur C1, puis superviseur D1 et
      D2, 28-12-2026) et la seconde refusait à tort un calcul honnête écrit en méthode, sous une clé sans jour (D3). Ces trois
      défauts tombent avec leur cause : il n'y a plus rien à deviner. D'où « ARRÊTER ET SIMPLIFIER ».
    ⑨ CE QUI CLOCHE — ① E6 est plus lente qu'avec les réponses retenues (durées : tests/LANCEMENT_DES_EPREUVES.json). ② LIMITE PLUS
      ANCIENNE, QUE CETTE MÉMOIRE N'A NI CRÉÉE NI RÉPARÉE : un signal qui garde LUI-MÊME sa réponse d'un appel à l'autre est admis,
      avec ou sans mémoire rapide. Trois façons vues : l'écrire dans la séance reçue, dans une variable de son module, dans la
      mémoire du juge (`marche.marche.une_fois`). La coupe répond la première, la série entière relit cette réponse, et les deux
      sont d'accord. ③ `lus` n'est donné au signal par aucun attribut du marché ; un signal qui irait le chercher exprès dans les
      entrailles de Python l'atteindrait. ④ Un signal qui truque EXPRÈS le juge (un faux marché mis
      à la place de `marche.marche`, ou `marche._vue._series` réécrit) est admis avec cette mémoire et refusé sans. ⑤ Deux portes plus
      anciennes, ouvertes avec ou sans mémoire : écrire `marche.fin`, ou demander demain à `marche.marche.membres`. Aucune
      surveillance n'est ajoutée : les deux versions d'avant ont montré qu'elle crée d'autres trous (relecteur, 28-12-2026, S2).
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    lus = {}                                                # {(vue, jour) : ce que le juge a rendu pour deux séances}

    class MarcheQuiRetient(A.SignalDansLeMarche):
        """Voir `marche_qui_retient`. [rend: 0] [sort: non]"""

        def membres(self, jour, seances):
            """Refuse un jour à venir ; sinon rend les cours du juge, lus une seule fois pour deux séances. [rend: 1] [sort: non]"""
            if type(seances) is not int or seances != 2 or jour > self.fin:
                return super().membres(jour, seances)       # le refus, et tout ce qui n'est pas retenu
            cle = (self.marche._vue, jour)
            if cle not in lus:
                lus[cle] = super().membres(jour, 2)
            return {v: list(s) for v, s in lus[cle].items()}
    return MarcheQuiRetient


def epreuves(J, M, A, reel, racine, seules=None):
    """Joue E1 à E10 et rend leurs verdicts.

    ① RÔLE — Toutes les épreuves. ② CONTEXTE D'APPEL — `main`, une fois juste, puis une fois par sabotage.
    ③ ENTRÉE — `J` : le juge · `M` : {fiche : module} · `A` : l'épreuve d'arrivée · `reel` : cours coupés, lecture, seconds
      chemins, banques, fiches · `racine` · `seules` : les épreuves à jouer, toutes si None.
    ④ CONDITIONS D'ENTRÉE — Aucun cours de `reel` après DERNIERE. ⑤ SORTIE — UNE valeur : {nom : (vert, détail)}. [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête ; une exception dans une épreuve la rend rouge. ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    cours, lecture, mnemo, fiches = reel["cours"], reel["lecture"], reel["mnemo"], reel["fiches"]
    F = {C128: "signaux_avis_releve", C256: "signaux_nouvelle_vendue"}
    G = {n: json.loads(f["reglages_signal"]) for n, f in fiches.items()}
    rang = {d: k for k, d in enumerate(CAL)}

    def vue_reelle():
        """Une vue neuve des vrais cours et des vrais avis. [rend: 1] [sort: non]"""
        vue = J.VueDuMarche(cours, reel["univers"], lecture)
        vue.avis_connus = J.avis_pour_le_signal(racine, DERNIERE, mnemo)
        return vue

    def signal(nom, **autres):
        """Le signal d'une fiche, comme le juge le construit. [rend: 1] [sort: non]"""
        return J.SignalNomme(getattr(M[nom], F[nom]), dict(G[nom], **autres), "épreuve " + nom, module=M[nom], racine=racine)

    def e1():
        """Les deux vrais cas."""
        vue, det, ok = vue_reelle(), [], True
        for nom, cas in reel["cas"].items():
            v, soir = cas["valeur"], cas["signal"]
            morceau = next(m for m in J.couper_aux_trous(cours[v], lecture["trous"].get(v, [])) if m[0]["date"] <= soir <= m[-1]["date"])
            serie = [b for b in morceau if b["date"] <= soir]
            x = [y for y in signal(nom)(serie, vue.pour(v)) if y["i"] == len(serie) - 1]
            bon = len(x) == 1 and x[0]["banques"] == cas["banques"] and x[0].get("saut") == cas.get("saut")
            for d, (close, volume) in cas["lignes"].items():
                b = next(b for b in cours[v] if b["date"] == d)
                bon = bon and (b["close"], b["volume"]) == (close, volume)
            if nom == C256:        # les nombres intermédiaires, refaits par les fonctions du module
                dates, med = M[nom]._dernieres_seances(vue.pour(v), cas["saut"], G[nom]["periode"])
                c = {b["date"]: b["close"] for b in cours[v]}
                w = {b["date"]: b["volume"] for b in cours[v]}
                e = [c[d] / c[h] - 1 - med[d] for d, h in zip(dates, dates[1:]) if d in c and h in c]
                lus = {"variation": c[cas["saut"]] / c[dates[0]] - 1, "mediane": med[cas["saut"]], "ecart_type": statistics.pstdev(e),
                       "volume_moyen": statistics.mean(w[d] for d in dates[:20]),
                       "prix_moyen": sum(c[d] * w[d] for d in dates if d in c) / sum(w[d] for d in dates if d in c)}
                bon = bon and all(abs(lus[k] / cas["calculs"][k] - 1) < 1e-4 for k in cas["calculs"])
            ok, det = ok and bon, det + ["%s %s %s : %s" % (nom, v, soir, "retrouvé" if bon else "PAS RETROUVÉ %s" % x)]
        return ok and len(det) == 2, " · ".join(det)

    def compter(nom, second):
        """E2 et E3 : les achats un par un, par deux chemins."""
        tous, achats = relever(J, M[nom], F[nom], reel, G[nom], racine, fiches[nom]["periode"][:10])
        second = {(CAL[k], v) for k, v in second}
        attendus = {tuple(x) for x in reel["attendus"][nom]}
        seuls = sans_chevauchement([rang[d] for d, _v in achats], int(fiches[nom]["horizon"]))
        return (achats == attendus and tous == second and (len(achats), seuls) == COMPTES[nom], (
            "achats %d, dont %d sans chevauchement ; liste de la déclaration : %d écart(s) ; signaux du module %d, du second "
            "chemin %d, %d écart(s)" % (len(achats), seuls, len(achats ^ attendus), len(tous), len(second), len(tous ^ second))))

    def e2():
        """C-128, achat par achat."""
        return compter(C128, reel["releves"])

    def e3():
        """C-256, achat par achat."""
        return compter(C256, reel["nouvelles"])

    J30 = jours(30)

    def e4():
        """C-128, cas limites."""
        def m(*avis, sans=(), **g):
            """Les soirs signalés sur 30 séances. [rend: 1] [sort: non]"""
            s = [{"date": d, "close": 10.0, "volume": 5.0} for d in J30 if d not in sans]
            return [s[x["i"]]["date"] for x in signal(C128, **g)(s, poser(J.VueDuMarche({"X": s}, ["X"], None), avis).pour("X"))]
        p, k = J30[9], J30[10]
        cas = [("tout vrai", m(un_avis(p, k)), [k]), ("depuis vendre", m(un_avis(p, k, avant="vendre")), [k]),
               ("540 jours", m(un_avis(p, k, age=540)), [k]), ("541 jours", m(un_avis(p, k, age=541)), []),
               ("âge inconnu", m(un_avis(p, k, age=None)), []), ("avis d'avant inconnu", m(un_avis(p, k, avant="", age=None)), []),
               ("déjà à l'achat", m(un_avis(p, k, avant="acheter")), []), ("vers neutre", m(un_avis(p, k, avant="vendre", apres="conserver")), []),
               ("deux banques le même soir", m(un_avis(p, k), un_avis(p, k, "Banque Bêta")), [k]),
               ("deux soirs", m(un_avis(p, k), un_avis(k, J30[11], "Banque Bêta")), [k, J30[11]]),
               ("pas de cours ce soir-là", m(un_avis(p, k), sans=(k,)), []), ("dernier soir", m(un_avis(J30[28], J30[29])), [J30[29]]),
               ("aucun avis", m(), [])]
        faux = [c for c in cas if c[1] != c[2]]
        return not faux, "%d cas, écarts : %s" % (len(cas), faux or "aucun")

    J300 = jours(300)

    def e5():
        """C-256, cas limites, sur un marché fabriqué."""
        def m(fin=(100.0, 110.0, 108.0, 109.0), volume=3000.0, sans=0, avis=(0,), autres=0.0, avant=90.0, volumes=None, connu=1, trous=0,
              n=300, **g):
            """Le soir signalé, compté depuis la fin (−1 : le dernier), ou rien. [rend: 1] [sort: non]

            X vaut `avant` puis 100, bouge de ±0,1 ; la fin commence par la veille du saut ; `avis` : séances de publication
            comptées depuis le saut ; `sans` : séances absentes de X, loin avant ; `trous` : absentes parmi les 20 d'avant le saut ;
            `n` : séances du calendrier ; `autres` : variation du marché au saut."""
            f, cal = len(fin), J300[-n:]
            s0 = n - f + 1
            c = [avant + 0.1 * (k % 2) for k in range(n - f - 30)] + [100 + 0.1 * (k % 2) for k in range(30)] + list(fin)
            w = [1000.0] * n
            w[s0] = volume
            for k, x in (volumes or {}).items():
                w[s0 + k] = x
            absentes = {cal[s0 - 40 - 2 * k] for k in range(sans)} | {cal[s0 - 5 - 3 * k] for k in range(trous)}
            jeu = {"X": [{"date": d, "close": c[k], "volume": w[k]} for k, d in enumerate(cal) if d not in absentes]}
            for a in range(3):
                jeu["A%d" % a] = [{"date": d, "close": 50.0 * (1 + autres if k >= s0 else 1), "volume": 1.0} for k, d in enumerate(cal)]
            L = [un_avis(cal[s0 + k], cal[min(s0 + k + connu, n - 1)], "Banque %d" % r) for r, k in enumerate(avis)]
            serie = jeu["X"]
            x = signal(C256, **g)(serie, poser(J.VueDuMarche(jeu, sorted(jeu), None), L).pour("X"))
            return [cal.index(serie[y["i"]]["date"]) - n for y in x]
        long_ = (100.0, 110.0) + tuple(109.0 - 0.1 * k for k in range(19)) + (109.0,)          # reprise 20 séances après le saut
        trop = (100.0, 110.0) + tuple(109.0 - 0.1 * k for k in range(20)) + (109.0,)
        cas = [("tout vrai", m(), [-1]), ("avis à la séance suivante", m(avis=(1,)), [-1]), ("avis deux séances après", m(avis=(2,)), []),
               ("avis de la veille du saut", m(avis=(-1,)), []), ("aucun avis", m(avis=()), []),
               ("avis connu après le soir du signal", m(avis=(1,), connu=9, fin=(100.0, 110.0, 108.0, 109.0, 109.0)), []),
               ("deux banques exigées, une seule", m(banques=2), []), ("deux banques exigées, deux", m(avis=(0, 1), banques=2), [-1]),
               ("volume double pile", m(volume=2000.0), [-1]), ("un titre sous le double", m(volume=1999.0), []),
               ("saut du marché entier", m(autres=0.10), []), ("saut contre un marché en baisse", m(fin=(100.0, 100.05, 100.01, 100.03), autres=-0.10), [-1]),
               ("porteurs perdants", m(avant=120.0), []),
               ("pas de recul", m(fin=(100.0, 110.0, 111.0, 112.0)), []), ("recul puis encore recul", m(fin=(100.0, 110.0, 108.0, 107.0)), []),
               ("clôture égale au saut, puis hausse", m(fin=(100.0, 110.0, 110.0, 109.9, 110.0)), [-1]),
               ("dépasse le saut avant de reculer", m(fin=(100.0, 110.0, 111.0, 109.0, 110.0)), []),
               ("revient au départ", m(fin=(100.0, 110.0, 100.0, 109.0)), []),
               ("reprise à la 20e séance", m(fin=long_), [-1]), ("à la 21e", m(fin=trop), []),
               ("12 séances absentes", m(sans=12), [-1]), ("13 séances absentes", m(sans=13), []),
               ("19 volumes sur 20", m(trous=1), [-1]), ("18 volumes sur 20", m(trous=2), []),
               ("252 séances avant le saut", m(n=255), [-1]), ("251 séances avant le saut", m(n=254), []),
               ("la reprise est un second saut, seul le premier a son avis", m(fin=(100.0, 110.0, 108.0, 107.0, 125.0, 124.0, 124.5), volumes={3: 9000.0}), [-3]),
               ("seul le second a son avis", m(fin=(100.0, 110.0, 108.0, 107.0, 125.0, 124.0, 124.5), volumes={3: 9000.0}, avis=(3,)), [-1])]
        faux = [c for c in cas if c[1] != c[2]]
        return not faux, "%d cas, écarts : %s" % (len(cas), faux or "aucun")

    def e6():
        """Pas d'avenir."""
        det, ok, Marche = [], True, marche_qui_retient(A)

        def demain(o, marche):
            """Il lit la séance d'après dans SA série : retenir sa réponse le cacherait. [rend: 1] [sort: non]"""
            monte = lambda i: marche.une_fois(("demain", o[i]["date"]), lambda: o[min(i + 1, len(o) - 1)]["close"] > o[i]["close"])
            return [{"i": i} for i in range(len(o)) if monte(i)]

        def avale(o, marche):
            """Celui de C1 : il demande demain au marché, avale le refus, et répond non. [rend: 1] [sort: non]"""
            def monte(jour, apres):
                """Confie à `une_fois` un calcul qui ne tient que le marché et un jour. [rend: 1] [sort: non]"""
                def lire():
                    """[rend: 1] [sort: non]"""
                    try:
                        a, b = marche.membres(apres, 2)[marche.valeur]
                    except (KeyError, ValueError):
                        return False
                    return b["close"] > a["close"]
                return marche.une_fois(("avale", jour), lire)
            return [{"i": i} for i, b in enumerate(o) if b["date"] in suivant and monte(b["date"], suivant[b["date"]])]
        v = reel["univers"][0]
        courte, vue, suivant = cours[v][-300:], vue_reelle(), dict(zip(CAL, CAL[1:]))
        for f in (demain, avale):
            for memoire in (1, len(courte)):                # 300 : toutes les coupes commencent au même jour que la série entière
                neuf = lambda: Marche(J.SignalNomme(f, {}, "tricheur"), vue, v)
                if A.comparer(neuf(), courte, lambda d: True, memoire, neuf)[0] is None:
                    return False, "le tricheur « %s », qui lit la séance d'après, n'est pas refusé (mémoire %d)" % (f.__name__, memoire)
        for nom in F:
            coupees = signalees = rangs = 0
            memoire = getattr(M[nom], "memoire_" + F[nom])(**G[nom])
            vue = vue_reelle()
            for v in reel["univers"]:
                neuf = lambda: Marche(signal(nom), vue, v)
                motif, n, s, _h = A.comparer(neuf(), cours[v], lambda d: J.dans_l_indice(lecture["passages"][v], d), memoire, neuf)
                if motif is None:
                    motif, k = A.verifier_la_memoire(neuf(), cours[v], memoire)
                    rangs += k
                if motif:
                    return False, "%s, %s : %s" % (nom, v, motif[:200])
                coupees, signalees = coupees + n, signalees + s
            ok = ok and coupees > 10000 and signalees > 5 and rangs > 10000
            det.append("%s : %d dates coupées dont %d signalées, mémoire %d vérifiée sur %d rangs" % (nom, coupees, signalees, memoire, rangs))
        return ok, "%d valeurs ; %s" % (len(reel["univers"]), " · ".join(det))

    def e7():
        """L'horloge du juge."""
        s = [{"date": d, "close": 10.0, "volume": 5.0} for d in J30]
        L = [un_avis(J30[9], J30[10]), un_avis(J30[19], J30[20])]
        X = lambda: poser(J.VueDuMarche({"X": s}, ["X"], None), L).pour("X")
        joue = lambda f: J.SignalNomme(f, {}, "tricheur")(s, X())

        def hier(o, marche):
            """Signale la veille du soir où l'avis est connu. [rend: 1] [sort: non]"""
            return [{"i": i - 1} for i in marche.soirs() if marche.avis(o[i]["date"])]

        def oubli(o, marche):
            """Retire un signal passé, l'avis d'après connu. [rend: 1] [sort: non]"""
            for i in marche.soirs():
                if marche.avis(o[i]["date"]):
                    marche.signaler()
            return marche.signaux[1:]

        def avant(o, marche):
            """Lit avant la boucle. [rend: 1] [sort: non]"""
            return marche.avis("")

        def apres(o, marche):
            """Lit tout, la boucle finie. [rend: 1] [sort: non]"""
            list(marche.soirs())
            return marche.avis("")

        def deux(o, marche):
            """Parcourt deux fois. [rend: 1] [sort: non]"""
            vus = [marche.avis("") for _ in marche.soirs()]
            for _ in marche.soirs():
                if vus[-1]:
                    marche.signaler()
            return marche.signaux

        def apres_coup(o, marche):
            """Signale une fois la boucle finie. [rend: 1] [sort: non]"""
            vus = [i for i in marche.soirs() if marche.avis(o[i]["date"])]
            marche.signaler(vus=vus)
            return marche.signaux

        def choisi(o, marche):
            """Tente d'imposer son rang. [rend: 1] [sort: non]"""
            for i in marche.soirs():
                if marche.avis(o[i]["date"]):
                    marche.signaler(i=i - 1)
            return marche.signaux

        def decale(o, marche):
            """Recule le rang après l'avoir signalé : même nombre, autres rangs. [rend: 1] [sort: non]"""
            for i in marche.soirs():
                if marche.avis(o[i]["date"]):
                    marche.signaler()
                    marche.signaux[-1]["i"] -= 1
            return marche.signaux

        def ajoute(o, marche):
            """Ajoute un soir passé à la liste. [rend: 1] [sort: non]"""
            for i in marche.soirs():
                if marche.avis(o[i]["date"]):
                    marche.signaux.append({"i": i - 5})
            return marche.signaux

        def rouvre(o, marche):
            """Lit tout, rouvre l'horloge, signale la veille. [rend: 1] [sort: non]"""
            vus = [i for i in marche.soirs() if marche.avis(o[i]["date"])]
            marche.ouvrir(o)
            return [{"i": i - 1} for i in vus]

        def rouvre_avant(o, marche):
            """Rouvre l'horloge avant de lire. [rend: 1] [sort: non]"""
            marche.ouvrir(o)
            return hier(o, marche)

        def efface(o, marche):
            """Retire un signal passé à la vue d'un avis. [rend: 1] [sort: non]"""
            for i in marche.soirs():
                if i == 5:
                    marche.signaler()
                if marche.avis(o[i]["date"]):
                    marche.signaux.clear()
            return marche.signaux

        def honnete(o, marche):
            """Signale le soir même. [rend: 1] [sort: non]"""
            for i in marche.soirs():
                if marche.avis(o[i]["date"]):
                    marche.signaler()
            return marche.signaux

        def gribouille(o, marche):
            """Change l'avis reçu. [rend: 1] [sort: non]"""
            for i in marche.soirs():
                for a in marche.avis(""):
                    a["avis_apres"] = "vendre"
            return []
        passes = [f.__name__ for f in (hier, oubli, avant, apres, deux, apres_coup, decale, ajoute, rouvre,
                                         rouvre_avant, efface) if not leve(lambda: joue(f))]
        force = [x["i"] for x in joue(choisi)]
        bon = [x["i"] for x in joue(honnete)]
        joue(gribouille)
        intacts = {a["avis_apres"] for a in L} == {"acheter"}
        soirs = lus = tard = 0
        vue = vue_reelle()

        def espion(o, marche):
            """Relève, chaque soir, tout ce que le juge donne. [rend: 1] [sort: non]"""
            nonlocal soirs, lus, tard
            for i in marche.soirs():
                r = marche.avis(o[max(0, i - 2)]["date"])
                soirs, lus = soirs + 1, lus + len(r)
                tard += sum(a["seance_connue"] > o[i]["date"] or a["date_publication"] > o[i]["date"] for a in r)
            return []
        for v in reel["univers"]:
            J.SignalNomme(espion, {}, "espion")(cours[v], vue.pour(v))
        fin = max(max(x[0], default="") for x in vue.avis_connus.values())
        # deux sociétés réunies sous une seule clé : la recherche par dichotomie exige des dates rangées
        reunis = J.avis_pour_le_signal(racine, DERNIERE, {"AC": "DEUX", "SAN": "DEUX"})["DEUX"]
        ranges = reunis[0] == sorted(reunis[0]) == [a["seance_connue"] for a in reunis[1]] and len(reunis[0]) > 100
        return (not passes and force == bon == [10, 20] and intacts and ranges and not tard and lus > 10000 and fin <= DERNIERE), (
            "tricheurs admis : %s ; rang imposé : %s ; honnête : %s ; table intacte : %s ; %d soirs, %d avis lus, %d trop tôt ; "
            "dernier avis chargé connu le %s ; deux sociétés réunies, avis rangés : %s"
            % (passes or "aucun", force, bon, intacts, soirs, lus, tard, fin, ranges))

    def e8():
        """Les banques."""
        vue, det = vue_reelle(), {}
        for nom in F:
            det[nom] = {v: len(signal(nom)(cours[v], vue.pour(v))) for v in sorted(reel["banques"] | {"SORTIE71"}) if v in cours}
        memes = all(M[nom].EXCLUES_PAR_R204 == reel["banques"] for nom in F)
        # Natixis n'a aucun relèvement dans la vraie table : un avis inventé dit si elle est vraiment gardée
        s = [{"date": d, "close": 10.0, "volume": 5.0} for d in jours(30)]
        essai = poser(J.VueDuMarche({"SORTIE71": s, "X": s}, ["SORTIE71", "X"], None), [un_avis(s[9]["date"], s[10]["date"])])
        essai.avis_connus["SORTIE71"] = essai.avis_connus["X"]
        invente = {v: len(signal(C128)(s, essai.pour(v))) for v in ("SORTIE71", "X")}
        quatre = [det[n][v] for n in F for v in reel["banques"]]
        return (memes and len(quatre) == 8 and not any(quatre) and invente == {"SORTIE71": 1, "X": 1} and det[C256]["SORTIE71"] == 1), (
            "liste de R-204 : %s ; C-128, le même avis inventé sur Natixis (SORTIE71) et sur une autre : %s ; signaux %s"
            % ("la même" if memes else "DIFFÉRENTE", invente, det))

    def e9():
        """Les refus."""
        s = [{"date": d, "close": 10.0, "volume": 5.0} for d in J30]
        X = lambda: poser(J.VueDuMarche({"X": s}, ["X"], None), [un_avis(J30[9], J30[10], age=600)]).pour("X")
        faux = {C128: [{"memoire_jours": x} for x in (0, -1, "540", 540.0, True, None)],
                C256: [{k: x} for k in ("periode", "moyenne_volume", "attente", "banques", "seances_minimum", "volumes_minimum")
                       for x in (0, "2", 2.5, True)] + [{k: x} for k in ("ecarts", "volume") for x in (0, -1, "2", True, float("nan"), float("inf"))]
                + [{"avis_seances_apres": x} for x in (-1, "1", True)] + [{"seances_minimum": 253}, {"volumes_minimum": 21}, {"moyenne_volume": 253}]}
        admis = []
        for nom in F:
            f, memoire = getattr(M[nom], F[nom]), getattr(M[nom], "memoire_" + F[nom])
            admis += [(nom, k) for k in faux[nom] if not leve(lambda: signal(nom, **k)(s, X())) or not leve(lambda: memoire(**dict(G[nom], **k)))]
            admis += [] if leve(lambda: f(s, None, **G[nom])) else [(nom, "marché absent")]
            admis += [(nom, p.name) for p in inspect.signature(f).parameters.values() if p.default is not p.empty]
        abime = [dict(b) for b in s]
        abime[3]["close"] = float("nan")
        admis += [] if leve(lambda: signal(C256)(abime, X())) else [(C256, "clôture NaN")]
        large, etroit = len(signal(C128, memoire_jours=600)(s, X())), len(signal(C128)(s, X()))
        return not admis and (large, etroit) == (1, 0), "admis à tort : %s ; 600 jours admis : %d, 540 : %d" % (admis or "aucun", large, etroit)

    def e10():
        """Le juge et les fiches préparées."""
        fautes = []
        for nom, f in fiches.items():
            if leve(lambda: J.signal_de_la_fiche(racine, f)) or J.manques_du_jeu(f) or J.signal_de_la_fiche(racine, f).racine is None:
                fautes.append("%s refusée : %s" % (nom, J.manques_du_jeu(f)))
            seuls = dict(f, donnees_demandees="cours + avis des banques")
            if not J.manques_du_jeu(seuls):
                fautes.append("%s : avis admis sans les cours des autres" % nom)
            if not J.manques_du_jeu(dict(f, donnees_demandees=f["donnees_demandees"] + " + consensus")):
                fautes.append("%s : consensus admis" % nom)
        # `jouer`, sur des cours et des avis inventés, datés de fin 2024 : trois valeurs, un avis connu à la 11e séance
        d24 = jours(40, "2024-12-13")
        jeu = {v: [{"date": d, "open": 10.0, "high": 10.1, "low": 9.9, "close": 10.0, "volume": 5.0} for d in d24] for v in "XYZ"}
        lec = {"composition": True, "hors_univers_par_decision": [], "trous": {}, "seances": d24,
               "passages": {v: [("2000-01-03", None)] for v in jeu}}
        L = [un_avis(d24[9], d24[10]), un_avis(d24[38], d24[39])]
        charges, achetes = [], []

        def table(r, jusqu_a, _m):
            """Les avis inventés, et la borne que `jouer` demande. [rend: 1] [sort: non]"""
            charges.append((r, jusqu_a))
            return {"X": ([a["seance_connue"] for a in L], L)}

        def passer(f):
            """Appelle `jouer`, l'achat remplacé par un relevé. [rend: 1] [sort: non]"""
            vrais = J.avis_pour_le_signal, J.jouer_une_entree
            J.avis_pour_le_signal, J.jouer_une_entree = table, lambda v, serie, j, *_a, **_k: achetes.append((v, serie[j]["date"]))
            try:
                return J.jouer(f, jeu, {}, signal(C128), J.charger_module(os.path.join(racine, "programmes", "MODULE_POSITIONS.py"), "pos"),
                               periode=(d24[0], d24[-1]), lecture=lec)
            finally:
                J.avis_pour_le_signal, J.jouer_une_entree = vrais
        invente = dict(fiches[C128], id="EPREUVE-INVENTEE", periode="2000-01-03 -> 2023-12-29")
        passer(invente)
        if charges != [(racine, d24[-1])] or achetes != [("X", d24[11])]:
            fautes.append("`jouer` : avis chargés %s, achats relevés %s" % (charges, achetes))
        if not leve(lambda: passer(dict(invente, donnees_demandees="cours + cours de toutes les valeurs"))):
            fautes.append("les avis sont donnés sans être demandés")
        if not leve(lambda: J.avis_pour_le_signal(None, DERNIERE, mnemo)):
            fautes.append("un signal sans racine lit une table")
        # la table entre dans ce que le juge importe : l'empreinte des déclarations datées doit rester calculable (A-1257)
        import DECLARER_UNE_STRATEGIE as D
        importes = D.programmes_du_juge(racine)
        if "programmes/LIRE_LES_AVIS_DES_BANQUES.py" not in importes or "programmes/FABRIQUER_LES_AVIS_DES_BANQUES.py" in importes:
            fautes.append("l'empreinte du juge ne couvre pas le lecteur des avis, ou couvre leur fabricant")
        return not fautes, "%s ; cours inventés : avis chargés jusqu'au %s, achat relevé %s" % (fautes or "aucune faute", charges[0][1], achetes[:1])

    r = {}
    for nom, f in (("E1", e1), ("E2", e2), ("E3", e3), ("E4", e4), ("E5", e5), ("E6", e6), ("E7", e7), ("E8", e8), ("E9", e9), ("E10", e10)):
        if seules and nom not in seules:
            continue
        try:
            r[nom] = f()
        except Exception as e:
            r[nom] = (False, "%s : %s" % (type(e).__name__, str(e)[:300]))
    return r


def main(argv):
    """Joue les épreuves, puis les sabotages sur demande.

    ① RÔLE — Le point d'entrée. ② CONTEXTE D'APPEL — La ligne de commande. ③ ENTRÉE — `argv` : la racine, `--saboter`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code de sortie. [rend: 1]
    ⑥ TRAITEMENT — ① lire les fiches préparées, la loi, les cours, et les couper à DERNIERE · ② les seconds chemins · ③ les
      épreuves · ④ chaque sabotage : un programme changé en mémoire ; l'épreuve nommée doit rougir.
    ⑦ UNITÉ — — ⑧ POURQUOI — Saboter en mémoire : aucune copie du dépôt, les cours ne sont lus qu'une fois.
    ⑨ CE QUI CLOCHE — Le lecteur charge le fichier entier avant la coupe : les cours d'après existent en mémoire un instant,
      aucun n'est employé ni affiché. ⑩ EFFET — Change le dossier courant ; lit des fichiers.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1 or not os.path.isfile(os.path.join(args[0], RELEVE)):
        print("USAGE : <racine du dépôt> [--saboter]")
        return 2
    racine = os.path.abspath(args[0])
    os.chdir(racine)
    sys.path.insert(0, os.path.join(racine, "programmes"))
    J = charger(racine, JUGE, "juge_des_avis")
    spec = importlib.util.spec_from_file_location("arrivee_des_avis", os.path.join(racine, ARRIVEE))
    A = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(A)
    import CONTRATS_DES_FICHIERS as C
    with open(DOSSIER + "FICHES_PREPAREES_NON_INSCRITES.csv", encoding="utf-8", newline="") as h:
        fiches = {f["id"]: f for f in csv.DictReader(h)}
    with open(DOSSIER + "ACHATS_ATTENDUS.json", encoding="utf-8") as h:
        attendus = json.load(h)
    with open(DOSSIER + "CAS_A_LA_MAIN.json", encoding="utf-8") as h:
        cas = json.load(h)["cas"]
    mnemo = J.table_mnemoniques(J.trouver(racine, "REFERENTIEL_VALEURS"))
    # LE TÉMOIN DES 20 ANS EN SERVICE : le dernier du contrat qui vit hors des archives
    temoin = [x for x in C.FICHIERS_DE_COURS_AU_COURS_BRUT if x.startswith("temoins/")][-1]
    cours, lecture = J.lire_par_le_lecteur(racine, temoin, mnemo)
    cours = {v: [b for b in s if b["date"] <= DERNIERE] for v, s in cours.items()}
    cours = {v: s for v, s in cours.items() if s}
    lecture = dict(lecture, seances=[d for d in lecture["seances"] if d <= DERNIERE])
    CAL[:] = lecture["seances"]
    if max(s[-1]["date"] for s in cours.values()) != DERNIERE or set(fiches) != {C128, C256}:
        print("ARRÊT : les cours ne s'arrêtent pas au %s, ou les fiches préparées ne sont pas les deux attendues" % DERNIERE)
        return 2
    with open(os.path.join("gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as h:
        loi = next(x for x in h if x.startswith("- **R-204**"))
    banques = {J.cle_valeur(n.strip()) for n in loi.split(":", 1)[1].split(".")[0].split(",")}
    univers, _ = J.valeurs_jouees(fiches[C128], cours, mnemo, lecture)
    rang = {d: k for k, d in enumerate(CAL)}
    series = {v: {rang[b["date"]]: (b["close"], b["volume"]) for b in cours[v]} for v in univers}
    dans = lambda v, k: J.dans_l_indice(lecture["passages"][v], CAL[k])
    bruts = avis_bruts(racine, CAL, lambda m: mnemo.get(m, J.cle_valeur(m)))
    g = {n: json.loads(f["reglages_signal"]) for n, f in fiches.items()}
    reel = {"cours": cours, "lecture": lecture, "univers": univers, "banques": banques, "mnemo": mnemo, "fiches": fiches,
            "attendus": attendus, "cas": cas, "releves": second_releve(series, bruts, banques, g[C128]),
            "nouvelles": seconde_nouvelle(series, dans, bruts, banques, len(CAL), g[C256])}
    modules = {C128: charger(racine, RELEVE, "releve"), C256: charger(racine, NOUVELLE, "nouvelle")}
    seules = next((set(a[9:].split(",")) for a in argv if a.startswith("--seules=")), None)
    r = epreuves(J, modules, A, reel, racine, seules)
    for n, (ok, d) in r.items():
        print("  %s %s — %s" % ("VERT  " if ok else "ROUGE ", n, d), flush=True)
    rouges, muets = [n for n, (ok, _d) in r.items() if not ok], []
    print("== Z0 : %d épreuves, %d rouge(s) ; cours lus : %s, coupés au %s" % (len(r), len(rouges), temoin, DERNIERE), flush=True)
    if "--saboter" in argv and not rouges:
        for nom, (prog, avant, apres, vise) in SABOTAGES.items():
            try:
                m = charger(racine, prog, "sabote", avant, apres)
            except LookupError as e:
                print("== %s : %s" % (nom, e))
                return 2
            ms = {C128: m if prog == RELEVE else modules[C128], C256: m if prog == NOUVELLE else modules[C256]}
            ok, d = epreuves(m if prog == JUGE else J, ms, A, reel, racine, {vise})[vise]
            muets += [nom] if ok else []
            print("  %s %s → %s : %s" % ("MUET  " if ok else "MORD  ", nom, vise, d[:170]), flush=True)
        print("== %d sabotages, %d muet(s) %s" % (len(SABOTAGES), len(muets), muets or ""))
    return 1 if rouges or muets else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
