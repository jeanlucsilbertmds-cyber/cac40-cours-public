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
  sûr » (Student à 1 degré de liberté). Signalé au superviseur.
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


CAS = [("J1", j1), ("J2", j2), ("J3", j3), ("J4", j4)]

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
