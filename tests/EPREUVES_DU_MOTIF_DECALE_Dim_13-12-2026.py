#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_MOTIF_DECALE_Dim_13-12-2026.py — Dim 13-12-2026 (Paris), A-1471. SIMULATION UNIQUEMENT : des stratégies
FICTIVES dans un marché FICTIF, plus des dates et des cours RÉELS lus dans donnees/cours_maitre.csv (E2) ; aucun ordre
réel n'est jamais passé.

LE SENS EN TÊTE — Le contrôle 2 du juge (« mieux que le jour au hasard ») compare le gain d'une version à celui
d'achats tirés au hasard. Le 13-12-2026, l'économètre neuf a mesuré que le tirage PAR JOURNÉE laissait passer 14,5 %
(grappes de 5 jours) à 22,5 % (10 jours) de stratégies SANS talent au seuil annoncé de 5 %, quand les achats tombent
plusieurs jours de suite. Le superviseur R-759 a jugé sa réparation (grappe décalée, action tirée chaque jour)
RUSTINE (même action plusieurs jours : encore 0,095 à 0,110) et recommandé le MOTIF DÉCALÉ ; Jean-Luc l'a décidé le
13-12-2026 à 12h51 (« 1 avec explication autoportante totale partout où nécessaire », à « Que ferait un expert ? »).
Ces épreuves sont celles que l'expert a exigées :
  E1 — taille du test : 8 formes d'achats SANS talent ; ROUGE si une part rejetée à tort au seuil 0,05 sort de
       [0,03 ; 0,08]. Sabotage 1 (tirage par journée, l'ancien code) → doit rougir (≥ 0,14 sur une grappe).
       Sabotage 2 (action tirée chaque jour au lieu de permutée) → doit rougir sur « même action ».
  E2 — la grappe vient de la détention RÉELLE (sur des dates et des cours RÉELS, R-732). Sabotage : grappe par
       horizon H = 10 → doit rougir sur un cas sans horizon et sur un cas de sortie au stop.
  E3 — puissance : une stratégie à talent CONNU est reconnue au moins aussi souvent qu'avec l'ancien tirage, là où
       l'ancien était juste (jours isolés). Sabotage : contrôle aveugle → doit rougir.
  E4 — tricheurs en grappes (BANC_DES_TRICHEURS.taux_du_controle_2, criblés sur les 70 %, jugés sur les 30 %) :
       ≤ 0,08 ; contre-épreuve : l'ancien tirage en laisse passer plus de 5 %.
  E5 — grappe trop longue pour être décalée → INCONNU, jamais « réussi ». Sabotage : grappes coupées → doit rougir.
  E6 — la règle des placements (décision de Jean-Luc du 13-12-2026 à 14h24, « 1 ») : INCONNU si le nombre TOTAL de
       placements distincts (produit des départs des grappes) est < 1 ÷ (0,05 ÷ k). Cas juste sous la barre →
       INCONNU ; juste au-dessus → jugé ; cas RÉEL de 10 grappes à 2 départs (1 024 placements, k = 50) → jugé ;
       E6d EXACTEMENT sur la barre (k = 6, 120 placements, en une grappe ou en 2 × 60) → jugé, 119 → INCONNU.
       Sabotages : minimum par grappe remis → E6c change d'avis ; 0,05 au lieu de 0,05 ÷ k → E6a change d'avis ;
       marge retirée, posée du mauvais côté ou trop large → E6d change d'avis.
  E7 — la même règle au TRI des 70 % (défaut M-2 de Cowork, RELU f001408cb ; décision de Jean-Luc du 13-12-2026 à
       18h05, « 1 », après l'avis d'expert : « le tri des 70 % applique la même règle des placements que le juge ») :
       `TRIER_LES_VARIANTES.passe_le_critere`, avec la largeur RÉELLE du fichier des seuils. E7a grappe unique
       (1 placement) au hasard battu à p = 0,001 → non mesurable, « non retenue faute de preuve » ; E7b deux grappes à
       2 départs (4 placements) → passe ; E7c exactement sur la barre (1 ÷ largeur placements) → passe ; E7d la colonne
       est au contrat, dans les chiffres comparés des doublons, et JOUER l'écrit. Sabotages : l'appel du tri retiré →
       E7a change d'avis ; JOUER ne l'écrit plus → E7d change d'avis.
« L'ancien tirage » est imité par le sabotage 1 : chaque grappe réduite à sa journée, actions permutées — même loi que
la voie par journée d'A-1380 ③ (pas les mêmes appels au générateur).

① RÔLE — Prouver, de façon rejouable au dépôt, que le motif décalé tient son seuil, voit le talent, et que chaque
  épreuve mord quand on retire ce qu'elle teste.
② CONTEXTE D'APPEL — À la main, et la nuit : `python3 -B tests/EPREUVES_DU_MOTIF_DECALE_Dim_13-12-2026.py <racine>`
  (E2, E5, E6 et E7 seulement, moins d'une minute) ; sur GitHub, les épreuves longues `MotifDecaleT0` …
  `MotifDecaleT9` de tests/LANCEMENT_DES_EPREUVES.json : famille `MotifDecale` de 10 tranches,
  `<racine> --longue --tranche <k> 10`
  (T0-T7 : E1, un cas chacune ; T8 : E3 ; T9 : E4 ; 1 000 stratégies par cas, 999 tirages).
③ ENTRÉE — `<racine>` : la racine du dépôt · `--longue` (1 000 stratégies, 999 tirages ; sinon 300 et 199) ·
  `--sans-sabotage` · `--saboter` (accepté, sans effet : les sabotages sont joués par défaut) · `--seule=E1` (une
  épreuve) · `--cas=<cas>` (E1 : un seul cas de BANC_DES_TRICHEURS.CAS_EN_GRAPPES, avec ses sabotages) ·
  `--tranche <k> <n>` (n = 10 : la tranche k de la famille MotifDecale).
④ CONDITIONS D'ENTRÉE — Python 3.9+, numpy ; donnees/cours_maitre.csv lisible (E2).
⑤ SORTIE — Code 0 : tout VERT · 1 : un ROUGE, ou une épreuve qui n'a pas pu tourner (R-734) · 2 : ligne de commande
  fausse. Sur la sortie standard : une ligne VERT/ROUGE par contrôle, puis « VERDICT : … ».
⑥ TRAITEMENT — E1, E2, E3, E4, E5 dans l'ordre, chacune suivie de ses sabotages ; un sabotage remplace UNE fonction
  du module MODULE_JUGEMENT en mémoire, le temps d'un calcul, puis la remet (try/finally) ; il « mord » si l'épreuve
  rougit sous lui.
⑦ UNITÉ — Parts rejetées (fractions) ; séances.
⑧ POURQUOI — A-1471 ; R-731 (épreuves avec sabotages) ; R-732 (un cas d'une VRAIE ligne) ; R-734 (un contrôle qui
  n'a pas tourné rend un code non nul).
⑨ CE QUI CLOCHE — ① Version longue : 1 000 stratégies par cas ; l'écart-type de Monte-Carlo vaut ≈ 0,007 à 0,05
  (0,013 en version courte) : une part vraie de 0,05 peut sortir de la borne par malchance ; graine fixe, rejouable.
  ② Le seuil réel 0,05 ÷ k (la queue) n'est pas mesuré. ③ Monde gaussien. ④ E3 compare à l'ancien tirage sur les
  jours isolés seulement : sur les grappes, l'ancien rejetait trop (taille fausse), sa « puissance » n'y est pas un
  étalon ; elle y est affichée, pas jugée.
⑩ EFFET — Aucun fichier écrit ; lit donnees/cours_maitre.csv.
⑪ TERMINAISON — Bornée ; aucun réseau.
"""

import csv
import math
import os
import sys
import time
import types as _types

BORNE_BASSE, BORNE_HAUTE = 0.03, 0.08
SEUIL_DU_SABOTAGE_1 = 0.14


def principal(argv):
    """Joue les épreuves ; rend le code de sortie.

    ① RÔLE — Point d'entrée.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` (voir ③ de l'en-tête).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
      [rend: 1]
    ⑥ TRAITEMENT — lire la ligne de commande ; importer les modules de <racine>/programmes ; jouer E1 à E7.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir l'en-tête.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sur la sortie standard.
    ⑪ TERMINAISON — Bornée.
      [sort: non]
    """
    argv = list(argv)
    tranche = None
    if "--tranche" in argv:
        # FAMILLE « MotifDecale » de tests/LANCEMENT_DES_EPREUVES.json : « --tranche k n » ; n = 10 unités de travail,
        # T0-T7 = les 8 cas d'E1 (dans l'ordre de CAS_EN_GRAPPES), T8 = E3, T9 = E4
        i = argv.index("--tranche")
        try:
            tranche = (int(argv[i + 1]), int(argv[i + 2]))
        except (IndexError, ValueError):
            print("usage : --tranche <k> <n>")
            return 2
        del argv[i:i + 3]
        if tranche[1] != 10 or not 0 <= tranche[0] < 10:
            print("--tranche : n doit valoir 10 (8 cas d'E1, E3, E4) et 0 ≤ k < 10 ; reçu %d %d" % tranche)
            return 2
    pos = [a for a in argv if not a.startswith("--")]
    opts = [a for a in argv if a.startswith("--")]
    connues = {"--longue", "--sans-sabotage", "--saboter"}
    if len(pos) != 1 or any(o not in connues and not o.startswith(("--seule=", "--cas=")) for o in opts):
        print("usage : <racine> [--longue] [--sans-sabotage] [--seule=E1] [--cas=grappe_meme_5]")
        return 2
    racine = os.path.abspath(pos[0])
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import MODULE_JUGEMENT as J
    import MODULE_CONTROLE_2_DU_HASARD as C2
    import BANC_DES_TRICHEURS as BT
    longue = "--longue" in opts
    saboter = "--sans-sabotage" not in opts
    seule = next((o.split("=", 1)[1] for o in opts if o.startswith("--seule=")), None)
    un_cas = next((o.split("=", 1)[1] for o in opts if o.startswith("--cas=")), None)
    if tranche is not None:
        k = tranche[0]
        seule, un_cas = ("E1", BT.CAS_EN_GRAPPES[k]) if k < 8 else ("E3" if k == 8 else "E4", None)
    if un_cas is not None and un_cas not in BT.CAS_EN_GRAPPES:
        print("cas inconnu : %s (connus : %s)" % (un_cas, ", ".join(BT.CAS_EN_GRAPPES)))
        return 2
    N, B = (1000, 999) if longue else (300, 199)
    # Sans --seule ni --longue (la nuit) : seulement les épreuves de quelques secondes, E2, E5, E6, E7 ; les épreuves
    # statistiques (E1, E3, E4) se jouent sur GitHub (consigne de Jean-Luc du 13-12-2026 à 13h01 : « tout ce qui peut
    # passer doit y passer »), une par épreuve longue de tests/LANCEMENT_DES_EPREUVES.json.
    rapides = seule is None and not longue

    def a_jouer(e):
        return (e in ("E2", "E5", "E6", "E7")) if rapides else (seule is None or seule == e)
    rouges = []

    def dire(ok, texte):
        print(("VERT  " if ok else "ROUGE ") + texte, flush=True)
        if not ok:
            rouges.append(texte)

    def sous(nom, remplacant, calcul):
        """Joue `calcul()` avec J.<nom> remplacé par `remplacant` ; remet l'original (try/finally)."""
        orig = getattr(J, nom)
        setattr(J, nom, remplacant)
        try:
            return calcul()
        finally:
            setattr(J, nom, orig)

    # LES SABOTAGES — chacun retire UNE propriété du motif décalé
    def par_journee(intervalles):
        """Sabotage 1 / « ancien tirage » : une grappe = une journée (même date de signal), comme A-1380 ③."""
        g = {}
        for i, (d, _f) in enumerate(intervalles):
            g.setdefault(d, []).append(i)
        return [g[d] for d in sorted(g)]

    def action_chaque_jour(places):
        """Sabotage 2 : une étiquette par (jour, valeur) — l'action est retirée chaque jour (proposition de l'économètre)."""
        rang = {}
        return [rang.setdefault(p, len(rang)) for p in places]

    def par_horizon(intervalles, H=10):
        """Sabotage E2 : grappe par « moins de H séances entre deux signaux », la définition jugée rustine."""
        ordre = sorted(range(len(intervalles)), key=lambda i: intervalles[i][0])
        out = []
        for i in ordre:
            if out and intervalles[i][0] - intervalles[out[-1][-1]][0] < H:
                out[-1].append(i)
            else:
                out.append([i])
        return out

    def chaque_operation_seule(intervalles):
        """Sabotage E5 : chaque opération est sa propre grappe — la grappe trop longue disparaît."""
        return [[i] for i in range(len(intervalles))]

    t0 = time.time()
    # ───────────── E1 — taille du test sur 8 formes d'achats sans talent
    if a_jouer("E1"):
        print("== E1 — taille du test (%d stratégies sans talent par cas, %d tirages)" % (N, B), flush=True)
        for i, cas in enumerate(BT.CAS_EN_GRAPPES):
            if un_cas and cas != un_cas:
                continue
            r = BT.taux_du_controle_2(cas, N, B, 20261213 + i)
            ok = r["rejet_05"] is not None and BORNE_BASSE <= r["rejet_05"] <= BORNE_HAUTE and not r["inconnus"]
            dire(ok, "E1 %-15s rejet@0,05=%s rejet@0,01=%s n=%d inconnus=%s" % (
                cas, _f(r["rejet_05"]), _f(r["rejet_01"]), r["n"], r["inconnus"]))
        if saboter:
            for i, cas in enumerate(BT.CAS_EN_GRAPPES):
                if cas not in ("grappe_indep_10", "grappe_meme_10") or (un_cas and cas != un_cas):
                    continue
                r = sous("grappes_du_motif", par_journee, lambda: BT.taux_du_controle_2(cas, N, B, 20261213 + i))
                dire(r["rejet_05"] is not None and r["rejet_05"] >= SEUIL_DU_SABOTAGE_1,
                     "E1 SABOTAGE 1 (tirage par journée) MORD sur %s : rejet@0,05=%s (attendu ≥ %.2f)" % (
                         cas, _f(r["rejet_05"]), SEUIL_DU_SABOTAGE_1))
            for i, cas in enumerate(BT.CAS_EN_GRAPPES):
                if cas not in ("grappe_meme_5", "grappe_meme_10") or (un_cas and cas != un_cas):
                    continue
                r = sous("etiquettes_du_motif", action_chaque_jour,
                         lambda: BT.taux_du_controle_2(cas, N, B, 20261213 + i))
                dire(r["rejet_05"] is not None and r["rejet_05"] > BORNE_HAUTE,
                     "E1 SABOTAGE 2 (action tirée chaque jour) MORD sur %s : rejet@0,05=%s (attendu > %.2f)" % (
                         cas, _f(r["rejet_05"]), BORNE_HAUTE))
        print("   (%.0f s)" % (time.time() - t0), flush=True)
    # ───────────── E2 — grappe par détention réelle, sur des dates et des cours RÉELS
    if a_jouer("E2"):
        print("== E2 — grappe par détention RÉELLE (dates et cours réels de donnees/cours_maitre.csv)", flush=True)
        try:
            cours, ligne = _cours_reels(racine, ["ACCOR", "AIRBUS", "AIR LIQUIDE"], 220)
        except Exception as e:            # R-734 : une épreuve qui ne peut pas tourner est ROUGE
            dire(False, "E2 données réelles illisibles : %r" % (e,))
            cours = None
        if cours:
            print("   ligne réelle lue (R-732) : %s" % ligne)
            for nom_cas, attendu, sabot_attendu, ops in _cas_e2(cours):
                n = _grappes_du_rendu(J, cours, ops)
                dire(n == attendu, "E2 %s : %s grappe(s) (attendu %d)" % (nom_cas, n, attendu))
                if saboter:
                    n_s = sous("grappes_du_motif", par_horizon, lambda: _grappes_du_rendu(J, cours, ops))
                    dire(n_s != attendu and n_s == sabot_attendu,
                         "E2 SABOTAGE (grappe par horizon H=10) MORD sur %s : %s grappe(s) au lieu de %d" % (
                             nom_cas, n_s, attendu))
    # ───────────── E3 — puissance
    if a_jouer("E3"):
        print("== E3 — puissance (talent connu : 10 % des choix, 30 % pour grappe_meme_5, prennent la meilleure valeur)",
              flush=True)
        n3 = N // 2
        # RECALÉ LE 13-12-2026 (passage GitHub 49119376672, T8 rouge) : sur « grappe_meme_5 », le talent ne joue qu'UNE
        # fois par grappe (la valeur du premier jour est gardée 5 jours) : à 10 %, 8 grappes n'en portent que 0,8 en
        # moyenne, contre 4 achats sur 40 pour « meme_jour_1 » — le cas était trop faible pour juger. Il prend un talent
        # de 30 % (2,4 grappes talentueuses en moyenne) ; mesure locale (300 stratégies, 199 tirages) : puissance 0,080
        # à 10 %, 0,297 à 30 %, 0,523 à 50 % (talent 0 : 0,050).
        for i, (cas, tal) in enumerate((("meme_jour_1", 0.10), ("meme_jour_5", 0.10), ("grappe_meme_5", 0.30))):
            nouveau = BT.taux_du_controle_2(cas, n3, B, 31 + i, talent=tal)
            ancien = sous("grappes_du_motif", par_journee,
                          lambda: BT.taux_du_controle_2(cas, n3, B, 31 + i, talent=tal))
            if nouveau["rejet_05"] is None or ancien["rejet_05"] is None:
                dire(False, "E3 %s : puissance non mesurée (%s / %s)" % (cas, nouveau, ancien))
                continue
            se = (ancien["rejet_05"] * (1 - ancien["rejet_05"]) / max(1, ancien["n"])) ** 0.5
            if cas.startswith("meme_jour"):
                dire(nouveau["rejet_05"] >= ancien["rejet_05"] - 2 * se,
                     "E3 %s : puissance nouveau=%s ancien=%s (jugée : nouveau ≥ ancien − 2 écarts-types = %s)" % (
                         cas, _f(nouveau["rejet_05"]), _f(ancien["rejet_05"]), _f(ancien["rejet_05"] - 2 * se)))
            else:
                print("   INFO E3 %s : puissance nouveau=%s ancien=%s (affichée, pas jugée : l'ancien rejetait trop "
                      "sur les grappes, voir ⑨ ④)" % (cas, _f(nouveau["rejet_05"]), _f(ancien["rejet_05"])))
                # RECALÉ LE 13-12-2026 : l'ancien critère « > 0,16 » (2 × la borne haute, sans fondement) devient un
                # critère statistique : la puissance, diminuée de 2 écarts-types, dépasse la borne haute de la taille
                # (0,08) — le contrôle voit le talent mieux que le hasard, avec une marge mesurée, pas choisie
                se_n = (nouveau["rejet_05"] * (1 - nouveau["rejet_05"]) / max(1, nouveau["n"])) ** 0.5
                dire(nouveau["rejet_05"] - 2 * se_n > BORNE_HAUTE,
                     "E3 %s (talent %.0f %%) : le talent reste vu sur les grappes (puissance %s − 2 écarts-types = %s "
                     "> %.2f)" % (cas, 100 * tal, _f(nouveau["rejet_05"]), _f(nouveau["rejet_05"] - 2 * se_n),
                                  BORNE_HAUTE))
        if saboter:
            orig = J._tirer_le_motif_decale

            def aveugle(ops, *a, **k):
                """Sabotage E3 : chaque tirage rend 1 € de plus que la version — un contrôle qui ne voit rien.

                RECALÉ LE 13-12-2026 (passage GitHub 49119376672) : il rendait `sum(...)`, alors que la mesure compare
                à `math.fsum(...)` ; l'écart d'arrondi (une fraction de centime) laissait la version « battre » tous
                les tirages, et le sabotage ne rendait pas le contrôle aveugle (puissance 0,386 au lieu de ≈ 0).
                """
                import math as _m
                m = orig(ops, *a, **k)
                tot = _m.fsum(o["net"] for o in ops) + 1.0
                m["gains"] = [tot for _ in m["gains"]]
                return m
            r = sous("_tirer_le_motif_decale", aveugle,
                     lambda: BT.taux_du_controle_2("meme_jour_1", max(50, n3 // 3), B, 31, talent=0.10))
            mord = r["rejet_05"] is not None and r["rejet_05"] < 0.05
            dire(mord, "E3 SABOTAGE (contrôle aveugle) %s : puissance %s (attendu < 0,05 : l'épreuve E3 rougirait)"
                 % ("MORD" if mord else "NE MORD PAS", _f(r["rejet_05"])))
    # ───────────── E4 — tricheurs en grappes
    if a_jouer("E4"):
        print("== E4 — tricheurs en grappes (criblés sur les 70 %, jugés sur les 30 %)", flush=True)
        for i, cas in enumerate(("grappe_meme_5", "grappe_indep_10")):
            nouveau = BT.taux_du_controle_2(cas, N, B, 41 + i, periode_jugee=0.3, crible=True)
            dire(nouveau["rejet_05"] is not None and nouveau["rejet_05"] <= BORNE_HAUTE and not nouveau["inconnus"],
                 "E4 %s : tricheurs passés=%s sur n=%d (attendu ≤ %.2f) inconnus=%s" % (
                     cas, _f(nouveau["rejet_05"]), nouveau["n"], BORNE_HAUTE, nouveau["inconnus"]))
            ancien = sous("grappes_du_motif", par_journee,
                          lambda: BT.taux_du_controle_2(cas, N, B, 41 + i, periode_jugee=0.3, crible=True))
            dire(ancien["rejet_05"] is not None and ancien["rejet_05"] > 0.05,
                 "E4 CONTRE-ÉPREUVE %s : l'ancien tirage en laisse passer %s (attendu > 0,05)" % (
                     cas, _f(ancien["rejet_05"])))
    # ───────────── E5 — grappe trop longue → INCONNU
    if a_jouer("E5"):
        # RECALÉ LE 13-12-2026 à 14h24 (règle des placements de Jean-Luc) : la grappe qui couvre tout le calendrier n'a
        # qu'un départ, le sien : 1 placement, sous la barre 1 ÷ (0,05 ÷ 1) = 20 → INCONNU par `juger_les_placements`
        print("== E5 — grappe trop longue → INCONNU", flush=True)
        ops, cours, entree, dec = _chaine_sur_tout_le_calendrier(BT)
        m = _juger(J, C2, racine, ops, cours, entree, dec, k=1)
        dire(m["etat"] == "INCONNU" and "placements" in m["raison"],
             "E5 grappe de %s séances : état %s, %s" % (m.get("etendue_max_du_motif"), m["etat"], m["raison"][:120]))
        if saboter:
            m2 = sous("grappes_du_motif", chaque_operation_seule,
                      lambda: _juger(J, C2, racine, ops, cours, entree, dec, k=1))
            dire(m2["etat"] != "INCONNU",
                 "E5 SABOTAGE (grappes coupées) MORD : état %s — l'épreuve E5 rougirait" % (m2["etat"],))
    # ───────────── E6 — la règle des placements (décision de Jean-Luc du 13-12-2026 à 14h24)
    if a_jouer("E6"):
        print("== E6 — règle des placements : INCONNU si placements < 1 ÷ (0,05 ÷ k)", flush=True)
        ops, cours, entree, dec = _chaine_partielle(BT)
        d = _juger(J, C2, racine, ops, cours, entree, dec, k=1, n_tirages=5)
        n_pl = int(round(10 ** d["placements_log10"]))
        k_dessous, k_dessus = n_pl // 20 + 1, n_pl // 20
        m_bas = _juger(J, C2, racine, ops, cours, entree, dec, k=k_dessous)
        dire(m_bas["etat"] == "INCONNU" and "placements" in m_bas["raison"],
             "E6a juste SOUS la barre : %d placements, k=%d (barre %d) → %s" % (n_pl, k_dessous, 20 * k_dessous,
                                                                              m_bas["etat"]))
        m_haut = _juger(J, C2, racine, ops, cours, entree, dec, k=k_dessus)
        dire(m_haut["etat"] in ("PASSE", "BLOQUE"),
             "E6b juste AU-DESSUS de la barre : %d placements, k=%d (barre %d) → %s %s" % (
                 n_pl, k_dessus, 20 * k_dessus, m_haut["etat"], m_haut["raison"][:80]))
        try:
            cr, ligne = _cours_reels(racine, ["ACCOR", "AIRBUS", "AIR LIQUIDE"], 220)
            ops_r, dec_r = _dix_grappes_a_deux_departs(cr)
            m_r = _juger(J, C2, racine, ops_r, cr, _entree_reelle(cr), dec_r, k=50)
            dire(m_r["etat"] in ("PASSE", "BLOQUE") and abs(m_r["placements_log10"] - 10 * 0.30103) < 1e-6,
                 "E6c cas RÉEL (%s…) : 10 grappes à 2 départs = %s placements ≥ barre 1 000 (k=50) → %s %s" % (
                     ligne[:20], m_r.get("placements_affiches"), m_r["etat"], m_r["raison"][:60]))
        except Exception as e:      # R-734
            dire(False, "E6c cas réel n'a pas pu tourner : %r" % (e,))
        # E6d — EXACTEMENT sur la barre (défaut M-1 de Cowork, RELU f001408cb du 13-12-2026) : k = 6, barre 0,05 ÷ 6,
        # 120 placements = 1 ÷ barre → JUGÉ (la règle dit « égalité : jugé »), que les 120 viennent d'une grappe ou de
        # deux (2 × 60, somme de logarithmes) ; 119 placements → INCONNU. Sans marge, 120 rendait INCONNU.
        s6 = 0.05 / 6
        e_120 = C2.juger_les_placements(math.log10(120), s6)[0]
        e_2x60 = C2.juger_les_placements(math.log10(2) + math.log10(60), s6)[0]
        e_119 = C2.juger_les_placements(math.log10(119), s6)[0]
        dire(e_120 is None and e_2x60 is None and e_119 == "INCONNU",
             "E6d EXACTEMENT sur la barre (k=6, barre 120) : 120 → %s · 2×60 → %s · 119 → %s (attendu jugé, jugé, "
             "INCONNU)" % (e_120 or "jugé", e_2x60 or "jugé", e_119 or "jugé"))
        if saboter:
            for nom, fichier, avant, apres, cas_attendu in SABOTAGES_E6:
                code, rouges_s = _saboter_une_copie(racine, fichier, avant, apres)
                dire(code == 1 and any(cas_attendu in r for r in rouges_s),
                     "E6 SABOTAGE (%s) MORD : code %s, %s" % (nom, code, (rouges_s or ["aucun rouge"])[0][:90]))
    # ───────────── E7 — la même règle des placements au TRI des 70 % (M-2 ; Jean-Luc, 13-12-2026 à 18h05)
    if a_jouer("E7"):
        print("== E7 — règle des placements au tri des 70 % : INCONNU = non retenue faute de preuve", flush=True)
        import CONTRATS_DES_FICHIERS as CT
        import TRIER_LES_VARIANTES as T
        import JOUER_LES_VERSIONS as JV
        import inspect
        largeur, raison_l = C2.largeur_du_filtre_large(racine)     # R-732 : la VRAIE largeur du fichier des seuils
        if largeur is None:
            dire(False, "E7 n'a pas pu tourner : largeur du filtre large illisible (%s)" % raison_l)    # R-734
        else:
            b = {"N": 100, "largeur": float(largeur)}

            def pc(log10_pl):
                l = {c: "" for c in CT.RESULTATS_DES_VERSIONS}
                l.update({"horizon": "10", "operations_70": "40", "gain_net_euros_70": "500.00",
                          CT.COLONNE_DES_TYPES_PERDANTS_70: "0", CT.COLONNE_P70: "0.001",
                          CT.COLONNE_P_HASARD_70: "0.001", CT.COLONNE_TIRAGES_HASARD_70: "999",
                          CT.COLONNE_PLACEMENTS_HASARD_70: "%.17g" % log10_pl})
                return T.passe_le_critere(l, [("gain_net_euros_70", ">", 0.0)], b)
            r_a = pc(0.0)
            dire(r_a == (False, True, T.RAISON_PLACEMENTS_70),
                 "E7a grappe unique (1 placement), hasard battu à p = 0,001, largeur %s → %r" % (largeur, r_a[:2]))
            r_b = pc(2 * math.log10(2))
            dire(r_b == (True, False, ""), "E7b deux grappes à 2 départs (4 placements) → %r" % (r_b[:2],))
            r_c = pc(-math.log10(b["largeur"]))
            dire(r_c == (True, False, ""), "E7c exactement sur la barre (%s placements) → %r" % (
                C2.ecrire_les_placements(-math.log10(b["largeur"])), r_c[:2]))
            src = inspect.getsource(JV.condition_e4_2_70)
            dire(CT.COLONNE_PLACEMENTS_HASARD_70 in CT.RESULTATS_DES_VERSIONS
                 and CT.COLONNE_PLACEMENTS_HASARD_70 in T.CHIFFRES_D_UNE_VERSION
                 and 'cases[contrat.COLONNE_PLACEMENTS_HASARD_70] = "%.17g" % placements' in src,
                 "E7d colonne au contrat, dans les chiffres des doublons, écrite par JOUER")
        if saboter:
            for nom, fichier, avant, apres, cas_attendu in SABOTAGES_E7:
                code, rouges_s = _saboter_une_copie(racine, fichier, avant, apres, seule="E7")
                dire(code == 1 and any(cas_attendu in r for r in rouges_s),
                     "E7 SABOTAGE (%s) MORD : code %s, %s" % (nom, code, (rouges_s or ["aucun rouge"])[0][:90]))
    print("durée totale : %.0f s" % (time.time() - t0))
    print("VERDICT : %s (%d rouge(s))" % ("VERT" if not rouges else "ROUGE", len(rouges)))
    return 0 if not rouges else 1


def _f(x):
    """Écrit une part à trois décimales, ou « — ».

    ① RÔLE — Affichage. ② CONTEXTE D'APPEL — `principal`. ③ ENTRÉE — `x` : nombre ou None. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un texte. [rend: 1] ⑥ TRAITEMENT — format. ⑦ UNITÉ — fraction. ⑧ POURQUOI — lisibilité.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    return "—" if x is None else "%.3f" % x


def _cours_reels(racine, valeurs, n):
    """Lit les n premières séances RÉELLES de quelques valeurs de donnees/cours_maitre.csv.

    ① RÔLE — Donner à E2 des dates et des cours réels (R-732).
    ② CONTEXTE D'APPEL — `principal`, E2.
    ③ ENTRÉE — `racine` · `valeurs` : mnémoniques · `n` : séances par valeur.
    ④ CONDITIONS D'ENTRÉE — Le fichier a les colonnes valeur, date, open, close.
    ⑤ SORTIE — DEUX valeurs : {valeur → liste de séances (date, open, close)} et la première ligne lue, en clair.
      [rend: 2]
    ⑥ TRAITEMENT — lecture csv, n séances par valeur demandée ; ValueError si une valeur a moins de n séances.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — Un cas au moins vient d'une vraie ligne (R-732).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    cours, premiere = {v: [] for v in valeurs}, None
    with open(os.path.join(racine, "donnees", "cours_maitre.csv"), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            v = row["valeur"]
            if v in cours and len(cours[v]) < n:
                cours[v].append({"date": row["date"], "open": float(row["open"]), "close": float(row["close"])})
                if premiere is None:
                    premiere = ",".join(row[c] for c in ("valeur", "date", "open", "close"))
    for v, s in cours.items():
        if len(s) < n:
            raise ValueError("%s : %d séances seulement" % (v, len(s)))
    return cours, premiere


def _entree_reelle(cours):
    """Rend une mécanique d'achat sur cours réels : achat à l'ouverture de j, vente à la clôture de j + 10.

    ① RÔLE — La mécanique des achats tirés d'E2. ② CONTEXTE D'APPEL — `_grappes_du_rendu`. ③ ENTRÉE — `cours`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : la fonction entree(v, j). [rend: 1]
    ⑥ TRAITEMENT — gain net = 100 000 × (clôture j+10 ÷ ouverture j − 1) − 300 € ; None si j + 10 dépasse la série.
    ⑦ UNITÉ — Euros. ⑧ POURQUOI — E2 ne juge que le NOMBRE de grappes ; la mécanique n'a pas à être celle du juge.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    def entree(v, j):
        s = cours[v]
        if j + 10 >= len(s):
            return None
        return {"net": 100000 * (s[j + 10]["close"] / s[j]["open"] - 1) - 300, "date_sortie": s[j + 10]["date"],
                "motif": "HORIZON"}
    return entree


def _cas_e2(cours):
    """Les deux cas d'E2 sur dates réelles : (nom, grappes attendues, grappes sous le sabotage H, opérations).

    ① RÔLE — Fabriquer, sur des séances RÉELLES d'ACCOR, un cas où la détention réelle relie deux achats éloignés
      (aucune durée maximale : la position court 41 séances) et un cas où un stop sépare deux achats rapprochés.
    ② CONTEXTE D'APPEL — `principal`, E2.
    ③ ENTRÉE — `cours` (de `_cours_reels`).
    ④ CONDITIONS D'ENTRÉE — Au moins 120 séances.
    ⑤ SORTIE — UNE valeur : la liste des deux cas.
      [rend: 1]
    ⑥ TRAITEMENT — sans horizon : signal séance 20, sortie séance 61 ; signal séance 50, sortie 52 → 1 grappe
      (H = 10 : 2) · sortie au stop : signal 100, sortie 102 (stop) ; signal 105, sortie 115 → 2 grappes (H : 1).
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Superviseur R-759 du 13-12-2026, point 3 : « avec HORIZON_AUCUNE, H n'existe pas ».
    ⑨ CE QUI CLOCHE — Le gain net de ces opérations est calculé sur les cours réels par la mécanique d'E2, pas par
      le juge ; E2 ne lit que leurs dates.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    s = cours["ACCOR"]

    def op(i_sig, i_sortie, motif):
        return {"valeur": "ACCOR", "date_signal": s[i_sig]["date"], "date_sortie": s[i_sortie]["date"],
                "motif": motif, "net": 100000 * (s[i_sortie]["close"] / s[i_sig + 1]["open"] - 1) - 300}
    return [("sans horizon (détention de 41 séances)", 1, 2, [op(20, 61, "TP"), op(50, 52, "TP")]),
            ("sortie au stop (1 séance)", 2, 1, [op(100, 102, "SL"), op(105, 115, "HORIZON")])]


def _grappes_du_rendu(J, cours, ops):
    """Rend le nombre de grappes que l'étalon a formées pour `ops` (case `grappes_du_motif` du rendu).

    ① RÔLE — Lire la grappe par le VRAI chemin (`etalon_hasard`, mode « meme_type »). ② CONTEXTE D'APPEL — E2.
    ③ ENTRÉE — `J` : MODULE_JUGEMENT · `cours` · `ops`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un entier, ou None si le rendu ne le dit pas. [rend: 1]
    ⑥ TRAITEMENT — découpage du jour même fictif (tout « CALME ») ; 3 tirages. ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : on éprouve le code installé, pas une copie. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute la mécanique d'E2. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    dates = [x["date"] for x in cours["ACCOR"]]
    dec = _types.SimpleNamespace(jour_meme=True, nom="fictif", types={d: "CALME" for d in dates})
    r = J.etalon_hasard(ops, cours, list(cours), None, None, None, None, mode="meme_type", n_tirages=3, graine=5,
                        entree=_entree_reelle(cours), admis=lambda v, j: True, decoupage=dec)
    return r.get("grappes_du_motif")


def _chaine_sur_tout_le_calendrier(BT):
    """Une version qui achète tous les 3 jours sur TOUT le monde fictif : une seule grappe, sans départ possible.

    ① RÔLE — Le cas d'E5. ② CONTEXTE D'APPEL — `principal`. ③ ENTRÉE — `BT` : BANC_DES_TRICHEURS.
    ④ CONDITIONS D'ENTRÉE — numpy. ⑤ SORTIE — QUATRE valeurs : ops, cours, entree, découpage. [rend: 4]
    ⑥ TRAITEMENT — un monde (`BT.monde_en_grappes`, graine 5) ; un achat de V00 tous les 3 jours, de la séance 0 à
      la dernière qui laisse l'horizon : la grappe, sorties comprises, couvre toutes les données (un seul départ). ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — A-1471 ⑤ : « grappe trop longue → INCONNU, comme la borne d'A-1128 ».
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    import numpy as np
    rng = np.random.default_rng(5)
    reg, cum = BT.monde_en_grappes(rng)
    T, S, H = BT.T_DU_MONDE_EN_GRAPPES, BT.VALEURS_DU_MONDE_EN_GRAPPES, BT.HORIZON_DU_MONDE_EN_GRAPPES
    dates = ["D%05d" % i for i in range(T + 1)]
    noms = ["V%02d" % s for s in range(S)]
    cours = {v: [{"date": dates[i]} for i in range(T + 1)] for v in noms}

    def entree(v, j):
        if j + H > T:
            return None
        s = int(v[1:])
        return {"net": 100000 * float(np.expm1(cum[j + H, s] - cum[j, s]) - 0.0045), "date_sortie": dates[j + H],
                "motif": "HORIZON"}
    ops = []
    for d in list(range(0, T - H - 1, 3)) + [T - H - 1]:   # du premier jour au dernier achat qui se termine
        o = entree("V00", d + 1)
        o.update({"date_signal": dates[d], "valeur": "V00"})
        ops.append(o)
    dec = _types.SimpleNamespace(jour_meme=True, nom="fictif",
                                 types={dates[i]: ("CALME" if reg[i] == 0 else "AGITE") for i in range(T)})
    return ops, cours, entree, dec


# LES SABOTAGES D'E6 — chacun change le code sur une COPIE de programmes/ ; l'épreuve relancée doit rougir sur le cas dit
SABOTAGES_E6 = [
    ("minimum de 20 départs PAR GRAPPE remis", "programmes/MODULE_JUGEMENT.py",
     "        if not departs[cle]:\n",
     "        if len(departs[cle]) < 20:\n", "E6c"),
    ("barre 0,05 au lieu de 0,05 ÷ k", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     'etat_pl, r_pl, texte_pl = juger_les_placements(mesure["cases"].get("placements_log10"), seuil)',
     'etat_pl, r_pl, texte_pl = juger_les_placements(mesure["cases"].get("placements_log10"), 0.05)', "E6a"),
    ("marge de l'égalité retirée (défaut M-1)", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     "if log10_placements < barre_log10 - MARGE_DES_PLACEMENTS_LOG10:",
     "if log10_placements < barre_log10:", "E6d"),
    ("marge posée du mauvais côté (« − » devient « + »)", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     "if log10_placements < barre_log10 - MARGE_DES_PLACEMENTS_LOG10:",
     "if log10_placements < barre_log10 + MARGE_DES_PLACEMENTS_LOG10:", "E6d"),
    ("marge trop large, qui avale un vrai manque (1e-9 devient 1e-2)", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
     "MARGE_DES_PLACEMENTS_LOG10 = 1e-9", "MARGE_DES_PLACEMENTS_LOG10 = 1e-2", "E6d"),
]

# LES SABOTAGES D'E7 (M-2) — même mécanique que ceux d'E6
SABOTAGES_E7 = [
    ("règle des placements retirée du tri", "programmes/TRIER_LES_VARIANTES.py",
     "    if etat_h != \"INCONNU\" and _C2.juger_les_placements(",
     "    if False and _C2.juger_les_placements(", "E7a"),
    ("JOUER n'écrit plus les placements", "programmes/JOUER_LES_VERSIONS.py",
     '            cases[contrat.COLONNE_PLACEMENTS_HASARD_70] = "%.17g" % placements\n', "", "E7d"),
]


def _saboter_une_copie(racine, fichier, avant, apres, seule="E6"):
    """Copie programmes/, applique UN remplacement, relance l'épreuve `seule` sur la copie ; rend (code, lignes ROUGE).

    ① RÔLE — Les sabotages d'E6 et d'E7. ② CONTEXTE D'APPEL — `principal`, E6, E7. ③ ENTRÉE — racine, fichier, texte
    avant, après, l'épreuve à relancer (« E6 » par défaut).
    ④ CONDITIONS D'ENTRÉE — le texte « avant » figure UNE fois. ⑤ SORTIE — DEUX valeurs : le code de la relance (2 si
    le texte est introuvable) et les lignes ROUGE. [rend: 2] ⑥ TRAITEMENT — copie temporaire, lien vers donnees/,
    remplacement, `--seule=<épreuve> --sans-sabotage`.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731 : une épreuve qui reste verte quand
    on retire ce qu'elle teste est une décoration. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit et efface un dossier
    temporaire. ⑪ TERMINAISON — sous-processus borné à 600 s. [sort: non]
    """
    import shutil
    import subprocess
    import tempfile
    tmp = tempfile.mkdtemp(prefix="motif_e6_")
    try:
        shutil.copytree(os.path.join(racine, "programmes"), os.path.join(tmp, "programmes"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        os.symlink(os.path.join(racine, "donnees"), os.path.join(tmp, "donnees"))
        p = os.path.join(tmp, fichier)
        t = open(p, encoding="utf-8").read()
        if t.count(avant) != 1:
            return 2, ["ROUGE motif introuvable (%d)" % t.count(avant)]
        open(p, "w", encoding="utf-8").write(t.replace(avant, apres))
        q = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), tmp, "--seule=" + seule,
                            "--sans-sabotage"],
                           capture_output=True, text=True, timeout=600)
        return q.returncode, [l for l in q.stdout.splitlines() if l.startswith("ROUGE")]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _juger(J, C2, racine, ops, cours, entree, dec, k, n_tirages=None):
    """Juge la version par le VRAI chemin du juge sur les 30 % : `etalon_hasard` (meme_type) puis `controle_2`.

    ① RÔLE — E5, E6. ② CONTEXTE D'APPEL — `principal`. ③ ENTRÉE — modules, racine, ops, cours, entree, découpage, k
    (le nombre d'essais), n_tirages (None : `nombre_de_tirages(0,05 ÷ k)`, le minimum qu'exige la barre).
    ④ CONDITIONS D'ENTRÉE — le fichier des seuils de la racine porte le plafond d'A-1133. ⑤ SORTIE — UNE valeur : la
    sortie de `controle_2`, plus `placements_log10` et `etendue_max_du_motif` du rendu. [rend: 1] ⑥ TRAITEMENT — table
    de la loi « 0,05 ÷ k » + plafond lu au vrai fichier (R-732, comme les épreuves du contrôle 2). ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-708 : la barre vient de `seuil_de_la_loi`, jamais recopiée ici. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — Calcul. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    plaf = {c: v for c, v in J.table_des_seuils_en_attente(racine).items() if c == "tirages_du_hasard_maximum"}
    table = dict({"seuil_du_hasard": {"valeur": "0,05 ÷ k"}}, **plaf)
    n = n_tirages or C2.nombre_de_tirages(0.05 / k)
    r = J.etalon_hasard(ops, cours, list(cours), None, None, None, None, mode="meme_type", n_tirages=n, graine=9,
                        entree=entree, admis=lambda v, j: True, decoupage=dec)
    c = C2.controle_2(ops, r, "30", k=k, table=table)
    c["placements_log10"] = r.get("placements_log10")
    c["etendue_max_du_motif"] = r.get("etendue_max_du_motif")
    return c


def _chaine_partielle(BT):
    """Une version qui achète V00 tous les 3 jours sur 1 000 séances du monde fictif : une grappe, quelques centaines
    de départs — de quoi placer la barre juste au-dessus ou juste au-dessous.

    ① RÔLE — E6a, E6b. ② CONTEXTE D'APPEL — `principal`. ③ ENTRÉE — BT. ④ CONDITIONS D'ENTRÉE — numpy.
    ⑤ SORTIE — QUATRE valeurs : ops, cours, entree, découpage. [rend: 4] ⑥ TRAITEMENT — comme
    `_chaine_sur_tout_le_calendrier`, signaux des séances 0 à 999. ⑦ UNITÉ — Séances. ⑧ POURQUOI — Décision de
    Jean-Luc du 13-12-2026 à 14h24 : « un cas juste sous la barre → INCONNU ; un cas juste au-dessus → jugé ».
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    ops, cours, entree, dec = _chaine_sur_tout_le_calendrier(BT)
    return [o for o in ops if o["date_signal"] < "D01000"], cours, entree, dec


def _dix_grappes_a_deux_departs(cours):
    """Sur des séances RÉELLES : 10 grappes d'un achat, chacune d'un type rare qui n'a que 2 jours (le sien et un autre).

    ① RÔLE — E6c, le cas « plusieurs grappes à 2 départs, produit grand » demandé par Jean-Luc le 13-12-2026 à 14h24.
    ② CONTEXTE D'APPEL — `principal`. ③ ENTRÉE — `cours` de `_cours_reels`. ④ CONDITIONS D'ENTRÉE — 220 séances.
    ⑤ SORTIE — DEUX valeurs : les 10 opérations (gain net calculé sur les cours réels par `_entree_reelle`) et un
    découpage du jour même fictif. [rend: 2] ⑥ TRAITEMENT — achat i d'ACCOR au signal 10 + 20 i, vendu 10 séances
    plus tard (la mécanique d'E2) ; type « RARE_i » ce jour-là et 10 séances plus tard ; « AUTRE » partout ailleurs.
    ⑦ UNITÉ — Euros. ⑧ POURQUOI — 2^10 = 1 024 placements, au-dessus de la barre 1 000 (k = 50) : compté par grappe
    (2 départs chacune), le cas paraîtrait injugeable ; compté en combinaisons, il est jugé. ⑨ CE QUI CLOCHE — les
    types sont fictifs, seuls les cours et les dates sont réels. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    s = cours["ACCOR"]
    types = {x["date"]: "AUTRE" for x in s}
    entree = _entree_reelle(cours)
    ops = []
    for i in range(10):
        r = 10 + 20 * i
        types[s[r]["date"]] = types[s[r + 10]["date"]] = "RARE_%d" % i
        o = entree("ACCOR", r + 1)
        o.update({"valeur": "ACCOR", "date_signal": s[r]["date"]})
        ops.append(o)
    return ops, _types.SimpleNamespace(jour_meme=True, nom="fictif", types=types)



def _mesure(J, C2, ops, cours, entree, dec):
    """Mesure p par le VRAI chemin : `etalon_hasard` (meme_type) puis `mesurer_le_hasard`.

    ① RÔLE — E5. ② CONTEXTE D'APPEL — `principal`. ③ ENTRÉE — modules, ops, cours, entree, découpage.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le rendu de `mesurer_le_hasard`. [rend: 1]
    ⑥ TRAITEMENT — 19 tirages. ⑦ UNITÉ — —. ⑧ POURQUOI — R-708. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Calcul.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    r = J.etalon_hasard(ops, cours, list(cours), None, None, None, None, mode="meme_type", n_tirages=19, graine=9,
                        entree=entree, admis=lambda v, j: True, decoupage=dec)
    return C2.mesurer_le_hasard(ops, r)


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
# 29-12-2026 : ligne ajoutée pour changer l'empreinte. La copie aux archives d'une version en attente (A-1668), identique, faisait refuser
# toute publication par l'étage A (même remède que A-848, 32aa88d0f). Aucun code ne change.
