#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FABRIQUER_LES_AVIS_DES_BANQUES.py — Jeu 24-12-2026 (Paris). Simulation uniquement, aucun ordre réel.

① RÔLE — Fabriquer donnees/AVIS_DES_BANQUES.csv : une seule table des avis publiés par les banques sur les sociétés du
  CAC 40 depuis 2004, chaque avis rattaché à la séance où l'on pouvait vraiment le connaître. Deux idées de stratégie
  l'attendent (BACKLOG A-1647) : « une banque relève son avis » (C-128) et le tri de « la bonne nouvelle vendue trop
  tôt » (C-256). Ce programme ne lit AUCUN cours et ne regarde jamais ce que l'action a fait après un avis.
② CONTEXTE D'APPEL — À la main, par le Chat, quand une source ou une table de noms change ; et par son épreuve
  (tests/EPREUVES_DE_LA_TABLE_DES_AVIS_Jeu_24-12-2026.py). Aucune tâche du soir ne l'appelle. Commande :
  python3 programmes/FABRIQUER_LES_AVIS_DES_BANQUES.py <racine> <fichier de sortie>
③ ENTRÉE — Sous la racine : les quatre fichiers de SOURCES (avis relevés chez finanzen.net et titres de BFM Bourse, étude
  A-521) ; donnees/sources_avis/ : BANQUES_DES_AVIS.csv, SOCIETES_DES_AVIS.csv et TITRES_LUS_A_LA_MAIN.csv, écrits à la
  main ; la table des identités et le calendrier des séances. Rien n'est téléchargé.
④ CONDITIONS D'ENTRÉE — Chaque source a l'empreinte de SOURCES. Chaque table écrite à la main est inscrite une fois au carnet de provenance
  (donnees/PROVENANCE_DES_FICHIERS.csv) à l'empreinte qu'elle a. Chaque écriture de banque et chaque nom de société est
  connu des tables de noms. Le fichier de sortie n'existe pas.
⑤ SORTIE — Le code de sortie, UNE valeur : 0, table écrite ; 1 « REFUSÉ », une source ou un nom n'est pas celui attendu ;
  2 « IMPOSSIBLE », le programme n'a pas pu tourner. Hors du code 0, aucun fichier n'est écrit. À l'écran : le bilan (ce
  qui est lu, écarté, réuni, compté par année et par source).
  [rend: 1]
⑥ TRAITEMENT — ① lire les sources, donner à chaque ligne sa société (par la table des sociétés, selon la date) et sa banque
  (par la table des banques, ou par le titre quand la source nomme la société elle-même) ; écarter, en les comptant, les
  journaux, les banques qui parlent d'elles-mêmes et les sociétés inconnues · ② lire l'avis : la note de finanzen.net, ou le titre de BFM Bourse par les fonctions de l'étude
  A-521, sauf si ce titre est à la table des titres lus à la main · ③ réunir les lignes d'une même source, même société, même banque, même jour · ④ réunir les deux sources quand
  la même banque parle de la même société à une séance d'écart au plus, sans avis contraire, en gardant la date la plus
  tardive · ⑤ dater la séance où l'avis est connu (`seance_connue`, écrite dans LIRE_LES_AVIS_DES_BANQUES) · ⑥ dérouler les avis de chaque banque sur chaque
  société pour dire l'avis d'avant et le sens du changement · ⑦ écrire la table triée, d'un seul geste.
⑦ UNITÉ — Dates et heures de Paris ; âges en jours de calendrier ; écarts entre sources en séances ; objectif dans la
  devise de la ligne.
⑧ POURQUOI — LA RÈGLE DE LA DATE : un avis publié le jour J est réputé connu à la clôture de J seulement si son heure le
  prouve (publiée avant la clôture), sinon à la clôture de la séance SUIVANTE. Raison : les sources ne donnent presque
  jamais l'heure (2 lignes sur 58 976) ; un avis daté du jour J a pu paraître à 20h29, après la clôture, et un achat
  « au vu de l'avis » serait alors impossible. Se tromper d'une séance en retard fait perdre un peu ; se tromper d'une
  séance en avance fabrique un gain qui n'existe pas. LA MÊME PRUDENCE entre deux sources : la date la plus tardive.
  POURQUOI UNE SÉANCE D'ÉCART pour réunir : mesuré le 24-12-2026, quand un titre de BFM Bourse annonce un changement
  d'avis et que finanzen.net a la même banque sur la même société, l'écart vaut 0 jour dans la très grande majorité des
  cas, puis 1 jour, ou 3 (vendredi et lundi) ; de 2 à 7 jours hors week-end il n'y a presque rien.
  POURQUOI DES SOCIÉTÉS NON RELIÉES : trois pages de finanzen.net mêlent deux sociétés avant leur fusion (Peugeot et Fiat
  Chrysler sous « Stellantis », Lafarge et Holcim, Nokia et Alcatel-Lucent) : la même banque y donne deux avis contraires le même jour. Les
  prendre fabriquerait de faux relèvements.
  LES MOTIFS QUI LISENT LES TITRES SONT GELÉS (superviseur R-759 du 24-12-2026) : `lire_un_titre` et `autre_objet` ne
  reçoivent plus aucun motif, quel que soit le titre trouvé. Un titre mal lu devient UNE LIGNE de TITRES_LUS_A_LA_MAIN.csv :
  son texte exact, ce qu'il dit, et pourquoi. Raison : les titres du passé sont un lot fermé ; un motif neuf les relit tous
  et peut en abîmer d'autres, une ligne n'en touche qu'un. Exemple inventé : « Banque Alpha rehausse Untel mais dégrade … ».
⑨ CE QUI CLOCHE —
  ① Le sens DÉDUIT suppose que la suite des avis est complète ; elle ne l'est pas. Un changement manqué par finanzen.net
  apparaît plus tard, à la date de l'avis SUIVANT : le relèvement est vu en retard, jamais en avance. Mesuré le
  24-12-2026 quand un titre dit « relève » et que la suite donne l'avis d'avant : les deux s'accordent 247 fois sur 255 si cet avis
  a trois mois au plus, 190 sur 225 entre trois mois et un an, 95 sur 188 au-delà. L'âge de l'avis d'avant est donc
  écrit, pour qu'une règle puisse l'exiger récent.
  ② finanzen.net a retiré ses pages pour 12 sociétés sorties de l'indice, et ne suit plus Capgemini, Atos, Veolia ni Solvay
  après 2013 : pour elles, la table repose sur les titres de BFM Bourse, qui disent rarement l'avis d'arrivée.
  ③ Le nombre d'avis trouvés passe de 1 826 en 2010 à 3 434 en 2012 : rien ne prouve que les banques ont parlé deux fois plus,
  les sources se sont sans doute étoffées. Un nombre d'avis ne se compare pas d'une époque à l'autre.
  ④ Aucune source n'est horodatée : on ne peut pas exclure qu'un avis isolé soit antidaté de plus d'une séance.
  ⑤ Les fusions et changements de nom des banques (table des banques, colonne raison) viennent de la connaissance
  générale du rédacteur et des dates des sources, pas de documents.
  ⑥ Les titres de BFM Bourse sont lus par des motifs de texte ; ceux qu'ils ne comprennent pas restent des MENTIONS
  (exemple inventé : « Banque Alpha recommande l'achat ») : perdus, pas inventés. Ils se reprennent par une
  ligne de la table des titres, jamais par un motif.
  ⑦ Deux autres relevés du même dossier A-521 portent des heures (synthèses de BFM Bourse depuis 2018, pages de détail de
  finanzen.net depuis avril 2026) ; ils ne sont pas lus ici.
⑩ EFFET — Écrit un fichier, et rien d'autre.
⑪ TERMINAISON — Rend la main avec son code. Aucun appel ne peut ne pas revenir.
  [sort: oui]
⑫ DÉFINITIONS
  relever un avis : passer d'un niveau à un niveau plus haut (vendre, conserver, acheter)
  une séance : un jour où la Bourse de Paris est ouverte
  le carnet de provenance : donnees/PROVENANCE_DES_FICHIERS.csv, qui dit d'où vient chaque fichier et son empreinte
"""
import bisect
import collections
import csv
import datetime
import hashlib
import importlib.util
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CALENDRIER_DE_LA_BOURSE as CAL   # noqa: E402
import COMMUN   # noqa: E402
import CONTRATS_DES_FICHIERS as C   # noqa: E402
import LIRE_AU_CARNET_DE_PROVENANCE as CARNET   # noqa: E402  `verifier_au_carnet` et Refus (R-708)
import LIRE_LES_AVIS_DES_BANQUES as LECTEUR   # noqa: E402  la règle de la date et l'heure lisible, écrites là (R-708)
import LIRE_LES_COURS as COURS   # noqa: E402

A521 = "etudes/A521_CHECK_NEWSLETTER_Sam_03-10-2026/"
# Un lot fermé, relevé les 02, 04 et 10-10-2026. L'empreinte est ici et pas au carnet de provenance : le carnet rend privé tout
# le premier dossier d'un fichier inscrit, et le circuit public, qui publie des programmes d'etudes/, refuserait de partir.
SOURCES = (("finanzen", A521 + "avis_finanzen.csv",
            "51699c573a83ce8e277c6e8fa908bd153b9fed038ca5d0337d922bf3e94e183e"),
           ("finanzen", A521 + "collecte_10-10_societes_sorties/avis_finanzen.csv",
            "4d2cd553fbed0662f66f563fd1e8e8b6b7112500c038fa37ccd8d229c9b3ebeb"),
           ("bfm", A521 + "collecte_04-10/avis_bfm.csv",
            "8604f07aa52c79e56e682707986e7091aea7ae382e1216b44679b9693aaa02c0"),
           ("bfm", A521 + "collecte_10-10_societes_sorties/avis_bfm.csv",
            "722321d6225c5ca6901b82e531086ed6aef8559a61ac9a9b3c882892c466c1ec"))
BANQUES = "donnees/sources_avis/BANQUES_DES_AVIS.csv"
SOCIETES = "donnees/sources_avis/SOCIETES_DES_AVIS.csv"
TITRES = "donnees/sources_avis/TITRES_LUS_A_LA_MAIN.csv"
LECTEUR_DES_TITRES = A521 + "historique_avis_fr_Dim_25-10-2026/prog/extraire_syntheses.py"
TOUTES = "toutes"                      # dans SOCIETES : la ligne vaut pour les deux sources
NIVEAU_DE_FINANZEN = {"-1": "vendre", "0": "conserver", "+1": "acheter", "": ""}   # `sens` posé par l'étude A-521
Refus = CARNET.Refus


def lire_les_noms(racine):
    """Rend les deux tables de noms et le mnémonique de chaque société.

    ① RÔLE — Le seul endroit où un nom de banque ou de société devient une clé.
    ② CONTEXTE D'APPEL — `lire_les_sources`.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — Les deux tables sont au carnet ; une écriture de banque n'y est qu'une fois ; sa nature est
      BANQUE ou PRESSE ; le numéro d'une société existe à la table des identités ; deux lignes d'un même nom et d'une
      même source ne couvrent pas le même jour.
    ⑤ SORTIE — TROIS valeurs : {écriture rapprochée : ligne de BANQUES} ; {(source, nom) : [(début, fin, numéro, coupe)]} ;
      {numéro : mnémonique}, sans les sociétés au mnémonique non trouvé. `coupe` est vrai quand la société change à `début`.
      [rend: 3]
    ⑥ TRAITEMENT — ① lire et contrôler · ② mnémonique : celui de la ligne sans date de fin pour une société encore cotée,
      celui de `LIRE_LES_COURS.societes_sorties` pour une société sortie.
    ⑦ UNITÉ — Des dates AAAA-MM-JJ, bornes comprises ; vide = sans borne.
    ⑧ POURQUOI — Le mnémonique est celui sous lequel le lecteur unique des cours range la société (« SORTIE67 » pour Air
      France-KLM) : un avis rangé sous un autre code ne rencontrerait jamais ses cours. C'est la cause des neuf sociétés
      qu'un expert n'avait pas su relier le 24-12-2026 : il cherchait par le nom.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit quatre fichiers.
    ⑪ TERMINAISON — Rend la main ; lève Refus, ValueError ou OSError.
      [sort: non]
    """
    for chemin in (BANQUES, SOCIETES):
        CARNET.verifier_au_carnet(racine, chemin, None)
    _, lb = COURS._lire_csv(os.path.join(racine, BANQUES), [C.BANQUES_DES_AVIS], BANQUES)
    _, ls = COURS._lire_csv(os.path.join(racine, SOCIETES), [C.SOCIETES_DES_AVIS], SOCIETES)
    _, ident = COURS._lire_csv(os.path.join(racine, COURS.IDENTITES), [C.IDENTITES_DES_SOCIETES], COURS.IDENTITES)
    mnemo = {num: m for m, (num, _) in COURS.societes_sorties(ident).items()}
    mnemo.update({r["numero"]: r["mnemonique"].strip() for r in ident
                  if not r["fin"] and r["mnemonique"].strip() != C.MNEMONIQUE_NON_TROUVE})
    numeros = {r["numero"] for r in ident}
    banques, societes = {}, collections.defaultdict(list)
    for r in lb:
        k = COMMUN.norm(r["ecriture"].strip())
        if k in banques or r["nature"] not in ("BANQUE", "PRESSE") or not r["banque"].strip():
            raise Refus(f"{BANQUES} : « {r['ecriture']} » en double, sans nom, ou de nature inconnue")
        banques[k] = r
    for r in ls:
        if r["numero"] and r["numero"] not in numeros:
            raise Refus(f"{SOCIETES} : la société {r['numero']} n'existe pas à la table des identités")
        if not r["numero"] and not r["raison"].strip():
            raise Refus(f"{SOCIETES} : « {r['nom_source']} » n'est pas relié et ne dit pas pourquoi")
        if r["suite_coupee"] not in ("", "oui") or (r["suite_coupee"] and not (r["debut"] and r["numero"])):
            raise Refus(f"{SOCIETES} : « {r['nom_source']} », suite_coupee illisible, ou sans date de début ni numéro")
        for s in ({"finanzen", "bfm"} if r["source"] == TOUTES else {r["source"]}):
            societes[s, r["nom_source"]].append((r["debut"] or "0000", r["fin"] or "9999", r["numero"],
                                                    r["suite_coupee"] == "oui"))
    for (s, nom), periodes in societes.items():
        periodes.sort()
        for a, b in zip(periodes, periodes[1:]):
            if b[0] <= a[1]:
                raise Refus(f"{SOCIETES} : deux lignes de « {nom} » ({s}) couvrent le {b[0]}")
    return banques, dict(societes), mnemo


def lecteur_des_titres(racine):
    """Rend le module de l'étude A-521 qui sait lire un titre français d'avis de banque.

    ① RÔLE — Employer `action_et_notes`, `objectifs` et `rang` là où ils sont écrits, au lieu de les réécrire (R-708).
    ② CONTEXTE D'APPEL — `fabriquer`, une fois.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — Le programme de l'étude existe.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — chargement par chemin.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Deux lectures d'un même titre finiraient par diverger.
    ⑨ CE QUI CLOCHE — Un changement fait dans l'étude change cette table : l'épreuve qui la refait à l'octet le voit.
    ⑩ EFFET — Exécute le module (il lit le référentiel des valeurs).
    ⑪ TERMINAISON — Rend la main ou lève l'erreur de chargement.
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location("lecteur_des_titres", os.path.join(racine, LECTEUR_DES_TITRES))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def reperer_les_banques(banques, ex):
    """Rend la fonction qui dit quelles banques un texte nomme.

    ① RÔLE — Le seul endroit où un nom de banque se cherche dans un titre.
    ② CONTEXTE D'APPEL — `lire_les_sources`, une fois ; l'épreuve.
    ③ ENTRÉE — `banques` : la première valeur de `lire_les_noms` · `ex` : le lecteur des titres, pour sa mise à plat des accents.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une fonction, texte → l'ensemble des noms uniques des banques nommées.
      [rend: 1]
    ⑥ TRAITEMENT — les écritures de la table des banques, sans accent ni majuscule, en mots entiers, la plus longue d'abord.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La table des banques porte déjà toutes les écritures trouvées dans les sources : pas de seconde liste.
    ⑨ CE QUI CLOCHE — Une banque absente de la table n'est pas vue.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    ecritures = {ex.norm(r["ecriture"].strip()): r["banque"] for r in banques.values() if r["nature"] == "BANQUE"}
    motif = re.compile(r"(?<!\w)(" + "|".join(map(re.escape, sorted(ecritures, key=len, reverse=True))) + r")(?!\w)")
    return lambda texte: {ecritures[x] for x in motif.findall(ex.norm(texte))}


def lire_les_titres_a_la_main(racine):
    """Rend les titres qu'un motif lirait mal, avec leur juste lecture.

    ① RÔLE — Le seul endroit où un cas particulier de titre se corrige.
    ② CONTEXTE D'APPEL — `lire_les_sources`, une fois.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — La table est au carnet ; une ligne d'origine n'y est qu'une fois ; nature, niveaux et sens sont
      ceux du contrat ; chaque ligne dit sa raison.
    ⑤ SORTIE — UNE valeur : {ligne d'origine (« fichier:ligne ») : la ligne de la table}.
      [rend: 1]
    ⑥ TRAITEMENT — lire, contrôler.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir ⑧ du programme : les motifs sont gelés.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ; lève Refus, ValueError ou OSError.
      [sort: non]
    """
    CARNET.verifier_au_carnet(racine, TITRES, None)
    _, lignes = COURS._lire_csv(os.path.join(racine, TITRES), [C.TITRES_LUS_A_LA_MAIN], TITRES)
    for r in lignes:
        if (r["nature"] not in C.NATURES_D_UN_AVIS or r["sens"] not in ("",) + C.SENS_D_UN_AVIS or not r["raison"].strip()
                or {r["avis_avant"], r["avis_apres"]} - {"", *C.NIVEAUX_D_UN_AVIS}):
            raise Refus(f"{TITRES} : {r['ligne_d_origine']}, une case hors contrat ou sans raison")
    titres = {r["ligne_d_origine"]: r for r in lignes}
    if len(titres) != len(lignes):
        raise Refus(f"{TITRES} : une ligne d'origine y est deux fois")
    return titres


HAUT, BAS = r"achat|achet|surp|posit", r"vend|vente|sous-?p|n[ée]gat"     # le début des mots du plus haut et du plus bas niveau
AVIS = r"(?:recommandation|reco|conseil|opinion|avis|note|position)"
MONTE, DESCEND = r"rel[èe]v\w*|rehauss\w*|remont\w*", r"d[ée]grad\w*|abaiss\w*|r[ée]trograd\w*|rédui\w*"
AGENCE = r"moody|\bfitch\b|\bs ?& ?p\b|standard (?:&|and) poor"


def autre_objet(bas):
    """Dit si le changement qu'un titre annonce porte sur autre chose que l'avis d'une banque sur cette action.

    ① RÔLE — Écarter les faux changements d'avis.
    ② CONTEXTE D'APPEL — `lire_un_titre`, pour un titre lu comme un changement.
    ③ ENTRÉE — `bas` : le titre en minuscules, apostrophes droites.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — vrai si le changement porte sur : ① le secteur · ② un groupe d'actions · ③ l'objectif de cours.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une règle par forme, chacune vue dans la source : « dégrade le secteur » · « dégrade sa
      recommandation sur les » · « dégrade son objectif ». Motifs GELÉS : ⑧ du programme.
    ⑨ CE QUI CLOCHE — Une autre société nommée dans le titre (« dégrade Untel ») n'est pas vue ici : elle a sa ligne dans
      la table des titres.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    niveau = rf"\b(?:{HAUT}|{BAS}|neutre|conserver)\w*\W{{0,2}}"
    return bool(re.search(rf"\b{AVIS}\b.{{0,12}}\bsur (?:le|son) secteur|{niveau} ?sur (?:le|son) secteur|"
                          rf"\b(?:{MONTE}|{DESCEND}) (?:le|son) secteur|\b{AVIS} sur les ", bas)
                or re.search(r"\bd[ée]grad\w* (?:l'|les? |la |ses |son |sa |leurs? )objectif", bas))


def lire_un_titre(ex, titre):
    """Dit ce qu'un titre de BFM Bourse affirme de l'avis d'une banque.

    ① RÔLE — Traduire la lecture de l'étude A-521 dans les mots de la table.
    ② CONTEXTE D'APPEL — `lire_les_sources`, une fois par ligne de BFM Bourse.
    ③ ENTRÉE — `ex` : le module de `lecteur_des_titres` · `titre` : le titre, par exemple « Untel : Banque Alpha passe à l'achat » (inventé).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {nature, avant, apres, sens, change, objectif, devise}. `change` est vrai quand le titre dit
      que l'avis a changé, même sans dire vers quoi. L'exemple rend NOTE, "", acheter, relevé, vrai.
      [rend: 1]
    ⑥ TRAITEMENT — ① action et avis par `action_et_notes`, niveaux par `rang` · ② les changements que l'étude ne voit pas :
      « n'est plus vendeur » (relevé, et l'avis d'avant), « n'est plus à 'surperformance' » (abaissé), « double relèvement »
      (relevé, sans dire vers quoi), « relève ou réduit sa position », « repasse à 'surpondérer' » · ③ le sens d'un
      changement laissé sans sens · ④ si le changement porte sur autre chose (`autre_objet`), toute lecture est retirée.
    ⑦ UNITÉ — L'objectif dans sa devise.
    ⑧ POURQUOI — « passe à l'achat » prouve qu'on n'y était pas, puisque c'est le niveau le plus haut ; « passe à neutre »
      ne dit pas d'où l'on vient. Motifs GELÉS : ⑧ du programme.
    ⑨ CE QUI CLOCHE — ⑨ ⑥ du programme.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    def niveau(note):
        """Ramène une note française à trois niveaux.

        ① RÔLE — Une seule échelle.
        ② CONTEXTE D'APPEL — `lire_un_titre`.
        ③ ENTRÉE — `note` : le texte, ou vide.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : acheter, conserver, vendre ou vide.
          [rend: 1]
        ⑥ TRAITEMENT — le signe de `rang`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — « accumuler » penche à l'achat, « alléger » à la vente.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        r = ex.rang(note) if note else None
        return "" if r is None else C.NIVEAUX_D_UN_AVIS[(r > 0) - (r < 0) + 1]

    # « passe à l' "achat" », « à l''achat' », « à l’achat » (apostrophe courbe), « passe  à » : une seule écriture
    titre = re.sub(r"\bl['’]\s*[\"“«']?\s*(?=achat)", "l'", re.sub(r"\s+", " ", titre), flags=re.I)
    action, av, ap = ex.action_et_notes(titre)
    _, objectif, devise = ex.objectifs(titre)
    avant, apres = niveau(av), niveau(ap)
    bas = titre.lower().replace("’", "'")
    sens = {"relèvement": "relevé", "dégradation": "abaissé", "maintien": "maintenu", "initiation": "ouverture",
            "reprise": "ouverture"}.get(action, "")
    change = action in ("relèvement", "dégradation", "changement")
    nature = {"objectif": "OBJECTIF", "autre": "MENTION"}.get(action, "NOTE")
    plus = re.search(rf"\bn'est plus (?:à |a |en )?\W{{0,3}}(?:l'|la )?\W?(?:({HAUT})|{BAS})", bas)
    retour = re.search(r"\b(?:repasse|revient|redevient) (?:(?:à|a|en) )?(?:une? (?:opinion|recommandation|conseil) )?" + ex.NT, bas)
    geste = re.search(rf"\b(?:({MONTE})|{DESCEND}) (?:sa|son|leur) {AVIS} ?(?:(?:à|a|en) {ex.NT})?", bas)
    if plus and sens in ("", "maintenu", "relevé" if not plus.group(1) else "abaissé"):
        sens, avant = ("abaissé", "acheter") if plus.group(1) else ("relevé", "vendre")
        change, apres = True, "" if apres == avant else apres
    elif "double relèvement" in bas and not sens:
        sens, change = "relevé", True
    elif geste and not change:
        sens, change, apres = "relevé" if geste.group(1) else "abaissé", True, niveau(geste.group(2) or "")
    elif retour and not change:
        change, apres = True, niveau(retour.group(1))
        sens = {"acheter": "relevé", "vendre": "abaissé"}.get(apres, "")
    if change:
        nature = "NOTE"
        if autre_objet(bas.partition(" : ")[2] or bas):
            return {"nature": "MENTION", "avant": "", "apres": "", "sens": "", "change": False, "objectif": objectif,
                    "devise": devise}
    if change and not sens:
        if re.search(r"\b(?:relève|relevé|rehausse|rehaussé|remonte) (?:\w+ )?(?:à|de) ", bas):
            sens = "relevé"
        elif re.search(r"\bdégrad|\babaiss\w+ (?:\w+ )?(?:à|de) |\brétrograd", bas):
            sens = "abaissé"
        elif apres in ("acheter", "vendre") and re.search(r"\b(?:re)?pass\w+ (?:à|en) ", bas):
            sens = "relevé" if apres == "acheter" else "abaissé"
    if sens == "relevé" and not apres and re.search(r"\b(?:repasse|revient|remonte) (?:à|en) \W?(?:l'\W?)?achat", bas):
        apres = "acheter"
    if sens == "maintenu":
        avant = ""                     # l'avis d'avant est celui d'après : la suite le dira, ou restera muette
    return {"nature": nature, "avant": avant, "apres": apres, "sens": sens, "change": change, "objectif": objectif,
            "devise": devise}


def lire_les_sources(racine, ex, bilan):
    """Rend une ligne par avis relié, et compte tout ce qui est écarté.

    ① RÔLE — L'entrée unique des quatre fichiers sources.
    ② CONTEXTE D'APPEL — `fabriquer`, une fois.
    ③ ENTRÉE — `racine` · `ex` : le lecteur des titres · `bilan` : le dictionnaire de compteurs à remplir.
    ④ CONDITIONS D'ENTRÉE — Sources à l'empreinte de SOURCES ; dates AAAA-MM-JJ ; `sens` de finanzen.net parmi −1, 0, +1, vide ;
      écritures de banques et noms de sociétés connus à la date de la ligne.
    ⑤ SORTIE — UNE valeur : la liste des avis, chacun {mnemonique, banque, date, heure, source, lignes, epoque, et les cases
      de `lire_un_titre`}. `epoque` : combien de fois la société a changé jusque-là (colonne suite_coupee de SOCIETES).
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque ligne : ① société, écartée si aucun numéro ou aucun mnémonique · ② banque, écartée si c'est
      un journal ; si elle est la société elle-même, l'avis revient à l'autre banque que le titre nomme, s'il n'y en a
      qu'une et aucune agence de crédit, sinon il est écarté · ③ lecture de l'avis : la table des titres lus à la main
      passe avant les motifs ; un texte qui n'est plus celui de la source, ou une ligne jamais rencontrée, refuse tout.
    ⑦ UNITÉ — Des lignes.
    ⑧ POURQUOI — Un nom inconnu REFUSE tout, au lieu d'être sauté : le 23-08-2026, trois écritures de deux sociétés ont fait
      perdre 26 % d'une mesure sans un mot (A-264). Une banque ne se note pas : « Banque Alpha dans le rouge » (inventé)
      n'est pas un avis de cette banque sur elle-même. Mais la source écrit aussi « Natixis » comme auteur d'un avis que
      Société Générale donne sur Natixis (09-10-2015) : l'auteur est dans le titre.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit les fichiers ; remplit `bilan`.
    ⑪ TERMINAISON — Rend la main ; lève Refus, OSError ou ValueError.
      [sort: non]
    """
    banques, societes, mnemo = lire_les_noms(racine)
    citees, a_la_main = reperer_les_banques(banques, ex), lire_les_titres_a_la_main(racine)
    coupures = {(p[2], p[0]) for periodes in societes.values() for p in periodes if p[3]}
    out = []
    for source, chemin, empreinte in SOURCES:
        with open(os.path.join(racine, chemin), "rb") as f:
            octets = f.read()
        if hashlib.sha256(octets).hexdigest() != empreinte:
            raise Refus(f"{chemin} : empreinte différente de celle de SOURCES")
        lecteur = csv.reader(io.StringIO(octets.decode("utf-8"), newline=""), delimiter=";")
        entete = next(lecteur)
        court = chemin[len(A521):]
        for cases in lecteur:
            ici = f"{court}:{lecteur.line_num}"
            if len(cases) != len(entete):
                raise Refus(f"{ici} : {len(cases)} cases au lieu de {len(entete)}")
            r = dict(zip(entete, cases))
            jour = CAL._date_stricte(r["date"]).isoformat()
            bilan["lues", source] += 1
            periodes = [p for p in societes.get((source, r["valeur"]), []) if p[0] <= jour <= p[1]]
            if len(periodes) != 1:
                raise Refus(f"{ici} : la société « {r['valeur']} » n'est pas dans {SOCIETES} au {jour}")
            numero = periodes[0][2]
            if numero not in mnemo:
                bilan["non reliées", source, r["valeur"]] += 1
                continue
            b = banques.get(COMMUN.norm(r["emetteur"].strip()))
            if b is None:
                raise Refus(f"{ici} : la banque « {r['emetteur']} » n'est pas dans {BANQUES}")
            if b["nature"] == "PRESSE":
                bilan["journaux", source] += 1
                continue
            banque = b["banque"]
            if b["societe_maison"] == numero:
                titre = r["texte"].partition(" : ")[2]
                autres = citees(titre) - {banque}
                if len(autres) != 1 or re.search(AGENCE, titre.lower()):
                    bilan["banque sur elle-même" if not autres else "auteur non départagé", source] += 1
                    continue
                banque = autres.pop()
                bilan["auteur lu dans le titre", source] += 1
            if source == "finanzen":
                if r["sens"] not in NIVEAU_DE_FINANZEN:
                    raise Refus(f"{ici} : sens « {r['sens']} » inconnu")
                avis = {"nature": "NOTE", "avant": "", "apres": NIVEAU_DE_FINANZEN[r["sens"]], "sens": "", "change": False,
                        "objectif": r["objectif"], "devise": r["devise"]}
            else:
                avis, juste = lire_un_titre(ex, r["texte"]), a_la_main.pop(ici, None)
                if juste and juste["texte"] != r["texte"]:
                    raise Refus(f"{ici} : le titre n'est pas celui de {TITRES}")
                if juste:
                    avis.update(nature=juste["nature"], avant=juste["avis_avant"], apres=juste["avis_apres"], sens=juste["sens"],
                                change=juste["sens"] in ("relevé", "abaissé"))
            if r["heure"] and not LECTEUR.HEURE.fullmatch(r["heure"]):
                raise Refus(f"{ici} : heure « {r['heure']} » illisible")
            avis.update(mnemonique=mnemo[numero], banque=banque, date=jour, heure=r["heure"], source=source, lignes=[ici],
                        epoque=sum(n == numero and debut <= jour for n, debut in coupures))
            out.append(avis)
            bilan["gardées", source] += 1
    if a_la_main:
        raise Refus(f"{TITRES} : lignes d'origine jamais lues : {sorted(a_la_main)}")
    return out


def reunir(avis):
    """Réunit plusieurs lignes qui disent le même avis en une seule.

    ① RÔLE — La seule façon de fondre des doublons, dans une source comme entre deux.
    ② CONTEXTE D'APPEL — `reunir_les_doublons`.
    ③ ENTRÉE — `avis` : au moins une ligne, même société et même banque.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une ligne ; `contraire` est vrai si les lignes donnent deux avis différents.
      [rend: 1]
    ⑥ TRAITEMENT — date : la plus tardive, avec l'heure la plus tardive de ce jour-là · chaque case : la seule valeur non vide,
      ou vide s'il y en a deux différentes · nature : la plus riche (NOTE, puis OBJECTIF, puis MENTION).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La date la plus tardive : on ne doit jamais savoir trop tôt. Deux valeurs contraires : on ne sait pas, on
      n'en choisit pas une.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    def seule(case):
        """Rend la seule valeur non vide d'une case.

        ① RÔLE — Ne jamais départager.
        ② CONTEXTE D'APPEL — `reunir`.
        ③ ENTRÉE — `case` : son nom.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le texte, ou vide.
          [rend: 1]
        ⑥ TRAITEMENT — ensemble des valeurs non vides.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Voir `reunir`.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        v = {a[case] for a in avis if a[case]}
        return v.pop() if len(v) == 1 else ""

    jour = max(a["date"] for a in avis)
    out = dict(avis[0])
    out.update(date=jour, heure=max(a["heure"] for a in avis if a["date"] == jour),
               **{c: seule(c) for c in ("avant", "apres", "sens", "objectif", "devise")})
    if not out["objectif"]:
        out["devise"] = ""
    out["nature"] = min((a["nature"] for a in avis), key=C.NATURES_D_UN_AVIS.index)
    out["change"] = any(a["change"] for a in avis)
    out["contraire"] = any(a.get("contraire") for a in avis) or len({a["apres"] for a in avis if a["apres"]}) > 1
    if out["contraire"]:
        out["avant"] = out["sens"] = ""
    out["source"] = "+".join(sorted({s for a in avis for s in a["source"].split("+")}))
    out["lignes"] = sorted({x for a in avis for x in a["lignes"]})
    return out


def reunir_les_doublons(avis, rang_de_seance, bilan):
    """Réunit les doublons d'une même source, puis ceux des deux sources.

    ① RÔLE — Un avis, une ligne.
    ② CONTEXTE D'APPEL — `fabriquer`, une fois.
    ③ ENTRÉE — `avis` : la liste de `lire_les_sources` · `rang_de_seance` : une fonction, date → numéro de la séance de ce
      jour ou de la suivante · `bilan` : les compteurs.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste réunie.
      [rend: 1]
    ⑥ TRAITEMENT — ① même source, société, banque et jour : réunis · ② pour chaque société et banque, chaque avis de BFM
      Bourse cherche un avis de finanzen.net encore libre : d'abord le même jour ; puis, pour ceux qui restent, à une
      séance d'écart au plus et sans avis contraire, le plus proche, le plus ancien à égalité.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — Par une PROPRIÉTÉ (même société, même banque, même avis, séances voisines), jamais par une liste. Le même
      jour passe avant la séance voisine, sinon un avis de la veille volerait la place du bon. Un avis contraire à une
      séance d'écart est un changement rapide, pas un doublon ; le même jour, il est réuni et dit « inconnu ».
    ⑨ CE QUI CLOCHE — Deux avis de même niveau publiés deux séances de suite par la même banque, l'un par source, seraient
      réunis à tort : le second jour reste, donc rien n'est su trop tôt.
    ⑩ EFFET — Remplit `bilan`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    groupes = collections.defaultdict(list)
    for a in avis:
        groupes[a["source"], a["mnemonique"], a["banque"], a["date"]].append(a)
    paquets = collections.defaultdict(lambda: {"bfm": [], "finanzen": []})
    for (source, m, b, _), g in sorted(groupes.items()):
        bilan["doublons dans la source", source] += len(g) - 1
        paquets[m, b][source].append(reunir(g))
    out = []
    for cle in sorted(paquets):
        libres, reste = list(paquets[cle]["finanzen"]), []
        par_jour = {f["date"]: f for f in libres}
        for x in paquets[cle]["bfm"]:
            f = par_jour.pop(x["date"], None)
            if f is None:
                reste.append(x)
                continue
            libres.remove(f)
            bilan["réunis entre sources", "même jour"] += 1
            out.append(reunir([f, x]))
        for x in reste:
            n = rang_de_seance(x["date"])
            voisins = [f for f in libres if abs(rang_de_seance(f["date"]) - n) <= 1
                       and (not f["apres"] or not x["apres"] or f["apres"] == x["apres"])]
            if not voisins:
                out.append(x)
                continue
            f = min(voisins, key=lambda v: (abs(rang_de_seance(v["date"]) - n), v["date"]))
            libres.remove(f)
            bilan["réunis entre sources", "finanzen en avance" if f["date"] < x["date"] else "bfm en avance"] += 1
            out.append(reunir([f, x]))
        out += libres
    bilan["avis contraires le même jour"] = sum(bool(a.get("contraire")) for a in out)
    return out


def derouler_les_suites(avis, bilan):
    """Dit, pour chaque avis, l'avis d'avant de la même banque et le sens du changement.

    ① RÔLE — Transformer une suite d'avis en changements d'avis.
    ② CONTEXTE D'APPEL — `fabriquer`, une fois, après la réunion des doublons.
    ③ ENTRÉE — `avis` : la liste réunie · `bilan` : les compteurs.
    ④ CONDITIONS D'ENTRÉE — Une ligne au plus par société, banque et date.
    ⑤ SORTIE — Rien : chaque avis reçoit `avant`, `sens`, `origine`, `age`.
      [rend: rien]
    ⑥ TRAITEMENT — par société, époque de la société et banque, dans l'ordre des dates, en gardant le dernier niveau connu : ① OBJECTIF et MENTION
      ne disent rien et ne changent rien · ② l'avis d'avant écrit par la source, sinon le dernier connu, avec son âge ·
      ③ le sens écrit par la source, sinon la comparaison des deux niveaux ; aucun des deux connus : vide, jamais
      « ouverture » · ④ si le sens écrit contredit l'avis d'avant déduit, ou est impossible depuis lui (relevé depuis acheter, abaissé depuis
      vendre), cet avis d'avant est effacé · ⑤ un changement
      sans niveau d'arrivée, ou deux avis contraires, rend le dernier niveau inconnu · ⑥ un changement annoncé sans son sens
      (« passe à neutre ») le reçoit des deux niveaux s'ils sont connus et différents.
    ⑦ UNITÉ — L'âge en jours de calendrier.
    ⑧ POURQUOI — Le premier avis VU d'une banque n'est pas une ouverture de couverture : la source commence en 2005, les
      banques avant. Et après « Goldman abaisse son conseil » sans dire vers quoi, comparer l'avis suivant à celui
      d'avant dirait « maintenu », ce qui est faux : la suite est coupée. Elle l'est aussi quand la société change : un avis
      sur Lafarge n'est pas l'avis d'avant d'un avis sur LafargeHolcim (Exane, 21-07-2015).
    ⑨ CE QUI CLOCHE — ⑨ ① du programme.
    ⑩ EFFET — Modifie les avis ; remplit `bilan`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    ordre = C.NIVEAUX_D_UN_AVIS.index
    suites = collections.defaultdict(list)
    for a in avis:
        suites[a["mnemonique"], a["epoque"], a["banque"]].append(a)
    for suite in suites.values():
        suite.sort(key=lambda a: a["date"])
        dernier, vu_le = "", None
        for a in suite:
            a["origine"] = a["age"] = ""
            if a["nature"] != "NOTE":
                continue
            jour = datetime.date.fromisoformat(a["date"])
            if a["sens"]:
                a["origine"] = "ECRIT"
            if dernier and not a["avant"] and a["sens"] != "ouverture" and not a["contraire"]:
                compare = ""
                if a["apres"]:
                    d = ordre(a["apres"]) - ordre(dernier)
                    compare = "relevé" if d > 0 else "abaissé" if d < 0 else "maintenu"
                # sans niveau d'arrivée, une contradiction se voit quand même : on ne monte pas depuis « acheter »
                accord = compare == a["sens"] if a["sens"] and compare else (
                    (a["sens"], dernier) not in (("relevé", "acheter"), ("abaissé", "vendre")))
                if a["sens"] and compare:
                    tranche = "3 mois au plus" if (jour - vu_le).days <= 92 else (
                        "3 mois à 1 an" if (jour - vu_le).days <= 366 else "plus d'un an")
                    bilan["sens écrit face à la suite", a["sens"], tranche, "accord" if accord else "désaccord"] += 1
                if accord:
                    a["avant"], a["age"] = dernier, str((jour - vu_le).days)
                    if not a["sens"] and compare and (not a["change"] or compare != "maintenu"):
                        a["sens"], a["origine"] = compare, "DEDUIT"
            if a["apres"]:
                dernier, vu_le = a["apres"], jour
            elif a["change"] or a["contraire"]:
                dernier, vu_le = "", None


def fabriquer(racine):
    """Rend les lignes de la table et le bilan de leur fabrication.

    ① RÔLE — Toute la fabrication, sans rien écrire.
    ② CONTEXTE D'APPEL — `main` ; l'épreuve, pour refaire la table déposée.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — Celles du programme.
    ⑤ SORTIE — DEUX valeurs : les lignes (dictionnaires au contrat AVIS_DES_BANQUES, triées par séance connue, société,
      banque, date) et le bilan ({clé : nombre}).
      [rend: 2]
    ⑥ TRAITEMENT — Les étapes ① à ⑥ du programme.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le calendrier va jusqu'au 31-12-2026 par la liste d'Euronext : le dernier avis a donc une séance après lui.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ; lève Refus, OSError, ValueError.
      [sort: non]
    """
    bilan = collections.Counter()
    seances = LECTEUR.lire_les_seances(racine)
    avis = lire_les_sources(racine, lecteur_des_titres(racine), bilan)
    avis = reunir_les_doublons(avis, lambda d: bisect.bisect_left(seances, d), bilan)
    derouler_les_suites(avis, bilan)
    lignes = []
    for a in avis:
        lignes.append(dict(zip(C.AVIS_DES_BANQUES, (
            a["mnemonique"], a["banque"], a["date"], a["heure"],
            LECTEUR.seance_connue(a["date"], a["heure"], seances), a["nature"], a["avant"], a["apres"], a["sens"], a["origine"], a["age"], a["objectif"], a["devise"], a["source"],
            "+".join(a["lignes"])))))
    lignes.sort(key=lambda r: (r["seance_connue"], r["mnemonique"], r["banque"], r["date_publication"]))
    return lignes, bilan


def dire_le_bilan(lignes, bilan):
    """Affiche le bilan de la fabrication.

    ① RÔLE — Montrer ce que la table contient et ce qu'elle a perdu, sans qu'un chiffre soit recopié à la main (R-728).
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `lignes` · `bilan` : les deux rendus de `fabriquer`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — les compteurs, puis un tableau par année.
    ⑦ UNITÉ — Des lignes et des avis.
    ⑧ POURQUOI — Un avis perdu en silence est le défaut que ce projet a payé le plus cher.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Affiche.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    for k, n in sorted(bilan.items(), key=lambda t: str(t[0])):
        print(f"{' · '.join(k) if isinstance(k, tuple) else k} : {n}")
    print("année;avis;finanzen seul;bfm seul;les deux;avis d'arrivée connu;relevés écrits;relevés déduits;passages à acheter")
    for an in sorted({r["date_publication"][:4] for r in lignes}):
        L = [r for r in lignes if r["date_publication"].startswith(an)]
        s = collections.Counter(r["sources"] for r in L)
        rel = collections.Counter(r["origine_du_sens"] for r in L if r["sens"] == "relevé")
        print(an, len(L), s["finanzen"], s["bfm"], s["bfm+finanzen"], sum(bool(r["avis_apres"]) for r in L), rel["ECRIT"],
              rel["DEDUIT"], sum(r["sens"] == "relevé" and r["avis_apres"] == "acheter" for r in L), sep=";")
    print(f"TOTAL : {len(lignes)} avis, {len({r['mnemonique'] for r in lignes})} sociétés, "
          f"{len({r['banque'] for r in lignes})} banques")


def main(argv):
    """Fabrique la table et l'écrit.

    ① RÔLE — La commande.
    ② CONTEXTE D'APPEL — Le lancement à la main ; l'épreuve.
    ③ ENTRÉE — `argv` : le nom du programme, la racine, le fichier de sortie.
    ④ CONDITIONS D'ENTRÉE — Celles du programme.
    ⑤ SORTIE — UNE valeur : le code 0, 1 ou 2 (⑤ du programme).
      [rend: 1]
    ⑥ TRAITEMENT — fabriquer, écrire dans un fichier provisoire, le renommer, dire le bilan.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le renommage d'un seul geste : une panne ne laisse jamais une moitié de table.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit le fichier de sortie.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if len(argv) != 3:
        print("IMPOSSIBLE : usage — FABRIQUER_LES_AVIS_DES_BANQUES.py <racine> <fichier de sortie>")
        return 2
    racine, sortie = argv[1:]
    if os.path.exists(sortie):
        print(f"IMPOSSIBLE : {sortie} existe déjà, rien n'est écrasé")
        return 2
    try:
        lignes, bilan = fabriquer(racine)
        with open(sortie + ".part", "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, C.AVIS_DES_BANQUES, lineterminator="\n")
            w.writeheader()
            w.writerows(lignes)
        os.replace(sortie + ".part", sortie)
    except Refus as e:
        print(f"REFUSÉ : {e}")
        return 1
    except (OSError, ValueError) as e:
        print(f"IMPOSSIBLE : {type(e).__name__} : {e}")
        return 2
    dire_le_bilan(lignes, bilan)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
