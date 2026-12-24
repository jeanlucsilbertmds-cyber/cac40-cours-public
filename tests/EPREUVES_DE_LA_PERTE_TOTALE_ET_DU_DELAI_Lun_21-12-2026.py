#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DE LA PERTE TOTALE ET DU DÉLAI DE JOUER (A-1609) — Lun 21-12-2026.
Simulation uniquement : une opération simulée tirée d'une vraie ligne du témoin des vingt ans et des opérations
fictives ; aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — Décision de Jean-Luc du 21-12-2026 à 17h30 : « Fais ce que recommande l'expert », c'est-à-dire deux
corrections nées du lancement de C-53 (fiche IND-003-RETEST, Stochastique, 3 150 versions, 63 tranches de 50) :
① UNE PERTE TOTALE, FRAIS COMPRIS, EST ACCEPTÉE par la courbe du compte. La tranche MoulGenT53 (passage public
  50791340310) a rendu 1 : « opération n°8109 : gain net -100130.60621468927 (il faut un nombre fini > −mise) ». La perte
  est réelle : Dexia (SORTIE41) est tombée à 0,02 € en 2013 dans le témoin ; perdre la mise et payer les frais donne un
  net sous −mise. La borne admise devient −mise moins les frais au plus des deux ordres, lus au barème.
② LE DÉLAI DE JOUER SUIT LA RÈGLE DE JEAN-LUC (A-1478, 16-12-2026 à 13h45) : 2,5 × la plus longue tranche tenue.
  Décision de Jean-Luc du 21-12-2026 à 20h14, « 1 avec explication autoportante partout ou necessaire », en réponse à
  la question de 19h53 « Quelle limite par morceau ? 1. 15 000 s (environ 4 h 10), votre règle appliquée telle quelle
  · 2. 16 300 s (environ 4 h 30), le maximum sûr d'après le temps que GitHub laisse à chaque morceau » : la plus
  longue tranche tenue de C-53 est MoulGenT58, 5 966 s (relevé versé echanges/RELEVE_DES_TRANCHES_DE_C53_2026-12-21_
  19h13.md, les 63 tranches) ; 2,5 × 5 966 = 14 915 s, arrondi à 15 000 s. Le coût de référence d'une version suit la
  même mesure (5 966 ÷ 50 ≈ 119,32 s), sinon le lanceur planifierait des tranches trop grosses, qui dépasseraient le
  délai et seraient coupées. Le sabotage S11 remet l'ancienne valeur de 14 400 s (2,5 × 5 753 s, MoulGenT49, relevé de
  18h54) et doit faire rougir D1a : c'est ce qui prouve que la décision est tenue.

USAGE : python3 -B tests/EPREUVES_DE_LA_PERTE_TOTALE_ET_DU_DELAI_Lun_21-12-2026.py <racine> [--saboter | <sabotage>]
CODE : 0 si Z0 est vert et si chaque sabotage joué fait rougir au moins un cas ; 1 sinon ; 2 si une cible de sabotage
est introuvable, si le nom est inconnu, ou si une donnée manque (R-734 : un contrôle qui n'a pas pu tourner rend un
code non nul).

① RÔLE — Prouver les deux corrections d'A-1609, et que chaque épreuve a des dents.
② CONTEXTE D'APPEL — À la main ; par la certification, qui lance chaque fichier de tests/ avec la racine, puis avec
  « --saboter ». Ce programme se relance lui-même en « --cas <copie> <racine> ».
③ ENTRÉE — La racine du dépôt ; « --saboter » ou un nom de sabotage, facultatif.
④ CONDITIONS D'ENTRÉE — Sous la racine : programmes/ ; donnees/BAREME_FRAIS.csv et donnees/VALEURS_TTF.csv ;
  le témoin TEMOIN_DU_DEXIA ci-dessous (lignes SORTIE41).
⑤ SORTIE — Le code de sortie dit en « CODE » ; une ligne par cas et par sabotage.
  [rend: 1]
⑥ TRAITEMENT — ① pour Z0 puis chaque sabotage : copier programmes/ et les deux tableaux de frais dans un dossier
  temporaire, appliquer le sabotage (un texte présent UNE fois) · ② relancer ce programme en « --cas » sur la copie ·
  ③ Z0 doit être vert ; un sabotage doit faire rougir au moins un cas.
⑦ UNITÉ — Euros pour les gains et les frais ; secondes pour les délais ; versions.
⑧ POURQUOI — R-731 (épreuves et sabotages), R-732 (un cas tiré d'une vraie ligne : P1, Dexia achetée à l'ouverture du
  03-01-2001 à 190,70 € et revendue à la clôture du 29-05-2013 à 0,02 €), R-734.
⑨ CE QUI CLOCHE — ① P1 ne rejoue pas l'opération n°8109 elle-même (version et dates non relevées) : il en rejoue une
  du même genre, sur les vraies lignes. ② D1 à D3 portent les mesures de C-53 écrites ici (relevé du 21-12-2026 dans
  les RESULTAT.json de quatre passages publics, versé au dépôt sous
  echanges/RELEVE_DES_TRANCHES_DE_C53_2026-12-21_19h13.md) : elles ne sont pas relues de ce fichier par l'épreuve. ③ P3a n'est
  PAS un contrôle indépendant : `majorant_a_part` recopie le MÊME algorithme que
  MODULE_POSITIONS.frais_au_plus_d_un_ordre (superviseur R-759 du 21-12-2026, réserve b) ; une erreur de raisonnement
  commune aux deux passerait. Le contrôle indépendant du majorant est P4 : deux frais RÉELS chiffrés par
  MODULE_POSITIONS.frais_ordre (achat taxé de Bureau Veritas, vente de Dexia), qui doivent rester sous lui.
  ④ D3 est TAUTOLOGIQUE sur la pointe : le coût de référence EST 5 966 ÷ 50, donc le plan au plafond (50 versions)
  dure 5 966 s contre un budget de 15 000 ÷ 2,5 = 6 000 s, 34 s de marge par construction (superviseur R-759 du
  21-12-2026) ; D3 ne mord que si l'on change le délai sans le coût (sabotage S08). ⑤ D1a, D2a et D3 portent 5 966 s,
  la plus longue tranche tenue au relevé de 19h13 (les 63 tranches, relevé versé). Jusqu'au tour 3 du 21-12-2026 ils
  portaient 5 753 s (MoulGenT49, relevé de 18h54) et étaient verts sur 14 400 s ; avec 5 966 s, 14 400 s les faisait
  rougir (mesuré au tour 3) — d'où la question de 19h53 et la décision de 20h14. L'échantillon reste TRONQUÉ : neuf
  tranches coupées à 6 001 s ont une durée réelle inconnue ; ces cas prouvent la règle sur ce qui est mesuré, pas sur
  ce qui ne l'est pas. ⑥ D1b porte 17 307 s, un MINIMUM OBSERVÉ et non une borne : le joueur laisse 19 200 s moins le
  démarrage de sa machine (de 54 à 107 s pour 62 tranches, 1 893 s pour MoulGenT39) ; avec 15 000 s, la tranche
  entière fait 300 + 300 + 15 000 + 320 = 15 920 s, et un démarrage de plus de 19 200 − 15 920 = 3 280 s couperait
  une tranche même sous ce seuil.
⑩ EFFET — Écrit et efface des dossiers temporaires ; n'écrit rien sous la racine.
⑪ TERMINAISON — Chaque relance « --cas » est bornée à 600 secondes ; un dépassement compte comme rouge.
  [sort: oui — code de sortie]
"""

import csv
import math
import os
import shutil
import subprocess
import sys
import tempfile

MC = "MODULE_COURBE_DU_COMPTE.py"
MP_ = "MODULE_POSITIONS.py"
EN = "ENCHAINER_LA_MOULINETTE.py"
TEMOIN_DU_DEXIA = os.path.join("temoins", "TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv")
TABLEAUX_DE_FRAIS = ("BAREME_FRAIS.csv", "VALEURS_TTF.csv")
# LES MESURES DE C-53 — aucun compte de tranches n'est écrit ici : ils vivent dans
# echanges/RELEVE_DES_TRANCHES_DE_C53_2026-12-21_19h13.md (RESULTAT.json des passages publics 50791159992,
# 50791274478, 50791340310 et 50791435214, pointe jouée 1e2ac391e ; au relevé de 19h13, les 63 tranches). Valeurs
# portées ici : la plus longue tranche tenue AU RELEVÉ DE 19h13 (MoulGenT58, code 0, 5 966 s, préparation comprise ;
# 5 753 s, MoulGenT49, jusqu'au tour 3 — voir ⑨ ⑤ du module) ; le nombre de versions d'une tranche
# (3 150 ÷ 63) ; la durée où les tranches coupées se sont arrêtées (6 001 s, code 2) ; le PLUS PETIT temps que le
# joueur des épreuves longues a laissé à une tranche de C-53 (« delai_secondes » de MoulGenT39, passage 50791340310 :
# 17 307 s, un minimum observé et non une borne — voir ⑨ ⑥). Jusqu'au tour 2 du 21-12-2026, cette valeur était
# 19 122 s (RepABT0, 16-12-2026), qui n'était pas le minimum (superviseur R-759 du 21-12-2026).
PLUS_LONGUE_TENUE_S, VERSIONS_PAR_TRANCHE_C53, COUPEES_A_S, LAISSE_A_UNE_TRANCHE_S = 5966, 50, 6001, 17307

SABOTAGES = {
    "S01_garde_remise_a_moins_la_mise": [(MC, "            if not net >= borne_basse:\n",
                                          "            if not net > -mise:\n")],
    "S02_borne_sans_frais_de_vente": [(MC, "                               - MP.frais_au_plus_d_un_ordre(mise, \"vente\"))",
                                       "                               - 0.0)")],
    "S03_lissee_sans_ligne_droite": [(MC, "            elif net <= -mise:\n                valeur = mise + net",
                                      "            elif False:\n                valeur = mise + net")],
    "S04_majorant_sans_taxe": [(MP_, "            taxe = max(taxe, (taux or 0.0) * montant)",
                                "            taxe = taxe")],
    "S05_majorant_sans_forfait_minimal": [(MP_, "        if bas is not None and bas > montant:\n            continue",
                                           "        if bas is None:\n            continue")],
    "S06_borne_jamais_appliquee": [(MC, "        if net <= -mise:\n            if borne_basse is None:",
                                    "        if False:\n            if borne_basse is None:")],
    "S07_delai_reste_a_6000": [(EN, "DELAI_DE_JOUER = 15000", "DELAI_DE_JOUER = 6000")],
    "S08_cout_reste_celui_d_IND001": [(EN, "COUT_DE_REFERENCE_D_UNE_VERSION = 5966 / 50",
                                       "COUT_DE_REFERENCE_D_UNE_VERSION = 2538 / 68")],
    "S09_delai_au_dela_du_job": [(EN, "DELAI_DE_JOUER = 15000", "DELAI_DE_JOUER = 18900")],
    # S10 — le seuil de D1b a des dents à 17 307 s : 300 + 300 + 16 400 + 320 = 17 320 s le dépasse de 13 s, alors
    # que l'ancien seuil de 19 122 s le laissait vert (superviseur R-759 n°2 du 21-12-2026, §3).
    "S10_delai_juste_au_dela_du_minimum": [(EN, "DELAI_DE_JOUER = 15000", "DELAI_DE_JOUER = 16400")],
    # S11 — la décision de Jean-Luc du 21-12-2026 à 20h14 (« 1 » : 15 000 s, sa règle d'A-1478 appliquée telle quelle)
    # est tenue : remettre la valeur d'avant, 14 400 s (2,5 × 5 753 s, MoulGenT49), doit faire rougir D1a, car
    # 14 400 < 2,5 × 5 966 = 14 915 s.
    "S11_delai_remis_a_14400": [(EN, "DELAI_DE_JOUER = 15000", "DELAI_DE_JOUER = 14400")],
}


def lancer(racine, sabotage):
    """Copie programmes/ et les tableaux de frais, applique un sabotage, relance ce fichier en « --cas ».

    ① RÔLE — Un passage d'épreuves sur une copie, intacte (Z0) ou sabotée.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` : la racine du dépôt ; `sabotage` : un nom de SABOTAGES ou None.
    ④ CONDITIONS D'ENTRÉE — programmes/ et les deux tableaux de frais existent sous la racine.
    ⑤ SORTIE — DEUX valeurs : le code de la relance (2 si une cible est introuvable) et sa sortie.
      [rend: 2]
    ⑥ TRAITEMENT — copier, remplacer (texte présent une fois exactement), relancer avec un délai de 600 s.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731 : le sabotage porte sur une COPIE, jamais sur le dépôt. MODULE_POSITIONS lit ses tableaux
      dans <dossier parent de programmes>/donnees : la copie les porte donc à cet endroit.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Un dossier temporaire, effacé.
    ⑪ TERMINAISON — Bornée à 600 s.
      [sort: non]
    """
    tmp = tempfile.mkdtemp(prefix="A1609_epreuve_")
    try:
        prog = os.path.join(tmp, "programmes")
        shutil.copytree(os.path.join(racine, "programmes"), prog,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        os.makedirs(os.path.join(tmp, "donnees"))
        for nom in TABLEAUX_DE_FRAIS:
            shutil.copy(os.path.join(racine, "donnees", nom), os.path.join(tmp, "donnees", nom))
        for fichier, avant, apres in (SABOTAGES[sabotage] if sabotage else []):
            p = os.path.join(prog, fichier)
            with open(p, encoding="utf-8") as fh:
                s = fh.read()
            if s.count(avant) != 1:
                return 2, "CIBLE INTROUVABLE (%d fois) dans %s : %r" % (s.count(avant), fichier, avant[:70])
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(s.replace(avant, apres))
        try:
            r = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--cas", prog, racine],
                               capture_output=True, text=True, timeout=600)
            return r.returncode, r.stdout + r.stderr
        except subprocess.TimeoutExpired:
            return 1, "DÉLAI DÉPASSÉ"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def lignes_du_dexia(racine):
    """Rend les séances de SORTIE41 du témoin des vingt ans : {date : (ouverture, clôture)}.

    ① RÔLE — Lire la VRAIE ligne de Dexia (R-732).
    ② CONTEXTE D'APPEL — `cas`, P1 et P2.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — Le témoin existe, avec les colonnes valeur, date, open, close.
    ⑤ SORTIE — UNE valeur : le dictionnaire, trié par date à l'usage.
      [rend: 1]
    ⑥ TRAITEMENT — Lire le fichier, garder les lignes dont la valeur est SORTIE41.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — Le cas de C-53 vient de cette valeur : Dexia, sortie de l'indice en 2010, tombée à quelques centimes.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit un fichier de 27 Mo.
    ⑪ TERMINAISON — Rend la main, ou lève OSError (fichier absent : le groupe rougit, R-734).
      [sort: non]
    """
    out = {}
    with open(os.path.join(racine, TEMOIN_DU_DEXIA), encoding="utf-8") as fh:
        for l in csv.DictReader(fh):
            if l["valeur"] == "SORTIE41":
                out[l["date"]] = (float(l["open"]), float(l["close"]))
    return out


def cas(prog, racine):
    """Joue les cas P1 à P5 et D1 à D3 sur les programmes du dossier `prog` et rend le nombre de rouges.

    ① RÔLE — Les épreuves elles-mêmes.
    ② CONTEXTE D'APPEL — `main`, en « --cas ».
    ③ ENTRÉE — `prog` : le dossier des programmes (copie) ; `racine` : le dépôt, pour le témoin.
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — UNE valeur : le nombre de cas rouges (un groupe qui lève compte comme un rouge).
      [rend: 1]
    ⑥ TRAITEMENT — Voir chaque cas.
    ⑦ UNITÉ — Voir l'en-tête.
    ⑧ POURQUOI — Une épreuve par propriété.
    ⑨ CE QUI CLOCHE — Voir l'en-tête.
    ⑩ EFFET — Affiche.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    sys.path.insert(0, prog)
    import MODULE_COURBE_DU_COMPTE as K
    import MODULE_POSITIONS as MP
    import ENCHAINER_LA_MOULINETTE as E
    rouges = []

    def ok(nom, vrai, detail=""):
        """Affiche un cas VERT ou ROUGE et compte les rouges. [rend: 0] [sort: non]"""
        print("  %s %s%s" % ("VERT " if vrai else "ROUGE", nom, ("  — " + str(detail)) if detail else ""))
        if not vrai:
            rouges.append(nom)

    def essai(nom, f):
        """Joue un groupe ; une exception est un rouge, nommé (R-734). [rend: 0] [sort: non]"""
        try:
            f()
        except Exception as e:  # noqa: BLE001 — toute chute d'un groupe est un rouge
            ok(nom + " (le groupe a levé)", False, "%s: %s" % (type(e).__name__, e))

    def leve(f, *a):
        """Rend True si f(*a) lève ValueError. [rend: 1] [sort: non]"""
        try:
            f(*a)
        except ValueError:
            return True
        return False

    mise = MP.CAPITAL
    jours = ["2030-01-%02d" % i for i in range(7, 20)]

    # MAJORANT RECALCULÉ ICI, À PART : le plus grand courtage et la plus grande taxe d'un ordre d'au plus `mise` euros,
    # toutes lignes du barème confondues. PAS UN CONTRÔLE INDÉPENDANT : c'est le MÊME algorithme que
    # MODULE_POSITIONS.frais_au_plus_d_un_ordre, recopié (superviseur R-759 du 21-12-2026, réserve b) ; il attrape une
    # ligne retirée du code (sabotages S04, S05), pas une erreur de raisonnement commune. Le contrôle indépendant est P4.
    def majorant_a_part(sens):
        """Le majorant recalculé sans le code testé. [rend: 1] [sort: non]"""
        with open(os.path.join(os.path.dirname(prog), "donnees", "BAREME_FRAIS.csv"), encoding="utf-8-sig") as fh:
            lignes = list(csv.DictReader(fh.read().splitlines()[1:]))
        c = t = 0.0
        for l in lignes:
            if l["nature"] == "frais_gestion_annuels" or l["sens"] not in ("achat_et_vente", "aller_retour", sens):
                continue
            bas = float(l["valeur_ordre_min_eur"]) if l["valeur_ordre_min_eur"] else None
            haut = float(l["valeur_ordre_max_eur"]) if l["valeur_ordre_max_eur"] else None
            if bas is not None and bas > mise:
                continue
            m = mise if haut is None else min(haut, mise)
            if l["nature"] == "ttf":
                t = max(t, float(l["taux_fraction"] or 0) * mise)
            elif l["nature"] == "impot_de_bourse":   # A-1645 : taux × ordre + montant, jamais dû avec la taxe de 2012
                t = max(t, float(l["taux_fraction"]) * m + float(l["montant_eur"]))
            else:
                p = float(l["taux_fraction"]) * m if l["taux_fraction"] else float(l["montant_eur"])
                c = max(c, p / 2 if l["sens"] == "aller_retour" else p)
        return c + t

    # P1 — LA VRAIE LIGNE DE DEXIA (R-732) : achat à l'ouverture du 03-01-2001 (190,70 €), revente à la clôture du
    # 29-05-2013 (0,02 €), chiffrée par MODULE_POSITIONS.pnl_net au barème réel ; la courbe AU COURS l'accepte, et la
    # somme de ses gains égale le net (aucun euro créé ni perdu).
    def p1():
        d = lignes_du_dexia(racine)
        de, ds = "2001-01-03", "2013-05-29"
        pe, ps = d[de][0], d[ds][1]
        ok("P1a la vraie ligne : 190,70 € à l'ouverture du 03-01-2001, 0,02 € à la clôture du 29-05-2013",
           (pe, ps) == (190.7, 0.02), (pe, ps))
        net = MP.pnl_net(pe, ps, "SORTIE41", de, ds)
        ok("P1b le net est sous −mise (perte totale réelle, frais compris)", net < -mise, "%.2f €" % net)
        seances = sorted(x for x in d if de <= x <= ds)
        clot = {"SORTIE41": {x: d[x][1] for x in seances}}
        op = {"date_entree": de, "date_sortie": ds, "net": net, "valeur": "SORTIE41", "pe": pe, "motif": "FIN"}
        c = K.courbe_du_compte([op], seances, clot)
        ok("P1c la courbe au cours accepte l'opération ; somme des gains = net",
           abs(sum(c["gains_eur"]) - net) < 1e-6, "%.6f contre %.6f, %d séances" % (sum(c["gains_eur"]), net, len(seances)))

    # P2 — LE MODE LISSÉ : la même perte totale, sans cours ; aucun nombre complexe, somme = net, ligne droite.
    def p2():
        net = -100144.41
        op = {"date_entree": jours[0], "date_sortie": jours[9], "net": net}
        c = K.courbe_du_compte([op], jours, None)
        reels = all(isinstance(g, float) for g in c["gains_eur"])
        ok("P2a lissée : que des réels", reels, [type(g).__name__ for g in c["gains_eur"][:3]])
        ok("P2b lissée : somme = net", reels and abs(sum(c["gains_eur"]) - net) < 1e-6,
           sum(c["gains_eur"]) if reels else "complexes")
        ok("P2c lissée : ligne droite (chaque séance porte net ÷ 10)",
           reels and all(abs(g - net / 10) < 1e-6 for g in c["gains_eur"][:10]), c["gains_eur"][:3] if reels else "")

    # P3 — LA BORNE : exactement −mise − frais au plus de l'achat − frais au plus de la vente, recalculés à part.
    def p3():
        attendu = -mise - majorant_a_part("achat") - majorant_a_part("vente")
        ok("P3a majorants du code = majorants recalculés à part, MÊME algorithme recopié, pas indépendant "
           "(achat %.2f, vente %.2f)"
           % (majorant_a_part("achat"), majorant_a_part("vente")),
           (MP.frais_au_plus_d_un_ordre(mise, "achat"), MP.frais_au_plus_d_un_ordre(mise, "vente"))
           == (majorant_a_part("achat"), majorant_a_part("vente")))
        op = {"date_entree": jours[0], "date_sortie": jours[3], "net": attendu}
        ok("P3b net = la borne : accepté (%.2f €)" % attendu, not leve(K.courbe_du_compte, [op], jours, None))
        ok("P3c net = la borne − 0,01 € : refusé",
           leve(K.courbe_du_compte, [dict(op, net=attendu - 0.01)], jours, None))
        ok("P3d net = −mise − 1 000 000 € : refusé", leve(K.courbe_du_compte, [dict(op, net=-mise - 1e6)], jours, None))
        ok("P3e net non fini : refusé", leve(K.courbe_du_compte, [dict(op, net=float("nan"))], jours, None))

    # P4 — LE MAJORANT COUVRE LES VRAIS FRAIS : le cas de la docstring de cout_d_un_ordre (achat de 100 000 € de Bureau
    # Veritas, valeur taxée, le 27-07-2026 : 150 € + 400 €) et les frais de la vente de Dexia (4,90 €).
    def p4():
        a = MP.frais_ordre(1.0, mise, "BVI", "2026-07-27", "achat")
        ok("P4a achat taxé de 100 000 € (BVI, 27-07-2026) ≤ majorant d'achat", a <= MP.frais_au_plus_d_un_ordre(mise, "achat"),
           "%.2f ≤ %.2f" % (a, MP.frais_au_plus_d_un_ordre(mise, "achat")))
        v = MP.frais_ordre(1.0, mise * 0.02 / 190.7, "SORTIE41", "2013-05-29", "vente")
        ok("P4b vente de Dexia (forfait minimal) ≤ majorant de vente", 0 < v <= MP.frais_au_plus_d_un_ordre(mise, "vente"),
           "%.2f" % v)
        small = MP.frais_au_plus_d_un_ordre(1000.0, "vente")
        ok("P4c une petite vente compte le forfait minimal (au moins 4,90 €)", small >= 4.90, small)

    # P5 — UNE OPÉRATION ORDINAIRE NE LIT PAS LE BARÈME (la copie sans donnees/ continue de tracer sa courbe).
    def p5():
        import shutil as sh
        cache = dict(MP._CACHE)
        MP._CACHE.clear()
        ici = os.path.join(os.path.dirname(prog), "donnees")
        cache_dir = ici + "_cache"
        sh.move(ici, cache_dir)
        try:
            op = {"date_entree": jours[0], "date_sortie": jours[3], "net": -2500.0}
            ok("P5 perte ordinaire sans barème sur le disque : courbe tracée",
               not leve(K.courbe_du_compte, [op], jours, None))
        finally:
            sh.move(cache_dir, ici)
            MP._CACHE.update(cache)

    # D1 — LA RÈGLE DU DÉLAI (A-1478) : DELAI_DE_JOUER ≥ 2,5 × la plus longue tranche tenue, et la tranche entière
    # (préparer ≤ 300 s, décliner ≤ 300 s, JOUER, + 320 s de DECOUPER) tient dans ce que le job laisse.
    def d1():
        ok("D1a DELAI_DE_JOUER ≥ MARGE_DU_DELAI × %d s (MoulGenT58, relevé de 19h13 ; décision du 21-12-2026 à 20h14)"
           % PLUS_LONGUE_TENUE_S,
           E.DELAI_DE_JOUER >= E.MARGE_DU_DELAI * PLUS_LONGUE_TENUE_S, (E.DELAI_DE_JOUER, E.MARGE_DU_DELAI))
        ok("D1b 300 + 300 + DELAI_DE_JOUER + 320 ≤ %d s" % LAISSE_A_UNE_TRANCHE_S,
           300 + 300 + E.DELAI_DE_JOUER + 320 <= LAISSE_A_UNE_TRANCHE_S, 300 + 300 + E.DELAI_DE_JOUER + 320)
        import DECOUPER_LA_MOULINETTE as D
        ok("D1c DECOUPER lit le délai (DELAI_D_UNE_ETAPE = DELAI_DE_JOUER + 320)",
           D.DELAI_D_UNE_ETAPE == E.DELAI_DE_JOUER + 320, D.DELAI_D_UNE_ETAPE)

    # D2 — LE COÛT DE RÉFÉRENCE suit la mesure la plus lourde tenue, et C-53 (3 150 versions, capacité 64) passe.
    def d2():
        ok("D2a COUT_DE_REFERENCE ≥ %d ÷ %d (MoulGenT58, relevé de 19h13 ; même règle)"
           % (PLUS_LONGUE_TENUE_S, VERSIONS_PAR_TRANCHE_C53),
           E.COUT_DE_REFERENCE_D_UNE_VERSION >= PLUS_LONGUE_TENUE_S / VERSIONS_PAR_TRANCHE_C53,
           E.COUT_DE_REFERENCE_D_UNE_VERSION)
        par = int((E.DELAI_DE_JOUER / E.MARGE_DU_DELAI) // E.COUT_DE_REFERENCE_D_UNE_VERSION)
        ok("D2b plafond pour C-53 : 64 × %d ≥ 3 150 versions" % par, 64 * par >= 3150, 64 * par)

    # D3 — LE PIÈGE : au plafond, la tranche planifiée la plus grosse, payée au coût mesuré de la Stochastique, tient
    # dans le budget DELAI_DE_JOUER ÷ MARGE_DU_DELAI. Relever le délai sans relever le coût la ferait déborder.
    def d3():
        budget = E.DELAI_DE_JOUER / E.MARGE_DU_DELAI
        par = int(budget // E.COUT_DE_REFERENCE_D_UNE_VERSION)
        duree = par * PLUS_LONGUE_TENUE_S / VERSIONS_PAR_TRANCHE_C53
        ok("D3 tranche planifiée au plafond (%d versions) au coût de la Stochastique : %.0f s ≤ budget %.0f s"
           % (par, duree, budget), duree <= budget)

    for nom, f in (("P1", p1), ("P2", p2), ("P3", p3), ("P4", p4), ("P5", p5), ("D1", d1), ("D2", d2), ("D3", d3)):
        essai(nom, f)
    print("== %d rouge(s)" % len(rouges))
    return len(rouges)


def main():
    """Point d'entrée : Z0, puis les sabotages demandés.

    ① RÔLE — Lancer Z0 et les sabotages, ou jouer les cas en « --cas ».
    ② CONTEXTE D'APPEL — La ligne de commande.
    ③ ENTRÉE — sys.argv.
    ④ CONDITIONS D'ENTRÉE — Voir l'USAGE.
    ⑤ SORTIE — Aucune : sys.exit avec le code dit en tête.
      [rend: rien]
    ⑥ TRAITEMENT — « --cas » : jouer ; sinon Z0 puis les sabotages.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731, R-734.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Affiche.
    ⑪ TERMINAISON — sys.exit.
      [sort: oui — code de sortie]
    """
    a = sys.argv[1:]
    if a[:1] == ["--cas"]:
        sys.exit(1 if cas(a[1], a[2]) else 0)
    if not a:
        print("usage : <racine> [--saboter | <sabotage>]")
        sys.exit(2)
    racine = os.path.abspath(a[0])
    code, sortie = lancer(racine, None)
    print("== Z0 (intact) : code %d" % code)
    print(sortie)
    if code != 0:
        sys.exit(2 if code == 2 else 1)
    noms = list(SABOTAGES) if a[1:2] == ["--saboter"] else a[1:]
    muets, introuvables = [], []
    for nom in noms:
        if nom not in SABOTAGES:
            print("SABOTAGE INCONNU : %s" % nom)
            sys.exit(2)
        c, s = lancer(racine, nom)
        if c == 2 and "CIBLE INTROUVABLE" in s:
            introuvables.append(nom)
        elif c == 0:
            muets.append(nom)
        rouges = [l.strip() for l in s.splitlines() if l.strip().startswith("ROUGE")]
        print("== %s : code %d — %s" % (nom, c, (rouges[0][:150] if rouges else s.strip()[-150:])))
    print("== %d sabotage(s), %d muet(s), %d introuvable(s)" % (len(noms), len(muets), len(introuvables)))
    if introuvables:
        sys.exit(2)
    sys.exit(1 if muets else 0)


if __name__ == "__main__":
    main()
