#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LIRE_LES_AVIS_DES_BANQUES.py — Jeu 24-12-2026 (Paris). Simulation uniquement, aucun ordre réel.

① RÔLE — La seule porte d'entrée vers donnees/AVIS_DES_BANQUES.csv, la table des avis publiés par les banques sur les
  sociétés du CAC 40 (« Banque Alpha passe à l'achat sur Untel », exemple inventé). Elle ne rend que ce qui était CONNU à une date donnée : un
  programme qui passe par elle ne peut pas voir un avis de l'avenir.
② CONTEXTE D'APPEL — `avis_pour_le_signal` de programmes/JUGE_DES_STRATEGIES.py, pour une fiche qui demande « avis des
  banques » (C-128 et C-256, BACKLOG A-1647) ; l'épreuve (tests/EPREUVES_DE_LA_TABLE_DES_AVIS_Jeu_24-12-2026.py). Lancé à la main, il affiche un
  résumé : python3 programmes/LIRE_LES_AVIS_DES_BANQUES.py <racine> <AAAA-MM-JJ>
③ ENTRÉE — La racine du dépôt et une date.
④ CONDITIONS D'ENTRÉE — La table existe, à l'empreinte inscrite au carnet de provenance, et respecte son contrat
  (AVIS_DES_BANQUES).
⑤ SORTIE — Lancé à la main, un code : 0, ou 2 si la table n'a pas pu être lue.
  [rend: 1]
⑥ TRAITEMENT — vérifier l'empreinte, lire, contrôler chaque case, garder ce qui est connu, ranger par société.
⑦ UNITÉ — Des dates de Paris ; des jours de calendrier pour l'âge.
⑧ POURQUOI — Un lecteur unique : si chaque signal lisait la table lui-même, l'un finirait par filtrer sur la date de
  publication au lieu de la séance où l'avis est connu, et gagnerait avec un avis paru après la clôture. Deux
  écritures d'une même lecture divergent toujours (R-708).
⑨ CE QUI CLOCHE — Aucun programme du soir ne la lit : la table s'arrête à son dernier relevé, et une stratégie qui demande
  les avis ne peut pas encore vivre en direct.
⑩ EFFET — Lit la table, le carnet de provenance et le calendrier de la Bourse.
⑪ TERMINAISON — Rend la main avec son code. Aucun appel ne peut ne pas revenir.
  [sort: oui]
⑫ DÉFINITIONS
  le juge des stratégies : programmes/JUGE_DES_STRATEGIES.py, qui rejoue une stratégie sur les cours passés
  une séance : un jour où la Bourse de Paris est ouverte
"""
import bisect
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CALENDRIER_DE_LA_BOURSE as CAL   # noqa: E402
import CONTRATS_DES_FICHIERS as C   # noqa: E402
import LIRE_AU_CARNET_DE_PROVENANCE as CARNET   # noqa: E402  `verifier_au_carnet` et Refus (R-708)
import LIRE_LES_COURS as COURS   # noqa: E402

TABLE = os.path.join("donnees", "AVIS_DES_BANQUES.csv")
# LA RÈGLE DE LA DATE EST ÉCRITE ICI, et le fabricant l'emploie (R-708). Ici et pas chez lui : le juge lit la table, donc ce
# programme entre dans l'empreinte du juge que porte chaque déclaration datée (A-1257) ; le fabricant, que le juge n'emploie
# jamais, n'a pas à y entrer, et son chargement de l'étude A-521 empêcherait même de la calculer.
CLOTURE = "17:30"                      # heure de Paris du dernier échange en continu
CLOTURE_DES_VEILLES_DE_FETE = "14:00"  # les 24 et 31 décembre, Paris ferme peu après 14h
HEURE = re.compile(r"([01]\d|2[0-3]):[0-5]\d")   # une heure lisible ; employée aussi par le fabricant
Refus = CARNET.Refus


def lire_les_seances(racine):
    """Rend les séances de Paris, de 2000 à la dernière que publie Euronext.

    ① RÔLE — Le calendrier de la règle de la date, le même pour le fabricant et pour le lecteur de la table.
    ② CONTEXTE D'APPEL — `lire_les_avis` ; `fabriquer` de FABRIQUER_LES_AVIS_DES_BANQUES.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — Les fichiers du calendrier existent.
    ⑤ SORTIE — UNE valeur : la liste des dates AAAA-MM-JJ, dans l'ordre.
      [rend: 1]
    ⑥ TRAITEMENT — par CALENDRIER_DE_LA_BOURSE.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — Deux calendriers différents donneraient deux dates de disponibilité.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit le calendrier.
    ⑪ TERMINAISON — Rend la main ; lève OSError ou ValueError.
      [sort: non]
    """
    sc = CAL.lire_les_seances(racine)
    return [d.isoformat() for d, _ in CAL.seances_entre(sc["debut"], sc["euronext"]["jusqu_au"], sc)]


def seance_connue(jour, heure, seances):
    """Rend la séance à la clôture de laquelle un avis est réputé connu.

    ① RÔLE — LA règle de la date, écrite une fois.
    ② CONTEXTE D'APPEL — `fabriquer` de FABRIQUER_LES_AVIS_DES_BANQUES, une fois par avis ; `lire_les_avis`, qui recalcule chaque
      date de la table.
    ③ ENTRÉE — `jour` : la date de publication · `heure` : HH:MM à Paris, ou vide · `seances` : les séances, AAAA-MM-JJ,
      dans l'ordre.
    ④ CONDITIONS D'ENTRÉE — Le calendrier porte au moins une séance après `jour`.
    ⑤ SORTIE — UNE valeur : la date de la séance.
      [rend: 1]
    ⑥ TRAITEMENT — `jour` est une séance et l'heure est avant la clôture : `jour` · sinon la première séance après `jour`.
    ⑦ UNITÉ — Des séances ; l'heure de Paris.
    ⑧ POURQUOI — Voir « LA RÈGLE DE LA DATE », ⑧ de FABRIQUER_LES_AVIS_DES_BANQUES. Exemples réels : un avis à 07:40 est connu le soir même ; un avis à 20:29, ou sans
      heure, le lendemain. L'ordre part à l'ouverture d'APRÈS cette clôture (R-601).
    ⑨ CE QUI CLOCHE — La clôture des 24 et 31 décembre est prise à 14:00, un peu tôt : c'est le côté prudent.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève Refus au-delà du calendrier.
      [sort: non]
    """
    i = bisect.bisect_left(seances, jour)
    cloture = CLOTURE_DES_VEILLES_DE_FETE if jour[5:] in ("12-24", "12-31") else CLOTURE
    if i < len(seances) and seances[i] == jour:
        if heure and heure < cloture:
            return jour
        i += 1
    if i >= len(seances):
        raise Refus(f"aucune séance connue après le {jour}")
    return seances[i]


def lire_les_avis(racine, jusqu_a):
    """Rend les avis connus à la clôture d'une séance, rangés par société.

    ① RÔLE — La lecture unique de la table.
    ② CONTEXTE D'APPEL — Les programmes de signal, l'épreuve, `main`.
    ③ ENTRÉE — `racine` : la racine du dépôt · `jusqu_a` : AAAA-MM-JJ, la séance à la clôture de laquelle on décide. Pas de
      valeur par défaut : oublier la date donnerait tout l'avenir.
    ④ CONDITIONS D'ENTRÉE — La table est au carnet de provenance, à son empreinte ; en-tête exact ; chaque case dans les valeurs admises du contrat ; dates AAAA-MM-JJ ; une heure
      vide ou de 00:00 à 23:59 ; `seance_connue` est EXACTEMENT celle que donne la règle de la date (la séance du jour si
      l'heure prouve une parution avant la clôture, sinon la suivante) ; le sens d'accord avec les deux
      niveaux quand ils sont connus et différents ; un âge seulement avec un avis d'avant ;
      une seule ligne par société, banque et date.
    ⑤ SORTIE — UNE valeur : {mnémonique : [avis, …]}, chaque avis un dictionnaire aux colonnes du contrat, rangé par
      `seance_connue` puis banque ; l'âge est un entier, ou None. Une société sans avis connu n'y est pas.
      [rend: 1]
    ⑥ TRAITEMENT — ① vérifier l'empreinte, lire · ② contrôler TOUTE la table, même ce qui sera écarté, en recalculant chaque date de
      disponibilité sur le calendrier de la Bourse · ③ garder `seance_connue` ≤ `jusqu_a`.
    ⑦ UNITÉ — Des séances ; l'âge en jours de calendrier.
    ⑧ POURQUOI — L'empreinte arrête toute table changée sans son fabricant : un avis d'avant, un âge ou une ligne faux n'ont
      donc pas à être recalculés ici, ce que fait déjà `derouler_les_suites` (R-708). Recalculer la date au lieu de vérifier un ordre : le 24-12-2026, un relecteur a montré que ce programme
      acceptait « Danone par Jefferies, 20:29 », dit connu le soir même (la Bourse ferme à 17:30), une heure « 99:99 » et un
      avis connu un samedi. Un avis connu à la clôture de la séance J se joue à l'ouverture de J+1 (R-601). L'absence d'avis n'est pas
      « aucune banque n'a parlé » : c'est « aucune trouvée ». Pour « une banque relève son avis », un sens DEDUIT dont l'avis d'avant
      a plus d'un an n'est pas sûr : FABRIQUER_LES_AVIS_DES_BANQUES, ⑨ ①.
    ⑨ CE QUI CLOCHE — Une table fausse dont le carnet a été refait aussi passe : l'épreuve T1, qui la refabrique, la voit. La
      table s'arrête à son dernier relevé (octobre 2026) : après, le silence ne veut rien dire.
    ⑩ EFFET — Lit la table, le carnet et le calendrier.
    ⑪ TERMINAISON — Rend la main ; lève Refus (empreinte), ValueError (forme) ou OSError (fichier absent).
      [sort: non]
    """
    borne = CAL._date_stricte(jusqu_a).isoformat()
    CARNET.verifier_au_carnet(racine, TABLE, None)
    _, lignes = COURS._lire_csv(os.path.join(racine, TABLE), [C.AVIS_DES_BANQUES], TABLE)
    admis = (("nature", C.NATURES_D_UN_AVIS), ("avis_avant", ("",) + C.NIVEAUX_D_UN_AVIS),
             ("avis_apres", ("",) + C.NIVEAUX_D_UN_AVIS), ("sens", ("",) + C.SENS_D_UN_AVIS),
             ("origine_du_sens", ("",) + C.ORIGINES_DU_SENS_D_UN_AVIS))
    seances, ordre = lire_les_seances(racine), C.NIVEAUX_D_UN_AVIS.index
    vus, out = set(), collections.defaultdict(list)
    for n, r in enumerate(lignes, start=2):
        for case, valeurs in admis:
            if r[case] not in valeurs:
                raise ValueError(f"{TABLE}, ligne {n} : {case} « {r[case]} » hors contrat")
        for case in ("date_publication", "seance_connue"):
            CAL._date_stricte(r[case])
        if r["heure"] and not HEURE.fullmatch(r["heure"]):
            raise ValueError(f"{TABLE}, ligne {n} : heure « {r['heure']} » impossible")
        try:
            juste = seance_connue(r["date_publication"], r["heure"], seances)
        except Refus as e:
            raise ValueError(f"{TABLE}, ligne {n} : {e}")
        if r["seance_connue"] != juste:
            raise ValueError(f"{TABLE}, ligne {n} : avis du {r['date_publication']} {r['heure'] or 'sans heure'} dit connu le "
                             f"{r['seance_connue']}, la règle de la date donne le {juste}")
        if r["avis_avant"] and r["avis_apres"] and r["sens"] != "ouverture":   # « d'accumuler à achat » : relevé, même niveau
            ecart = ordre(r["avis_apres"]) - ordre(r["avis_avant"])
            if ecart and r["sens"] != ("relevé" if ecart > 0 else "abaissé"):
                raise ValueError(f"{TABLE}, ligne {n} : de {r['avis_avant']} à {r['avis_apres']}, dit « {r['sens']} »")
        cle = (r["mnemonique"], r["banque"], r["date_publication"])
        if not all(cle) or cle in vus:
            raise ValueError(f"{TABLE}, ligne {n} : clé vide ou en double {cle}")
        vus.add(cle)
        if bool(r["sens"]) != bool(r["origine_du_sens"]):
            raise ValueError(f"{TABLE}, ligne {n} : un sens sans origine, ou l'inverse")
        age = r["jours_depuis_l_avis_avant"]
        if age and (not age.isdigit() or not r["avis_avant"]):
            raise ValueError(f"{TABLE}, ligne {n} : âge « {age} » illisible ou sans avis d'avant")
        if r["seance_connue"] <= borne:
            out[r["mnemonique"]].append(dict(r, jours_depuis_l_avis_avant=int(age) if age else None))
    for avis in out.values():
        avis.sort(key=lambda r: (r["seance_connue"], r["banque"], r["date_publication"]))
    return dict(out)


def main(argv):
    """Affiche, pour chaque société, le nombre d'avis connus et le dernier.

    ① RÔLE — Regarder la table sans l'ouvrir.
    ② CONTEXTE D'APPEL — À la main.
    ③ ENTRÉE — `argv` : nom, racine, date.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le code.
      [rend: 1]
    ⑥ TRAITEMENT — lire, afficher.
    ⑦ UNITÉ — Des avis.
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Affiche.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if len(argv) != 3:
        print("IMPOSSIBLE : usage — LIRE_LES_AVIS_DES_BANQUES.py <racine> <AAAA-MM-JJ>")
        return 2
    try:
        avis = lire_les_avis(argv[1], argv[2])
    except (OSError, ValueError, Refus) as e:
        print(f"IMPOSSIBLE : {type(e).__name__} : {e}")
        return 2
    for m, L in sorted(avis.items()):
        d = L[-1]
        print(f"{m} : {len(L)} avis ; dernier connu le {d['seance_connue']}, {d['banque']}, {d['sens'] or 'sens inconnu'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
