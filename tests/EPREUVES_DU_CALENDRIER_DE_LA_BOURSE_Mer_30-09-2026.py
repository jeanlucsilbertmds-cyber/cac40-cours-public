#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_CALENDRIER_DE_LA_BOURSE — Mer 30-09-2026 (Paris)
Rôle : prouver que programmes/CALENDRIER_DE_LA_BOURSE.py répond juste, SUR DES RÉPONSES ÉCRITES À LA MAIN, et que
chaque épreuve a des dents.
Quand l'appeler : avant toute livraison qui touche programmes/CALENDRIER_DE_LA_BOURSE.py ou
donnees/CALENDRIER_EURONEXT.csv (R-731).

À QUOI ÇA SERT. Le message du soir de Jean-Luc demande à ce module quelle séance il attend. La relecture indépendante
du 30-09-2026 a montré que les épreuves du message calculaient leurs dates AVEC ce module : un module faux rendait les
épreuves fausses avec lui (le week-end non sauté restait vert). Ici, chaque réponse attendue est écrite à la main,
à des dates fixes, sur le vrai fichier du dépôt : rien ne dépend du jour où l'on lance les épreuves.

LES ÉPREUVES :
C1 le vrai fichier se lit : couvert depuis le 01-01-2026 et au moins jusqu'au 31-12-2027 ; fermetures de 2026 exactement
   01-01, 03-04, 06-04, 01-05, 25-12 (texte des boucles, relevé le 08-09-2026 sur la page officielle d'Euronext) ; de
   2027 exactement 01-01, 26-03, 29-03 (même page, relevé le 24-12-2026). Une année ajoutée plus tard ne fait pas rougir ;
C1b les fermetures de CHAQUE année couverte sont exactement celles de la règle d'Euronext à Paris, calculée ici : 1er janvier,
   vendredi saint, lundi de Pâques, 1er mai, 25 et 26 décembre, quand ils tombent en semaine. Une année ajoutée à moitié
   rougit (réserve R1 du superviseur, 24-12-2026 : « de 2 à 6 fermetures » laissait passer 2028 sans son 26 décembre, un
   mardi). Seules les années couvertes par le fichier sont jugées. Si Euronext change sa règle, C1b rougit : trancher sur
   sa page officielle ;
C2 jour de bourse ou non, sur des dates écrites à la main (samedi, dimanche, 24-12, 25-12, 31-12, 01-05, un mardi ; en
   2027 : 01-01, 26-03 et 29-03 non, 04-01, 06-05, 17-05, 24-12 et 31-12 oui) ;
C3 dernier jour de bourse (un dimanche → le vendredi ; le 26-12 → le 24-12 ; le lundi de Pâques → le jeudi d'avant ; le
   dimanche 03-01-2027 → le 31-12-2026, à cheval sur deux années) ;
C4 jours de bourse de retard (du jeudi 24-09 au mercredi 30-09 : 4, et non 6 jours du calendrier) ;
C5 hors couverture : le lendemain de la borne haute, lue dans le fichier sans le module, et le 31-12-2025 lèvent
   HorsCalendrier, et la borne haute elle-même répond (jusqu'au 24-12-2026, le 01-01-2027 y était écrit en dur, A-1648) ;
C6 les refus de lire() : en-tête faux, état inconnu, date « 20260501 », « 2026-W18-5 » ou « 2026-02-30 », deux bornes
   basses, borne haute absente, bornes inversées, un jour écrit deux fois, une fermeture hors bornes, une fermeture un
   samedi ou un dimanche, une fermeture avant la borne basse, une colonne de trop, fichier absent ;
C7 les tolérances de lire() : marque d'ordre d'octets d'Excel, ligne vide, bornes écrites dans l'autre ordre ;
C8 lancé seul : code 0 et le compte des fermetures du fichier, lu sans le module, sur le dépôt ; code 1 sans calendrier.
LES SABOTAGES : K1 week-end non sauté · K2 fermetures ignorées · K3 jours du calendrier comptés · K4 couverture non
contrôlée · K5 état non contrôlé · K6 en-tête non contrôlé · K8 samedi jour de bourse · K9 forme de date non exigée ·
K10 doublon toléré · K11 fermeture hors bornes tolérée · K12 fermeture un week-end tolérée · K13 marque d'Excel
refusée · K14 bornes non comptées · K15 dernier jour décalé d'un jour · K16 lancé seul, code 0 toujours · K17 retard
compté avec le jour de départ · K18 demi-séance prise pour une fermeture · K19 fermeture un dimanche tolérée · K20
fermeture avant la borne basse tolérée · K21 couverture prolongée d'un jour · K22 couverture arrêtée un jour trop tôt. Puis C1b, par le
calendrier et non par le module : une année de plus, juste (A0, rien ne rougit), sans son vendredi saint (A1), à Pâques
décalé d'une semaine (A2), avec une fermeture inventée (A3), sans aucun jour (A4) : C1b rougit, et elle seule.

USAGE : python3 tests/EPREUVES_DU_CALENDRIER_DE_LA_BOURSE_Mer_30-09-2026.py <racine du dépôt> [--saboter]
CODE : 0 si Z0 est vert et, avec --saboter, si chaque sabotage fait rougir au moins une épreuve ; 1 sinon ; 2 si un
sabotage ne s'applique plus.
"""
import csv, importlib.util, os, shutil, subprocess, sys, tempfile
from datetime import date, timedelta

_args = [a for a in sys.argv[1:] if not a.startswith("--")]
DEPOT = os.path.abspath(_args[0] if _args else ".")
MODULE = "programmes/CALENDRIER_DE_LA_BOURSE.py"
D = date.fromisoformat
SABOTAGES = {
    "Z0": [],
    "K1_week_end_non_saute": [('    return jour.weekday() < 5 and jour not in cal["fermes"]', '    return jour not in cal["fermes"]')],
    "K2_fermetures_ignorees": [('    return jour.weekday() < 5 and jour not in cal["fermes"]', '    return jour.weekday() < 5')],
    "K3_jours_du_calendrier": [("        n += est_jour_de_bourse(d, cal)\n", "        n += 1\n")],
    "K4_couverture_non_controlee": [('    if not (cal["depuis"] <= jour <= cal["jusqu_au"]):', "    if False:")],
    "K21_couverture_un_jour_de_trop": [('    if not (cal["depuis"] <= jour <= cal["jusqu_au"]):', '    if not (cal["depuis"] <= jour <= cal["jusqu_au"] + timedelta(days=1)):')],
    "K22_couverture_un_jour_trop_tot": [('    if not (cal["depuis"] <= jour <= cal["jusqu_au"]):', '    if not (cal["depuis"] <= jour < cal["jusqu_au"]):')],
    "K5_etat_non_controle": [("        if l[1] not in ETATS:", "        if False:")],
    "K6_entete_non_controle": [("    if not lignes or lignes[0] != list(contrats.CALENDRIER):", "    if not lignes:")],
    "K8_samedi_jour_de_bourse": [('jour.weekday() < 5 and jour not in', 'jour.weekday() < 6 and jour not in')],
    "K9_forme_de_date_libre": [('    if not re.fullmatch(r"\\d{4}-\\d{2}-\\d{2}", texte):\n        raise ValueError(texte)\n', "")],
    "K10_doublon_tolere": [("            if d in jours:\n", "            if False:\n")],
    "K11_hors_bornes_tolere": [("        if not depuis[0] <= d <= jusqu_au[0]:", "        if False:")],
    "K12_week_end_tolere": [("        if d.weekday() >= 5:\n", "        if False:\n")],
    "K13_marque_excel_refusee": [('open(os.path.join(racine, FICHIER), encoding="utf-8-sig"', 'open(os.path.join(racine, FICHIER), encoding="utf-8"')],
    "K14_bornes_non_comptees": [("    if len(depuis) != 1 or len(jusqu_au) != 1 or depuis[0] > jusqu_au[0]:", "    if not depuis or not jusqu_au:")],
    "K15_dernier_jour_decale": [("    d = jusqu_au_inclus\n", "    d = jusqu_au_inclus - timedelta(days=1)\n")],
    "K16_seul_code_0": [("        sys.exit(1)\n", "        sys.exit(0)\n")],
    "K17_retard_avec_depart": [("    n, d = 0, apres + timedelta(days=1)\n", "    n, d = 0, apres\n")],
    "K19_dimanche_tolere": [("        if d.weekday() >= 5:\n", "        if d.weekday() == 5:\n")],
    "K20_borne_basse_toleree": [("        if not depuis[0] <= d <= jusqu_au[0]:", "        if not d <= jusqu_au[0]:")],
    "K18_demi_seance_fermee": [('            if l[1] == "FERME":\n                fermes.add(d)\n', "            fermes.add(d)\n")],
}


def paques(an):
    """Rend le dimanche de Pâques de l'année `an`.

    ① RÔLE — Donner à C1b la seule fête mobile de la règle.
    ② CONTEXTE D'APPEL — `fermetures_de_la_regle`.
    ③ ENTRÉE — `an` : une année, entier.
    ④ CONDITIONS D'ENTRÉE — Calendrier grégorien.
    ⑤ SORTIE — UNE valeur : une date.
      [rend: 1]
    ⑥ TRAITEMENT — l'algorithme grégorien de Butcher.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Calculée ici, sans le module ni le fichier : le calendrier ne se juge pas lui-même.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    a, b, c = an % 19, an // 100, an % 100
    h = (19 * a + b - b // 4 - (b - (b + 8) // 25 + 1) // 3 + 15) % 30
    x = (32 + 2 * (b % 4) + 2 * (c // 4) - h - c % 4) % 7
    n = h + x - 7 * ((a + 11 * h + 22 * x) // 451) + 114
    return date(an, n // 31, n % 31 + 1)


def fermetures_de_la_regle(an):
    """Rend les jours de semaine où la Bourse de Paris ferme en `an`, selon la règle d'Euronext.

    ① RÔLE — L'attendu de C1b, pour toute année couverte, présente ou à venir.
    ② CONTEXTE D'APPEL — `epreuves`, une fois par année couverte.
    ③ ENTRÉE — `an` : une année, entier.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un ensemble de dates.
      [rend: 1]
    ⑥ TRAITEMENT — les six fêtes, moins celles d'un week-end.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — Le superviseur du 24-12-2026 a mesuré que cette règle retrouve exactement les jours de semaine sans
      indice CAC 40 de 2002 à 2025, et le fichier pour 2026 et 2027.
    ⑨ CE QUI CLOCHE — Avant 2002, la règle était autre (par exemple le 14-07-2000, fermé) : ne pas l'y appliquer. Une
      fermeture exceptionnelle ferait rougir C1b, à trancher alors sur la page officielle.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    p = paques(an)
    fetes = {date(an, 1, 1), p - timedelta(days=2), p + timedelta(days=1), date(an, 5, 1), date(an, 12, 25), date(an, 12, 26)}
    return {d for d in fetes if d.weekday() < 5}


ENTETE = "date,etat,source,citation,fichiers_cites"   # le contrat CALENDRIER depuis le 27-10-2026 (cinq colonnes)
B = ["2026-01-01,COUVERT_DEPUIS,e,,", "2026-12-31,COUVERT_JUSQU_AU,e,,"]


# LES SABOTAGES PROPRES À C1b : le module n'est pas touché, c'est le calendrier qui gagne une année, juste (A0) ou fausse.
# Chacun dit quelles fermetures de la règle il oublie, et lesquelles il invente. L'année suit la dernière couverte ; les
# fêtes visées sont celles qui tombent toujours en semaine : le vendredi saint et le lundi de Pâques.
ANNEE_DE_PLUS = {
    "A0_annee_de_plus_juste": lambda an: (set(), set()),
    "A1_vendredi_saint_oublie": lambda an: ({paques(an) - timedelta(days=2)}, set()),
    "A2_paques_decale": lambda an: ({paques(an) - timedelta(days=2), paques(an) + timedelta(days=1)},
                                    {paques(an) + timedelta(days=5), paques(an) + timedelta(days=8)}),
    "A3_fermeture_inventee": lambda an: (set(), {paques(an) + timedelta(days=50)}),
    "A4_aucun_jour": lambda an: (fermetures_de_la_regle(an), set()),
}


def annee_de_plus(racine, ecart):
    """Copie le vrai calendrier dans `racine`, y ajoute l'année qui suit la dernière couverte, et rend `racine`.

    ① RÔLE — Donner à C1b une année à venir, juste ou fausse, sans l'attendre (superviseur du 24-12-2026, A1).
    ② CONTEXTE D'APPEL — `main`, une fois par entrée d'ANNEE_DE_PLUS.
    ③ ENTRÉE — `racine` : un dossier à créer · `ecart` : une fonction de l'année, qui rend (oubliées, inventées).
    ④ CONDITIONS D'ENTRÉE — La dernière année couverte l'est jusqu'au 31 décembre.
    ⑤ SORTIE — UNE valeur : `racine`.
      [rend: 1]
    ⑥ TRAITEMENT — repousser la borne haute d'un an, écrire les fermetures de la règle moins les oubliées, plus les
      inventées.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — Un contrôle sans sabotage à lui peut être vidé sans que rien ne rougisse.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit dans `racine`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    with open(os.path.join(DEPOT, "donnees", "CALENDRIER_EURONEXT.csv"), encoding="utf-8-sig") as f:
        lignes = f.read().splitlines()
    i = next(k for k, l in enumerate(lignes) if ",COUVERT_JUSQU_AU," in l)
    an = int(lignes[i][:4]) + 1
    lignes[i] = "%d-12-31%s" % (an, lignes[i][10:])
    oubliees, inventees = ecart(an)
    return ecrire(racine, lignes + ["%s,FERME,e,," % d for d in sorted(fermetures_de_la_regle(an) - oubliees | inventees)])


def ecrire(d, lignes, bom=False):
    """Écrit un calendrier d'épreuve dans la racine `d` et rend cette racine.

    ① RÔLE — Fabriquer un fichier donné ligne à ligne, pour les refus et les tolérances de lire().
    ② CONTEXTE D'APPEL — `epreuves`, une fois par cas.
    ③ ENTRÉE — `d` : un dossier · `lignes` : les lignes, en-tête compris · `bom` : vrai pour ajouter la marque
      d'ordre d'octets qu'écrit Excel.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la racine `d`.
      [rend: 1]
    ⑥ TRAITEMENT — créer donnees/, écrire le fichier.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Chaque refus vise une faute de frappe réaliste.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit dans `d`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    os.makedirs(os.path.join(d, "donnees"), exist_ok=True)
    open(os.path.join(d, "donnees", "CALENDRIER_EURONEXT.csv"), "w", encoding="utf-8-sig" if bom else "utf-8").write(
        "\n".join(lignes) + "\n")
    return d


def leve(f, *a):
    """Rend le nom de l'erreur levée par f(*a), ou None si elle rend la main.

    ① RÔLE — Dire si un appel est refusé, et par quelle erreur.
    ② CONTEXTE D'APPEL — `epreuves`.
    ③ ENTRÉE — `f` : une fonction · `a` : ses arguments.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le nom de la classe de l'erreur, ou None.
      [rend: 1]
    ⑥ TRAITEMENT — appeler, attraper.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un refus se prouve par l'erreur, pas par le silence.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de `f`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        f(*a)
        return None
    except Exception as e:
        return type(e).__name__


def epreuves(mod_path, tmp, racine):
    """Joue les épreuves avec le module `mod_path` et rend la liste (nom, verdict).

    ① RÔLE — Les épreuves décrites en tête.
    ② CONTEXTE D'APPEL — `main`, une fois par sabotage.
    ③ ENTRÉE — `mod_path` : le module, saboté ou non, avec CONTRATS_DES_FICHIERS.py à côté · `tmp` : un dossier
      jetable · `racine` : celle qui porte le calendrier, le dépôt ou, pour une année fausse, une copie.
    ④ CONDITIONS D'ENTRÉE — `racine` porte donnees/CALENDRIER_EURONEXT.csv.
    ⑤ SORTIE — UNE valeur : la liste des couples (nom, vrai si verte).
      [rend: 1]
    ⑥ TRAITEMENT — importer le module, l'interroger sur le vrai fichier puis sur des fichiers fabriqués, le lancer
      seul.
    ⑦ UNITÉ — Des dates et des jours de bourse.
    ⑧ POURQUOI — Les réponses attendues sont écrites à la main : le module ne se juge pas lui-même.
    ⑨ CE QUI CLOCHE — Les réponses écrites à la main couvrent 2026 et 2027 ; une année ajoutée ensuite n'est tenue que
      par C1b, C5 et C8, qui lisent le fichier, jusqu'à ce qu'on y écrive ses jours.
    ⑩ EFFET — Écrit dans `tmp`, lance un processus.
    ⑪ TERMINAISON — Rend la main ; le lancement seul est borné à 60 secondes.
      [sort: non]
    """
    sp = importlib.util.spec_from_file_location("cal_%d" % id(tmp), mod_path)
    K = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(K)
    res = []
    # le vrai fichier relu ici SANS le module : la borne haute et les fermetures attendues suivent le fichier (A-1648)
    with open(os.path.join(racine, "donnees", "CALENDRIER_EURONEXT.csv"), encoding="utf-8-sig", newline="") as f:
        lignes = [(r["date"], r["etat"]) for r in csv.DictReader(f)]
    borne = max(D(d) for d, e in lignes if e == "COUVERT_JUSQU_AU")
    fermes = {D(d) for d, e in lignes if e == "FERME"}
    try:
        cal = K.lire(racine)
        de = lambda an: {d for d in cal["fermes"] if d.year == an}
        ok1 = (cal["depuis"] == D("2026-01-01") and cal["jusqu_au"] == borne >= D("2027-12-31") and de(2026) == {
            D("2026-01-01"), D("2026-04-03"), D("2026-04-06"), D("2026-05-01"), D("2026-12-25")}
            and de(2027) == {D("2027-01-01"), D("2027-03-26"), D("2027-03-29")})
        ok1b = all(de(an) == fermetures_de_la_regle(an) for an in range(cal["depuis"].year, cal["jusqu_au"].year + 1))
    except Exception:
        cal, ok1, ok1b = None, False, False
    res.append(("C1 le vrai fichier : bornes, les cinq fermetures de 2026 et les trois de 2027", ok1))
    res.append(("C1b chaque année couverte a exactement les fermetures de la règle", ok1b))
    if cal is None:
        return res + [("C2-C5 sans calendrier lisible", False)]
    q = lambda x: K.est_jour_de_bourse(D(x), cal)
    try:
        ok2 = (q("2026-10-03"), q("2026-10-04"), q("2026-12-24"), q("2026-12-25"), q("2026-12-31"), q("2026-05-01"),
               q("2026-04-07"), q("2026-09-30")) == (False, False, True, False, True, False, True, True)
        ok2 = ok2 and (q("2027-01-01"), q("2027-03-26"), q("2027-03-29"), q("2027-01-04"), q("2027-05-06"), q("2027-05-17"),
                       q("2027-12-24"), q("2027-12-31")) == (False, False, False, True, True, True, True, True)
    except Exception:
        ok2 = False
    res.append(("C2 jour de bourse : sam, dim non ; 24-12, 31-12 oui ; 25-12, 01-05 non ; un mardi oui", ok2))
    dj = lambda x: K.dernier_jour_de_bourse(D(x), cal).isoformat()
    try:
        ok3 = (dj("2026-10-04"), dj("2026-12-26"), dj("2026-04-06"), dj("2026-05-01"), dj("2026-09-30")) == (
            "2026-10-02", "2026-12-24", "2026-04-02", "2026-04-30", "2026-09-30") and (
            dj("2027-01-03"), dj("2027-01-04"), dj("2027-03-29")) == ("2026-12-31", "2027-01-04", "2027-03-25")
    except Exception:
        ok3 = False
    res.append(("C3 dernier jour de bourse : dim→ven, 26-12→24-12, lundi de Pâques→jeudi, 01-05→30-04", ok3))
    ja = lambda a, b: K.jours_de_bourse_apres(D(a), D(b), cal)
    try:
        ok4 = (ja("2026-09-24", "2026-09-30"), ja("2026-04-02", "2026-04-07"), ja("2026-12-23", "2026-12-28"),
               ja("2026-09-30", "2026-10-01"), ja("2026-09-30", "2026-09-30"), ja("2026-12-31", "2027-01-04")
               ) == (4, 1, 2, 1, 0, 1)
    except Exception:
        ok4 = False
    res.append(("C4 retard en jours de bourse : 24-09→30-09 = 4 ; Pâques = 1 ; Noël = 2", ok4))
    res.append(("C5 hors couverture : le lendemain de la borne haute et le 31-12-2025 lèvent HorsCalendrier, la borne non",
                leve(K.est_jour_de_bourse, borne + timedelta(days=1), cal) == "HorsCalendrier"
                and leve(K.est_jour_de_bourse, borne, cal) is None
                and leve(K.est_jour_de_bourse, D("2025-12-31"), cal) == "HorsCalendrier"))
    n = iter(range(100))
    dos = lambda: os.path.join(tmp, "c%d" % next(n))
    refus = {
        "en-tête faux": [ENTETE + "s"] + B,
        "état inconnu": [ENTETE] + B + ["2026-05-01,OUVERT,e,,"],
        "date 20260501": [ENTETE] + B + ["20260501,FERME,e,,"],
        "date 2026-W18-5": [ENTETE] + B + ["2026-W18-5,FERME,e,,"],
        "date 2026-02-30": [ENTETE] + B + ["2026-02-30,FERME,e,,"],
        "deux bornes basses": [ENTETE] + B + ["2026-02-01,COUVERT_DEPUIS,e,,"],
        "borne haute absente": [ENTETE, B[0]],
        "bornes inversées": [ENTETE, "2026-12-31,COUVERT_DEPUIS,e,,", "2026-01-01,COUVERT_JUSQU_AU,e,,"],
        "un jour FERME et DEMI_SEANCE": [ENTETE] + B + ["2026-12-24,FERME,e,,", "2026-12-24,DEMI_SEANCE,e,,"],
        "un jour FERME deux fois": [ENTETE] + B + ["2026-12-25,FERME,e,,", "2026-12-25,FERME,e,,"],
        "fermeture hors bornes": [ENTETE] + B + ["2027-01-01,FERME,e,,"],
        "fermeture un samedi": [ENTETE] + B + ["2026-10-03,FERME,e,,"],
        "fermeture un dimanche": [ENTETE] + B + ["2026-10-04,FERME,e,,"],
        "fermeture avant la borne basse": [ENTETE] + B + ["2025-12-25,FERME,e,,"],
        "une colonne de trop": [ENTETE] + B + ["2026-05-01,FERME,e,,,x"],
    }
    rates = [k for k, L in refus.items() if leve(K.lire, ecrire(dos(), L)) != "ValueError"]
    vide = dos(); os.makedirs(vide)
    if leve(K.lire, vide) != "FileNotFoundError":
        rates.append("fichier absent")
    res.append(("C6 refus de lire()" + (" — acceptés à tort : " + ", ".join(rates) if rates else ""), not rates))
    try:
        c1 = K.lire(ecrire(dos(), [ENTETE] + B + ["", "2026-05-01,FERME,e,,"], bom=True))
        c2 = K.lire(ecrire(dos(), [ENTETE, B[1], "2026-05-01,FERME,e,,", B[0]]))
        ok7 = c1["fermes"] == {D("2026-05-01")} and (c2["depuis"], c2["jusqu_au"]) == (D("2026-01-01"), D("2026-12-31"))
    except Exception:
        ok7 = False
    res.append(("C7 tolérances : marque d'Excel, ligne vide, bornes dans l'autre ordre", ok7))
    p = subprocess.run([sys.executable, mod_path, racine], capture_output=True, text=True, timeout=60)
    p2 = subprocess.run([sys.executable, mod_path, vide], capture_output=True, text=True, timeout=60)
    # le code 0 n'est dû que si aujourd'hui est couvert ; hors du calendrier, le code 1 est la bonne réponse
    couvert = cal["depuis"] <= date.today() <= cal["jusqu_au"]
    res.append(("C8 lancé seul : code 0 et le compte des fermetures sur le dépôt ; code 1 sans calendrier",
                p.returncode == (0 if couvert else 1) and f" {len(fermes)} fermeture(s)" in p.stdout and p2.returncode == 1))
    return res


def main():
    """Joue les épreuves sans sabotage, puis chaque sabotage avec --saboter.

    ① RÔLE — Dire si les épreuves prouvent quelque chose.
    ② CONTEXTE D'APPEL — Le lancement du fichier.
    ③ ENTRÉE — La ligne de commande.
    ④ CONDITIONS D'ENTRÉE — La racine donnée porte le module, programmes/CONTRATS_DES_FICHIERS.py et le calendrier.
    ⑤ SORTIE — UNE valeur : le code de sortie.
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque cas : copier le module et le module des contrats, saboter, jouer, compter les rouges.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration (R-731).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Crée puis efface des dossiers jetables ; affiche un compte rendu.
    ⑪ TERMINAISON — Rend la main par son code.
      [sort: non]
    """
    src = open(os.path.join(DEPOT, MODULE), encoding="utf-8").read()
    choix = list(SABOTAGES) + list(ANNEE_DE_PLUS) if "--saboter" in sys.argv else ["Z0"]
    bon = True
    for sab in choix:
        tmp = tempfile.mkdtemp(prefix="calendrier_")
        try:
            t = src
            for a, b in SABOTAGES.get(sab, []):
                if t.count(a) != 1:
                    print(f"SABOTAGE {sab} INAPPLICABLE : ancre absente ou multiple")
                    return 2
                t = t.replace(a, b)
            mod = os.path.join(tmp, "CALENDRIER_DE_LA_BOURSE.py")
            open(mod, "w", encoding="utf-8").write(t)
            shutil.copy(os.path.join(DEPOT, "programmes", "CONTRATS_DES_FICHIERS.py"), tmp)
            racine = DEPOT if sab not in ANNEE_DE_PLUS else annee_de_plus(os.path.join(tmp, "racine"), ANNEE_DE_PLUS[sab])
            res = epreuves(mod, tmp, racine)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        rouges = [x for x, ok in res if not ok]
        print(f"== {sab} : {len(res) - len(rouges)} vertes, {len(rouges)} rouges")
        for x in rouges:
            print("     ROUGE " + x)
        if sab in ANNEE_DE_PLUS:
            juste = sab == "A0_annee_de_plus_juste"
            if [x.split()[0] for x in rouges] != ([] if juste else ["C1b"]):
                print("     ⚠ %s : attendu %s" % (sab, "aucun rouge" if juste else "C1b rouge, et elle seule"))
                bon = False
            continue
        if sab == "Z0" and rouges:
            bon = False
        if sab != "Z0" and not rouges:
            print(f"     ⚠ LE SABOTAGE {sab} NE FAIT RIEN ROUGIR : épreuve sans dents")
            bon = False
    print("VERDICT :", "tout est conforme" if bon else "NON CONFORME")
    return 0 if bon else 1


if __name__ == "__main__":
    sys.exit(main())
