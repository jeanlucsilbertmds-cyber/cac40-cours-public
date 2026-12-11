#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_BANC_DES_TRICHEURS_Jeu_10-12-2026.py — Jeu 10-12-2026 (Paris), A-1379 ③. SIMULATION UNIQUEMENT : des
stratégies FICTIVES dans un marché FICTIF ; aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — programmes/BANC_DES_TRICHEURS.py fabrique des idées SANS talent qui arrivent au juge, en criblant
beaucoup de candidats sur leurs seuls 70 % (`p70_des_versions_b2`). Trois choses doivent être vraies pour que sa mesure
vaille : le crible dit la même chose que le jeu entier du banc B2 ; le crible ne lit pas l'avenir (sinon le tricheur
aurait un talent) ; l'assemblage compte juste et ne rend jamais 0 quand la mesure n'a pas tourné (R-734). Chaque épreuve
vérifie une propriété ; `--saboter` fausse, dans une copie EN MÉMOIRE du programme, ce que chacune teste et exige
qu'elle ROUGISSE.

① RÔLE — Éprouver le banc des tricheurs avant de l'envoyer sur GitHub (R-731).
② CONTEXTE D'APPEL — `python3 -B tests/EPREUVES_DU_BANC_DES_TRICHEURS_Jeu_10-12-2026.py <racine> [--saboter]`.
③ ENTRÉE — La racine d'un dépôt ; `--saboter`.
④ CONDITIONS D'ENTRÉE — Celles du banc B2 ; git installé (E10) ; pour E9 et E10, la vraie tranche
  tests/donnees_banc_tricheurs/SORTIE_TricheursT10_48680599922.txt et son RESULTAT.json ; pour E6, la sortie réelle d'une idée du banc B2 gardée sous
  tests/donnees_banc_tricheurs/IDEE_B2_20486203.txt (vraie ligne du passage GitHub 48552888854, R-732).
⑤ SORTIE — Code 0 tout vert (et, avec --saboter, chaque sabotage a fait rougir son épreuve) · 1 sinon (y compris un
  sabotage qui n'a pas pu être posé) · 2 ligne de commande fausse. Une ligne VERT/ROUGE par cas.
⑥ TRAITEMENT — E1 crible = jeu entier, version par version, sur une idée B2 réduite · E2 sans avenir : changer les cours
  APRÈS la frontière ne change ni les signaux ni le crible d'un candidat θ = 0 · E3 le contrat voit un état faussé ·
  E4 les tranches couvrent les candidats sans doublon, les deux marchés dans chaque tranche · E5 une tranche réduite
  rend 0, une ligne CRIBLE par candidat, et chaque IDEE porte la marque · E6 l'assemblage sur une VRAIE idée : comptes,
  refus d'une idée sans marque, code 1 sans tricheur arrivé, une version forgée « tout PASSE » est comptée validée ·
  E7 dans le VRAI monde B2, le crible redit la vraie sortie GitHub d'une idée sans talent arrivée au juge.
  E8 le réglage en service (filtre large, PBO) est lu au fichier des seuils, et une largeur hors du banc est refusée.
  E9 (PC-1, 11-12-2026) l'assemblage refuse une famille incomplète, une tranche coupée ou mal comptée, sur une VRAIE
  tranche (passage 48680599922), et accepte une famille réduite complète. E10 (PC-2) il refuse des sorties jouées
  sur un autre code que la pointe (dépôt git fabriqué, vrai RESULTAT.json), et `code_joue` marque chaque sortie.
  Sabotages : S1 barre du crible à 1 (E1, E7) · S2 crible au talent 0,6 (E2) · S3 contrat muet (E3) · S4 tranches
  « m mod 2 » (E4) · S5 validées jamais comptées (E6) · S6 code 0 sans tricheur (E6) · S7 marque non vérifiée (E6) ·
  S8 colonne recopiée à 0,1 (E8) · S9 largeur hors banc acceptée (E8) · S10 fin de tranche non exigée (E9) ·
  S11 famille non dépliée (E9) · S12 criblés non comptés (E9) · S13 code joué non comparé (E10) · S14 RESULTAT
  contredit admis (E10) · S15 CODE JOUÉ non écrit (E5) · S16 confrontation décorative remise (E11).
  E11 (A-1395, 11-12-2026) la colonne « dsr_auteurs », copie de « dsr_a1239 », reste retirée : absente du banc B2,
  de ses versions jugées et de l'assemblage. E12 (A-1395, superviseur R-759) la vraie tranche T10 privée de
  « dsr_a1239 » fait REFUSER l'assemblage (code 1) ; sabotage SA1 (refus retiré).
⑦ UNITÉ — —
⑧ POURQUOI — R-731, R-732, R-734 ; A-1379 ③.
⑨ CE QUI CLOCHE — Les mondes de E1, E2, E5 sont RÉDUITS (comme les épreuves du banc B2) pour tenir en quelques
  minutes ; le monde réel est joué sur GitHub, où le contrat du crible est vérifié à chaque idée jouée.
⑩ EFFET — Écrit sur la sortie standard ; aucun fichier écrit.
⑪ TERMINAISON — Bornée.
"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types

RESULTATS = []
REELLE = os.path.join("tests", "donnees_banc_tricheurs", "IDEE_B2_20486203.txt")
# R-732 : une VRAIE tranche du banc des tricheurs et son RESULTAT.json, recopiés à l'octet le 11-12-2026 depuis la
# branche origin/epreuves-longues/48680599922/TricheursT10 (passage GitHub 48680599922, commit joué 932a19b92) :
# 150 candidats criblés, 4 joués en entier, code 0 ; la sortie ne porte pas encore de ligne « CODE JOUÉ ».
SORTIE_REELLE = os.path.join("tests", "donnees_banc_tricheurs", "SORTIE_TricheursT10_48680599922.txt")
RESULTAT_REEL = os.path.join("tests", "donnees_banc_tricheurs", "RESULTAT_TricheursT10_48680599922.json")


def ok(nom, cond, detail=""):
    """Note un cas. ① un cas · ② épreuves · ③ nom, condition, détail · ④ — · ⑤ UNE valeur : la condition [rend: 1] ·
    ⑥ écrire VERT/ROUGE · ⑦ — · ⑧ trace · ⑨ — · ⑩ écrit · ⑪ rend. [sort: non]"""
    RESULTATS.append((nom, bool(cond)))
    print("%s %s%s" % ("VERT " if cond else "ROUGE", nom, (" — " + detail) if detail else ""), flush=True)
    return bool(cond)


def charger(racine, remplacement=None):
    """Charge BANC_DES_TRICHEURS, éventuellement saboté EN MÉMOIRE.
    ① RÔLE — Donner aux épreuves le module, vrai ou saboté.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` · `remplacement` : None, ou (ancien texte, nouveau texte).
    ④ CONDITIONS D'ENTRÉE — L'ancien texte figure UNE fois dans le programme (sinon ValueError : le sabotage n'a pas pu
      être posé, ce qui doit rougir).
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — lire le texte, remplacer, exécuter dans un module neuf.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Aucun fichier modifié ; un sabotage introuvable ne passe pas pour mordu.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Modifie sys.path (programmes/ de la racine).
    ⑪ TERMINAISON — Rend ou lève.
      [sort: non]
    """
    p = os.path.join(racine, "programmes", "BANC_DES_TRICHEURS.py")
    if os.path.join(racine, "programmes") not in sys.path:
        sys.path.insert(0, os.path.join(racine, "programmes"))
    with open(p, encoding="utf-8") as f:
        texte = f.read()
    if remplacement:
        a, b = remplacement
        if texte.count(a) != 1:
            raise ValueError("sabotage introuvable (%d fois) : %r" % (texte.count(a), a[:60]))
        texte = texte.replace(a, b)
    m = types.ModuleType("BANC_DES_TRICHEURS_EPREUVE")
    m.__file__ = p
    exec(compile(texte, p, "exec"), m.__dict__)
    return m


REGLAGES_REELS = None   # relevés par `main` avant `reduire` (E7 rejoue le vrai monde)


def reduire(B):
    """Réduit le monde B2. ① vitesse · ② `main` · ③ module du banc B2 · ④ — · ⑤ — [rend: 0] · ⑥ moins de séances,
    de valeurs, de familles (les réglages des épreuves du banc B2) · ⑦ séances · ⑧ minutes · ⑨ ⑨ de l'en-tête ·
    ⑩ modifie le module en mémoire · ⑪ rend. [sort: non]"""
    B.N_SEANCES, B.N_VALEURS_B2, B.VALEURS_PAR_FAMILLE_B2, B.SIGNAUX_PAR_VALEUR_B2 = 1400, 16, 4, 50
    B.FAMILLES_PAR_IDEE_B2 = (3,)


def e1(T, racine, M, S):
    """E1 — Le crible dit, version par version, le « p70_etat » du jeu entier. ① contrat · ② `main` · ③ module,
    racine, modules, seuils · ④ monde réduit · ⑤ UNE valeur [rend: 1] · ⑥ cribler puis jouer la même idée, comparer ·
    ⑦ — · ⑧ ⑨ ① du programme · ⑨ l'idée réduite n'a pas forcément de PASSE : on exige aussi qu'elle ait des p70 de
    plusieurs états OU au moins un PASSE, sinon le cas ne prouve rien · ⑩ — · ⑪ rend. [sort: non]"""
    g, dr = T.GRAINE_TRICHEURS, 0.06
    c = T.p70_des_versions_b2(racine, M, g, dr)
    r = T.B.jouer_une_idee(racine, M, S, g, 0.0, dr, banc="B2")
    ec = T.contrat_du_crible(c, r)
    return ok("E1 crible = jeu entier, version par version", not ec and len(c) == len(r["versions"]),
              "%d versions, PASSE %d, écarts %s" % (len(c), c.count("PASSE"), ec[:2]))


def e2(T, racine, M):
    """E2 — Sans avenir : des cours changés APRÈS la frontière ne changent ni les signaux ni le crible (θ = 0).
    ① le tricheur ne lit pas l'avenir · ② `main` · ③ module, racine, modules · ④ monde réduit · ⑤ UNE valeur [rend: 1]
    · ⑥ envelopper `fabriquer_le_monde` (cours × 1,5 après la frontière, clôtures et indice refaits) et
    `familles_de_l_idee` (relever les signaux) ; comparer · ⑦ — · ⑧ A-1379 : « le tricheur ne doit pas lire l'avenir » ·
    ⑨ ne couvre que la fabrication des signaux et le crible ; le juge lit les 30 % par construction · ⑩ remplace deux
    fonctions du module du banc B2 le temps du cas, remises ensuite · ⑪ rend. [sort: non]"""
    B = T.B
    orig_m, orig_f = B.fabriquer_le_monde, B.familles_de_l_idee
    vus = []

    def monde_change(graine, derive, n_seances=None, n_valeurs=None):
        """Monde dont les cours après la frontière sont faussés. ① E2 · ② p70_des_versions_b2 · ③ ceux de
        fabriquer_le_monde · ④ — · ⑤ UNE valeur : le monde [rend: 1] · ⑥ × 1,5 après la frontière · ⑦ euros fictifs ·
        ⑧ E2 · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
        w = orig_m(graine, derive, n_seances, n_valeurs)
        fr = M["J"].frontiere_de_la_fiche({}, w["dates"], None)
        i_f = w["dates"].index(fr)
        for v, serie in w["cours"].items():
            for t in range(i_f + 1, len(serie)):
                for k in ("open", "high", "low", "close"):
                    serie[t][k] *= 1.5
            w["clotures"][v] = {b["date"]: b["close"] for b in serie}
        w["indice"] = {dt: sum(w["cours"][v][t]["close"] for v in w["cours"]) / len(w["cours"])
                       for t, dt in enumerate(w["dates"])}
        return w

    def familles_vues(*a, **k):
        """Relève les signaux. ① E2 · ② p70_des_versions_b2 · ③ ceux de familles_de_l_idee · ④ — · ⑤ UNE valeur
        [rend: 1] · ⑥ appeler, garder les signaux · ⑦ — · ⑧ E2 · ⑨ — · ⑩ remplit `vus` · ⑪ rend. [sort: non]"""
        r = orig_f(*a, **k)
        vus.append([x["signaux"] for x in r])
        return r
    try:
        B.familles_de_l_idee = familles_vues
        a = T.p70_des_versions_b2(racine, M, T.GRAINE_TRICHEURS + 1000, 0.0)
        B.fabriquer_le_monde = monde_change
        b = T.p70_des_versions_b2(racine, M, T.GRAINE_TRICHEURS + 1000, 0.0)
    finally:
        B.fabriquer_le_monde, B.familles_de_l_idee = orig_m, orig_f
    return ok("E2 cours changés après la frontière : mêmes signaux, même crible", len(vus) == 2 and vus[0] == vus[1]
              and a == b, "signaux identiques %s, crible identique %s" % (len(vus) == 2 and vus[0] == vus[1], a == b))


def e3(T):
    """E3 — Le contrat voit un état faussé et un compte faussé. ① contrat · ② `main` · ③ module · ④ — · ⑤ UNE valeur
    [rend: 1] · ⑥ une idée de deux versions ; crible juste, puis faussé · ⑦ — · ⑧ un contrat muet serait une
    décoration · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    idee = {"versions": [{"e4": {"p70_etat": "PASSE"}}, {"e4": {"p70_etat": "BLOQUE"}}]}
    juste = T.contrat_du_crible(["PASSE", "BLOQUE"], idee)
    faux = T.contrat_du_crible(["BLOQUE", "BLOQUE"], idee)
    court = T.contrat_du_crible(["PASSE"], idee)
    return ok("E3 contrat : accord muet, écart dit", juste == [] and len(faux) == 1 and len(court) == 1,
              "%r / %r / %r" % (juste, faux, court))


def e4(T):
    """E4 — Tranches : couverture sans doublon, deux marchés dans chaque tranche, tranche fausse refusée. ① tranches ·
    ② `main` · ③ module · ④ — · ⑤ UNE valeur [rend: 1] · ⑥ 40 candidats en 4 tranches · ⑦ — · ⑧ une tranche à un seul
    marché fausserait la lecture par marché · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    tr = [T.candidats_de_la_tranche(40, i, 4) for i in range(4)]
    tous = [g for t in tr for g, _ in t]
    mix = all(len({d for _, d in t}) == 2 for t in tr)
    try:
        T.candidats_de_la_tranche(40, 4, 4)
        refus = False
    except ValueError:
        refus = True
    return ok("E4 tranches : 40 candidats, sans doublon, deux marchés par tranche", sorted(tous) == sorted(set(tous))
              and len(tous) == 40 and mix and refus, "doublons %d, mélange %s, refus %s" % (len(tous) - len(set(tous)),
                                                                                         mix, refus))


def e5(T, racine):
    """E5 — Une tranche réduite : code 0, une ligne CRIBLE par candidat, chaque IDEE marquée. ① le mode tranche ·
    ② `main` · ③ module, racine · ④ monde réduit · ⑤ UNE valeur [rend: 1] · ⑥ `jouer_la_tranche` sur 2 candidats,
    lignes relevées · ⑦ — · ⑧ le chemin que joue GitHub · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    lignes = []
    code = T.jouer_la_tranche(racine, 0, 1, 2, ecrire=lignes.append)
    cr = [l for l in lignes if l.startswith("CRIBLE ")]
    ids = [json.loads(l[5:]) for l in lignes if l.startswith("IDEE ")]
    cj = [l for l in lignes if l.startswith("CODE JOUÉ ")]   # PC-2 (11-12-2026) : la sortie porte son code joué
    return ok("E5 tranche réduite : code 0, 2 CRIBLE, IDEE marquées, UNE ligne CODE JOUÉ", code == 0 and len(cr) == 2
              and all(d["tricheur"]["marque"] == T.MARQUE for d in ids) and len(cj) == 1,
              "code %d, CRIBLE %d, IDEE %d, %s" % (code, len(cr), len(ids), cj))


def e6(T, racine, M, S):
    """E6 — L'assemblage sur une VRAIE idée du banc B2. ① comptes et R-734 · ② `main` · ③ module, racine · ④ la vraie
    ligne de REELLE · ⑤ UNE valeur [rend: 1] · ⑥ a) l'idée réelle marquée : 1 arrivée, 0 validée, code 0 ; b) une
    version jugée forgée « tout PASSE » : 1 validée par chaque calcul ; c) sans marque : code 1 ; d) aucune arrivée :
    code 1 · ⑦ — · ⑧ R-732 (vraie ligne), R-734 · ⑨ — · ⑩ lit REELLE · ⑪ rend. [sort: non]"""
    idees, _ = T.B.lire_les_idees([os.path.join(racine, REELLE)])
    d = idees[0]
    d["tricheur"] = {"marque": T.MARQUE, "crible_passe": 1, "envoyees_au_juge": {},
                     "en_service": T.reglage_en_service(racine, M, S)}
    cr = [{"graine": d["graine"], "derive": d["derive"], "passe": 1, "versions": len(d["versions"])}]
    t_a, c_a = T.assembler([d], cr)
    a_ok = c_a == 0 and "| réunis | 1 | calcul publié" in t_a and "0/1 (0 %)" in t_a
    f = copy.deepcopy(d)
    L = d["tricheur"]["en_service"]["colonne"]
    for j in f["par_largeur"][L]["juge"].values():
        for k in ("dsr_a1239", "gain_zero", "hasard30", "types30", "kelly"):
            j[k] = "PASSE"
    f["pbo"] = 0.0
    t_b, _ = T.assembler([f], cr)
    b_ok = t_b.count("| réunis | 1 | calcul publié (Sharpe dégonflé, en vigueur A-1239) | 1/1") >= 1 and \
        t_b.count("| réunis | 1 | calcul A (gain > 0 à 0,05 ÷ k) | 1/1") >= 1
    s = copy.deepcopy(d)
    s["tricheur"].pop("marque")   # seule la marque manque : le refus doit venir d'elle
    c_c = T.assembler([s], cr)[1]
    v = copy.deepcopy(d)
    v["par_largeur"][L]["envoyees"] = []   # aucune arrivée AU RÉGLAGE EN SERVICE
    c_d = T.assembler([v], cr)[1]
    return ok("E6 assemblage : vraie idée 0/1 code 0 · forgée 1/1 · sans marque code 1 · sans arrivée code 1",
              a_ok and b_ok and c_c == 1 and c_d == 1, "a %s b %s c %d d %d" % (a_ok, b_ok, c_c, c_d))


def e7(T, racine, M):
    """E7 — Le crible, dans le VRAI monde B2, redit la vraie sortie GitHub d'une idée sans talent arrivée au juge.
    ① calibrage sur un cas connu qui doit PASSER · ② `main` · ③ module, racine, modules · ④ monde réel (non réduit :
    les réglages réduits sont remis le temps du cas) ; la vraie ligne REELLE · ⑤ UNE valeur [rend: 1] · ⑥ cribler la
    graine 20486203 à 0,06 ; contrat contre la vraie ligne ; au moins un PASSE · ⑦ — · ⑧ R-732 ; « un motif se calibre
    sur un cas connu » · ⑨ un seul cas qui doit passer ; les cas qui doivent échouer sont dans E1 et E3 · ⑩ remet les
    réglages réduits · ⑪ rend. [sort: non]"""
    B = T.B
    reduits = (B.N_SEANCES, B.N_VALEURS_B2, B.VALEURS_PAR_FAMILLE_B2, B.SIGNAUX_PAR_VALEUR_B2, B.FAMILLES_PAR_IDEE_B2)
    try:
        (B.N_SEANCES, B.N_VALEURS_B2, B.VALEURS_PAR_FAMILLE_B2, B.SIGNAUX_PAR_VALEUR_B2,
         B.FAMILLES_PAR_IDEE_B2) = REGLAGES_REELS
        d = B.lire_les_idees([os.path.join(racine, REELLE)])[0][0]
        c = T.p70_des_versions_b2(racine, M, d["graine"], d["derive"])
    finally:
        (B.N_SEANCES, B.N_VALEURS_B2, B.VALEURS_PAR_FAMILLE_B2, B.SIGNAUX_PAR_VALEUR_B2, B.FAMILLES_PAR_IDEE_B2) = reduits
    ec = T.contrat_du_crible(c, d)
    return ok("E7 vrai monde : crible = vraie sortie GitHub (graine 20486203), au moins un PASSE",
              not ec and "PASSE" in c, "PASSE %d, écarts %s" % (c.count("PASSE"), ec[:2]))


def e8(T, racine, M, S):
    """E8 — Le réglage en service est LU au fichier des seuils, et une largeur hors du banc arrête la tranche.
    ① R-708 · ② `main` · ③ module, racine, modules, seuils · ④ — · ⑤ UNE valeur [rend: 1] · ⑥ a) la colonne vaut la
    largeur lue par `C2.largeur_du_filtre_large`, la PBO celle de la table des seuils en attente ; b) une lecture
    simulée à 0,45 (hors des largeurs du banc) lève ValueError · ⑦ probabilités · ⑧ consigne du Chat du 10-12-2026
    à 18h22 : chiffres au réglage en service, jamais recopiés · ⑨ — · ⑩ remplace un temps la lecture de la largeur
    dans le dictionnaire des modules (copie), jamais dans le module · ⑪ rend. [sort: non]"""
    reg = T.reglage_en_service(racine, M, S)
    larg = M["C2"].largeur_du_filtre_large(racine)[0]
    pbo = M["J"].seuil_de_la_loi(M["J"].table_des_seuils_en_attente(racine), "surapprentissage_maximum")[0]
    a_ok = larg is not None and abs(float(reg["colonne"]) - larg) < 1e-12 and reg["pbo"] == pbo
    faux = dict(M)
    faux["C2"] = types.SimpleNamespace(largeur_du_filtre_large=lambda r: (0.45, ""))
    try:
        T.reglage_en_service(racine, faux, S)
        b_ok = False
    except ValueError:
        b_ok = True
    return ok("E8 réglage en service lu (colonne = largeur du fichier, PBO du fichier) ; largeur hors banc refusée",
              a_ok and b_ok, "colonne %s, largeur lue %r, PBO %r / %r, refus %s" % (reg["colonne"], larg, reg["pbo"], pbo,
                                                                                   b_ok))


def e9(T, racine):
    """E9 — PC-1 (RELU PRÉPARATOIRE de Cowork, 11-12-2026) : l'assemblage refuse une famille incomplète ou une tranche
    coupée. ① R-734 · ② `main` · ③ module, racine · ④ la VRAIE tranche SORTIE_REELLE ; monde réduit pour f) · ⑤ UNE
    valeur [rend: 1] · ⑥ attendus lus à la table (« Tricheurs », 24, 3600) ; a) la vraie tranche 10 seule → UN refus
    « FAMILLE INCOMPLÈTE » (1 tranche sur 24 : la tranche elle-même est entière) ; b) la même COUPÉE après son
    troisième CRIBLE, sans « FIN DE TRANCHE » → refus « COUPÉE » ; c) la même privée d'UNE ligne CRIBLE, fin gardée →
    refus « lignes CRIBLE 149 » ; d) la même deux fois → refus « en double » ; e) la vraie tranche annoncée sur
    12 tranches → refus « la table des épreuves attend 24 » ; f) une famille réduite COMPLÈTE (2 tranches de 1
    candidat, jouées ici) → aucun refus · ⑦ — · ⑧ R-732 (vraie tranche), R-734 · ⑨ f) est jouée dans le monde réduit,
    pas sur GitHub · ⑩ écrit et efface un dossier temporaire · ⑪ rend. [sort: non]"""
    fam, n, m = T.attendu_de_la_table(racine)
    with open(os.path.join(racine, SORTIE_REELLE), encoding="utf-8") as f:
        vraies = f.read().splitlines(keepends=True)
    d = tempfile.mkdtemp(prefix="trich_e9_")
    try:
        def poser(nom, lignes):
            ch = os.path.join(d, nom)
            with open(ch, "w", encoding="utf-8") as f:
                f.writelines(lignes)
            return ch
        reel = poser("reelle.txt", vraies)
        rangs = [k for k, l in enumerate(vraies) if l.startswith("CRIBLE ")]
        coupee = poser("coupee.txt", vraies[:rangs[2] + 1])
        moins = poser("moins.txt", vraies[:rangs[5]] + vraies[rangs[5] + 1:])
        douze = poser("douze.txt", [l.replace("tranche 10/24, 3600", "tranche 10/12, 3600").replace(
            "FIN DE TRANCHE 10/24", "FIN DE TRANCHE 10/12") for l in vraies])
        ra = T.controler_les_tranches([reel], fam, n, m)
        rb = T.controler_les_tranches([coupee], fam, n, m)
        rc = T.controler_les_tranches([moins], fam, n, m)
        rd = T.controler_les_tranches([reel, reel], fam, n, m)
        re_ = T.controler_les_tranches([douze], fam, n, m)
        fs = []
        for k in range(2):
            lignes = []
            T.jouer_la_tranche(racine, k, 2, 2, ecrire=lignes.append)
            fs.append(poser("reduite_%d.txt" % k, [l + "\n" for l in lignes]))
        rf = T.controler_les_tranches(fs, fam, 2, 2)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    a_ok = (fam, n, m) == ("Tricheurs", 24, 3600) and len(ra) == 1 and "FAMILLE INCOMPLÈTE" in ra[0] and \
        "1 tranche(s) sur 24" in ra[0]
    b_ok = any("COUPÉE" in x for x in rb)
    c_ok = any("lignes CRIBLE 149" in x for x in rc)
    d_ok = any("en double" in x for x in rd)
    e_ok = any("attend 24 tranches" in x for x in re_)
    return ok("E9 assemblage (PC-1) : 1 tranche sur 24 · coupée · CRIBLE manquant · double · n faux → refus ; "
              "famille réduite complète → accepté", a_ok and b_ok and c_ok and d_ok and e_ok and rf == [],
              "attendus %s · a %s · b %s · c %s · d %s · e %s · f %s" % (
                  (fam, n, m), [x[:70] for x in ra], b_ok, c_ok, d_ok, e_ok, [x[:120] for x in rf]))


def _git(d, *a):
    """git dans `d`. ① fabriquer un dépôt · ② E10 · ③ dossier, arguments · ④ git installé · ⑤ UNE valeur : la sortie
    [rend: 1] · ⑥ subprocess, signature coupée · ⑦ — · ⑧ — · ⑨ — · ⑩ écrit dans `d` · ⑪ 60 s. [sort: non]"""
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)
    return subprocess.run(["git", "-C", d, "-c", "user.name=e", "-c", "user.email=e@e", "-c", "commit.gpgsign=false"]
                          + list(a), capture_output=True, text=True, timeout=60, env=env, check=True).stdout.strip()


def e10(T, racine):
    """E10 — PC-2 (RELU PRÉPARATOIRE de Cowork, 11-12-2026) : l'assemblage refuse des sorties jouées sur un autre code
    que la pointe. ① R-734 · ② `main` · ③ module, racine · ④ la VRAIE tranche SORTIE_REELLE et son vrai RESULTAT.json,
    dont seule « pointe_jouee » est remplacée ; un dépôt git fabriqué : commit A (programmes/JEU.py « v1 »), B (JEU.py
    « v2 »), C (une note seulement, HEAD) · ⑤ UNE valeur [rend: 1] · ⑥ fichiers du jeu = [programmes/JEU.py] ; a) pointe
    A (l'ANCIEN code : le cas des 24 tranches d'avant A-1385) → refus « AUTRE CODE » qui nomme JEU.py ; b) pointe B →
    aucun refus (la note C ne change pas le code) ; c) ligne « CODE JOUÉ B » dans la sortie, RESULTAT dit A → refus ;
    d) sans RESULTAT ni ligne → refus « code joué inconnu » ; e) « CODE JOUÉ B MODIFIÉ » → refus ; f) commit inconnu
    du dépôt → refus « inconnu du dépôt » ; g) `fichiers_du_jeu` de la vraie racine contient
    programmes/MODULE_SHARPE_DEGONFLE.py (où vit A-1385) et programmes/BANC_DES_STRATEGIES_SIMULEES.py ; h)
    `code_joue` avec un git simulé : propre → le commit, arbre modifié → « MODIFIÉ », échec → « inconnu » ; i) « CODE
    JOUÉ inconnu » (ce qu'écrit une tranche jouée sur GitHub, mesuré au passage 48768383294) et RESULTAT B → aucun
    refus : le commit se lit au RESULTAT · ⑦ — ·
    ⑧ R-732, R-734 · ⑨ aucun cas ne joue un vrai clone de GitHub · ⑩ dossiers temporaires · ⑪ rend. [sort: non]"""
    with open(os.path.join(racine, SORTIE_REELLE), encoding="utf-8") as f:
        vraies = f.read().splitlines(keepends=True)
    with open(os.path.join(racine, RESULTAT_REEL), encoding="utf-8") as f:
        resultat = json.load(f)
    d = tempfile.mkdtemp(prefix="trich_e10_")
    try:
        dep = os.path.join(d, "depot")
        os.makedirs(os.path.join(dep, "programmes"))
        _git(dep, "init", "-q")
        jeu = os.path.join(dep, "programmes", "JEU.py")
        for txt, msg in (("v1", "A"), ("v2", "B")):
            open(jeu, "w").write(txt)
            _git(dep, "add", "-A")
            _git(dep, "commit", "-q", "-m", msg)
        a, b = _git(dep, "rev-parse", "HEAD~1"), _git(dep, "rev-parse", "HEAD")
        open(os.path.join(dep, "NOTE.md"), "w").write("note")
        _git(dep, "add", "-A")
        _git(dep, "commit", "-q", "-m", "C")

        def sortie(nom, pointe, ligne=None):
            s = os.path.join(d, nom)
            os.makedirs(s)
            lignes = list(vraies)
            if ligne:
                lignes.insert(1, ligne + "\n")
            open(os.path.join(s, "SORTIE.txt"), "w", encoding="utf-8").writelines(lignes)
            if pointe:
                json.dump(dict(resultat, pointe_jouee=pointe), open(os.path.join(s, "RESULTAT.json"), "w"))
            return os.path.join(s, "SORTIE.txt")
        F = ["programmes/JEU.py"]
        ra = T.controler_le_code_joue([sortie("a", a)], dep, F)
        rb = T.controler_le_code_joue([sortie("b", b)], dep, F)
        rc = T.controler_le_code_joue([sortie("c", a, "CODE JOUÉ " + b)], dep, F)
        rd = T.controler_le_code_joue([sortie("d", None)], dep, F)
        re_ = T.controler_le_code_joue([sortie("e", None, "CODE JOUÉ %s MODIFIÉ" % b)], dep, F)
        rf = T.controler_le_code_joue([sortie("f", "0" * 40)], dep, F)
        ri = T.controler_le_code_joue([sortie("i", b, "CODE JOUÉ inconnu")], dep, F)   # le cas mesuré sur GitHub
    finally:
        shutil.rmtree(d, ignore_errors=True)
    fj = T.fichiers_du_jeu(racine)
    sha = "1" * 40

    def faux_git(etat):
        def g(cmd, **k):
            if etat == "echec":
                return types.SimpleNamespace(returncode=128, stdout="", stderr="pas un dépôt")
            return types.SimpleNamespace(returncode=0, stdout=(sha + "\n") if "rev-parse" in cmd else
                                         (" M BANC.py\n" if etat == "modifie" else ""), stderr="")
        return g
    h = (T.code_joue(faux_git("propre")), T.code_joue(faux_git("modifie")), T.code_joue(faux_git("echec")))
    oks = {"a": len(ra) == 1 and "AUTRE CODE" in ra[0] and "programmes/JEU.py" in ra[0], "b": rb == [],
           "c": len(rc) == 1 and "son RESULTAT.json dit" in rc[0], "d": len(rd) == 1 and "code joué inconnu" in rd[0],
           "e": len(re_) == 1 and "code joué inconnu" in re_[0], "f": len(rf) == 1 and "inconnu du dépôt" in rf[0],
           "g": "programmes/MODULE_SHARPE_DEGONFLE.py" in fj and "programmes/BANC_DES_STRATEGIES_SIMULEES.py" in fj,
           "h": h == (sha, sha + " MODIFIÉ", "inconnu"), "i": ri == []}
    return ok("E10 assemblage (PC-2) : ancien code refusé, même code accepté malgré une note, contradictions et "
              "inconnus refusés ; fichiers du jeu par propriété", all(oks.values()),
              "%s · a %s · b %s · fichiers du jeu %d" % (" ".join("%s %s" % (k, "ok" if v else "ROUGE")
                                                                  for k, v in oks.items()), [x[:90] for x in ra], rb,
                                                         len(fj)))


def e11(T, racine, M, S):
    """E11 — A-1395 (décision de Jean-Luc du 11-12-2026 à 13h00, « 1 ») : la colonne « dsr_auteurs », copie de
    « dsr_a1239 », et sa confrontation décorative sont RETIRÉES, et le restent. Un contrôle affiché doit pouvoir
    rougir ; une colonne recopiée d'une autre ne le peut pas. ① garde contre le retour d'une décoration · ② `main` ·
    ③ module, racine, modules, seuils · ④ monde réduit ; la vraie ligne REELLE · ⑤ UNE valeur [rend: 1] · ⑥ a) le banc
    B2 ne la compte plus (`CALCULS_DU_CONTROLE_1`) ; b) une idée jouée ICI par le banc B2 (monde réduit) n'écrit
    « dsr_auteurs » dans AUCUNE version jugée, à aucune largeur, et il en juge au moins une — un banc qui remettrait la copie rougit ici ; c) la
    sortie de l'assemblage, sur la vraie idée, porte la note de retrait et aucune confrontation « ≠ dsr_auteurs » ·
    ⑦ — · ⑧ PC-3 du RELU PRÉPARATOIRE de Cowork ; R-731 · ⑨ b) prouve l'ABSENCE de la colonne, pas qu'aucune autre
    colonne n'est une copie : une copie sous un autre nom ne se voit pas ici · ⑩ — · ⑪ rend. [sort: non]"""
    a_ok = "dsr_auteurs" not in T.B.CALCULS_DU_CONTROLE_1
    # une idée À TALENT (θ = 0,6, talent du banc B2) : mesuré le 11-12-2026, elle envoie 192 versions au juge dans le
    # monde réduit (36 s) ; une idée sans talent n'en envoyait aucune, et le cas ne prouvait rien
    r = T.B.jouer_une_idee(racine, M, S, T.GRAINE_TRICHEURS, 0.6, 0.06, banc="B2")
    vus = [k for res in r["par_largeur"].values() for j in res["juge"].values() for k in j if k == "dsr_auteurs"]
    jugees = sum(len(res["juge"]) for res in r["par_largeur"].values())
    idees, _ = T.B.lire_les_idees([os.path.join(racine, REELLE)])
    d = idees[0]
    d["tricheur"] = {"marque": T.MARQUE, "crible_passe": 1, "envoyees_au_juge": {},
                     "en_service": T.reglage_en_service(racine, M, S)}
    texte = T.assembler([d], [{"graine": d["graine"], "derive": d["derive"], "passe": 1,
                               "versions": len(d["versions"])}])[0]
    c_ok = "RETIRÉE (A-1395" in texte and "≠ dsr_auteurs" not in texte
    return ok("E11 colonne dsr_auteurs retirée (A-1395) : absente du banc B2, de ses versions jugées et de l'assemblage",
              a_ok and jugees > 0 and not vus and c_ok, "a %s · b %d version(s) jugée(s), dsr_auteurs vue %d fois · c %s" % (
                  a_ok, jugees, len(vus), c_ok))


def e12(T, racine):
    """E12 — A-1395 (décision du Chat du 11-12-2026 vers 14h15, à confirmer par Jean-Luc ; superviseur R-759) : l'assemblage
    du banc des tricheurs REFUSE une version jugée à qui manque une colonne qu'il lit, au lieu de la compter « non
    PASSE ». ① garde du sous-comptage muet des tricheurs validés · ② `main` · ③ module, racine · ④ la VRAIE tranche
    SORTIE_REELLE (passage 48680599922, 4 idées) · ⑤ UNE valeur [rend: 1] · ⑥ a) telle quelle : pas de refus (le texte
    ne commence pas par `B.DEBUT_D_UN_REFUS_DE_MESURE`) ; b) « dsr_a1239 » retiré de chaque version jugée : texte de
    refus qui nomme « dsr_a1239 » et la sortie SORTIE_TricheursT10_48680599922.txt, code 1, aucun tableau · ⑦ — ·
    ⑧ sans ce refus, un calcul absent sous-compte les tricheurs validés sans un mot, et la porte P-BANC (A-1381) peut
    s'ouvrir ; le sabotage SA1 du superviseur (refus retiré) laissait E1 à E11 vertes · ⑨ — · ⑩ — · ⑪ rend.
    [sort: non]"""
    ch = os.path.join(racine, SORTIE_REELLE)
    idees, _ = T.B.lire_les_idees([ch])
    cribles = T.lire_les_cribles([ch])
    t_a, _c_a = T.assembler(copy.deepcopy(idees), cribles)
    privees = copy.deepcopy(idees)
    for d in privees:
        for res in d["par_largeur"].values():
            for j in res["juge"].values():
                j.pop("dsr_a1239", None)
    t_b, c_b = T.assembler(privees, cribles)
    a_ok = not t_a.startswith(T.B.DEBUT_D_UN_REFUS_DE_MESURE)
    b_ok = (t_b.startswith(T.B.DEBUT_D_UN_REFUS_DE_MESURE) and c_b == 1 and "« dsr_a1239 »" in t_b
            and "SORTIE_TricheursT10_48680599922.txt" in t_b and "| réunis |" not in t_b)
    return ok("E12 vraie tranche T10 sans dsr_a1239 → assemblage REFUSÉ, code 1 ; telle quelle → pas de refus",
              a_ok and b_ok, "%d idées · a %s · b %s (code %d) · %s" % (len(idees), a_ok, b_ok, c_b,
                                                                     t_b.splitlines()[1][:110] if "\n" in t_b else t_b[:110]))


SABOTAGES = [
    ("S1 barre du crible à 1", {"E1", "E7"}, ("out.append(C2.juger_la_barre(p, None, 1.0 / N)[0])",
                                      "out.append(C2.juger_la_barre(p, None, 1.0)[0])")),
    ("S2 crible au talent 0,6 (lit l'avenir)", {"E2"}, ("def p70_des_versions_b2(racine, M, graine, derive, talent=TALENT_DU_TRICHEUR):",
                                                       "def p70_des_versions_b2(racine, M, graine, derive, talent=0.6):")),
    ("S3 contrat muet", {"E3"}, ("    vs = idee.get(\"versions\", [])\n", "    return []\n")),
    ("S4 tranches « m mod 2 »", {"E4"}, ("d[(m // n) % len(d)]", "d[m % len(d)]")),
    ("S5 validées jamais comptées", {"E6"}, ("v = sum(1 for d in sel if B.decider(d, None, L, c, reg[\"pbo\"]))", "v = 0")),
    ("S6 code 0 sans tricheur", {"E6"}, ("            lignes.append(\"AUCUN TRICHEUR ARRIVÉ AU JUGE : la mesure n'a pas tourné (code 1).\")\n            code = 1",
                                         "            code = 0")),
    ("S8 colonne recopiée (0,1 du tableau B2)", {"E8"}, ('return {"colonne": col[0], "largeur": larg',
                                                         'return {"colonne": B.LARGEUR_DU_TABLEAU_B2, "largeur": larg')),
    ("S9 largeur hors banc acceptée", {"E8"}, ("    if len(col) != 1:\n", "    if not col:\n        col = [str(larg)]\n    if len(col) != 1:\n")),
    ("S7 marque non vérifiée", {"E6"}, ("(d.get(\"tricheur\") or {}).get(\"marque\") != MARQUE or ", "")),
    # 11-12-2026, PC-1 et PC-2 (RELU PRÉPARATOIRE de Cowork) : chaque réparation, retirée, fait rougir son épreuve
    ("S10 fin de tranche non exigée", {"E9"}, ("        if len(fins) != 1:\n", "        if not fins:\n            fins = [re.fullmatch(FIN_D_UNE_TRANCHE, \"FIN DE TRANCHE %d/%d : 3 candidat(s) criblé(s), 0 joué(s) en entier, code 0\" % (i, n))]\n        if len(fins) != 1:\n")),
    ("S11 famille non dépliée", {"E9"}, ("            F.deplier_les_familles(", "            (lambda *a: None)(")),
    ("S12 criblés non comptés", {"E9"}, ("        if not n_cr == fc == prevus or n_id != fj:\n", "        if False:\n")),
    ("S13 code joué non comparé", {"E10"}, ("        elif d.stdout.strip():\n", "        elif False:\n")),
    ("S14 RESULTAT contredit admis", {"E10"}, ("        if ecrite and pointe and ecrite != pointe:\n",
                                               "        if False:\n")),
    ("S15 CODE JOUÉ non écrit", {"E5"}, ('    ecrire("CODE JOUÉ %s" % code_joue())', "    pass")),
    # A-1395, superviseur R-759 (SA1) : le refus des colonnes absentes retiré doit faire rougir E12
    ("SA1 refus des colonnes absentes retiré", {"E12"}, ("    if refus:   # R-708 : le test unique du banc B2",
                                                         "    if False:   # R-708 : le test unique du banc B2")),
    # A-1395 : la confrontation décorative remise doit faire rougir E11
    ("S16 confrontation décorative remise", {"E11"}, ("    lignes.append(NOTE_SUR_LA_COLONNE_RETIREE)\n",
                                                      '    lignes.append("dsr_a1239 ≠ dsr_auteurs : 0")\n')),
]


def toutes(T, racine, M, S, seules=None):
    """Joue les épreuves (toutes, ou celles de `seules`) ; rend {code : vert}. ① lancer · ② `main` · ③ module, racine,
    modules, seuils, codes · ④ — · ⑤ UNE valeur [rend: 1] · ⑥ appeler · ⑦ — · ⑧ — · ⑨ une exception = ROUGE ·
    ⑩ écrit · ⑪ rend. [sort: non]"""
    f = {"E1": lambda: e1(T, racine, M, S), "E2": lambda: e2(T, racine, M), "E3": lambda: e3(T), "E4": lambda: e4(T),
         "E5": lambda: e5(T, racine), "E6": lambda: e6(T, racine, M, S),
         "E7": lambda: e7(T, racine, M), "E8": lambda: e8(T, racine, M, S), "E9": lambda: e9(T, racine),
         "E10": lambda: e10(T, racine), "E11": lambda: e11(T, racine, M, S),
         "E12": lambda: e12(T, racine)}
    out = {}
    for c, fn in f.items():
        if seules and c not in seules:
            continue
        try:
            out[c] = fn()
        except Exception as x:   # R-734 : une épreuve qui tombe est ROUGE
            out[c] = ok("%s tombée" % c, False, "%s: %s" % (type(x).__name__, str(x)[:200]))
    return out


def main(argv):
    """Point d'entrée. ① lancer · ② ligne de commande · ③ `argv` · ④ — · ⑤ UNE valeur : le code [rend: 1] ·
    ⑥ réduire, jouer, puis chaque sabotage sur sa copie en mémoire · ⑦ — · ⑧ R-731 · ⑨ — · ⑩ écrit ·
    ⑪ rend. [sort: non]"""
    pos = [a for a in argv if not a.startswith("--")]
    if len(pos) != 1 or any(a not in ("--saboter",) for a in argv if a.startswith("--")):
        print("usage : EPREUVES_DU_BANC_DES_TRICHEURS_Jeu_10-12-2026.py <racine> [--saboter]")
        return 2
    racine = os.path.abspath(pos[0])
    global REGLAGES_REELS
    T = charger(racine)
    REGLAGES_REELS = (T.B.N_SEANCES, T.B.N_VALEURS_B2, T.B.VALEURS_PAR_FAMILLE_B2, T.B.SIGNAUX_PAR_VALEUR_B2,
                      T.B.FAMILLES_PAR_IDEE_B2)
    reduire(T.B)
    M = T.B._charger(racine)
    S = T.B.lire_les_seuils_du_banc(racine, M)
    vert = all(toutes(T, racine, M, S).values())
    mord = True
    if "--saboter" in argv:
        for nom, cible, rempl in SABOTAGES:
            try:
                Ts = charger(racine, rempl)
            except ValueError as x:
                ok("%s posé" % nom, False, str(x))
                mord = False
                continue
            print("— sabotage %s → %s doit ROUGIR" % (nom, ", ".join(sorted(cible))), flush=True)
            res = toutes(Ts, racine, M, S, cible)
            mord &= ok("%s MORD" % nom, all(not res.get(c, True) for c in cible))
    return 0 if vert and mord else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
