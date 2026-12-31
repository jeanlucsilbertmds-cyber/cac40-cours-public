#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_PORTE_SANS_STOP — la porte R-505 lit « sans stop » et ne dépense plus le regard en silence.
Écrit le Jeu 10-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais. N'écrit que dans des dossiers
temporaires ; ne joue aucune stratégie ; aucun cours n'est lu (le jeu et ses lecteurs sont REMPLACÉS dans le processus).

USAGE
    python3 -B tests/EPREUVES_DE_LA_PORTE_SANS_STOP_Jeu_10-12-2026.py <racine> [--saboter]
    python3 -B tests/EPREUVES_DE_LA_PORTE_SANS_STOP_Jeu_10-12-2026.py --un-cas <CAS> <racine>
Complété le Jeu 10-12-2026 vers 13h (cause 7 du même test d'arrivée) : P2 et P4 réécrits, P8 à P12 ajoutés.

LE SENS EN TÊTE. Le test d'arrivée du 10-12-2026 (A-1372, décision de Jean-Luc du 10-12-2026 à 09h32) a trouvé sa
cause 6 : la porte R-505 (`programmes/JUGER_UNE_FICHE.py`) lisait le stop d'une version par la lecture STRICTE
(`JUGE_DES_STRATEGIES.seuil_de_la_fiche`), qui refuse le mot « sans stop » — alors que PREPARER impose une version
sœur « sans stop » à chaque fiche (A-1225) et que `porte_0` et `jouer` l'acceptent (`seuil_de_la_fiche_ou_aucun`,
A-541, décision de Jean-Luc du 19-10-2026 à 20h22). La sortie mesurée : « ValueError: sl illisible : lu 'sans stop' »,
levée APRÈS l'inscription du regard unique : sur le vrai dépôt, le regard aurait été dépensé sans verdict.
La réparation : ① une seule lecture des réglages du jeu (`_reglages_du_jeu`, R-708 : deux lectures d'une même chose
divergent toujours), faite AVANT le regard, puis refaite à l'identique par le jeu ; ② sans stop, pas de point mort
(A-541 ④, comme `juger`) ; ③ une erreur après le regard l'inscrit ET le dit en clair (`_echec_apres_le_regard`).
CAUSE 7, mesurée sur la relance du même test : la porte jouait les années d'examen sur le fichier MAÎTRE (2024-01-02 →
2026-12-09), alors que la chaîne avait fixé les 20 ans à l'étape preparer (A-1076) ; IND-001-RETEST, examen 2018-10-15
→ 2023-12-29 : 0 séance d'examen lue, « aucune opération », « NON TRANCHÉE », sans message. Le superviseur R-759 du
10-12-2026 (« DE FOND, MAIS INCOMPLET — PAS DE FUSION AVANT LA CAUSE 7 ») : ④ les cours de la porte sont ceux de SA
chaîne, gardés par leur témoin (`_cours_de_la_porte`) ; hors chaîne, NON JUGEABLE (depuis A-1375, décision de
Jean-Luc du 10-12-2026 à 13h01 : le REFUS « un seul chemin », REFUS_HORS_CHAINE, qui remplace la question) ; ⑤ tout ce
que lit le jeu se prépare avant le regard (`_preparer_le_jeu` : réglages, cours, couverture des années d'examen,
positions, signal, identité des valeurs) ; ⑥ après le regard, un jeu None ou zéro opération sur des années couvertes
lève `RegardSansVerdict`, qui passe par `_echec_apres_le_regard`.

LES CAS
  P1 la lecture : la VRAIE ligne IND-001-RETEST du registre (R-732) → 0,04 / 0,025 / 20 ; la même avec `sl`
     « sans stop » (la forme d'ARRIVEE-FACTICE-FIXE-E01-0003) → STOP_AUCUN ; `tp` « sans stop » → refus nommé.
  P2 la préparation puis le jeu de la version « sans stop » rendent sl = STOP_AUCUN, sans lever (le jeu ne relit pas).
  P3 après le regard, une version « sans stop » ne calcule pas de point mort (raison `point_mort`), sans lever.
  P4 l'ORDRE : une fiche aux réglages illisibles est refusée AVANT le regard (aucun préenregistrement, raison
     `preparation_du_jeu`, garde-fou de la grille non atteint) ; la version « sans stop » atteint le préenregistrement.
  P5 une erreur après le regard (porte d'une fiche) : l'échec est inscrit sous le nom du regard, la ligne « REGARD
     UNIQUE DÉPENSÉ SANS VERDICT » part sur la sortie d'erreur et sur l'exception, la cause première est relevée.
  P6 la même, quand l'inscription de l'échec lève aussi : la cause première reste, la note dit « ÉCHEC NON INSCRIT ».
  P7 la même que P5, par la porte d'un ENVOI (`juger_un_envoi`).
  P8 les cours de la porte (`_cours_de_la_porte`, `_preparer_le_jeu`) : chaîne « 20 ans » → le témoin des 20 ans ;
     chaîne « maître » et examen 2018-2023 → refus de couverture (A-1076) ; fiche non marquée → le refus hors chaîne
     (REFUS_HORS_CHAINE, A-1375) ; fichier des cours changé depuis son témoin → refus. Lecteur des cours REMPLACÉ (dates seulement).
  P9 la même chose sur les VRAIES données (R-732) : la vraie ligne IND-001-RETEST, marquée, examen 2018-10-15 →
     2023-12-29 ; le vrai lecteur sur le vrai témoin des 20 ans → 1 336 séances d'examen (contrôle des frais remplacé)
     puis, avec le VRAI contrôle des frais (A-1504 ⑦), le même jeu : depuis le relevé BOFiP du 17-12-2026 (A-550), plus
     aucun blocage avant le regard ; les lignes EDEN et TEP 2024 retirées EN MÉMOIRE, le refus mesuré avant ce relevé
     revient, « EDEN en 2024 ; TEP en 2024 » (achats du 2024-01-02 sur le signal du 2023-12-29) ; sur le vrai maître → refus.
  P10 l'ORDRE, cause 7 : la porte d'une version dont la chaîne a fixé le maître, examen 2018-2023, est refusée AVANT le
     préenregistrement (raison `preparation_du_jeu`) ; la même chaîne fixée « 20 ans » atteint le préenregistrement.
  P11 le filet : un jeu qui rend None après le regard → `RegardSansVerdict`, échec inscrit sous le regard, ligne en clair.
  P12 (A-1377 ②, décision de Jean-Luc du 10-12-2026 à 17h33) : zéro opération sur des séances d'examen couvertes
     n'est PLUS un échec — aucune levée, aucun échec inscrit ; le vrai `_rendre` pose « NON TRANCHÉE », motif
     MOTIF_AUCUNE_OPERATION (avant : `RegardSansVerdict`, et l'envoi entier perdait son verdict).
  P16 (A-1377 ②) dans un ENVOI de deux versions : la version sans opération reçoit ce verdict, l'autre GARDE le sien,
     un seul résultat inscrit, aucun échec. Un jeu qui rend None reste un échec inscrit (P11).
  P14 (superviseur R-759 du 10-12-2026, point 2 (b)) : une exception à l'inscription du VERDICT, après le regard,
     passe par le filet (échec inscrit, ligne en clair) — porte d'une fiche et porte d'un envoi.
  P15 (point 2 (c)) : une exception de la porte d'un envoi AVANT tout préenregistrement porte la note
     NOTE_AUCUN_REGARD_INSCRIT ; un préenregistrement qui tombe porte NOTE_REGARD_INCERTAIN.
  P13 A-1376 (décision de Jean-Luc du 10-12-2026 à 13h42, « je suis ta reco ») : une version dont l'univers est une
     LISTE DE NOMS (« AC,AI ») est refusée PAR RÈGLE avant le préenregistrement (REFUS_UNIVERS_LISTE_DE_NOMS) ; la
     garde M de la composition du jour (remplacée ici par un refus) refuse AVANT le préenregistrement (cause 8 du test
     d'arrivée : elle tombait après) ; la même fiche en composition du jour, sans refus, atteint le préenregistrement.
  P18 (décision de Jean-Luc du 18-12-2026 à 16h30, « 1 » : A-1100 appliquée à la porte) : la porte recule la fin des
     achats de « délai + 1 » séances avant la fin des années d'examen (`fin_des_achats_reculee`, qui APPELLE
     `JOUER_LES_VERSIONS.fin_utilisable`, `recul_en_seances`, `recul_maximum`) : le dernier achat possible et sa vente
     à l'horizon restent dans l'examen (0 séance hors examen) ; l'opération n°1979 du test d'arrivée (2023-12-29 →
     2024-01-04) compte TOUJOURS 1 séance hors examen (la garde n'est pas affaiblie). Sabotage S21 : sans le recul, le
     dernier achat tombe hors examen et P18 rougit. P9 vérifie en plus, sur les VRAIES données, la période reculée.
  P19 (même décision, 18-12-2026 : « délai + 1 », même règle qu'A-1100, où la moulinette prend le délai le plus long
     de TOUTES ses versions) : dans un ENVOI de deux versions, délai 20 et « aucune », la VRAIE préparation de la porte
     recule la fin des achats de 21 séances pour les deux ; la version « aucune » envoyée seule, d'une. Sabotage S22 :
     le délai propre de chaque version remis → la version « aucune » ne recule que d'une séance, P19 rougit.
  P20 (décision de Jean-Luc du 18-12-2026 à 19h07 : « La stratégie détient encore une action quand la période de test
     se termine. 1. Vendre au dernier cours de la période, frais compris, et l'écrire dans le verdict. ») : la VRAIE
     préparation coupe les cours à la fin des années d'examen ; la VRAIE entrée du juge y vend une version « aucune »
     encore détenue à la clôture de la dernière séance, frais du barème payés ; le verdict dit « 1 position(s)
     encore ouverte(s) … frais compris » et le recul de la fin des achats. Sabotage S23 : la coupure retirée → la
     position est vendue des années plus tard, P20 rougit.
  P21 (D1 et D2 du superviseur R-759 du 18-12-2026 : P20 appelait le compte et la phrase à la main, et le compte
     remplacé par None dans `_jouer_les_annees_d_examen` la laissait verte) : le même cas passe par le VRAI
     `_jouer_les_annees_d_examen` (seul `jouer` remplacé) puis le VRAI `_rendre` ; le verdict porte « POSITIONS
     SOLDÉES À LA FIN DE L'EXAMEN : 1 position(s) … » ; une préparation sans années d'examen lève ValueError au lieu de
     taire la phrase. Sabotages S24 (`soldees = None`), S27 (`soldees = []`), S25 (phrases retirées de `_rendre`),
     S26 (garde `return None` remise) → P21 rougit.
  P17 A-1504 ⑦ (superviseur R-759 du 17-12-2026 sur TM-1, « RUSTINE, À REPRENDRE ») : un achat possible dont les
     frais ne se chiffrent pas (`frais_du_jeu_avant_le_regard` qui refuse) est refusé AVANT le préenregistrement :
     raison `preparation_du_jeu`, regard intact ; sabotage S20 (contrôle retiré → préenregistré). P9 joue le VRAI
     contrôle sur les vraies données (EDEN, TEP en 2024 : chiffrées depuis le 17-12-2026, absence sabotée en mémoire).

① RÔLE — Éprouver chaque geste de la réparation ; puis chaque sabotage doit faire rougir SON cas (R-731).
② CONTEXTE D'APPEL — À la main ; sur GitHub comme toute épreuve de tests/.
③ ENTRÉE — la racine d'un dépôt (copie ou arbre de travail ; rien n'y est écrit).
④ CONDITIONS D'ENTRÉE — programmes/, donnees/cac40_strategies.csv (ligne IND-001-RETEST) et gouvernance/ sous la racine.
⑤ SORTIE — Un code : 0 tout vert (et, avec --saboter, chaque sabotage mord) ; 1 sinon ; 2 usage ou cas non joué.
⑥ TRAITEMENT — chaque cas dans un processus neuf ; avec --saboter : d'abord une COPIE TÉMOIN non sabotée où chaque
  cas visé doit être vert, puis pour chaque sabotage une copie de programmes/, donnees/ et gouvernance/, le texte
  remplacé (une occurrence exactement, sinon NON APPLICABLE et rouge), le cas rejoué dans un processus neuf.
⑦ UNITÉ — Seuils en fractions.
⑧ POURQUOI — A-1372 (cause 6 du test d'arrivée), R-731 (sabotages qui mordent), R-732 (une vraie ligne), R-734 (un
  cas qui n'a pas pu tourner rend un code non nul).
⑨ CE QUI CLOCHE — ① P2 à P8 et P10 à P12 REMPLACENT dans le processus ce qui lit des fichiers ou pousse au dépôt
  (cours, module de signal, bilan, k, déclaration, préenregistrement, inscription) : ils prouvent l'ordre et la
  lecture de la porte, pas la porte entière — c'est le test d'arrivée, passe DERRIÈRE, qui la joue (épreuve longue).
  ② P4 et P10 lisent le registre des règles et le calendrier de la racine. ③ Les chaînes de P8 à P10 sont fabriquées
  dans un dossier temporaire par les fonctions mêmes de l'enchaîneur (`ecrire_les_cours`, `temoigner`) ; la porte y
  est dirigée en remplaçant `VERIFIER_LA_CHAINE.dossier`. ④ P9 lit environ 27 Mo (témoin des 20 ans), une quinzaine de
  secondes ici ; il n'est visé par aucun sabotage (les copies de sabotage n'emportent ni le maître ni temoins/).
⑩ EFFET — Écrit et efface des dossiers temporaires ; affiche.
⑪ TERMINAISON — Rend la main ; chaque processus fils est borné à 120 s (P9 : 300 s). [sort: oui — code]
"""
import contextlib
import csv
import datetime as dt
import io
import os
import shutil
import subprocess
import sys
import tempfile

SOURCE = "IND-001-RETEST"     # la vraie ligne d'où le test d'arrivée recopie ses fiches factices (R-732)
# LES ANNÉES D'EXAMEN D'IND-001-RETEST mesurées par le Chat le 10-12-2026 (cause 7, A-1372) : 2018-10-15 → 2023-12-29
EXAMEN_2018_2023 = (dt.date(2018, 10, 15), dt.date(2023, 12, 29))
MARQUE = "MOULINETTE (A-919) %s E01" % SOURCE      # la marque d'une version (CONTRATS.MARQUE_DE_MOULINETTE, A-921)


class _Arret(Exception):
    """Arrêt voulu d'un cas, posé par un remplaçant. [rend: 0] [sort: non]"""


def _module(racine, nom):
    """Charge un programme de la racine. ①charger ②les cas ③racine, nom ④— ⑤le module ⑥sys.path ⑦— ⑧— ⑨— ⑩importe
    ⑪rend. [rend: 1] [sort: non]"""
    p = os.path.join(racine, "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    return __import__(nom)


def _vraie_fiche(racine):
    """La VRAIE ligne IND-001-RETEST du registre, telle quelle, SAUF la case `bloque_par`, vidée (30-12-2026, A-1668 : la
    vraie fiche porte « EXAMEN FERMÉ » ; ces fiches factices éprouvent la suite de la porte, pas ce verrou). ①R-732 ②les cas ③racine ④la ligne existe ⑤un dict
    ⑥le chemin lu au contrat de la racine (R-708, G1 du registre), puis csv ⑦— ⑧— ⑨— ⑩lit ⑪rend ou lève
    LookupError. [rend: 1] [sort: non]"""
    chemin = _module(racine, "CONTRATS_DES_FICHIERS").REGISTRE_DES_STRATEGIES
    with open(os.path.join(racine, *chemin.split("/")), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("id") == SOURCE:
                return dict(r, bloque_par="")
    raise LookupError("%s absente du registre" % SOURCE)


@contextlib.contextmanager
def _remplacer(*triplets):
    """Remplace des attributs le temps d'un bloc, puis les remet. ①isoler ②les cas ③(objet, nom, valeur)…
    ④— ⑤— ⑥setattr ⑦— ⑧— ⑨— ⑩restaure ⑪rend. [rend: 0] [sort: non]"""
    gardes = [(o, n, getattr(o, n)) for o, n, _v in triplets]
    try:
        for o, n, v in triplets:
            setattr(o, n, v)
        yield
    finally:
        for o, n, v in gardes:
            setattr(o, n, v)


def p1(racine):
    """P1 — la lecture des réglages. [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    f = _vraie_fiche(racine)
    a, ra = JF._reglages_du_jeu(f)
    b, rb = JF._reglages_du_jeu(dict(f, sl="sans stop"))
    c, rc = JF._reglages_du_jeu(dict(f, tp="sans stop"))
    ok = (a == {"tp": 0.04, "sl": 0.025, "h": 20} and b is not None and b["sl"] is JF.JS.STOP_AUCUN
          and b["tp"] == 0.04 and c is None and "tp" in rc)
    return ok, "réelle %r · sans stop %r %r · tp sans stop %r %r" % (a, b, rb, c, rc)


def _chaine(maitre, abimer=False):
    """Fabrique une chaîne dont les cours sont fixés, par les fonctions mêmes de l'enchaîneur. ①P2, P8 à P10 ②les cas
    ③maitre : vrai → « --cours-du-maitre » ; abimer : réécrire le fichier des cours APRÈS son témoin ④— ⑤le dossier
    ⑥`ecrire_les_cours` (fichier + témoin) ⑦— ⑧R-708 : aucune chaîne écrite à la main ⑨— ⑩écrit un dossier temporaire
    ⑪rend. [rend: 1] [sort: non]"""
    import ENCHAINER_LA_MOULINETTE as ENCH
    ch = tempfile.mkdtemp(prefix="porte_c7_chaine_")
    ENCH.ecrire_les_cours(ch, maitre)
    if abimer:
        with open(os.path.join(ch, ENCH.FICHIER_DES_COURS), "w", encoding="utf-8") as f:
            f.write(ENCH.MOT_DU_MAITRE + "\n")
    return ch


def _jours_ouvres(debut, fin):
    """Les jours du lundi au vendredi entre deux dates, en texte. [rend: 1] [sort: non]"""
    d, r = debut, []
    while d <= fin:
        if d.weekday() < 5:
            r.append(d.isoformat())
        d += dt.timedelta(days=1)
    return r


def _lecteurs_remplaces(JF, ch):
    """Les remplaçants des lecteurs de `_preparer_le_jeu` : la chaîne `ch`, et des cours dont seules les DATES
    comptent — le témoin des 20 ans couvre 2000-01-03 → 2026-11-11, tout autre fichier 2024-01-02 → 2026-12-09 (les
    bouts mesurés le 10-12-2026). ①P2, P4, P8, P10 ②les cas ③JF, ch ④— ⑤la liste des triplets ⑥— ⑦des dates ⑧—
    ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    JS = JF.JS
    lus = []

    def lire(racine, fichier, mnemo, jusqu_au=None):
        lus.append(fichier)
        bouts = ((dt.date(2000, 1, 3), dt.date(2026, 11, 11)) if "VINGT_ANS" in fichier
                 else (dt.date(2024, 1, 2), dt.date(2026, 12, 9)))
        jours = _jours_ouvres(*bouts)
        return {"AIRLIQUIDE": [{"date": d} for d in jours]}, {"seances": jours}
    return lus, [(JF.VC, "dossier", lambda *a, **k: ch), (JS, "table_mnemoniques", lambda *a, **k: {}),
                 (JS, "trouver", lambda *a, **k: "x"), (JS, "lire_par_le_lecteur", lire),
                 (JS, "charger_module", lambda *a, **k: None), (JS, "signal_de_la_fiche", lambda *a, **k: None),
                 (JS, "decoupage_pour_la_fiche", lambda *a, **k: None),
                 (JS, "valeurs_jouees", lambda *a, **k: (["AIRLIQUIDE"], [])),
                 # A-1376 (10-12-2026) : la garde M de la composition du jour se joue maintenant dans la préparation,
                 # sur la lecture ; ces cours de DATES n'en ont pas — remplacée comme les autres lecteurs. P9 joue la
                 # VRAIE garde sur les vraies données ; P13 éprouve son refus avant le regard.
                 (JS, "garde_composition", lambda *a, **k: ("", "")),
                 # A-1504 ⑦ (17-12-2026) : les frais de chaque achat possible se chiffrent dans la préparation ; ces
                 # cours de DATES n'ont ni module des positions ni valeurs réelles — remplacé comme les autres lecteurs.
                 # tests/EPREUVES_DES_FRAIS_AVANT_LE_REGARD_Jeu_17-12-2026.py éprouve le vrai, sabotages compris.
                 (JF, "frais_du_jeu_avant_le_regard", lambda *a, **k: ""),
                 # A-1668 (28-12-2026) : la préparation rejoue le réglage et le confronte à la ligne de la moulinette ; ces chaînes fabriquées
                 # n'en ont pas — remplacé comme les autres lecteurs. P22 éprouve son refus avant le regard, la REGLAGE des épreuves de la
                 # météo égale éprouve le vrai calcul.
                 (JF, "achats_du_reglage", REGLAGE_REMPLACE)]


def REGLAGE_REMPLACE(*a, **k):
    """Le remplaçant d'`achats_du_reglage` : un historique vide. [rend: 2] [sort: non]"""
    return {"debut": "2000-01-03", "fin": "2018-09-01", "operations": []}, ""


def p22(racine):
    """P22 (A-1668, 28-12-2026) — un réglage impossible à rejouer, ou qui lève, est refusé AVANT le regard, et le dit. [rend: 2] [sort: non]"""
    f, vus = dict(_vraie_fiche(racine), origine=MARQUE, id="P22"), []

    def leve(*a, **k):
        raise KeyError("ligne")
    vrai = _module(racine, "JUGER_UNE_FICHE").achats_du_reglage      # la chaîne fabriquée n'a pas de résultats assemblés
    for remplacant in (vrai, leve, REGLAGE_REMPLACE):
        pre, raisons, _g = _porte_jusqu_au_regard(racine, f, reglage=remplacant)
        vus.append((pre, raisons.get("preparation_du_jeu", "")[:70]))
    ok = all(not v[0] and v[1].startswith("HISTORIQUE DU RÉGLAGE IMPOSSIBLE (A-1668), regard intact") for v in vus[:2]) and vus[2][0]
    return ok, "%r" % (vus,)


def p2(racine):
    """P2 — la préparation puis le jeu lisent « sans stop » ; le jeu ne relit rien. [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    JS = JF.JS
    f = dict(_vraie_fiche(racine), sl="sans stop", id=SOURCE + "-E01-0003", origine=MARQUE)
    ch = _chaine(maitre=False)
    try:
        _lus, rempl = _lecteurs_remplaces(JF, ch)
        with _remplacer(*rempl, (JS, "jouer", lambda *a, **k: ([], []))):
            prep, rp = JF._preparer_le_jeu(racine, f, EXAMEN_2018_2023)
            jeu, r = JF._jouer_les_annees_d_examen(f, prep, None) if prep else (None, rp)
    finally:
        shutil.rmtree(ch, ignore_errors=True)
    ok = jeu is not None and jeu["sl"] is JS.STOP_AUCUN and jeu["tp"] == 0.04 and jeu["h"] == 20
    return ok, "jeu %s, raison %r" % (None if jeu is None else {k: jeu[k] for k in ("tp", "sl", "h")}, r)


def p3(racine):
    """P3 — après le regard, sans stop : pas de point mort, aucune levée. [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    op = {"net": 1000.0, "net_glissement_paye": 900.0, "date_signal": "2030-01-07", "date_entree": "2030-01-08",
          "date_sortie": "2030-01-10", "valeur": "AI", "motif": "TP"}
    jeu = {"ops": [op], "tp": 0.04, "sl": JF.JS.STOP_AUCUN, "h": 20, "mod_pos": None, "cours": {}}
    etat = {"lu": {}, "raisons": {}, "table": {}, "fiche": {"id": "P3"}, "decl": {
        "annees_d_examen": "2030-01-01..2030-12-31", "date_declaration": "2029-12-01T10:00:00+01:00",
        "temoins": "aucun", "part_regardee": "aucune"}, "bornes": None, "seances_d_examen": [], "entrees": {}}
    with _remplacer((JF.TR, "bilan_de_la_fiche", lambda *a, **k: {"raisons": {}, "k": 1, "regards": [],
                                                                   "lignee": None, "parts_regardees_declarees": {}}),
                    (JF.KR, "k_du_juge", lambda *a, **k: (1, {"k": 1}, "")),
                    (JF, "_jouer_les_annees_d_examen", lambda *a, **k: (dict(jeu), "")),
                    (JF, "_seances_hors_examen", lambda *a, **k: (0, "")),
                    (JF, "_operations_jugees", lambda j: (j, {})),
                    (JF.J, "seuil_de_la_loi", lambda *a, **k: (None, "seuil remplacé par l'épreuve")),
                    (JF, "_mesureurs", lambda: ({}, {}))):
        try:
            JF._apres_le_regard(racine, "P3", "0123456789abcdef", etat)
        except Exception as e:      # noqa: BLE001 — la levée EST le défaut éprouvé
            return False, "a levé %s: %s" % (type(e).__name__, e)
    r = etat["raisons"].get("point_mort", "")
    ok = "sans stop" in r and "point_mort_pct" not in etat["entrees"] and etat["jeu"] is not None
    return ok, "raison point_mort %r ; point_mort_pct %r" % (r[:80], etat["entrees"].get("point_mort_pct"))


def _voisins_de_la_porte(JF, fiches, decl, pre, grille):
    """Les voisins de `_avant_le_regard` remplacés : branche, registre (`fiches`), « quand jouer », déclaration (`decl`),
    types de marché, grille (`grille`), préenregistrement (`pre`), rendu. ①P4, P10, P13, P17 (par
    `_porte_jusqu_au_regard`) et P19 ②ces cas ③JF, fiches {id : fiche}, decl, pre, grille ④— ⑤la liste des triplets
    ⑥— ⑦— ⑧sortie le 18-12-2026 de `_porte_jusqu_au_regard`, telle quelle, pour la porte d'un ENVOI (P19) ⑨— ⑩—
    ⑪rend. [rend: 1] [sort: non]"""
    C = JF.C
    return [(JF, "_head_est_la_branche", lambda *a, **k: (True, "")),
            (C, "lire_les_fiches", lambda *a, **k: dict(fiches)),
            (JF.VC, "quand_jouer_de_la_chaine", lambda *a, **k: None),
            (JF.D, "lire_la_declaration", lambda *a, **k: {
                "etat": C.ETATS_DE_LA_LECTURE_DE_LA_DECLARATION[0], "declaration": decl, "raisons": [],
                "champs_en_defaut": []}),
            (JF, "_declaration_de_version_refusee", lambda *a, **k: ([], "")),
            (JF.J, "lire_la_case_des_types_de_marche", lambda *a, **k: (None, "")),
            (JF.J, "seances_des_phases_non_terminees", lambda *a, **k: (None, "")),
            (JF, "_ou_la_version_joue", lambda *a, **k: (None, "remplacé par l'épreuve")),
            (JF, "mesures_des_70_pour_l_affichage", lambda *a, **k: {}),
            (JF, "_refus_de_la_grille", grille), (JF, "_se_juge_par_envoi", lambda *a, **k: ""),
            (JF.JS, "empreinte_des_reglages", lambda *a, **k: ("e", "")),
            (JF.JS, "lire_module_du_jour", lambda *a, **k: lambda *a, **k: None),
            (JF.TR, "preenregistrer", pre),
            (JF, "_rendre", lambda etat, entrees: {"raisons": dict(etat["raisons"])})]


def _porte_jusqu_au_regard(racine, fiche, maitre=False, examen="2024-01-02..2024-12-31", garde_m=None, frais=None, reglage=None):
    """Joue `_juger_une_fiche_dans_la_fenetre` jusqu'au préenregistrement, la déclaration et ses voisins remplacés.
    ①P4, P10, P13 ②p4, p10, p13 ③racine, fiche ; maitre : la chaîne fixe le maître (sinon les 20 ans) ; examen : les
    années d'examen déclarées ; garde_m : None, ou le remplaçant de la garde M (P13) ④— ⑤(préenregistré ?, raisons, grille appelée ?) ⑥chaîne fabriquée, remplacer, jouer ⑦—
    ⑧— ⑨— ⑩écrit puis efface une chaîne temporaire ⑪rend. [rend: 3] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    C = JF.C
    vu = {"pre": False, "grille": False}
    decl = {"cas": "1", "annees_d_examen": examen, "epoques": "", "part_regardee": "aucune",
            "bareme": "reel", "date_declaration": "2017-12-01T10:00:00+01:00", "temoins": "aucun"}
    ch = _chaine(maitre)
    _lus, lecteurs = _lecteurs_remplaces(JF, ch)
    if garde_m is not None:     # P13 : la garde M qui refuse (le dernier remplaçant d'un même nom l'emporte)
        lecteurs = [x for x in lecteurs if x[1] != "garde_composition"] + [(JF.JS, "garde_composition", garde_m)]
    if frais is not None:       # P17 : le contrôle des frais qui refuse (A-1504 ⑦)
        lecteurs = [x for x in lecteurs if x[1] != "frais_du_jeu_avant_le_regard"] + [
            (JF, "frais_du_jeu_avant_le_regard", frais)]
    if reglage is not None:     # P22 : le réglage rejoué qui refuse (A-1668)
        lecteurs = [x for x in lecteurs if x[1] != "achats_du_reglage"] + [(JF, "achats_du_reglage", reglage)]

    def pre(*a, **k):
        vu["pre"] = True
        raise _Arret()

    def grille(*a, **k):
        vu["grille"] = True
        return []
    with _remplacer(*_voisins_de_la_porte(JF, {fiche["id"]: fiche}, decl, pre, grille), *lecteurs):
        try:
            rendu = JF._juger_une_fiche_dans_la_fenetre(racine, fiche["id"], "1", None)
        except _Arret:
            rendu = {"raisons": {}}
        finally:
            shutil.rmtree(ch, ignore_errors=True)
    return vu["pre"], rendu["raisons"], vu["grille"]


def p4(racine):
    """P4 — l'ordre : réglages illisibles refusés AVANT le regard ; « sans stop » atteint le regard. [rend: 2]
    [sort: non]"""
    f = dict(_vraie_fiche(racine), origine=MARQUE)
    pre_x, r_x, g_x = _porte_jusqu_au_regard(racine, dict(f, tp="sans stop", id="P4-ILLISIBLE"))
    pre_s, r_s, g_s = _porte_jusqu_au_regard(racine, dict(f, sl="sans stop", id="P4-SANS-STOP"))
    ok = (not pre_x and "tp illisible" in r_x.get("preparation_du_jeu", "") and not g_x) and (pre_s and g_s)
    return ok, ("illisible : préenregistré %s, grille %s, raison %r · sans stop : préenregistré %s, grille %s, "
                "raisons %r" % (pre_x, g_x, r_x.get("preparation_du_jeu", "")[:70], pre_s, g_s, str(r_s)[:120]))


def _apres_le_regard_qui_leve(racine, nom, inscription_leve=False, envoi=False, verdict_leve=False):
    """Fait lever `_apres_le_regard` après le préenregistrement et relève ce que la porte en dit. ①P5-P7 ②p5-p7
    ③racine, nom du regard (celui du cas), options (verdict_leve, P14 : le jeu passe, l'inscription du VERDICT lève)
    ④— ⑤(exception, inscriptions, sortie d'erreur) ⑥remplacer, jouer
    ⑦— ⑧— ⑨— ⑩— ⑪rend.
    [rend: 3] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    inscrits, err = [], io.StringIO()

    def avant(racine_, fid, cas, maintenant, etat):
        etat.update(fiche={"id": fid}, decl={"annees_d_examen": "2024-01-02..2024-12-31", "bareme": "reel"},
                    bornes=None, seances_d_examen=[], entrees={})
        return None

    def apres(*a, **k):
        if not verdict_leve:
            raise ValueError("sl illisible : lu 'sans stop'")

    def verdict(*a, **k):
        raise RuntimeError("inscription du verdict refusée (remplacé par l'épreuve)")

    def inscrire(racine_, nom, resultat=None, echec=""):
        if inscription_leve:
            raise OSError("poussée refusée (remplacé par l'épreuve)")
        inscrits.append((nom, echec))
    rempl = [(JF, "_avant_le_regard", avant), (JF, "_se_juge_par_envoi", lambda *a, **k: ""),
             (JF.JS, "empreinte_des_reglages", lambda *a, **k: ("e", "")),
             (JF.JS, "lire_module_du_jour", lambda *a, **k: lambda *a, **k: None),
             (JF.TR, "preenregistrer", lambda *a, **k: nom), (JF, "_apres_le_regard", apres),
             (JF.TR, "inscrire_le_resultat", inscrire),
             (JF.C, "identite_de_la_fiche", lambda r, v: (v, "")),
             (JF, "_refus_de_l_envoi", lambda r, m, canons, etats: ("", {v: ["x"] for v in canons}))]
    if verdict_leve:    # P14 : tout passe jusqu'à l'inscription du verdict, qui lève (superviseur R-759, point 2 (b))
        rempl += [(JF, "_mesureurs", lambda: ({}, {})),
                  (JF, "_rendre", lambda etat, entrees: dict({c: None for c in JF.C.RESULTAT_D_UN_JUGEMENT},
                                                             verdict=JF.C.MOTS_DU_VERDICT[2])),
                  (JF.JS, "declaration_du_signal", lambda *a, **k: ("s", "")),
                  (JF, "_contre_verifier_les_chargements", lambda racine_, etat, releve, rendu, *m: rendu),
                  (JF, "_inscrire_le_verdict", verdict)]
    exc = None
    with _remplacer(*rempl), contextlib.redirect_stderr(err):
        try:
            if envoi:
                JF._juger_un_envoi_dans_la_fenetre(racine, ("MERE", "E01"), ["MERE-E01-0001"], "1", None)
            else:
                JF._juger_une_fiche_dans_la_fenetre(racine, "P5", "1", None)
        except Exception as e:      # noqa: BLE001 — la levée est attendue, on la relève
            exc = e
    return exc, inscrits, err.getvalue()


def _juger_l_echec(nom, exc, inscrits, err, attendu_inscrit=True, classe=ValueError, cause="sl illisible : lu 'sans stop'"):
    """Le verdict commun de P5 à P7, P11 et P12. ①— ②p5-p7, p11, p12 ③le nom du regard du cas, ce que rend
    `_apres_le_regard_qui_leve` ; la classe et le début de la cause attendus ④— ⑤(ok, détail) ⑥comparer ⑦— ⑧— ⑨—
    ⑩— ⑪rend. [rend: 2] [sort: non]"""
    notes = " ".join(getattr(exc, "__notes__", []) or [])
    ok = (isinstance(exc, classe) and str(exc).startswith(cause)
          and "REGARD UNIQUE DÉPENSÉ SANS VERDICT" in notes and ("regard %s ;" % nom) in notes
          and "REGARD UNIQUE DÉPENSÉ SANS VERDICT" in err)
    if attendu_inscrit:
        ok = ok and len(inscrits) == 1 and inscrits[0][0] == nom and inscrits[0][1].startswith(
            "%s: %s" % (classe.__name__, cause))
    else:
        ok = ok and "ÉCHEC NON INSCRIT" in notes
    return ok, "levée %s %r · inscrits %r · note %r" % (type(exc).__name__, str(exc)[:60], inscrits, notes[:160])


def p5(racine):
    """P5 — erreur après le regard, porte d'une fiche. [rend: 2] [sort: non]"""
    return _juger_l_echec("REGARD-EPREUVE-P5", *_apres_le_regard_qui_leve(racine, "REGARD-EPREUVE-P5"))


def p6(racine):
    """P6 — erreur après le regard ET inscription qui lève. [rend: 2] [sort: non]"""
    return _juger_l_echec("REGARD-EPREUVE-P6", *_apres_le_regard_qui_leve(racine, "REGARD-EPREUVE-P6",
                                                                          inscription_leve=True),
                          attendu_inscrit=False)


def p7(racine):
    """P7 — erreur après le regard, porte d'un envoi. [rend: 2] [sort: non]"""
    return _juger_l_echec("REGARD-EPREUVE-P7", *_apres_le_regard_qui_leve(racine, "REGARD-EPREUVE-P7", envoi=True))


def p8(racine):
    """P8 — les cours de la porte : ceux de SA chaîne, gardés par leur témoin ; hors chaîne, le refus (A-1375). [rend: 2]
    [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    import ENCHAINER_LA_MOULINETTE as ENCH
    f = dict(_vraie_fiche(racine), origine=MARQUE)
    vus = {}
    for cle, maitre, abimer, fiche in (("vingt", False, False, f), ("maitre", True, False, f),
                                       ("hors", False, False, dict(f, origine="")), ("abime", False, True, f)):
        ch = _chaine(maitre, abimer)
        try:
            _lus, rempl = _lecteurs_remplaces(JF, ch)
            with _remplacer(*rempl):
                vus[cle] = JF._preparer_le_jeu(racine, fiche, EXAMEN_2018_2023)
        finally:
            shutil.rmtree(ch, ignore_errors=True)
    v, m, h, a = vus["vingt"], vus["maitre"], vus["hors"], vus["abime"]
    ok = (v[0] is not None and v[0]["f_cours"] == ENCH.COURS_DES_VINGT_ANS
          and v[0]["couverture"]["seances_d_examen_lues"] > 0
          and m[0] is None and m[1].startswith("COUVERTURE DES COURS INSUFFISANTE") and "2024-01-02" in m[1]
          and h[0] is None and h[1] == JF.REFUS_HORS_CHAINE
          and a[0] is None and "a changé depuis son témoin" in a[1])
    return ok, "20 ans %r · maître %r · hors chaîne %r · témoin abîmé %r" % (
        None if v[0] is None else (v[0]["f_cours"][-40:], v[0]["couverture"]), m[1][:110], h[1][:60], a[1][:90])


def p9(racine):
    """P9 — les VRAIES données (R-732) : le vrai lecteur, le vrai témoin des 20 ans, le vrai maître. [rend: 2]
    [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    f = dict(_vraie_fiche(racine), origine=MARQUE)
    vus = {}
    sans_frais = (JF, "frais_du_jeu_avant_le_regard", lambda *a, **k: "")
    vrai_controle = JF.frais_du_jeu_avant_le_regard
    cle_ttf = ("tableau", "VALEURS_TTF.csv")

    def absence_sabotee(cours, univ, lecture, periode, mod_pos):
        # le VRAI contrôle, sur le vrai tableau privé EN MÉMOIRE de ses lignes EDEN et TEP 2024 (le fichier n'est pas
        # touché) : l'état d'avant le relevé BOFiP du 17-12-2026 (A-550) doit faire revenir le refus mesuré ce jour-là
        lignes = list(mod_pos._lire_un_tableau("VALEURS_TTF.csv", "VALEURS_TTF"))
        mod_pos._CACHE[cle_ttf] = [r for r in lignes if not (r["annee"] == "2024" and r["mnemonique"] in ("EDEN", "TEP"))]
        try:
            # LA PÉRIODE D'EXAMEN ENTIÈRE (2023-12-29), pas la période reculée que la porte passe depuis le 18-12-2026
            # (décision de Jean-Luc à 16h30, A-1100) : sur elle, l'achat du 2024-01-02 n'existe plus (case
            # « recule_sabote » ci-dessous) ; ici, le contrôle doit encore mordre sur un achat 2024
            vus["recule_sabote"] = vrai_controle(cours, univ, lecture, periode, mod_pos)
            # LES COURS NON COUPÉS (décision de Jean-Luc du 18-12-2026 à 19h07 : depuis, la porte coupe les cours à la
            # fin des années d'examen, et l'achat du 2024-01-02 n'a plus de séance où se faire) : pour que le VRAI
            # contrôle des frais morde encore sur un vrai achat 2024, il reçoit ici les cours tels que lus, avant la
            # coupure (`JOUER_LES_VERSIONS.cours_coupes_a` épiée ci-dessous)
            return vrai_controle(vus["non_coupes"], univ, lecture, tuple(d.isoformat() for d in EXAMEN_2018_2023),
                                 mod_pos)
        finally:
            mod_pos._CACHE[cle_ttf] = lignes
    JV = _module(racine, "JOUER_LES_VERSIONS")
    vraie_coupure = JV.cours_coupes_a

    def coupure_epiee(cours, derniere):
        vus["non_coupes"] = cours
        return vraie_coupure(cours, derniere)
    for cle, maitre, frais in (("vingt", False, sans_frais), ("vingt_frais", False, None),
                               ("vingt_sabote", False, (JF, "frais_du_jeu_avant_le_regard", absence_sabotee)),
                               ("maitre", True, sans_frais)):
        ch = _chaine(maitre)
        try:
            with _remplacer((JF.VC, "dossier", lambda *a, **k: ch), (JV, "cours_coupes_a", coupure_epiee),
                            (JF, "achats_du_reglage", REGLAGE_REMPLACE),      # A-1668 : pas de ligne de moulinette ici
                            *(() if frais is None else (frais,))):
                vus[cle] = JF._preparer_le_jeu(racine, f, EXAMEN_2018_2023)
        finally:
            shutil.rmtree(ch, ignore_errors=True)
    v, vf, vs, m = vus["vingt"], vus["vingt_frais"], vus["vingt_sabote"], vus["maitre"]
    # A-1504 ⑦ / A-550 : le VRAI contrôle des frais sur les vraies données. Avant le relevé BOFiP du 17-12-2026, il
    # refusait « EDEN en 2024 ; TEP en 2024 » ; depuis, IND-001-RETEST n'est plus bloqué avant le regard (même jeu que
    # sans contrôle). Les lignes EDEN et TEP 2024 retirées en mémoire, le même refus revient.
    attendu_s = JF.MOTIF_FRAIS_AVANT_LE_REGARD % "EDEN en 2024 ; TEP en 2024"
    ok = (v[0] is not None and v[0]["couverture"]["seances_d_examen_lues"] == 1336
          and vf[0] is not None and vf[1] == "" and vf[0]["couverture"] == v[0]["couverture"]
          and vs[0] is None and vs[1] == attendu_s and vus.get("recule_sabote") == ""
          and v[0]["periode"][1] < "2023-12-29" and v[0]["annees_d_examen"] == ("2018-10-15", "2023-12-29")
          and max(s[-1]["date"] for s in v[0]["cours"].values() if s) == "2023-12-29"
          and m[0] is None and "la fiche commence le 2018-10-15, les cours lus le 2024-01-02" in m[1])
    return ok, ("20 ans %r %r · période des signaux %r (%s) · frais réels %r %r · absence sabotée %r · même absence sur "
                "la période reculée %r · maître %r") % (
        None if v[0] is None else v[0]["couverture"], v[1][:100], None if v[0] is None else v[0]["periode"],
        None if v[0] is None else v[0]["recul_des_achats"], vf[0] is not None, vf[1][:110], vs[1][:110],
        vus.get("recule_sabote"), m[1][:160])


def p10(racine):
    """P10 — l'ORDRE, cause 7 : chaîne fixée au maître et examen 2018-2023 → refus AVANT le préenregistrement.
    [rend: 2] [sort: non]"""
    f = dict(_vraie_fiche(racine), origine=MARQUE)
    examen = "%s..%s" % (EXAMEN_2018_2023[0].isoformat(), EXAMEN_2018_2023[1].isoformat())
    pre_m, r_m, g_m = _porte_jusqu_au_regard(racine, dict(f, id="P10-MAITRE"), maitre=True, examen=examen)
    pre_v, r_v, g_v = _porte_jusqu_au_regard(racine, dict(f, id="P10-VINGT"), maitre=False, examen=examen)
    ok = (not pre_m and not g_m and r_m.get("preparation_du_jeu", "").startswith("COUVERTURE DES COURS INSUFFISANTE")
          and pre_v and g_v)
    return ok, ("maître : préenregistré %s, grille %s, raison %r · 20 ans : préenregistré %s, grille %s, raisons %r"
                % (pre_m, g_m, r_m.get("preparation_du_jeu", "")[:110], pre_v, g_v, str(r_v)[:120]))


def _regard_puis_jeu(racine, nom, jeu, etats=None):
    """Joue la porte d'une fiche jusqu'au bout avec le VRAI `_apres_le_regard`, le jeu remplacé par `jeu`.
    ①P11, P12 ②p11, p12 ③racine, nom du regard, (jeu, raison) que le jeu remplacé rend ④— ⑤(exception, inscrits,
    sortie d'erreur) ⑥remplacer, jouer ⑦— ⑧— ⑨— ⑩— ⑪rend. [rend: 3] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    inscrits, err = [], io.StringIO()

    def avant(racine_, fid, cas, maintenant, etat):
        etat.update(fiche={"id": fid}, decl={"annees_d_examen": "2018-10-15..2023-12-29", "bareme": "reel",
                                             "date_declaration": "2017-12-01T10:00:00+01:00", "temoins": "aucun",
                                             "part_regardee": "aucune"},
                    bornes=EXAMEN_2018_2023, seances_d_examen=[], entrees={}, prep={"remplace": True})
        return None

    def inscrire(racine_, nom_, resultat=None, echec=""):
        inscrits.append((nom_, echec))
    rempl = [(JF, "_avant_le_regard", avant), (JF, "_se_juge_par_envoi", lambda *a, **k: ""),
             (JF.JS, "empreinte_des_reglages", lambda *a, **k: ("e", "")),
             (JF.JS, "lire_module_du_jour", lambda *a, **k: lambda *a, **k: None),
             (JF.TR, "preenregistrer", lambda *a, **k: nom), (JF.TR, "inscrire_le_resultat", inscrire),
             (JF.TR, "bilan_de_la_fiche", lambda *a, **k: {"raisons": {}, "k": 1, "regards": [], "lignee": None,
                                                           "parts_regardees_declarees": {}}),
             (JF.KR, "k_du_juge", lambda *a, **k: (1, {"k": 1}, "")),
             (JF, "_jouer_les_annees_d_examen", lambda *a, **k: jeu),
             (JF, "_seances_hors_examen", lambda *a, **k: (0, "")), (JF, "_operations_jugees", lambda j: (j, {})),
             (JF.J, "seuil_de_la_loi", lambda *a, **k: (None, "seuil remplacé par l'épreuve")),
             (JF, "_mesureurs", lambda: ({}, {})),
             # `etats` (P12) : la liste où le remplaçant de `_rendre` range l'état qu'il reçoit
             (JF, "_rendre", lambda etat, entrees: (etats.append(etat) if etats is not None else None)
              or {c: None for c in JF.C.RESULTAT_D_UN_JUGEMENT}),
             (JF, "_contre_verifier_les_chargements", lambda racine_, etat, releve, rendu, mods: rendu),
             (JF, "_inscrire_le_verdict", lambda racine_, etat, rendu: rendu)]
    exc = None
    with _remplacer(*rempl), contextlib.redirect_stderr(err):
        try:
            JF._juger_une_fiche_dans_la_fenetre(racine, nom, "1", None)
        except Exception as e:      # noqa: BLE001 — la levée est attendue, on la relève
            exc = e
    return exc, inscrits, err.getvalue()


def p11(racine):
    """P11 — un jeu qui rend None après le regard : la ligne en clair, l'échec inscrit. [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    return _juger_l_echec("REGARD-EPREUVE-P11", *_regard_puis_jeu(racine, "REGARD-EPREUVE-P11",
                                                                   (None, "raison remplacée par l'épreuve")),
                          classe=JF.RegardSansVerdict, cause="le jeu des années d'examen n'a rien rendu")


def _rendre_reel(JF, etat):
    """Le VRAI `_rendre` sur `etat`, la grille et les affichages remplacés (la grille rend « Validée »). ①P12, P16
    ②p12, p16 ③JF, etat ④— ⑤le rendu ⑥remplacer, appeler ⑦— ⑧le verdict d'une version sans opération se pose dans
    `_rendre`, après la grille ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    with _remplacer((JF.J, "grille_de_validation", lambda table, **e: {
                         "verdict": JF.C.MOTS_DU_VERDICT[0], "motif": "", "premier_controle_bloquant": ""}),
                    (JF.AV, "afficher_le_verdict", lambda *a, **k: {}),
                    (JF.AV, "mesures_de_la_porte", lambda *a, **k: {})):
        return JF._rendre(etat, etat.get("entrees") or {})


def p12(racine):
    """P12 — A-1377 ② (Jean-Luc, 10-12-2026 à 17h33) : zéro opération sur 1 336 séances d'examen couvertes n'est plus
    un échec : aucune levée, aucun échec inscrit, raison « jeu » écrite, et le VRAI `_rendre` pose « NON TRANCHÉE »,
    motif MOTIF_AUCUNE_OPERATION, même quand la grille rendrait « Validée ». [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    jeu = {"ops": [], "seances_d_examen_lues": 1336, "periode": ("2018-10-15", "2023-12-29"), "tp": 0.04,
           "sl": 0.025, "h": 20, "mod_pos": None, "cours": {}}
    vus = []
    exc, inscrits, err = _regard_puis_jeu(racine, "REGARD-EPREUVE-P12", (jeu, ""), etats=vus)
    etat = vus[0] if vus else {}
    r = _rendre_reel(JF, dict(etat, table={}, lu={})) if etat else {}
    ok = (exc is None and not [x for x in inscrits if x[1]] and "aucune opération sur 1336" in
          str(etat.get("aucune_operation")) and r.get("verdict") == JF.C.MOTS_DU_VERDICT[2]
          and r.get("motif") == JF.MOTIF_AUCUNE_OPERATION)
    return ok, "levée %r · échecs inscrits %r · aucune_operation %r · rendu %r / %r" % (
        exc, [x for x in inscrits if x[1]], str(etat.get("aucune_operation"))[:50], r.get("verdict"), r.get("motif"))


def p16(racine):
    """P16 — A-1377 ② dans un ENVOI : la version 0001 jouée sans opération reçoit « NON TRANCHÉE — aucune opération »,
    la version 0002 GARDE son verdict (« Validée », la grille remplacée), un seul résultat inscrit, aucun échec ; le VRAI
    `_apres_le_regard` joue la 0001. [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    inscrits = []
    vrai_apres = JF._apres_le_regard
    jeu0 = {"ops": [], "seances_d_examen_lues": 1336, "periode": ("2018-10-15", "2023-12-29"), "tp": 0.04,
            "sl": 0.025, "h": 20, "mod_pos": None, "cours": {}}

    def avant(racine_, fid, cas, maintenant, etat):
        etat.update(fiche={"id": fid}, decl={"annees_d_examen": "2018-10-15..2023-12-29", "bareme": "reel",
                                             "date_declaration": "2017-12-01T10:00:00+01:00", "temoins": "aucun",
                                             "part_regardee": "aucune"},
                    bornes=EXAMEN_2018_2023, seances_d_examen=[], entrees={}, prep={"remplace": True})
        return None

    def apres(racine_, fid, nom, etat):
        if fid.endswith("0001"):
            return vrai_apres(racine_, fid, nom, etat)
        etat["entrees"]["mesures_externes"] = {}

    def inscrire(racine_, nom_, resultat=None, echec=""):
        inscrits.append((nom_, resultat, echec))
    rempl = [(JF, "_avant_le_regard", avant), (JF, "_apres_le_regard", apres),
             (JF.JS, "empreinte_des_reglages", lambda *a, **k: ("e", "")),
             (JF.JS, "lire_module_du_jour", lambda *a, **k: lambda *a, **k: None),
             (JF.C, "identite_de_la_fiche", lambda r, v: (v, "")),
             (JF, "_refus_de_l_envoi", lambda r, m, canons, etats: ("", {v: ["x"] for v in canons})),
             (JF.TR, "preenregistrer", lambda *a, **k: "REGARD-EPREUVE-P16"), (JF.TR, "inscrire_le_resultat", inscrire),
             (JF.TR, "bilan_de_la_fiche", lambda *a, **k: {"raisons": {}, "k": 1, "regards": [], "lignee": None,
                                                           "parts_regardees_declarees": {}}),
             (JF.KR, "k_du_juge", lambda *a, **k: (1, {"k": 1}, "")),
             (JF, "_jouer_les_annees_d_examen", lambda *a, **k: (dict(jeu0), "")),
             (JF, "_mesureurs", lambda: ({}, {})),
             (JF.J, "grille_de_validation", lambda table, **e: {
                 "verdict": JF.C.MOTS_DU_VERDICT[0], "motif": "", "premier_controle_bloquant": "",
                 **{c: None for c in JF.C.RESULTAT_D_UN_JUGEMENT if c not in ("verdict", "motif",
                                                                               "premier_controle_bloquant")}}),
             (JF.AV, "afficher_le_verdict", lambda *a, **k: {}), (JF.AV, "mesures_de_la_porte", lambda *a, **k: {}),
             (JF.JS, "declaration_du_signal", lambda *a, **k: ("s", "")),
             (JF, "_contre_verifier_les_chargements", lambda racine_, etat, releve, rendu, *m: rendu),
             (JF, "_inscrire_le_verdict", lambda racine_, etat, rendu: rendu)]
    exc, rendus = None, {}
    with _remplacer(*rempl), contextlib.redirect_stderr(io.StringIO()):
        try:
            rendus = JF._juger_un_envoi_dans_la_fenetre(racine, ("MERE", "E01"), ["MERE-E01-0001", "MERE-E01-0002"],
                                                        "2", None)
        except Exception as e:      # noqa: BLE001 — une levée est ici l'échec du cas
            exc = e
    v1, v2 = rendus.get("MERE-E01-0001") or {}, rendus.get("MERE-E01-0002") or {}
    ok = (exc is None and v1.get("verdict") == JF.C.MOTS_DU_VERDICT[2] and v1.get("motif") == JF.MOTIF_AUCUNE_OPERATION
          and v2.get("verdict") == JF.C.MOTS_DU_VERDICT[0] and len(inscrits) == 1 and not inscrits[0][2])
    return ok, "levée %r · 0001 %r / %r · 0002 %r · inscriptions %r" % (
        exc, v1.get("verdict"), v1.get("motif"), v2.get("verdict"), [(n, bool(r), e[:40]) for n, r, e in inscrits])


def p13(racine):
    """P13 — A-1376 : une liste de noms est refusée PAR RÈGLE avant le préenregistrement ; la garde M de la composition
    du jour refuse AVANT le préenregistrement ; la composition du jour sans refus l'atteint. [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    f = dict(_vraie_fiche(racine), origine=MARQUE)
    examen = "%s..%s" % (EXAMEN_2018_2023[0].isoformat(), EXAMEN_2018_2023[1].isoformat())
    pre_l, r_l, g_l = _porte_jusqu_au_regard(racine, dict(f, id="P13-LISTE", univers="AC,AI"), examen=examen)
    refus_m = "    REFUSEE (garde M, composition du jour, regard unique) : remplacé par l'épreuve P13"
    pre_m, r_m, g_m = _porte_jusqu_au_regard(racine, dict(f, id="P13-GARDE"), examen=examen,
                                             garde_m=lambda *a, **k: ("", refus_m))
    pre_c, r_c, g_c = _porte_jusqu_au_regard(racine, dict(f, id="P13-COMPO"), examen=examen)
    ok = (not pre_l and not g_l and r_l.get("preparation_du_jeu") == JF.REFUS_UNIVERS_LISTE_DE_NOMS % "AC,AI"
          and not pre_m and not g_m
          and r_m.get("preparation_du_jeu") == "GARDE M AVANT LE REGARD (A-1376) : " + refus_m.strip()
          and pre_c and g_c)
    return ok, ("liste : préenregistré %s, raison %r · garde M : préenregistré %s, raison %r · composition : "
                "préenregistré %s" % (pre_l, r_l.get("preparation_du_jeu", "")[:70], pre_m,
                                      r_m.get("preparation_du_jeu", "")[:60], pre_c))


def p17(racine):
    """P17 — A-1504 ⑦ : un achat possible non chiffrable est refusé AVANT le préenregistrement (regard intact) ; sans
    refus, la même fiche l'atteint. [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    f = dict(_vraie_fiche(racine), origine=MARQUE)
    examen = "%s..%s" % (EXAMEN_2018_2023[0].isoformat(), EXAMEN_2018_2023[1].isoformat())
    refus = JF.MOTIF_FRAIS_AVANT_LE_REGARD % "EDEN en 2024"
    pre_f, r_f, g_f = _porte_jusqu_au_regard(racine, dict(f, id="P17-FRAIS"), examen=examen,
                                             frais=lambda *a, **k: refus)
    pre_c, r_c, g_c = _porte_jusqu_au_regard(racine, dict(f, id="P17-CHIFFRE"), examen=examen)
    ok = not pre_f and not g_f and r_f.get("preparation_du_jeu") == refus and pre_c and g_c
    return ok, "frais non chiffrables : préenregistré %s, raison %r · chiffrables : préenregistré %s" % (
        pre_f, r_f.get("preparation_du_jeu", "")[:70], pre_c)


def p14(racine):
    """P14 — superviseur R-759 du 10-12-2026, point 2 (b) : une exception À L'INSCRIPTION DU VERDICT, après le regard,
    passe par le filet (échec inscrit, ligne en clair), porte d'une fiche ET porte d'un envoi. [rend: 2] [sort: non]"""
    oks, dits = [], []
    for nom, envoi in (("REGARD-EPREUVE-P14F", False), ("REGARD-EPREUVE-P14E", True)):
        exc, inscrits, err = _apres_le_regard_qui_leve(racine, nom, envoi=envoi, verdict_leve=True)
        ok, d = _juger_l_echec(nom, exc, [x for x in inscrits if x[1]], err, classe=RuntimeError,
                               cause="inscription du verdict refusée")
        oks.append(ok)
        dits.append(("envoi " if envoi else "fiche ") + d[:150])
    return all(oks), " · ".join(dits)


def p15(racine):
    """P15 — point 2 (c) : la porte d'un envoi qui tombe AVANT tout préenregistrement porte la note
    NOTE_AUCUN_REGARD_INSCRIT ; un préenregistrement qui tombe porte NOTE_REGARD_INCERTAIN, jamais « aucun regard ».
    [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    vus = {}
    try:
        JF.juger_un_envoi(racine, ("MERE", "E01"), [], "2")
    except ValueError as e:
        vus["avant"] = list(getattr(e, "__notes__", None) or [])

    def pre(*a, **k):
        raise OSError("poussée coupée (remplacé par l'épreuve)")
    rempl = [(JF, "_avant_le_regard", lambda racine_, fid, cas, m, etat: etat.update(
                 fiche={"id": fid}, decl={"annees_d_examen": "2024-01-02..2024-12-31", "bareme": "reel"}) or None),
             (JF.JS, "empreinte_des_reglages", lambda *a, **k: ("e", "")),
             (JF.JS, "lire_module_du_jour", lambda *a, **k: lambda *a, **k: None),
             (JF.C, "identite_de_la_fiche", lambda r, v: (v, "")),
             (JF, "_refus_de_l_envoi", lambda r, m, canons, etats: ("", {v: ["x"] for v in canons})),
             (JF.TR, "preenregistrer", pre)]
    with _remplacer(*rempl):
        try:
            JF.juger_un_envoi(racine, ("MERE", "E01"), ["MERE-E01-0001"], "2")
        except OSError as e:
            vus["pendant"] = list(getattr(e, "__notes__", None) or [])
    ok = (vus.get("avant") == [JF.NOTE_AUCUN_REGARD_INSCRIT]
          and vus.get("pendant") == [JF.NOTE_REGARD_INCERTAIN])
    return ok, "avant le regard → notes %r · préenregistrement qui tombe → notes %r" % (
        [n[:40] for n in vus.get("avant", ["(rien levé)"])], [n[:40] for n in vus.get("pendant", ["(rien levé)"])])


def p18(racine):
    """P18 — LA FIN DES ACHATS RECULÉE (décision de Jean-Luc du 18-12-2026 à 16h30, « 1 », A-1100 appliquée à la
    porte) : un achat le dernier jour d'examen n'est plus possible, la vente à l'horizon reste dans les années
    d'examen, et la garde `_seances_hors_examen` compte TOUJOURS une vente hors examen. Cas réel : l'opération n°1979
    d'ARRIVEE-TEMOIN-FORT-E01-0001 (2023-12-29 → 2024-01-04) du test d'arrivée du 18-12-2026. [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    f = dict(_vraie_fiche(racine), origine=MARQUE)     # IND-001-RETEST : horizon 20 séances
    ch = _chaine(maitre=False)
    try:
        _lus, rempl = _lecteurs_remplaces(JF, ch)
        with _remplacer(*rempl):
            prep, rp = JF._preparer_le_jeu(racine, f, EXAMEN_2018_2023)
    finally:
        shutil.rmtree(ch, ignore_errors=True)
    if prep is None:
        return False, "préparation refusée : %r" % rp[:200]
    jours = _jours_ouvres(dt.date(2000, 1, 3), dt.date(2026, 11, 11))     # les séances des cours remplacés
    examen = [d for d in jours if "2018-10-15" <= d <= "2023-12-29"]
    h, fin = prep["h"], prep["periode"][1]
    # le signal le plus tardif possible : la fin des achats ; l'achat à la séance suivante (R-601), la vente au plus
    # tard `h` séances après l'achat
    i = jours.index(fin)
    achat, vente = jours[i + 1], jours[i + 1 + h]
    decl = {"periode_conception": "2000-01-03..2018-10-14", "regard_sans_decision": ""}
    n_dedans, r1 = JF._seances_hors_examen([{"date_entree": achat, "date_sortie": vente}], decl, examen, ["aucune"])
    n_1979, r2 = JF._seances_hors_examen([{"date_entree": "2023-12-29", "date_sortie": "2024-01-04"}], decl, examen,
                                         ["aucune"])
    ok = (prep["annees_d_examen"] == ("2018-10-15", "2023-12-29") and fin < "2023-12-29"
          and achat < "2023-12-29" and vente <= "2023-12-29" and n_dedans == 0 and n_1979 == 1)
    return ok, ("fin des achats %s (%s) · dernier achat %s, vente à l'horizon %d au plus tard %s → hors examen %r · "
                "l'opération n°1979 2023-12-29 → 2024-01-04 → hors examen %r (garde intacte) %s%s"
                % (fin, prep["recul_des_achats"][:90], achat, h, vente, n_dedans, n_1979, r1, r2))


def _envoi_jusqu_au_regard(racine, fiches):
    """Joue `_juger_un_envoi_dans_la_fenetre` jusqu'au préenregistrement, VRAIS `_avant_le_regard` et
    `_preparer_le_jeu`, leurs voisins et lecteurs remplacés ; rend la préparation de chaque version. ①P19 ②p19
    ③racine, fiches : [fiche] de l'envoi ④— ⑤(préparations {id : prep ou None}, raisons {id : raisons}, levée)
    ⑥chaîne fabriquée « 20 ans », examen 2018-10-15 → 2023-12-29 ⑦— ⑧— ⑨— ⑩écrit puis efface une chaîne ⑪rend.
    [rend: 3] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    decl = {"cas": "1", "annees_d_examen": "2018-10-15..2023-12-29", "epoques": "", "part_regardee": "aucune",
            "bareme": "reel", "date_declaration": "2017-12-01T10:00:00+01:00", "temoins": "aucun"}
    preps, vrai_preparer = {}, JF._preparer_le_jeu

    def preparer(racine_, fiche, bornes, *a, **k):
        prep, r = vrai_preparer(racine_, fiche, bornes, *a, **k)
        preps[fiche["id"]] = prep
        return prep, r

    def pre(*a, **k):
        raise _Arret()
    ch = _chaine(maitre=False)
    _lus, lecteurs = _lecteurs_remplaces(JF, ch)
    exc, rendus = None, {}
    try:
        with _remplacer(*_voisins_de_la_porte(JF, {f["id"]: f for f in fiches}, decl, pre, lambda *a, **k: []),
                        *lecteurs, (JF, "_preparer_le_jeu", preparer),
                        (JF.C, "identite_de_la_fiche", lambda r, v: (v, "")),
                        (JF, "_refus_de_l_envoi", lambda r, m, canons, etats: ("", {v: ["x"] for v in canons}))):
            try:
                rendus = JF._juger_un_envoi_dans_la_fenetre(racine, (SOURCE, "E01"), [f["id"] for f in fiches],
                                                            "1", None)
            except _Arret:
                pass
            except Exception as e:      # noqa: BLE001 — une levée est ici l'échec du cas
                exc = e
    finally:
        shutil.rmtree(ch, ignore_errors=True)
    return preps, {v: r.get("raisons") for v, r in (rendus or {}).items()}, exc


def p19(racine):
    """P19 — LE RECUL EST CELUI DE L'ENVOI (décision de Jean-Luc du 18-12-2026 à 16h30, « 1 », « délai + 1 », même
    règle qu'A-1100) : dans un envoi de deux versions, l'une à délai 20 et l'autre « aucune », la porte recule la fin
    des achats de 21 séances pour LES DEUX (le `h_max` de la moulinette, `JOUER_LES_VERSIONS.delai_le_plus_long`) ;
    la même version « aucune » envoyée SEULE ne recule que d'une séance (le témoin qui doit différer : sans lui, une
    porte qui recule toujours de 21 passerait). Cas réel : SANOFI acheté le 2023-12-29, vendu le 2024-01-04 (mesure
    de l'expert du 18-12-2026), une vente hors examen d'une version « aucune » qui ne reculait que d'une séance.
    [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    f = dict(_vraie_fiche(racine), origine=MARQUE)     # IND-001-RETEST : horizon 20 séances
    f20 = dict(f, id=SOURCE + "-E01-0001", horizon="20")
    f0 = dict(f, id=SOURCE + "-E01-0002", horizon="aucune")
    preps, raisons, exc = _envoi_jusqu_au_regard(racine, [f20, f0])
    seul, raisons_s, exc_s = _envoi_jusqu_au_regard(racine, [f0])
    p20, p0, ps = preps.get(f20["id"]), preps.get(f0["id"]), seul.get(f0["id"])
    if exc or exc_s or not (p20 and p0 and ps):
        return False, "levée %r %r · préparations %r %r %r · raisons %r %r" % (
            exc, exc_s, bool(p20), bool(p0), bool(ps), str(raisons)[:200], str(raisons_s)[:120])
    jours = _jours_ouvres(dt.date(2000, 1, 3), dt.date(2026, 11, 11))     # les séances des cours remplacés
    recul = {k: len([d for d in jours if p["periode"][1] < d <= "2023-12-29"]) for k, p in
             (("20", p20), ("aucune", p0), ("aucune seule", ps))}
    ok = (p0["h"] is JF.JS.HORIZON_AUCUNE and p20["h"] == 20 and p0["periode"] == p20["periode"]
          and recul == {"20": 21, "aucune": 21, "aucune seule": 1}
          and "21 séance(s)" in p0["recul_des_achats"] and "délai 20 + 1" in p0["recul_des_achats"])
    return ok, ("envoi 20 + aucune : fin des achats %s / %s · reculs mesurés %r · « aucune » : %s · « aucune » seule : "
                "fin %s" % (p20["periode"][1], p0["periode"][1], recul, p0["recul_des_achats"][:110],
                            ps["periode"][1]))


def _vente_a_la_fin_de_l_examen(racine):
    """Le cas de P20 et P21 : la VRAIE préparation de la porte (`_preparer_le_jeu`) d'une version « aucune », « sans
    stop », sur des cours fabriqués (AI, 2024-01-02 → 2026-12-09, ouverture 100, plus haut 101, clôture 100,5, jamais
    l'objectif) et des années d'examen 2024-01-02 → 2024-12-31 ; puis la VRAIE entrée du juge achetée le 2024-12-18.
    ①P20, P21 ②p20, p21 ③racine ④— ⑤(JF, JS, fiche, prep ou None, opération ou raison du refus, frais du barème)
    ⑥remplacer les lecteurs, préparer, jouer une entrée ⑦euros ⑧un seul cas pour les deux épreuves ⑨— ⑩écrit puis
    efface une chaîne ⑪rend. [rend: 6] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    JS = JF.JS
    f = dict(_vraie_fiche(racine), origine=MARQUE, id=SOURCE + "-E01-0004", horizon="aucune", sl="sans stop")
    jours = _jours_ouvres(dt.date(2024, 1, 2), dt.date(2026, 12, 9))

    def lire(racine_, fichier, mnemo, jusqu_au=None):
        return ({"AI": [{"date": d, "open": 100.0, "high": 101.0, "low": 99.0, "close": 100.5, "volume": 1000}
                        for d in jours]}, {"seances": jours})
    ch = _chaine(maitre=False)
    try:
        _lus, rempl = _lecteurs_remplaces(JF, ch)
        rempl = [x for x in rempl if x[1] not in ("lire_par_le_lecteur", "valeurs_jouees")] + [
            (JS, "lire_par_le_lecteur", lire), (JS, "valeurs_jouees", lambda *a, **k: (["AI"], []))]
        with _remplacer(*rempl):
            prep, rp = JF._preparer_le_jeu(racine, f, (dt.date(2024, 1, 2), dt.date(2024, 12, 31)))
    finally:
        shutil.rmtree(ch, ignore_errors=True)
    if prep is None:
        return JF, JS, f, None, "préparation refusée : %r" % rp[:200], None
    mod = JS.charger_module(JS.trouver(racine, "MODULE_POSITIONS.py"), "pos_p20")
    prep = dict(prep, mod_pos=mod)
    serie = prep["cours"]["AI"]
    j = [b["date"] for b in serie].index("2024-12-18")
    op = JS.jouer_une_entree("AI", serie, j, prep["tp"], prep["sl"], prep["h"], mod, prep["lecture"], None, None,
                             seances=prep["lecture"]["seances"])
    op = dict(op, valeur="AI")
    attendu = mod.frais_aller_retour(1000, 100.0, 100.5, "AI", "2024-12-18", "2024-12-31",
                                     JS.bareme_des_verdicts(None, mod))["total"]
    return JF, JS, f, prep, op, attendu


def p20(racine):
    """P20 — UNE POSITION ENCORE OUVERTE À LA FIN DES ANNÉES D'EXAMEN EST VENDUE À LA CLÔTURE DE LA DERNIÈRE SÉANCE,
    FRAIS COMPRIS, ET LE VERDICT LE DIT. Décision de Jean-Luc du 18-12-2026 à 19h07, mot pour mot : « Ok, fais le 1,
    mais tu mets tout les explications en autoportant partout où c'est nécessaire. » — le « 1 » répondait à : « La
    stratégie détient encore une action quand la période de test se termine. 1. Vendre au dernier cours de la période,
    frais compris, et l'écrire dans le verdict. »
    Le cas : une version « aucune » (aucune durée maximale), « sans stop », objectif +4 %, achetée le 2024-12-18 sur
    des cours fabriqués qui ne touchent jamais l'objectif (ouverture 100, plus haut 101, clôture 100,5), années
    d'examen 2024-01-02 → 2024-12-31 (hors de la fenêtre du regard unique 2000-2023 : aucun reçu n'est exigé), cours
    lus jusqu'au 2026-12-09. Ce qui est vérifié, dans l'ordre :
    ① la VRAIE préparation de la porte (`_preparer_le_jeu`) rend des cours qui s'arrêtent au 2024-12-31 (le sabotage
       S23 retire cette coupure : les cours vont jusqu'en 2026 et P20 rougit) ;
    ② la VRAIE entrée du juge (`JUGE_DES_STRATEGIES.jouer_une_entree`, celle que `jouer` appelle à chaque signal) sur
       ces cours vend le 2024-12-31 à la clôture (100,5), motif FIN_DES_DONNEES, et ses frais sont exactement ceux du
       barème des verdicts (`MODULE_POSITIONS.frais_aller_retour`, 1 000 titres, 100 → 100,5) — le taux fixe
       FRAIS_TAUX n'existe plus depuis le 29-10-2026 (A-550) : les frais se lisent dans ce barème ;
    ③ `positions_soldees_a_la_fin_de_l_examen` compte 1 position, et la phrase du verdict
       (`lignes_de_la_fin_de_l_examen`) dit « 1 position(s) encore ouverte(s) … (2024-12-31) … frais compris » ;
       le recul de la fin des achats y figure aussi (défaut B1 du superviseur du 18-12-2026).
    [rend: 2] [sort: non]"""
    JF, JS, f, prep, op, attendu = _vente_a_la_fin_de_l_examen(racine)
    if prep is None:
        return False, op
    serie = prep["cours"]["AI"]
    soldees = JF.positions_soldees_a_la_fin_de_l_examen([op], prep)
    jeu = {"recul_des_achats": prep["recul_des_achats"], "annees_d_examen": prep["annees_d_examen"],
           "soldees_a_la_fin_de_l_examen": len(soldees)}
    lignes = JF.lignes_de_la_fin_de_l_examen(jeu)
    ok = serie[-1]["date"] == "2024-12-31" and op["date_sortie"] == "2024-12-31" and op["px"] == 100.5 \
        and op["motif"] == _module(racine, "COMMUN").MOTIF_FIN_DES_DONNEES \
        and abs(op["frais"] - attendu) < 1e-9 and len(soldees) == 1 \
        and len(lignes) == 2 and lignes[0].startswith("FIN DES ACHATS RECULÉE") \
        and "1 position(s) encore ouverte(s)" in lignes[1] and "(2024-12-31)" in lignes[1] \
        and "frais compris" in lignes[1]
    return ok, ("cours coupés au %s · vente %s à %s, motif %s, frais %.2f (barème %.2f) · soldées %d · verdict : %s"
                % (serie[-1]["date"], op["date_sortie"], op["px"], op["motif"], op["frais"], attendu, len(soldees),
                   " | ".join(x[:70] for x in lignes)))


def p21(racine):
    """P21 — « L'ÉCRIRE DANS LE VERDICT », PROUVÉ PAR LE VRAI CHEMIN (D1 du superviseur R-759 du 18-12-2026 : P20
    appelle le compte et la phrase à la main ; remplacer le compte par `soldees = None` dans
    `_jouer_les_annees_d_examen` la laissait VERTE). Décision de Jean-Luc du 18-12-2026 à 19h07, le « 1 » : « Vendre au
    dernier cours de la période, frais compris, et l'écrire dans le verdict. »
    Le cas de P20 (version « aucune », achetée le 2024-12-18, examen jusqu'au 2024-12-31, cours lus jusqu'en 2026),
    puis, dans l'ordre :
    ① le VRAI `_jouer_les_annees_d_examen` sur la VRAIE préparation, seul `JUGE_DES_STRATEGIES.jouer` remplacé (il rend
       l'opération de la vraie entrée du juge, comme P12 de l'épreuve du test du pire) : le jeu compte 1 position
       soldée (sabotage S24 : `soldees = None` → la case est vide et P21 rougit) ;
    ② le VRAI `_rendre` sur ce jeu (seuls la grille et les affichages remplacés, `_rendre_reel`) : le verdict porte
       la phrase « POSITIONS SOLDÉES À LA FIN DE L'EXAMEN : 1 position(s) … (2024-12-31) … frais compris »
       (sabotage S25 : les phrases retirées de `_rendre` → P21 rougit) ;
    ③ une préparation privée de ses années d'examen LÈVE ValueError au lieu de taire la phrase (D2 du superviseur ;
       sabotage S26 : l'ancienne garde `return None` remise → P21 rougit).
    [rend: 2] [sort: non]"""
    JF, JS, f, prep, op, _attendu = _vente_a_la_fin_de_l_examen(racine)
    if prep is None:
        return False, op
    with _remplacer((JS, "jouer", lambda *a, **k: ([op], []))):
        jeu, raison = JF._jouer_les_annees_d_examen(f, prep, ("racine", "regard"))
    if jeu is None:
        return False, "jeu refusé : %r" % raison
    r = _rendre_reel(JF, {"table": {}, "lu": {}, "raisons": {}, "jeu": jeu})
    lignes = r.get("lignes_de_la_fin_de_l_examen") or []
    phrase = [x for x in lignes if x.startswith("POSITIONS SOLDÉES À LA FIN DE L'EXAMEN")]
    sans_examen = dict(prep)
    del sans_examen["annees_d_examen"]
    try:
        JF.positions_soldees_a_la_fin_de_l_examen([op], sans_examen)
        leve = "aucune levée"
    except ValueError as e:
        leve = "ValueError : %s" % e
    # petit défaut 8 du superviseur R-759 du 18-12-2026 (22h55) : la phrase est comparée EN ENTIER, à un texte écrit
    # ICI, indépendamment de `TEXTE_DES_POSITIONS_SOLDEES` (un ajout trompeur glissé dans la constante — sabotage S29 —
    # resterait vert si l'attendu était fabriqué par la même constante). Des morceaux laissaient passer un ajout.
    attendue = ("POSITIONS SOLDÉES À LA FIN DE L'EXAMEN : 1 position(s) encore ouverte(s) à la dernière séance des "
                "années d'examen (2024-12-31) a/ont été vendue(s) à la clôture de cette séance, frais compris, et "
                "comptée(s) dans toutes les mesures comme une vente ordinaire ; les séances d'après ne sont pas jouées "
                "(leurs cours sont lus pour vérifier la couverture, puis écartés avant le jeu). Décision de Jean-Luc du "
                "18-12-2026 à 19h07 (« 1 ») : « Vendre au dernier cours de la période, frais compris, et l'écrire dans "
                "le verdict ».")
    ok = (jeu.get("soldees_a_la_fin_de_l_examen") == 1 and phrase == [attendue]
          and leve.startswith("ValueError") and "annees_d_examen" in leve)
    return ok, "jeu : soldées %r · verdict : %s · sans années d'examen : %s" % (
        jeu.get("soldees_a_la_fin_de_l_examen"), " | ".join(x[:90] for x in phrase) or "AUCUNE PHRASE", leve[:90])


CAS = (("P1", p1), ("P2", p2), ("P3", p3), ("P4", p4), ("P5", p5), ("P6", p6), ("P7", p7), ("P8", p8),
       ("P9", p9), ("P10", p10), ("P11", p11), ("P12", p12), ("P13", p13), ("P14", p14),
       ("P15", p15), ("P16", p16), ("P17", p17), ("P18", p18), ("P19", p19), ("P20", p20),
       ("P21", p21), ("P22", p22))
LONGS = {"P9": 300}     # délai d'un cas, en secondes, s'il n'est pas le délai commun de 120 s

J1 = "programmes/JUGER_UNE_FICHE.py"
SABOTAGES = (   # (nom, fichier, texte avant, texte après, cas qui doit rougir)
    ("S1_lecture_stricte_du_stop", J1,
     '        tp, sl = JS.seuil_de_la_fiche_ou_aucun(fiche, "tp"), JS.seuil_de_la_fiche_ou_aucun(fiche, "sl")\n',
     '        tp, sl = JS.seuil_de_la_fiche(fiche, "tp"), JS.seuil_de_la_fiche(fiche, "sl")\n', "P1"),
    ("S2_le_jeu_relit_strict", J1,
     '"mod_pos": prep["mod_pos"], "tp": prep["tp"], "sl": prep["sl"],',
     '"mod_pos": prep["mod_pos"], "tp": prep["tp"], "sl": JS.seuil_de_la_fiche(fiche, "sl"),', "P2"),
    ("S3_point_mort_sans_stop", J1,
     '        if ops and JS.texte_point_mort_absent(jeu["tp"], jeu["sl"]):\n', '        if False:\n', "P3"),
    ("S4_reglages_lus_apres_le_regard", J1,
     '    if prep is None:\n        raisons["preparation_du_jeu"]',
     '    if False:\n        raisons["preparation_du_jeu"]', "P4"),
    ("S5_echec_tu", J1,
     '    print(ligne, file=sys.stderr, flush=True)\n    e.add_note(ligne)\n', '    pass\n', "P5"),
    ("S6_inscription_masque_la_cause", J1,
     '    except Exception as e2:     # la cause première', '    except ZeroDivisionError as e2:     # la cause première',
     "P6"),
    ("S7_envoi_ancien_except", J1,
     # recalé le 10-12-2026 : l'inscription des verdicts est entrée dans le filet (superviseur R-759, point 2 (b))
     'rendus[v]) for v in canons}\n    except BaseException as e:\n'
     '        _echec_apres_le_regard(racine, nom, e)',
     'rendus[v]) for v in canons}\n    except BaseException as e:\n'
     '        TR.inscrire_le_resultat(racine, nom, echec="%s: %s" % (type(e).__name__, e))', "P7"),
    ("S8_porte_remise_sur_le_maitre", J1,
     '    f_cours, r_cours = _cours_de_la_porte(racine, fiche)\n',
     '    f_cours, r_cours = os.path.relpath(JS.fichiers_de_cours(racine)[0], racine), ""\n', "P8"),
    ("S9_couverture_non_controlee", J1,
     '        if refus or not dedans:\n', '        if False:\n', "P10"),
    ("S10_temoin_des_cours_non_garde", J1,
     '            if vu != attendu:\n', '            if False:\n', "P8"),
    ("S11_hors_chaine_choisit_le_maitre", J1,
     '            return None, REFUS_HORS_CHAINE\n',
     '            return os.path.relpath(JS.fichiers_de_cours(racine)[0], racine), ""\n', "P8"),
    ("S12_jeu_none_tu", J1,
     '        raise RegardSansVerdict("le jeu des années d\'examen n\'a rien rendu après le regard : %s" % r_jeu)\n',
     '        return raisons.update(jeu=r_jeu)\n', "P11"),
    # S13 RECIBLÉ le 10-12-2026 (A-1377 ②) : le verdict d'une version sans opération retiré de `_rendre` ; S19 : la
    # zéro opération remise en échec de tout l'envoi (le geste d'avant A-1377)
    ("S13_zero_operation_tue", J1,
     '    if etat.get("aucune_operation"):\n        # A-1377', '    if False:\n        # A-1377', "P12"),
    ("S19_zero_operation_fait_tomber_l_envoi", J1,
     '        raisons["jeu"] = texte\n', '        raise RegardSansVerdict(texte)\n', "P16"),
    # A-1376 (10-12-2026) : la liste de noms admise à l'examen ; la garde M de la composition laissée après le regard
    ("S14_liste_de_noms_admise", J1, '    if not composition:\n', '    if False:\n', "P13"),
    ("S15_garde_m_apres_le_regard", J1, '    if _refus_m:\n', '    if False:\n', "P13"),
    # A-1504 ⑦ (17-12-2026) : le contrôle des frais retiré d'avant le regard → le regard est consommé (P17). P9 (vraies
    # données) n'est pas visé : la copie des sabotages n'emporte pas donnees/sources_indice/ (mesuré le 17-12-2026)
    ("S20_frais_apres_le_regard", J1, '    if r_frais:\n        return None, r_frais\n',
     '    if False:\n        return None, r_frais\n', "P17"),
    # décision de Jean-Luc du 18-12-2026 à 16h30 (A-1100 appliquée à la porte) : sans le recul, un achat du dernier
    # jour d'examen revend après, et la garde `_seances_hors_examen` le compte (le blocage revient) → P18 rougit
    ("S21_fin_des_achats_non_reculee", J1,
     '        periode_jouee, r_recul = fin_des_achats_reculee(cours, univ, periode, delai)\n',
     '        periode_jouee, r_recul = periode, ""\n', "P18"),
    # décision de Jean-Luc du 18-12-2026 à 16h30 (« délai + 1 », même règle qu'A-1100) : le délai PROPRE de chaque
    # version remis à la place de celui de l'envoi → la version « aucune » d'un envoi à 20 ne recule que d'une séance
    ("S22_delai_propre_a_la_version", J1,
     '        delai = reglages["h"] if delai_de_l_envoi is None else JV.delai_le_plus_long([reglages["h"], '
     'delai_de_l_envoi])\n',
     '        delai = reglages["h"]\n', "P19"),
    # décision de Jean-Luc du 18-12-2026 à 19h07 (« Vendre au dernier cours de la période, frais compris, et l'écrire
    # dans le verdict ») : sans la coupure des cours à la fin des années d'examen, une position encore ouverte n'est
    # pas vendue à la clôture de la dernière séance d'examen, mais des années plus tard → P20 rougit
    ("S23_cours_non_coupes_a_la_fin_de_l_examen", J1,
     "        cours = JV.cours_coupes_a(cours, periode[1])\n", "        pass\n", "P20"),
    # D1 du superviseur R-759 du 18-12-2026 : « l'écrire dans le verdict » éprouvé par le VRAI chemin (P21). S24 : le
    # compte retiré de `_jouer_les_annees_d_examen` (le sabotage du superviseur, qui laissait P20 verte) ; S25 : les
    # phrases retirées de `_rendre` ; S26 (D2) : l'ancienne garde qui rendait None en silence remise
    ("S24_compte_des_soldees_retire_du_jeu", J1,
     "    soldees = positions_soldees_a_la_fin_de_l_examen(ops, prep)\n", "    soldees = None\n", "P21"),
    # S27 : le compte remplacé par une liste vide (S24 mord par une levée, `len(None)` ; S27 mord par le NOMBRE dit)
    ("S27_compte_des_soldees_a_zero", J1,
     "    soldees = positions_soldees_a_la_fin_de_l_examen(ops, prep)\n", "    soldees = []\n", "P21"),
    ("S25_phrases_retirees_du_verdict", J1,
     '    r["lignes_de_la_fin_de_l_examen"] = lignes_de_la_fin_de_l_examen(jeu)\n',
     '    r["lignes_de_la_fin_de_l_examen"] = []\n', "P21"),
    # petit défaut 8 du superviseur R-759 du 18-12-2026 : un ajout trompeur glissé dans la phrase du verdict → P21 rougit
    ("S29_ajout_trompeur_dans_la_phrase", J1,
     "frais compris, et comptée(s) dans toutes les \"\n",
     "frais compris (aucune séance d'après n'est regardée), et comptée(s) dans toutes les \"\n", "P21"),
    ("S26_annees_d_examen_absentes_tues", J1,
     "    if not prep.get(\"annees_d_examen\"):\n        # D2 du superviseur",
     "    if not prep.get(\"annees_d_examen\"):\n        return None\n        # D2 du superviseur", "P21"),
    # superviseur R-759 du 10-12-2026 sur 4b7de7e17, point 2 : l'inscription remise hors du filet (b) ; la note d'issue
    # retirée (c) ; le préenregistrement sans sa note d'incertitude (c)
    ("S16_inscription_hors_du_filet", J1,
     "        rendus = {v: _inscrire_le_verdict(racine, etats[v], rendus[v]) for v in canons}\n    except BaseException as e:\n"
     "        _echec_apres_le_regard(racine, nom, e)     # inscrit ET dit en clair que le regard est dépensé sans verdict\n"
     "        raise\n",
     "    except BaseException as e:\n"
     "        _echec_apres_le_regard(racine, nom, e)     # inscrit ET dit en clair que le regard est dépensé sans verdict\n"
     "        raise\n    rendus = {v: _inscrire_le_verdict(racine, etats[v], rendus[v]) for v in canons}\n", "P14"),
    # A-1668 (28-12-2026) : un réglage impossible laissé passer → le regard serait dépensé pour un contrôle INCONNU → P22 rougit
    ("S30_reglage_impossible_laisse_passer", J1, "    if reglage is None:\n        return None, \"HISTORIQUE", "    if False:\n        return None, \"HISTORIQUE", "P22"),
    ("S17_aucune_note_d_issue", J1, "            e.add_note(NOTE_AUCUN_REGARD_INSCRIT)\n", "            pass\n", "P15"),
    ("S18_preenregistrement_sans_incertitude", J1, "        e.add_note(NOTE_REGARD_INCERTAIN)\n", "        pass\n",
     "P15"),
)


def main(argv):
    """Verdict. ① RÔLE — cas, puis sabotages. ⑤ SORTIE — 0, 1 ou 2. [rend: 1] [sort: non]"""
    if argv[1:2] == ["--un-cas"]:
        if len(argv) != 4 or argv[2] not in dict(CAS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        try:
            ok, d = dict(CAS)[argv[2]](os.path.abspath(argv[3]))
        except Exception as e:      # noqa: BLE001 — un cas qui lève est ROUGE, avec sa cause
            ok, d = False, "a levé %s: %s" % (type(e).__name__, e)
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", argv[2], d[:500]))
        return 0 if ok else 1
    pos = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--saboter"} or not os.path.isdir(os.path.join(pos[0], "programmes")):
        print(__doc__.split("LE SENS")[0])
        return 2
    racine = os.path.abspath(pos[0])
    rouge = False
    for nom, _f in CAS:
        p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", nom, racine],
                           capture_output=True, text=True, timeout=LONGS.get(nom, 120))
        rouge |= p.returncode != 0
        print(p.stdout.strip()[-600:] or ("ROUGE %s : aucune sortie — %s" % (nom, p.stderr.strip()[-300:])))
    if rouge or "--saboter" not in opts:
        print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert"))
        return 1 if rouge else 0
    travail = tempfile.mkdtemp(prefix="porte_sans_stop_sab_")

    def copier(sab):
        """La copie d'un sabotage : programmes/, donnees/ (le maître compris : `fichiers_de_cours` l'exige, A-442) et
        gouvernance/. [rend: 0] [sort: non]"""
        shutil.copytree(os.path.join(racine, "programmes"), os.path.join(sab, "programmes"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        for d in ("donnees", "gouvernance"):
            shutil.copytree(os.path.join(racine, d), os.path.join(sab, d),
                            ignore=shutil.ignore_patterns("sources_indice", "historique*", "types_de_marche",
                                                          "cac40_ohlcv.csv"))
    try:
        # LA COPIE TÉMOIN, SANS SABOTAGE : chaque cas visé doit y être VERT, sinon un sabotage « mord » pour une autre
        # raison que lui (premier jet du 10-12-2026 : le maître manquait à la copie, P8 et P10 y rougissaient seuls)
        temoin = os.path.join(travail, "copie_temoin")
        copier(temoin)
        for vise in sorted({x[4] for x in SABOTAGES}):
            p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", vise, temoin],
                               capture_output=True, text=True, timeout=LONGS.get(vise, 120))
            if p.returncode != 0:
                rouge = True
                print("COPIE TÉMOIN ROUGE %s : %s" % (vise, (p.stdout.strip() or p.stderr.strip())[-260:]))
        shutil.rmtree(temoin, ignore_errors=True)
        print("COPIE TÉMOIN : %s" % ("ROUGE — les sabotages ne prouvent rien" if rouge else "chaque cas visé est vert"))
        for nom, prog, avant, apres, vise in SABOTAGES:
            sab = os.path.join(travail, nom)
            copier(sab)
            f = os.path.join(sab, prog)
            texte = open(f, encoding="utf-8").read()
            if texte.count(avant) != 1:
                print("NON APPLICABLE %s (%d occurrences)" % (nom, texte.count(avant)))
                rouge = True
                continue
            open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
            p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", vise, sab],
                               capture_output=True, text=True, timeout=120)
            mord = p.returncode == 1
            rouge |= not mord
            print("%s %-34s vise %s · %s" % ("MORD       " if mord else "NE MORD PAS", nom, vise,
                                             p.stdout.strip()[-260:]))
            shutil.rmtree(sab, ignore_errors=True)
    finally:
        shutil.rmtree(travail, ignore_errors=True)
    print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert, chaque sabotage mord"))
    return 1 if rouge else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
