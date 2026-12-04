#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EPREUVES_DU_LOT_J_Jeu_03-12-2026.py — Jeu 03-12-2026 (Paris)
EN ESSAI · épreuve · Rôle : prouver que le contrôle 3 de l'étape 5 de R-505 v2 — « ELLE NE PERD À COUP SÛR DANS AUCUN
TYPE DE MARCHÉ OÙ ELLE JOUE » — est branché, dans le découpage DU JOUR MÊME, seulement dans les types où le réglage
« quand jouer » de la version la fait acheter, et qu'un type trop rare ne prouve pas de perte (lot J du plan
/home/claude/PLAN_R505/preuves/PLAN_DES_57_CRITERES.md). Simulation uniquement : aucun ordre réel.

USAGE
    python3 -B tests/EPREUVES_DU_LOT_J_Jeu_03-12-2026.py <racine> [--sans-sabotages]
    python3 -B tests/EPREUVES_DU_LOT_J_Jeu_03-12-2026.py --un-cas <CAS> <racine>      (protocole du prouveur)
    Rien n'est écrit dans la racine : chaque sabotage vit dans une copie de programmes/ sous un dossier temporaire
    (le reste de la racine y est LIÉ), effacé à la fin.

LE SENS EN TÊTE — Les décisions sur lesquelles reposent ces cas :
  · A-1064 et A-1079 (Jean-Luc, 27-11-2026) : la loi exige « ne perd à coup sûr dans aucun type de marché où elle
    joue » ; A-1105 (Jean-Luc, 27-11-2026 à 22h15, « Alors le 1 ») : où la version joue se mesure LE JOUR MÊME,
    jamais par la datation après coup de l'étape 2 ; A-1220 (Jean-Luc, 03-12-2026 à 14h23) : « bien sûr qu'on la juge
    seulement là où elle achète » ;
  · A-1107 (application des mots de la règle validée) et A-1113 (Jean-Luc, 28-11-2026 à 12h12, « 1 ») : un type trop
    rare, ou sans opération, ne prouve pas de perte, le contrôle passe et le nombre s'affiche ;
  · A-1118 (b) (Jean-Luc, 28-11-2026 à 15h48) : un jour ABSENT du découpage rend le contrôle INCONNU.
LES CAS, un par fonction nommée dans le fragment de grille PLAN_R505/preuves/GRILLE_J.csv :
  J1  E5-3                   `MODULE_JUGEMENT.controle_ou_la_version_joue`, appelé par `grille_de_validation`
                             (contrôle `types_ou_elle_joue`) : 30 pertes différentes en baisse agitée → BLOQUE,
                             CONDITION, et c'est lui que le verdict nomme ; une version saine → PASSE ; un jour absent
                             → INCONNU ; la grille sans l'entrée → INCONNU.
  J2  E5-OU-LA-VERSION-JOUE  le type est celui du JOUR MÊME au jour du SIGNAL (pas l'après coup, pas l'entrée) ; une
                             version « HAUSSE » n'est jugée qu'en hausse, et un achat en baisse est INCONNU ; un
                             découpage qui ne se dit pas « du jour même » est refusé ; un jour sans type (première
                             année) est exclu et compté.
  J3  E5-OU-LA-VERSION-JOUE  la porte (`JUGER_UNE_FICHE._ou_la_version_joue`) lit le réglage de la fiche et le
                             découpage du jour même sur un dépôt fabriqué : indice FABRIQUÉ (jamais l'indice réel),
                             VRAI fichier des réglages des types de marché (R-732) ; types attendus écrits à la main.
  J4  E5-TYPE-TROP-RARE      `MODULE_JUGEMENT.perte_a_coup_sur_d_un_type` : une seule perte, deux pertes égales, aucune
                             opération → PASSE et la note s'affiche ; trente pertes → BLOQUE ; deux stops dans une
                             stratégie saine PASSENT, seuls (A-1241) ET par les deux appelants, le contrôle 3 du jour
                             même et le contrôle après coup (N20 du superviseur de la réunion 3 : SJ13, SJ14).
  J5  E4-3                   le TEST DU SIGNE (A-1246, Jean-Luc, 04-12-2026 à 00h13, « 1 » à l'option « Ajouter le
                             test du signe ») — DEPUIS A-1255 (Jean-Luc, 04-12-2026 à 20h14, « 1 » à « Seulement
                             l'afficher ») il NE BLOQUE PLUS : seul Student (A-1241) décide du statut PERDANT ; le signe
                             remplit la colonne « pertes plus fréquentes qu'ailleurs » (sa p, et ⚠️ sous le seuil) :
                             (a) le cas MESURÉ par la réunion 3 (N18) — 18 × +3 700 € et 12 × −2 800 €, un type de 30
                             pertes de −300 à −503 € → PASSE (Student p ≈ 0,18) avec ⚠️ affiché, aussi par les deux
                             appelants ; (b) une stratégie qui perd 60 % du temps partout, un type à 60 % de
                             pertes → PASSE (hypothèse nulle = fréquence de la stratégie, pas un demi) ; (c) les deux
                             stops de N18 : p de Student identique au calcul d'A-1241, signe p ≈ 0,19 → PASSE ;
                             (e) un trade à 0 € n'est pas une perte ; (f) le signe lit le seuil REÇU (pas 0,05 recopié) ;
                             AVEC A-1252 (Jean-Luc, 04-12-2026 à 19h30, « 1 » à « Garder la virgule ») et les
                             conditions du superviseur de l'essai signe qu'elle retient :
                             (g) nombre retenu INCONNU (cinq stops identiques) → INCONNU, le signe ne tranche pas ;
                             (h) Student « trop peu » (une seule perte dans une stratégie qui perd moins de 5 % du
                             temps) → PASSE, le signe ne bloque pas (R-505 v2 ⓔ) ;
                             (i) la bêta incomplète rend la queue binomiale EXACTE sur des entiers (≥ 20 cas calculés
                             en fractions, écart < 1e-12) ;
                             (j) LA VIRGULE : 30 pertes valant 4,6 observations, fréquence 0,5 → p = 0,5^4,6 ≈ 0,041
                             (forme fermée I_q(k, 1) = q^k), et 7 pertes sur 10 valant 10/3 observations → forme
                             fermée I_q(k, 2) ; (k) cinq grappes de six trades ouverts ensemble (1 gagnante, 4
                             perdantes) : 5 observations retenues, signe p = 0,337 → PASSE (compté un par un : 0,017) ;
                             (l) N25 : un type qui GAGNE en moyenne (+1 000 €) et perd plus souvent que la stratégie
                             → PASSE ; un type de gain moyen EXACTEMENT nul → PASSE (strictement négatif exigé) ;
                             (m) N26 : seuil = p du signe exactement → pas d'alerte ; le flottant juste au-dessus → ⚠️ ;
                             (n) le cas concret du superviseur SIGNE3 : 26 × −300 € et 4 × +1 500 € (rentable en
                             moyenne dans sa loi) → PASSE (Student p ≈ 0,45) avec ⚠️ (signe p ≈ 0,00016) ;
                             (o) le cas manquant du superviseur SIGNE3 : seul le nombre retenu de la STRATÉGIE est
                             inconnu → INCONNU, colonne INCONNU (A-1255 ③). Dans (b) à (m), « pas d'alerte » remplace
                             l'ancien « PASSE » là où le type passait parce que le signe ne bloquait pas.
  J6  E4-3                   la colonne au contrat (A-1255 ; « ce qui se partage se déclare ») : intitulé, trois
                             alertes, deux champs de EPOQUE_DU_VERDICT ; l'écrivain (`perte_a_coup_sur_d_un_type`), la
                             grille, le lecteur (AFFICHER_LE_VERDICT, AFF-9) et le vérificateur des verdicts s'y
                             confrontent ; une ligne hors contrat dans les SEULES lignes du jour même est nommée (R2
                             du superviseur SIGNE4, 04-12-2026 : SJ39).
  J7  E4-3                   PROPRIÉTÉ (R1 du superviseur SIGNE4, 04-12-2026) : sur les cas de J4 et J5 et un cas de
                             frontière (Student p ≈ 0,061), remplacer la p du signe par 0, 1 ou « non calculable » ne
                             change aucun statut, ni l'état des deux appelants ; un témoin prouve que la doublure est
                             lue. SJ37 et SJ38 (Y1, Y2 du superviseur : reblocages PARTIELS) doivent mordre.
LES SABOTAGES (R-731) : chacun fausse UN programme d'une copie, rejoue ses cas visés par le protocole « --un-cas » ;
au moins un doit tomber.

① RÔLE — Voir ci-dessus. ② CONTEXTE D'APPEL — À la main, le prouveur des lignes (PROUVER_LES_LIGNES_BRANCHEES, par
  « --un-cas »), le circuit des épreuves sur GitHub. ③ ENTRÉE — la racine d'un dépôt (programmes/, donnees/,
  gouvernance/). ④ CONDITIONS D'ENTRÉE — gouvernance/REGISTRE_REGLES.md, donnees/REGLAGES_DES_TYPES_DE_MARCHE.csv et
  donnees/CALENDRIER_EURONEXT.csv lisibles. ⑤ SORTIE — le code : 0 tout vert, 1 un rouge, 2 impossible de jouer.
⑥ TRAITEMENT — `main`. ⑦ UNITÉ — euros, dates AAAA-MM-JJ. ⑧ POURQUOI — R-731, R-732, R-734.
⑨ CE QUI CLOCHE — ① Les chiffres de ces cas sont synthétiques : ils ne dépendent pas des dividendes (lot D). ② J3 ne
  prouve pas que l'indice réel donne les bons types : il prouve la lecture et le calcul sur un indice connu. ③ MESURÉ
  (03-12-2026) et NON CHANGÉ : un type dont toutes les opérations ont le MÊME gain (cinq stops identiques) a des
  observations indépendantes INCONNUES (`observations_independantes` : « ressemblance sans sens ») et rend le contrôle
  INCONNU, comme `controle_des_types_de_marche` depuis toujours ; deux pertes DIFFÉRENTES suffisent à « perdant à coup
  sûr » (Student à 1 degré de liberté). Signalé au superviseur. DU 04-12-2026 à 00h28 (A-1246) À A-1252 : le test du
  signe rendait ce type PERDANT (J5 (g) : cinq stops à −2 800 € dans 18 × +3 700 / 12 × −2 800, signe p = 0,027) ;
  DEPUIS A-1252 (04-12-2026, 19h30) il redevient INCONNU : sans nombre retenu, le signe ne tranche pas (A-1113).
  ④ SJ19 et SJ20 ont été RETOURNÉS par A-1252 : ils sabotaient « le signe ne bloque plus quand Student dit trop peu /
  mesure manquante » ; ils sabotent désormais l'inverse — le signe qui bloque quand Student dit « trop peu » (SJ19), le
  signe qui tranche sur un nombre retenu INCONNU (SJ20). Les anciennes ancres n'existent plus dans le code.
  ⑤ A-1255 (04-12-2026, 20h14) : le signe ne bloque plus. Les sabotages qui visaient la variable du BLOCAGE
  (`par_le_signe`, disparue) — SJ15, SJ18, SJ21, SJ22, SJ23 — sont RECALÉS sur la variable de l'ALERTE (`alerte`), même
  geste ; SJ19 vise la remise à zéro de l'alerte quand Student dit « trop peu ». Leurs cas visés (a), (f), (h), (l),
  (m) lisent désormais la colonne au lieu du statut : la preuve est gardée (chacun rougit encore). Neufs : SJ28 (le
  signe rebloque), SJ29 et SJ30 (X1 et X2 du superviseur SIGNE3 transposés), SJ31 à SJ36 (la colonne au contrat).
  ⑥ RÉUNION 8 (04-12-2026) : R1 et R2 du superviseur SIGNE4 (verdict DE FOND) — J7 (propriété) et J6 ⑤bis ; SJ37, SJ38,
  SJ39 = ses Y1, Y2, Y3. DÉLÉGUÉ — À REVOIR PAR JEAN-LUC (A-1160).
⑩ EFFET — Dossiers temporaires, effacés. ⑪ TERMINAISON — Rend la main ; chaque sous-processus est borné (300 s).
"""
import datetime as dt
import math
import os
import shutil
import subprocess
import sys
import tempfile

CAS_SEUIL = 0.05     # le seuil `epoque_perdante` de la table de la loi (n°58) ; relu dans J1 à la vraie table


def _modules(racine):
    """Charge les programmes de la racine. ① RÔLE — jouer le code de la racine donnée (copie du prouveur comprise).
    ② CONTEXTE D'APPEL — chaque cas. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — programmes/ sous la racine.
    ⑤ SORTIE — DEUX valeurs : MODULE_JUGEMENT, CONTRATS_DES_FICHIERS. [rend: 2] ⑥ TRAITEMENT — sys.path en tête.
    ⑦ UNITÉ — —. ⑧ POURQUOI — le prouveur neutralise le TEXTE de la copie. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — sys.path.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    p = os.path.join(os.path.abspath(racine), "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    import MODULE_JUGEMENT as J
    import CONTRATS_DES_FICHIERS as C
    return J, C


def _ops(gains, debut="2030-01-07", pas=3):
    """Des opérations synthétiques. ① RÔLE — vérité connue. ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — les gains (euros),
    le premier jour, l'écart en jours. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : la liste. [rend: 1]
    ⑥ TRAITEMENT — signal = entrée, sortie le lendemain, une opération tous les `pas` jours civils, sans chevauchement.
    ⑦ UNITÉ — euros. ⑧ POURQUOI — des observations indépendantes = des opérations. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    d0 = dt.date.fromisoformat(debut)
    ops = []
    for i, g in enumerate(gains):
        d = d0 + dt.timedelta(days=i * pas)
        ops.append({"net": float(g), "net_glissement_paye": float(g), "date_signal": d.isoformat(), "date_entree": d.isoformat(),
                    "date_sortie": (d + dt.timedelta(days=1)).isoformat(), "valeur": "X"})
    return ops


def _ou(ops_par_type, qj="toujours", jour_meme=True, extra=None):
    """L'entrée `ou_la_version_joue` de la grille. ① RÔLE — vérité connue. ② CONTEXTE D'APPEL — les cas.
    ③ ENTRÉE — {type : opérations}, le réglage, le drapeau, des dates en plus. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs : les opérations réunies, l'entrée. [rend: 2] ⑥ TRAITEMENT — le type de chaque date de
    signal. ⑦ UNITÉ — —. ⑧ POURQUOI — vérité connue. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    types, tout = dict(extra or {}), []
    for t, ops in ops_par_type.items():
        for o in ops:
            types.setdefault(o["date_signal"], t)
        tout += ops
    return tout, {"quand_jouer": qj, "jour_meme": jour_meme, "types_du_jour_meme": types}


# trente pertes DIFFÉRENTES (un écart-type) : perdant à coup sûr ; des gains francs dans un autre type
PERTES = [-300.0 - 7 * i for i in range(30)]
GAINS = [900.0] * 20 + [-300.0] * 10


def j1(racine):
    """E5-3 : le contrôle 3 est calculé par la grille, CONDITION, et bloque. ① RÔLE — ① du fichier, J1.
    ② CONTEXTE D'APPEL — `main`, `--un-cas J1`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — le REGISTRE lisible.
    ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail. [rend: 2] ⑥ TRAITEMENT — la vraie table (R-732 : la ligne
    `epoque_perdante` du REGISTRE), puis cinq appels de `grille_de_validation`. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731.
    ⑨ CE QUI CLOCHE — les autres contrôles sont INCONNU (entrées absentes) : l'effet sur le verdict se prouve par
    `verdict_par_inclusion`. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    J, C = _modules(racine)
    table = J.table_de_la_loi(open(os.path.join(racine, "gouvernance/REGISTRE_REGLES.md"), encoding="utf-8").read())
    table.update(J.table_des_seuils_en_attente(racine))
    seuil, r = J.seuil_de_la_loi(table, "epoque_perdante")
    faux = []
    if seuil != CAS_SEUIL:
        faux.append("seuil epoque_perdante lu %r (%s), attendu 0,05 (n°58)" % (seuil, r))
    hausse = _ops(GAINS)
    baisse = _ops(PERTES, debut="2030-06-03")
    ops, ou = _ou({"HAUSSE_CALME": hausse, "BAISSE_AGITEE": baisse})
    c = J.grille_de_validation(table, "1", 1, ops=ops, ou_la_version_joue=ou)["controles"].get("types_ou_elle_joue")
    if not c or (c["etat"], c["role"], c["valeur"]) != ("BLOQUE", "CONDITION", 1) or "BAISSE_AGITEE" not in c["raison"]:
        faux.append("perdante en baisse agitée : %r" % ({k: c.get(k) for k in ("etat", "role", "valeur", "raison")}
                                                         if c else c))
    ops2, ou2 = _ou({"HAUSSE_CALME": hausse, "BAISSE_AGITEE": _ops([900.0, -300.0] * 10, debut="2030-06-03")})
    c2 = J.grille_de_validation(table, "1", 1, ops=ops2, ou_la_version_joue=ou2)["controles"]["types_ou_elle_joue"]
    if c2["etat"] != "PASSE":
        faux.append("saine : %s %s" % (c2["etat"], c2["raison"][:120]))
    # un jour ABSENT du découpage (A-1118 (b)) : INCONNU, jamais exclu en silence
    ou3 = dict(ou, types_du_jour_meme={d: t for d, t in ou["types_du_jour_meme"].items()
                                       if d != baisse[-1]["date_signal"]})
    c3 = J.grille_de_validation(table, "1", 1, ops=ops, ou_la_version_joue=ou3)["controles"]["types_ou_elle_joue"]
    if c3["etat"] != "INCONNU" or "absent" not in c3["raison"]:
        faux.append("jour absent : %s %s" % (c3["etat"], c3["raison"][:120]))
    c4 = J.grille_de_validation(table, "1", 1, ops=ops)["controles"]["types_ou_elle_joue"]
    if c4["etat"] != "INCONNU":
        faux.append("sans l'entrée : %s" % c4["etat"])
    # le verdict : tout le reste PASSE, ce contrôle BLOQUE → c'est lui qui retient, motif ÉPOQUE PERDANTE
    ctl = {k: {"etat": "PASSE", "role": "CONDITION"} for k in C.CONTROLES_DU_VERDICT}
    ctl["types_ou_elle_joue"] = dict(c)
    premier = J.verdict_par_inclusion(ctl, list(C.CONTROLES_DU_VERDICT), "1")
    if premier != "types_ou_elle_joue" or J.MOTIF_DU_CONTROLE_QUI_BLOQUE.get(premier) != "ÉPOQUE PERDANTE":
        faux.append("premier bloquant %r" % premier)
    return not faux, " ; ".join(faux) or "BLOQUE en baisse agitée, PASSE saine, INCONNU jour absent et sans entrée"


def j2(racine):
    """E5-OU-LA-VERSION-JOUE : le découpage du jour même, au jour du signal, dans les types où elle joue.
    ① RÔLE — ① du fichier, J2. ② CONTEXTE D'APPEL — `main`, `--un-cas J2`. ③ ENTRÉE — la racine.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — six sous-cas sur
    `controle_ou_la_version_joue` et un sur la grille. ⑦ UNITÉ — —. ⑧ POURQUOI — A-1105, A-1220.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    J, C = _modules(racine)
    f = J.controle_ou_la_version_joue
    faux = []
    hausse, baisse = _ops(GAINS), _ops(PERTES, debut="2030-06-03")
    ops, ou = _ou({"HAUSSE_CALME": hausse, "BAISSE_AGITEE": baisse})
    # (a) l'après coup dit « hausse calme » partout ; le jour même dit « baisse agitée » pour les pertes : la grille
    # juge le jour même (contrôle 3) — l'après coup ne sert qu'à `epoques` (A-1096, A-1105)
    apres = {o["date_entree"]: "HAUSSE_CALME" for o in ops}
    r = J.grille_de_validation(J.table_de_la_loi(open(os.path.join(racine, "gouvernance/REGISTRE_REGLES.md"),
                                                      encoding="utf-8").read()), "1", 1, ops=ops,
                               types_des_seances_d_examen=apres, ou_la_version_joue=ou)["controles"]["types_ou_elle_joue"]
    lignes = {l["type_de_marche"]: l for l in r["detail"].get("types", [])}
    if r["etat"] != "BLOQUE" or lignes.get("BAISSE_AGITEE", {}).get("n_operations") != 30:
        faux.append("(a) jour même contre après coup : %s %s" % (r["etat"], r["raison"][:100]))
    # (b) le jour du SIGNAL, pas celui de l'entrée : l'entrée tombe un jour « hausse calme », le signal « baisse agitée »
    decal = [dict(o, date_entree=o["date_sortie"]) for o in baisse]
    ou_b = dict(ou, types_du_jour_meme=dict(ou["types_du_jour_meme"], **{o["date_entree"]: "HAUSSE_CALME"
                                                                          for o in decal}))
    rb = f(hausse + decal, ou_b, CAS_SEUIL)
    lb = {l["type_de_marche"]: l["n_operations"] for l in rb["detail"].get("types", [])}
    if rb["etat"] != "BLOQUE" or lb.get("BAISSE_AGITEE") != 30:
        faux.append("(b) jour du signal : %s %s" % (rb["etat"], lb))
    # (c) réglage « HAUSSE » : seuls les deux types de hausse sont jugés ; les baisses s'affichent « hors du réglage »
    _o, ou_c = _ou({"HAUSSE_CALME": hausse}, qj="HAUSSE")
    rc = f(hausse, ou_c, CAS_SEUIL)
    notes = {l["type_de_marche"]: l["note"] for l in rc["detail"].get("types", [])}
    if rc["etat"] != "PASSE" or rc["detail"].get("types_ou_elle_joue") != ["HAUSSE_CALME", "HAUSSE_AGITEE"] \
            or "hors du réglage" not in notes.get("BAISSE_AGITEE", ""):
        faux.append("(c) réglage HAUSSE : %s %s %s" % (rc["etat"], rc["detail"].get("types_ou_elle_joue"), notes))
    # (d) un achat un jour où le réglage ne la fait pas jouer : INCONNU (le jeu n'a pas appliqué son réglage)
    _o, ou_d = _ou({"HAUSSE_CALME": hausse, "BAISSE_AGITEE": baisse}, qj="HAUSSE")
    rd = f(ops, ou_d, CAS_SEUIL)
    if rd["etat"] != "INCONNU" or "ne la fait pas jouer" not in rd["raison"]:
        faux.append("(d) achat hors réglage : %s %s" % (rd["etat"], rd["raison"][:100]))
    # (e) un découpage qui ne se dit pas « du jour même » est refusé (A-1105)
    re_ = f(ops, dict(ou, jour_meme=False), CAS_SEUIL)
    if re_["etat"] != "INCONNU" or "JOUR MÊME" not in re_["raison"]:
        faux.append("(e) après coup refusé : %s" % re_["etat"])
    # (f) « toujours » : les quatre types ; un jour SANS TYPE (première année, INCONNU) est exclu et compté (A-1117)
    sans = _ops([-9000.0], debut="2031-01-06")
    _o, ou_f = _ou({"HAUSSE_CALME": hausse, "INCONNU": sans})
    rf = f(hausse + sans, ou_f, CAS_SEUIL)
    if rf["etat"] != "PASSE" or rf["detail"].get("operations_exclues_sans_type") != 1 \
            or len(rf["detail"].get("types_ou_elle_joue", [])) != 4:
        faux.append("(f) toujours et jour sans type : %s %s" % (rf["etat"], rf["detail"]))
    return not faux, " ; ".join(faux) or "jour même, jour du signal, réglage respecté, après coup refusé"


def _indice_fabrique(d):
    """Écrit l'indice FABRIQUÉ du dépôt de J3 et rend deux séances de type connu.
    ① RÔLE — un indice dont le type du jour même se sait à la main. ② CONTEXTE D'APPEL — `j3`.
    ③ ENTRÉE — le dossier du dépôt fabriqué. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : une séance « hausse
    calme », une séance « baisse agitée ». [rend: 2] ⑥ TRAITEMENT — jours ouvrés depuis le 2024-01-01 : 300 séances de
    hausse régulière (+0,1 % par séance, oscillation de ±0,05 % qui décroît), puis 40 séances de chute heurtée (−3 % puis +1 %, en
    alternance). ⑦ UNITÉ — points d'indice. ⑧ POURQUOI — séance 290 (le voyant n'existe qu'après METEO_DU_MARCHE.
    SEANCES_PLUS_HAUT séances) : au-dessus de sa moyenne des 200 séances, volatilité plus BASSE que toutes les
    précédentes (l'oscillation décroît) → HAUSSE_CALME ; séance 330 : trente
    séances de chute, sous la moyenne, volatilité dix fois celle de la hausse → BAISSE_AGITEE. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — écrit un fichier. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    jours, x = [], dt.date(2024, 1, 1)
    while len(jours) < 340:
        if x.weekday() < 5:
            jours.append(x.isoformat())
        x += dt.timedelta(days=1)
    prix, p = [], 100.0
    for i in range(340):
        if i < 300:
            # oscillation qui DÉCROÎT : la volatilité du jour est toujours parmi les plus basses connues (calme sûr)
            p = 100.0 * math.exp(0.001 * i) * (1 + 0.0005 * (1 - i / 600.0) * (-1) ** i)
        else:
            p *= 0.97 if i % 2 == 0 else 1.01
        prix.append(p)
    os.makedirs(os.path.join(d, "donnees", "sources_indice"), exist_ok=True)
    with open(os.path.join(d, "donnees", "sources_indice", "INDICE_CAC40.csv"), "w", encoding="utf-8") as f:
        f.write("date,bnains,yahoo\n")
        for j, v in zip(jours, prix):
            f.write("%s,%.6f,%.6f\n" % (j, v, v))
    return jours[290], jours[330]


def j3(racine):
    """E5-OU-LA-VERSION-JOUE, côté porte : `JUGER_UNE_FICHE._ou_la_version_joue` sur un dépôt fabriqué.
    ① RÔLE — ① du fichier, J3. ② CONTEXTE D'APPEL — `main`, `--un-cas J3`. ③ ENTRÉE — la racine (programmes et
    VRAIS fichiers des réglages et du calendrier). ④ CONDITIONS D'ENTRÉE — ④ du fichier. ⑤ SORTIE — DEUX valeurs.
    [rend: 2] ⑥ TRAITEMENT — dépôt fabriqué (indice fabriqué, réglages et calendrier réels liés), quatre fiches, puis
    l'entrée de la porte passée au contrôle 3. ⑦ UNITÉ — —. ⑧ POURQUOI — R-732 : le VRAI fichier des réglages des
    types de marché (fenêtre, centile) est celui que la porte lit. ⑨ CE QUI CLOCHE — le module des types garde son
    découpage en mémoire par racine : un dossier neuf par appel. ⑩ EFFET — dossier temporaire, effacé.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    J, C = _modules(racine)
    import JUGER_UNE_FICHE as P
    d = tempfile.mkdtemp(prefix="lot_j3_")
    faux = []
    try:
        os.makedirs(os.path.join(d, "donnees"))
        for f in ("REGLAGES_DES_TYPES_DE_MARCHE.csv", "CALENDRIER_EURONEXT.csv"):
            os.symlink(os.path.join(os.path.abspath(racine), "donnees", f), os.path.join(d, "donnees", f))
        calme, agite = _indice_fabrique(d)
        o, r = P._ou_la_version_joue(d, {"id": "J3", "quand_jouer": "AGITE"})
        if o is None:
            return False, "porte : rien rendu : %s" % r
        if (o["quand_jouer"], o["jour_meme"]) != ("AGITE", True) or o["types_du_jour_meme"].get(calme) != \
                "HAUSSE_CALME" or o["types_du_jour_meme"].get(agite) != "BAISSE_AGITEE":
            faux.append("types lus : %s %s=%s %s=%s" % (o["quand_jouer"], calme, o["types_du_jour_meme"].get(calme),
                                                       agite, o["types_du_jour_meme"].get(agite)))
        o2, _r = P._ou_la_version_joue(d, {"id": "J3b", "quand_jouer": ""})
        if not o2 or o2["quand_jouer"] != "toujours":
            faux.append("réglage vide : %r" % (o2 and o2["quand_jouer"]))
        o3, r3 = P._ou_la_version_joue(d, {"id": "J3c", "quand_jouer": "PLUIE"})
        if o3 is not None or "quand" not in r3:
            faux.append("réglage illisible accepté : %r" % (r3,))
        # la chaîne porte → contrôle 3 : une version « CALME » qui achète le jour « baisse agitée » → INCONNU ;
        # une version « AGITE » qui y perd → jugée
        op = {"net": -500.0, "net_glissement_paye": -500.0, "date_signal": agite, "date_entree": agite, "date_sortie": agite, "valeur": "X"}
        oc, _r = P._ou_la_version_joue(d, {"id": "J3d", "quand_jouer": "CALME"})
        rc = J.controle_ou_la_version_joue([op], oc, CAS_SEUIL)
        ra = J.controle_ou_la_version_joue([op], o, CAS_SEUIL)
        if rc["etat"] != "INCONNU" or ra["etat"] != "PASSE" or ra["detail"]["types_ou_elle_joue"] != \
                ["HAUSSE_AGITEE", "BAISSE_AGITEE"]:
            faux.append("porte → contrôle 3 : CALME %s, AGITE %s %s" % (rc["etat"], ra["etat"], ra["raison"][:80]))
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return not faux, " ; ".join(faux) or "réglage de la fiche et découpage du jour même lus par la porte"


def j4(racine):
    """E5-TYPE-TROP-RARE : trop rare → PASSE et affiché ; assez de preuves → BLOQUE.
    ① RÔLE — ① du fichier, J4. ② CONTEXTE D'APPEL — `main`, `--un-cas J4`. ③ ENTRÉE — la racine.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — la fonction partagée, puis le
    contrôle 3. ⑦ UNITÉ — euros. ⑧ POURQUOI — A-1107, A-1113. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    J, C = _modules(racine)
    faux = []
    for nom, gains, attendu, mot in (("une perte", [-5000.0], "PASSE", "trop peu"),
                                     # deux pertes très dispersées : perdante, mais rien n'est PROUVÉ (p ≈ 0,24)
                                     ("deux pertes dispersées", [-100.0, -5000.0], "PASSE", ""),
                                     ("aucune opération", [], "PASSE", "aucune opération"),
                                     ("trente pertes", PERTES, "PERDANT", "")):
        ligne = {}
        o_t = _ops(gains, debut="2030-06-03")
        # réunion 3 (A-1241) : la stratégie est ici le type seul — l'écart-type regroupé est celui du type
        st, r = J.perte_a_coup_sur_d_un_type(o_t, CAS_SEUIL, ligne, o_t)
        if st != attendu or mot not in ligne.get("note", ""):
            faux.append("%s : %s %r" % (nom, st, ligne.get("note")))
    # RÉUNION 3 — A-1241 (Jean-Luc, 03-12-2026 à 21h47, « 1 ») ; N18 du superviseur de la réunion 2 : deux stops presque
    # égaux (−2 105 et −2 110 €) dans la stratégie SAINE du superviseur (60 % d'objectifs à +3 700 €, 40 % de stops à
    # −2 800 € : 18 et 12 trades) NE SONT PLUS « perdants à coup sûr » (variance du seul type : p = 0,0004) ; trente
    # stops dans la même stratégie le restent (la variance regroupée n'éteint pas le contrôle)
    strategie = _ops([3700.0] * 18 + [-2800.0] * 12)
    deux = _ops([-2105.0, -2110.0], debut="2031-06-02", pas=30)
    ligne = {}
    st, r = J.perte_a_coup_sur_d_un_type(deux, CAS_SEUIL, ligne, strategie + deux)
    if st != "PASSE" or not (ligne.get("p_perdante") or 0) > CAS_SEUIL:
        faux.append("deux stops (A-1241) : %s p=%s" % (st, ligne.get("p_perdante")))
    trente = _ops([-2800.0 - 3 * i for i in range(30)], debut="2032-01-05")
    ligne_t = {}
    st_t, _r = J.perte_a_coup_sur_d_un_type(trente, CAS_SEUIL, ligne_t, strategie + trente)
    if st_t != "PERDANT":
        faux.append("trente stops dans une stratégie (A-1241) : %s p=%s" % (st_t, ligne_t.get("p_perdante")))
    # N20 du superviseur de la réunion 3 : les mêmes deux stops PASSANT PAR LES DEUX APPELANTS — le contrôle 3 du jour
    # même (`controle_ou_la_version_joue`) et le contrôle après coup (`controle_des_types_de_marche`). Un appelant qui
    # passerait le type lui-même au lieu de toute la stratégie remettrait la variance du seul type (p = 0,0004) : BLOQUE.
    ops_n20, ou_n20 = _ou({"HAUSSE_CALME": strategie, "BAISSE_AGITEE": deux})
    r_jm = J.controle_ou_la_version_joue(ops_n20, ou_n20, CAS_SEUIL)
    r_ac = J.controle_des_types_de_marche(ops_n20, {o["date_entree"]: t for t, l in (("HAUSSE_CALME", strategie),
                                                                                   ("BAISSE_AGITEE", deux)) for o in l},
                                          CAS_SEUIL)
    for nom_c, rc_ in (("jour même", r_jm), ("après coup", r_ac)):
        if rc_["etat"] != "PASSE":
            faux.append("deux stops par le contrôle %s (A-1241, N20) : %s %s" % (nom_c, rc_["etat"], rc_["raison"][:90]))
    hausse = _ops(GAINS)
    ops, ou = _ou({"HAUSSE_CALME": hausse, "BAISSE_AGITEE": _ops([-5000.0], debut="2030-06-03")})
    rc = J.controle_ou_la_version_joue(ops, ou, CAS_SEUIL)
    notes = {l["type_de_marche"]: l["note"] for l in rc["detail"].get("types", [])}
    if rc["etat"] != "PASSE" or "trop peu" not in notes.get("BAISSE_AGITEE", "") \
            or notes.get("BAISSE_CALME") != "aucune opération":
        faux.append("contrôle 3 avec un type rare : %s %s" % (rc["etat"], notes))
    return not faux, " ; ".join(faux) or ("trop rare et vide passent, affichés ; trente pertes bloquent ; deux stops "
                                          "dans une stratégie passent (p = %.3g, A-1241)" % ligne.get("p_perdante"))


def j5(racine):
    """E4-3 : le test du signe (A-1246, à virgule par A-1252) est CALCULÉ et AFFICHÉ dans la colonne « pertes plus
    fréquentes qu'ailleurs » ; depuis A-1255 il NE BLOQUE PLUS : seul Student (A-1241) décide du statut PERDANT.
    ① RÔLE — ① du fichier, J5. ② CONTEXTE D'APPEL — `main`, `--un-cas J5`. ③ ENTRÉE — la racine.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail. [rend: 2] ⑥ TRAITEMENT — (a) la fonction
    partagée puis les deux appelants sur le cas N18 ; (b) la stratégie à 60 % de pertes ; (c) N18 deux stops ; (e) le
    zéro ; (f) un seuil reçu de 1e-6 ; (g) à (m) A-1252 et les conditions du superviseur ; (n) le cas concret du
    superviseur SIGNE3 ; (o) le cas manquant du superviseur SIGNE3 (voir l'en-tête du fichier).
    ⑦ UNITÉ — euros ; probabilités ; observations. ⑧ POURQUOI — A-1246, A-1252, A-1255 ; cas (a) mesuré par la réunion 3
    (SUPERVISEUR_REU3.md, N18 : Student regroupé p = 0,181) ; N25, N26 (SUPERVISEUR_SIGNE.md) ; points ② ④ ⑤ de
    SUPERVISEUR_SIGNE3.md ; R-731.
    ⑨ CE QUI CLOCHE — chiffres synthétiques ; (b) prouve l'hypothèse nulle sur UN cas, pas son calibrage.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    J, C = _modules(racine)
    faux = []
    A = "alerte_pertes_plus_frequentes"
    P = "p_pertes_plus_frequentes"
    strategie = _ops([3700.0] * 18 + [-2800.0] * 12)
    # (a) le cas N18 mesuré : 30 pertes de −300 à −503 € (PERTES) — Student passe (p ≈ 0,18) ; le signe (p ≈ 2e-5)
    # NE BLOQUE PLUS (A-1255) : le type PASSE, et la colonne affiche ⚠️ (SJ15, SJ28 le défont)
    petites = _ops(PERTES, debut="2032-01-05")
    ligne = {}
    st, r = J.perte_a_coup_sur_d_un_type(petites, CAS_SEUIL, ligne, strategie + petites)
    if st != "PASSE" or r != "" or not (ligne.get("p_perdante") or 0) > CAS_SEUIL or ligne.get(A) != "⚠️" \
            or not (ligne.get(P) if ligne.get(P) is not None else 1) < CAS_SEUIL:
        faux.append("(a) cas N18 : %s p_student=%s colonne=%r/%r %r" % (st, ligne.get("p_perdante"), ligne.get(A),
                                                                      ligne.get(P), r[:160]))
    p_a = ligne.get("p_perdante")
    ops_a, ou_a = _ou({"HAUSSE_CALME": strategie, "BAISSE_AGITEE": petites})
    r_jm = J.controle_ou_la_version_joue(ops_a, ou_a, CAS_SEUIL)
    r_ac = J.controle_des_types_de_marche(ops_a, {o["date_entree"]: t for t, l in (("HAUSSE_CALME", strategie),
                                                                                 ("BAISSE_AGITEE", petites)) for o in l},
                                          CAS_SEUIL)
    for nom_c, rc_, champ in (("jour même", r_jm, "types"), ("après coup", r_ac, "epoques")):
        l_ = {l["type_de_marche"]: l for l in (rc_.get("detail") or {}).get(champ, [])}
        if rc_["etat"] != "PASSE" or l_.get("BAISSE_AGITEE", {}).get(A) != "⚠️" \
                or l_.get("HAUSSE_CALME", {}).get(A) != "":
            faux.append("(a) par le contrôle %s : %s %s %r" % (nom_c, rc_["etat"], rc_["raison"][:120],
                                                              {k: v.get(A) for k, v in l_.items()}))
    # (b) 60 % de pertes partout (gains +1 600 €, pertes −1 000 €) ; le type : 40 gains, 60 pertes → PASSE, pas d'alerte
    ailleurs = _ops([1600.0] * 16 + [-1000.0] * 24)
    type_b = _ops([1600.0] * 40 + [-1000.0] * 60, debut="2032-01-05")
    ligne_b = {}
    st_b, r_b = J.perte_a_coup_sur_d_un_type(type_b, CAS_SEUIL, ligne_b, ailleurs + type_b)
    sg_b = J.probabilite_de_perte_par_le_signe([o["net"] for o in type_b], [o["net"] for o in ailleurs + type_b],
                                              J.observations_independantes(type_b)["n_observations"])
    if st_b != "PASSE" or abs(sg_b["frequence_de_perte"] - 0.6) > 1e-12 or not sg_b["p_signe"] > CAS_SEUIL \
            or ligne_b.get(A) != "":
        faux.append("(b) 60 %% de pertes partout : %s %s %r %r" % (st_b, sg_b, ligne_b.get(A), r_b[:120]))
    # (c) N18 : les deux stops — la p de Student est exactement celle d'A-1241 ; signe p = (14/32)² ≈ 0,19 : pas d'alerte
    deux = _ops([-2105.0, -2110.0], debut="2031-06-02", pas=30)
    ligne_c = {}
    st_c, _r = J.perte_a_coup_sur_d_un_type(deux, CAS_SEUIL, ligne_c, strategie + deux)
    tous_c = strategie + deux
    p_1241 = J.probabilite_epoque_perdante([o["net"] for o in deux], J.observations_independantes(deux)["n_observations"],
                                           [o["net"] for o in tous_c],
                                           J.observations_independantes(tous_c)["n_observations"])["p_perdante"]
    sg_c = J.probabilite_de_perte_par_le_signe([-2105.0, -2110.0], [o["net"] for o in tous_c],
                                              J.observations_independantes(deux)["n_observations"])
    if st_c != "PASSE" or ligne_c.get("p_perdante") != p_1241 or abs(sg_c["p_signe"] - (14 / 32) ** 2) > 1e-12 \
            or ligne_c.get(A) != "" or ligne_c.get(P) != sg_c["p_signe"]:
        faux.append("(c) N18 : %s p=%s (A-1241 : %s) signe %s colonne %r/%r" % (
            st_c, ligne_c.get("p_perdante"), p_1241, sg_c, ligne_c.get(A), ligne_c.get(P)))
    # (e) un trade à 0 € n'est pas une perte : cinq zéros dans une stratégie qui perd une fois sur dix → aucune perte
    sg_e = J.probabilite_de_perte_par_le_signe([0.0] * 5, [0.0] * 5 + [500.0] * 4 + [-500.0], 5)
    if (sg_e["pertes"], sg_e["p_signe"], sg_e["frequence_de_perte"]) != (0, 1.0, 0.1):
        faux.append("(e) zéro : %s" % sg_e)
    # (f) l'alerte compare au seuil REÇU : à 1e-6, le cas (a) (p du signe ≈ 2,3e-5) n'a plus d'alerte (SJ18)
    ligne_f = {}
    st_f, r_f = J.perte_a_coup_sur_d_un_type(petites, 1e-6, ligne_f, strategie + petites)
    if st_f != "PASSE" or ligne_f.get(A) != "":
        faux.append("(f) seuil reçu 1e-6 : %s %r %r" % (st_f, ligne_f.get(A), r_f[:120]))
    # (g) A-1252 : cinq stops IDENTIQUES, nombre retenu INCONNU (« ressemblance sans sens ») → INCONNU, le signe ne
    # se mesure pas (A-1113) : colonne INCONNU, p nulle ; compté un par un, il aurait dit p ≈ 0,027 (SJ20 le remet)
    cinq = _ops([-2800.0] * 5, debut="2032-01-05")
    ligne_g = {}
    st_g, r_g = J.perte_a_coup_sur_d_un_type(cinq, CAS_SEUIL, ligne_g, strategie + cinq)
    sg_g = J.probabilite_de_perte_par_le_signe([o["net"] for o in cinq], [o["net"] for o in strategie + cinq], None)
    if st_g != "INCONNU" or "MESURE MANQUANTE" not in r_g or sg_g["p_signe"] is not None \
            or "MESURE MANQUANTE" not in (sg_g["motif"] or "") or (ligne_g.get(A), ligne_g.get(P)) != ("INCONNU", None):
        faux.append("(g) nombre retenu inconnu : %s %r %s %r/%r" % (st_g, r_g[:160], sg_g, ligne_g.get(A), ligne_g.get(P)))
    # (h) A-1252 (R-505 v2 ⓔ) : une seule perte, stratégie qui perd 1 fois sur 41 : Student « trop peu » → PASSE et PAS
    # d'alerte, même si le signe dit p = 1/41 ≈ 0,024 < 0,05 — la p reste affichée (SJ19 remet l'alerte)
    rare, une = _ops([900.0] * 39 + [-300.0]), _ops([-400.0], debut="2032-01-05")
    ligne_h = {}
    st_h, r_h = J.perte_a_coup_sur_d_un_type(une, CAS_SEUIL, ligne_h, rare + une)
    sg_h = J.probabilite_de_perte_par_le_signe([-400.0], [o["net"] for o in rare + une], 1.0)
    if st_h != "PASSE" or "trop peu" not in ligne_h.get("note", "") or not sg_h["p_signe"] < CAS_SEUIL \
            or ligne_h.get(A) != "" or ligne_h.get(P) != sg_h["p_signe"]:
        faux.append("(h) trop peu pour Student : %s %r %r %s %r/%r" % (st_h, ligne_h.get("note"), r_h[:120], sg_h,
                                                                      ligne_h.get(A), ligne_h.get(P)))
    # (i) A-1252 : sur des ENTIERS, la bêta incomplète rend EXACTEMENT la queue binomiale P(X ≥ k), calculée ici en
    # fractions (aucun flottant) — 36 cas, écart < 1e-12 ; k = 0 → 1
    from fractions import Fraction
    pire, n_i = 0.0, 0
    for n_ in (1, 2, 5, 12, 30, 52):
        for k_ in sorted({0, 1, n_ // 2, n_}):
            for perd, total in ((1, 41), (27, 60), (7, 10)):
                q_ = Fraction(perd, total)
                exact = sum(Fraction(math.comb(n_, i)) * q_ ** i * (1 - q_) ** (n_ - i) for i in range(k_, n_ + 1))
                p_ = J.probabilite_de_perte_par_le_signe([-1.0] * k_ + [1.0] * (n_ - k_),
                                                         [-1.0] * perd + [1.0] * (total - perd), n_)["p_signe"]
                pire, n_i = max(pire, abs(p_ - float(exact))), n_i + 1
    if n_i < 20 or not pire < 1e-12:
        faux.append("(i) queue binomiale exacte : %d cas, écart max %.3g" % (n_i, pire))
    # (j) A-1252, LA VIRGULE : 30 pertes valant 4,6 observations, fréquence 0,5 → I_0,5(4,6 ; 1) = 0,5^4,6 ≈ 0,0412
    # (l'exemple présenté à Jean-Luc ; arrondis : 4 sur 4 → 0,0625, 5 sur 5 → 0,031, 4 sur 5 → 0,19) ; et 7 pertes sur
    # 10 valant 10/3 observations : k = 7/3, n − k + 1 = 2 → forme fermée I_q(k, 2) = q^k (1 + k (1 − q))
    sg_j = J.probabilite_de_perte_par_le_signe([-300.0] * 30, [-300.0] * 30 + [900.0] * 30, 4.6)
    sg_j2 = J.probabilite_de_perte_par_le_signe([-300.0] * 7 + [900.0] * 3, [-300.0] * 10 + [900.0] * 10, 10 / 3)
    k2 = 7 / 3
    if abs(sg_j["p_signe"] - 0.5 ** 4.6) > 1e-12 or abs(sg_j["pertes_retenues"] - 4.6) > 1e-12 \
            or abs(sg_j2["p_signe"] - 0.5 ** k2 * (1 + k2 * 0.5)) > 1e-12:
        faux.append("(j) la virgule : %s · %s" % (sg_j, sg_j2))
    # (k) A-1252, point 1 du superviseur : cinq grappes de six trades OUVERTS ENSEMBLE (1 gagnante, 4 perdantes) dans la
    # stratégie de (a) : 5 observations retenues → signe p = 0,337 → PASSE, pas d'alerte ; compté un par un (24 sur
    # 30) : 0,017 → aurait affiché ⚠️ (SJ24, SJ25 le remettent)
    d0 = dt.date(2033, 1, 3)
    grappes = []
    for c_ in range(5):
        for j_ in range(6):
            g_ = (3700.0 if c_ < 1 else -2800.0) + 7 * j_ - 20
            e_, s_ = d0 + dt.timedelta(days=10 * c_), d0 + dt.timedelta(days=10 * c_ + 5)
            grappes.append({"net": g_, "net_glissement_paye": g_, "date_signal": e_.isoformat(),
                            "date_entree": e_.isoformat(), "date_sortie": s_.isoformat(), "valeur": "X"})
    ligne_k = {}
    st_k, r_k = J.perte_a_coup_sur_d_un_type(grappes, CAS_SEUIL, ligne_k, strategie + grappes)
    if st_k != "PASSE" or ligne_k.get("observations_retenues") != 5 or not ligne_k.get("gain_moyen_eur", 0) < 0 \
            or not (ligne_k.get("p_perdante") or 0) > CAS_SEUIL or ligne_k.get(A) != "" \
            or not (ligne_k.get(P) or 0) > CAS_SEUIL:
        faux.append("(k) grappes : %s retenues=%s gain=%s p_student=%s colonne %r/%r %r" % (
            st_k, ligne_k.get("observations_retenues"), ligne_k.get("gain_moyen_eur"), ligne_k.get("p_perdante"),
            ligne_k.get(A), ligne_k.get(P), r_k[:120]))
    # (l) N25 : l'alerte ⚠️ exige un gain moyen du type STRICTEMENT négatif. Un type de 40 trades (20 × +3 000,
    # 20 × −1 000 : +1 000 € en moyenne) dans une stratégie qui gagne 75 % du temps ailleurs : signe p ≈ 0,021 < 0,05,
    # mais le type GAGNE → pas d'alerte (SJ21) ; un type de gain moyen EXACTEMENT nul (29 × −100, 1 × +2 900) : signe
    # p ≈ 1,6e-4, Student p = 0,5 → pas d'alerte (SJ22)
    ailleurs_l = _ops([3700.0] * 60 + [-2800.0] * 20)
    type_l = _ops([3000.0] * 20 + [-1000.0] * 20, debut="2032-01-05")
    ligne_l = {}
    st_l, r_l = J.perte_a_coup_sur_d_un_type(type_l, CAS_SEUIL, ligne_l, ailleurs_l + type_l)
    sg_l = J.probabilite_de_perte_par_le_signe([o["net"] for o in type_l], [o["net"] for o in ailleurs_l + type_l],
                                               ligne_l.get("observations_retenues"))
    nul = _ops([-100.0] * 29 + [2900.0], debut="2032-01-05")
    ligne_n = {}
    st_n, r_n = J.perte_a_coup_sur_d_un_type(nul, CAS_SEUIL, ligne_n, strategie + nul)
    sg_n = J.probabilite_de_perte_par_le_signe([o["net"] for o in nul], [o["net"] for o in strategie + nul],
                                               ligne_n.get("observations_retenues"))
    if st_l != "PASSE" or not ligne_l.get("gain_moyen_eur", 0) > 0 or not (sg_l["p_signe"] or 1) < CAS_SEUIL \
            or ligne_l.get(A) != "":
        faux.append("(l) N25 type gagnant : %s gain=%s %s %r %r" % (st_l, ligne_l.get("gain_moyen_eur"), sg_l,
                                                                   ligne_l.get(A), r_l[:120]))
    if st_n != "PASSE" or ligne_n.get("gain_moyen_eur") != 0 or not (sg_n["p_signe"] or 1) < CAS_SEUIL \
            or ligne_n.get(A) != "":
        faux.append("(l) N25 gain nul : %s gain=%s %s %r %r" % (st_n, ligne_n.get("gain_moyen_eur"), sg_n,
                                                               ligne_n.get(A), r_n[:120]))
    # (m) N26 : la frontière de l'alerte est STRICTE. Le cas (a) avec un seuil reçu ÉGAL à la p de son signe → pas
    # d'alerte ; avec le flottant juste au-dessus → ⚠️ ; les deux PASSENT (Student, 0,181) (SJ23 : « <= » rougit)
    p_m = J.probabilite_de_perte_par_le_signe([o["net"] for o in petites], [o["net"] for o in strategie + petites],
                                              J.observations_independantes(petites)["n_observations"])["p_signe"]
    ligne_m, ligne_m2 = {}, {}
    st_m, r_m = J.perte_a_coup_sur_d_un_type(petites, p_m, ligne_m, strategie + petites)
    st_m2, r_m2 = J.perte_a_coup_sur_d_un_type(petites, math.nextafter(p_m, 1.0), ligne_m2, strategie + petites)
    if (st_m, st_m2, ligne_m.get(A), ligne_m2.get(A)) != ("PASSE", "PASSE", "", "⚠️"):
        faux.append("(m) N26 frontière à p = %r : %s %r · juste au-dessus : %s %r" % (p_m, st_m, ligne_m.get(A), st_m2,
                                                                                   ligne_m2.get(A)))
    # (n) LE CAS CONCRET DU SUPERVISEUR SIGNE3 (cas_concret.py, point ⑤) : 26 × −300 € et 4 × +1 500 € (gain moyen
    # −60 €, tiré d'une loi à +150 €), reste 42 × +3 700 et 28 × −2 800, une opération tous les 20 jours tenue 10
    # jours : avant A-1255, PERDANT « bloqué par le test du signe » (signe p = 0,00016, Student p = 0,4526) ; depuis,
    # PASSE avec ⚠️ affiché (SJ28 le rebloque)
    o0 = dt.date(2020, 1, 1)
    op_ = lambda g, d: {"net": float(g), "date_signal": (o0 + dt.timedelta(days=d)).isoformat(),
                        "date_entree": (o0 + dt.timedelta(days=d)).isoformat(),
                        "date_sortie": (o0 + dt.timedelta(days=d + 10)).isoformat(), "valeur": "X"}
    reste = [op_(3700 if i < 42 else -2800, 20 * i) for i in range(70)]
    typ = [op_(-300 if j < 26 else 1500, 20 * (70 + j)) for j in range(30)]
    ligne_s = {}
    st_s, r_s = J.perte_a_coup_sur_d_un_type(typ, CAS_SEUIL, ligne_s, reste + typ)
    if st_s != "PASSE" or abs((ligne_s.get("p_perdante") or 0) - 0.4526) > 1e-3 or ligne_s.get(A) != "⚠️" \
            or abs((ligne_s.get(P) or 1) - 0.000162) > 1e-5:
        faux.append("(n) cas du superviseur : %s p_student=%s colonne %r/%r %r" % (
            st_s, ligne_s.get("p_perdante"), ligne_s.get(A), ligne_s.get(P), r_s[:120]))
    # (o) LE CAS MANQUANT DU SUPERVISEUR SIGNE3 (points ② et ④ ; A-1255 ③) : le type (les 30 pertes de (a)) est mesuré,
    # mais UNE opération hors du type a une date de sortie illisible : le nombre retenu de la STRATÉGIE seule est
    # INCONNU → Student « MESURE MANQUANTE » → INCONNU, et la colonne affiche INCONNU (p nulle), alors que le signe,
    # calculé seul, dirait p < 0,05 (SJ29 = X1 transposé : la colonne garde p ; SJ30 = X2 transposé : le signe rebloque)
    casse = [dict(o) for o in strategie]
    casse[0]["date_sortie"] = "illisible"
    ligne_o = {}
    st_o, r_o = J.perte_a_coup_sur_d_un_type(petites, CAS_SEUIL, ligne_o, casse + petites)
    sg_o = J.probabilite_de_perte_par_le_signe([o["net"] for o in petites], [o["net"] for o in casse + petites],
                                               ligne_o.get("observations_retenues"))
    if st_o != "INCONNU" or "de la stratégie INCONNU" not in r_o or (ligne_o.get(A), ligne_o.get(P)) != ("INCONNU", None) \
            or not (sg_o["p_signe"] if sg_o["p_signe"] is not None else 1) < CAS_SEUIL \
            or ligne_o.get("observations_retenues") is None:
        faux.append("(o) stratégie seule à nombre inconnu : %s %r colonne %r/%r signe %s" % (
            st_o, r_o[:120], ligne_o.get(A), ligne_o.get(P), sg_o))
    return not faux, " ; ".join(faux) or ("signe AFFICHÉ, jamais bloquant : cas N18 PASSE avec ⚠️ (Student p = %.3g) "
                                          "par la fonction et les deux appelants ; 60 %% partout sans alerte (signe "
                                          "p = %.3g) ; N18 inchangé ; zéro non compté ; seuil reçu ; INCONNU reste "
                                          "INCONNU ; trop peu sans alerte ; %d queues binomiales exactes (écart %.2g) ; "
                                          "virgule 4,6 → %.4g ; grappes sans alerte ; N25 ; frontière stricte ; cas du "
                                          "superviseur PASSE avec ⚠️ ; stratégie seule inconnue → INCONNU"
                                          % (p_a, sg_b["p_signe"], n_i, pire, sg_j["p_signe"]))


def j6(racine):
    """E4-3 : la colonne « pertes plus fréquentes qu'ailleurs » (A-1255) au contrat : déclarée, écrite, filtrée par la
    grille, lue par l'affichage, confrontée par l'écrivain, le lecteur et le vérificateur des verdicts.
    ① RÔLE — ① du fichier, J6. ② CONTEXTE D'APPEL — `main`, `--un-cas J6`. ③ ENTRÉE — la racine.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail. [rend: 2] ⑥ TRAITEMENT — ① le contrat :
    intitulé (mots de la décision, écrits ici À LA MAIN comme vérité connue), trois alertes, deux champs ·
    ② `ecarts_des_pertes_plus_frequentes` sur une bonne ligne et quatre mauvaises · ③ l'écrivain lève sur une mauvaise
    ligne · ④ la grille (contrôle 3 et contrôle ⑦) garde les deux champs · ⑤ l'affichage AFF-9 montre la colonne des
    deux contrôles et son intitulé ; une ligne hors contrat → INCONNU ; ⑤bis une ligne hors contrat dans les SEULES
    lignes du jour même → INCONNU qui nomme « jour même » (R2 du superviseur SIGNE4) · ⑥ `_ecarts_d_un_verdict` nomme
    une alerte hors contrat. ⑦ UNITÉ — —. ⑧ POURQUOI — « ce qui se partage se déclare » ; A-1255 : « une colonne nouvelle du tableau
    du verdict […], intitulée "pertes plus fréquentes qu'ailleurs", avec sa probabilité et un signal ⚠️ sous 5 % ».
    ⑨ CE QUI CLOCHE — ⑤ passe par un rendu FABRIQUÉ à partir des vrais contrôles (pas par la porte JUGER_UNE_FICHE).
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    J, C = _modules(racine)
    import AFFICHER_LE_VERDICT as AV
    faux = []
    A, P = "alerte_pertes_plus_frequentes", "p_pertes_plus_frequentes"
    # ① le contrat — l'intitulé est celui d'A-1255, MOT POUR MOT
    if C.INTITULE_DES_PERTES_PLUS_FREQUENTES != "pertes plus fréquentes qu'ailleurs":
        faux.append("① intitulé %r" % C.INTITULE_DES_PERTES_PLUS_FREQUENTES)
    if tuple(C.ALERTES_DES_PERTES_PLUS_FREQUENTES) != ("⚠️", "", "INCONNU") \
            or tuple(C.COLONNES_DES_PERTES_PLUS_FREQUENTES) != (P, A) \
            or not set(C.COLONNES_DES_PERTES_PLUS_FREQUENTES) <= set(C.EPOQUE_DU_VERDICT):
        faux.append("① contrat %r %r" % (C.ALERTES_DES_PERTES_PLUS_FREQUENTES, C.EPOQUE_DU_VERDICT))
    # ② la confrontation : une bonne ligne passe, chaque mauvaise est nommée
    e = C.ecarts_des_pertes_plus_frequentes
    if e("bonne", {A: "⚠️", P: 0.01}) or e("bonne", {A: "", P: None}) or e("bonne", {A: "INCONNU", P: None}):
        faux.append("② bonnes lignes refusées")
    for nom, l_ in (("alerte hors liste", {A: "!", P: 0.01}), ("p hors [0, 1]", {A: "", P: 1.5}),
                    ("p booléenne", {A: "", P: True}), ("INCONNU avec p", {A: "INCONNU", P: 0.2}),
                    ("⚠️ sans p", {A: "⚠️", P: None}), ("alerte absente", {P: 0.2})):
        if not e(nom, l_):
            faux.append("② %s acceptée" % nom)
    # ③ l'écrivain se confronte au contrat
    try:
        J._confronter_la_colonne_du_signe({"type_de_marche": "X", A: "⚠️", P: None})
        faux.append("③ l'écrivain n'a pas levé sur « ⚠️ sans p »")
    except ValueError:
        pass
    # ④ la grille garde les deux champs, pour le contrôle 3 (jour même) et le contrôle ⑦ (après coup)
    strategie = _ops([3700.0] * 18 + [-2800.0] * 12)
    petites = _ops(PERTES, debut="2032-01-05")
    ops, ou = _ou({"HAUSSE_CALME": strategie, "BAISSE_AGITEE": petites})
    table = J.table_de_la_loi(open(os.path.join(racine, "gouvernance/REGISTRE_REGLES.md"), encoding="utf-8").read())
    g = J.grille_de_validation(table, "1", 1, ops=ops, ou_la_version_joue=ou)["controles"]["types_ou_elle_joue"]
    lg = {l["type_de_marche"]: l for l in g["detail"].get("types", [])}
    if g["etat"] != "PASSE" or lg.get("BAISSE_AGITEE", {}).get(A) != "⚠️":
        faux.append("④ grille, contrôle 3 : %s %r" % (g["etat"], {k: v.get(A) for k, v in lg.items()}))
    ac = J.controle_des_types_de_marche(ops, {o["date_entree"]: t for t, l in (("HAUSSE_CALME", strategie),
                                                                             ("BAISSE_AGITEE", petites)) for o in l},
                                        CAS_SEUIL)
    champs = list(C.EPOQUE_DU_VERDICT)
    filtrees = [{c: x[c] for c in champs} for x in ac["detail"]["epoques"]]   # le filtre de `_epoques` (même contrat)
    # ⑤ l'affichage AF-9 : la colonne des deux contrôles, et son intitulé
    rendu = {"controles": {"epoques": {"etat": ac["etat"], "detail": {"epoques": filtrees}},
                           "types_ou_elle_joue": g, "surapprentissage": {"valeur": 0.1}}}
    et, v, _c, r = AV.afficher_les_types_de_marche(rendu, {})
    vu = lambda lignes: {x["type_de_marche"]: x.get(A) for x in (lignes or [])}
    if et != "MONTRE" or vu(v["par_type"]).get("BAISSE_AGITEE") != "⚠️" \
            or vu(v["types_ou_elle_joue"]).get("BAISSE_AGITEE") != "⚠️" \
            or v.get("intitules", {}).get(P) != "pertes plus fréquentes qu'ailleurs" \
            or not all(x.get(P) is not None for x in v["par_type"] if x.get(A) == "⚠️"):
        faux.append("⑤ affichage : %s %r %r" % (et, v, r))
    casse = {"controles": {"epoques": {"detail": {"epoques": [dict(filtrees[0], **{A: "!"})]}}}}
    et2, _v2, _c2, r2 = AV.afficher_les_types_de_marche(casse, {})
    if et2 != "INCONNU" or "hors contrat" not in r2:
        faux.append("⑤ affichage d'une ligne hors contrat : %s %r" % (et2, r2))
    # ⑤bis R2 du superviseur SIGNE4 (04-12-2026) : la ligne hors contrat est SEULEMENT dans les lignes du JOUR MÊME
    # (contrôle 3) ; les lignes d'après coup sont bonnes. Le lecteur doit rendre INCONNU et nommer « jour même »
    # (Y3 du superviseur, devenu SJ39 : sans ce cas, retirer la confrontation des lignes du jour même passait inaperçu)
    g_casse = dict(g, detail=dict(g["detail"], types=[dict(g["detail"]["types"][0], **{A: "!"})]
                                  + list(g["detail"]["types"][1:])))
    rendu_jm = {"controles": {"epoques": {"etat": ac["etat"], "detail": {"epoques": filtrees}},
                              "types_ou_elle_joue": g_casse, "surapprentissage": {"valeur": 0.1}}}
    et3, _v3, _c3, r3 = AV.afficher_les_types_de_marche(rendu_jm, {})
    if et3 != "INCONNU" or "hors contrat" not in r3 or "jour même" not in r3:
        faux.append("⑤bis ligne hors contrat du jour même seulement : %s %r" % (et3, r3))
    # ⑥ le vérificateur des verdicts nomme une alerte hors contrat (et se tait sur une bonne ligne)
    def phrases(lignes):
        v_ = {"controles": {"types_ou_elle_joue": dict(g, detail=dict(g["detail"], types=lignes))}}
        return [x for x in C._ecarts_d_un_verdict("v", v_) if "pertes_plus_frequentes" in x]
    if phrases(g["detail"]["types"]) or not phrases([dict(g["detail"]["types"][0], **{A: "!"})]):
        faux.append("⑥ vérificateur : %r / %r" % (phrases(g["detail"]["types"]),
                                                  phrases([dict(g["detail"]["types"][0], **{A: "!"})])))
    return not faux, " ; ".join(faux) or ("colonne « pertes plus fréquentes qu'ailleurs » : contrat, confrontation, "
                                          "écrivain, grille, affichage des deux contrôles, vérificateur")


def j7(racine):
    """E4-3 : PROPRIÉTÉ — le statut d'un type ne dépend PAS du test du signe (A-1255 ; R1 du superviseur SIGNE4).
    ① RÔLE — prouver, sur les cas de J4 et J5 et deux cas de frontière, que remplacer la p du signe par 0, par 1 ou par
    « non calculable » ne change AUCUN statut (PASSE, PERDANT, INCONNU) rendu par `perte_a_coup_sur_d_un_type`, ni
    l'état des deux appelants (contrôle 3 du jour même, contrôle après coup).
    ② CONTEXTE D'APPEL — `main`, `--un-cas J7`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail. [rend: 2]
    ⑥ TRAITEMENT — ① pour chaque cas, le statut avec le VRAI signe ; ② `MODULE_JUGEMENT.probabilite_de_perte_par_le_signe`
    remplacé (dans le module, le temps d'un appel, puis remis) par une doublure qui appelle la vraie et n'en change que
    `p_signe` (0, 1, None — None avec un motif « MESURE MANQUANTE ») ; ③ statut identique exigé ; ④ TÉMOIN DE NON-VACUITÉ :
    sur le cas de frontière (Student p ≈ 0,061), la doublure p = 0 doit allumer ⚠️ et p = 1 l'éteindre — sinon la
    doublure n'est pas lue et la propriété ne prouve rien (rouge).
    ⑦ UNITÉ — euros ; probabilités. ⑧ POURQUOI — A-1255 (Jean-Luc, 04-12-2026 à 20h14, « 1 » à « Seulement
    l'afficher ») : « le test du signe NE BLOQUE PLUS ». SJ28 ne garde que le reblocage TOTAL ; le superviseur SIGNE4
    a mesuré que deux reblocages PARTIELS (Y1 : ⚠️ et Student p < 0,10 ; Y2 : ⚠️ et signe p < 1e-6) laissaient J1-J6
    verts. Ce cas en fait SJ37 et SJ38, qui doivent mordre ; c'est le geste B de
    SUPERVISEUR_SIGNE4_outils/simulation_student_seul.py (492 000 vérifications, 0 statut changé), réduit à des cas fixes.
    ⑨ CE QUI CLOCHE — les cas sont fixes, pas tirés : un reblocage limité à une région qu'aucun cas n'atteint passerait
    (la simulation du superviseur couvre le hasard, hors circuit). Le cas de frontière (Student p ≈ 0,061) est celui
    qui attrape Y1 ; un reblocage sur Student p dans ]0,061 ; 0,18[ seulement n'y serait pas vu.
    ⑩ EFFET — remplace un attribut du module pendant l'appel, puis le remet (finally).
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    J, C = _modules(racine)
    A = "alerte_pertes_plus_frequentes"
    vrai = J.probabilite_de_perte_par_le_signe

    def doublure(p):
        def f(gains_du_type, gains_de_la_strategie, n_retenu):
            r = dict(vrai(gains_du_type, gains_de_la_strategie, n_retenu))
            r["p_signe"] = p
            r["motif"] = None if p is not None else "MESURE MANQUANTE : doublure de l'épreuve J7"
            return r
        return f

    def sous(signe, appel):
        J.probabilite_de_perte_par_le_signe = signe
        try:
            return appel()
        finally:
            J.probabilite_de_perte_par_le_signe = vrai

    strategie = _ops([3700.0] * 18 + [-2800.0] * 12)
    o0 = dt.date(2020, 1, 1)
    op_ = lambda g, d: {"net": float(g), "date_signal": (o0 + dt.timedelta(days=d)).isoformat(),
                        "date_entree": (o0 + dt.timedelta(days=d)).isoformat(),
                        "date_sortie": (o0 + dt.timedelta(days=d + 10)).isoformat(), "valeur": "X"}
    reste = [op_(3700 if i < 42 else -2800, 20 * i) for i in range(70)]
    typ_n = [op_(-300 if j < 26 else 1500, 20 * (70 + j)) for j in range(30)]
    frontiere = _ops([-600.0 - 7 * i for i in range(30)], debut="2032-01-05")   # Student p ≈ 0,061 (mesuré)
    rare = _ops([900.0] * 39 + [-300.0])
    casse = [dict(o) for o in strategie]
    casse[0]["date_sortie"] = "illisible"
    petites = _ops(PERTES, debut="2032-01-05")
    cas = [  # (nom, opérations du type, opérations de la stratégie) — J4, J5, frontière
        ("J4 une perte", _ops([-5000.0], debut="2030-06-03"), None),
        ("J4 deux pertes dispersées", _ops([-100.0, -5000.0], debut="2030-06-03"), None),
        ("J4 aucune opération", [], None),
        ("J4 trente pertes", _ops(PERTES, debut="2030-06-03"), None),
        ("J4 deux stops (A-1241)", _ops([-2105.0, -2110.0], debut="2031-06-02", pas=30), strategie),
        ("J4 trente stops", _ops([-2800.0 - 3 * i for i in range(30)], debut="2032-01-05"), strategie),
        ("J5 (a) N18", petites, strategie),
        ("J5 (g) cinq stops identiques", _ops([-2800.0] * 5, debut="2032-01-05"), strategie),
        ("J5 (h) trop peu", _ops([-400.0], debut="2032-01-05"), rare),
        ("J5 (n) cas du superviseur", typ_n, reste),
        ("J5 (o) stratégie seule inconnue", petites, casse),
        ("frontière Student p ≈ 0,061", frontiere, strategie),
    ]
    faux, verifs = [], 0
    for nom, o_t, o_s in cas:
        tous = o_t + (o_s or [])
        st, _r = J.perte_a_coup_sur_d_un_type(o_t, CAS_SEUIL, {}, tous)
        for p in (0.0, 1.0, None):
            verifs += 1
            st_d, _rd = sous(doublure(p), lambda: J.perte_a_coup_sur_d_un_type(o_t, CAS_SEUIL, {}, tous))
            if st_d != st:
                faux.append("%s : signe remplacé par p = %r, statut %s → %s" % (nom, p, st, st_d))
    # les deux appelants, sur le cas de frontière et le cas N18
    for nom, o_t in (("frontière", frontiere), ("N18", petites)):
        ops, ou = _ou({"HAUSSE_CALME": strategie, "BAISSE_AGITEE": o_t})
        dates = {o["date_entree"]: t for t, l in (("HAUSSE_CALME", strategie), ("BAISSE_AGITEE", o_t)) for o in l}
        jm = lambda: J.controle_ou_la_version_joue(ops, ou, CAS_SEUIL)["etat"]
        ac = lambda: J.controle_des_types_de_marche(ops, dates, CAS_SEUIL)["etat"]
        for nom_c, appel in (("contrôle 3 du jour même", jm), ("contrôle après coup", ac)):
            e0 = appel()
            for p in (0.0, 1.0, None):
                verifs += 1
                e_d = sous(doublure(p), appel)
                if e_d != e0:
                    faux.append("%s, %s : signe remplacé par p = %r, état %s → %s" % (nom, nom_c, p, e0, e_d))
    # témoin de non-vacuité : la doublure est LUE (p = 0 allume ⚠️, p = 1 l'éteint) sur le cas de frontière
    l0, l1, lv = {}, {}, {}
    sous(doublure(0.0), lambda: J.perte_a_coup_sur_d_un_type(frontiere, CAS_SEUIL, l0, frontiere + strategie))
    sous(doublure(1.0), lambda: J.perte_a_coup_sur_d_un_type(frontiere, CAS_SEUIL, l1, frontiere + strategie))
    st_v, _rv = J.perte_a_coup_sur_d_un_type(frontiere, CAS_SEUIL, lv, frontiere + strategie)
    if l0.get(A) != "⚠️" or l1.get(A) != "" or st_v != "PASSE" \
            or not (0.05 < (lv.get("p_perdante") or 0) < 0.10):
        faux.append("témoin : doublure non lue ou frontière déplacée (p=0 → %r, p=1 → %r, statut %s, Student p=%s)"
                    % (l0.get(A), l1.get(A), st_v, lv.get("p_perdante")))
    return not faux, " ; ".join(faux) or ("statut indépendant du signe : %d vérifications (12 cas × 3 doublures, "
                                          "2 cas × 2 appelants × 3), 0 changé ; doublure lue (témoin) ; frontière "
                                          "Student p = %.3g" % (verifs, lv.get("p_perdante")))

CAS = [("J1", j1), ("J2", j2), ("J3", j3), ("J4", j4), ("J5", j5), ("J6", j6), ("J7", j7)]

# (nom, ce qu'il casse, programme, texte exact, remplacement, cas visés) — chaque ancre doit exister UNE fois
SABOTAGES = [
    ("SJ1", "le type lu au jour d'ENTRÉE au lieu du jour du SIGNAL", "MODULE_JUGEMENT.py",
     '        d = o.get("date_signal")\n        t = types_jm.get(d)',
     '        d = o.get("date_entree")\n        t = types_jm.get(d)', ("J2",)),
    ("SJ2", "tous les types jugés, réglage « quand jouer » ignoré", "MODULE_JUGEMENT.py",
     "    joue = [t for t in quatre if ens is None or t in ens]", "    joue = list(quatre)", ("J2",)),
    ("SJ3", "un type trop rare rend INCONNU au lieu de passer (A-1107)", "MODULE_JUGEMENT.py",
     '        ligne["note"] = "trop peu pour prouver une perte : %s" % proba["motif"]\n        return "PASSE", ""',
     '        ligne["note"] = "trop peu pour prouver une perte : %s" % proba["motif"]\n        return "INCONNU", "x"',
     ("J4",)),
    ("SJ4", "le drapeau « jour même » n'est plus exigé", "MODULE_JUGEMENT.py",
     '    if o_j.get("jour_meme") is not True or not isinstance(types_jm, dict):',
     '    if not isinstance(types_jm, dict):', ("J2",)),
    ("SJ5", "un jour absent du découpage est exclu en silence", "MODULE_JUGEMENT.py",
     '            hors.append("%s : jour absent du découpage du jour même" % nom)', "            exclues += 1",
     ("J1",)),
    ("SJ6", "la grille ne calcule plus le contrôle 3", "MODULE_JUGEMENT.py",
     '    elif g["ou_la_version_joue"] is None:\n        c["types_ou_elle_joue"]',
     '    elif True:\n        c["types_ou_elle_joue"]', ("J1",)),
    ("SJ7", "le contrôle 3 passe en AFFICHAGE", "MODULE_JUGEMENT.py",
     "ROLE_LU_A_LA_TABLE = ()", 'ROLE_LU_A_LA_TABLE = ()\nROLE_DONNE_PAR_LA_LOI["types_ou_elle_joue"] = "AFFICHAGE"',
     ("J1",)),
    ("SJ8", "le contrôle 3 retiré du contrat", "CONTRATS_DES_FICHIERS.py",
     '    "types_ou_elle_joue",          # R-505 v2', '    # "types_ou_elle_joue",          # R-505 v2', ("J1",)),
    ("SJ9", "la porte ignore le réglage de la fiche (toujours « toujours »)", "JUGER_UNE_FICHE.py",
     '        texte = (fiche.get("quand_jouer") or QJ.TOUJOURS) if isinstance(fiche, dict) else QJ.TOUJOURS',
     "        texte = QJ.TOUJOURS", ("J3",)),
    ("SJ10", "un jour sans type rend INCONNU au lieu d'être exclu et compté (A-1117 appliqué)", "MODULE_JUGEMENT.py",
     "            exclues += 1\n", '            hors.append("%s : sans type" % nom)\n', ("J2",)),
    ("SJ11", "trop rare : le type perd quand même (PERDANT)", "MODULE_JUGEMENT.py",
     '        ligne["note"] = "trop peu pour prouver une perte : %s" % proba["motif"]\n        return "PASSE", ""',
     '        ligne["note"] = "trop peu pour prouver une perte : %s" % proba["motif"]\n        return "PERDANT", "x"',
     ("J4",)),
    ("SJ12", "la variance du SEUL type remise (N18, A-1241 défait)", "MODULE_JUGEMENT.py",
     "        s = statistics.stdev(tous)\n        ddl = n_retenu_de_la_strategie - 1\n",
     "        s = statistics.stdev(gains)\n        ddl = n_retenu - 1\n", ("J4",)),
    # N20 du superviseur de la réunion 3 : chaque APPELANT revenu à la variance du seul type (il passe le type lui-même)
    ("SJ13", "le contrôle 3 du jour même passe le type au lieu de la stratégie (N20)", "MODULE_JUGEMENT.py",
     "perte_a_coup_sur_d_un_type(groupes[t], seuil_epoque, ligne, ops)",
     "perte_a_coup_sur_d_un_type(groupes[t], seuil_epoque, ligne, groupes[t])", ("J4",)),
    ("SJ14", "le contrôle après coup passe le type au lieu de la stratégie (N20)", "MODULE_JUGEMENT.py",
     "perte_a_coup_sur_d_un_type(ops_t, seuil_epoque, ligne, ops)",
     "perte_a_coup_sur_d_un_type(ops_t, seuil_epoque, ligne, ops_t)", ("J4",)),
    # A-1246 (04-12-2026) : le test du signe
    ("SJ15", "le test du signe retiré : l'alerte ⚠️ ne s'allume plus (A-1246, A-1255 défaits)", "MODULE_JUGEMENT.py",
     '    alerte = signe["p_signe"] is not None and signe["p_signe"] < seuil_epoque',
     "    alerte = False", ("J5",)),
    ("SJ16", "hypothèse nulle du signe à un demi au lieu de la fréquence de la stratégie", "MODULE_JUGEMENT.py",
     "    frequence = sum(1 for g in de_la_strategie if g < 0) / len(de_la_strategie)",
     "    frequence = 0.5", ("J5",)),
    ("SJ17", "un trade à 0 € compté comme une perte", "MODULE_JUGEMENT.py",
     "    pertes = sum(1 for g in du_type if g < 0)", "    pertes = sum(1 for g in du_type if g <= 0)", ("J5",)),
    ("SJ18", "le signe comparé à 0,05 recopié au lieu du seuil reçu (R-708)", "MODULE_JUGEMENT.py",
     '    alerte = signe["p_signe"] is not None and signe["p_signe"] < seuil_epoque',
     '    alerte = signe["p_signe"] is not None and signe["p_signe"] < 0.05', ("J5",)),
    # A-1252 (04-12-2026, 19h30) : SJ19 et SJ20 RETOURNÉS — ils sabotent désormais le signe qui passerait outre « trop
    # peu » (SJ19) ou un nombre retenu INCONNU (SJ20) ; les anciennes ancres n'existent plus (voir ⑨ ④ de l'en-tête)
    ("SJ19", "l'alerte ⚠️ gardée quand Student dit « trop peu » (R-505 v2 ⓔ, condition A-1252 défaite)",
     "MODULE_JUGEMENT.py",
     '        if ligne["alerte_pertes_plus_frequentes"] == "⚠️":\n            ligne["alerte_pertes_plus_frequentes"] = ""',
     '        if False:\n            ligne["alerte_pertes_plus_frequentes"] = ""', ("J5",)),
    ("SJ20", "le signe tranche sur un nombre retenu INCONNU, compté un par un (A-1113, A-1252 défait)",
     "MODULE_JUGEMENT.py",
     "    if n_retenu is None:\n        rendu[\"motif\"] = (\"MESURE MANQUANTE : nombre d'observations",
     "    if n_retenu is None:\n        n_retenu = len(du_type)\n    if False:\n"
     "        rendu[\"motif\"] = (\"MESURE MANQUANTE : nombre d'observations", ("J5",)),
    # A-1252 (Jean-Luc, 04-12-2026 à 19h30) et les conditions du superviseur de l'essai signe
    ("SJ21", "N25 défait : l'alerte ⚠️ s'allume pour un type qui gagne en moyenne", "MODULE_JUGEMENT.py",
     '    alerte = alerte and ligne["gain_moyen_eur"] < 0', "    alerte = alerte", ("J5",)),
    ("SJ22", "N25 relâché : un gain moyen NUL suffit à l'alerte (« <= 0 »)", "MODULE_JUGEMENT.py",
     '    alerte = alerte and ligne["gain_moyen_eur"] < 0',
     '    alerte = alerte and ligne["gain_moyen_eur"] <= 0', ("J5",)),
    ("SJ23", "N26 : frontière de l'alerte relâchée (« <= » au lieu de « < »)", "MODULE_JUGEMENT.py",
     '    alerte = signe["p_signe"] is not None and signe["p_signe"] < seuil_epoque',
     '    alerte = signe["p_signe"] is not None and signe["p_signe"] <= seuil_epoque', ("J5",)),
    ("SJ24", "l'échelle retirée : les trades recomptés un par un (A-1252 défait)", "MODULE_JUGEMENT.py",
     "    pertes_retenues = pertes * n_retenu / n", "    pertes_retenues, n_retenu = pertes, n", ("J5",)),
    ("SJ25", "la virgule arrondie : plancher des pertes et du total (A-1252 : jamais arrondis)", "MODULE_JUGEMENT.py",
     "    pertes_retenues = pertes * n_retenu / n",
     "    pertes_retenues, n_retenu = math.floor(pertes * n_retenu / n), math.floor(n_retenu)", ("J5",)),
    ("SJ26", "la bêta incomplète mal paramétrée : I_q(k, n − k + 2) au lieu de I_q(k, n − k + 1)", "MODULE_JUGEMENT.py",
     "max(0.0, n_retenu - pertes_retenues) + 1)", "max(0.0, n_retenu - pertes_retenues) + 2)", ("J5",)),
    ("SJ27", "k = 0 ne rend plus 1 (le raccourci « aucune perte » retiré)", "MODULE_JUGEMENT.py",
     "    if pertes == 0 or frequence >= 1:", "    if frequence >= 1:", ("J5",)),
    # A-1255 (Jean-Luc, 04-12-2026 à 20h14, « 1 » à « Seulement l'afficher ») : le signe NE BLOQUE PLUS ; la colonne
    # « pertes plus fréquentes qu'ailleurs » au contrat
    ("SJ28", "le signe REBLOQUE : une alerte ⚠️ rend le type PERDANT (A-1255 défait)", "MODULE_JUGEMENT.py",
     "    # SEUL STUDENT BLOQUE (A-1255) : la colonne du signe ne change jamais le statut\n",
     '    if ligne["alerte_pertes_plus_frequentes"] == "⚠️":\n        return "PERDANT", "x"\n', ("J5",)),
    ("SJ29", "X1 du superviseur SIGNE3, transposé : stratégie seule à nombre inconnu, la colonne garde la p du signe",
     "MODULE_JUGEMENT.py",
     '        ligne["p_pertes_plus_frequentes"], ligne["alerte_pertes_plus_frequentes"] = None, "INCONNU"\n',
     "        pass\n", ("J5",)),
    ("SJ30", "X2 du superviseur SIGNE3, transposé : stratégie seule à nombre inconnu, le signe bloque", "MODULE_JUGEMENT.py",
     '        return "INCONNU", proba["motif"]\n',
     '        return ("PERDANT" if signe["p_signe"] is not None and signe["p_signe"] < seuil_epoque else "INCONNU"), '
     'proba["motif"]\n', ("J5",)),
    ("SJ31", "le LECTEUR ne se confronte plus au contrat de la colonne", "AFFICHER_LE_VERDICT.py",
     "    if ecarts:\n        return INCONNU, None, None, \"colonne", "    if False:\n        return INCONNU, None, None, \"colonne",
     ("J6",)),
    ("SJ32", "le contrat admet n'importe quelle alerte", "CONTRATS_DES_FICHIERS.py",
     "    if a not in ALERTES_DES_PERTES_PLUS_FREQUENTES:", "    if False:", ("J6",)),
    ("SJ33", "l'ÉCRIVAIN ne se confronte plus au contrat de la colonne", "MODULE_JUGEMENT.py",
     "    if ecarts:\n        raise ValueError(\"colonne", "    if False:\n        raise ValueError(\"colonne", ("J6",)),
    ("SJ34", "la colonne retirée du contrat EPOQUE_DU_VERDICT (la grille la filtre)", "CONTRATS_DES_FICHIERS.py",
     '"gagnante", "note"] + list(COLONNES_DES_PERTES_PLUS_FREQUENTES)', '"gagnante", "note"]', ("J6",)),
    ("SJ35", "l'intitulé changé (pas les mots d'A-1255)", "CONTRATS_DES_FICHIERS.py",
     "INTITULE_DES_PERTES_PLUS_FREQUENTES = \"pertes plus fréquentes qu'ailleurs\"",
     "INTITULE_DES_PERTES_PLUS_FREQUENTES = \"test du signe\"", ("J6",)),
    ("SJ36", "le vérificateur des verdicts ne confronte plus la colonne", "CONTRATS_DES_FICHIERS.py",
     '                ecarts += ecarts_des_pertes_plus_frequentes(f"{ici}.detail.{champ_l}[{i}]", epoque)',
     "                pass", ("J6",)),
    # R1 et R2 du superviseur SIGNE4 (04-12-2026, verdict DE FOND) : ses sabotages Y1, Y2, Y3, qui ne mordaient pas
    ("SJ37", "Y1 : reblocage PARTIEL — alerte ⚠️ ET Student p < 0,10 → PERDANT (A-1255 défait en partie)",
     "MODULE_JUGEMENT.py",
     '    # SEUL STUDENT BLOQUE (A-1255) : la colonne du signe ne change jamais le statut\n    if proba["p_perdante"] < seuil_epoque:\n',
     '    # SEUL STUDENT BLOQUE (A-1255) : la colonne du signe ne change jamais le statut\n    if proba["p_perdante"] < seuil_epoque'
     ' or (ligne["alerte_pertes_plus_frequentes"] == "⚠️" and proba["p_perdante"] < 0.10):\n', ("J5", "J7")),
    ("SJ38", "Y2 : reblocage PARTIEL — alerte ⚠️ ET signe p < 1e-6 → PERDANT (A-1255 défait en partie)",
     "MODULE_JUGEMENT.py",
     '    # SEUL STUDENT BLOQUE (A-1255) : la colonne du signe ne change jamais le statut\n    if proba["p_perdante"] < seuil_epoque:\n',
     '    # SEUL STUDENT BLOQUE (A-1255) : la colonne du signe ne change jamais le statut\n    if proba["p_perdante"] < seuil_epoque'
     ' or (ligne["alerte_pertes_plus_frequentes"] == "⚠️" and signe["p_signe"] < 1e-6):\n', ("J5", "J7")),
    ("SJ39", "Y3 : AF-9 ne confronte plus au contrat les lignes du JOUR MÊME", "AFFICHER_LE_VERDICT.py",
     '("jour même", jour_meme or [])', '("jour même", [])', ("J6",)),
]


def jouer_un_cas(racine, nom):
    """Joue un cas dans CE processus. ① RÔLE — le protocole « --un-cas ». ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — la racine, le nom. ④ CONDITIONS D'ENTRÉE — un nom de CAS. ⑤ SORTIE — DEUX valeurs : vrai/faux, détail.
    [rend: 2] ⑥ TRAITEMENT — une exception est un rouge (R-734). ⑦ UNITÉ — —. ⑧ POURQUOI — le prouveur. ⑨ CE QUI
    CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    try:
        return dict(CAS)[nom](os.path.abspath(racine))
    except Exception as e:  # noqa: BLE001
        return False, "EXCEPTION %s: %s" % (type(e).__name__, e)


def _copie_sabotee(source, cible, avant, apres, travail):
    """Une racine dont programmes/ est copié et UN programme faussé ; le reste LIÉ. ① RÔLE — terrain d'un sabotage.
    ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la source, le programme, l'ancre, le remplacement, le dossier.
    ④ CONDITIONS D'ENTRÉE — l'ancre existe une fois. ⑤ SORTIE — UNE valeur : le dossier. [rend: 1]
    ⑥ TRAITEMENT — copytree de programmes/, liens pour le reste (sauf .git). ⑦ UNITÉ — —. ⑧ POURQUOI — ne jamais
    écrire dans la source. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous `travail`. ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    d = tempfile.mkdtemp(prefix="sab_", dir=travail)
    for x in os.listdir(source):
        if x == ".git":
            continue
        if x == "programmes":
            shutil.copytree(os.path.join(source, x), os.path.join(d, x),
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        else:
            os.symlink(os.path.join(source, x), os.path.join(d, x))
    f = os.path.join(d, "programmes", cible)
    texte = open(f, encoding="utf-8").read()
    os.remove(f)
    open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
    return d


def main(argv):
    """Verdict. ① RÔLE — cas, puis sabotages. ② CONTEXTE D'APPEL — le bas du fichier. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — ① « --un-cas CAS RACINE » :
    ce cas seul, 0/1 (2 : cas inconnu) · ② sinon tous les cas · ③ s'ils sont verts et sans « --sans-sabotages » :
    chaque sabotage rejoue ses cas visés dans un processus neuf (« --un-cas ») ; un rouge au moins exigé.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — un sabotage ne rejoue que ses cas visés.
    ⑩ EFFET — dossiers temporaires. ⑪ TERMINAISON — rend la main ; processus bornés à 300 s. [sort: non]"""
    if argv[1:2] == ["--un-cas"]:
        # PROTOCOLE_D_UN_CAS (CONTRATS_DES_FICHIERS.OPTION_D_UN_CAS ; lot M1FUS12, A-1160)
        if len(argv) != 4 or argv[2] not in dict(CAS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        ok, detail = jouer_un_cas(argv[3], argv[2])
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", argv[2], str(detail)[:400]))
        return 0 if ok else 1
    opts = [a for a in argv[1:] if a.startswith("--")]
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--sans-sabotages"}:
        print(__doc__.split("LE SENS")[0])
        return 2
    source = os.path.abspath(pos[0])
    for nom, _q, cible, avant, _a, _v in SABOTAGES:
        n = open(os.path.join(source, "programmes", cible), encoding="utf-8").read().count(avant)
        if n != 1:
            print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois dans %s" % (nom, n, cible))
            return 2
    rouge = False
    for nom, _f in CAS:
        ok, detail = jouer_un_cas(source, nom)
        rouge |= not ok
        print("%s %s : %s" % ("✅" if ok else "❌", nom, detail[:300]))
    if rouge or "--sans-sabotages" in opts:
        return 1 if rouge else 0
    travail = tempfile.mkdtemp(prefix="lot_j_")
    try:
        for nom, quoi, cible, avant, apres, vises in SABOTAGES:
            d = _copie_sabotee(source, cible, avant, apres, travail)
            tombes = []
            for c in vises:
                p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", c, d],
                                   capture_output=True, text=True, timeout=300, cwd=d)
                if p.returncode == 1:
                    tombes.append("%s (%s)" % (c, p.stdout.strip()[:200]))
            rouge |= not tombes
            print("%s %s %s (%s) → %s" % ("✅" if tombes else "❌", nom, quoi, cible,
                                          "tombe : " + " · ".join(tombes) if tombes else "AUCUN CAS NE TOMBE"))
            shutil.rmtree(d, ignore_errors=True)
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
