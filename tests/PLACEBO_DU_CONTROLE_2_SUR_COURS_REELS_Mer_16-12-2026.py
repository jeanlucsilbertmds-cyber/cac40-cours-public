#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PLACEBO_DU_CONTROLE_2_SUR_COURS_REELS_Mer_16-12-2026.py — Mer 16-12-2026 (Paris). SIMULATION UNIQUEMENT : des
stratégies FICTIVES SANS TALENT jouées sur des cours RÉELS du passé ; aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — Le contrôle 2 du juge (« la stratégie fait-elle mieux que le jour au hasard ? ») est mesuré par
`MODULE_JUGEMENT.etalon_hasard(..., mode="meme_type")` (le MOTIF DÉCALÉ d'A-1471) puis
`MODULE_CONTROLE_2_DU_HASARD.mesurer_le_hasard`. Dans le monde FICTIF de BANC_DES_TRICHEURS il rejette à tort ≈ 5 % des
stratégies sans talent au seuil 0,05 ; l'économètre neuf du 16-12-2026 a montré que, dans un monde à tendances par
épisodes, la part peut monter à 7,6 %. Trois experts neufs ont exigé le 16-12-2026, avant le premier verdict réel
(condition « experts » de P-BANC, A-1380/A-1381), de la MESURER SUR LES VRAIES SÉANCES : c'est ce placebo. Des achats
tirés au hasard (aucun talent, par construction) sur le calendrier réel des 70 %, sous les formes de grappes de
`BANC_DES_TRICHEURS.CAS_EN_GRAPPES` (plus deux formes CONCENTRÉES sur 200 séances), passent par le VRAI chemin du
contrôle 2 ; on compte la part rejetée à tort aux seuils 0,05 et 0,005.

LES FAITS SUR LESQUELS IL REPOSE (mesurés le 16-12-2026 dans /tmp/placebo, branche travail-placebo) :
  · LA FRONTIÈRE DES 70 % : le dépôt la FIXE par une date écrite une fois, `CONTRATS_DES_FICHIERS.FRONTIERE_70_30_DECIDEE`
    = 2018-10-15 (A-1155, décision de Jean-Luc du 02-12-2026 à 17h07 « Examen du 15-10-2018 au 29-12-2023 » ; A-1197
    « la frontière 70/30 est la même pour toutes les stratégies »). Ce programme LIT cette date ; il ne la recalcule
    pas (la recalculer par `frontiere_de_la_fiche` demanderait le calendrier des 30 %).
  · LES COURS : la consigne disait donnees/cours_maitre.csv ; ce fichier commence le 2024-01-02 (mesure du
    16-12-2026 : 53 valeurs, première date 2024-01-02) : il ne porte AUCUNE séance avant la frontière. Les cours des
    70 % que lit la moulinette (JOUER_LES_VERSIONS) sont ceux du témoin figé des vingt ans, nommé une fois par
    `PREPARER_LA_MOULINETTE_D_ESSAI.COURS_DES_VINGT_ANS` (lu, jamais recopié, R-708). C'est lui qui est lu ici.
  · L'UNIVERS : les valeurs du témoin qui ont une séance à CHAQUE date du calendrier des 70 % (propriété, pas liste :
    21 valeurs le 16-12-2026 sur 75) ; chaque stratégie en tire 20 au hasard (`BT.VALEURS_DU_MONDE_EN_GRAPPES`), comme
    le banc des tricheurs.
  · LE TYPE DE MARCHÉ : le découpage du jour même du juge (`MODULE_QUAND_JOUER.decoupage_du_jour_meme`, réglages de
    donnees/REGLAGES_DES_TYPES_DE_MARCHE.csv, indice lu par `DATER_LES_TYPES_DE_MARCHE.lire_l_indice` JUSQU'À la
    veille de la frontière) : il ne lit que les séances connues à chaque clôture, donc les mêmes types que le juge.
  · LES FRAIS : `MODULE_POSITIONS.pnl_net` (capital 100 000 €, frais des deux ordres lus au barème
    donnees/BAREME_FRAIS.csv par `frais_aller_retour`) ; aucun taux n'est écrit ici.
  · LA GARDE DES 30 % : les lignes du témoin et de l'indice datées de la frontière ou après sont LUES SUR LE DISQUE
    (le fichier est d'un seul tenant) mais ÉCARTÉES avant tout calcul ; `_garde_des_30` vérifie, après coup, qu'aucune
    date ≥ frontière n'est entrée dans les cours, le découpage, une opération ou un achat tiré ; sinon code 2.

VERDICT (consigne du Chat du 16-12-2026) : par cas, ROUGE si la borne BASSE de Wilson à 95 % de la part rejetée à tort
au seuil 0,05 dépasse 0,08, ou si celle au seuil 0,005 dépasse 1,6 × 0,005 = 0,008. Le comptage « rejetée » passe par
`MODULE_CONTROLE_2_DU_HASARD.juger_la_barre` (PASSE si p < seuil, INCONNU si 1 ÷ tirages n'est pas sous le seuil).

① RÔLE — Mesurer la taille réelle du contrôle 2 sur les vraies séances des 70 %, et rougir si elle est trop grande.
② CONTEXTE D'APPEL — À la main : `python3 -B tests/PLACEBO_DU_CONTROLE_2_SUR_COURS_REELS_Mer_16-12-2026.py <racine>`
  (petit lancement, moins de 2 minutes, plus le sabotage) ; sur GitHub, la famille d'épreuves longues `Placebo` de
  tests/LANCEMENT_DES_EPREUVES.json : `<racine> --longue --tranche <k> <n>`.
③ ENTRÉE — `<racine>` · `--longue` (1 000 stratégies par cas réparties sur les tranches) · `--tranche k n` (n doit être
  un multiple du nombre de cas, 10 : tranche k = cas k mod 10, part k ÷ 10 des 1 000 stratégies) · `--sans-sabotage` ·
  `--saboter` (accepté sans effet, comme l'épreuve du motif décalé : la certification de nuit peut le passer ; les
  sabotages sont joués par défaut).
④ CONDITIONS D'ENTRÉE — Python 3.9+, numpy ; le témoin des vingt ans, l'indice, le barème et les réglages des types
  présents à la racine.
⑤ SORTIE — Code 0 : VERT · 1 : ROUGE (une part trop grande, ou un sabotage qui ne mord pas) · 2 : impossible (R-734 :
  données illisibles, garde des 30 % violée, cas sans aucune stratégie mesurée, ligne de commande fausse). Sur la
  sortie standard : une ligne par cas (parts, bornes de Wilson, n, INCONNU, comptes bruts x05/x005 pour l'assemblage
  des tranches), puis « VERDICT : … ».
⑥ TRAITEMENT — lire les cours (70 % seulement) et le découpage ; pour chaque cas et chaque stratégie : tirer ses achats
  (`BT.motif_en_grappes`, aucun talent), les jouer sur cours réels, p par le vrai chemin avec
  `nombre_de_tirages(0,005)` tirages ; compter ; juger ; puis le sabotage ; puis la garde.
⑦ UNITÉ — Parts (fractions) ; séances ; euros pour 100 000 €.
⑧ POURQUOI — Demande des 3 experts neufs du 16-12-2026 (A-1380/A-1381, condition « experts » de P-BANC) ; R-731
  (épreuve avec sabotage) ; R-732 (vraies lignes) ; R-734 (un contrôle qui n'a pas tourné rend un code non nul).
⑨ CE QUI CLOCHE — ① Sortie toujours à l'horizon de 10 séances (pas d'objectif ni de stop), sans dividende ni
  glissement : la mécanique n'est pas celle d'une fiche, c'est un placebo de la MESURE. ② Seules les 21 valeurs
  présentes à toutes les séances des 70 % sont tirées (survivantes) : le biais touche la version ET le hasard de la même
  façon. ③ Une tranche juge ses seules stratégies. Avec n = 10 (la famille déclarée), une tranche = UN cas entier,
  1 000 stratégies : son verdict est celui du cas. Avec n = 20, 30 …, une tranche ne juge qu'une part ; le verdict sur
  les 1 000 s'obtient en additionnant les comptes bruts (x05, x005, n) des tranches du même cas — aucun assembleur
  n'est écrit ici. ④ Le sabotage « tirage par journée » n'a mordu, en local (60 stratégies), que nettement au seuil
  0,005 et au seuil 0,05 sur grappe_meme_10 (voir la sortie) ; il est rejoué dans les tranches de ses deux cas.
  ⑤ Graines fixes :
  rejouable à l'identique.
⑩ EFFET — Aucun fichier écrit ; lit le témoin des vingt ans, l'indice, le barème, les réglages.
⑪ TERMINAISON — Bornée par cas × stratégies × tirages × achats ; aucun réseau.
"""

import csv
import os
import sys
import time

SEUIL_05, SEUIL_005 = 0.05, 0.005
PLAFOND_05 = 0.08                       # borne basse de Wilson au-delà de laquelle le seuil 0,05 est trop indulgent
PLAFOND_005 = 1.6 * SEUIL_005           # = 0,008 (consigne du Chat du 16-12-2026)
FENETRE_CONCENTREE = 200                # séances de signaux des cas « concentre_200_* » (consigne : « ~200 séances »)
CAS_CONCENTRES = ("concentre_200_meme_jour_1", "concentre_200_grappe_meme_5")
STRATEGIES_LONGUES = 1000               # par cas, réparties sur les tranches
STRATEGIES_LOCALES = 12                 # par cas, petit lancement local
STRATEGIES_DU_SABOTAGE = 60             # sur chaque cas saboté
CAS_SABOTES = ("grappe_indep_10", "grappe_meme_10")


def principal(argv):
    """Point d'entrée : lit la ligne de commande, joue le placebo et le sabotage, rend le code de sortie.

    ① RÔLE — Enchaîner lecture, mesure, verdict, sabotage et garde.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` (voir ③ de l'en-tête).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire les options · ② importer les modules de <racine>/programmes · ③ `_lire_les_70` ·
      ④ pour chaque cas de la tranche : `_taux_sur_cours_reels`, puis `_juger_un_cas` · ⑤ le sabotage « tirage par
      journée » (`MODULE_JUGEMENT.grappes_du_motif` remplacé le temps du calcul) doit faire rougir · ⑥ `_garde_des_30`,
      puis son sabotage (la date de la frontière glissée parmi les dates vues doit la faire parler).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir l'en-tête.
    ⑨ CE QUI CLOCHE — Le sabotage n'est joué que dans les tranches des cas sabotés, part 0 (sinon il coûterait autant
      que la mesure dans chaque tranche).
    ⑩ EFFET — Écrit sur la sortie standard.
    ⑪ TERMINAISON — Bornée.
      [sort: non]
    """
    argv = list(argv)
    tranche = None
    if "--tranche" in argv:
        i = argv.index("--tranche")
        try:
            tranche = (int(argv[i + 1]), int(argv[i + 2]))
        except (IndexError, ValueError):
            print("usage : --tranche <k> <n>")
            return 2
        del argv[i:i + 3]
    pos = [a for a in argv if not a.startswith("--")]
    opts = [a for a in argv if a.startswith("--")]
    if len(pos) != 1 or any(o not in ("--longue", "--sans-sabotage", "--saboter") for o in opts):
        print("usage : <racine> [--longue] [--tranche <k> <n>] [--sans-sabotage] [--saboter]")
        return 2
    racine = os.path.abspath(pos[0])
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import MODULE_JUGEMENT as J
    import MODULE_CONTROLE_2_DU_HASARD as C2
    import BANC_DES_TRICHEURS as BT
    tous = tuple(BT.CAS_EN_GRAPPES) + CAS_CONCENTRES
    longue = "--longue" in opts
    saboter = "--sans-sabotage" not in opts
    if tranche is not None:
        k, n = tranche
        if n % len(tous) or not 0 <= k < n:
            print("--tranche : n doit être un multiple de %d (le nombre de cas) et 0 ≤ k < n ; reçu %d %d" % (
                len(tous), k, n))
            return 2
        parts = n // len(tous)
        cas_joues, part = (tous[k % len(tous)],), k // len(tous)
        n_total = STRATEGIES_LONGUES
        bornes = (part * n_total // parts, (part + 1) * n_total // parts)
        saboter = saboter and part == 0 and cas_joues[0] in CAS_SABOTES
    else:
        cas_joues = tous
        n_total = STRATEGIES_LONGUES if longue else STRATEGIES_LOCALES
        bornes = (0, n_total)
    n_tirages = C2.nombre_de_tirages(SEUIL_005)
    t0 = time.time()
    try:
        monde = _lire_les_70(racine)
    except Exception as e:                                          # R-734
        print("IMPOSSIBLE données illisibles : %r" % (e,))
        print("VERDICT : IMPOSSIBLE")
        return 2
    print("PLACEBO DU CONTRÔLE 2 SUR COURS RÉELS — frontière %s (CONTRATS.FRONTIERE_70_30_DECIDEE), %d séances des 70 %% "
          "(%s → %s), %d valeurs pleines, %d lignes des 30 %% écartées, %d tirages (nombre_de_tirages(0,005)), "
          "stratégies %d à %d par cas" % (monde["frontiere"], len(monde["calendrier"]), monde["calendrier"][0],
                                          monde["calendrier"][-1], len(monde["pleines"]), monde["ecartees"],
                                          n_tirages, bornes[0], bornes[1] - 1), flush=True)
    print("   ligne réelle lue (R-732) : %s" % monde["premiere_ligne"], flush=True)
    rouges, impossibles, vus = [], [], set()
    for cas in cas_joues:
        r = _taux_sur_cours_reels(J, C2, BT, monde, cas, bornes, n_tirages, vus)
        etat, texte = _juger_un_cas(J, r)
        print(("%-10s" % etat) + texte, flush=True)
        (rouges if etat == "ROUGE" else impossibles if etat == "IMPOSSIBLE" else []).append(cas)
    if saboter:
        orig = J.grappes_du_motif

        def par_journee(intervalles):
            """Sabotage : une grappe = une journée de signal (l'ancien tirage d'A-1380 ③), comme le sabotage 1 d'E1.

            ① RÔLE — Retirer au motif décalé ce qu'il apporte : les journées consécutives redeviennent indépendantes.
            ② CONTEXTE D'APPEL — `_tirer_le_motif_decale`, à la place de `grappes_du_motif`, le temps du sabotage.
            ③ ENTRÉE — `intervalles` : (rang du signal, rang de sortie) par opération.
            ④ CONDITIONS D'ENTRÉE — —
            ⑤ SORTIE — UNE valeur : la liste des grappes (indices), une par date de signal.
              [rend: 1]
            ⑥ TRAITEMENT — grouper par rang de signal.
            ⑦ UNITÉ — Rangs de séance.
            ⑧ POURQUOI — R-731 : une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration.
            ⑨ CE QUI CLOCHE — —
            ⑩ EFFET — Aucun.
            ⑪ TERMINAISON — Rend la main.
              [sort: non]
            """
            g = {}
            for i, (d, _f) in enumerate(intervalles):
                g.setdefault(d, []).append(i)
            return [g[d] for d in sorted(g)]
        for cas in CAS_SABOTES:
            if cas not in cas_joues:
                continue
            J.grappes_du_motif = par_journee
            try:
                r = _taux_sur_cours_reels(J, C2, BT, monde, cas, (0, STRATEGIES_DU_SABOTAGE), n_tirages, vus)
            finally:
                J.grappes_du_motif = orig
            etat, texte = _juger_un_cas(J, r)
            mord = etat == "ROUGE"
            print(("VERT      " if mord else "ROUGE     ") + "SABOTAGE (tirage par journée) %s : %s" % (
                "MORD" if mord else "NE MORD PAS", texte), flush=True)
            if not mord:
                rouges.append("sabotage " + cas)
    garde = _garde_des_30(monde, vus)
    print(("VERT      " if not garde else "IMPOSSIBLE") + " GARDE DES 30 %% : %s" % (
        "aucune date ≥ %s dans les cours, le découpage, l'indice et %d dates distinctes de signal ou de sortie lues" % (
            monde["frontiere"], len(vus))
        if not garde else garde), flush=True)
    # SABOTAGE DE LA GARDE (toujours joué, il ne coûte rien) : la date de la frontière même, glissée parmi les dates
    # vues, doit la faire parler ; sinon la garde est une décoration (R-731) et la mesure est IMPOSSIBLE
    garde_sabotee = _garde_des_30(monde, set(vus) | {monde["frontiere"]})
    print(("VERT      " if garde_sabotee else "IMPOSSIBLE") + " SABOTAGE DE LA GARDE (la date de la frontière "
          "glissée) %s : %s" % ("MORD" if garde_sabotee else "NE MORD PAS", garde_sabotee or "garde muette"), flush=True)
    if not garde_sabotee:
        garde = garde or "la garde des 30 % ne voit pas une date de la frontière"
    print("durée : %.0f s" % (time.time() - t0))
    if garde or impossibles:
        print("VERDICT : IMPOSSIBLE (%s)" % (garde or ", ".join(impossibles)))
        return 2
    print("VERDICT : %s (%d rouge(s)%s)" % ("VERT" if not rouges else "ROUGE", len(rouges),
                                          (" : " + ", ".join(rouges)) if rouges else ""))
    return 0 if not rouges else 1


def _lire_les_70(racine):
    """Lit les cours RÉELS et le découpage du jour même, strictement AVANT la frontière décidée.

    ① RÔLE — Donner au placebo le monde réel des 70 %, sans rien des 30 %.
    ② CONTEXTE D'APPEL — `principal`, une fois.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — Le témoin nommé par `PREPARER_LA_MOULINETTE_D_ESSAI.COURS_DES_VINGT_ANS` a les colonnes
      valeur, date, open, close ; l'indice et les réglages des types sont présents.
    ⑤ SORTIE — UNE valeur : {frontiere, calendrier (dates triées), pleines (valeurs à toutes les séances), cours
      {valeur → [{date, open, close}]} des seules valeurs pleines, decoupage, ecartees (lignes des 30 % écartées),
      premiere_ligne}.
      [rend: 1]
    ⑥ TRAITEMENT — ① frontière lue au contrat · ② chaque ligne du témoin datée ≥ frontière est comptée puis jetée ·
      ③ calendrier = dates restantes ; valeurs pleines = celles qui ont toutes ces dates · ④ indice lu jusqu'à la
      dernière séance du calendrier ; découpage du jour même avec les réglages du fichier.
    ⑦ UNITÉ — Euros ; dates AAAA-MM-JJ.
    ⑧ POURQUOI — R-708 (frontière, témoin, réglages et découpage lus là où le dépôt les déclare) ; consigne des
      experts : aucune séance des 30 % ne doit servir.
    ⑨ CE QUI CLOCHE — Les lignes des 30 % passent par le lecteur csv avant d'être jetées : « non lues » veut dire
      « n'entrent dans aucun calcul », vérifié par `_garde_des_30`.
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ou lève (fichier absent, colonne absente, réglage hors domaine).
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as CT
    import PREPARER_LA_MOULINETTE_D_ESSAI as PM
    import DATER_LES_TYPES_DE_MARCHE as D
    import MODULE_QUAND_JOUER as QJ
    frontiere = CT.FRONTIERE_70_30_DECIDEE
    cours, ecartees, premiere = {}, 0, None
    with open(os.path.join(racine, PM.COURS_DES_VINGT_ANS), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if not row["date"] < frontiere:
                ecartees += 1
                continue
            if premiere is None:
                premiere = ",".join(row[c] for c in ("valeur", "date", "open", "close"))
            cours.setdefault(row["valeur"], []).append(
                {"date": row["date"], "open": float(row["open"]), "close": float(row["close"])})
    calendrier = sorted({s["date"] for serie in cours.values() for s in serie})
    pleines = sorted(v for v, serie in cours.items() if len({s["date"] for s in serie}) == len(calendrier))
    cours = {v: sorted(cours[v], key=lambda s: s["date"]) for v in pleines}
    reg = D.lire_les_reglages(racine)
    dates, prix, _b = D.lire_l_indice(racine, jusqu_au=calendrier[-1])
    dec = QJ.decoupage_du_jour_meme(dict(zip(dates, prix)), reg["fenetre_de_volatilite"], reg["centile_d_agitation"])
    if len(pleines) < 20:
        raise ValueError("%d valeurs pleines seulement (20 exigées)" % len(pleines))
    return {"frontiere": frontiere, "calendrier": calendrier, "pleines": pleines, "cours": cours, "decoupage": dec,
            "ecartees": ecartees, "premiere_ligne": premiere, "dates_indice": dates}


def _taux_sur_cours_reels(J, C2, BT, monde, cas, bornes, n_tirages, vus):
    """Joue les stratégies sans talent d'un cas sur cours réels et compte les rejets à tort aux deux seuils.

    ① RÔLE — Le cœur du placebo : le pendant, sur cours réels, de `BANC_DES_TRICHEURS.taux_du_controle_2`.
    ② CONTEXTE D'APPEL — `principal`, une fois par cas, et une fois par cas saboté.
    ③ ENTRÉE — modules J, C2, BT · `monde` (de `_lire_les_70`) · `cas` : un nom de CAS_EN_GRAPPES ou de CAS_CONCENTRES ·
      `bornes` : (première, dernière + 1) stratégie à jouer (la graine de chacune dépend de son rang et du cas : une
      tranche rejoue exactement ses stratégies) · `n_tirages` · `vus` : ensemble où ranger chaque date lue (garde).
    ④ CONDITIONS D'ENTRÉE — numpy.
    ⑤ SORTIE — UNE valeur : {cas, n (p mesuré), x05, x005 (rejetées à tort), inc005 (INCONNU de la barre 0,005),
      inconnus {raison → compte}}.
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque stratégie : ① 20 valeurs pleines tirées · ② achats par `BT.motif_en_grappes` (talent 0)
      sur les séances typées du calendrier — fenêtre de 200 séances de signaux tirée au hasard pour les cas concentrés ·
      ③ chaque achat joué par `entree` (signal d, achat à l'ouverture de d + 1, vente à la clôture 10 séances plus
      tard, `MODULE_POSITIONS.pnl_net`) · ④ `etalon_hasard` mode « meme_type » avec le découpage réel, puis
      `mesurer_le_hasard` · ⑤ `juger_la_barre` aux deux seuils.
    ⑦ UNITÉ — Euros ; séances.
    ⑧ POURQUOI — R-708 : les formes d'achats, le tirage et la mesure sont ceux du dépôt, appelés, jamais recopiés.
    ⑨ CE QUI CLOCHE — La sortie à l'horizon est celle du monde des grappes (`BT.HORIZON_DU_MONDE_EN_GRAPPES`).
    ⑩ EFFET — Remplit `vus` ; lit le barème (MODULE_POSITIONS).
    ⑪ TERMINAISON — Bornée par stratégies × tirages × achats ; `motif_en_grappes` lève après 10 000 essais.
      [sort: non]
    """
    import numpy as np
    import MODULE_POSITIONS as MP
    H = BT.HORIZON_DU_MONDE_EN_GRAPPES
    cal, cours, dec = monde["calendrier"], monde["cours"], monde["decoupage"]
    T = len(cal)
    memoire = {}

    def entree(v, j):
        """Joue UN achat réel : achat à l'ouverture de la séance j, vente à la clôture de la séance j + H.

        ① RÔLE — La mécanique d'achat-sortie du placebo, sur cours réels.
        ② CONTEXTE D'APPEL — `_taux_sur_cours_reels` (achats de la version) et `etalon_hasard` (achats tirés).
        ③ ENTRÉE — `v` : une valeur pleine · `j` : rang de la séance d'achat dans sa série.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : {net, date_sortie, motif} ou None si j + H dépasse les 70 %.
          [rend: 1]
        ⑥ TRAITEMENT — `MODULE_POSITIONS.pnl_net(ouverture j, clôture j + H, v, date j, date j + H)` ; mémorisé.
        ⑦ UNITÉ — Euros pour 100 000 €.
        ⑧ POURQUOI — Les frais viennent du barème, jamais d'un taux écrit ici (garde-fou des frais).
        ⑨ CE QUI CLOCHE — Ni dividende ni glissement.
        ⑩ EFFET — Range les dates lues dans `vus`.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        cle = (v, j)
        if cle not in memoire:
            s = cours[v]
            if j < 0 or j + H >= len(s):
                memoire[cle] = None
            else:
                vus.add(s[j + H]["date"])
                memoire[cle] = {"net": MP.pnl_net(s[j]["open"], s[j + H]["close"], v, s[j]["date"],
                                                  s[j + H]["date"]),
                                "date_sortie": s[j + H]["date"], "motif": "HORIZON"}
        return memoire[cle]
    types = dec.types if hasattr(dec, "types") else {}
    typees = [i for i, d in enumerate(cal) if types.get(d, "INCONNU") != "INCONNU"]
    debut = typees[0]
    forme = cas.replace("concentre_%d_" % FENETRE_CONCENTREE, "")
    graine_du_cas = sum(ord(c) for c in cas)
    x05 = x005 = n = inc005 = 0
    inconnus = {}
    for k in range(bornes[0], bornes[1]):
        rng = np.random.default_rng([20261216, graine_du_cas, k])
        univers = [monde["pleines"][i] for i in sorted(rng.choice(len(monde["pleines"]),
                                                                    BT.VALEURS_DU_MONDE_EN_GRAPPES, replace=False))]
        fin = T - H - 1
        if forme != cas:
            d0 = int(rng.integers(debut, fin - FENETRE_CONCENTREE - H))
            achats = BT.motif_en_grappes(forme, rng, d0, d0 + FENETRE_CONCENTREE + H + 1)
        else:
            achats = BT.motif_en_grappes(forme, rng, debut, fin)
        ops = []
        for d, s in achats:
            o = dict(entree(univers[s], d + 1))
            o.update({"date_signal": cal[d], "valeur": univers[s]})
            vus.add(cal[d])
            ops.append(o)
        rendu = J.etalon_hasard(ops, cours, univers, None, None, None, None, mode="meme_type", n_tirages=n_tirages,
                                graine=1000 + k, entree=entree, admis=lambda v, j: True, decoupage=dec)
        m = C2.mesurer_le_hasard(ops, rendu)
        if m["valeur"] is None:
            inconnus[m["raison"][:70]] = inconnus.get(m["raison"][:70], 0) + 1
            continue
        n += 1
        x05 += C2.juger_la_barre(m["valeur"], m["tirages"], SEUIL_05)[0] == "PASSE"
        e005 = C2.juger_la_barre(m["valeur"], m["tirages"], SEUIL_005)[0]
        x005 += e005 == "PASSE"
        inc005 += e005 == "INCONNU"
    return {"cas": cas, "n": n, "x05": x05, "x005": x005, "inc005": inc005, "inconnus": inconnus}


def _juger_un_cas(J, r):
    """Rend l'état d'un cas (VERT, ROUGE, IMPOSSIBLE) et sa ligne affichée, avec les bornes de Wilson.

    ① RÔLE — Appliquer le verdict de la consigne à un cas.
    ② CONTEXTE D'APPEL — `principal`, une fois par cas et par sabotage.
    ③ ENTRÉE — `J` : MODULE_JUGEMENT (pour `bornes_de_wilson`) · `r` : le rendu de `_taux_sur_cours_reels`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : l'état et le texte.
      [rend: 2]
    ⑥ TRAITEMENT — n = 0 → IMPOSSIBLE (R-734) ; sinon bornes de Wilson (z = 1,96) aux deux seuils ; ROUGE si la borne
      basse à 0,05 dépasse 0,08 ou celle à 0,005 dépasse 0,008.
    ⑦ UNITÉ — Fractions.
    ⑧ POURQUOI — Consigne du Chat du 16-12-2026 ; une seule formule de Wilson au dépôt (R-708).
    ⑨ CE QUI CLOCHE — La borne BASSE ne rougit qu'avec un écart significatif : un petit lancement local ne peut
      rougir que sur un écart grand (voulu : il sert de fumée, la mesure est la version longue).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    n = r["n"]
    inc = sum(r["inconnus"].values())
    if n == 0:
        return "IMPOSSIBLE", "%-28s aucune stratégie mesurée, INCONNU=%d %s" % (r["cas"], inc, r["inconnus"])
    b05 = J.bornes_de_wilson(r["x05"], n)
    b005 = J.bornes_de_wilson(r["x005"], n)
    rouge = b05[0] > PLAFOND_05 or b005[0] > PLAFOND_005
    texte = ("%-28s rejet@0,05=%.3f [%.3f ; %.3f] · rejet@0,005=%.4f [%.4f ; %.4f] · n=%d · INCONNU=%d%s · "
             "INCONNU@0,005=%d · brut x05=%d x005=%d" % (
                 r["cas"], r["x05"] / n, max(0.0, b05[0]), b05[1], r["x005"] / n, max(0.0, b005[0]), b005[1], n, inc,
                 (" " + str(r["inconnus"])) if inc else "", r["inc005"], r["x05"], r["x005"]))
    return ("ROUGE" if rouge else "VERT"), texte


def _garde_des_30(monde, vus):
    """Vérifie qu'aucune séance des 30 % n'est entrée dans un calcul ; rend "" ou la raison.

    ① RÔLE — La garde exigée : aucune séance des 30 % ne doit servir.
    ② CONTEXTE D'APPEL — `principal`, à la fin.
    ③ ENTRÉE — `monde` · `vus` : les dates de signal et de sortie lues par les achats (version et tirages).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : "" si tout est avant la frontière ; sinon la raison, en clair.
      [rend: 1]
    ⑥ TRAITEMENT — comparer à la frontière : chaque date des cours, chaque date du découpage, chaque date de l'indice
      lu, chaque date de `vus` ; exiger aussi que `vus` ne soit pas vide (une garde qui n'a rien vu ne prouve rien).
    ⑦ UNITÉ — Dates AAAA-MM-JJ.
    ⑧ POURQUOI — Consigne des experts du 16-12-2026 ; R-734.
    ⑨ CE QUI CLOCHE — Elle ne voit que ce qui passe par `entree` et les opérations : `etalon_hasard` ne lit des cours
      que les dates (`cours` ne contient déjà rien des 30 %).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    fr = monde["frontiere"]
    if not vus:
        return "aucune date vue : la garde n'a rien contrôlé"
    trop = [d for d in vus if not d < fr]
    trop += [s["date"] for serie in monde["cours"].values() for s in serie if not s["date"] < fr]
    trop += [d for d in getattr(monde["decoupage"], "types", {}) if not d < fr]
    trop += [d for d in monde["dates_indice"] if not d < fr]
    return "" if not trop else "%d date(s) ≥ %s lues, dont %s" % (len(trop), fr, sorted(set(trop))[:3])


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
