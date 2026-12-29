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

LA BARRE (décision de Jean-Luc du 16-12-2026 à 14h08, BACKLOG A-1482, ses mots : « 1 mais tu expliques aux bons
endroits en total autoportant cette décision documentée », réponse à « Je retiens le 1 : critère de Bradley et marges
recalculées par blocs ? ») : le critère « libéral » de Bradley (Bradley, J. V., « Robustness? », British Journal of
Mathematical and Statistical Psychology, 1978, 31, 144-152), la norme la plus employée dans les études de Monte-Carlo
sur l'erreur de type I : un contrôle annoncé au seuil α est acceptable si sa part réelle de rejets à tort est entre
0,5 α et 1,5 α (bornes comprises) — [0,025 ; 0,075] au seuil 0,05, [0,0025 ; 0,0075] au seuil 0,005. Elle s'applique
à la VALEUR MESURÉE de chaque cas. Un cas hors de la bande est SIGNALÉ (« HORS BANDE ↑ » : le contrôle se trompe trop ;
« HORS BANDE ↓ » : il est trop prudent) ; le programme ne conclut pas — la conclusion revient aux experts, puis à
Jean-Luc. Elle remplace la barre fixée par le Chat le matin (borne BASSE de Wilson au-delà de 0,08 ou 0,008), écrite
nulle part et qui ne rougissait qu'à 9,7 % de rejets (RELU Cowork c10cd2d2, défauts PL-2 et PL-5).
LES MARGES (même décision ; défaut PL-3) : les stratégies d'un cas partagent le même chemin du marché, leurs rejets ne
sont pas indépendants (Cowork a mesuré un effet de plan ≈ 4,25 sur concentre_200_grappe_meme_5). Les marges sont donc
recalculées par BLOCS DE TEMPS : chaque stratégie est rangée dans le vingtième du calendrier où tombe le milieu de ses
achats, et l'on tire au hasard, avec remise, des vingtièmes entiers (bootstrap par blocs). Sont affichés, par cas et
par seuil : la marge à 95 %, l'effet de plan (variance par blocs ÷ variance si indépendantes) et l'échantillon efficace
(n ÷ effet de plan), à côté de la fourchette de Wilson « si indépendantes » et des comptes bruts. Quand une stratégie
achète sur une durée plus longue qu'un vingtième, les blocs ne la séparent de rien : la marge est écrite « non
mesurable », jamais remplacée par une fausse. Les marges informent ; elles ne changent pas l'état du cas.
Le comptage « rejetée » passe par `MODULE_CONTROLE_2_DU_HASARD.juger_la_barre` (PASSE si p < seuil, INCONNU si
1 ÷ tirages n'est pas sous le seuil).

① RÔLE — Mesurer la taille réelle du contrôle 2 sur les vraies séances des 70 % et la confronter au critère de Bradley.
② CONTEXTE D'APPEL — À la main : `python3 -B tests/PLACEBO_DU_CONTROLE_2_SUR_COURS_REELS_Mer_16-12-2026.py <racine>`
  (petit lancement, moins de 2 minutes, plus le sabotage) ; sur GitHub, la famille d'épreuves longues `Placebo` de
  tests/LANCEMENT_DES_EPREUVES.json : `<racine> --longue --tranche <k> <n>`.
③ ENTRÉE — `<racine>` · `--longue` (1 000 stratégies par cas réparties sur les tranches) · `--tranche k n` (n doit être
  un multiple du nombre de cas, 10 : tranche k = cas k mod 10, part k ÷ 10 des 1 000 stratégies) · `--sans-sabotage` ·
  `--saboter` (accepté sans effet, comme l'épreuve du motif décalé : la certification de nuit peut le passer ; les
  sabotages sont joués par défaut).
④ CONDITIONS D'ENTRÉE — Python 3.9+, numpy ; le témoin des vingt ans, l'indice, le barème et les réglages des types
  présents à la racine.
⑤ SORTIE — Code 0 : VERT (chaque cas dans la bande de Bradley aux deux seuils) · 1 : HORS BANDE (un cas au moins est
  signalé) ou ROUGE (une épreuve de la barre, ou un sabotage, ne mord pas) · 2 : impossible (R-734 : données
  illisibles, garde des 30 % violée, cas sans aucune stratégie mesurée, ligne de commande fausse). Sur la sortie
  standard : une ligne par cas (parts, bande de Bradley et position, fourchette de Wilson « si indépendantes », marges
  par blocs, effet de plan, échantillon efficace, n, INCONNU, comptes bruts x05/x005 et comptes par bloc pour
  l'assemblage des tranches), puis « VERDICT : … ».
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
  ⑤ Graines fixes : rejouable à l'identique. ⑥ Au seuil 0,005, 1 000 stratégies n'attendent que 5 rejets : la bande
  [2,5 ; 7,5] rejets est étroite devant le bruit d'un si petit compte ; un HORS BANDE à ce seuil se lit avec sa marge.
  ⑦ Le bootstrap par blocs range une stratégie au bloc du MILIEU de ses achats ; une fenêtre de 210 séances peut
  chevaucher deux vingtièmes (≈ 240 séances) : deux blocs voisins restent un peu dépendants, l'effet de plan est
  plutôt sous-estimé. Avec 20 blocs, la marge elle-même est imprécise. ⑧ Avec --tranche n > 10, les marges d'une
  tranche ne portent que sur sa part ; l'assemblage additionne les comptes par bloc affichés (aucun assembleur écrit).
⑩ EFFET — Aucun fichier écrit ; lit le témoin des vingt ans, l'indice, le barème, les réglages.
⑪ TERMINAISON — Bornée par cas × stratégies × tirages × achats ; aucun réseau.
"""

import csv
import os
import sys
import time

SEUIL_05, SEUIL_005 = 0.05, 0.005
# LA BARRE — critère « libéral » de Bradley (1978, « Robustness? », Br. J. Math. Stat. Psychol. 31, 144-152) : un contrôle
# annoncé au seuil α est acceptable si sa part réelle de rejets à tort est entre BRADLEY_BAS × α et BRADLEY_HAUT × α,
# bornes comprises. Décision de Jean-Luc du 16-12-2026 à 14h08 (A-1482), écrite AVANT le recalcul des marges. Écrite
# ICI SEULEMENT : `_position_bradley` est la seule à la lire (R-708).
BRADLEY_BAS, BRADLEY_HAUT = 0.5, 1.5
# LES MARGES PAR BLOCS DE TEMPS (même décision ; défaut PL-3 du RELU Cowork c10cd2d2) : le calendrier des 70 % est coupé
# en BLOCS_DU_CALENDRIER parts égales (des vingtièmes, comme la mesure de Cowork), tirées avec remise
# TIRAGES_DU_BOOTSTRAP fois ; en dessous de BLOCS_MINIMUM blocs occupés, la marge n'est pas mesurable.
BLOCS_DU_CALENDRIER = 20
TIRAGES_DU_BOOTSTRAP = 10000
BLOCS_MINIMUM = 10
Z_95 = 1.96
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
      ④ `_epreuve_de_la_barre` (doit tenir) puis ses trois sabotages (borne haute retirée, borne basse retirée, marges
      supposées indépendantes : chacun doit la faire tomber) · ⑤ pour chaque cas de la tranche : `_taux_sur_cours_reels`,
      puis `_juger_un_cas` · ⑥ le sabotage « tirage par journée » (`MODULE_JUGEMENT.grappes_du_motif` remplacé le temps
      du calcul) doit mettre le cas HORS BANDE ↑ · ⑦ `_garde_des_30`, puis son sabotage par le lecteur (`_lire_les_70`
      relu avec « <= » : la garde doit parler) · ⑧ ROUGE si une épreuve ou un sabotage ne mord pas, sinon HORS BANDE si
      un cas est signalé, sinon VERT.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir l'en-tête.
    ⑨ CE QUI CLOCHE — Le sabotage « tirage par journée » n'est joué que dans les tranches des cas sabotés, part 0 (sinon
      il coûterait autant que la mesure dans chaque tranche). Le code 1 confond HORS BANDE (signalement voulu) et ROUGE
      (épreuve cassée) : la ligne VERDICT les distingue.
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
    rouges, hors_bande, impossibles, vus = [], [], [], set()
    for nom, faute in _epreuve_de_la_barre(J):
        print(("VERT      " if not faute else "ROUGE     ") + "ÉPREUVE DE LA BARRE %s : %s" % (nom, faute or "tient"),
              flush=True)
        if faute:
            rouges.append("épreuve de la barre " + nom)
    for nom, kw in (("borne haute de Bradley retirée", {"haut": float("inf")}),
                    ("borne basse de Bradley retirée", {"bas": 0.0}),
                    ("marges supposées indépendantes", {"independantes": True})):
        mord = any(faute for _n, faute in _epreuve_de_la_barre(J, **kw))
        print(("VERT      " if mord else "ROUGE     ") + "SABOTAGE DE LA BARRE (%s) %s" % (
            nom, "MORD" if mord else "NE MORD PAS"), flush=True)
        if not mord:
            rouges.append("sabotage de la barre " + nom)
    for cas in cas_joues:
        r = _taux_sur_cours_reels(J, C2, BT, monde, cas, bornes, n_tirages, vus)
        etat, texte = _juger_un_cas(J, r)
        print(("%-10s" % etat) + texte, flush=True)
        (hors_bande if etat.startswith("HORS") else impossibles if etat == "IMPOSSIBLE" else []).append(cas)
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
            mord = "↑" in etat
            print(("VERT      " if mord else "ROUGE     ") + "SABOTAGE (tirage par journée) %s : %s" % (
                "MORD" if mord else "NE MORD PAS", texte), flush=True)
            if not mord:
                rouges.append("sabotage " + cas)
    garde = _garde_des_30(monde, vus)
    print(("VERT      " if not garde else "IMPOSSIBLE") + " GARDE DES 30 %% : %s" % (
        "aucune date ≥ %s dans les cours, le découpage, l'indice et %d dates distinctes de signal ou de sortie lues" % (
            monde["frontiere"], len(vus))
        if not garde else garde), flush=True)
    # SABOTAGE DE LA GARDE PAR LE LECTEUR (toujours joué, quelques secondes ; défaut PL-6 du RELU Cowork c10cd2d2) : le
    # lecteur des 70 % relu avec « <= » au lieu de « < » laisse entrer la séance de la frontière ; la garde, appliquée au
    # monde ainsi lu, doit parler. Sinon elle est une décoration (R-731) et la mesure est IMPOSSIBLE. L'ancien sabotage
    # (la date glissée dans `vus`) prouvait la comparaison, pas que la garde voit une fuite du lecteur.
    try:
        monde_fuyant = _lire_les_70(racine, avant=lambda d, fr: d <= fr)
        garde_sabotee = _garde_des_30(monde_fuyant, vus)
    except Exception as e:                                          # R-734 : un sabotage qui n'a pas tourné ne mord pas
        garde_sabotee = ""
        print("IMPOSSIBLE SABOTAGE DU LECTEUR non joué : %r" % (e,), flush=True)
    print(("VERT      " if garde_sabotee else "IMPOSSIBLE") + " SABOTAGE DE LA GARDE (lecteur « < » devenu « <= ») "
          "%s : %s" % ("MORD" if garde_sabotee else "NE MORD PAS", garde_sabotee or "garde muette"), flush=True)
    if not garde_sabotee:
        garde = garde or "la garde des 30 % ne voit pas la fuite du lecteur « <= »"
    print("durée : %.0f s" % (time.time() - t0))
    if garde or impossibles:
        print("VERDICT : IMPOSSIBLE (%s)" % (garde or ", ".join(impossibles)))
        return 2
    if rouges:
        print("VERDICT : ROUGE (%d : %s)%s" % (len(rouges), ", ".join(rouges),
                                             (" ; HORS BANDE : " + ", ".join(hors_bande)) if hors_bande else ""))
        return 1
    if hors_bande:
        print("VERDICT : HORS BANDE DE BRADLEY (%d cas signalé(s) : %s) — conclusion aux experts, puis à Jean-Luc "
              "(A-1482)" % (len(hors_bande), ", ".join(hors_bande)))
        return 1
    print("VERDICT : VERT (chaque cas dans la bande de Bradley aux deux seuils)")
    return 0


def _lire_les_70(racine, avant=lambda d, fr: d < fr):
    """Lit les cours RÉELS et le découpage du jour même, strictement AVANT la frontière décidée.

    ① RÔLE — Donner au placebo le monde réel des 70 %, sans rien des 30 %.
    ② CONTEXTE D'APPEL — `principal`, une fois.
    ③ ENTRÉE — `racine` · `avant` : la comparaison « date gardée » (par défaut « < frontière » ; le sabotage du lecteur
      passe « <= » pour prouver que la garde voit une fuite).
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
            if not avant(row["date"], frontiere):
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
      inconnus {raison → compte}, par_strategie [(bloc ou None, rejetée à 0,05, rejetée à 0,005)] — une entrée par
      stratégie mesurée, pour les marges par blocs}.
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque stratégie : ① 20 valeurs pleines tirées · ② achats par `BT.motif_en_grappes` (talent 0)
      sur les séances typées du calendrier — fenêtre de 200 séances de signaux tirée au hasard pour les cas concentrés ·
      ③ chaque achat joué par `entree` (signal d, achat à l'ouverture de d + 1, vente à la clôture 10 séances plus
      tard, `MODULE_POSITIONS.pnl_net`) · ④ `etalon_hasard` mode « meme_type » avec le découpage réel, puis
      `mesurer_le_hasard` · ⑤ `juger_la_barre` aux deux seuils · ⑥ `_bloc_d_une_strategie` range la stratégie.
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
    inconnus, par_strategie = {}, []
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
        r05 = C2.juger_la_barre(m["valeur"], m["tirages"], SEUIL_05)[0] == "PASSE"
        e005 = C2.juger_la_barre(m["valeur"], m["tirages"], SEUIL_005)[0]
        x05 += r05
        x005 += e005 == "PASSE"
        inc005 += e005 == "INCONNU"
        par_strategie.append((_bloc_d_une_strategie([d for d, _s in achats], H, T), r05, e005 == "PASSE"))
    return {"cas": cas, "n": n, "x05": x05, "x005": x005, "inc005": inc005, "inconnus": inconnus,
            "par_strategie": par_strategie}


def _juger_un_cas(J, r):
    """Rend l'état d'un cas (VERT, HORS BANDE ↑/↓, IMPOSSIBLE) et sa ligne affichée : barre de Bradley et marges par blocs.

    ① RÔLE — Appliquer à un cas la barre décidée par Jean-Luc le 16-12-2026 à 14h08 (A-1482) et afficher ses marges.
    ② CONTEXTE D'APPEL — `principal`, une fois par cas et par sabotage « tirage par journée ».
    ③ ENTRÉE — `J` : MODULE_JUGEMENT (pour `bornes_de_wilson`) · `r` : le rendu de `_taux_sur_cours_reels`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : l'état et le texte.
      [rend: 2]
    ⑥ TRAITEMENT — n = 0 → IMPOSSIBLE (R-734) ; sinon, à chaque seuil : la part x ÷ n, sa position par
      `_position_bradley`, la fourchette de Wilson « si indépendantes », les marges par `_marges_par_blocs` ; état
      HORS BANDE ↑ si une part est au-dessus de sa bande, sinon HORS BANDE ↓ si une est au-dessous, sinon VERT.
    ⑦ UNITÉ — Fractions ; effet de plan sans unité ; échantillon efficace en stratégies.
    ⑧ POURQUOI — A-1482 (critère de Bradley sur la valeur mesurée ; marges par blocs affichées à côté, défaut PL-3) ;
      une seule formule de Wilson au dépôt (R-708).
    ⑨ CE QUI CLOCHE — Les marges n'entrent pas dans l'état (décision : la barre porte sur la valeur mesurée) ; au seuil
      0,005, 5 rejets attendus seulement : la position y est très sensible au bruit.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    n = r["n"]
    inc = sum(r["inconnus"].values())
    if n == 0:
        return "IMPOSSIBLE", "%-28s aucune stratégie mesurée, INCONNU=%d %s" % (r["cas"], inc, r["inconnus"])
    morceaux, positions = [], []
    for seuil, cle, col in ((SEUIL_05, "x05", 1), (SEUIL_005, "x005", 2)):
        x = r[cle]
        pos = _position_bradley(x / n, seuil)
        positions.append(pos)
        w = J.bornes_de_wilson(x, n)
        mb = _marges_par_blocs([(b, rr[col - 1]) for b, *rr in r["par_strategie"]])
        if mb is None:
            marge = "marge par blocs NON MESURABLE (%s)" % (
                "stratégies plus longues qu'un bloc" if any(b is None for b, *_r in r["par_strategie"])
                else "moins de %d blocs occupés" % BLOCS_MINIMUM)
        elif mb["effet_de_plan"] is None:
            marge = "marge par blocs [%.4f ; %.4f], effet de plan — (aucun rejet), blocs=%d" % (
                mb["bas"], mb["haut"], mb["blocs"])
        else:
            marge = "marge par blocs [%.4f ; %.4f], effet de plan %.2f, n efficace %.0f, blocs=%d" % (
                mb["bas"], mb["haut"], mb["effet_de_plan"], n / mb["effet_de_plan"], mb["blocs"])
        morceaux.append("rejet@%s=%.4f bande [%.4f ; %.4f] %s · Wilson si indépendantes [%.4f ; %.4f] · %s" % (
            ("%g" % seuil).replace(".", ","), x / n, BRADLEY_BAS * seuil, BRADLEY_HAUT * seuil, pos,
            max(0.0, w[0]), w[1], marge))
    comptes = {}
    for b, r05, r005 in r["par_strategie"]:
        c = comptes.setdefault(b, [0, 0, 0])
        c[0] += 1
        c[1] += r05
        c[2] += r005
    blocs = ";".join("%s:%d/%d/%d" % (((k if k is not None else "-"),) + tuple(comptes[k]))
                     for k in sorted(comptes, key=lambda k: -1 if k is None else k))
    texte = "%-28s %s · n=%d · INCONNU=%d%s · INCONNU@0,005=%d · brut x05=%d x005=%d · blocs n/x05/x005 %s" % (
        r["cas"], " | ".join(morceaux), n, inc, (" " + str(r["inconnus"])) if inc else "", r["inc005"], r["x05"],
        r["x005"], blocs)
    if "AU-DESSUS" in positions:
        return "HORS BANDE ↑", texte
    if "AU-DESSOUS" in positions:
        return "HORS BANDE ↓", texte
    return "VERT", texte


def _position_bradley(part, alpha, bas=None, haut=None):
    """Place une part de rejets à tort par rapport à la bande de Bradley [bas × α ; haut × α], bornes comprises.

    ① RÔLE — La barre du placebo, à UN seul endroit (R-708) : décision de Jean-Luc du 16-12-2026 à 14h08 (A-1482).
    ② CONTEXTE D'APPEL — `_juger_un_cas` ; `_epreuve_de_la_barre` (et ses sabotages, qui passent `bas` ou `haut`).
    ③ ENTRÉE — `part` : fraction rejetée à tort · `alpha` : le seuil annoncé · `bas`, `haut` : facteurs (None = ceux de
      BRADLEY_BAS et BRADLEY_HAUT ; seuls les sabotages en passent d'autres).
    ④ CONDITIONS D'ENTRÉE — part ≥ 0, alpha > 0.
    ⑤ SORTIE — UNE valeur : "DANS", "AU-DESSUS" ou "AU-DESSOUS".
      [rend: 1]
    ⑥ TRAITEMENT — comparer à bas × α et haut × α avec une marge de 1e-12 (0,075 = 75 ÷ 1 000 doit être DANS, alors
      que 1,5 × 0,05 vaut 0,07500000000000001 en virgule flottante).
    ⑦ UNITÉ — Fractions.
    ⑧ POURQUOI — Critère libéral de Bradley (1978), A-1482.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    bas = BRADLEY_BAS if bas is None else bas
    haut = BRADLEY_HAUT if haut is None else haut
    if part > haut * alpha + 1e-12:
        return "AU-DESSUS"
    if part < bas * alpha - 1e-12:
        return "AU-DESSOUS"
    return "DANS"


def _bloc_d_une_strategie(signaux, horizon, T):
    """Range une stratégie dans le bloc de temps où tombe le milieu de ses achats ; None si elle déborde d'un bloc.

    ① RÔLE — Donner aux marges par blocs (A-1482, défaut PL-3) le bloc de chaque stratégie.
    ② CONTEXTE D'APPEL — `_taux_sur_cours_reels`, une fois par stratégie mesurée ; `_epreuve_de_la_barre`.
    ③ ENTRÉE — `signaux` : rangs de séance des signaux · `horizon` : séances de détention · `T` : longueur du calendrier.
    ④ CONDITIONS D'ENTRÉE — `signaux` non vide.
    ⑤ SORTIE — UNE valeur : l'indice du bloc (0 à BLOCS_DU_CALENDRIER − 1), ou None si la durée du premier signal à la
      dernière sortie dépasse la longueur d'un bloc.
      [rend: 1]
    ⑥ TRAITEMENT — début = premier signal, fin = dernier signal + 1 + horizon ; None si fin − début > T ÷ blocs ;
      sinon bloc du milieu.
    ⑦ UNITÉ — Rangs de séance.
    ⑧ POURQUOI — Une stratégie plus longue qu'un bloc vit dans plusieurs blocs : la ranger dans un seul ferait croire
      à une indépendance qu'on n'a pas (propriété, pas liste de cas ; mesuré le 16-12-2026 sur les 10 tranches
      longues : les deux cas concentrés et chaine_3 tiennent dans un bloc, les 7 autres non).
    ⑨ CE QUI CLOCHE — Une fenêtre peut chevaucher deux blocs voisins (voir ⑦ de l'en-tête).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    debut, fin = min(signaux), max(signaux) + 1 + horizon
    if fin - debut > T / BLOCS_DU_CALENDRIER:
        return None
    return min(BLOCS_DU_CALENDRIER - 1, int((debut + fin) / 2 * BLOCS_DU_CALENDRIER // T))


def _marges_par_blocs(rejets, independantes=False, graine=20261216):
    """Marge à 95 % d'une part de rejets par bootstrap par blocs de temps, avec l'effet de plan ; None si non mesurable.

    ① RÔLE — Les marges honnêtes décidées le 16-12-2026 à 14h08 (A-1482) : les stratégies d'un même bloc de temps
      vivent les mêmes épisodes du marché, on les tire ensemble.
    ② CONTEXTE D'APPEL — `_juger_un_cas`, une fois par seuil ; `_epreuve_de_la_barre` (et son sabotage).
    ③ ENTRÉE — `rejets` : liste de (bloc ou None, rejetée : booléen), une par stratégie · `independantes` : SABOTAGE
      seulement — chaque stratégie devient son propre bloc (ce que supposait Wilson) · `graine`.
    ④ CONDITIONS D'ENTRÉE — numpy.
    ⑤ SORTIE — UNE valeur : None si une stratégie n'a pas de bloc ou si moins de BLOCS_MINIMUM blocs sont occupés ;
      sinon {bas, haut (centiles 2,5 et 97,5), effet_de_plan (None si aucun rejet ou tous rejetés), blocs}.
      [rend: 1]
    ⑥ TRAITEMENT — comptes (n, x) par bloc occupé ; TIRAGES_DU_BOOTSTRAP tirages avec remise de autant de blocs ; part
      = Σx ÷ Σn de chaque tirage ; effet de plan = variance des parts tirées ÷ (p(1 − p) ÷ n).
    ⑦ UNITÉ — Fractions.
    ⑧ POURQUOI — Défaut PL-3 du RELU Cowork c10cd2d2 : fourchettes de Wilson trop étroites (effet de plan 4,25 mesuré).
    ⑨ CE QUI CLOCHE — Avec 20 blocs, la marge est elle-même imprécise ; blocs voisins un peu dépendants.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Bornée par TIRAGES_DU_BOOTSTRAP × blocs.
      [sort: non]
    """
    import numpy as np
    if not rejets or any(b is None for b, _x in rejets):
        return None
    par = {}
    for i, (b, x) in enumerate(rejets):
        c = par.setdefault(i if independantes else b, [0, 0])
        c[0] += 1
        c[1] += bool(x)
    if len(par) < BLOCS_MINIMUM:
        return None
    nb = np.array([c[0] for c in par.values()], dtype=float)
    xb = np.array([c[1] for c in par.values()], dtype=float)
    rng = np.random.default_rng(graine)
    idx = rng.integers(0, len(par), size=(TIRAGES_DU_BOOTSTRAP, len(par)))
    parts = xb[idx].sum(axis=1) / nb[idx].sum(axis=1)
    n, p = nb.sum(), xb.sum() / nb.sum()
    effet = None if p in (0.0, 1.0) else float(parts.var() / (p * (1 - p) / n))
    return {"bas": float(np.percentile(parts, 2.5)), "haut": float(np.percentile(parts, 97.5)),
            "effet_de_plan": effet, "blocs": len(par)}


def _epreuve_de_la_barre(J, bas=None, haut=None, independantes=False):
    """Épreuve à la main de la barre et des marges : rend [(nom, faute)] ; une faute non vide = l'épreuve tombe.

    ① RÔLE — Prouver que la barre de Bradley et les marges par blocs font ce que dit A-1482, à chaque lancement.
    ② CONTEXTE D'APPEL — `principal`, une fois normalement, puis une fois par sabotage (qui doit la faire tomber).
    ③ ENTRÉE — `J` (non utilisé, gardé pour une signature commune) · `bas`, `haut` : passés à `_position_bradley`
      (sabotages « borne retirée ») · `independantes` : passé à `_marges_par_blocs` (sabotage « Wilson »).
    ④ CONDITIONS D'ENTRÉE — numpy.
    ⑤ SORTIE — UNE valeur : la liste des (nom du cas, faute ou "").
      [rend: 1]
    ⑥ TRAITEMENT — B1 : 0,065 au seuil 0,05 est DANS (le vrai concentre_200_grappe_meme_5) ; B2 : 0,009 au seuil 0,005
      est AU-DESSUS (le vrai concentre_200_meme_jour_1) ; B3 : 0,080 au seuil 0,05 est AU-DESSUS ; B4 : 0,001 au seuil
      0,005 est AU-DESSOUS (les vrais grappe_meme_5 et grappe_meme_10) ; B5 : 0,025 et 0,075 au seuil 0,05 sont DANS
      (bornes comprises) ; M1 : 1 000 stratégies en 20 blocs, rejets indépendants (5 %) → effet de plan < 2 ; M2 : mêmes
      50 rejets tous dans 2 blocs → effet de plan > 3 ; M3 : une stratégie sans bloc → None ; G1 : `_bloc_d_une_strategie`
      rend None pour une stratégie de 4 804 séances et un bloc pour 210 séances ; J1 à J3 (PB-25 du RELU Cowork
      200d78877, 17-12-2026, délégation de Jean-Luc : option 2) : `_juger_un_cas` sur les VRAIS comptes des passages
      GitHub 49846880691 et 49926676604 (n=1000) — J1 T8 concentre_200_meme_jour_1, 57 et 9 rejets → « HORS BANDE ↑ »
      (hors bande au seuil 0,005 SEULEMENT, dans la bande à 0,05) ; J2 T2 meme_jour_10, 55 et 2 → « HORS BANDE ↓ »
      (idem) ; J3 un cas dans la bande aux deux seuils, 50 et 5 → « VERT ». Le sabotage de Cowork qui ne garde que la
      position au seuil 0,05 (`positions.append(pos if len(positions)==0 else 'DANS')`) rend J1 et J2 VERT : ils tombent.
    ⑦ UNITÉ — Fractions.
    ⑧ POURQUOI — R-731 : une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration ; les trois
      sabotages de `principal` retirent chacun une pièce.
    ⑨ CE QUI CLOCHE — M1 et M2 sont des jeux fabriqués ; seuls B1, B2, B4, J1, J2 viennent de vraies lignes (T9, T8, T5,
      T8, T2) ; J3 est fabriqué. Les blocs de J1 à J3 sont tous None (marges NON MESURABLE), comme dans les vraies
      lignes à 999 sur 1000 ; les trois sabotages de `principal` ne touchent pas `_juger_un_cas` : seul le sabotage de
      Cowork, joué hors du programme, prouve que J1 et J2 mordent.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    pos = lambda p, a: _position_bradley(p, a, bas=bas, haut=haut)  # noqa: E731
    out = []
    for nom, p, a, attendu in (("B1", 0.065, SEUIL_05, "DANS"), ("B2", 0.009, SEUIL_005, "AU-DESSUS"),
                               ("B3", 0.080, SEUIL_05, "AU-DESSUS"), ("B4", 0.001, SEUIL_005, "AU-DESSOUS"),
                               ("B5a", 25 / 1000, SEUIL_05, "DANS"), ("B5b", 75 / 1000, SEUIL_05, "DANS")):
        rendu = pos(p, a)
        out.append((nom, "" if rendu == attendu else "%.4f au seuil %g : %s, attendu %s" % (p, a, rendu, attendu)))
    m1 = [(i % 20, i % 20 == (i // 20) % 20 and i < 1000) for i in range(1000)]
    m2 = [(i % 20, i % 20 in (3, 4) and i < 500) for i in range(1000)]
    for nom, jeu, test, texte in (("M1", m1, lambda e: e < 2, "< 2"), ("M2", m2, lambda e: e > 3, "> 3")):
        m = _marges_par_blocs(jeu, independantes=independantes)
        e = m and m["effet_de_plan"]
        out.append((nom, "" if e is not None and test(e) else "effet de plan %s, attendu %s" % (e, texte)))
    m3 = _marges_par_blocs([(None, True)] + m1[1:], independantes=independantes)
    out.append(("M3", "" if m3 is None else "marge rendue pour une stratégie sans bloc"))
    g = (_bloc_d_une_strategie([0, 4790], 10, 4804), _bloc_d_une_strategie([1000, 1199], 10, 4804))
    out.append(("G1", "" if g[0] is None and g[1] == 4 else "blocs %s, attendu (None, 4)" % (g,)))
    for nom, cas, x05, x005, attendu in (("J1", "concentre_200_meme_jour_1", 57, 9, "HORS BANDE ↑"),
                                         ("J2", "meme_jour_10", 55, 2, "HORS BANDE ↓"),
                                         ("J3", "cas_dans_la_bande", 50, 5, "VERT")):
        r = {"cas": cas, "n": 1000, "x05": x05, "x005": x005, "inc005": 0, "inconnus": {},
             "par_strategie": [(None, i < x05, i < x005) for i in range(1000)]}
        etat = _juger_un_cas(J, r)[0]
        out.append((nom, "" if etat == attendu else "%s %d/%d sur 1000 : %s, attendu %s" % (cas, x05, x005, etat,
                                                                                            attendu)))
    return out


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
# 29-12-2026 : ligne ajoutée pour changer l'empreinte. La copie aux archives d'une version en attente (A-1668), identique, faisait refuser
# toute publication par l'étage A (même remède que A-848, 32aa88d0f). Aucun code ne change.
