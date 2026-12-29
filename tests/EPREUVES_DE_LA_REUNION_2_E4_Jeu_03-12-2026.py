#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_REUNION_2_E4 — Jeu 03-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. La réunion 2 du plan R505 branche deux conditions de l'ÉTAPE 4 (le tri des versions sur les 70 %) de la
loi R-505 v2 :
  E4-1 — « gain positif, frais ET GLISSEMENT payés » (A-1080 ; A-1068 (c), décision de Jean-Luc du 27-11-2026 à 13h33 :
         « le coût mesuré est AJOUTÉ au calcul des gains de chaque stratégie ») : le tri lit `gain_net_euros_70`, que
         `JOUER_LES_VERSIONS.partie_de_reglage` chiffre glissement compris depuis le lot V, avec le critère décidé par
         Jean-Luc le 12-11-2026 à 09h10 (A-708 : « Gain net > 0 sur les 70 % »).
  E4-3 — « pas de perte à coup sûr dans un type de marché OÙ LA VERSION JOUE » (A-1079, n°58 ; A-1220, Jean-Luc,
         03-12-2026 à 14h23 : « on la juge seulement là où elle achète » ; A-1105 : le jour même) : JOUER écrit
         `types_perdants_70` par `types_perdants_70`, qui appelle le contrôle 3 de l'étape 5
         (`MODULE_JUGEMENT.controle_ou_la_version_joue`, donc `perte_a_coup_sur_d_un_type` du lot J — R-708 : deux
         implémentations d'une même chose divergent toujours) sur les opérations des 70 % que la coupe garde ; le tri
         écarte la version si la case vaut plus de zéro, ou si elle est vide (contrôle INCONNU).

USAGE :
    python3 -B tests/EPREUVES_DE_LA_REUNION_2_E4_Jeu_03-12-2026.py <racine> [--saboter]
    python3 -B tests/EPREUVES_DE_LA_REUNION_2_E4_Jeu_03-12-2026.py --un-cas <CAS> <racine>      (protocole du prouveur)

① RÔLE — Prouver E4-1 et E4-3 par des cas qui rougissent quand on retire ce qu'ils éprouvent.
② CONTEXTE D'APPEL — À la main ; le prouveur des lignes (« --un-cas ») ; le circuit des épreuves longues si on l'y met.
③ ENTRÉE — La racine d'un dépôt (programmes/, gouvernance/REGISTRE_REGLES.md, donnees/…).
④ CONDITIONS D'ENTRÉE — La racine porte les quatre fichiers lus (voir COPIES) ; sinon code 2.
⑤ SORTIE — Code : 0 tout vert (avec --saboter : chaque sabotage a fait rougir son cas) ; 1 un rouge ou un sabotage muet ;
  2 usage faux, ancre de sabotage introuvable, ou un contrôle qui n'a pas pu tourner (R-734).
⑥ TRAITEMENT — Les cas E41, E43G, E43C, E43T, E43S ; --saboter : chaque sabotage réécrit UN texte d'un programme dans une
  COPIE EN VRAIS FICHIERS (jamais en liens) des seuls fichiers lus, puis rejoue son cas par « --un-cas » dans un
  processus neuf.
⑦ UNITÉ — Euros pour 100 000 € engagés par opération ; séances ; une probabilité pour le seuil.
⑧ POURQUOI — R-731 (épreuves à la main avec sabotages), R-732 (un cas au moins sur une VRAIE ligne : le critère réel du
  tri et le seuil réel de la loi), R-734.
⑨ CE QUI CLOCHE — ① L'APPEL de `types_perdants_70` dans `JOUER_LES_VERSIONS.main` n'est éprouvé par aucun cas d'ici :
  il ne se voit qu'en jouant le vrai JOUER (épreuves longues : LotM M7, Tri, VenteReglable…). ② Les opérations sont
  fabriquées (calendrier de jours ouvrés 2024) : seules les deux lectures citées en ⑧ sont réelles.
⑩ EFFET — Écrit et efface un dossier temporaire (--saboter) ; rien sous la racine.
⑪ TERMINAISON — Rend la main ; chaque sabotage est un sous-processus borné à 120 s.
"""
import datetime
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile


def _passe_e4_2(T, ligne, conditions):
    """Appelle `TRIER_LES_VARIANTES.passe_le_critere` avec les deux barres d'E4-2 (lot essai-e42, 05-12-2026), les cases
    d'E4-2 rendues NEUTRES (p70 = 0, p_hasard_70 = 0 à météo égale, A-1668, sous N = 1 et la largeur 0,5) : cette épreuve
    éprouve d'autres conditions ; E4-2 a ses épreuves (tests/EPREUVES_DU_FILTRE_LARGE_E4_2_Sam_05-12-2026.py).
    ①appeler ②cette épreuve ③module, ligne, conditions ④— ⑤les trois valeurs de passe_le_critere ⑥copie de la ligne
    ⑦— ⑧la signature a gagné `barres` ⑨— ⑩— ⑪rend. [rend: 3] [sort: non]"""
    return T.passe_le_critere(dict(ligne, p70="0", p_hasard_70="0", tirages_hasard_70="aucun, à météo égale"), conditions,
                              {"N": 1, "largeur": 0.5})


ICI = os.path.abspath(__file__)
# Les seuls fichiers que les cas lisent : copiés en VRAIS fichiers dans la racine d'un sabotage.
COPIES = ("gouvernance/REGISTRE_REGLES.md", "donnees/combinatoires/SEUIL_DU_TRI_PROVISOIRE.csv",
          "donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv")


def _modules(racine):
    """Charge J (MODULE_JUGEMENT), JV (JOUER_LES_VERSIONS), T (TRIER_LES_VARIANTES), C (CONTRATS) de CETTE racine.
    ⑤ SORTIE — UNE valeur : (J, JV, T, C). [rend: 1] ⑩ EFFET — modifie sys.path. [sort: non]"""
    p = os.path.join(racine, "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    import MODULE_JUGEMENT as J
    import CONTRATS_DES_FICHIERS as C

    def charger(nom):
        sp = importlib.util.spec_from_file_location(nom + "_r2e4", os.path.join(p, nom + ".py"))
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        return m
    return J, charger("JOUER_LES_VERSIONS"), charger("TRIER_LES_VARIANTES"), C


def _calendrier(n=200):
    """Jours ouvrés depuis le 2024-01-02. ⑤ SORTIE — UNE valeur : liste AAAA-MM-JJ. [rend: 1] [sort: non]"""
    d, out = datetime.date(2024, 1, 2), []
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += datetime.timedelta(days=1)
    return out


def _op(cal, i, net, net_g):
    """Une opération fictive : signal au rang i, achat i+1, vente i+3. [rend: 1] [sort: non]"""
    return {"valeur": "FICT", "date_signal": cal[i], "date_entree": cal[i + 1], "date_sortie": cal[i + 3],
            "net": float(net), "net_glissement_paye": float(net_g), "motif": "TP" if net > 0 else "SL", "px": 1.0}


def _ligne_du_tri(**cases):
    """Une ligne de résultats pour `passe_le_critere` (horizon chiffré, partie de réglage remplie). [rend: 1]"""
    base = {"horizon": "5", "operations_70": "10", "reussite_pourcents_exacte_70": "60.0", "gain_net_euros_70": "100.00",
            "types_perdants_70": "0"}
    base.update(cases)
    return base


def e41(racine):
    """E4-1 : le tri juge le gain glissement compris, avec le VRAI critère du tri (R-732). [rend: 2]"""
    J, JV, T, _C = _modules(racine)
    cal = _calendrier()
    front = cal[140]
    # 20 opérations des 70 % : +50 € frais et taxe payés, mais −10 € glissement compris → la version ne passe pas
    perd = [_op(cal, 5 * k, 50 + k, -10 - k) for k in range(20)]
    gagne = [_op(cal, 5 * k, 50 + k, 10 + k) for k in range(20)]
    conditions, _statut, _source = T.lire_le_critere(racine)
    _e, r_perd = JV.partie_de_reglage(J, perd, set(cal), 5, front)
    _e, r_gagne = JV.partie_de_reglage(J, gagne, set(cal), 5, front)
    p_perd = _passe_e4_2(T, _ligne_du_tri(gain_net_euros_70="%.2f" % r_perd["net"]), conditions)[0]
    p_gagne = _passe_e4_2(T, _ligne_du_tri(gain_net_euros_70="%.2f" % r_gagne["net"]), conditions)[0]
    ok = r_perd["net"] < 0 < r_gagne["net"] and not p_perd and p_gagne
    return ok, "critère réel %s · gain jugé %.2f → passe %s ; %.2f → passe %s" % (
        conditions, r_perd["net"], p_perd, r_gagne["net"], p_gagne)


def _types(cal, type_):
    """Le découpage du jour même : tous les jours d'un type. [rend: 1] [sort: non]"""
    return {"jour_meme": {d: type_ for d in cal}, "apres_coup": {d: type_ for d in cal}}


def e43g(racine):
    """E4-3, glissement : un type perdant SEULEMENT glissement compris est compté perdant. [rend: 2]"""
    J, JV, _T, C = _modules(racine)
    cal = _calendrier()
    front = cal[140]
    ops = [_op(cal, 5 * k, 50 + k, -500 - 7 * k) for k in range(12)]
    r = JV.types_perdants_70(J, ops, set(cal), 5, front, _types(cal, "BAISSE_AGITEE"), "toujours", 0.05, C)
    v = r.get(C.COLONNE_DES_TYPES_PERDANTS_70)
    return v == 1, "types perdants (glissement compris) : %r (attendu 1)" % v


def e43c(racine):
    """E4-3, coupe : seules les opérations des 70 % comptent ; des pertes dans les 30 % ne font rien. [rend: 2]"""
    J, JV, _T, C = _modules(racine)
    cal = _calendrier()
    front = cal[140]
    ops = [_op(cal, 5 * k, 100 + k, 100 + k) for k in range(4)]                        # 70 % : gagnantes
    ops += [_op(cal, 150 + 3 * k, -1000 - k, -1000 - k) for k in range(12)]          # 30 % : perdantes
    r = JV.types_perdants_70(J, ops, set(cal), 5, front, _types(cal, "BAISSE_AGITEE"), "toujours", 0.05, C)
    v = r.get(C.COLONNE_DES_TYPES_PERDANTS_70)
    return v == 0, "types perdants sur les 70 %% : %r (attendu 0 ; les 12 pertes sont dans les 30 %%)" % v


def e43t(racine):
    """E4-3, tri : plus de zéro → ne passe pas ; vide → non mesurable ; zéro → passe (critère réel). [rend: 2]"""
    _J, _JV, T, _C = _modules(racine)
    conditions, _s, _src = T.lire_le_critere(racine)
    zero = _passe_e4_2(T, _ligne_du_tri(types_perdants_70="0"), conditions)
    un = _passe_e4_2(T, _ligne_du_tri(types_perdants_70="1"), conditions)
    vide = _passe_e4_2(T, _ligne_du_tri(types_perdants_70=""), conditions)
    ok = zero[0] and not un[0] and not un[1] and not vide[0] and vide[1]
    return ok, "zéro %r · un %r · vide %r" % (zero, un, vide)


def e43s(racine):
    """E4-3, seuil : le VRAI seuil de la loi, lu comme la porte le lit (R-732). [rend: 2]"""
    J, JV, _T, _C = _modules(racine)
    s = JV.seuil_du_type_perdant(racine, J)
    return s == 0.05, "seuil lu %r (REGISTRE, epoque_perdante, attendu 0,05)" % s


CAS = (("E41", e41), ("E43G", e43g), ("E43C", e43c), ("E43T", e43t), ("E43S", e43s))

# LES SABOTAGES : (nom, programme, texte présent UNE fois, remplacement, cas qui doit rougir)
SABOTAGES = (
    ("SR1_tri_ignore_le_type_perdant", "TRIER_LES_VARIANTES.py", "    elif perdants > 0:\n        passe = False\n",
     "    elif False:\n        passe = False\n", "E43T"),
    # SR2 réancré le 09-12-2026 (A-1349, cause 04 des rouges du certificat du 09-12 à 09h55 : « trouvée 0 fois ») : la
    # réunion 3 (N19) a étendu la condition à « un compte est un entier ≥ 0 » ; même geste saboté : la case vide passe.
    ("SR2_tri_admet_la_case_vide", "TRIER_LES_VARIANTES.py",
     "    if perdants is None or not texte_p.isdigit():\n        passe, non_mesurable = False, True\n",
     "    if perdants is None or not texte_p.isdigit():\n        pass\n",
     "E43T"),
    # SR3 réancré le 09-12-2026 (A-1349, cause 04) : trois autres contrôles (`condition_e4_2_70`, `origine_du_gain_70`,
    # `effet_des_70`) ouvrent par la même ligne ; l'ancre vise celle de `types_perdants_70`, suivie de son contrôle.
    ("SR3_type_hors_glissement", "JOUER_LES_VERSIONS.py",
     "    jugees = mod_jug.operations_au_gain_juge(ops)\n"
     "    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,\n"
     "                              rendre_les_operations=True)\n"
     "    r = mod_jug.controle_ou_la_version_joue(",
     "    jugees = ops\n"
     "    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,\n"
     "                              rendre_les_operations=True)\n"
     "    r = mod_jug.controle_ou_la_version_joue(", "E43G"),
    ("SR4_aucun_controle_appele", "JOUER_LES_VERSIONS.py",
     '    return {contrat.COLONNE_DES_TYPES_PERDANTS_70: "" if r["etat"] == "INCONNU" else int(r["valeur"])}\n',
     "    return {contrat.COLONNE_DES_TYPES_PERDANTS_70: 0}\n", "E43G"),
    ("SR5_coupe_rend_toutes_les_operations", "MODULE_JUGEMENT.py", '        rendu["operations_70"] = list(avant)\n',
     '        rendu["operations_70"] = list(connues)\n', "E43C"),
    ("SR6_tri_hors_glissement", "JOUER_LES_VERSIONS.py",
     # réunion 3 : l'ancre est devenue double (essai-r3b, `retirees_par_la_purge_70`, refait la même coupure) ; elle
     # vise maintenant la SEULE coupure de `partie_de_reglage`, par la fin de son commentaire
     "    # Les colonnes de la période entière (comparées au témoin) restent frais et taxe seuls.\n"
     "    c = mod_jug.coupure_70_30(mod_jug.operations_au_gain_juge(ops), seances_de_la_fiche, horizon=horizon,",
     "    # Les colonnes de la période entière (comparées au témoin) restent frais et taxe seuls.\n"
     "    c = mod_jug.coupure_70_30(ops, seances_de_la_fiche, horizon=horizon,", "E41"),
    ("SR7_seuil_en_dur", "JOUER_LES_VERSIONS.py",
     '    seuil, raison = mod_jug.seuil_de_la_loi(mod_jug.table_de_la_loi_et_des_seuils_en_attente(base), "epoque_perdante")\n',
     "    seuil, raison = 0.1, \"\"\n", "E43S"),
)


def un_cas(nom, racine):
    """Joue un cas, rend (vert, détail) ; une exception est un rouge. [rend: 2]"""
    try:
        return dict(CAS)[nom](racine)
    except Exception as e:  # noqa: BLE001
        return False, "EXCEPTION %s: %s" % (type(e).__name__, e)


def main(argv):
    """Verdict. ⑤ SORTIE — 0, 1 ou 2. [rend: 1] [sort: non]"""
    if argv[1:2] == ["--un-cas"]:
        if len(argv) != 4 or argv[2] not in dict(CAS):
            print("usage : --un-cas <CAS> <racine>")
            return 2
        ok, d = un_cas(argv[2], os.path.abspath(argv[3]))
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", argv[2], d))
        return 0 if ok else 1
    pos = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--saboter"} or not os.path.isdir(os.path.join(pos[0], "programmes")):
        print(__doc__.split("① RÔLE")[0])
        return 2
    racine = os.path.abspath(pos[0])
    manquants = [c for c in COPIES if not os.path.isfile(os.path.join(racine, c))]
    if manquants:
        print("IMPOSSIBLE — fichiers absents de la racine : %s" % manquants)
        return 2
    rouge = False
    for nom, _f in CAS:
        ok, d = un_cas(nom, racine)
        rouge |= not ok
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", nom, d[:400]))
    if rouge or "--saboter" not in opts:
        return 1 if rouge else 0
    travail = tempfile.mkdtemp(prefix="reunion2_e4_sab_")
    try:
        for nom, prog, avant, apres, vise in SABOTAGES:
            sab = os.path.join(travail, nom)
            shutil.copytree(os.path.join(racine, "programmes"), os.path.join(sab, "programmes"),
                            ignore=shutil.ignore_patterns("__pycache__"))
            for c in COPIES:
                os.makedirs(os.path.dirname(os.path.join(sab, c)), exist_ok=True)
                shutil.copyfile(os.path.join(racine, c), os.path.join(sab, c))
            f = os.path.join(sab, "programmes", prog)
            texte = open(f, encoding="utf-8").read()
            if texte.count(avant) != 1:
                print("IMPOSSIBLE — ancre du sabotage %s trouvée %d fois" % (nom, texte.count(avant)))
                return 2
            open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
            p = subprocess.run([sys.executable, "-B", ICI, "--un-cas", vise, sab], capture_output=True, text=True,
                               timeout=120)
            mord = p.returncode == 1
            rouge |= not mord
            print("%s %s → %s : %s" % ("MORD " if mord else "MUET ", nom, vise, (p.stdout + p.stderr).strip()[-220:]))
            shutil.rmtree(sab, ignore_errors=True)
    finally:
        shutil.rmtree(travail, ignore_errors=True)
    print("VERDICT : %s" % ("conforme" if not rouge else "NON CONFORME"))
    return 1 if rouge else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
