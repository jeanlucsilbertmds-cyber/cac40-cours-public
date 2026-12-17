#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DU CONTRÔLE 2 « MIEUX QUE LE HASARD » — Sam 28-11-2026 (Paris), lot W2a du plan R505. SIMULATION UNIQUEMENT.

LE SENS EN TÊTE — Ces épreuves vérifient que le contrôle 2 de la loi R-505 v2 tire le hasard dans le MÊME TYPE DE
MARCHÉ MESURÉ LE JOUR MÊME (A-1072, A-1105), avec deux barres (A-1081 : filtre large sur les 70 %, 0,05 ÷ k sur les
30 %, A-1070, A-1095 corrigée), et affiche les types sans opération. Chaque propriété a son épreuve ; chaque épreuve
est SABOTÉE (le programme fausse une copie du code et exige que l'épreuve rougisse) : une épreuve qui reste verte
quand on retire ce qu'elle teste est une décoration.

USAGE : python3 -B tests/EPREUVES_DU_CONTROLE_2_DU_HASARD_Sam_28-11-2026.py <racine> [--sans-sabotage] [--cas-reel]
  --cas-reel : rejoue en plus une stratégie FICTIVE sur les VRAIS cours de 2024-2026 et le VRAI découpage du jour
  même (aucun regard sur 2000-2023 : aucune opération avant 2024).
CODE : 0 si tout est vert et chaque sabotage rougit ; 1 sinon ; 2 si l'épreuve n'a pas pu tourner (R-734).

① RÔLE — Éprouver `MODULE_JUGEMENT.etalon_hasard` en mode « meme_type » et `MODULE_CONTROLE_2_DU_HASARD`.
② CONTEXTE D'APPEL — À la main, et sur GitHub (ENVOYER_LES_EPREUVES_SUR_GITHUB.py) pour le cas réel.
③ ENTRÉE — La racine d'un dépôt ou d'une copie ; les deux options.
④ CONDITIONS D'ENTRÉE — Sous la racine : programmes/ ; pour --cas-reel, donnees/cours_maitre.csv et l'indice.
⑤ SORTIE — Le code ; à l'écran une ligne par épreuve et par sabotage, un verdict.
  [rend: 1]
⑥ TRAITEMENT — ① les épreuves sur un jeu fabriqué, dont celles du tirage PAR JOURNÉE d'achat (Q1-Q8, A-1380 ③) · ② chaque sabotage sur une copie temporaire de programmes/, dans un
  sous-processus, qui doit rougir · ③ le cas réel si demandé.
⑦ UNITÉ — Gains en EUROS ; p et barres des probabilités.
⑧ POURQUOI — R-731, R-732 (un cas d'une vraie ligne), R-734.
⑨ CE QUI CLOCHE — Depuis A-1471 (13-12-2026) les jeux portent la date de sortie RÉELLE de chaque opération, les
  journées sont des grappes d'un jour du MOTIF DÉCALÉ, P1c éprouve une grappe de plusieurs jours, Q7b la journée
  impossible (7 valeurs distinctes, univers de 6), et S2, S8-S13 visent le texte du motif. Depuis A-1380 ③
  (10-12-2026) les épreuves Q1-Q8 vérifient la FORME du tirage par journée ; sa
  TAILLE (≈ 5 % au seuil 5 % pour une stratégie sans talent) n'est mesurée que par le calibrage de la livraison. Le
  cas réel lit tout le fichier des cours (les prix de 2000-2023 sont lus, jamais une stratégie n'y
  est jouée) ; sa durée locale n'est pas garantie sous 2 minutes.
⑩ EFFET — Écrit et efface un dossier temporaire.
⑪ TERMINAISON — Rend la main ; chaque sous-processus est borné à 300 s.
  [sort: oui]
"""
import os
import shutil
import subprocess
import sys
import tempfile

ECHECS = []


def ok(nom, cond, detail=""):
    """Note une épreuve. ①affiche ②— ③nom, condition, détail ④— ⑤aucune ⑥ajoute aux échecs si faux ⑦— ⑧trace
    ⑨— ⑩écrit à l'écran ⑪rend la main. [rend: 0] [sort: non]"""
    print(("VERT  " if cond else "ROUGE ") + nom + ((" — " + detail) if detail else ""))
    if not cond:
        ECHECS.append(nom)


def jeu_fabrique(QJ):
    """Deux valeurs, 60 séances ; types alternés par blocs de 10 ; gain d'un achat = +1000 en HAUSSE_CALME, −1000
    ailleurs. ①fabriquer ②epreuves ③module QJ ④— ⑤cinq valeurs ⑥— ⑦euros ⑧vérité connue ⑨— ⑩— ⑪rend.
    [rend: 5] [sort: non]"""
    import datetime
    d0 = datetime.date(2024, 1, 1)
    dates = [(d0 + datetime.timedelta(days=i)).isoformat() for i in range(60)]
    ordre = ["HAUSSE_CALME", "BAISSE_AGITEE", "BAISSE_CALME", "HAUSSE_AGITEE", "HAUSSE_CALME", "BAISSE_CALME"]
    types = {d: ordre[i // 10] for i, d in enumerate(dates)}
    types[dates[25]] = "INCONNU"
    cours = {v: [{"date": d, "open": 10.0, "high": 10.0, "low": 10.0, "close": 10.0} for d in dates] for v in "AB"}
    tires = []

    def entree(v, j):
        d_sig = cours[v][j - 1]["date"]
        tires.append(types[d_sig])
        # (28-11-2026, lot I1FIX, W2bFIX-1) une opération TERMINÉE porte son motif et sa sortie : l'étalon « meme_type »
        # sort désormais des sommes tout achat tiré non terminé (`est_non_terminee` : motif FIN_DES_DONNEES ou sortie
        # absente) ; la fausse mécanique rendait une opération sans sortie, qui se lirait « non terminée »
        return {"net": 1000.0 if types[d_sig] == "HAUSSE_CALME" else -1000.0, "motif": "OBJECTIF",
                "date_sortie": cours[v][j]["date"]}

    dec = QJ.Decoupage("jour_meme_fabrique", types, jour_meme=True)
    return cours, dates, entree, dec, tires


def epreuves(racine):
    """Les épreuves sur le jeu fabriqué. ①éprouver ②main ③racine ④programmes/ ⑤aucune ⑥voir chaque `ok` ⑦—
    ⑧une épreuve par propriété ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import MODULE_JUGEMENT as J
    import MODULE_QUAND_JOUER as QJ
    import MODULE_CONTROLE_2_DU_HASARD as C
    cours, dates, entree, dec, tires = jeu_fabrique(QJ)
    admis = lambda v, j: True  # noqa: E731
    # ops : 4 en HAUSSE_CALME (dates 0, 2, 4, 6), 2 en BAISSE_AGITEE (dates 12, 14), chacune vendue la séance qui suit
    # son signal. RECALÉ LE 13-12-2026 (A-1471, motif décalé ; décision de Jean-Luc du 13-12-2026 à 12h51) : avant, les
    # opérations étaient aux dates 2, 3, 4, 5 et 12, 13, SANS date de sortie ; le motif décalé forme ses grappes sur les
    # détentions RÉELLES (une opération sans sortie court jusqu'à la fin des données) et ne garde le type que du PREMIER
    # jour d'une grappe. Pour éprouver la MÊME propriété qu'avant — « chaque vrai achat est remplacé par un achat du même
    # type mesuré le jour même » — chaque opération est ici ISOLÉE (une grappe d'un jour : son signal vient après la
    # sortie de la précédente), avec sa sortie réelle, comme les opérations du juge (JUGE_DES_STRATEGIES, `date_sortie`).
    # Le cas d'une grappe de plusieurs jours est éprouvé par P1c.
    ops = [{"valeur": "A", "date_signal": dates[i], "date_sortie": dates[i + 1], "net": 1000.0} for i in (0, 2, 4, 6)] \
        + [{"valeur": "B", "date_signal": dates[i], "date_sortie": dates[i + 1], "net": -1000.0} for i in (12, 14)]
    # P1 — chaque tirage reproduit EXACTEMENT les types des vrais achats (le tirage reste dans le type)
    del tires[:]
    r = C.tirer_le_jour_au_hasard(ops, cours, ["A", "B"], entree, admis, None, dec, 50)
    attendu = sorted(dec.types[o["date_signal"]] for o in ops)
    par_tirage = [sorted(tires[i:i + len(ops)]) for i in range(0, len(tires), len(ops))]
    ok("P1 tirage dans le même type du jour même", len(par_tirage) == 50 and all(t == attendu for t in par_tirage),
       "types attendus %s" % attendu)
    # P1b — donc chaque tirage fait EXACTEMENT le gain de la version : p = 1 (le hasard du même type l'égale)
    p, n, _ = J.p_du_hasard(sum(o["net"] for o in ops), r)
    ok("P1b gain du hasard du même type = gain de la version", p == 1.0 and n == 50, "p=%r n=%r" % (p, n))
    # P1c (A-1471, 13-12-2026) — une GRAPPE de 4 jours consécutifs (dates 2 à 5, chaque achat vendu le lendemain : les
    # détentions se touchent) est décalée EN BLOC : à chaque tirage, son PREMIER achat tombe dans le type de son vrai
    # premier jour (HAUSSE_CALME), et ses 4 achats tombent 4 jours consécutifs (écarts gardés). Seul le premier jour
    # garde son type : c'est la doctrine décidée par Jean-Luc (les jours suivants ont le type qu'ils ont).
    ops_g = [{"valeur": "A", "date_signal": dates[i], "date_sortie": dates[i + 1], "net": 1000.0} for i in (2, 3, 4, 5)]
    vus = []

    def entree_g(v, j):
        """①achat de P1c ②etalon_hasard ③valeur, séance ④— ⑤opération ⑥note la date du signal ⑦euros ⑧ordre lisible
        ⑨— ⑩note ⑪rend. [rend: 1] [sort: non]"""
        vus.append(j - 1)
        return entree(v, j)
    C.tirer_le_jour_au_hasard(ops_g, cours, ["A", "B"], entree_g, admis, None, dec, 40)
    blocs = [vus[i:i + 4] for i in range(0, len(vus), 4)]
    ok("P1c grappe de 4 jours : premier jour du même type, 4 jours consécutifs, à chaque tirage",
       len(blocs) == 40 and all(dec.types[dates[b[0]]] == "HAUSSE_CALME" and b == list(range(b[0], b[0] + 4))
                                for b in blocs), "%d blocs ; premier %r" % (len(blocs), blocs[:1]))
    # P2 — un découpage fait APRÈS COUP est refusé, et l'absence de découpage aussi
    apres = QJ.Decoupage("apres_coup", dec.types, jour_meme=False)
    for nom, d in (("après coup", apres), ("absent", None)):
        try:
            C.tirer_le_jour_au_hasard(ops, cours, ["A", "B"], entree, admis, None, d, 5)
            ok("P2 découpage %s refusé" % nom, False, "aucun refus")
        except ValueError:
            ok("P2 découpage %s refusé" % nom, True)
    # P3 — barre stricte des 30 % : 0,05 ÷ k lu à la table ; tirages insuffisants → INCONNU
    # lot I1FIX3 (29-11-2026) : la table des 30 % porte aussi le plafond d'A-1133, LU au vrai fichier des seuils en
    # attente de la racine (R-732) ; s'il manque, le contrôle des 30 % est INCONNU et P3b rougit
    table = {"seuil_du_hasard": {"valeur": "0,05 ÷ k"},
             **{c: v for c, v in J.table_des_seuils_en_attente(racine).items() if c == "tirages_du_hasard_maximum"}}
    gagnant = [dict(o, net=5000.0) for o in ops]
    r20 = C.tirer_le_jour_au_hasard(gagnant, cours, ["A", "B"], entree, admis, None, dec, 20)
    c = C.controle_2(gagnant, r20, "30", k=10, table=table)
    ok("P3a 20 tirages sous 0,05÷10 → INCONNU", c["etat"] == "INCONNU" and abs(c["seuil"] - 0.005) < 1e-12, str(c["etat"]))
    n_ok = C.nombre_de_tirages(0.05 / 10)
    rN = C.tirer_le_jour_au_hasard(gagnant, cours, ["A", "B"], entree, admis, None, dec, n_ok)
    c = C.controle_2(gagnant, rN, "30", k=10, table=table)
    ok("P3b version qui bat tous les tirages → PASSE", c["etat"] == "PASSE", "%s p=%r n=%d" % (c["etat"], c["valeur"], n_ok))
    c = C.controle_2(ops, C.tirer_le_jour_au_hasard(ops, cours, ["A", "B"], entree, admis, None, dec, n_ok), "30",
                     k=10, table=table)
    ok("P3c version égale au hasard du même type → BLOQUE", c["etat"] == "BLOQUE", "%s p=%r" % (c["etat"], c["valeur"]))
    c = C.controle_2(gagnant, rN, "30", k=None, table=table)
    ok("P3d k absent → INCONNU", c["etat"] == "INCONNU", c["raison"])
    # P4 — filtre large des 70 % : sans largeur → INCONNU ; avec une largeur passée → PASSE / BLOQUE
    # RECALÉE LE 10-12-2026 (A-1380 ③) : la largeur a été CHIFFRÉE au fichier des seuils le 05-12-2026 (A-1301, 0,50)
    # et P4a rougissait depuis sur le vrai fichier (« non fixé » n'y est plus vrai). L'épreuve garde ses deux faces sans
    # rien perdre : ① sur une COPIE des seuils PRIVÉE de la ligne du filtre large, la largeur est None et le contrôle
    # INCONNU (ce que P4a vérifiait) ; ② sur le vrai fichier, la largeur rendue est CELLE DU FICHIER, relue par la table
    # (jamais recopiée ici, R-708), dans ]0, 1[. Le sabotage S7 (largeur inventée dans le code) rougit par ①.
    import CONTRATS_DES_FICHIERS as CT
    copie_sans = tempfile.mkdtemp(prefix="w2a_sans_largeur_")
    try:
        cible = os.path.join(copie_sans, CT.SEUILS_EN_ATTENTE_DU_REGISTRE)
        os.makedirs(os.path.dirname(cible))
        lignes = open(os.path.join(racine, CT.SEUILS_EN_ATTENTE_DU_REGISTRE), encoding="utf-8").read().splitlines(True)
        open(cible, "w", encoding="utf-8").write("".join(l for l in lignes
                                                         if not l.startswith(C.CLE_DU_FILTRE_LARGE + ",")))
        larg_sans, raison_sans = C.largeur_du_filtre_large(copie_sans)
    finally:
        shutil.rmtree(copie_sans, ignore_errors=True)
    c = C.controle_2(gagnant, rN, "70", largeur=larg_sans, raison_largeur=raison_sans)
    ok("P4a filtre large absent des seuils → INCONNU", larg_sans is None and c["etat"] == "INCONNU", c["raison"][:70])
    larg, raison = C.largeur_du_filtre_large(racine)
    lu, _r = J.seuil_de_la_loi(J.table_des_seuils_en_attente(racine), C.CLE_DU_FILTRE_LARGE)
    ok("P4a' filtre large du vrai fichier = la valeur de la table, dans ]0, 1[",
       larg is not None and larg == lu and 0.0 < larg < 1.0, "%r (%s)" % (larg, raison[:60]))
    ok("P4b filtre large 0,5 : gagnante → PASSE", C.controle_2(gagnant, rN, "70", largeur=0.5)["etat"] == "PASSE")
    ok("P4c filtre large 0,5 : égale au hasard → BLOQUE",
       C.controle_2(ops, C.tirer_le_jour_au_hasard(ops, cours, ["A", "B"], entree, admis, None, dec, 30), "70",
                    largeur=0.5)["etat"] == "BLOQUE")
    # P5 — les types sans opération sont affichés
    ok("P5 types sans opération affichés", c is not None and
       C.types_sans_operation(r) == ["HAUSSE_AGITEE", "BAISSE_CALME"], str(C.types_sans_operation(r)))
    # P6 — RENVERSÉ LE 28-11-2026 (réunion I1, A-1117) : une opération dont le jour n'a pas de type mesuré le jour même
    # est EXCLUE du contrôle et comptée ; le contrôle rend le même p que sans elle (avant : INCONNU, DÉL-D26)
    ops_inc = ops + [{"valeur": "A", "date_signal": dates[25], "net": 1000.0}]
    r6 = C.tirer_le_jour_au_hasard(ops_inc, cours, ["A", "B"], entree, admis, None, dec, n_ok)
    c = C.controle_2(ops_inc, r6, "30", k=10, table=table)
    c_ref = C.controle_2(ops, C.tirer_le_jour_au_hasard(ops, cours, ["A", "B"], entree, admis, None, dec, n_ok), "30",
                         k=10, table=table)
    ok("P6 opération sans type → EXCLUE et comptée (A-1117), même p que sans elle",
       r6.get("operations_sans_type") == 1 and c["operations_exclues_sans_type"] == 1 and c["etat"] != "INCONNU"
       and c["valeur"] == c_ref["valeur"], str((c["etat"], c["valeur"], c_ref["valeur"], c["raison"][:60])))
    # P7 — un hasard tiré hors du type (mode « date ») n'est pas accepté par le contrôle
    rd = J.etalon_hasard(gagnant, cours, ["A", "B"], None, None, None, None, mode="date", n_tirages=n_ok,
                         entree=entree, admis=admis)
    # (28-11-2026, réunion I1) le rendu reçoit les cases d'A-1117 vides : seul le contrôle du MODE peut alors le refuser
    # (28-11-2026, lot I1FIX) et la case d'A-1118 (b), vide elle aussi
    # (28-11-2026, lot I1FIX2) et la borne d'A-1128, nulle
    rd_complet = dict(rd, signaux_sans_type=[], operations_sans_achat_tirable=0, signaux_absents_du_decoupage=[],
                      operations_sans_achat_termine=0)
    ok("P7 hasard hors du type refusé par le contrôle", C.controle_2(gagnant, rd, "30", k=10, table=table)["etat"]
       == "INCONNU" and C.controle_2(gagnant, rd_complet, "30", k=10, table=table)["etat"] == "INCONNU")
    # P8 — les autres modes gardent leur forme (13 cases) : rien n'a changé pour le juge actuel
    rv = J.etalon_hasard(ops, cours, ["A", "B"], None, None, None, None, mode="valeur", n_tirages=5,
                         entree=entree, admis=admis)
    ok("P8 mode « valeur » inchangé (13 cases)", len(rv) == 13 and "operations_par_type" not in rv, str(len(rv)))
    epreuves_par_journee(J, QJ, C)


def jeu_des_journees(QJ):
    """Le jeu fabriqué du tirage PAR JOURNÉE (A-1380 ③) : 6 valeurs, 40 séances, deux types par blocs de 10.

    ① RÔLE — Un jeu à vérité connue pour le tirage par journée d'achat.
    ② CONTEXTE D'APPEL — `epreuves_par_journee`.
    ③ ENTRÉE — `QJ` : MODULE_QUAND_JOUER.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — CINQ valeurs : cours, dates, entree, découpage, la liste des achats joués (v, date du signal).
      [rend: 5]
    ⑥ TRAITEMENT — Le gain d'un achat ne dépend QUE de sa date de signal (rang du jour × 100 €, signe selon le type) ;
      les valeurs E et F ne sont achetables que les jours de rang PAIR (règle d'achat `admis_du_jeu`) : un jour impair
      n'a que 4 achats permis. La dernière séance (rang 39) rend None (achat sans lendemain).
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — Avec un gain qui ne dépend que du jour, le gain d'un tirage par journée de m achats est EXACTEMENT
      m × (gain d'un jour) : le regroupement est lisible sur la somme.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — `entree` remplit la liste des achats joués.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import datetime
    d0 = datetime.date(2024, 3, 1)
    dates = [(d0 + datetime.timedelta(days=i)).isoformat() for i in range(40)]
    types = {d: ("HAUSSE_CALME" if (i // 10) % 2 == 0 else "BAISSE_AGITEE") for i, d in enumerate(dates)}
    cours = {v: [{"date": d} for d in dates] for v in "ABCDEF"}
    joues = []

    def entree(v, j):
        """①un achat du jeu ②etalon_hasard ③valeur, séance d'achat ④— ⑤une opération ou None ⑥gain du jour du signal
        ⑦euros ⑧vérité connue ⑨— ⑩note l'achat ⑪rend. [rend: 1] [sort: non]"""
        if j >= len(dates) - 1:
            return None
        d_sig = dates[j - 1]
        joues.append((v, d_sig))
        signe = 1.0 if types[d_sig] == "HAUSSE_CALME" else -1.0
        return {"net": signe * 100.0 * j, "motif": "OBJECTIF", "date_sortie": dates[j]}

    dec = QJ.Decoupage("jour_meme_journees", types, jour_meme=True)
    return cours, dates, entree, dec, joues


def admis_du_jeu(v, j):
    """①règle d'achat du jeu ②etalon_hasard ③valeur, séance ④— ⑤booléen ⑥E et F seulement les jours pairs ⑦—
    ⑧des jours de tailles différentes ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    return v not in "EF" or (j - 1) % 2 == 0


def epreuves_par_journee(J, QJ, C):
    """Les épreuves du tirage PAR JOURNÉE d'achat (A-1380 ③, décision de Jean-Luc du 10-12-2026 à 18h44).

    ① RÔLE — Prouver que chaque journée de m achats de la version est remplacée, à chaque tirage, par m actions
      DIFFÉRENTES achetées un MÊME jour du même type, qui a au moins m achats permis, et qu'un achat sans lendemain
      fait retirer toute la journée.
    ② CONTEXTE D'APPEL — `epreuves`.
    ③ ENTRÉE — Les trois modules.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur.
      [rend: 0]
    ⑥ TRAITEMENT — Q1 regroupement par journée · Q2 actions différentes · Q3 jour de taille suffisante · Q4 somme =
      m × gain du jour · Q5 achat sans lendemain retiré, journée complète · Q6 nombre d'opérations jouées = celui de
      la version.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — R-731 : chaque propriété du tirage par journée a son épreuve et son sabotage.
    ⑨ CE QUI CLOCHE — Les épreuves vérifient la FORME du tirage ; sa TAILLE (≈ 5 % au seuil 5 %) se mesure par le
      calibrage de la livraison (monde de l'économètre branché sur ce code), pas ici.
    ⑩ EFFET — Écrit à l'écran.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    cours, dates, entree, dec, joues = jeu_des_journees(QJ)
    vals = sorted(cours)
    # la version : une journée de 5 achats au jour 3 (HAUSSE_CALME), une de 3 au jour 14 (BAISSE_AGITEE), une de 1
    # RECALÉ LE 13-12-2026 (A-1471) : chaque opération porte sa sortie RÉELLE (deux séances après le signal), comme les
    # opérations du juge ; sans elle, le motif décalé la lirait ouverte jusqu'à la fin et souderait les trois journées
    # en une seule grappe. Avec elle, les trois journées sont trois grappes d'un jour : la propriété éprouvée est la
    # même qu'avant (une journée de m achats → m actions DIFFÉRENTES un MÊME jour du même type). Le motif tire les
    # grappes dans l'ordre de leur premier jour : jour 3 (5 achats), jour 6 (1), jour 14 (3).
    ops = [{"valeur": v, "date_signal": dates[3], "date_sortie": dates[5], "net": 300.0} for v in "ABCDE"] + \
          [{"valeur": v, "date_signal": dates[14], "date_sortie": dates[16], "net": -1500.0} for v in "ABC"] + \
          [{"valeur": "A", "date_signal": dates[6], "date_sortie": dates[8], "net": 700.0}]
    n_t = 60
    del joues[:]
    r = C.tirer_le_jour_au_hasard(ops, cours, vals, entree, admis_du_jeu, None, dec, n_t, graine=11)
    # les achats joués, tirage par tirage, grappe par grappe dans l'ordre de leur premier jour : 5 (jour 3), 1 (jour 6),
    # 3 (jour 14) — recalé le 13-12-2026 (A-1471 : avant, ordre de première opération, 5 puis 3 puis 1)
    par_tirage = [joues[i:i + len(ops)] for i in range(0, len(joues), len(ops))]
    journees = [[t[:5], t[6:9], t[5:6]] for t in par_tirage]
    ok("Q1 chaque journée de la version est tirée UN SEUL jour", len(journees) == n_t and all(
        len({d for _v, d in g}) == 1 for t in journees for g in t), "%d tirages" % len(journees))
    ok("Q2 les actions d'une journée tirée sont différentes", all(
        len({v for v, _d in g}) == len(g) for t in journees for g in t))
    ok("Q2b la journée tirée est du type de la vraie journée", all(
        dec.types[t[0][0][1]] == "HAUSSE_CALME" and dec.types[t[1][0][1]] == "BAISSE_AGITEE" for t in journees))
    # Q3 — une journée de 5 achats ne tombe jamais un jour impair (seulement 4 achats permis ce jour-là)
    ok("Q3 une journée de 5 ne tombe jamais un jour qui n'a que 4 achats permis",
       all(dates.index(t[0][0][1]) % 2 == 0 for t in journees))
    # Q3c (17-12-2026, superviseur R-759 A1) — depuis que la pioche se fait parmi les valeurs permises à AU MOINS UN
    # jour de la grappe, Q3 tient aussi par « trop peu de valeurs → essai raté » et ne voit plus un achat NON PERMIS
    # le jour de SON étiquette (sabotage S11). Une grappe de deux jours : E au signal 4 (pair : E permise), A au signal
    # 5 (impair) ; la réunion contient E et F, qui ne sont pas permises le jour impair : chaque tirage accepté doit
    # acheter ses deux actions aux deux jours CONSÉCUTIFS du départ, chacune permise ce jour-là.
    ops3c = [{"valeur": "E", "date_signal": dates[4], "date_sortie": dates[5], "net": 10.0},
             {"valeur": "A", "date_signal": dates[5], "date_sortie": dates[6], "net": 10.0}]
    del joues[:]
    C.tirer_le_jour_au_hasard(ops3c, cours, vals, entree, admis_du_jeu, None, dec, 60, graine=5)
    paires = [joues[i:i + 2] for i in range(0, len(joues), 2)]
    ok("Q3c chaque achat d'une grappe tirée est permis le jour de SON étiquette (A1 du 17-12-2026)",
       len(paires) == 60 and all(len(t) == 2 and dates.index(t[1][1]) == dates.index(t[0][1]) + 1
                                 and all(admis_du_jeu(v, dates.index(d) + 1) for v, d in t) for t in paires),
       "%d tirages ; premiers : %r" % (len(paires), paires[:3]))
    # Q4 — le gain d'un tirage est la somme, journée par journée, de m × gain du jour tiré
    attendu = sorted(sum(len(g) * (1.0 if dec.types[g[0][1]] == "HAUSSE_CALME" else -1.0) * 100.0
                         * (dates.index(g[0][1]) + 1) for g in t) for t in journees)
    ok("Q4 gain d'un tirage = Σ m × gain du jour tiré", attendu == r["gains_des_tirages"])
    # Q5 — le jour 38 (dernier signal : achat à la dernière séance, sans lendemain) n'est jamais gardé ; une journée de
    # 3 du type BAISSE_AGITEE (jours 10-19 et 30-38) le rencontre, le retire et retire TOUTE la journée
    ops5 = [{"valeur": v, "date_signal": dates[34], "date_sortie": dates[35], "net": -1.0} for v in "ABC"]
    del joues[:]
    r5 = C.tirer_le_jour_au_hasard(ops5, cours, vals, entree, admis_du_jeu, None, dec, 400, graine=5)
    ok("Q5 achat sans lendemain retiré : jamais gardé, chaque tirage joue ses 3 achats",
       r5.get("achats_tires_non_termines", 0) >= 1 and r5["jouees_par_tirage_min"] == 3
       and r5["jouees_par_tirage_max"] == 3 and r5["n_tirages"] == 400,
       "non terminés %r ; joués %r-%r" % (r5.get("achats_tires_non_termines"), r5.get("jouees_par_tirage_min"),
                                         r5.get("jouees_par_tirage_max")))
    # Q6 — chaque tirage joue autant d'opérations que la version, et la mesure du contrôle 2 aboutit
    m = C.mesurer_le_hasard(ops, r)
    ok("Q6 chaque tirage joue les 9 opérations ; p mesuré", r["jouees_par_tirage_min"] == len(ops)
       == r["jouees_par_tirage_max"] and not m["raison"] and m["valeur"] is not None,
       "%r %r" % (r.get("jouees_par_tirage_min"), m["raison"][:60]))
    # Q7 — une journée plus grande que tout jour du type : aucun jour ne convient, la borne d'A-1128 le dit (INCONNU)
    ops7 = [{"valeur": v, "date_signal": dates[3], "net": 1.0} for v in "ABCDEF"] + \
           [{"valeur": "A", "date_signal": dates[4], "net": 1.0}]
    r7 = C.tirer_le_jour_au_hasard(ops7, cours, vals, entree, admis_du_jeu, None, dec, 5, graine=3)
    ok("Q7 journée de 6 : les jours pairs ont 6 achats permis → jouée, 7 opérations par tirage",
       r7["jouees_par_tirage_min"] == 7 == r7["jouees_par_tirage_max"])
    # RECALÉ LE 13-12-2026 (A-1471) — la propriété : « une journée qu'AUCUN jour ne peut porter rend le contrôle
    # INCONNU, jamais réussi ». Avant : 12 achats le même jour (ABCDEF deux fois) ; sous le motif décalé, acheter deux
    # fois la même valeur le même jour SE REPRODUIT (même étiquette, même action tirée) et ce jeu devient jouable. La
    # journée impossible est désormais 7 valeurs DISTINCTES quand l'univers n'en compte que 6 (A, B, C, D, E, F, G) :
    # aucune permutation ne la place ; la borne est celle d'A-1471 (grappe sans départ), qui remplace ici A-1128.
    ops7b = [{"valeur": v, "date_signal": dates[3], "date_sortie": dates[4], "net": 1.0} for v in "ABCDEFG"] + \
            [{"valeur": "A", "date_signal": dates[6], "date_sortie": dates[7], "net": 1.0}]
    r7b = C.tirer_le_jour_au_hasard(ops7b, cours, vals, entree, admis_du_jeu, None, dec, 5, graine=3)
    m7b = C.mesurer_le_hasard(ops7b, r7b)
    # Q8 — un achat sans lendemain RETIRE aussi sa place à son jour : une journée de 6 achats n'a qu'un jour qui en
    # garde 6 qui se terminent (le jour 12) ; les autres jours pairs de BAISSE_AGITEE perdent l'achat de A
    def entree8(v, j):
        """①achat du jeu Q8 ②etalon_hasard ③valeur, séance ④— ⑤opération ou None ⑥None pour A les jours pairs de
        BAISSE_AGITEE sauf le 12 ⑦euros ⑧vérité connue ⑨— ⑩note ⑪rend. [rend: 1] [sort: non]"""
        k = j - 1
        if v == "A" and dec.types[dates[k]] == "BAISSE_AGITEE" and k % 2 == 0 and k != 12:
            return None
        return entree(v, j)
    ops8 = [{"valeur": v, "date_signal": dates[14], "net": 1.0} for v in "ABCDEF"]
    r8 = C.tirer_le_jour_au_hasard(ops8, cours, vals, entree8, admis_du_jeu, None, dec, 200, graine=8)
    # (A-1471, 13-12-2026) « n'est PLUS tiré » se mesure aussi sur le compte : chaque départ qui a mené à un achat sans
    # lendemain est retiré, donc compté au plus une fois — les 8 jours pairs de BAISSE_AGITEE autres que 12 (10, 14,
    # 16, 18, 30, 32, 34, 36 : A seule, 1 achat chacun) et le jour 38 (achat à la dernière séance : les 6) → au plus 14
    ok("Q8 un jour qui perd un achat sans lendemain n'est plus tiré pour 6 : chaque tirage = 6 × gain du jour 12",
       r8.get("n_tirages") == 200 and set(r8["gains_des_tirages"]) == {6 * -100.0 * 13}
       and r8.get("achats_tires_non_termines", 99) <= 14,
       "%r %r non terminés %r" % (r8.get("n_tirages"), sorted(set(r8.get("gains_des_tirages", [])))[:4],
                                  r8.get("achats_tires_non_termines")))
    # (17-12-2026) superviseur R-759, amendement A1 : la garde « plus d'actions distinctes que l'univers » de
    # `sans_depart` est retirée ; le cas tombe dans le compteur des grappes non placées faute d'actions permises
    # (amendement A2), qui rend lui aussi INCONNU — 7 opérations × 5 tirages = 35
    ok("Q7b journée de 7 valeurs distinctes dans un univers de 6 → grappe non placée faute d'actions permises, "
       "contrôle INCONNU",
       r7b.get("operations_sans_depart") == 0 and r7b.get("operations_sans_actions_permises", 0) > 0
       and m7b["valeur"] is None and "faute d'actions permises" in m7b["raison"],
       "%r %r %r" % (r7b.get("operations_sans_depart"), r7b.get("operations_sans_actions_permises"),
                     m7b["raison"][:60]))


SABOTAGES = [
    ("S1 refus de l'après coup retiré", "programmes/MODULE_JUGEMENT.py",
     'getattr(decoupage, "jour_meme", None) is not True', 'False'),
    # (un sabotage « retirer « decoupage is None » » restait vert : la condition suivante refuse aussi None —
    #  redondance du code, pas un trou de l'épreuve ; constaté le 28-11-2026, sabotage retiré)
    ("S2 tirage hors du type", "programmes/MODULE_JUGEMENT.py",
     # cible recalée le 13-12-2026 (A-1471) : le type vit dans la liste des départs du motif décalé
     'departs[cle] = [p for p in rangs_du_type.get(t0, []) if p + etendue - 1 <= dernier]',
     'departs[cle] = sorted(p for _l in rangs_du_type.values() for p in _l if p + etendue - 1 <= dernier)'),
    ("S3 garde des tirages insuffisants retirée", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     # cible recalée le 10-12-2026 (A-1380 ③) : depuis la scission E4-2 (05-12-2026) la garde vit dans `juger_la_barre`
     # et ce sabotage rougissait « motif introuvable » ; même garde, même effet attendu (P3a)
     'if 1.0 / tirages >= seuil:', 'if False:'),
    ("S3b barre stricte sans ÷ k", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     'J.seuil_de_la_loi(table, CLE_DU_SEUIL_STRICT, k)', '(0.05 if k else None, "")'),
    ("S4 types sans opération tus", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     'return [t for t in QJ.TYPES_DE_MARCHE if not par.get(t)]', 'return []'),
    ("S5 opérations sans type acceptées", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     'gardees = [o for o in (ops or []) if o.get("date_signal") not in dates_sans_type]', 'gardees = list(ops or [])'),
    ("S6 mode du hasard non vérifié", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     '(rendu.get("mode") is not None and rendu.get("mode") != "meme_type")', 'False'),
    ("S7 filtre large inventé dans le code", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     'if not isinstance(table, dict) or CLE_DU_FILTRE_LARGE not in table:', 'if False:\n        pass\n    return 0.5, ""\n    if True:'),
    # A-1380 ③ (10-12-2026) puis A-1471 (13-12-2026) : S8 à S13 RECALÉS sur le texte du MOTIF DÉCALE
    # (`grappes_du_motif`, `_tirer_le_motif_decale`) ; chacun retire la MÊME propriété qu'avant
    ("S8 retour au tirage par opération (journées éclatées)", "programmes/MODULE_JUGEMENT.py",
     'if grappes and debut <= fin:', 'if False:'),
    ("S9 les autres achats tirés un autre jour du type", "programmes/MODULE_JUGEMENT.py",
     'j = permis.get((actions[e], cal[p + dec]))',
     'j = permis.get((actions[e], cal[liste[r.randrange(len(liste))] + dec]))'),
    ("S10 tirage AVEC remise dans la journée", "programmes/MODULE_JUGEMENT.py",
     # (17-12-2026, superviseur R-759 A1) la pioche se fait dans `population` (les valeurs permises au départ)
     'actions = r.sample(population, gr["k"])', 'actions = [r.choice(population) for _ in range(gr["k"])]'),
    ("S11 jour trop petit accepté", "programmes/MODULE_JUGEMENT.py",
     '                    if j is None:\n                        break\n',
     '                    if j is None:\n                        j = 1\n'),
    ("S12 achat sans lendemain sauté, journée incomplète gardée", "programmes/MODULE_JUGEMENT.py",
     '                    if not nonnes:\n                        tirees = jouees\n',
     '                    if True:\n                        tirees = [x for x in jouees if x is not None]\n'),
    ("S13 retrait d'un achat sans lendemain non décompté de son jour", "programmes/MODULE_JUGEMENT.py",
     '                    liste[i] = liste[-1]\n                    liste.pop()\n', ''),
]


def saboter(racine):
    """Chaque sabotage sur une copie de programmes/, dans un sous-processus : il doit rougir. ①éprouver les épreuves
    ②main ③racine ④— ⑤aucune ⑥copie, remplacement unique, relance, code attendu 1 ⑦— ⑧une épreuve qui reste verte
    est une décoration ⑨— ⑩écrit/efface un dossier temporaire ⑪borné à 300 s. [rend: 0] [sort: non]"""
    for nom, fichier, avant, apres in SABOTAGES:
        tmp = tempfile.mkdtemp(prefix="w2a_sabo_")
        try:
            shutil.copytree(os.path.join(racine, "programmes"), os.path.join(tmp, "programmes"),
                            ignore=shutil.ignore_patterns("__pycache__"))
            for sous in ("donnees",):
                src = os.path.join(racine, sous)
                if os.path.isdir(src):
                    os.symlink(src, os.path.join(tmp, sous))
            p = os.path.join(tmp, fichier)
            t = open(p, encoding="utf-8").read()
            if t.count(avant) != 1:
                ok(nom + " (motif introuvable)", False, "%d occurrence(s)" % t.count(avant))
                continue
            open(p, "w", encoding="utf-8").write(t.replace(avant, apres))
            q = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), tmp, "--sans-sabotage"],
                               capture_output=True, text=True, timeout=300)
            rouges = [l for l in q.stdout.splitlines() if l.startswith("ROUGE")]
            ok(nom + " → l'épreuve rougit", q.returncode == 1 and bool(rouges),
               "code %d ; %s" % (q.returncode, rouges[0][6:60] if rouges else "aucun rouge"))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


def cas_reel(racine):
    """Stratégie FICTIVE sur les vrais cours 2024-2026 et le vrai découpage du jour même. ①cas réel R-732 ②main
    ③racine ④cours et indice ⑤aucune ⑥jouer une fiche fictive (achat toutes les 15 séances de trois valeurs) par la
    mécanique du juge, tirer le hasard du même type, afficher ⑦euros ⑧R-732 ⑨période bornée à l'indice ⑩lit
    ⑪rend. [rend: 0] [sort: non]"""
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import JUGE_DES_STRATEGIES as JS
    import MODULE_QUAND_JOUER as QJ
    import MODULE_CONTROLE_2_DU_HASARD as C
    import MODULE_JUGEMENT as J      # lot I1FIX3 : la lecture du plafond d'A-1133
    mnemo = JS.table_mnemoniques(JS.trouver(racine, "REFERENTIEL_VALEURS"))
    f_cours = JS.fichiers_de_cours(racine)[0]
    cours, lecture = JS.lire_par_le_lecteur(racine, os.path.relpath(f_cours, racine), mnemo)
    mod_pos = JS.charger_module(JS.trouver(racine, "MODULE_POSITIONS.py"), "pos_w2a")
    cal = JS.calendrier_pour_la_vente(cours, lecture, mod_pos)
    dec = QJ.decoupage_par_defaut(racine)
    fin_indice = max(dec.types)
    periode = ("2024-01-02", fin_indice)
    tp, sl, h = 0.04, 0.025, 10
    univ = sorted(cours)[:3]
    entree = lambda v, j: JS.jouer_une_entree(v, cours[v], j, tp, sl, h, mod_pos, lecture, None, seances=cal)  # noqa
    admis = lambda v, j: JS.achat_admis(v, cours[v], j, lecture)  # noqa: E731
    ops = []
    for v in univ:
        s = cours[v]
        for j in range(1, len(s)):
            if periode[0] <= s[j - 1]["date"] <= periode[1] and j % 15 == 0 and admis(v, j):
                o = entree(v, j)
                if o is not None:
                    ops.append(dict(o, valeur=v, date_signal=s[j - 1]["date"]))
    ok("R0 cas réel : opérations jouées toutes après 2023", bool(ops) and min(o["date_signal"] for o in ops) >= "2024",
       "%d opérations, %s → %s, valeurs %s" % (len(ops), min(o["date_signal"] for o in ops) if ops else "-",
                                              max(o["date_signal"] for o in ops) if ops else "-", univ))
    k = 3
    n = C.nombre_de_tirages(0.05 / k)
    r = C.tirer_le_jour_au_hasard(ops, cours, univ, entree, admis, periode, dec, n)
    c30 = C.controle_2(ops, r, "30", k=k, table={"seuil_du_hasard": {"valeur": "0,05 ÷ k"},
                                                 **{c: v for c, v in J.table_des_seuils_en_attente(racine).items()
                                                    if c == "tirages_du_hasard_maximum"}})   # lot I1FIX3, A-1133
    larg, rl = C.largeur_du_filtre_large(racine)
    c70 = C.controle_2(ops, r, "70", largeur=larg, raison_largeur=rl)
    print("CAS RÉEL : %d tirages ; opérations par type %s ; achats tirables %s ; sans type %s ; types sans opération %s"
          % (r.get("n_tirages", 0), r.get("operations_par_type"), r.get("achats_permis_par_type"),
             r.get("operations_sans_type"), c30["types_sans_operation"]))
    print("CAS RÉEL : 30 %% → %s p=%r barre=%r ; 70 %% → %s (%s)" % (c30["etat"], c30["valeur"], c30["seuil"],
                                                                  c70["etat"], c70["raison"][:60]))
    ok("R1 cas réel : le contrôle rend un état", c30["etat"] in ("PASSE", "BLOQUE", "INCONNU") and r.get("n_tirages") == n)
    ok("R2 cas réel : chaque opération a son type du jour même", r.get("operations_sans_type") == 0,
       str(r.get("operations_sans_type")))
    # R3 (A-1380 ③, 10-12-2026) — sur les VRAIS cours, la fiche fictive achète ses trois valeurs le même jour : des
    # journées de plusieurs achats existent, et chaque tirage par journée joue autant d'opérations que la version
    tailles = {}
    for o in ops:
        tailles[o["date_signal"]] = tailles.get(o["date_signal"], 0) + 1
    ok("R3 cas réel : journées de plusieurs achats, tirées par journée, chaque tirage joue toutes les opérations",
       max(tailles.values()) >= 2 and r.get("jouees_par_tirage_min") == len(ops) == r.get("jouees_par_tirage_max"),
       "journées : %d, dont %d de 2 achats ou plus ; joués par tirage %r-%r pour %d" % (
           len(tailles), sum(1 for m in tailles.values() if m >= 2), r.get("jouees_par_tirage_min"),
           r.get("jouees_par_tirage_max"), len(ops)))


def main(argv):
    """①lancer ②main ③argv ④racine ⑤code ⑥épreuves, sabotages, cas réel ⑦— ⑧R-734 ⑨— ⑩écrit ⑪sort.
    [rend: 1] [sort: oui]"""
    if len(argv) < 2 or not os.path.isdir(os.path.join(argv[1], "programmes")):
        print("usage : <racine> [--sans-sabotage] [--cas-reel]")
        return 2
    racine = os.path.abspath(argv[1])
    try:
        epreuves(racine)
        if "--sans-sabotage" not in argv:
            saboter(racine)
        if "--cas-reel" in argv:
            cas_reel(racine)
    except Exception as ex:  # R-734 : une épreuve qui n'a pas pu tourner n'est pas verte
        print("ROUGE épreuve interrompue : %s: %s" % (type(ex).__name__, ex))
        return 1 if "--sans-sabotage" in argv else 2
    print("VERDICT : %s (%d rouge(s))" % ("VERT" if not ECHECS else "ROUGE", len(ECHECS)))
    return 0 if not ECHECS else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
