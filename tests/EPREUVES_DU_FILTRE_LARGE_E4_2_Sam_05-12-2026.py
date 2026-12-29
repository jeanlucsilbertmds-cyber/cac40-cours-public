#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DU FILTRE LARGE D'E4-2 — Sam 05-12-2026 (Paris), lot E4-2 (essai-e42). SIMULATION UNIQUEMENT.

LE SENS EN TÊTE — La ligne E4-2 de la grille R-505 v2 (« gain net et pas de justesse : p70 < 1/N, et meilleur que le
jour au hasard avec un filtre LARGE ») se branche AU TRI : JOUER_LES_VERSIONS écrit deux PROBABILITÉS par version
(p70 et p_hasard_70), TRIER_LES_VARIANTES les compare à 1/N et à la largeur lue aux seuils en attente (A-1301,
décision de Jean-Luc du 05-12-2026 vers 01h05 ; A-1305, sept conditions du superviseur R-759). Ces épreuves vérifient
les dix propriétés exigées par le superviseur (E1 à E10, /home/claude/PLAN_R505/preuves/SUPERVISEUR_E4_2.md, §5) ;
chaque propriété est SABOTÉE sur une copie (le programme fausse une copie du code et exige que l'épreuve rougisse) :
une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration.

USAGE : python3 -B tests/EPREUVES_DU_FILTRE_LARGE_E4_2_Sam_05-12-2026.py <racine> [--sans-sabotage]
RECALÉES LE 28-12-2026 (A-1668) : le jour au hasard ne se tire plus, il se compare à météo égale. E1 ne confronte plus un témoin figé de
  l'ancien tirage (rangé dans archives/) : chaque état attendu est recalculé ici, à la main. E2b, E2f à E2h, E3b, E3d et M1 suivent le nouveau
  calcul ; la case des tirages porte un mot, celle des placements reste vide.
CODE : 0 si tout est vert et chaque sabotage rougit ; 1 sinon ; 2 si l'épreuve n'a pas pu tourner (R-734).

① RÔLE — Éprouver la scission de `controle_2`, la mécanique unique du tirage, le branchement dans JOUER et TRIER, la
  ligne de seuil, la liste des fichiers du juge, le banc (« aucun », forte dérive) et le programme de la règle ; et
  (P1 à P6, lot essai-largeur du 05-12-2026, superviseur R-759 du 05-12-2026 à 03h58, §3) l'écrivain de la largeur
  d'ESSAI `poser_une_largeur_d_essai` (refus par liens, dépôt commun, ligne ; valeur hors des candidates), le contrôle
  `largeur_d_essai_presente` et l'absence de tout appel de l'écrivain dans programmes/ (analyse ast) ; et (lot C9a, 05-12-2026 ;
  RELU de Cowork 949295b93, superviseur R-759 SUPERVISEUR_C9.md) : E2d-E2f le nombre de tirages (C9-22), E3c-E3d la borne
  frontière/embargo de la période des tirages (C9-24), M1 la règle d'achat de la mécanique du tirage avec une lecture de
  composition (C9-23, mécanique aussi employée par le juge pour les 30 %), P7 les cas A, C, D, H de l'attaque de Cowork
  et la déclaration jetable (C9-20), P8 la garde de TRIER (largeur d'essai hors racine jetable), P9
  `largeur_pour_une_epreuve` (SC-1), E11 un essai qui ne rejoue pas les versions d'un autre essai de l'idée (C9-21,
  option 2 d'A-1309). Toutes ces épreuves partent de l'état « EN ATTENTE » qu'elles ÉCRIVENT dans leur copie
  (`_poser_la_valeur`) : elles restent justes après `--fixer-la-largeur` (SC-1).
② CONTEXTE D'APPEL — À la main (local, < 2 min) ; sur GitHub par tests/LANCEMENT_DES_EPREUVES.json.
③ ENTRÉE — La racine d'un dépôt ou d'une copie ; les options.
④ CONDITIONS D'ENTRÉE — Sous la racine : programmes/, donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv ;
  numpy (banc).
⑤ SORTIE — Le code ; à l'écran une ligne par épreuve et par sabotage, un verdict.
  [rend: 1]
⑥ TRAITEMENT — ① les épreuves E1 à E10 sur des jeux fabriqués · ② chaque sabotage sur une copie temporaire de
  programmes/ (et des seuils), dans un sous-processus, qui doit rougir.
⑦ UNITÉ — Gains en EUROS ; p et barres des probabilités.
⑧ POURQUOI — R-731 (boucle d'épreuves), R-732 (un cas réel : E4 rejoue le refus RÉEL du regard unique mesuré par le
  superviseur, M0), R-734 (un contrôle qui n'a pas pu tourner ne rend jamais 0).
⑨ CE QUI CLOCHE — ① E2 et E3 éprouvent `condition_e4_2_70` sur un monde fabriqué, pas JOUER entier sur les 20 ans
  (long : GitHub, RG et lots). ①bis M1 éprouve la mécanique du tirage avec UNE lecture fabriquée (« composition »,
  « passages ») : la lecture réelle du lecteur unique porte d'autres clés, non lues par `achat_admis`. ② E8 joue deux idées réduites du banc (monde de 600 séances) : il éprouve la colonne
  « aucun » et la forte dérive sur un petit monde, pas la valeur de la dérive retenue.
⑩ EFFET — Écrit et efface des dossiers temporaires.
⑪ TERMINAISON — Rend la main ; chaque sous-processus est borné à 300 s.
  [sort: oui]
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

ECHECS = []


def ok(nom, cond, detail=""):
    """Note une épreuve. ①affiche ②épreuves ③nom, condition, détail ④— ⑤aucune ⑥ajoute aux échecs si faux ⑦—
    ⑧trace ⑨— ⑩écrit à l'écran ⑪rend la main. [rend: 0] [sort: non]"""
    print(("VERT  " if cond else "ROUGE ") + nom + ((" — " + str(detail)) if detail else ""))
    if not cond:
        ECHECS.append(nom)


def _modules(racine):
    """Importe les modules de la racine. ①importer ②épreuves ③racine ④programmes/ ⑤un dictionnaire ⑥sys.path
    ⑦— ⑧les sabotages travaillent sur une copie ⑨— ⑩modifie sys.path ⑪rend. [rend: 1] [sort: non]"""
    p = os.path.join(racine, "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    import MODULE_JUGEMENT as J
    import MODULE_QUAND_JOUER as QJ
    import MODULE_CONTROLE_2_DU_HASARD as C
    return {"J": J, "QJ": QJ, "C": C}


def _monde(M, racine, derive=0.06, debut=None, talent=0.3):
    """Un petit monde fictif du banc et une version jouée. ①fabriquer ②E2, E3, E4, E10 ③modules, racine, dérive, début
    ④— ⑤un dictionnaire ⑥monde réduit (900 séances, 6 valeurs), signaux θ = 0,3, frontière, découpage du jour même
    ⑦— ⑧des opérations RÉELLES du juge (`jouer_une_entree`, toutes les cases) sur des cours fictifs ⑨— ⑩modifie
    temporairement les réglages du banc ⑪rend. [rend: 1] [sort: non]"""
    B = M["B"]
    av = (B.N_SEANCES, B.N_VALEURS, B.SIGNAUX_PAR_VALEUR, B.DEBUT_FICTIF)
    B.N_SEANCES, B.N_VALEURS, B.SIGNAUX_PAR_VALEUR = 900, 6, 40
    if debut is not None:
        B.DEBUT_FICTIF = debut
    try:
        monde = B.fabriquer_le_monde(7, derive)
        sig = B.fabriquer_les_signaux(monde, 8, talent)
    finally:
        B.N_SEANCES, B.N_VALEURS, B.SIGNAUX_PAR_VALEUR, B.DEBUT_FICTIF = av
    MB = M["MB"]
    reg = MB["D"].lire_les_reglages(racine)
    dec = M["QJ"].decoupage_du_jour_meme(monde["indice"], reg["fenetre_de_volatilite"], reg["centile_d_agitation"])
    dates = monde["dates"]
    fr = M["J"].frontiere_de_la_fiche({}, dates, None)
    return {"monde": monde, "sig": sig, "dec": dec, "dates": dates, "fr": fr, "MP": MB["MP"], "JS": MB["JS"]}


def _ops_brutes(w, tp, sl, h):
    """Les opérations BRUTES (gain frais et taxe, comme `jouer` les rend) d'une version. ①jouer ②E2, E3 ③monde,
    réglages ④— ⑤liste ⑥`jouer_une_entree` par signal admis ⑦euros ⑧le cas de JOUER ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    JS, cours, dates = w["JS"], w["monde"]["cours"], w["dates"]
    ops = []
    for (v, j) in w["sig"]["A"]:
        if JS.achat_admis(v, cours[v], j, None):
            o = JS.jouer_une_entree(v, cours[v], j, tp, sl, h, w["MP"], None, None, seances=dates)
            if o is not None:
                ops.append(dict(o, valeur=v, date_signal=dates[j - 1]))
    return ops


def _rendu(n, p=0.1, **k):
    """①un rendu à météo égale ②E1 ③opérations comparées, p, cases changées ④— ⑤le dictionnaire ⑥— ⑦— ⑧vérité connue ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    meteo = {"p": p, "operations_comparees": n, "impossible": "", "ne_prouve_rien": "", "historique_du_reglage": True}
    meteo.update({c: k.pop(c) for c in list(k) if c in meteo})
    return dict({"mode": "meme_type", "n_tirages": 0, "signaux_sans_type": [], "signaux_absents_du_decoupage": [], "a_meteo_egale": meteo}, **k)


def e1(M, racine):
    """E1 — `controle_2` = `mesurer_le_hasard` + `juger_la_barre` : chaque garde, chaque barre, contre une règle écrite ICI.
    ①éprouver ②main ③modules, racine ④— ⑤aucune ⑥E1a : 5 probabilités × 9 largeurs et 5 × 4 valeurs de k, l'état attendu vient de l'inégalité
    p < barre calculée ici ; E1c : chaque garde rend INCONNU et sa raison ; E1b : p = barre ne passe pas ⑦— ⑧condition ① du superviseur du
    05-12-2026 ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    C = M["C"]
    ops = [{"date_signal": "2024-01-0%d" % i, "net": 1.0} for i in range(1, 7)]
    table, faux = {"seuil_du_hasard": {"valeur": "0,05 ÷ k"}}, []
    probas = (0.0, 0.0049, 0.005, 0.05, 0.4)
    for p in probas:
        for L in (None, 0.005, 0.01, 0.05, 0.10, 0.20, 0.30, 0.50, 1.0):
            c = C.controle_2(ops, _rendu(6, p), "70", largeur=L, raison_largeur="raison fournie")
            attendu = ("INCONNU", None, "raison fournie") if L is None else ("PASSE" if p < L else "BLOQUE", p, "")
            if (c["etat"], c["valeur"], c["raison"]) != attendu or c["seuil"] != L or c["operations_de_la_version"] != 6:
                faux.append((p, L, c["etat"]))
        for k in (1, 3, 10, None):
            c = C.controle_2(ops, _rendu(6, p), "30", k=k, table=table)
            if c["etat"] != ("INCONNU" if k is None else "PASSE" if p * k < 0.05 else "BLOQUE"):
                faux.append((p, "k", k, c["etat"]))
    ok("E1a controle_2 : 45 cas à 70 % et 20 cas à 30 %, l'état est celui de p < barre calculé ici", not faux, faux[:3])
    gardes = {"aucune opération": ([], _rendu(0), "aucune opération"), "rendu absent": (ops, None, "météo égale"), "rendu vide": (ops, {}, "météo égale"),
              "tirage au sort": (ops, {"mode": "meme_type", "n_tirages": 199, "gains_des_tirages": [0.0] * 199, "signaux_sans_type": [],
                                       "signaux_absents_du_decoupage": []}, "tirage au sort"),
              "jour absent": (ops, _rendu(6, signaux_absents_du_decoupage=["2024-01-02"]), "A-1118"),
              "sans la liste des jours sans type": (ops, _rendu(6, signaux_sans_type=None), "A-1117"),
              "sans la liste des jours absents": (ops, _rendu(6, signaux_absents_du_decoupage=None), "A-1118"),
              "tous sans type": (ops, _rendu(6, signaux_sans_type=[o["date_signal"] for o in ops]), "aucune opération"),
              "calcul impossible": (ops, _rendu(6, impossible="19 achats"), "19 achats"), "autre liste": (ops, _rendu(5), "5 opérations comparées sur 6"),
              "ne prouve rien": (ops, _rendu(6, 1e-9, ne_prouve_rien="prix fixé"), "prix fixé"),
              "p illisible": (ops, _rendu(6, float("nan")), "nan"), "p absente": (ops, _rendu(6, None), "None")}
    vus = {}
    for nom, (o, rendu, mot) in gardes.items():
        for part, k in (("70", {"largeur": 0.5}), ("30", {"k": 1, "table": table})):
            c = C.controle_2(o, rendu, part, **k)
            if c["etat"] != "INCONNU" or mot not in c["raison"] or c["valeur"] is not None:
                vus[nom, part] = (c["etat"], c["raison"][:60])
    ok("E1c chaque garde (%d) rend INCONNU et sa raison, à 70 %% et à 30 %%" % len(gardes), not vus, vus)
    c = [C.controle_2(ops, _rendu(6, 0.001, historique_du_reglage=False), part, **k)["etat"] for part, k in (("70", {"largeur": 0.5}), ("30", {"k": 1, "table": table}))]
    ok("E1d sans l'historique du réglage : jugé à 70 %, INCONNU à 30 %", c == ["PASSE", "INCONNU"], c)
    try:
        C.controle_2(ops, _rendu(6), "50")
        ok("E1e part « 50 » → ValueError", False, "acceptée")
    except ValueError:
        ok("E1e part « 50 » → ValueError", True)
    ok("E1b juger_la_barre : p égale à la barre → BLOQUE ; juste dessous → PASSE ; barre absente → INCONNU",
       C.juger_la_barre(0.05, None, 0.05)[0] == "BLOQUE" and C.juger_la_barre(0.0499, None, 0.05)[0] == "PASSE"
       and C.juger_la_barre(0.01, None, None)[0] == "INCONNU" and C.juger_la_barre(0.0, 20, 0.05)[0] == "INCONNU")


def e2(M, racine):
    """E2 — p70 écrit par JOUER = appel direct sur les opérations des 70 % au gain jugé, au seuil 1/N.
    ①éprouver ②main ③modules ④— ⑤aucune ⑥`condition_e4_2_70` contre `probabilite_que_le_gain_soit_du_hasard` sur le
    partage du banc ⑦— ⑧A-781, A-1068 (c) ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    J, C, JV, CT = M["J"], M["C"], M["JV"], M["CT"]
    w = _monde(M, racine, talent=0.9)     # un fort talent : p70 petit, où le seuil change le nombre de tirages
    tp, sl, h, N = 0.04, 0.03, 10, 1000
    ops = _ops_brutes(w, tp, sl, h)
    cours = w["monde"]["cours"]
    e, a = C.mecanique_du_tirage(w["JS"], cours, tp, sl, h, w["MP"], None, None, None, {}, seances=w["dates"])
    per = (w["dates"][0], w["dates"][-1])
    r = JV.condition_e4_2_70(J, C, ops, set(w["dates"]), h, w["fr"], per, N, cours, sorted(cours), e, a, w["dec"], CT)
    rang = {d: i for i, d in enumerate(w["dates"])}
    o70 = M["B"].partager_70_30(J, J.operations_au_gain_juge(ops), w["dates"], rang, w["fr"], h)[0]
    attendu = "%.6g" % J.probabilite_que_le_gain_soit_du_hasard(o70, 1.0 / N)
    a16 = "%.6g" % J.probabilite_que_le_gain_soit_du_hasard(o70, 1.0 / 16)
    ok("E2c l'épreuve discrimine : au seuil 1/16, p70 serait autre", a16 != attendu, "%s contre %s" % (a16, attendu))
    ok("E2 p70 = appel direct sur les 70 % au gain jugé, seuil 1/N", r[CT.COLONNE_P70] == attendu,
       "écrit %r, attendu %r ; %d opérations des 70 %%" % (r[CT.COLONNE_P70], attendu, len(o70)))
    p70 = JV.periode_des_signaux_70(set(w["dates"]), w["fr"], J.coupure_70_30(J.operations_au_gain_juge(ops), set(w["dates"]), horizon=h, frontiere=w["fr"])[
        "embargo_seances"], per)
    direct = J.comparer_a_meteo_egale(o70, cours, sorted(cours), a, p70, w["dec"])["a_meteo_egale"]
    ok("E2b p_hasard_70 = la comparaison à météo égale faite directement ; le mot à la place des tirages ; placements vides",
       direct["p"] is not None and r[CT.COLONNE_P_HASARD_70] == "%.6g" % direct["p"] and r[CT.COLONNE_TIRAGES_HASARD_70] == CT.SANS_TIRAGE_A_METEO_EGALE
       and r[CT.COLONNE_PLACEMENTS_HASARD_70] == "", "%r contre %r" % (r, direct["p"]))
    # C9-22 (lot C9a, 05-12-2026 ; RELU de Cowork 949295b93) : l'ancien E2b comparait la case à la constante ELLE-MÊME
    # (199 → 19 ne mordait pas, N3 ; la constante écrite au lieu du compte non plus, N5). Trois propriétés à la place :
    # (d) la résolution 1/(1+T) est STRICTEMENT sous la plus petite largeur candidate du banc (1/20 = 0,05 n'est pas
    # < 0,05 : 19 rougit ; 1/200 = 0,005 passe) ; (e) la valeur décidée, 199 (A-1305 ⑥ : « les 199 tirages et p70 < 1/N
    # à un seul endroit »), confrontée à UN littéral de l'épreuve. Depuis le 28-12-2026, ces tirages ne servent qu'aux deux hasards AFFICHÉS.
    T_, Lmin = C.TIRAGES_DU_FILTRE_LARGE, min(M["B"].LARGEURS_DU_FILTRE_LARGE)
    ok("E2d résolution 1/(1+tirages) strictement sous la plus petite largeur candidate", 1.0 / (1 + T_) < Lmin,
       "1/(1+%r) = %.6g contre %r" % (T_, 1.0 / (1 + T_), Lmin))
    ok("E2e nombre de tirages = 199, la valeur décidée (A-1305 ⑥)", T_ == 199, "%r" % (T_,))
    # E2f (A-1668) : ce que la mesure refuse n'est jamais écrit comme une probabilité, et sa raison voyage jusqu'à la case (160 signes au plus)
    import types as _types
    C_ = _types.SimpleNamespace(TIRAGES_DU_FILTRE_LARGE=T_, tirer_le_jour_au_hasard=C.tirer_le_jour_au_hasard,
                                mesurer_le_hasard=lambda o, rendu: {"raison": J.PRIX_FIXE_NE_PROUVE_RIEN, "valeur": None, "tirages": None, "cases": {}})
    rf = JV.condition_e4_2_70(J, C_, ops, set(w["dates"]), h, w["fr"], per, N, cours, sorted(cours), e, a, w["dec"], CT)
    ok("E2f un contrôle qui ne prouve rien : cases du hasard VIDES, la raison entière est écrite",
       [rf[c] for c in (CT.COLONNE_P_HASARD_70, CT.COLONNE_TIRAGES_HASARD_70, CT.COLONNE_PLACEMENTS_HASARD_70)] == [""] * 3
       and J.PRIX_FIXE_NE_PROUVE_RIEN in rf[CT.COLONNE_RAISON_E4_2_70], "%r" % (rf,))


def e3(M, racine):
    """E3 — le hasard de JOUER lit les cours COUPÉS et compare dans la période des signaux des 70 %.
    ①éprouver ②main ③modules ④— ⑤aucune ⑥① statique : dans `main` de JOUER, `mecanique_du_tirage` reçoit
    `cours_du_jeu` ; ② dynamique : la comparaison à météo égale reçoit ces cours et cette période
    ⑦— ⑧A-1078, condition ④ ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    import ast
    J, C, JV, CT = M["J"], M["C"], M["JV"], M["CT"]
    src = open(os.path.join(racine, "programmes", "JOUER_LES_VERSIONS.py"), encoding="utf-8").read()
    appels = [n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
              and n.func.attr == "mecanique_du_tirage"]
    ok("E3a JOUER passe les cours coupés (cours_du_jeu) à la mécanique du tirage",
       len(appels) == 1 and isinstance(appels[0].args[1], ast.Name) and appels[0].args[1].id == "cours_du_jeu",
       "%d appel(s) ; 2e argument %s" % (len(appels), ast.unparse(appels[0].args[1]) if appels else "-"))
    w = _monde(M, racine)
    tp, sl, h = 0.04, 0.03, 20
    ops = _ops_brutes(w, tp, sl, h)
    dates, cours = w["dates"], w["monde"]["cours"]
    i_f = dates.index(w["fr"])
    derniere = dates[i_f - 30]
    coupes = {v: [b for b in s_ if b["date"] <= derniere] for v, s_ in cours.items()}
    per = (dates[0], dates[i_f - 60])
    e, a = C.mecanique_du_tirage(w["JS"], coupes, tp, sl, h, w["MP"], None, None, None, None, seances=dates)
    vraie, recus = J.comparer_a_meteo_egale, []

    def comparer(o, c, univers, admis, periode, *x, **k):
        """①comparaison relevée ②E3 ③les arguments ④— ⑤le vrai rendu ⑥relève la dernière séance lue et la période ⑦— ⑧— ⑨— ⑩relève ⑪rend. [rend: 1] [sort: non]"""
        recus.append((max(b["date"] for s_ in c.values() for b in s_), periode))
        return vraie(o, c, univers, admis, periode, *x, **k)
    J.comparer_a_meteo_egale = comparer
    r = JV.condition_e4_2_70(J, C, [o for o in ops if o["date_sortie"] <= derniere], set(dates), h, w["fr"], per, 16,
                             coupes, sorted(cours), e, a, w["dec"], CT)
    p = JV.periode_des_signaux_70(set(dates), w["fr"], max(21, h), per)
    ok("E3b la comparaison ne lit aucune séance après la dernière permise, et sa période est celle des signaux des 70 %",
       recus == [(derniere, p)] and p[1] <= per[1], "%r ; période %r ; %r" % (recus, p, r.get(CT.COLONNE_RAISON_E4_2_70)))
    # C9-24 (lot C9a, 05-12-2026 ; RELU de Cowork 949295b93) : E3b place la fin jouée 60 séances AVANT la frontière, la
    # borne frontière/embargo ne joue donc jamais (N1 « non bornée par la frontière » et N2 « embargo ignoré » ne
    # mordaient pas). (c) appel DIRECT avec une période jouée qui DÉPASSE la frontière et un embargo de 3 : la fin
    # attendue est la séance de rang i_f − 3 − 1, CALCULÉE ICI (i_f = première séance qui ne précède pas la frontière) ;
    # (d) E3 refait sur les cours NON coupés, période jouée = toutes les séances : la période comparée s'arrête au rang i_f − bande − 1.
    i_f2 = next(i for i, d in enumerate(dates) if d >= w["fr"])
    pc = JV.periode_des_signaux_70(set(dates), w["fr"], 3, (dates[0], dates[-1]))
    ok("E3c période des signaux : fin = séance de rang frontière − 3 − 1 quand la période jouée dépasse la frontière",
       pc == (dates[0], dates[i_f2 - 3 - 1]), "rendu %r ; attendu %r" % (pc, (dates[0], dates[i_f2 - 3 - 1])))
    bande = J.coupure_70_30(J.operations_au_gain_juge(ops), set(dates), horizon=h, frontiere=w["fr"],
                            rendre_les_operations=True)["embargo_seances"]
    e_d, a_entier = C.mecanique_du_tirage(w["JS"], cours, tp, sl, h, w["MP"], None, None, None, None, seances=dates)
    del recus[:]
    rd = JV.condition_e4_2_70(J, C, ops, set(dates), h, w["fr"], (dates[0], dates[-1]), 16, cours, sorted(cours), e_d,
                              a_entier, w["dec"], CT)
    J.comparer_a_meteo_egale = vraie
    fin_attendue = dates[i_f2 - int(bande) - 1]
    ok("E3d cours NON coupés, période jouée entière : la période comparée finit au rang frontière − bande − 1 (%s séances)" % bande,
       [x[1] for x in recus] == [(dates[0], fin_attendue)], "%r ; attendu %s ; %r" % (recus, fin_attendue, rd.get(CT.COLONNE_RAISON_E4_2_70)))


def e4(M, racine):
    """E4 — la mécanique transmet le reçu ; sans reçu, le regard unique refuse (cas réel M0 du superviseur, R-732).
    ①éprouver ②main ③modules ④— ⑤aucune ⑥① un faux juge relève le reçu reçu ; ② un monde fictif daté de 2009 : sans
    reçu, `jouer_une_entree` lève RegardNonInscrit ⑦— ⑧condition ④ ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    C = M["C"]
    vu = []

    class Faux:
        """①faux juge ②E4 ③— ④— ⑤— ⑥relève ⑦— ⑧— ⑨— ⑩— ⑪—. [rend: 0] [sort: non]"""
        @staticmethod
        def jouer_une_entree(v, s_, j, tp, sl, h, mp, lecture, bareme, recu, **k):
            """①relever ②E4 ③les arguments de jouer_une_entree ④— ⑤une opération ⑥— ⑦— ⑧— ⑨— ⑩relève ⑪rend.
            [rend: 1] [sort: non]"""
            vu.append(recu)
            return {"net": 1.0, "net_glissement_paye": 0.5}

        @staticmethod
        def achat_admis(v, s_, j, lecture):
            """①admettre ②E4 ③— ④— ⑤vrai ⑥— ⑦— ⑧— ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
            return True
    recu = {"reçu": "jeton de réglage fictif"}
    e, _ = C.mecanique_du_tirage(Faux, {"A": [{}, {}]}, 0.04, 0.03, 10, None, None, recu)
    o = e("A", 1)
    ok("E4a le reçu du jeu arrive à jouer_une_entree, et le gain est le gain jugé", vu == [recu] and o["net"] == 0.5,
       "%r %r" % (vu, o))
    w = _monde(M, racine, debut=(2009, 3, 16))
    v = sorted(w["monde"]["cours"])[0]
    e, _ = C.mecanique_du_tirage(w["JS"], w["monde"]["cours"], 0.04, 0.03, 10, w["MP"], None, None, None, None,
                                 seances=w["dates"])
    try:
        e(v, 5)
        ok("E4b sans reçu, dans la fenêtre du regard unique : RegardNonInscrit", False, "aucun refus")
    except Exception as x:   # noqa: BLE001 — le type est vérifié par son nom
        ok("E4b sans reçu, dans la fenêtre du regard unique : RegardNonInscrit", type(x).__name__ == "RegardNonInscrit",
           "%s: %s" % (type(x).__name__, str(x)[:90]))


def _ligne_tri(CT, **k):
    """①une ligne de résultats ②E5 ③cases ④— ⑤un dictionnaire ⑥toutes les colonnes du contrat, vides sauf ⑦— ⑧—
    ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    l = {c: "" for c in CT.RESULTATS_DES_VERSIONS}
    l.update({"horizon": "10", "operations_70": "40", "gain_net_euros_70": "500.00", CT.COLONNE_DES_TYPES_PERDANTS_70: "0",
              CT.COLONNE_P70: "0.001", CT.COLONNE_P_HASARD_70: "0.1", CT.COLONNE_TIRAGES_HASARD_70: CT.SANS_TIRAGE_A_METEO_EGALE,
              "versions_dans_l_essai": "100", "strategie": "S", "essai": "E1", "frontiere_70_30": "2019-01-02"})
    l.update(k)
    return l


def e5(M, racine):
    """E5 — le tri : bornes strictes, cases vides nommées, arrêt (code 1, rien d'écrit) tant que la largeur est en attente
    ou si N dépasse les versions de l'essai. ①éprouver ②main ③modules, racine ④— ⑤aucune ⑥`passe_le_critere` sur des
    lignes fabriquées ; `main` avec ses lectures remplacées ⑦— ⑧§3.2 du superviseur ⑨— ⑩écrit, efface ⑪rend.
    [rend: 0] [sort: non]"""
    T, CT = M["T"], M["CT"]
    cond = [("gain_net_euros_70", ">", 0.0)]
    b = {"N": 100, "largeur": 0.2}
    pc = lambda **k: T.passe_le_critere(_ligne_tri(CT, **k), cond, b)  # noqa: E731
    ok("E5a p70 = 1/N exactement → ne passe pas ; juste dessous → passe", pc(p70="0.01")[0] is False
       and pc(p70="0.0099")[0] is True, "%r %r" % (pc(p70="0.01"), pc(p70="0.0099")))
    ok("E5b p_hasard = largeur → ne passe pas ; juste dessous → passe", pc(p_hasard_70="0.2")[0] is False
       and pc(p_hasard_70="0.19")[0] is True)
    ok("E5c cases vides → non mesurables, raisons propres", pc(p70="")[1:] == (True, T.RAISON_P70)
       and pc(p_hasard_70="")[1:] == (True, T.RAISON_HASARD_70) and all(pc(tirages_hasard_70=x)[1:] == (True, T.RAISON_HASARD_70) for x in ("", "3", "199", "autre mot")),
       "%r %r" % (pc(p70=""), pc(tirages_hasard_70="199")))
    ok("E5h l'ancien tirage au sort (199 tirages, p = 0,001, 10^9 placements) ne retient plus rien, et la raison dit de rejouer",
       pc(p_hasard_70="0.001", tirages_hasard_70="199", placements_log10_hasard_70="9")[0] is False and "à rejouer" in T.RAISON_HASARD_70)
    ok("E5d les noms d'E4-2 du tri sont ceux du contrat", all(c in T.CHIFFRES_D_UNE_VERSION for c in (
        CT.COLONNE_P70, CT.COLONNE_P_HASARD_70, CT.COLONNE_TIRAGES_HASARD_70)))

    def lancer(seuils, lignes):
        """①lancer main ②E5 ③texte de la ligne de largeur, lignes ④— ⑤(code, fichier écrit ?) ⑥copie des seuils,
        lectures remplacées ⑦— ⑧— ⑨— ⑩écrit, efface ⑪rend. [rend: 2] [sort: non]"""
        tmp = tempfile.mkdtemp(prefix="e42_tri_")
        try:
            os.makedirs(os.path.join(tmp, "donnees"))
            shutil.copy(os.path.join(racine, CT.SEUILS_EN_ATTENTE_DU_REGISTRE),
                        os.path.join(tmp, CT.SEUILS_EN_ATTENTE_DU_REGISTRE))
            _poser_la_valeur(os.path.join(tmp, CT.SEUILS_EN_ATTENTE_DU_REGISTRE), seuils)
            f_out = os.path.join(tmp, "TRI.csv")
            av = (T.lire_le_critere, T.lire_les_resultats, T.frontiere_attendue, sys.argv)
            T.lire_le_critere = lambda r: (cond, T.STATUT_PROVISOIRE, "épreuve")
            T.lire_les_resultats = lambda f, c: lignes
            T.frontiere_attendue = lambda r, l: "2019-01-02"
            sys.argv = ["TRIER", tmp, f_out, os.path.join(tmp, "R.csv")]
            try:
                code = T.main()
            finally:
                T.lire_le_critere, T.lire_les_resultats, T.frontiere_attendue, sys.argv = av
            return code, os.path.exists(f_out)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    lignes = [_ligne_tri(CT, id_version="V%d" % i, empreinte_des_reglages="e%d" % i, versions_dans_l_essai="3")
              for i in range(3)]
    ok("E5e largeur « EN ATTENTE » → code 1, rien d'écrit", lancer("EN ATTENTE DU BANC (A-1301)", lignes) == (1, False))
    ok("E5f largeur chiffrée → code 0, fichier écrit", lancer("0,50", lignes) == (0, True), str(lancer("0,50", lignes)))
    trop = [dict(l, versions_dans_l_essai="2") for l in lignes]
    ok("E5g N (3) > versions de l'essai (2) → code 1, rien d'écrit", lancer("0,50", trop) == (1, False))


def e6(M, racine):
    """E6 — la clé et sa ligne : aucune clé ILLISIBLE ; la largeur « EN ATTENTE » est refusée, seule.
    ①éprouver ②main ③modules, racine ④— ⑤aucune ⑥lire la table ⑦— ⑧condition ⑦ ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    J, C = M["J"], M["C"]
    t = J.table_des_seuils_en_attente(racine)
    ill = [c for c, v in t.items() if v.get("valeur") == "ILLISIBLE"]
    ok("E6a aucune clé ILLISIBLE, la clé du filtre présente", not ill and "hasard_filtre_large_70" in t, str(ill))
    # SC-1 (lot C9a) : la vraie ligne attend (largeur refusée) OU porte une candidate écrite par --fixer-la-largeur
    lu_v, _r = C.largeur_du_filtre_large(racine)
    vraie = t.get("hasard_filtre_large_70", {}).get("valeur", "")
    ok("E6b PBO lisible (0,30) ; largeur refusée tant qu'elle attend, sinon une candidate du banc",
       J.seuil_de_la_loi(t, "surapprentissage_maximum")[0] == 0.3
       and ((vraie.startswith("EN ATTENTE") and lu_v is None)
            or (lu_v is not None and any(abs(lu_v - L) < 1e-12 for L in M["B"].LARGEURS_DU_FILTRE_LARGE))),
       "%r %r" % (vraie[:40], lu_v))


# LES PROGRAMMES DU JUGE CHARGÉS PAR UN NOM PASSÉ EN VARIABLE, que le relevé ci-dessous ne voit pas : {début du nom : qui le charge, et par où}.
# Écrits par leur nom (superviseur du 29-12-2026, M3) : FORME_D_UN_JETON retiré de l'empreinte ne faisait rougir aucune épreuve. Un fichier de
# plus que le relevé ne voit pas, ou un de moins, fait rougir E7b tant que cette table n'est pas à jour.
CHARGES_PAR_UNE_VARIABLE = {
    "COURBE_DES_CALCULS": ("JUGE_DES_STRATEGIES", '"COURBE_DES_CALCULS.py"'),
    "FABRIQUER_LE_CIRCUIT_PUBLIC": ("LIVRER", '"programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py"'),
    "FORME_D_UN_JETON": ("FABRIQUER_LE_CIRCUIT_PUBLIC", '"FORME_D_UN_JETON.py"'),
    "MESURER_LA_PERFORMANCE": ("MESURER_LES_INDICATEURS", '"MESURER_LA_PERFORMANCE_"'),
    "MODULE_STATISTIQUES": ("JUGER_UNE_FICHE", '"MODULE_STATISTIQUES"'),
    "TENIR_LES_POSITIONS": ("MESURER_LES_INDICATEURS", '"TENIR_LES_POSITIONS.py"')}


def _manquants_du_juge(racine, liste):
    """Les programmes que le juge charge et qui MANQUENT à `liste`. ①dire ce qui échappe à l'empreinte ②e7 ③racine ; la
    liste relevée ④chaque fichier se lit en Python ⑤{fichier absent : qui le charge} ⑥les racines du contrat, puis, dans
    chaque fichier de la liste, les imports et les noms « X.py » écrits en clair dans `spec_from_file_location` ; relevé
    écrit ICI, sans rien emprunter à `programmes_du_juge` ⑦— ⑧un garde-fou porte sur une propriété, jamais sur un compte
    ⑨un chargement dont le nom passe par une variable ne se voit pas ici : voir CHARGES_PAR_UNE_VARIABLE
    ⑩lit ⑪rend. [rend: 1] [sort: non]"""
    import ast
    import CONTRATS_DES_FICHIERS as CT
    dedans = set(liste)
    absents = {f: "racine du contrat" for f in CT.PROGRAMMES_DU_JUGE if f not in dedans}
    for f in liste:
        with open(os.path.join(racine, f), encoding="utf-8-sig") as fh:
            arbre = ast.parse(fh.read())
        for n in ast.walk(arbre):
            noms = []
            if isinstance(n, ast.Import):
                noms = [a.name.split(".")[0] + ".py" for a in n.names]
            elif isinstance(n, ast.ImportFrom) and n.module:
                noms = [n.module.split(".")[0] + ".py"]
            elif isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "spec_from_file_location":
                noms = [os.path.basename(c.value) for c in ast.walk(n) if isinstance(c, ast.Constant)
                        and isinstance(c.value, str) and c.value.endswith(".py")]
            for nom in noms:
                vrai = next((c for c in ("programmes/" + nom, nom) if os.path.isfile(os.path.join(racine, c))), None)
                if vrai and vrai not in dedans:
                    absents.setdefault(vrai, f)
    return absents


def e7(M, racine):
    """E7 — tout programme que le juge charge est dans l'empreinte ; MODULE_CONTROLE_2 et JOUER y sont, TRIER non.
    ①éprouver ②main ③modules, racine ④— ⑤aucune ⑥`DECLARER_UNE_STRATEGIE.programmes_du_juge` confrontée au relevé
    ci-dessus ; E7b retire les fichiers un par un : le relevé doit nommer celui qui manque ⑦— ⑧§6 du superviseur ; le
    nombre (39, devenu 50 sans défaut) est remplacé par la propriété le 29-12-2026 ⑨les fichiers que ce relevé ne voit
    pas sont exigés par leur nom (CHARGES_PAR_UNE_VARIABLE) ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    import DECLARER_UNE_STRATEGIE as D
    l = D.programmes_du_juge(racine)
    absents = _manquants_du_juge(racine, l)
    ok("E7 chaque programme que le juge charge est dans l'empreinte ; le contrôle 2 et JOUER y sont, TRIER non",
       not absents and "programmes/MODULE_CONTROLE_2_DU_HASARD.py" in l
       and "programmes/JOUER_LES_VERSIONS.py" in l and "programmes/TRIER_LES_VARIANTES.py" not in l,
       "absents : %s ; TRIER dedans : %s" % (absents or "aucun", "programmes/TRIER_LES_VARIANTES.py" in l))
    non_vus = [f for f in l if f not in _manquants_du_juge(racine, [x for x in l if x != f])]
    prevus = {d: [f for f in l if os.path.basename(f).startswith(d)] for d in CHARGES_PAR_UNE_VARIABLE}
    muets = [d for d, (qui, mot) in CHARGES_PAR_UNE_VARIABLE.items()
             if mot not in open(os.path.join(racine, "programmes", qui + ".py"), encoding="utf-8").read()]
    ok("E7b un fichier retiré de l'empreinte est nommé manquant, ou exigé par son nom",
       all(len(x) == 1 for x in prevus.values()) and sorted(non_vus) == sorted(f for x in prevus.values() for f in x) and not muets,
       "non vus par le relevé : %s ; exigés : %s ; plus chargés : %s" % (non_vus, prevus, muets or "aucun"))


def e8(M, racine):
    """E8 — banc : « aucun » laisse passer p = 1 et INCONNU (L = 0,50 non) ; la forte dérive fait passer p70 < 1/16 à
    au moins une version sans talent. ①éprouver ②main ③modules ④— ⑤aucune ⑥`envoyees_de_la_colonne` sur des états
    fabriqués ; `p70_des_versions_sans_talent` à DERIVE_FORTE sur les graines de la mesure ⑦— ⑧condition ②, §3.4 ③
    ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    B, C = M["B"], M["C"]
    e4s = [{"hasard70": {"0.5": "BLOQUE", "aucun": "NON APPLIQUÉ"}, "p_hasard70": 1.0, "tirages_hasard70": 199},
           {"hasard70": {"0.5": "INCONNU", "aucun": "NON APPLIQUÉ"}, "p_hasard70": None, "tirages_hasard70": None},
           {"hasard70": {"0.5": "PASSE", "aucun": "NON APPLIQUÉ"}, "p_hasard70": 0.1, "tirages_hasard70": 199}]
    ok("E8a « aucun » envoie p = 1 et INCONNU ; 0,50 non", B.envoyees_de_la_colonne([0, 1, 2], e4s, B.SANS_FILTRE)
       == [0, 1, 2] and B.envoyees_de_la_colonne([0, 1, 2], e4s, "0.5") == [2])
    MB = M["MB"]
    trouve = None
    for q in range(4):
        r = B.p70_des_versions_sans_talent(racine, MB, B.GRAINE_E4_2 + 900000 + 1000 * q, B.DERIVE_FORTE)
        if any(etat == "PASSE" for _, etat in r):
            trouve = q
            break
    ok("E8b forte dérive %r : une version sans talent passe p70 < 1/16" % B.DERIVE_FORTE, trouve is not None,
       "idée q=%s" % trouve)


def _idee(B, talent, case, valide, p70_passe=False, derive=0.0):
    """①une idée fabriquée ②E9 ③module, talent, case, colonnes où une version est validée ④— ⑤un dictionnaire ⑥—
    ⑦— ⑧— ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    ok_j = {"dsr_a1239": "PASSE", "hasard30": "PASSE", "types30": "PASSE", "kelly": "PASSE"}
    pl = {c: {"envoyees": [0], "k": 1, "groupes": [[0]],
              "juge": {"0": ok_j if c in valide else dict(ok_j, dsr_a1239="BLOQUE")}} for c in B.COLONNES_DU_FILTRE_LARGE}
    return {"talent": talent, "derive": derive, "case": case, "pbo": 0.1, "controle_1": B.MARQUE_A1239, "par_largeur": pl,
            "versions": [{"e4": {"p70_etat": "PASSE" if p70_passe else "BLOQUE",
                                 "hasard70": {c: "PASSE" for c in B.COLONNES_DU_FILTRE_LARGE}}}]}


def e9(M, racine):
    """E9 — la règle de la largeur sur des jeux d'idées fabriqués, et son écriture. ①éprouver ②main ③modules, racine ④—
    ⑤aucune ⑥`regle_de_la_largeur` ; `appliquer_la_regle_de_la_largeur` sur une copie des seuils ⑦— ⑧§3.5 ⑨— ⑩écrit,
    efface ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    tous = set(B.COLONNES_DU_FILTRE_LARGE)
    socle = [_idee(B, 0.0, "forte_derive", set(), True, 0.12), _idee(B, 0.0, "groupes", set())]
    regle = lambda idees: B.regle_de_la_largeur(socle + idees, 0.3)  # noqa: E731
    r = regle([_idee(B, 0.2, "base", {"0.2", "0.1"}), _idee(B, 0.2, "base", {"0.2", "aucun"})])
    ok("E9a gagnant net : 0,2", r["largeur"] == "0.2", str(r.get("refus") or r.get("largeur")))
    r = regle([_idee(B, 0.2, "base", tous)])
    ok("E9b égalité exacte → la plus large (0,5)", r["largeur"] == "0.5", str(r.get("refus") or r.get("largeur")))
    r = regle([_idee(B, 0.2, "base", {"aucun"})])
    ok("E9c « aucun » strictement meilleur → refus", r["largeur"] is None and any("aucun" in x for x in r["refus"]))
    r = regle([_idee(B, 0.0, "base", {"aucun", "0.05", "0.1", "0.2", "0.3"}), _idee(B, 0.0, "groupes", {"0.5"}),
               _idee(B, 0.2, "base", {"0.5"})])
    ok("E9d lecture au total ≠ case par case → refus", r["largeur"] is None and any("divergent" in x for x in r["refus"]),
       str(r["refus"]))
    r = regle([_idee(B, 0.0, "base", set(B.COLONNES_DU_FILTRE_LARGE) - {"aucun"}), _idee(B, 0.2, "base", tous)])
    ok("E9e aucune largeur admise → refus", r["largeur"] is None and any("aucune largeur" in x for x in r["refus"]))
    r = B.regle_de_la_largeur([_idee(B, 0.0, "forte_derive", set(), False, 0.12), socle[1], _idee(B, 0.2, "base", tous)],
                              0.3)
    ok("E9f forte dérive non éprouvée → refus", r["largeur"] is None and any("forte" in x for x in r["refus"]))
    # l'écriture, sur une copie : EN ATTENTE → 0,50 ; puis valeur chiffrée → refus, fichier inchangé
    tmp = tempfile.mkdtemp(prefix="e42_regle_")
    try:
        shutil.copytree(os.path.join(racine, "programmes"), os.path.join(tmp, "programmes"))
        shutil.copytree(os.path.join(racine, "donnees"), os.path.join(tmp, "donnees"))
        _poser_la_valeur(os.path.join(tmp, SEUILS_REL), VALEUR_EN_ATTENTE_REELLE)    # SC-1 : l'état écrit, lot C9a
        sortie = os.path.join(tmp, "SORTIE.txt")
        with open(sortie, "w", encoding="utf-8") as f:
            for n, d in enumerate(socle + [_idee(B, 0.2, "base", tous)]):
                f.write("IDEE " + json.dumps(dict(d, graine=n), ensure_ascii=False) + "\n")
        c1 = B.appliquer_la_regle_de_la_largeur(tmp, [sortie], "épreuve")
        f_s = os.path.join(tmp, "donnees", "SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv")
        apres = open(f_s, "rb").read()
        lu = M["C"].largeur_du_filtre_large(tmp)[0]
        c2 = B.appliquer_la_regle_de_la_largeur(tmp, [sortie], "épreuve")
        ok("E9g écrit 0,50 sur « EN ATTENTE », puis refuse d'écrire par-dessus une valeur chiffrée",
           c1 == 0 and lu == 0.5 and c2 == 1 and open(f_s, "rb").read() == apres, "codes %r %r, lu %r" % (c1, c2, lu))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def m1(M, racine):
    """M1 — LA MÉCANIQUE DU TIRAGE avec une lecture de COMPOSITION (C9-23, lot C9a, 05-12-2026 ; RELU de Cowork
    949295b93 : toutes les épreuves jouaient `lecture=None`, où `achat_admis` rend toujours vrai — N4, la règle d'achat
    neutralisée, ne mordait pas). La même mécanique sert au juge pour les 30 % (JUGER_UNE_FICHE) : c'est sa section.
    ①éprouver ②main ③modules ④— ⑤aucune ⑥une lecture fabriquée sort trois valeurs de l'indice entre les rangs 300 et
    599 ; (a) `admis` faux dehors, vrai dedans ; (b) la comparaison compte EXACTEMENT les achats que la règle permet, et (d) sans la règle elle en compterait plus ;
    (c) E10 refait avec cette lecture : même rendu par la mécanique et par la règle du juge appelée directement
    ⑦— ⑧R-708 : une seule règle d'achat ⑨la lecture est fabriquée (⑨ ①bis de l'en-tête) ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    J, C = M["J"], M["C"]
    w = _monde(M, racine)
    JS, MP, dates, cours = w["JS"], w["MP"], w["dates"], w["monde"]["cours"]
    vals = sorted(cours)
    sortis = vals[:3]
    passages = {v: ([(dates[0], dates[299]), (dates[600], None)] if v in sortis else [(dates[0], None)]) for v in vals}
    lecture = {"composition": True, "passages": passages}
    rang = {d: i for i, d in enumerate(dates)}
    _e, adm = C.mecanique_du_tirage(JS, cours, 0.04, 0.03, 10, MP, lecture, None, None, None, seances=dates)
    v0 = sortis[0]
    j_hors = next(j for j, b in enumerate(cours[v0]) if 300 <= rang[b["date"]] <= 599)
    j_dans = next(j for j, b in enumerate(cours[v0]) if rang[b["date"]] < 300 and j > 0)
    ok("M1a admis : faux pour une valeur hors de l'indice ce jour-là, vrai dedans",
       adm(v0, j_hors) is False and adm(v0, j_dans) is True and adm(vals[-1], j_hors) is True,
       "%r %r %r" % (adm(v0, j_hors), adm(v0, j_dans), adm(vals[-1], j_hors)))
    ops = [dict(J.operation_au_gain_juge(o)) for o in _ops_brutes(w, 0.04, 0.03, 10)][:60]
    e0, _a0 = C.mecanique_du_tirage(JS, cours, 0.04, 0.03, 10, MP, None, None, None, None, seances=dates)
    ops = [o for o in ops if JS.dans_l_indice(passages[o["valeur"]], dates[rang[o["date_signal"]] + 1])]

    def comptes(regle):
        """①comparer ②M1 ③la règle d'achat ④— ⑤(rendu, achats permis) ⑥— ⑦— ⑧C9-23 ⑨— ⑩— ⑪rend. [rend: 2] [sort: non]"""
        r_ = C.tirer_le_jour_au_hasard(ops, cours, vals, e0, regle, None, w["dec"], 40)
        return r_, sum(r_["achats_permis_par_type"].values())
    attendus = [sum(1 for v in vals for x, b in zip(cours[v], cours[v][1:]) if w["dec"].types.get(x["date"]) not in (None, "INCONNU")
                    and (libre or JS.dans_l_indice(passages[v], b["date"]))) for libre in (False, True)]
    r_m, n_m = comptes(adm)
    _r, n_s = comptes(lambda v, j: True)
    ok("M1b la comparaison compte exactement les achats permis par l'indice, comptés ici", n_m == attendus[0] > 0 and r_m["a_meteo_egale"]["p"] is not None,
       "%d ; attendu %d ; %s" % (n_m, attendus[0], r_m["a_meteo_egale"]["impossible"]))
    ok("M1d l'épreuve discrimine : sans la règle d'achat, elle en compterait davantage", n_s == attendus[1] > n_m, "%d contre %d" % (n_s, n_m))
    r_d, _n = comptes(lambda v, j: JS.achat_admis(v, cours[v], j, lecture))
    ok("M1c E10 avec lecture : même rendu par la mécanique et par la règle du juge appelée directement", r_m == r_d, "%d opérations" % len(ops))


def e10(M, racine):
    """E10 — la mémoire partagée ne change aucun tirage, et la mécanique unique rejoue l'ancienne écriture du juge.
    ①éprouver ②main ③modules ④— ⑤aucune ⑥deux versions d'horizons différents partagent une mémoire ; rendus comparés
    sans mémoire et aux lambdas d'avant le lot (JUGER_UNE_FICHE._hasard) ⑦— ⑧condition ⑤ ⑨— ⑩écrit ⑪rend.
    [rend: 0] [sort: non]"""
    J, C = M["J"], M["C"]
    w = _monde(M, racine)
    JS, MP, dates, cours = w["JS"], w["MP"], w["dates"], w["monde"]["cours"]
    mem, egaux, n_ops = {}, True, 0
    for h in (10, 20):
        ops = [dict(J.operation_au_gain_juge(o)) for o in _ops_brutes(w, 0.04, 0.03, h)][:40]
        n_ops += len(ops)
        ea, aa = C.mecanique_du_tirage(JS, cours, 0.04, 0.03, h, MP, None, None, None, mem, seances=dates)
        eb, ab = C.mecanique_du_tirage(JS, cours, 0.04, 0.03, h, MP, None, None, None, None, seances=dates)
        ec = lambda v, j, h=h: J.operation_au_gain_juge(  # noqa: E731 — l'écriture d'avant le lot (le juge)
            JS.jouer_une_entree(v, cours[v], j, 0.04, 0.03, h, MP, None, None, None, seances=dates))
        ac = lambda v, j: JS.achat_admis(v, cours[v], j, None)  # noqa: E731
        # (28-12-2026, A-1668) la mémoire ne sert plus qu'à l'ACTION au hasard (mode « valeur », affiché) : c'est elle qu'on tire ici
        rs = [J.etalon_hasard(ops, cours, sorted(cours), None, None, None, None, mode="valeur", n_tirages=40, entree=e_, admis=a_)
              for e_, a_ in ((ea, aa), (eb, ab), (ec, ac))]
        egaux &= rs[0] == rs[1] == rs[2]
    ok("E10 mêmes tirages avec mémoire partagée, sans mémoire, et par l'ancienne écriture du juge", egaux and n_ops > 0,
       "%d opérations" % n_ops)


# ═══ P1 à P6 — L'ÉCRIVAIN DE LA LARGEUR D'ESSAI (lot essai-largeur, 05-12-2026 ; superviseur R-759 du 05-12-2026 à
# 03h58, SUPERVISEUR_LARGEUR_ESSAI.md, §3). `poser_une_largeur_d_essai` écrit une largeur dans une copie JETABLE pour que
# les épreuves de la chaîne jouent TRIER ; elle refuse par PROPRIÉTÉS (liens, dépôt commun, ligne). Chaque propriété a
# son cas et son sabotage (table SABOTAGES, plus bas). ═══
SEUILS_REL = os.path.join("donnees", "SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv")
REGLAGES_REL = os.path.join("donnees", "REGLAGES_DU_REGISTRE_DES_ESSAIS.csv")


VALEUR_EN_ATTENTE_REELLE = "EN ATTENTE DU BANC (A-1301)"


def _poser_la_valeur(chemin, valeur):
    """Écrit `valeur` dans la case « valeur » de la ligne de la largeur d'un fichier des seuils (source gardée).
    ①fabriquer un état ②_copie_jetable, E5, E9, P6, P8, P9 ③chemin, valeur ④une ligne exactement ⑤aucune ⑥lecture csv,
    réécriture de la seule ligne ⑦— ⑧SC-1 (lot C9a) : les épreuves partent d'un état ÉCRIT par elles (« EN ATTENTE » ou un
    nombre), jamais du vrai fichier tel qu'il est — qui sera chiffré après `--fixer-la-largeur` ⑨— ⑩écrit le fichier
    ⑪rend ou lève AssertionError. [rend: 0] [sort: non]"""
    import csv
    import io
    lignes = open(chemin, encoding="utf-8", newline="").read().split("\n")
    rangs = [i for i, l in enumerate(lignes) if l.startswith("hasard_filtre_large_70,")]
    assert len(rangs) == 1, rangs
    champs = next(csv.reader([lignes[rangs[0]]]))
    champs[1] = valeur
    f = io.StringIO()
    csv.writer(f, lineterminator="").writerow(champs)
    lignes[rangs[0]] = f.getvalue()
    open(chemin, "w", encoding="utf-8", newline="").write("\n".join(lignes))


def _copie_jetable(racine, avec_reglages=False, declarer=True):
    """Fabrique une racine jetable portant le VRAI fichier des seuils (copié, pas lié), ligne de la largeur remise à
    « EN ATTENTE DU BANC (A-1301) », et DÉCLARÉE jetable. ①fabriquer ②P1-P9 ③racine, avec_reglages, declarer ④le vrai
    fichier existe ⑤le chemin ⑥mkdtemp, copier, `_poser_la_valeur`, `declarer_une_racine_jetable` (lot C9a) ⑦— ⑧R-732 :
    le vrai fichier ; SC-1 : l'état « EN ATTENTE » écrit, pas supposé ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 1] [sort: non]"""
    d = tempfile.mkdtemp(prefix="largeur_essai_")
    os.makedirs(os.path.join(d, "donnees"))
    shutil.copy(os.path.join(racine, SEUILS_REL), os.path.join(d, SEUILS_REL))
    _poser_la_valeur(os.path.join(d, SEUILS_REL), VALEUR_EN_ATTENTE_REELLE)
    if avec_reglages:
        shutil.copy(os.path.join(racine, REGLAGES_REL), os.path.join(d, REGLAGES_REL))
    if declarer:
        import BANC_DES_STRATEGIES_SIMULEES as B_
        B_.declarer_une_racine_jetable(d)
    return d


def _sha(chemin):
    """①empreinte ②P2-P4 ③chemin ④— ⑤le sha256 ⑥lire ⑦octets ⑧« cible intacte » se mesure ⑨— ⑩lit ⑪rend.
    [rend: 1] [sort: non]"""
    import hashlib
    return hashlib.sha256(open(chemin, "rb").read()).hexdigest()


def _refuse(B, d, **kw):
    """Appelle l'écrivain d'essai et rend le texte du refus, ou None s'il a écrit. ①appeler ②P2-P4 ③banc, racine
    ④— ⑤le texte du refus ou None ⑥rattrape LargeurDEssaiRefusee SEULEMENT (une autre erreur remonte : R-734)
    ⑦— ⑧un refus se reconnaît à son type ⑨— ⑩peut écrire si l'écrivain accepte ⑪rend. [rend: 1] [sort: non]"""
    try:
        B.poser_une_largeur_d_essai(d, **kw)
        return None
    except B.LargeurDEssaiRefusee as ex:
        return str(ex)


def p1(M, racine):
    """P1 — copie neuve sans .git : la pose écrit 0,45, la marque en tête de la source, l'ancienne source au bout ;
    `largeur_d_essai_presente` vrai ; P1b : la MARQUE seule suffit à la reconnaître (valeur candidate 0,50 + marque).
    ①éprouver ②main ③M, racine ④le vrai fichier des seuils ⑤aucune ⑥poser, relire ⑦probabilité ⑧conditions ① ②
    ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B, C2, J = M["B"], M["C"], M["J"]
    d = _copie_jetable(racine)
    try:
        avant = J.table_des_seuils_en_attente(d)["hasard_filtre_large_70"]["source"]
        lu = B.poser_une_largeur_d_essai(d)
        ligne = J.table_des_seuils_en_attente(d)["hasard_filtre_large_70"]
        ok("P1 copie neuve sans .git : largeur relue = LARGEUR_D_ESSAI (%r), source « MARQUE — avant : <ancienne> »"
           % B.LARGEUR_D_ESSAI,
           lu == B.LARGEUR_D_ESSAI and C2.largeur_du_filtre_large(d) == (B.LARGEUR_D_ESSAI, "")
           and ligne["source"].startswith(B.MARQUE_DE_LA_LARGEUR_D_ESSAI) and ligne["source"].endswith(avant)
           and B.largeur_d_essai_presente(d)[0] is True, (lu, ligne["valeur"], ligne["source"][:120]))
        # P1b : la marque seule — une valeur CANDIDATE (0,50) mais la source marquée → reconnue
        t = open(os.path.join(d, SEUILS_REL), encoding="utf-8").read()
        open(os.path.join(d, SEUILS_REL), "w", encoding="utf-8").write(t.replace('hasard_filtre_large_70,"0,45"',
                                                                                 'hasard_filtre_large_70,"0,50"', 1))
        ok("P1b valeur candidate 0,50 sous la MARQUE : largeur_d_essai_presente vrai (la marque suffit)",
           B.largeur_d_essai_presente(d)[0] is True and C2.largeur_du_filtre_large(d)[0] == 0.5,
           B.largeur_d_essai_presente(d))
    finally:
        shutil.rmtree(d, ignore_errors=True)


def p2(M, racine):
    """P2 — fichier des seuils LIEN SYMBOLIQUE → refus, cible intacte ; P2b lien DUR → refus, cible intacte ; P2c
    dossier donnees/ lié → refus (chemin réel hors racine). ①éprouver ②main ③M, racine ④— ⑤aucune ⑥fabriquer les
    liens vers une CIBLE jetable (jamais le vrai fichier), poser ⑦— ⑧condition ①-1 : Tri (liens symboliques), E1
    (liens durs) ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    cible = _copie_jetable(racine)
    d = tempfile.mkdtemp(prefix="largeur_essai_lien_")
    try:
        f_cible = os.path.join(cible, SEUILS_REL)
        h0 = _sha(f_cible)
        os.makedirs(os.path.join(d, "s", "donnees"))
        os.symlink(f_cible, os.path.join(d, "s", SEUILS_REL))
        B.declarer_une_racine_jetable(os.path.join(d, "s"))
        r = _refuse(B, os.path.join(d, "s"))
        ok("P2 fichier des seuils LIEN SYMBOLIQUE : refus, cible intacte", r is not None and "LIEN SYMBOLIQUE" in r
           and _sha(f_cible) == h0, r)
        os.makedirs(os.path.join(d, "h", "donnees"))
        os.link(f_cible, os.path.join(d, "h", SEUILS_REL))
        B.declarer_une_racine_jetable(os.path.join(d, "h"))
        r = _refuse(B, os.path.join(d, "h"))
        ok("P2b fichier des seuils LIEN DUR : refus, cible intacte", r is not None and "LIEN DUR" in r
           and _sha(f_cible) == h0, r)
        # P2c sur une cible NEUVE : celle de P2b porte désormais deux noms (le lien dur), qui répondrait avant
        cible2 = _copie_jetable(racine)
        f_cible2 = os.path.join(cible2, SEUILS_REL)
        os.makedirs(os.path.join(d, "dl"))
        os.symlink(os.path.join(cible2, "donnees"), os.path.join(d, "dl", "donnees"))
        B.declarer_une_racine_jetable(os.path.join(d, "dl"))
        r = _refuse(B, os.path.join(d, "dl"))
        ok("P2c dossier donnees/ LIÉ : refus (chemin réel hors de la racine), cible intacte", r is not None
           and "sort de la racine" in r and _sha(f_cible2) == h0, r)
        shutil.rmtree(cible2, ignore_errors=True)
    finally:
        shutil.rmtree(d, ignore_errors=True)
        shutil.rmtree(cible, ignore_errors=True)


def _git(d, *args):
    """①git jetable ②P3 ③dossier, arguments ④— ⑤le code ⑥subprocess, environnement sans GIT_DIR ⑦— ⑧un dépôt
    FABRIQUÉ, jamais le vrai ⑨— ⑩écrit dans le dépôt jetable ⑪rend ; 60 s au plus. [rend: 1] [sort: non]"""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    return subprocess.run(["git", "-C", d] + list(args), capture_output=True, text=True, timeout=60, env=env).returncode


def p3(M, racine):
    """P3 — racine dans un dépôt git JETABLE dont l'origine est l'adresse du dépôt commun (lue au fichier des
    réglages) → refus ; une racine SANS .git posée DANS ce dépôt → refus (rev-parse remonte) ; le même dépôt avec une
    origine LOCALE → accepté. ①éprouver ②main ③M, racine ④git installé ⑤aucune ⑥git init, remote add, poser
    ⑦— ⑧condition ①-2 : /tmp/prive_complet et la copie de CERTIFIER (.git copié) sont refusés ; D de la RG (origine
    = nu local) accepté ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    _C2, _J, TR = B._modules_de_l_ecrivain_d_essai()
    adresse = TR._reglage(racine, "depot_des_regards", TR.ADRESSE)[0]["valeur"]
    distant = TR.C.BRANCHE_PRINCIPALE.split("/", 1)[0]
    d = _copie_jetable(racine, avec_reglages=True)
    try:
        f = os.path.join(d, SEUILS_REL)
        h0 = _sha(f)
        os.makedirs(os.path.join(d, "sous", "donnees"))
        shutil.copy(f, os.path.join(d, "sous", SEUILS_REL))
        ok("P3 dépôt fabriqué, déclaré jetable APRÈS git init (lot C9a)", _git(d, "init", "-q") == 0
           and _git(d, "remote", "add", distant, adresse) == 0 and TR._depot_commun(d)[0] is True
           and bool(B.declarer_une_racine_jetable(d)) and B.racine_jetable(d)[0] is True, TR._depot_commun(d))
        r = _refuse(B, d)
        ok("P3a origine = le dépôt commun : refus, fichier intact", r is not None and "dépôt commun" in r
           and _sha(f) == h0, r)
        r = _refuse(B, os.path.join(d, "sous"))
        ok("P3b racine SANS .git posée DANS ce dépôt : refus (rev-parse remonte : SOUS-DOSSIER, non jetable)",
           r is not None and "SOUS-DOSSIER" in r, r)
        nu = tempfile.mkdtemp(prefix="largeur_essai_nu_")
        try:
            _git(d, "remote", "set-url", distant, nu)
            r = _refuse(B, d)
            ok("P3c même dépôt, origine LOCALE (comme D de la RG) : accepté", r is None
               and B.largeur_d_essai_presente(d)[0] is True, r)
        finally:
            shutil.rmtree(nu, ignore_errors=True)
        # P3e : le dépôt de la RG (épreuve J, `poser_le_depot_commun`) : ses réglages nomment SON nu local comme dépôt
        # commun, et son origine est ce nu → `_depot_commun` rend vrai, mais ce n'est pas LE dépôt commun → accepté
        d3 = _copie_jetable(racine, avec_reglages=True)
        nu3 = tempfile.mkdtemp(prefix="largeur_essai_nu_")
        try:
            lignes = [l for l in open(os.path.join(d3, REGLAGES_REL), encoding="utf-8").read().splitlines(True)
                      if not l.startswith("depot_des_regards,")]
            open(os.path.join(d3, REGLAGES_REL), "w", encoding="utf-8").write(
                "".join(lignes).rstrip("\n") + "\ndepot_des_regards,%s,épreuve,épreuve\n" % nu3)
            _git(d3, "init", "-q")
            _git(d3, "remote", "add", distant, nu3)
            B.declarer_une_racine_jetable(d3)
            r = _refuse(B, d3)
            ok("P3e dépôt fabriqué comme la RG (réglages = son nu local, origine = ce nu ; _depot_commun %s) : accepté"
               % TR._depot_commun(d3)[0], r is None and TR._depot_commun(d3)[0] is True, r)
        finally:
            shutil.rmtree(d3, ignore_errors=True)
            shutil.rmtree(nu3, ignore_errors=True)
        # P3d : un dépôt git dont le fichier des réglages ne se lit pas → refus (on ne sait pas, R-734)
        d2 = _copie_jetable(racine)
        try:
            _git(d2, "init", "-q")
            B.declarer_une_racine_jetable(d2)
            r = _refuse(B, d2)
            ok("P3d dépôt git SANS fichier des réglages lisible : refus (on ne sait pas)", r is not None
               and "ne se lit pas" in r, r)
        finally:
            shutil.rmtree(d2, ignore_errors=True)
    finally:
        shutil.rmtree(d, ignore_errors=True)


def p4(M, racine):
    """P4 — deux poses successives : la seconde refuse ; P4b ligne absente / doublée → refus ; P4c une valeur
    CANDIDATE (0,50) ou hors de ]0, 1[ → refus. ①éprouver ②main ③M, racine ④— ⑤aucune ⑥poser deux fois ; réécrire
    la ligne ⑦— ⑧condition ①-3 et ② ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    d = _copie_jetable(racine)
    try:
        B.poser_une_largeur_d_essai(d)
        h1 = _sha(os.path.join(d, SEUILS_REL))
        r = _refuse(B, d)
        ok("P4 seconde pose : refus (la valeur n'est plus « EN ATTENTE »), fichier intact", r is not None
           and "EN ATTENTE" in r and _sha(os.path.join(d, SEUILS_REL)) == h1, r)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    vrai = open(os.path.join(racine, SEUILS_REL), encoding="utf-8").read()
    lignes = vrai.split("\n")
    la = [l for l in lignes if l.startswith("hasard_filtre_large_70,")]
    for nom, texte in (("absente", "\n".join(l for l in lignes if l not in la)),
                       ("doublée", "\n".join(lignes + la))):
        d = _copie_jetable(racine)
        try:
            open(os.path.join(d, SEUILS_REL), "w", encoding="utf-8").write(texte)
            h = _sha(os.path.join(d, SEUILS_REL))
            r = _refuse(B, d)
            ok("P4b ligne %s : refus, fichier intact" % nom, r is not None and "ligne(s)" in r
               and _sha(os.path.join(d, SEUILS_REL)) == h, r)
        finally:
            shutil.rmtree(d, ignore_errors=True)
    for v in (max(B.LARGEURS_DU_FILTRE_LARGE), 1.0, 0.0):
        d = _copie_jetable(racine)
        try:
            r = _refuse(B, d, valeur=v)
            ok("P4c valeur %r (candidate, ou hors de ]0, 1[) : refus" % v, r is not None and "candidates" in r, r)
        finally:
            shutil.rmtree(d, ignore_errors=True)


NOM_DE_L_ECRIVAIN_D_ESSAI = "poser_une_largeur_d_essai"
# LES ENTRÉES D'ÉPREUVE (lot C9a, 05-12-2026) : l'écrivain d'essai, la fonction de SC-1 qui l'appelle, et la déclaration
# jetable. Aucune n'est appelée par un programme de programmes/ ; dans le banc, elles ne s'appellent qu'entre elles.
ENTREES_D_EPREUVE = (NOM_DE_L_ECRIVAIN_D_ESSAI, "largeur_pour_une_epreuve", "declarer_une_racine_jetable")
FICHIER_DU_BANC = "BANC_DES_STRATEGIES_SIMULEES.py"


def appels_de_l_ecrivain_d_essai(dossier_programmes):
    """Rend chaque appel (ou référence) à une entrée d'épreuve dans les programmes, hors des définitions de ces entrées.
    ①relever ②P5 ③le dossier programmes/ ④— ⑤la liste [(fichier, ligne, nom)] ⑥ast de chaque *.py : un nom, un
    attribut, un texte ou un alias EXACTEMENT égal à l'un des `ENTREES_D_EPREUVE` (getattr compris) ; dans le banc, une
    référence située DANS le corps d'une de ces entrées est permise (`largeur_pour_une_epreuve` appelle l'écrivain) ⑦—
    ⑧condition ③ du superviseur du 05-12-2026 à 03h58 : c'est la seule voie d'une largeur d'essai vers une racine de
    production SANS .git (la moulinette, A-861) ; lot C9a : la déclaration jetable non plus ne sert qu'aux épreuves
    ⑨un appel construit (texte assemblé) n'est pas vu ⑩lit ⑪rend. [rend: 1] [sort: non]"""
    import ast
    trouves = []
    for nom in sorted(os.listdir(dossier_programmes)):
        if not nom.endswith(".py"):
            continue
        arbre = ast.parse(open(os.path.join(dossier_programmes, nom), encoding="utf-8").read(), filename=nom)
        permis = [(n.lineno, n.end_lineno) for n in ast.walk(arbre) if nom == FICHIER_DU_BANC
                  and isinstance(n, ast.FunctionDef) and n.name in ENTREES_D_EPREUVE]
        for n in ast.walk(arbre):
            for cle in ENTREES_D_EPREUVE:
                if (isinstance(n, ast.Name) and n.id == cle) \
                        or (isinstance(n, ast.Attribute) and n.attr == cle) \
                        or (isinstance(n, ast.Constant) and n.value == cle) \
                        or (isinstance(n, ast.alias) and n.name == cle):
                    ligne = getattr(n, "lineno", 0)
                    if not any(a <= ligne <= b for a, b in permis):
                        trouves.append((nom, ligne, cle))
    return trouves


def p5(M, racine):
    """P5 — aucun programme de programmes/ n'appelle l'écrivain d'essai hors de sa définition (analyse ast) ; la
    définition existe une fois, dans le banc. ①éprouver ②main ③M, racine ④— ⑤aucune ⑥`appels_de_l_ecrivain_d_essai`
    ⑦— ⑧condition ③ ⑨— ⑩lit ⑪rend. [rend: 0] [sort: non]"""
    import ast
    prog = os.path.join(racine, "programmes")
    defs = []
    for nom in sorted(os.listdir(prog)):
        if nom.endswith(".py"):
            arbre = ast.parse(open(os.path.join(prog, nom), encoding="utf-8").read())
            defs += [(nom, n.name) for n in ast.walk(arbre)
                     if isinstance(n, ast.FunctionDef) and n.name in ENTREES_D_EPREUVE]
    appels = appels_de_l_ecrivain_d_essai(prog)
    ok("P5 aucun appel de %s dans programmes/ hors du banc (ast) ; une seule définition de chacune, dans le banc"
       % (ENTREES_D_EPREUVE,), not appels and sorted(defs) == sorted((FICHIER_DU_BANC, e) for e in ENTREES_D_EPREUVE),
       "appels %s · définitions %s" % (appels, defs))


def p6(M, racine):
    """P6 — `largeur_d_essai_presente` : le vrai fichier → faux ; « 0,50 » sans marque → faux ; « 0,45 » sans marque →
    vrai (valeur hors des candidates). ①éprouver ②main ③M, racine ④— ⑤aucune ⑥réécrire la valeur dans une copie
    ⑦probabilité ⑧condition ④ : la fuite se voit deux fois ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    r0 = B.largeur_d_essai_presente(racine)
    ok("P6 le vrai fichier des seuils (« EN ATTENTE », ou chiffré par --fixer-la-largeur) : pas une largeur d'essai",
       r0[0] is False, r0)
    texte_essai = ("%.2f" % B.LARGEUR_D_ESSAI).replace(".", ",")
    for v, attendu in (("0,50", False), (texte_essai, True)):
        d = _copie_jetable(racine)
        try:
            _poser_la_valeur(os.path.join(d, SEUILS_REL), v)
            r = B.largeur_d_essai_presente(d)
            ok("P6 « %s » SANS marque : largeur d'essai = %s" % (v, attendu), r[0] is attendu
               and M["C"].largeur_du_filtre_large(d)[0] is not None, r)
        finally:
            shutil.rmtree(d, ignore_errors=True)


# ═══ P7 à P9, E11 — LOT C9a (05-12-2026 ; RELU de Cowork 949295b93, défauts C9-20, C9-21, SC-1 ; superviseur R-759
# SUPERVISEUR_C9.md ; A-1309). ═══
IDENTITE_GIT = ("-c", "user.name=epreuve-e42", "-c", "user.email=epreuve@invalid", "-c", "commit.gpgsign=false")


def _sortie_git(d, *args):
    """①git jetable, sortie ②P7 ③dossier, arguments ④— ⑤(code, sortie) ⑥comme `_git` ⑦— ⑧lire `status` ⑨— ⑩lance git
    ⑪rend ; 60 s au plus. [rend: 2] [sort: non]"""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    r = subprocess.run(["git", "-C", d] + list(args), capture_output=True, text=True, timeout=60, env=env)
    return r.returncode, r.stdout


def _vrai_depot_fabrique(racine, ou, fichiers_en_plus=None):
    """Fabrique un dépôt git qui JOUE le vrai dépôt : les vrais seuils (ligne « EN ATTENTE »), les vrais réglages (qui
    nomment l'adresse GitHub du dépôt commun), un commit. ①fabriquer ②P7 ③racine, dossier, {nom : texte} à engager en
    plus ④git ⑤le chemin ⑥copier sans déclarer, init, add, commit ⑦— ⑧R-732 : les vrais fichiers ; un VRAI clone porte
    toujours un commit ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 1] [sort: non]"""
    os.makedirs(os.path.join(ou, "donnees"))
    shutil.copy(os.path.join(racine, SEUILS_REL), os.path.join(ou, SEUILS_REL))
    _poser_la_valeur(os.path.join(ou, SEUILS_REL), VALEUR_EN_ATTENTE_REELLE)
    shutil.copy(os.path.join(racine, REGLAGES_REL), os.path.join(ou, REGLAGES_REL))
    for nom, texte in (fichiers_en_plus or {}).items():
        open(os.path.join(ou, nom), "w", encoding="utf-8").write(texte)
    _git(ou, "init", "-q")
    _git(ou, "add", "-A")
    _git(ou, *(IDENTITE_GIT + ("commit", "-q", "-m", "vrai dépôt joué")))
    return ou


def p7(M, racine):
    """P7 — C9-20 : les cas A, C, D, H de l'attaque de Cowork (attaques_s8/attaque_fuite.py, RELU 949295b93 : tous
    ÉCRITS avant le lot C9a) sont REFUSÉS, fichier et arbre intacts ; P7b la déclaration refuse un vrai clone (il porte un
    commit) et une copie posée dans un clone ; P7c une marque ENGAGÉE à la racine d'un dépôt (même au bon chemin) ne
    vaut rien ; P7d une copie (cp -r) d'une racine jetable ne l'est pas ; P7e déclarer un sous-dossier ne marque pas le
    dépôt. ①éprouver ②main ③M, racine ④git, les vrais réglages nomment une adresse « ://github.com/ » ⑤aucune ⑥fabriquer
    le dépôt joué X, le cloner (origine locale ; « upstream » = l'adresse ; www.github.com), poser ⑦— ⑧C9-20 : « une
    adresse ne dit pas jetable » ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    _C2, _J, TR = B._modules_de_l_ecrivain_d_essai()
    adresse = TR._reglage(racine, "depot_des_regards", TR.ADRESSE)[0]["valeur"]
    w = tempfile.mkdtemp(prefix="largeur_essai_fuite_")
    try:
        X = _vrai_depot_fabrique(racine, os.path.join(w, "X"))
        A, Cc, D = os.path.join(w, "A"), os.path.join(w, "C"), os.path.join(w, "D")
        www = adresse.replace("://github.com/", "://www.github.com/", 1)
        ok("P7 fabrication : clones A (origine locale), C (« upstream » = l'adresse du dépôt commun), D (www.github.com)",
           _git(w, "clone", "-q", X, A) == 0 and _git(w, "clone", "-q", "-o", "upstream", X, Cc) == 0
           and _git(Cc, "remote", "set-url", "upstream", adresse) == 0 and _git(w, "clone", "-q", X, D) == 0
           and _git(D, "remote", "set-url", "origin", www) == 0 and www != adresse, www != adresse)
        H = os.path.join(A, "sous")
        os.makedirs(os.path.join(H, "donnees"))
        shutil.copy(os.path.join(A, SEUILS_REL), os.path.join(H, SEUILS_REL))
        shutil.copy(os.path.join(A, REGLAGES_REL), os.path.join(H, REGLAGES_REL))
        for nom, d in (("A clone, origine = chemin local", A), ("C clone, adresse GitHub sous « upstream »", Cc),
                       ("D clone, origine www.github.com", D), ("H copie sans .git posée DANS le clone A", H)):
            h0 = _sha(os.path.join(d, SEUILS_REL))
            r = _refuse(B, d)
            st = _sortie_git(d, "status", "--porcelain")[1]
            ok("P7 cas %s : refus (non déclarée jetable), fichier intact, rien de modifié au clone" % nom,
               r is not None and "NON DÉCLARÉE JETABLE" in r and _sha(os.path.join(d, SEUILS_REL)) == h0
               and "M " not in st and " M" not in st, (r or "ÉCRIT")[:160] + " | status " + st[:80])
        r = None
        try:
            B.declarer_une_racine_jetable(A)
        except B.LargeurDEssaiRefusee as ex:
            r = str(ex)
        ok("P7b déclarer jetable un VRAI clone (il porte un commit) : refus, aucune marque", r is not None
           and "porte déjà un commit" in r and B.racine_jetable(A)[0] is False, r)
        r = None
        try:
            B.declarer_une_racine_jetable(H)
        except B.LargeurDEssaiRefusee as ex:
            r = str(ex)
        ok("P7b déclarer jetable une copie posée DANS un clone : refus (sous-dossier)", r is not None
           and "SOUS-DOSSIER" in r and B.racine_jetable(H)[0] is False, r)
        # P7c : la marque ENGAGÉE à la racine d'un dépôt, au chemin même du clone : ignorée dans un dépôt git
        K = os.path.join(w, "K")
        X2 = _vrai_depot_fabrique(racine, os.path.join(w, "X2"),
                                  {B.NOM_DE_LA_MARQUE_JETABLE: os.path.realpath(w) + os.sep + "K\n"})
        _git(w, "clone", "-q", X2, K)
        r = _refuse(B, K)
        ok("P7c clone dont la marque est ENGAGÉE à sa racine, au bon chemin : non jetable, refus",
           os.path.isfile(os.path.join(K, B.NOM_DE_LA_MARQUE_JETABLE)) and B.racine_jetable(K)[0] is False
           and r is not None and "NON DÉCLARÉE JETABLE" in r, (B.racine_jetable(K), r))
        # P7d : cp -r d'une racine jetable sans git → la marque nomme l'ancienne racine
        J0 = _copie_jetable(racine)
        J1 = os.path.join(w, "J1")
        try:
            shutil.copytree(J0, J1)
            r = _refuse(B, J1)
            ok("P7d copie (cp -r) d'une racine jetable : la marque nomme l'ancienne, refus", B.racine_jetable(J0)[0] is True
               and B.racine_jetable(J1)[0] is False and r is not None and "NON DÉCLARÉE JETABLE" in r,
               (B.racine_jetable(J1), r))
        finally:
            shutil.rmtree(J0, ignore_errors=True)
        # P7e : un dépôt NEUF non déclaré ; déclarer son sous-dossier → refus, et le dépôt reste non jetable
        G = os.path.join(w, "G")
        os.makedirs(os.path.join(G, "sous"))
        _git(G, "init", "-q")
        r = None
        try:
            B.declarer_une_racine_jetable(os.path.join(G, "sous"))
        except B.LargeurDEssaiRefusee as ex:
            r = str(ex)
        ok("P7e déclarer le sous-dossier d'un dépôt neuf : refus, le dépôt n'est PAS marqué", r is not None
           and B.racine_jetable(G)[0] is False, (r, B.racine_jetable(G)))
    finally:
        shutil.rmtree(w, ignore_errors=True)


def _trier(M, d, lignes, cond=(("gain_net_euros_70", ">", 0.0),)):
    """Lance `main` de TRIER sur la racine `d` (seuils et tableaux déjà écrits), lectures du critère, des résultats et
    de la frontière remplacées comme en E5. ①lancer ②P8, P9, E11 ③modules, racine, lignes, critère ④`d` porte les seuils
    ⑤(code, fichier écrit ?, sortie, lignes écrites) ⑥sys.argv, sortie capturée ⑦— ⑧le vrai `main`, ses gardes comprises
    ⑨— ⑩écrit TRI.csv sous `d` ⑪rend. [rend: 4] [sort: non]"""
    import contextlib
    import csv
    import io
    T = M["T"]
    f_out = os.path.join(d, "TRI.csv")
    if os.path.exists(f_out):
        os.remove(f_out)
    av = (T.lire_le_critere, T.lire_les_resultats, T.frontiere_attendue, sys.argv)
    T.lire_le_critere = lambda r: (list(cond), T.STATUT_PROVISOIRE, "épreuve")
    T.lire_les_resultats = lambda f, c: lignes
    T.frontiere_attendue = lambda r, l: "2019-01-02"
    sys.argv = ["TRIER", d, f_out, os.path.join(d, "R.csv")]
    tampon = io.StringIO()
    try:
        with contextlib.redirect_stdout(tampon):
            code = T.main()
    finally:
        T.lire_le_critere, T.lire_les_resultats, T.frontiere_attendue, sys.argv = av
    ecrites = list(csv.DictReader(open(f_out, encoding="utf-8"))) if os.path.exists(f_out) else []
    return code, os.path.exists(f_out), tampon.getvalue(), ecrites


def p8(M, racine):
    """P8 — la garde de TRIER (lot C9a ; C9-20, résiduel « tri le même jour qu'une fuite ») : une largeur d'ESSAI dans une
    racine NON déclarée jetable → ARRÊT, rien d'écrit ; la même, posée dans une racine déclarée → tri ; une COPIE (cp -r)
    de cette racine → ARRÊT ; une vraie largeur chiffrée sans marque, racine non déclarée → tri (la production).
    ①éprouver ②main ③M, racine ④— ⑤aucune ⑥`_trier` ⑦— ⑧la marque dit à TRIER s'il tourne dans une copie ⑨— ⑩écrit sous
    /tmp ⑪rend. [rend: 0] [sort: non]"""
    B, CT = M["B"], M["CT"]
    lignes = [_ligne_tri(CT, id_version="V%d" % i, empreinte_des_reglages="e%d" % i, versions_dans_l_essai="3")
              for i in range(3)]
    texte_essai = ("%.2f" % B.LARGEUR_D_ESSAI).replace(".", ",")
    for nom, poser, declarer, attendu in (
            ("largeur d'essai SANS marque, racine NON déclarée", texte_essai, False, (1, False)),
            ("vraie largeur 0,50 sans marque, racine NON déclarée (la production)", "0,50", False, (0, True))):
        d = _copie_jetable(racine, declarer=declarer)
        try:
            _poser_la_valeur(os.path.join(d, SEUILS_REL), poser)
            code, ecrit, sortie, _l = _trier(M, d, lignes)
            ok("P8 %s : code %d, %s" % (nom, attendu[0], "écrit" if attendu[1] else "rien d'écrit"),
               (code, ecrit) == attendu and (code == 0 or "NON déclarée jetable" in sortie),
               "%r %s" % ((code, ecrit), sortie.strip().splitlines()[-1:] if sortie.strip() else ""))
        finally:
            shutil.rmtree(d, ignore_errors=True)
    d = _copie_jetable(racine)
    w = tempfile.mkdtemp(prefix="largeur_essai_copie_")
    try:
        B.poser_une_largeur_d_essai(d)
        code, ecrit, sortie, _l = _trier(M, d, lignes)
        ok("P8 largeur d'essai POSÉE dans une racine déclarée : tri, code 0", (code, ecrit) == (0, True),
           sortie.strip().splitlines()[-1:])
        cp = os.path.join(w, "copie")
        shutil.copytree(d, cp)
        code, ecrit, sortie, _l = _trier(M, cp, lignes)
        ok("P8 copie (cp -r) de cette racine : la marque nomme l'autre, ARRÊT, rien d'écrit",
           (code, ecrit) == (1, False) and "NON déclarée jetable" in sortie, sortie.strip().splitlines()[-1:])
    finally:
        shutil.rmtree(d, ignore_errors=True)
        shutil.rmtree(w, ignore_errors=True)


def p9(M, racine):
    """P9 — SC-1 : `largeur_pour_une_epreuve` rend la VRAIE largeur sans rien poser quand la ligne est chiffrée (après
    `--fixer-la-largeur`), pose la largeur d'essai quand elle attend (et TRIER trie), refuse une seconde pose et une
    racine non déclarée. ①éprouver ②main ③M, racine ④— ⑤aucune ⑥copies « 0,50 » (source sans marque) et « EN ATTENTE »
    ⑦probabilité ⑧SC-1 du superviseur : les cinq appelants passent par elle ⑨— ⑩écrit sous /tmp ⑪rend.
    [rend: 0] [sort: non]"""
    B, CT = M["B"], M["CT"]

    def appel(d):
        """①appeler ②P9 ③racine ④— ⑤(valeur, refus) ⑥rattrape tout (une exception est un résultat ici) ⑦— ⑧— ⑨— ⑩peut
        écrire ⑪rend. [rend: 2] [sort: non]"""
        try:
            return B.largeur_pour_une_epreuve(d), None
        except Exception as ex:  # noqa: BLE001 — le refus attendu ET toute autre erreur sont des résultats
            return None, "%s: %s" % (type(ex).__name__, ex)
    d = _copie_jetable(racine)
    try:
        _poser_la_valeur(os.path.join(d, SEUILS_REL), "0,50")
        h0 = _sha(os.path.join(d, SEUILS_REL))
        v, r = appel(d)
        ok("P9 ligne CHIFFRÉE (0,50, source sans marque) : rend 0,5, rien n'est posé", v == 0.5 and r is None
           and _sha(os.path.join(d, SEUILS_REL)) == h0 and B.largeur_d_essai_presente(d)[0] is False, (v, r))
    finally:
        shutil.rmtree(d, ignore_errors=True)
    d = _copie_jetable(racine)
    try:
        v, r = appel(d)
        lignes = [_ligne_tri(CT, id_version="V%d" % i, empreinte_des_reglages="e%d" % i, versions_dans_l_essai="3")
                  for i in range(3)]
        code, ecrit, sortie, _l = _trier(M, d, lignes)
        ok("P9 ligne « EN ATTENTE », racine déclarée : pose la largeur d'essai, TRIER trie", v == B.LARGEUR_D_ESSAI
           and r is None and B.largeur_d_essai_presente(d)[0] is True and (code, ecrit) == (0, True),
           (v, r, code, sortie.strip().splitlines()[-1:]))
        v2, r2 = appel(d)
        ok("P9 seconde demande sur la même copie : refus (double pose)", v2 is None and r2 is not None
           and "DÉJÀ une largeur d'essai" in r2, r2)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    d = _copie_jetable(racine, declarer=False)
    try:
        v, r = appel(d)
        ok("P9 ligne « EN ATTENTE », racine NON déclarée : refus", v is None and r is not None
           and "NON DÉCLARÉE JETABLE" in r, r)
    finally:
        shutil.rmtree(d, ignore_errors=True)


def _tableau(chemin, strategie, essai, tp, rangs=None):
    """Écrit un tableau des variables de déclinaison (format de DECLINER) : objectif variable, stop, durée, univers fixes
    d'une valeur. ①fabriquer ②E11 ③chemin, stratégie, essai, valeurs de tp (texte « 2;3;4 ») ④— ⑤aucune ⑥csv ⑦pourcents
    ⑧les versions d'un essai = le produit des valeurs ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    import csv
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w_ = csv.writer(f, lineterminator="\n")
        w_.writerow(["strategie", "essai", "parametre", "valeur_fiche", "valeurs_a_essayer", "unite", "jouable", "raison",
                     "valide_par", "prepare_le"])
        for p, vf, va in (("tp", tp.split(";")[0], tp), ("sl", "2", "2"), ("horizon", "5", "5"),
                          ("univers", "TTE", "TTE")):
            w_.writerow([strategie, essai, p, vf, va, "", "OUI", "épreuve", "Jean-Luc le 05-12-2026", "2026-12-05 05h00"])


def e11(M, racine):
    """E11 — C9-21, option 2 d'A-1309 (lot C9a) : un essai trié doit rejouer TOUTES les versions des autres essais
    déclarés de la même stratégie, sinon TRIER s'arrête. Cas du RELU de Cowork : un 2e essai de 3 versions DIFFÉRENTES
    d'une idée qui en a déjà 3 ; sa version à p70 = 0,20 passerait la barre 1/3 = 0,333 de son essai, elle échouerait
    à 1/6 = 0,1667 → ARRÊT. ①éprouver ②main ③M, racine ④— ⑤aucune ⑥tableaux fabriqués au dossier des déclinaisons ;
    `_trier` ; (g) le VRAI tableau d'IND-001-RETEST E01 (R-732) recopié sous E02, entier puis amputé ⑦versions ⑧A-781 :
    N = versions ESSAYÉES de l'idée ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    T, CT = M["T"], M["CT"]
    dos = lambda d: os.path.join(d, T.DOSSIER_DES_DECLINAISONS)  # noqa: E731
    nom = lambda e: T.PREFIXE_DES_DECLINAISONS + "S_%s.csv" % e  # noqa: E731

    def lignes_de(essai, n, p70s=None):
        """①lignes de résultats ②E11 ③essai, nombre, p70 ④— ⑤liste ⑥_ligne_tri ⑦— ⑧— ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
        return [_ligne_tri(CT, id_version="S-%s-%04d" % (essai, i), essai=essai, empreinte_des_reglages="%s%d" % (essai, i),
                           versions_dans_l_essai=str(n), p70=(p70s or {}).get(i, "0.001")) for i in range(n)]
    cas = (("a", {"E01": "2;3;4", "E02": "2;3;4;5"}, "E02", 4, None, 0, "E02 rejoue les 3 versions d'E01 et en ajoute une : tri"),
           ("b", {"E01": "2;3;4", "E02": "5;6;7"}, "E02", 3, {0: "0.20"}, 1,
            "E02 de 3 versions DIFFÉRENTES (dont p70 = 0,20) d'une idée qui en a déjà 3 : ARRÊT, rien d'écrit"),
           ("c", {"E01": "2;3;4", "E02": "2;3;4;5"}, "E01", 3, None, 1, "trier E01 seul quand E02 l'englobe : ARRÊT"),
           ("d", {"E01": "2;3;4"}, "E03", 3, None, 1, "un essai trié SANS tableau, quand E01 est déclaré : ARRÊT"),
           ("f", {"E01": "2;3;4"}, "E01", 3, None, 0, "un seul essai déclaré, le trié (IND-001-RETEST aujourd'hui) : tri"))
    for code_cas, tableaux, trie, n, p70s, attendu, libelle in cas:
        d = _copie_jetable(racine)
        try:
            _poser_la_valeur(os.path.join(d, SEUILS_REL), "0,50")
            for e, tp in tableaux.items():
                _tableau(os.path.join(dos(d), nom(e)), "S", e, tp)
            code, ecrit, sortie, ecrites = _trier(M, d, lignes_de(trie, n, p70s))
            ok("E11%s %s" % (code_cas, libelle), code == attendu and ecrit == (attendu == 0)
               and (attendu == 0 or "ARRÊT (E4-2, A-781)" in sortie),
               "code %d ; %s ; retenues %s" % (code, " | ".join(l for l in sortie.splitlines() if "ARRÊT" in l)[:220],
                                              [l["id_version"] for l in ecrites]))
        finally:
            shutil.rmtree(d, ignore_errors=True)
    # (g) le VRAI tableau d'IND-001-RETEST (sans stop, « aucune », quand jouer : la normalisation réelle)
    vrai = os.path.join(racine, T.DOSSIER_DES_DECLINAISONS, T.PREFIXE_DES_DECLINAISONS + "IND-001-RETEST_E01.csv")
    d = tempfile.mkdtemp(prefix="e42_e11_")
    try:
        import DECLINER_LES_STRATEGIES as DL
        os.makedirs(dos(d))
        brut = open(vrai, encoding="utf-8").read()
        shutil.copy(vrai, os.path.join(dos(d), os.path.basename(vrai)))
        n_vrai = len(DL.decliner(DL.lire_tableau(vrai))[1])
        e02 = os.path.join(dos(d), T.PREFIXE_DES_DECLINAISONS + "IND-001-RETEST_E02.csv")
        open(e02, "w", encoding="utf-8").write(brut.replace("IND-001-RETEST,E01,", "IND-001-RETEST,E02,"))
        m_entier = T.essais_de_l_idee_non_rejoues(d, "IND-001-RETEST", ["E02"], n_vrai)
        import csv as _csv
        lig = list(_csv.DictReader(open(e02, encoding="utf-8")))
        tp = next(l for l in lig if l["parametre"] == "tp")
        tp["valeurs_a_essayer"] = ";".join(tp["valeurs_a_essayer"].split(";")[1:])
        with open(e02, "w", encoding="utf-8", newline="") as f:
            w_ = _csv.DictWriter(f, fieldnames=list(lig[0]), lineterminator="\n")
            w_.writeheader()
            w_.writerows(lig)
        n_ampute = len(DL.decliner(DL.lire_tableau(e02))[1])
        m_ampute = T.essais_de_l_idee_non_rejoues(d, "IND-001-RETEST", ["E02"], n_ampute)
        ok("E11g VRAI tableau d'IND-001-RETEST E01 (%d versions) recopié sous E02 : rien n'arrête ; E02 sans son premier "
           "objectif (%d versions) : ARRÊT" % (n_vrai, n_ampute), m_entier == [] and len(m_ampute) == 1
           and "n'est pas rejoué" in m_ampute[0] and n_ampute < n_vrai, (m_entier, m_ampute[:1]))
    finally:
        shutil.rmtree(d, ignore_errors=True)


# LA VRAIE LIGNE D'E12 (R-732) : la version RAB-IND-001-RETEST-E01-0897, recopiée TELLE QUELLE du bloc de tranche de
# RepABT13 (passage GitHub 50079280237, tranches de la mesure 50092219395 ; lue le 17-12-2026 par un programme hors
# dépôt qui décode les blocs « BLOC DE TRANCHE ») : l'une des 21 versions à p70 VIDE, gain des 70 % positif et zéro type
# de marché perdant que l'économètre (passe 5 des experts, 17-12-2026) a trouvées rangées sous « p70 < 1/N ».
LIGNE_REELLE_E12 = json.loads('{"aplatissement_70": "7.9131777706153503", "asymetrie_70": "0.058456862019471811", "bareme": "REEL", "cours_joues": "temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv", "embargo_seances": "21", "empreinte_de_la_fiche": "1d6982a91b76ed86", "empreinte_des_cours": "5aba94e9f07739dc", "empreinte_des_reglages": "30a31d63700b8b1b", "empreinte_du_bareme": "bde438d9b95e6d8d", "essai": "E01", "fin_ecrite_dans_la_fiche": "2018-05-11", "frontiere_70_30": "2012-11-02", "gain_net_euros": "352846.63", "gain_net_euros_70": "287574.59", "gain_net_euros_70_apres_coup_BAISSE_AGITEE": "0.00", "gain_net_euros_70_apres_coup_BAISSE_CALME": "-174839.14", "gain_net_euros_70_apres_coup_HAUSSE_AGITEE": "3654.46", "gain_net_euros_70_apres_coup_HAUSSE_CALME": "458759.28", "gain_net_euros_70_apres_coup_INCONNU": "0.00", "gain_net_euros_70_jour_meme_BAISSE_AGITEE": "0.00", "gain_net_euros_70_jour_meme_BAISSE_CALME": "0.00", "gain_net_euros_70_jour_meme_HAUSSE_AGITEE": "0.00", "gain_net_euros_70_jour_meme_HAUSSE_CALME": "287574.59", "gain_net_euros_70_jour_meme_INCONNU": "0.00", "gain_net_euros_a_part_fin_des_donnees": "-372326.46", "horizon": "aucune", "id_version": "RAB-IND-001-RETEST-E01-0897", "operations": "268", "operations_70": "268", "operations_70_apres_coup_BAISSE_AGITEE": "0", "operations_70_apres_coup_BAISSE_CALME": "24", "operations_70_apres_coup_HAUSSE_AGITEE": "1", "operations_70_apres_coup_HAUSSE_CALME": "243", "operations_70_apres_coup_INCONNU": "0", "operations_70_au_dela_de_l_alerte": "77", "operations_70_jour_meme_BAISSE_AGITEE": "0", "operations_70_jour_meme_BAISSE_CALME": "0", "operations_70_jour_meme_HAUSSE_AGITEE": "0", "operations_70_jour_meme_HAUSSE_CALME": "268", "operations_70_jour_meme_INCONNU": "0", "operations_70_retirees_par_la_purge": "0", "operations_a_part_fin_des_donnees": "9", "p70": "", "p_action_au_hasard_70": "0.385", "p_hasard_70": "", "p_revente_au_hasard_70": "0.075", "periode_debut": "2000-01-03", "periode_fin": "2012-08-22", "placements_log10_hasard_70": "", "raison_e4_2_70": "p70 : période de 3230 jours pour des blocs de 2991 jours : moins de 5 blocs, le calcul n\'a pas de sens ; hasard : 49949 opération(s) dans une grappe non placée faute d\'actions permises : en 1000 essais, aucun tirage d\'actions toutes permises (dans l\'indice) aux jours de leu", "raison_effet_70": "", "raison_origine_du_gain_70": "", "reussite_pourcents_exacte": "96.641791", "reussite_pourcents_exacte_70": "96.641791", "seances_de_la_courbe_70": "3260", "sharpe_par_seance_70": "0.0019322639720382464", "sl": "sans stop", "strategie": "RAB-IND-001-RETEST", "tirages_action_au_hasard_70": "199", "tirages_hasard_70": "", "tirages_revente_au_hasard_70": "199", "tp": "0.03", "types_de_marche_figes": "TYPES DE MARCHÉ FIGÉS : donnees/types_de_marche/TYPES_DE_MARCHE_FIGES_REPETITION_A_BLANC.csv @ e4ca113b81d1d973", "types_perdants_70": "0", "univers": "COMPOSITION DU JOUR", "versions_dans_l_essai": "3150"}')


def e12(M, racine):
    """E12 — CONDITION 4 DE L'ÉCONOMÈTRE (passe 5 des experts, 17-12-2026 ; A-1518) : une moitié d'E4-2 NON MESURÉE se
    compte sous la barre « non mesurable », jamais sous la barre chiffrée qu'elle n'a pas affrontée.
    ① RÔLE — Éprouver la barre notée par `TRIER_LES_VARIANTES.passe_le_critere`. ② CONTEXTE D'APPEL — `main`
    (« --seule=E12 » pour un sabotage). ③ ENTRÉE — M (modules), racine. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune
    valeur. [rend: 0] ⑥ TRAITEMENT — E12a la VRAIE ligne (LIGNE_REELLE_E12, p70 vide, gain > 0, 0 type perdant) sous
    N = 3 150 et la largeur 0,5 de la mesure → ne passe pas, non mesurable, barre « non mesurable » · E12b témoin : la
    même ligne, p70 0,03 (mesurée, ≥ 1/N) → barre « p70 < 1/N » · E12c p70 sous 1/N, jour au hasard vide → barre
    « filtre large », INCHANGÉE · E12d témoin : jour au hasard mesuré 0,6 ≥ largeur → « filtre large » ·
    E12e gain négatif ET p70 vide → « gain (critère du tri) » : la première barre qui écarte reste.
    ⑦ UNITÉ — probabilités, euros. ⑧ POURQUOI — Économètre, passe 5 : « 21 p70 vide […] rangées sous une barre chiffrée
    qu'elles n'ont jamais affrontée » ; « épreuve sabotée qui rougit au retour en arrière » (sabotages E12 de SABOTAGES).
    ⑨ CE QUI CLOCHE — Les non-mesurables des barres E4-3, gain et filtre large restent comptées sous ces barres (ordre
    du jugement, « cela se défend » selon le même expert pour E4-3 et le gain ; pour le filtre large, S-BEB27 des
    propriétés de la chaîne attend « toutes écartées au filtre large » sous DÉL-D38 : à trancher à part, A-1518). ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    T, CT = M["T"], M["CT"]
    cond = [("gain_net_euros_70", ">", 0.0)]
    b = {"N": 3150, "largeur": 0.5}

    def barre_de(ligne):
        """①la barre notée ②E12 ③ligne ④— ⑤(passe, non mesurable, barre) ⑥passe_le_critere ⑦— ⑧— ⑨— ⑩— ⑪rend.
        [rend: 1] [sort: non]"""
        barre = []
        passe, nm, _ = T.passe_le_critere(ligne, cond, b, barre)
        return passe, nm, barre
    reel = dict(LIGNE_REELLE_E12)
    obtenu = barre_de(reel)
    ok("E12a vraie ligne RAB-IND-001-RETEST-E01-0897 (p70 vide) → barre « non mesurable »",
       obtenu == (False, True, [T.BARRE_NON_MESURABLE]), repr(obtenu))
    obtenu = barre_de(dict(reel, p70="0.03"))
    ok("E12b témoin : la même ligne, p70 0,03 mesurée → barre « p70 < 1/N »",
       obtenu == (False, True, [T.BARRE_P70]), repr(obtenu))
    obtenu = barre_de(_ligne_tri(CT, p70="0.0001", p_hasard_70="", tirages_hasard_70="", versions_dans_l_essai="3150"))
    ok("E12c p70 sous 1/N, jour au hasard vide → barre « filtre large », INCHANGÉE (S-BEB27 l'attend ; ⑨)",
       obtenu == (False, True, [T.BARRE_FILTRE_LARGE]), repr(obtenu))
    obtenu = barre_de(_ligne_tri(CT, p70="0.0001", p_hasard_70="0.6", versions_dans_l_essai="3150"))
    ok("E12d témoin : jour au hasard mesuré 0,6 ≥ largeur → barre « filtre large »",
       obtenu == (False, False, [T.BARRE_FILTRE_LARGE]), repr(obtenu))
    obtenu = barre_de(dict(reel, gain_net_euros_70="-10.00"))
    ok("E12e gain négatif et p70 vide → la première barre, « gain (critère du tri) », reste",
       obtenu == (False, True, [T.BARRE_GAIN]), repr(obtenu))


def e13(M, racine):
    """E13 — UN CONTRÔLE MUET N'EST PAS UN REFUS (29-12-2026, relecture D1 ; A-1668) : le vrai tri compte à part les versions que la
    comparaison à météo égale n'a pas jugées, avec leur raison, et la fiche ne dit jamais d'elles « il ne fait pas mieux ».
    ① éprouver ② main ③ modules, racine ④ — ⑤ aucune ⑥ neuf lignes : 1 passe, 1 refusée (p 0,6), 2 à prix fixé, 2 actions remuantes aux
    chiffres différents, 1 à 12 achats, 1 à l'ancien calcul, 1 à prix fixé mais écartée AVANT par son gain ; comptes faits à la main
    ⑦ versions ⑧ Jean-Luc, 28-12-2026 à 23h02 ⑨ — ⑩ écrit, efface ⑪ rend. [rend: 0] [sort: non]"""
    import FAIRE_LA_FICHE_COMPLETE as FC
    import MODULE_JUGEMENT as J
    T, CT = M["T"], M["CT"]
    muet = lambda raison, **k: dict({CT.COLONNE_P_HASARD_70: "", CT.COLONNE_TIRAGES_HASARD_70: "", CT.COLONNE_RAISON_E4_2_70: "hasard : " + raison}, **k)  # noqa: E731
    fixe = J.PRIX_FIXE_NE_PROUVE_RIEN[:151]
    cas = [{}, {CT.COLONNE_P_HASARD_70: "0.6"}, muet(fixe), muet(fixe)] + [muet(J.DEBUT_TROP_REMUANTES + " (bêta %s, barre 1,06)" % x) for x in ("1,12", "1,3")] + [
        muet(J.DEBUT_PAS_ASSEZ_D_ACHATS + " : 12, il en faut 20"), {CT.COLONNE_TIRAGES_HASARD_70: "199"}, muet(fixe, gain_net_euros_70="-5.00")]
    lignes = [_ligne_tri(CT, id_version="V%d" % i, empreinte_des_reglages="e%d" % i, versions_dans_l_essai="9", **k) for i, k in enumerate(cas)]
    d = tempfile.mkdtemp(prefix="e42_muet_")
    try:
        os.makedirs(os.path.join(d, "donnees"))
        shutil.copy(os.path.join(racine, CT.SEUILS_EN_ATTENTE_DU_REGISTRE), os.path.join(d, CT.SEUILS_EN_ATTENTE_DU_REGISTRE))
        code, _e, sortie, ecrites = _trier(M, d, lignes)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    dits = sorted((x.split(" : ")[-1], x.split(" — ")[1][:14]) for x in sortie.splitlines() if T.MARQUE_DU_FILTRE_NON_MESURE in x)
    ok("E13a le tri compte à part les muettes : 2 à prix fixé, 2 remuantes réunies, 1 à 12 achats, 1 à l'ancien calcul", code == 0 and len(ecrites) == 1 and dits == sorted(
        [("2 version(s)", "achat à prix f"), ("2 version(s)", "actions acheté"), ("1 version(s)", "pas assez d'ac"), ("1 version(s)", "ancien calcul,")]), repr(dits))
    r = FC.raison_du_tri(sortie, 9, 1)
    ok("E13b la fiche : 1 seule « ne fait pas mieux », 2 « ne prouve rien », 1 au gain", "1 (il ne fait pas mieux qu'un placement" in r and "2 (il achète à prix fixé" in r
       and "ne prouve rien)" in r and "2 (les actions achetées bougent plus fort" in r and "1 (son gain" in r and "1 (il y a trop peu" in r and "ancien calcul : à refaire" in r, r)
    r = FC.raison_du_tri(sortie.replace(T.MARQUE_DU_FILTRE_NON_MESURE, "AUTRE"), 9, 1)
    ok("E13c un tri d'avant, sans ce compte : « ou cette comparaison n'a pas pu se faire »", "7 (il ne fait pas mieux" in r and "n'a pas pu se faire" in r, r)


EPREUVES = {"E1": e1, "E2": e2, "E3": e3, "E4": e4, "E5": e5, "E6": e6, "E7": e7, "E8": e8, "E9": e9, "E10": e10,
            "M1": m1, "E11": e11, "P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5, "P6": p6, "P7": p7, "P8": p8, "P9": p9,
            "E12": e12, "E13": e13}

# LES SABOTAGES (superviseur §5) : (épreuve, fichier, texte exact, remplacement, nom). Chacun doit faire rougir
# son épreuve, sur une copie.
SABOTAGES = [
    ("E13", "programmes/TRIER_LES_VARIANTES.py", "if barre[:1] == [BARRE_FILTRE_LARGE] and", "if False and", "les muettes ne sont plus comptées à part"),
    ("E13", "programmes/TRIER_LES_VARIANTES.py", "if barre[:1] == [BARRE_FILTRE_LARGE] and", "if", "une muette écartée avant par son gain est comptée deux fois"),
    ("E13", "programmes/FAIRE_LA_FICHE_COMPLETE.py", "comptes.get(T.BARRE_FILTRE_LARGE, 0) - sum(muets.values())", "comptes.get(T.BARRE_FILTRE_LARGE, 0)",
     "une muette reste dite « il ne fait pas mieux »"),
    # CONDITION 4 DE L'ÉCONOMÈTRE (A-1518) : le retour en arrière, moitié par moitié, doit faire rougir E12
    ("E12", "programmes/TRIER_LES_VARIANTES.py",
     "        _premiere_barre(barre, BARRE_NON_MESURABLE)\n    elif _C2.juger_la_barre(p70",
     "    elif _C2.juger_la_barre(p70", "p70 vide de nouveau rangée sous « p70 < 1/N »"),
    ("E1", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", 'return ("PASSE" if p < seuil else "BLOQUE"), ""',
     'return ("PASSE" if p <= seuil else "BLOQUE"), ""', "< devient <= dans juger_la_barre"),
    ("E1", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", '    if absentes:\n        return fin(',
     '    if False:\n        return fin(', "garde A-1118 (b) ôtée de mesurer_le_hasard"),
    ("E1", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", '    if meteo["ne_prouve_rien"]:', '    if False:', "ce qui ne prouve rien est jugé"),
    ("E2", "programmes/JOUER_LES_VERSIONS.py", '    ops70 = c.get("operations_70") or []\n    net_resume',
     '    ops70 = list(jugees)\n    net_resume', "toutes les opérations au lieu des 70 %"),
    # lot des manques du juge (05-12-2026) : origine_du_gain_70 et effet_des_70 portent les mêmes trois lignes ; l'ancre
    # s'allonge jusqu'à « net_resume », propre à `condition_e4_2_70` (même sens)
    ("E2", "programmes/JOUER_LES_VERSIONS.py", '    jugees = mod_jug.operations_au_gain_juge(ops)\n    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,\n                              rendre_les_operations=True)\n    ops70 = c.get("operations_70") or []\n    net_resume',
     '    jugees = list(ops)\n    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,\n                              rendre_les_operations=True)\n    ops70 = c.get("operations_70") or []\n    net_resume', "gain sans glissement"),
    ("E2", "programmes/JOUER_LES_VERSIONS.py", "probabilite_que_le_gain_soit_du_hasard(ops70, 1.0 / n_versions if",   # recalé le 25-12-2026 (A-1656)
     "probabilite_que_le_gain_soit_du_hasard(ops70, 1.0 / 16 if", "seuil 1/16 au lieu de 1/N"),
    ("E3", "programmes/JOUER_LES_VERSIONS.py", "_C2.mecanique_du_tirage(J, cours_du_jeu,", "_C2.mecanique_du_tirage(J, cours,",
     "cours entiers au lieu des cours coupés"),
    ("E4", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", "mod_pos, lecture, bareme, recu,", "mod_pos, lecture, bareme, None,",
     "reçu perdu par la mécanique"),
    ("E5", "programmes/TRIER_LES_VARIANTES.py", "    if largeur is None:\n        print(\"ARRÊT (E4-2)",
     "    if largeur is None and False:\n        print(\"ARRÊT (E4-2)", "largeur en attente non arrêtée"),
    ("E6", "donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv", "\nhasard_filtre_large_70,", "\nX_hasard_filtre_large_70,",
     "ligne de seuil retirée (clé inconnue)"),
    ("E6", "programmes/CONTRATS_DES_FICHIERS.py", '"refutation_borne_haute",\n                              "hasard_filtre_large_70")',
     '"refutation_borne_haute")', "clé retirée du contrat"),
    ("E7", "programmes/JOUER_LES_VERSIONS.py", "    import MODULE_CONTROLE_2_DU_HASARD as _C2\n",
     "    import MODULE_CONTROLE_2_DU_HASARD as _C2\n    import TRIER_LES_VARIANTES as _T_SABOTAGE  # noqa\n",
     "un import de plus dans JOUER"),
    ("E7", "programmes/DECLARER_UNE_STRATEGIE.py", "    return sorted(ensemble)\n",
     "    return sorted(x for x in ensemble if not x.endswith('/MODULE_SHARPE_DEGONFLE.py'))\n",
     "un programme que le juge charge est oublié de l'empreinte"),
    ("E7", "programmes/DECLARER_UNE_STRATEGIE.py", "    return sorted(ensemble)\n",
     "    return sorted(x for x in ensemble if not x.endswith('/FORME_D_UN_JETON.py'))\n",
     "un programme chargé par une variable est oublié de l'empreinte"),
    ("E8", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if colonne == SANS_FILTRE:\n        return list(candidats)\n",
     "    if colonne == SANS_FILTRE:\n        return [i for i in candidats if C2_SABOTAGE.juger_la_barre(e4_par_version[i]"
     "['p_hasard70'], e4_par_version[i]['tirages_hasard70'], 1.0)[0] == 'PASSE']\n",
     "« aucun » codé L = 1"),
    ("E9", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "key=lambda L: (comptes[L][\"V\"], float(L)))",
     "key=lambda L: (comptes[L][\"V\"], -float(L)))", "égalité → la plus étroite"),
    ("E10", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", "memoire.setdefault((tp, sl, h, bareme), {})",
     "memoire.setdefault((tp, sl, bareme), {})", "clé de mémoire sans l'horizon"),
    # L'ÉCRIVAIN DE LA LARGEUR D'ESSAI (lot essai-largeur, 05-12-2026 ; superviseur R-759 du 05-12-2026, §3)
    ("P2", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if os.path.islink(chemin):\n        raise LargeurDEssaiRefusee(",
     "    if False:\n        raise LargeurDEssaiRefusee(", "garde du lien symbolique ôtée (①-1)"),
    ("P2", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if os.stat(chemin).st_nlink > 1:",
     "    if False:", "garde du lien dur ôtée (①-1)"),
    ("P2", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if os.path.commonpath([reel_r, reel_f]) != reel_r:",
     "    if False:", "garde du chemin réel ôtée (①-1)"),
    ("P3", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     '        if commun and du_sommet["valeur"] == du_banc["valeur"]:\n            raise LargeurDEssaiRefusee(',
     '        if False:\n            raise LargeurDEssaiRefusee(', "garde du dépôt commun ôtée (①-2)"),
    ("P3", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     '        if commun and du_sommet["valeur"] == du_banc["valeur"]:\n            raise LargeurDEssaiRefusee(',
     '        if commun:\n            raise LargeurDEssaiRefusee(', "adresse du banc ignorée (la RG serait refusée)"),
    ("P3", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     'code, sortie, err = TR.lancer_git(racine, ["rev-parse", "--show-toplevel"])',
     'code, sortie, err = 1, b"", "not a git repository"', "rev-parse ignoré (le dépôt n'est jamais vu)"),
    ("P4", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "startswith(VALEUR_EN_ATTENTE):\n        raise LargeurDEssaiRefusee(",
     "startswith(VALEUR_EN_ATTENTE) and False:\n        raise LargeurDEssaiRefusee(", "pose par-dessus un nombre (①-3)"),
    ("P4", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if len(rangs) != 1:\n        raise LargeurDEssaiRefusee(",
     "    if not rangs:\n        raise LargeurDEssaiRefusee(", "ligne doublée acceptée (①-3)"),
    ("P4", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "            or any(abs(float(valeur) - L) < 1e-12 for L in LARGEURS_DU_FILTRE_LARGE):",
     "            or False:", "valeur candidate acceptée (②)"),
    ("P1", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "LARGEUR_D_ESSAI = 0.45\n", "LARGEUR_D_ESSAI = 0.5\n",
     "largeur d'essai = la candidate 0,50 (garde-fou au chargement)"),
    ("P1", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "    if source.startswith(MARQUE_DE_LA_LARGEUR_D_ESSAI):\n        return True, texte",
     "    if False:\n        return True, texte", "marque ignorée par largeur_d_essai_presente"),
    ("P6", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "    if valeur is not None and not any(abs(valeur - L) < 1e-12 for L in LARGEURS_DU_FILTRE_LARGE):",
     "    if False:", "valeur hors des candidates ignorée par largeur_d_essai_presente"),
    ("P5", "programmes/ENCHAINER_LA_MOULINETTE.py", '\nif __name__ == "__main__":',
     '\ndef _sabotage_p5(r):\n    import BANC_DES_STRATEGIES_SIMULEES as B_\n    B_.poser_une_largeur_d_essai(r)\n\n\n'
     'if __name__ == "__main__":', "un appel de l'écrivain d'essai ajouté dans ENCHAINER"),
    # LOT C9a (05-12-2026 ; RELU de Cowork 949295b93 ; superviseur R-759 SUPERVISEUR_C9.md) — chacun doit mordre
    ("E2", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", "TIRAGES_DU_FILTRE_LARGE = 199\n",
     "TIRAGES_DU_FILTRE_LARGE = 19\n", "N3 (C9-22) 199 tirages → 19, résolution 1/20 = 0,05"),
    ("E2", "programmes/JOUER_LES_VERSIONS.py", '            cases[contrat.COLONNE_TIRAGES_HASARD_70] = contrat.SANS_TIRAGE_A_METEO_EGALE',
     '            cases[contrat.COLONNE_TIRAGES_HASARD_70] = int(mod_c2.TIRAGES_DU_FILTRE_LARGE)',
     "(A-1668) un nombre de tirages écrit alors que rien n'est tiré"),
    ("E5", "programmes/TRIER_LES_VARIANTES.py", " and t_h == _C.SANS_TIRAGE_A_METEO_EGALE:", ":", "(A-1668) l'ancien tirage au sort accepté au tri"),
    ("E3", "programmes/JOUER_LES_VERSIONS.py", "    fin = min(cal[i_der], periode_jouee[1])", "    fin = periode_jouee[1]",
     "N1 (C9-24) période des signaux non bornée par la frontière 70/30"),
    ("E3", "programmes/JOUER_LES_VERSIONS.py", "    i_der = i_f - int(embargo or 0) - 1", "    i_der = i_f - 1",
     "N2 (C9-24) embargo ignoré dans la période des signaux"),
    ("M1", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", "        return juge.achat_admis(v, cours[v], j, lecture)",
     "        return True", "N4 (C9-23) règle d'achat neutralisée dans la mécanique du tirage"),
    ("P7", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     '    if jetable is not True:\n        raise LargeurDEssaiRefusee("racine %s NON DÉCLARÉE JETABLE',
     '    if False:\n        raise LargeurDEssaiRefusee("racine %s NON DÉCLARÉE JETABLE',
     "(C9-20) déclaration ignorée par l'écrivain : cas A, C, D, H écrits"),
    ("P7", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "        if code_h == 0:", "        if False:",
     "(C9-20) un dépôt qui porte déjà un commit (vrai clone) se déclare jetable"),
    ("P7", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "        marque, attendu = os.path.join(dossier_git, NOM_DE_LA_MARQUE_JETABLE), sommet",
     "        marque, attendu = os.path.join(racine, NOM_DE_LA_MARQUE_JETABLE), sommet",
     "(C9-20) marque lue à la racine d'un dépôt git (engagée, elle voyagerait par clone)"),
    ("P7", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if lu != attendu:", "    if False:",
     "(C9-20) chemin porté par la marque non confronté (une copie cp -r hériterait)"),
    ("P7", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     '        if os.path.realpath(racine) != sommet:\n            raise LargeurDEssaiRefusee("%s est un SOUS-DOSSIER',
     '        if False:\n            raise LargeurDEssaiRefusee("%s est un SOUS-DOSSIER',
     "(C9-20) déclarer un sous-dossier marque le dépôt entier"),
    ("P3", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     '        if os.path.realpath(racine) != sommet:\n            return False, "%s est un SOUS-DOSSIER',
     '        if False:\n            return False, "%s est un SOUS-DOSSIER',
     "(C9-20) un sous-dossier d'un dépôt déclaré passe pour jetable"),
    ("P8", "programmes/TRIER_LES_VARIANTES.py", "        if essai_l is None or jetable is not True:", "        if False:",
     "(C9-20) garde de TRIER ôtée : largeur d'essai triée hors racine jetable"),
    ("P9", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "    if lu is not None:\n        return lu\n    return poser_une_largeur_d_essai(racine)\n",
     "    return poser_une_largeur_d_essai(racine)\n", "(SC-1) la fonction pose toujours, même sur une ligne chiffrée"),
    ("P9", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "        return lu\n    return poser_une_largeur_d_essai(racine)\n", "        return lu\n    return lu\n",
     "(SC-1) la fonction ne pose jamais : TRIER s'arrête sur « EN ATTENTE »"),
    ("E11", "programmes/TRIER_LES_VARIANTES.py", "    if non_rejoues:\n", "    if False:\n",
     "(C9-21, option 2) garde « un essai rejoue les versions déjà essayées » ôtée : p70 = 0,20 retenue sous 1/3"),
    ("P5", "programmes/ENCHAINER_LA_MOULINETTE.py", '\nif __name__ == "__main__":',
     '\ndef _sabotage_p5b(r):\n    import BANC_DES_STRATEGIES_SIMULEES as B_\n    B_.declarer_une_racine_jetable(r)\n\n\n'
     'if __name__ == "__main__":', "(C9a) une déclaration jetable ajoutée dans ENCHAINER"),
]


def _tous_les_modules(racine):
    """①importer ②main ③racine ④— ⑤dictionnaire ⑥modules de la racine, banc chargé ⑦— ⑧les sabotages ⑨— ⑩sys.path
    ⑪rend. [rend: 1] [sort: non]"""
    M = _modules(racine)
    import BANC_DES_STRATEGIES_SIMULEES as B
    import JOUER_LES_VERSIONS as JV
    import TRIER_LES_VARIANTES as T
    import CONTRATS_DES_FICHIERS as CT
    if "C2_SABOTAGE" not in vars(B):
        B.C2_SABOTAGE = M["C"]
    M.update(B=B, JV=JV, T=T, CT=CT, MB=B._charger(racine))
    return M


def saboter(racine):
    """Chaque sabotage sur une copie, dans un sous-processus : son épreuve doit rougir. ①saboter ②main ③racine ④—
    ⑤aucune ⑥copier programmes/, donnees/ (fichiers lus), tests/temoins ; remplacer UNE fois ; lancer --seule=E
    ⑦— ⑧R-731 ⑨— ⑩écrit, efface ⑪rend ; chaque sous-processus borné à 300 s. [rend: 0] [sort: non]"""
    for (ep, fichier, avant, apres, nom) in SABOTAGES:
        tmp = tempfile.mkdtemp(prefix="e42_sab_")
        try:
            for d in ("programmes", "donnees", "gouvernance", os.path.join("tests", "temoins")):
                if os.path.isdir(os.path.join(racine, d)):
                    shutil.copytree(os.path.join(racine, d), os.path.join(tmp, d))
            for f in ("emp.py",):
                if os.path.exists(os.path.join(racine, f)):
                    shutil.copy(os.path.join(racine, f), tmp)
            ch = os.path.join(tmp, fichier)
            t = open(ch, encoding="utf-8").read()
            if t.count(avant) != 1:
                ok("SABOTAGE %s (%s) posé" % (ep, nom), False, "texte trouvé %d fois" % t.count(avant))
                continue
            open(ch, "w", encoding="utf-8").write(t.replace(avant, apres))
            q = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), tmp, "--sans-sabotage", "--seule=" + ep],
                               capture_output=True, text=True, timeout=300)
            rouges = [l for l in q.stdout.splitlines() if l.startswith("ROUGE")]
            ok("SABOTAGE %s « %s » → l'épreuve rougit" % (ep, nom), q.returncode != 0 and bool(rouges),
               "code %d ; %s" % (q.returncode, rouges[0][6:80] if rouges else q.stdout[-120:]))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


def main(argv):
    """①lancer ②main ③argv ④racine ⑤code ⑥épreuves (toutes, ou --seule=E…), sabotages ⑦— ⑧R-734 ⑨— ⑩écrit ⑪sort.
    [rend: 1] [sort: oui]"""
    if len(argv) < 2 or not os.path.isdir(os.path.join(argv[1], "programmes")):
        print("usage : <racine> [--sans-sabotage] [--seule=E1]")
        return 2
    racine = os.path.abspath(argv[1])
    seules = [a.split("=", 1)[1] for a in argv[2:] if a.startswith("--seule=")]
    import time
    t0 = time.time()
    try:
        M = _tous_les_modules(racine)
        for nom, f in EPREUVES.items():
            if not seules or nom in seules:
                f(M, racine)
    except Exception as ex:  # R-734 : une épreuve qui n'a pas pu tourner n'est pas verte
        import traceback
        traceback.print_exc()
        print("ROUGE épreuve interrompue : %s: %s" % (type(ex).__name__, ex))
        return 1 if "--sans-sabotage" in argv else 2
    print("ÉPREUVES : %.1f s" % (time.time() - t0))
    if "--sans-sabotage" not in argv:
        saboter(racine)
    print("VERDICT : %s (%d rouge(s))" % ("VERT" if not ECHECS else "ROUGE", len(ECHECS)))
    return 0 if not ECHECS else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
