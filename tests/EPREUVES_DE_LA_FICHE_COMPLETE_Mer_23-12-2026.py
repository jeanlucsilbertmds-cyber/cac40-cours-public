#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_FICHE_COMPLETE_Mer_23-12-2026.py — Mer 23-12-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Éprouve la FICHE COMPLÈTE d'une stratégie jouée, retenue ou non (complément d'A-787, demande de Jean-Luc
du 23-12-2026 à 19h10) : programmes/FAIRE_LA_FICHE_COMPLETE.py, son rangement au carnet
(programmes/TENIR_LE_CARNET_DES_RESULTATS.py) et son branchement (programmes/LANCER_UNE_STRATEGIE.py). Les chiffres
attendus sont ceux de la version FORCE-REL-252-E01-0862, calculés le 23-12-2026 par un autre script, hors circuit
(tableau FICHES_70 : 1 044 opérations, 62,547893 %, 172 456,96 €). Puis des SABOTAGES : chacun retire une ligne et doit
faire tomber le cas nommé.

USAGE
    python3 -B tests/EPREUVES_DE_LA_FICHE_COMPLETE_Mer_23-12-2026.py <source> [--sans-sabotages] [--seulement=S1,S2]

① RÔLE — Prouver que la fiche dit les bons chiffres, ne lit rien des années d'examen (R-505), et sort avec chaque verdict.
② CONTEXTE D'APPEL — À la main, ou par la certification.
③ ENTRÉE — `<source>` : la racine du dépôt éprouvé. Matière RÉELLE (R-732), tests/temoins/FICHE_VRAIES_* : les 1 044
  opérations de la version 0862 et leurs séances, sorties du vrai jeu le 23-12-2026 ; sept vraies lignes de résultats et
  leurs réglages.
④ CONDITIONS D'ENTRÉE — git ; les épreuves du carnet et du lanceur, dont le banc sert ici.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 un cas tombe ou un sabotage ne mord pas · 2 l'épreuve n'a pas pu tourner.
⑥ TRAITEMENT — les cas de CAS ; puis, par sabotage, une copie des programmes faite de liens, le programme visé changé, et le
  seul cas qu'il doit faire tomber.
⑦ UNITÉ — —
⑧ POURQUOI — R-731, R-732.
⑨ CE QUI CLOCHE — ① Le jeu lui-même n'est pas rejoué (une minute par version) : `JOUER_LES_VERSIONS.main` est remplacé par
  une doublure qui appelle les deux mêmes fonctions, dans le même ordre, avec les vraies opérations. Le vrai jeu a été
  lancé à la main le 23-12-2026. ② Le CCI de chaque signal vient du témoin, pas des cours. ③ Les chiffres de la fourchette
  selon le jour de départ (A-1669) sont prouvés par E11 des parcours, pas ici.
⑩ EFFET — Écrit dans un dossier temporaire, effacé à la fin.
⑪ TERMINAISON — Chaque lancement est borné à 120 s. [sort: oui — code]
"""
import ast
import contextlib
import csv
import hashlib
import importlib.util
import io
import os
import shutil
import sys
import tempfile
import types
from datetime import date, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
FICHE, CARNET, LANCEUR = "FAIRE_LA_FICHE_COMPLETE.py", "TENIR_LE_CARNET_DES_RESULTATS.py", "LANCER_UNE_STRATEGIE.py"
EPREUVE_DU_CARNET = os.path.join(ICI, "EPREUVES_DU_CARNET_DES_RESULTATS_Mer_23-12-2026.py")
VRAIES = os.path.join(ICI, "temoins", "FICHE_VRAIES_%s.csv")
SID, V862, ORIGINE = "FORCE-REL-252", "FORCE-REL-252-E01-0862", "FORCE-REL-252-E01-2026"
TRI_VRAI = os.path.join(ICI, "temoins", "SORTIE_DU_TRI_VRAIE_%s.txt")      # ce que le vrai tri a écrit (R-732)
FRONTIERE, DERNIERE = "2018-10-15", "2018-09-07"
# Colonne → (jetons illimités, un jeton), relevés dans la sortie du script hors circuit du 23-12-2026 à 19h19.
ATTENDU = {
    "operations": (1044, 90), "operations_par_mois": (4.657982, 0.401550), "jours_entre_deux_gains": (10.447167, 124.036364),
    "taux_reussite_pct": (62.547893, 61.111111), "taux_reussite_borne_basse_pct": (59.570954, 50.782268),
    "point_mort_constate_pct": (60.917722, 61.292841), "gain_moyen_eur": (165.188656, -17.358480),
    "gain_moyen_borne_basse_eur": (-129.36, -996.76), "gagnante_moyenne_eur": (3960.289572, 3697.231706),
    "perdante_moyenne_eur": (-6172.921057, -5854.571629), "gain_net_total_eur": (172456.956744, -1562.263206),
    "gain_net_par_an_eur": (9233.348498, -83.643600), "gain_net_par_an_borne_basse_eur": (-7230.677889, -4802.989314), "pire_creux_eur": (419399.668851, 61897.840069),
    "jours_du_pire_creux": (3067, 2011), "jours_plus_long_creux_rattrape": (855, 1407),
    "plus_longue_serie_de_pertes": (13, 4), "kelly": (0.0417, -0.0047), "sortino": (0.034886, -0.003854),
    "calmar": (0.022016, -0.001351), "sorties_objectif_pct": (51.819923, 47.777778), "sorties_stop_pct": (4.406130, 3.333333),
    "sorties_duree_pct": (43.773946, 48.888889), "sorties_autres_pct": (0, 0), "jours_pour_atteindre_l_objectif": (10, 8),
    "jours_pour_atteindre_l_objectif_moyenne": (10.859519, 10.511628), "jours_pour_atteindre_l_objectif_9_sur_10": (22, 22),
    "jours_de_garde": (22, 24), "jours_de_garde_moyenne": (17.242337, 17.633333), "positions_en_meme_temps": (16, 1)}


def charger(chemin, nom):
    """Charge un programme par son chemin. [rend: 1] ①–⑪ : outil ; exécute son code de tête ; rend la main. [sort: non]"""
    s = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def lire(quoi):
    """Rend les lignes d'un témoin réel. [rend: 1] ①–⑪ : outil ; lit ; rend la main. [sort: non]"""
    with open(VRAIES % quoi, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def operations():
    """Rend les vraies opérations, telles que le jeu les donne : « net » sans le glissement, 500 € trop haut, et le gain qui
    juge à côté. [rend: 1] ①–⑪ : outil ; un programme qui lirait « net » se verrait. [sort: non]"""
    return [dict(o, net=float(o["net"]) + 500, net_glissement_paye=float(o["net"]), cci=float(o["cci"]))
            for o in lire("OPERATIONS_" + V862)]


def calendrier():
    """Rend les vraies séances jusqu'au 07-09-2018, puis des jours ouvrés jusqu'à fin 2019. [rend: 1] ①–⑪ : outil ; il faut
    un « après la frontière » pour éprouver la coupe. [sort: non]"""
    s, j = [l["date"] for l in lire("SEANCES_" + V862)], date(2018, 9, 10)
    while j < date(2020, 1, 1):
        if j.weekday() < 5:
            s.append(j.isoformat())
        j += timedelta(1)
    return s


class Banc:
    """Une racine éprouvée et de quoi y faire une fiche. ①–⑪ : outil des cas. [rend: rien] [sort: non]"""

    def __init__(self, E, racine, dossier):
        """Charge le programme éprouvé. [rend: rien] ①–⑪ : `E` l'épreuve du carnet, `racine` la source ou sa copie sabotée,
        `dossier` absent ; rend la main. [sort: non]"""
        self.E, self.racine, self.prog, self.d = E, racine, os.path.join(racine, "programmes"), dossier
        os.makedirs(dossier)
        self.F = charger(os.path.join(self.prog, FICHE), "fiche_%s" % os.path.basename(dossier))

    def carnet(self):
        """Rend le banc de l'épreuve du carnet, sur les programmes éprouvés. [rend: 1] ①–⑪ : outil. [sort: non]"""
        return self.E.Banc(self.E.L, self.prog, os.path.join(self.d, "carnet"))

    def chaine(self, retenues=(), nom="chaine", change=None, vide=False):
        """Écrit une chaîne faite des vraies lignes ; rend son chemin. [rend: 1] ①–⑪ : outil ; `change` : refait chaque ligne
        de résultats ; `vide` : sans résultats ni tri ; écrit. [sort: non]"""
        ch, journal = os.path.join(self.d, nom), "etape,fichier,sha256,ecrit_le\n"
        for etape, f, o in (("1-decliner", "COMBINATOIRE_%s_E01.csv" % SID, None),
                            ("2-assembler", "RESULTATS_%s_E01.csv" % SID, None),
                            ("3-trier", "TRI_%s_E01.csv" % SID, "\n".join(("id_version",) + tuple(retenues)) + "\n"))[
                                :1 if vide else 3]:
            o = o.encode() if o else open(VRAIES % ("LIGNES_" + f[:-4]), "rb").read()
            if change and etape == "2-assembler":
                lignes, neuf = lire("LIGNES_" + f[:-4]), io.StringIO(newline="")
                w = csv.DictWriter(neuf, list(lignes[0]), lineterminator="\n")
                w.writeheader()
                w.writerows(map(change, lignes))
                o = neuf.getvalue().encode()
            os.makedirs(ch, exist_ok=True)
            with open(os.path.join(ch, f), "wb") as fh:
                fh.write(o)
            journal += "%s,%s,%s,2026-12-23 11h21:41\n" % (etape, f, hashlib.sha256(o).hexdigest())
        with open(os.path.join(ch, "JOURNAL_DE_LA_CHAINE.csv"), "w", encoding="utf-8") as fh:
            fh.write(journal)
        return ch

    def faire(self, ch, *options, ops=None, jeu=True, frontiere=FRONTIERE, creux=True):
        """Lance le programme éprouvé, le jeu remplacé par la doublure ; rend (code, sortie). [rend: 2]

        ①–⑪ : ① l'outil des cas de calcul · ② F1, F3, F4, F10 · ③ `ch`, les options, `ops` : ce que le jeu donne, `jeu` :
        faux, il rend 0 sans passer par la coupe, `frontiere` : celle que le jeu trouve, `creux` : faux, la baisse probable est
        tirée une fois et non 200 000 (4 s gagnées, pour les cas dont ce n'est pas l'objet : F9, F13) · ④ — · ⑤ DEUX valeurs · ⑥ la doublure appelle, dans l'ordre du vrai jeu, les
        fonctions que le programme a remplacées · ⑦ — · ⑧ — · ⑨ ⑨ de l'en-tête · ⑩ écrit la fiche · ⑪ rend la main.
        [sort: non]"""
        import JOUER_LES_VERSIONS as JV
        import MESURER_LES_INDICATEURS as MI
        import MODULE_JUGEMENT as MJ
        import MODULE_PARCOURS_A_UN_JETON as UJ
        ops = operations() if ops is None else ops
        cours = {}
        for o in ops:
            cours.setdefault(o["valeur"], []).append({"date": o["date_signal"], "cci": o["cci"]})
        J = UJ.MLI.charger_les_briques(self.racine)["JS"]
        vrais, indicateurs = (JV.main, J.charger_module), MI.mesurer_les_indicateurs

        def main():
            """La doublure du jeu. [rend: 1] ①–⑪ : voir `faire`. [sort: non]"""
            if jeu:
                JV.cours_coupes_a(cours, DERNIERE)
                JV.partie_de_reglage(MJ, ops, calendrier(), 25, frontiere)
            return 0

        JV.main = main
        J.charger_module = lambda f, nom: types.SimpleNamespace(
            _c5e10_cci=lambda serie: [b["cci"] for b in serie]) if nom == "c5_cci" else vrais[1](f, nom)
        if not creux:
            MI.mesurer_les_indicateurs = lambda *a, **k: indicateurs(*a, **dict(k, tirages_du_seuil=1))
        dit = io.StringIO()
        try:
            with contextlib.redirect_stdout(dit):
                code = self.F.main(["fiche", self.racine, ch, *options])
        finally:
            (JV.main, J.charger_module), MI.mesurer_les_indicateurs = vrais, indicateurs
        return code, dit.getvalue()


def ecarts(ch):
    """Rend les colonnes qui ne valent pas ATTENDU, à un demi-millionième. [rend: 1] ①–⑪ : outil ; lit. [sort: non]"""
    with open(os.path.join(ch, "DEMANDE_FICHE_%s_E01.csv" % SID), encoding="utf-8", newline="") as fh:
        ill, un = list(csv.DictReader(fh))
    if (ill["comptabilite"], un["comptabilite"]) != ("jetons_illimites", "un_jeton"):
        return ["comptabilités"]
    return ["%s %s" % (c, l["comptabilite"]) for c, v in ATTENDU.items() for l, x in zip((ill, un), v)
            if abs(float(l[c]) - x) > 6e-7 * max(1, abs(x))]


def f1_calibrage(b):
    """F1 — sur les 1 044 vraies opérations de la version 0862, chaque indicateur retombe sur le tableau fait hors circuit,
    dans les deux comptabilités. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    ch = b.chaine()
    code, o = b.faire(ch, "--versions=" + V862)
    if code:
        return False, o[-300:]
    faux = ecarts(ch)
    texte = "".join(open(os.path.join(ch, "DEMANDE_FICHE_%s_E01%s.txt" % (SID, x)), encoding="utf-8").read() for x in ("", "_DETAIL"))
    with open(os.path.join(ch, "DEMANDE_FICHE_%s_E01.csv" % SID), encoding="utf-8", newline="") as fh:
        creux = [l["creux_1_sur_20_sur_5_ans_eur"] for l in csv.DictReader(fh)]
    if creux[0] or abs(float(creux[1]) - 58233) > 1:      # mesuré à part par le superviseur : 58 233 €
        faux.append("creux 1 sur 20 : %s" % creux)
    dits = ["Réussite : 62,5 % ; au pire 59,6 %. Il faut 60,9 %", "52 fois sur 100 : la moitié en 10 jours de bourse au plus, 9 sur 10 "
            "en 22 jours", "1 044 opérations", "+165 € par opération ; au pire −129 €", "+9 233 € ; au pire −7 231 €, avec jusqu'à "
            "1 600 000 €", "−419 400 €, toujours pas rattrapée à la fin, 3 067 jours de calendrier",
            "• Réussite : 61,1 % (au pire 50,8 %). Il faut 61,3 %", "atteint 48 fois sur 100, et la moitié de ces fois en 8 jours de "
            "bourse ou moins. Les autres gains", "• Un gain tous les 124 jours environ (90 achats en tout).",
            "• Gain : −84 € par an. Au pire : −4 803 € par an.", "• Plus forte baisse du compte : −61 898 €, pas encore rattrapée"]
    return not faux and all(d in texte for d in dits) and texte.split("DÉTAIL DE LA FICHE")[0] in o, "%d colonnes × 2 justes, faux : %s, manquent au texte : " \
        "%s" % (len(ATTENDU), faux, [d for d in dits if d not in texte])


def f13_fourchette(b):
    """F13 — LA FOURCHETTE selon le jour de départ (A-1669) : le fichier à part porte, pour 1 et 5 ans, ce que rend la fonction sur
    les opérations qui ont un CCI et les seules années de réglage ; le message la dit juste après le bloc en une position, avec le
    rappel ; une période trop courte se dit, sans chiffre ; sans mesure, rien. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    import CONTRATS_DES_FICHIERS as C
    import MODULE_PARCOURS_A_UN_JETON as UJ
    ops, ch = operations(), b.chaine()
    for o in ops[::3]:
        o["cci"] = None      # un tiers des signaux sans CCI : ni le jeton ni la fourchette ne les prennent
    code, dit = b.faire(ch, "--versions=" + V862, ops=ops, creux=False)
    if code:
        return False, dit[-300:]
    with open(os.path.join(ch, "DEMANDE_FOURCHETTE_%s_E01.csv" % SID), encoding="utf-8", newline="") as fh:
        lecteur = csv.DictReader(fh)
        lignes, entete = list(lecteur), lecteur.fieldnames
    avec = [dict(o, net=o["net_glissement_paye"]) for o in ops if o["cci"] is not None]
    seances = [d for d in calendrier() if d <= DERNIERE]
    voulues = [UJ.fourchette_selon_le_depart(avec, seances, a, b.racine) for a in (1, 5)]
    chiffres = ("mauvais_eur", "normal_eur", "bon_eur", "departs_perdants_pct", "periodes_separees", "duree_ans", "departs_essayes")
    justes = entete == C.FOURCHETTE_SELON_LE_DEPART and len(lignes) == 2 and all(
        l[c] == str(round(v[c])) for l, v in zip(lignes, voulues) for c in chiffres) and all(
        (l["id_version"], l["empreinte_des_resultats"]) == (V862, hashlib.sha256(
            open(os.path.join(ch, "RESULTATS_%s_E01.csv" % SID), "rb").read()).hexdigest()) for l in lignes)
    n = b.F.nombre
    phrase = "Selon le jour où l'on commence (%s jours essayés, 5 ans), par an : mauvais cas %s €, cas normal %s €, bon cas %s €. %s départs sur 100 " \
        "perdent." % (n(voulues[1]["departs_essayes"]), *(n(100 * round(voulues[1][c] / 100), 0, True) for c in chiffres[:3]), n(voulues[1]["departs_perdants_pct"]))
    texte = open(os.path.join(ch, "DEMANDE_FICHE_%s_E01.txt" % SID), encoding="utf-8").read().splitlines()
    detail = open(os.path.join(ch, "DEMANDE_FICHE_%s_E01_DETAIL.txt" % SID), encoding="utf-8").read()
    ou = texte.index(phrase) if phrase in texte else 0
    place = ou and texte[ou - 1].startswith(("• Pertes d'affilée", "⚠️ Pas encore vendues")) and texte[ou + 1].startswith("Selon le jour où l'on commence (%s jours essayés, 1 an), par an : " % n(voulues[0]["departs_essayes"]))
    rappel = ou and "Mauvais cas : 1 départ sur 20 fait pire. Bon cas : 1 sur 20 fait mieux. La position ouverte à la fin est comptée jusqu'à sa vente. Ces départs se recouvrent : la période ne contient que 3 fois 5 ans sans recouvrement. Cela ne prouve aucun gain." in texte[ou + 2]
    courte = b.F.lignes_de_la_fourchette([dict(duree_ans=1), dict(duree_ans=5)])
    court = len(courte) == 2 and all("trop courte" in x and "€" not in x for x in courte) and b.F.lignes_de_la_fourchette([]) == []
    ok = {"chiffres": justes, "place": bool(place), "rappel": bool(rappel), "détail": "• " + phrase in detail, "trop courte": court}
    return all(ok.values()), "faux : %s" % [k for k, x in ok.items() if not x]


def f14_raison_du_tri(b):
    """F14 — LA RAISON DU TRI se lit dans ce que le vrai tri a écrit : PLUS-BAS-10, un contrôle non mesuré ; RSI2-SOUS5, 3 150 réglages
    comptés par contrôle ; chaque contrôle manqué a sa phrase ; sortie absente, tronquée ou d'un autre compte : « raison absente ».
    [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    import TRIER_LES_VARIANTES as T
    un, tous = (open(TRI_VRAI % x, encoding="utf-8").read() for x in ("CONNORS-PLUS-BAS-10-LIVRE", "CONNORS-RSI2-SOUS5"))
    d, tete = b.F.decision_du_tri, "Décision du tri, avec tous les signaux : "
    ligne = next(l for l in un.splitlines() if "NON MESURABLE" in l) + "\n"

    def seul(barre, raison=None):
        """Le même texte, écarté par `barre`, avec `raison` ou sans. [rend: 1] ①–⑪ : outil ; rend la main. [sort: non]"""
        x = un.replace("filtre large 1 ·", "filtre large 0 ·").replace(barre + " 0 ·", barre + " 1 ·")
        return d(x.replace(ligne, "  NON MESURABLE — %s : 1 version(s)\n" % raison if raison else ""), 1, 0)[len(tete):]
    # RECALÉ LE 28-12-2026 (A-1668) : la vraie sortie de PLUS-BAS-10 porte la raison d'avant ; le tri d'aujourd'hui en écrit une autre
    ancien = "le contrôle « contre des achats faits d'autres jours » n'a pas pu se mesurer"
    hasard = "le contrôle « contre un placement sans idée » n'a pas pu se mesurer, ou date de l'ancien calcul"
    lus = {
        "PLUS-BAS-10": d(un, 1, 0) == tete + "pas retenu, parce que %s." % ancien,
        "RSI2-SOUS5": "aucun retenu ; écartés, " in d(tous, 3150, 0) and "34 (un contrôle exigé n'a pas pu se mesurer) ; 504 (il perd" in d(tous, 3150, 0)
                      and "1 353 (son gain" in d(tous, 3150, 0) and "1 259 (la chance" in d(tous, 3150, 0) and "autres jours" not in d(tous, 3150, 0),
        "retenu": d(None, 1, 1) == tete + "retenu.",
        "absente": all(d(x, *n) == tete + "pas retenu ; raison absente des fichiers du tri." for x, n in (
            (None, (1, 0)), ("", (1, 0)), (un.split("ÉCARTÉES PAR")[0], (1, 0)), (un.replace("ESSAYÉES : 1 ", "ESSAYÉES : 2 "), (1, 0)),
            (un.replace("filtre large 1", "filtre large 0"), (1, 0)))),
        "marché": seul(T.BARRE_E4_3) == "pas retenu, parce qu'il perd à coup sûr dans un type de marché.",
        "gain": seul(T.BARRE_GAIN) == "pas retenu, parce que son gain n'atteint pas le critère, tous les signaux joués.",
        "chance": seul(T.BARRE_P70) == "pas retenu, parce que la chance suffit à expliquer son gain.",
        "jours": seul(T.BARRE_FILTRE_LARGE) == "pas retenu, parce qu'il ne fait pas mieux qu'un placement sans idée dans la même météo du marché.",
        "deux": seul(T.BARRE_GAIN, T.RAISON_HASARD_70) == "pas retenu, parce que son gain n'atteint pas le critère, tous les signaux joués ; %s." % hasard,
        "p70": seul(T.BARRE_NON_MESURABLE, T.RAISON_P70) == "pas retenu, parce que le contrôle « gain dû à la chance » n'a pas pu se mesurer.",
    }
    return all(lus.values()), "faux : %s" % [k for k, x in lus.items() if not x]


def f2_choix(b):
    """F2 — le choix en deux temps. La présélection, sur de vraies lignes : parmi ceux qui ont un stop, une durée et 100
    opérations, d'abord la réussite au pire de 55 %, puis le gain ; les colonnes hors « _70 » n'y changent rien ; des retenus,
    s'il y en a. Le classement en un jeton : 55 %, puis 20 000 €, puis le gain par an au pire, puis le plus petit creux
    (A-793 à A-797) ; une mesure absente passe en dernier. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    v = {l["id_version"]: l for l in lire("LIGNES_COMBINATOIRE_%s_E01" % SID)}
    r = {l["id_version"]: l for l in lire("LIGNES_RESULTATS_%s_E01" % SID)}
    court = lambda c: (c[0][-4:], [i[-4:] for i in c[1]], c[2])
    simple = court(b.F.choisir(v, r, []))
    piege = court(b.F.choisir(v, {i: dict(l, operations="5000", gain_net_euros="9e9" if i.endswith("1757") else "1")
                                  for i, l in r.items()}, []))
    peu = court(b.F.choisir(v, {i: dict(l, operations_70="99", reussite_pourcents_exacte_70="90") if i.endswith("0862") else l
                                for i, l in r.items()}, []))
    garde = court(b.F.choisir(v, r, [i for i in r if i[-4:] in ("2026", "2217", "0862")]))
    m = lambda wilson, creux, gain: {"taux_reussite_borne_basse_pct": wilson, "creux_1_sur_20_sur_5_ans_eur": creux,
                                     "gain_net_par_an_borne_basse_eur": gain}
    rang = b.F.classer({"a": m(54.9, 1000, 9e9), "b": m(55.0, 20001, 5000), "c": m(56, 20000, -900), "d": m(60, 20000, -800),
                        "e": m(None, None, None), "f": m(70, 19000, -800), "g": m(60, 90000, 6000)})
    ok = simple == piege == ("2026", ["0862", "0412", "2212", "1757", "2026"], 5) and "0862" not in peu[1] and peu[2] == 4 and \
        garde == ("2026", ["2217", "0862", "2026"], 3) and rang == list("fdcgbae")
    return ok, "%s · retenus : %s · classement : %s" % (simple, garde[1], "".join(rang))


def f3_coupe(b):
    """F3 — LA COUPE (R-505) : une opération achetée avant la frontière et revendue après ne change AUCUN chiffre ; une
    opération achetée après fait tout refuser, sans rien écrire. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    ops = operations()
    cheval = dict(ops[0], date_signal="2018-08-31", date_entree="2018-09-03", date_sortie="2018-11-05",
                  net=9e6, net_glissement_paye=9e6)
    ch = b.chaine()
    code, o = b.faire(ch, "--versions=" + V862, ops=ops + [cheval])
    faux = ecarts(ch) if code == 0 else [o[-200:]]
    ch2 = b.chaine(nom="chaine2")
    apres = dict(cheval, date_signal="2019-03-04", date_entree="2019-03-05", date_sortie="2019-03-20")
    code2, o2 = b.faire(ch2, "--versions=" + V862, ops=ops + [apres])
    ecrits = [f for f in os.listdir(ch2) if "FICHE_" in f or "FOURCHETTE_" in f]
    lu = open(os.path.join(ch, "DEMANDE_FICHE_%s_E01.txt" % SID), encoding="utf-8").read() if code == 0 else ""
    return code == 0 and not faux and code2 == 2 and "30 %" in o2 and not ecrits and "2019" not in lu, \
        "à cheval : code %d, chiffres changés %s ; après : code %d, écrits %s" % (code, faux, code2, ecrits)


def f4_autre_version(b):
    """F4 — la version rejouée diffère du tableau d'un centime : code 1, l'écart est dit, rien n'est écrit. [rend: 2] ①–⑪ :
    cas ; rend la main. [sort: non]"""
    ops, ch = operations(), b.chaine()
    ops[3]["net_glissement_paye"] += 0.01
    code, o = b.faire(ch, "--versions=" + V862, ops=ops)
    ecrits = [f for f in os.listdir(ch) if "FICHE_" in f or "FOURCHETTE_" in f]
    return code == 1 and "172456.97" in o and "172456.96" in o and not ecrits, "code %d, écrits %s" % (code, ecrits)


def f5_mots(b):
    """F5 — le message court suit le modèle : « LE MOINS MAUVAIS RÉGLAGE » si rien n'est retenu, « LE RÉGLAGE RETENU » sinon,
    jamais « meilleur » ; deux réglages, les deux limites, l'avertissement sur le seul réglage choisi après coup ; « sans
    stop » et « sans durée » ne disent pas la même chose ; Kelly, Sortino et Calmar au détail seulement ; un cas rare (un
    achat, aucune perdante, jamais vendues) sans tiret vide. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    ch = b.chaine()
    b.faire(ch, "--versions=" + V862)
    with open(os.path.join(ch, "DEMANDE_FICHE_%s_E01.csv" % SID), encoding="utf-8", newline="") as fh:
        l = list(csv.DictReader(fh))
    nombre = lambda x: float(x) if x.replace(".", "", 1).replace("-", "", 1).isdigit() else x or None
    m = {x["comptabilite"]: {c: nombre(y) for c, y in x.items()} for x in l}
    v = {x["id_version"]: x for x in lire("LIGNES_COMBINATOIRE_%s_E01" % SID)}
    pre, ori = b.F.PRESELECTIONNEE, b.F.ORIGINE
    deux = [(v[ORIGINE], [ori], m, 0), (v[V862], [pre], m, 2)]
    court = b.F.texte_court("Nom", deux, [V862], 2250, 0, "D.txt")
    detail = b.F.texte_detaille("Nom", SID, "E01", deux, [V862], 1400)
    seul = b.F.texte_court("Nom", [(v[ORIGINE], [ori, "RETENUE", pre], m, 0)], [ORIGINE], 2250, 1, "D.txt")
    gagnant = {c: dict(x, gain_net_par_an_borne_basse_eur=50.0, creux_1_sur_20_sur_5_ans_eur=100.0, pire_creux_rattrape="OUI")
               for c, x in m.items()}
    retenu = b.F.texte_court("Nom", [(v[ORIGINE], [ori], m, 0), (v[V862], ["RETENUE", pre], gagnant, 0)], [V862], 2250, 12, "D.txt")
    positif = b.F.texte_court("Nom", [(v[ORIGINE], [ori], m, 0), (v[V862], [pre], gagnant, 0)], [V862], 2250, 0, "D.txt")
    un = {c: dict(x, perdante_moyenne_eur=None, point_mort_constate_pct=None, operations=1.0, gagnantes_en_fin_de_duree=0.0,
                  jours_de_garde=1.0, jours_pour_atteindre_l_objectif=0.0, positions_jamais_vendues=27.0, kelly=None,
                  creux_1_sur_20_sur_5_ans_eur=None, gain_net_par_an_borne_basse_eur=None, signaux_sans_cci=0,
                  gain_moyen_borne_basse_eur=None, gain_net_jamais_vendues_eur=-131552.27) for c, x in m.items()}
    f = [(dict(v[V862], sl="sans stop"), [pre], un, 0)]
    rare = b.F.texte_court("Nom", f, [V862], 2250, 0, "D.txt") + b.F.texte_detaille("Nom", SID, "E01", f, [V862], 1)
    libre = b.F.texte_court("Nom", [(dict(v[V862], horizon="aucune"), [pre], m, 0)], [V862], 2250, 0, "D.txt")
    corps = rare.replace("FICHE — ", "").replace("%s — " % V862, "").replace(" — pour ", "")
    dits = {
        "ordre": all(-1 < x.find("Décision du tri") and -1 < x.find("1. TOUS LES SIGNAUX — pour juger") < x.find("2. UNE POSITION À LA FOIS — pour information")
                     and "n'écarte aucune stratégie" in x and "ne veut pas dire que la règle est mauvaise" in x for x in (court, seul, retenu, rare)),
        "titres": -1 < court.find("LE MOINS MAUVAIS RÉGLAGE\n") < court.find("LE RÉGLAGE D'ORIGINE\n") and "eilleur" not in court,
        "limites": "au moins 55 % → NON ; baisse du compte d'au plus 20 000 € dans 19 cas sur 20, sur 5 ans → NON (58 " in court,
        "après coup": court.count("après coup parmi 1 réglage présélectionné") == 1 and "après coup" not in seul,
        "clair": all("EN CLAIR : cette fiche ne prouve aucun gain." in x and "gagnant" not in x for x in (court, seul, retenu, positif)),
        "mise": "il faudrait jusqu'à 1 600 000 € en même temps" in court and "1 044 achats" in court and "Gain par an : +9 233 €" in court,
        "retenu": "UN DES 12 RÉGLAGES RETENUS\n" in retenu and "12 sont retenus" in retenu and "MAUVAIS" not in retenu and
                  "→ OUI (100 €)" in retenu and "rattrapée en " in retenu,
        "origine": "LE RÉGLAGE RETENU : CELUI D'ORIGINE" in seul and seul.count("2. UNE POSITION") == 1,
        "court": len(court.splitlines()) <= 40 and not any(x in court for x in ("Kelly", "Sortino", "Calmar", "retenues")),
        "détail": "Kelly" in detail and "faute de pouvoir les départager : 2" in detail and "sur 1 400 réglages possibles" in detail
                  and "n'entrent dans aucun chiffre" in detail and "CLASSÉ 1 SUR 1" in detail,
        "sans stop": "rien ne limite une perte" in rare and "gonflée" not in rare and "à +5 % ou après 25 jours" in rare,
        "sans durée": "gonflée" in libre and "rien ne limite" not in libre and "à +5 % ou à −15 %." in libre,
        "rare": "—" not in corps and "1 achat." in rare and "(1 achat en tout)" in rare and "le jour même" in rare and "non mesurée" in rare and
                "à la fin : 27" in rare and "−131 552 €" in rare and "aucune perdante" in rare and "Les autres gains" not in rare,
    }
    return all(dits.values()), "%d lignes ; faux : %s" % (len(court.splitlines()), [k for k, x in dits.items() if not x])


def f12_retenues(b):
    """F12 — le tri retient deux réglages, dont l'origine : les rôles suivent l'appartenance, l'origine est dite retenue sans
    être dite choisie après coup, les rangs sont au tableau, et les quatre fichiers sont écrits. Les trois réglages portent
    les vrais chiffres de la 0862 : égaux partout, ils se rangent par identifiant. [rend: 2] ①–⑪ : cas ; rend la main.
    [sort: non]"""
    vrais = next(l for l in lire("LIGNES_RESULTATS_%s_E01" % SID) if l["id_version"] == V862)
    ch = b.chaine((ORIGINE, V862), change=lambda l: dict(l, **{c: vrais[c] for c in (
        "operations_70", "reussite_pourcents_exacte_70", "gain_net_euros_70")}))
    dit = open(TRI_VRAI % "CONNORS-RSI2-SOUS5", encoding="utf-8").read().replace("ESSAYÉES : 3150", "ESSAYÉES : 7").replace("RETENUES : 0", "RETENUES : 2")
    dit = dit.replace("non mesurable 34", "non mesurable 0").replace(" 504 ·", " 1 ·").replace(" 1353 ·", " 0 ·").replace(" 1259 ·", " 4 ·")
    with open(os.path.join(ch, "sortie.txt"), "w", encoding="utf-8") as fh:
        fh.write(dit)
    vus, classer = [], b.F.classer
    b.F.classer = lambda m: vus.extend(x["comptabilite"] for x in m.values()) or classer(m)
    code, o = b.faire(ch)
    if code or vus != ["un_jeton"] * 2:
        return False, "classé sur %s ; %s" % (vus, o[-300:])
    with open(os.path.join(ch, "FICHE_%s_E01.csv" % SID), encoding="utf-8", newline="") as fh:
        t = {(l["id_version"], l["roles"], l["rang_du_choix"]) for l in csv.DictReader(fh)}
    court, detail = (open(os.path.join(ch, "FICHE_%s_E01%s.txt" % (SID, x)), encoding="utf-8").read() for x in ("", "_DETAIL"))
    ok = t == {(ORIGINE, "ORIGINE+RETENUE+PRÉSÉLECTIONNÉE", "2"), (V862, "RETENUE+PRÉSÉLECTIONNÉE", "1")} and court in o and \
        "2 sont retenus" in court and "UN DES 2 RÉGLAGES RETENUS\n" in court and "LE RÉGLAGE D'ORIGINE, RETENU LUI AUSSI\n" in court and \
        court.count("après coup parmi 2 réglages") == 1 and "RÉGLAGE D'ORIGINE · RETENU PAR LE TRI" in detail and \
        detail.count("après coup") == 1
    ok = ok and "tous les signaux : 2 retenus ; écartés, selon le premier contrôle manqué ou non mesuré : 1 (il perd à coup sûr dans un type de marché) ; 4 (la " \
        "chance suffit à expliquer son gain)." in court and open(os.path.join(ch, "SORTIE_DU_TRI_%s_E01.txt" % SID), encoding="utf-8").read() == dit
    with open(os.path.join(ch, "FOURCHETTE_%s_E01.csv" % SID), encoding="utf-8", newline="") as fh:
        ok = ok and [(l["id_version"], l["duree_ans"]) for l in csv.DictReader(fh)] == [(i, a) for i in (ORIGINE, V862) for a in "15"]
    return ok, str(sorted(t))


def f6_avec_le_verdict(b):
    """F6 — le lanceur imprime la fiche APRÈS le verdict, le carnet la garde à côté des résultats, et une relance l'imprime
    sans la refaire. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    k = b.carnet()
    c = k.copie()
    code, o = k.lancer(c)
    ident = k.index()[0]["id_lancement"]
    au_carnet = k.fichier("%s/FICHE_%s_E01.txt" % (ident, k.L.SID)).decode()
    os.remove(os.path.join(c, "programmes", FICHE))     # la refaire est désormais impossible
    code2, o2 = k.lancer(c)
    controle = k.outil("--controler")
    ok = code == code2 == 0 and -1 < o.find(k.L.FIN) < o.find("FICHE FACTICE") and "FICHE FACTICE" in o2 and \
        au_carnet == "FICHE FACTICE\n" and controle[0] == 0 and "sans fiche" not in controle[1]
    return ok, "codes %d et %d, au carnet %r" % (code, code2, au_carnet)


def f7_echec(b):
    """F7 — la fiche échoue : résultats au carnet, verdict rendu, mais code 2 et l'échec dit ; le contrôle du carnet la
    réclame ; relancé sans la fourchette, il échoue encore et le dit ; relancé, il ne refait que la fiche. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    k = b.carnet()
    c = k.copie()
    open(os.path.join(c, "SABOTAGE_FICHE"), "w").close()
    code, o = k.lancer(c)
    statut, lignes, controle = k.L.etat(c)["statut"], len(k.index()), k.outil("--controler")
    os.rename(os.path.join(c, "SABOTAGE_FICHE"), os.path.join(c, "SABOTAGE_FOURCHETTE"))
    sans, os_ = k.lancer(c)
    os.remove(os.path.join(c, "SABOTAGE_FOURCHETTE"))
    code2, o2 = k.lancer(c)
    apres = k.outil("--controler")[1]
    ok = sans == 2 and "SANS sa fourchette" in os_ and code == 2 and k.L.FIN in o and "FICHE COMPLÈTE NON FAITE" in o and "FICHE REFUSÉE : doublure" in o.split("NON FAITE")[1] and statut == "CONTRÔLE IMPOSSIBLE" and lignes == 1 and \
        controle[0] == 0 and "sans fiche complète" in controle[1] and code2 == 0 and "FICHE FACTICE" in o2 and \
        k.L.etat(c)["statut"] == "TERMINÉ" and len(k.index()) == 1 and "sans fiche" not in apres
    return ok, "codes %d puis %d, %s, %d ligne(s)" % (code, code2, statut, lignes)


def f8_aucune_operation(b):
    """F8 — une stratégie qui n'achète jamais : la fiche le dit, sort et va au carnet. [rend: 2] ①–⑪ : cas ; rend la main.
    [sort: non]"""
    k = b.carnet()
    c = k.copie()
    k.E = b.E
    b.E.quatre_si(c)
    code, o = k.lancer(c)
    ident = k.index()[0]["id_lancement"]
    au_carnet = k.fichier("%s/FICHE_%s_E01.txt" % (ident, k.L.SID)).decode()
    ch = b.chaine(vide=True)
    vrai = b.faire(ch, "--aucune-operation")
    return code == 1 and "FICHE FACTICE SANS OPÉRATION" in o and "SANS OPÉRATION" in au_carnet and vrai[0] == 0 and \
        "Aucun achat" in vrai[1], "codes %d et %d" % (code, vrai[0])


def f9_ajout_seul(b):
    """F9 — au carnet, la fiche s'ajoute à un lancement déjà rangé sans toucher au reste ; deux fois : rien de plus ; un autre
    contenu, la fiche d'autres résultats, ou une fiche demandée à la main : refusés. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    k = b.carnet()
    k.lancer(k.copie())       # le registre du clone, que `controler` lit, porte la fiche factice
    vraie = b.E.vraie_chaine(k, os.path.join(b.d, "vraie"))
    k.outil("--importer", vraie)
    ident = k.index()[1]["id_lancement"]
    avant = b.E.git(k.distant, "ls-tree", "-r", b.E.BRANCHE).decode().splitlines()
    ch = b.chaine()
    b.faire(ch, "--versions=" + V862, creux=False)
    noms = ["FICHE_%s_E01%s" % (SID, s) for s in (".txt", ".csv", "_DETAIL.txt")] + ["FOURCHETTE_%s_E01.csv" % SID]
    for n in noms:
        shutil.copyfile(os.path.join(ch, "DEMANDE_" + n), os.path.join(vraie, "DEMANDE_" + n))
    absente = k.outil("--ajouter-la-fiche", vraie)            # une fiche demandée n'est pas LA fiche
    for n in noms:
        os.rename(os.path.join(vraie, "DEMANDE_" + n), os.path.join(vraie, n))
    demandee = k.outil("--ajouter-la-fiche", vraie)           # … même renommée
    f = os.path.join(vraie, noms[1])
    texte = open(f, encoding="utf-8").read().replace("DEMANDÉE", "PRÉSÉLECTIONNÉE")
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(texte)
    la_leur = hashlib.sha256(open(os.path.join(ch, "RESULTATS_%s_E01.csv" % SID), "rb").read()).hexdigest()
    etrangere = k.outil("--ajouter-la-fiche", vraie)          # la fiche vient des sept lignes, pas de ces deux-là
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(texte.replace(la_leur, k.index()[1]["empreinte_des_resultats"]))
    seule = k.outil("--ajouter-la-fiche", vraie)              # la fiche est la bonne, la fourchette vient d'ailleurs
    with open(os.path.join(vraie, noms[3]), encoding="utf-8") as fh:
        depart = fh.read()
    with open(os.path.join(vraie, noms[3]), "w", encoding="utf-8") as fh:
        fh.write(depart.replace(la_leur, k.index()[1]["empreinte_des_resultats"]))
    plein = open(f, encoding="utf-8").read()
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(plein.splitlines(True)[0])                   # « aucune opération », alors que l'index porte des résultats
    vide = k.outil("--ajouter-la-fiche", vraie)
    noms.append("SORTIE_DU_TRI_%s_E01.txt" % SID)
    shutil.copyfile(TRI_VRAI % "CONNORS-PLUS-BAS-10-LIVRE", os.path.join(vraie, noms[-1]))
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(plein)
    ajout, encore = k.outil("--ajouter-la-fiche", vraie), k.outil("--ajouter-la-fiche", vraie)
    apres = b.E.git(k.distant, "ls-tree", "-r", b.E.BRANCHE).decode().splitlines()
    with open(os.path.join(vraie, noms[0]), "a", encoding="utf-8") as fh:
        fh.write("retouche\n")
    autre = k.outil("--ajouter-la-fiche", vraie)
    controle = k.outil("--controler")[1]
    neufs = sorted(x.split("\t")[1] for x in set(apres) - set(avant))
    ok = (absente[0], demandee[0], vide[0], seule[0]) == (2, 2, 2, 2) and "FOURCHETTE_" in seule[1] and "d'autres résultats" in seule[1] and "a des résultats" in vide[1] and "demandées à la main" in demandee[1] and (etrangere[0], ajout[0], encore[0], autre[0]) == (2, 0, 0, 2) and "d'autres résultats" in etrangere[1] and \
        "DÉJÀ" in encore[1] and "autre contenu" in autre[1] and set(avant) < set(apres) and \
        neufs == sorted("%s/%s" % (ident, n) for n in noms) and "modifié" not in controle and "sans fiche" not in controle
    return ok, "codes %s, %d fichiers neufs, rien d'autre changé : %s" % (
        (etrangere[0], ajout[0], encore[0], autre[0]), len(neufs), set(avant) < set(apres))


def f11_radar(b):
    """F11 — les fiches absentes sont nommées AVANT les branches de jeu ; « fiche impossible, raison » les fait taire, sans
    raison ou sur un lancement qui a sa fiche : refusé ; un texte effacé de la chaîne est refait à la relance. [rend: 2]
    ①–⑪ : cas ; rend la main. [sort: non]"""
    k = b.carnet()
    c = k.copie()
    k.lancer(c)
    os.remove(os.path.join(b.E.chaine(k.L, c), "FICHE_%s_E01.txt" % k.L.SID))
    refaite = k.lancer(c)
    k.outil("--importer", b.E.vraie_chaine(k, os.path.join(b.d, "vraie")))
    a, vieux = [l["id_lancement"] for l in k.index()]
    b.E.git(k.clone, "commit", "-q", "--allow-empty", "-m", "jeu")
    b.E.git(k.clone, "push", "-q", "origin", "HEAD:refs/heads/travail-jouer-PERDUE-E01-tranches")
    avant = k.outil("--controler")[1]
    codes = [k.outil("--fiche-impossible", vieux)[0], k.outil("--fiche-impossible", a, "--mention=x")[0],
             k.outil("--fiche-impossible", vieux, "--mention=code changé depuis")[0]]
    apres = k.outil("--controler")
    ok = refaite[0] == 0 and "FICHE FACTICE" in refaite[1] and -1 < avant.find("sans fiche") < avant.find("PERDUE") and \
        codes == [2, 2, 0] and "modifié" not in apres[1] and "sans fiche" not in apres[1] and "PERDUE" in apres[1] and \
        "code changé" in k.fichier("%s/FICHE_IMPOSSIBLE.txt" % vieux).decode()
    return ok, "codes %s, relance %d" % (codes, refaite[0])


def f10_empechements(b):
    """F10 — résultats changés après leur témoin, jeu qui finit sans donner ses opérations, version inconnue, programme d'une
    autre racine, frontière différente de celle du tableau (dite sans aucun chiffre) : code 2, rien n'est écrit. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    ch = b.chaine()
    ailleurs = b.faire(ch, "--versions=" + V862, frontiere="2019-12-02")
    codes = [ailleurs[0], b.faire(ch, "--versions=" + V862, jeu=False)[0], b.faire(ch, "--versions=INCONNUE")[0],
             b.F.main(["fiche", b.d, ch])]
    with open(os.path.join(ch, "RESULTATS_%s_E01.csv" % SID), "ab") as fh:
        fh.write(b"\n")
    codes.append(b.faire(ch, "--versions=" + V862)[0])
    ecrits = [f for f in os.listdir(ch) if "FICHE_" in f or "FOURCHETTE_" in f]
    return codes == [2] * 5 and not ecrits and "frontière" in ailleurs[1] and "1044" not in ailleurs[1], "codes %s, écrits %s" % (codes, ecrits)


def une_fois(b, v, m, ligne, mot):
    """Dit si la fiche d'UN SEUL réglage donne `mot` une seule fois, la décision du tri renvoyant à la ligne du contrôle. [rend: 1] ①–⑪ : outil ;
    rend la main. [sort: non]"""
    import TRIER_LES_VARIANTES as T
    raison = T.raison_du_hasard_non_mesure(ligne)
    tri = "VERSIONS ESSAYÉES : 1 (S, essais E01) · RETENUES : 0 · ÉCARTÉES : 1\n  NON MESURABLE — %s : 1 version(s)\n%s : %s · somme 1\n  %s — %s : 1 version(s)\n" % (
        T.RAISON_HASARD_70, T.MARQUE_DES_BARRES, " · ".join("%s %d" % (x, x == T.BARRE_FILTRE_LARGE) for x in T.BARRES_DU_TRI), T.MARQUE_DU_FILTRE_NON_MESURE, raison)
    x = b.F.texte_court("Nom", [(v[ORIGINE], [b.F.ORIGINE], m, 0)], [ORIGINE], 1, 0, "D.txt", seul=ligne, sortie_du_tri=tri)
    return x.count(mot) == 1 and "pas retenu, pour la raison ci-dessus." in x and "Raison du non mesuré" not in x


def f15_limites_du_hasard(b):
    """F15 — LES DEUX LIMITES DE JEAN-LUC (28-12-2026 à 23h02) DANS UNE FICHE À PLUSIEURS RÉGLAGES : trop sévère pour qui achète surtout dans
    l'agitation ; à prix fixé, « ne prouve rien », jamais « il ne fait pas mieux » ; au message court et au détail, chacune sous son réglage ; un
    réglage mesuré sans agitation n'en porte aucune. [rend: 2] ①–⑪ : cas ; rend la main. [sort: non]"""
    ch = b.chaine()
    b.faire(ch, "--versions=" + V862)
    with open(os.path.join(ch, "DEMANDE_FICHE_%s_E01.csv" % SID), encoding="utf-8", newline="") as fh:
        nombre = lambda x: float(x) if x.replace(".", "", 1).replace("-", "", 1).isdigit() else x or None
        m = {x["comptabilite"]: {c: nombre(y) for c, y in x.items()} for x in csv.DictReader(fh)}
    C, J = b.F.C, __import__("MODULE_JUGEMENT")
    v = {x["id_version"]: x for x in lire("LIGNES_COMBINATOIRE_%s_E01" % SID)}
    deux = [(v[ORIGINE], [b.F.ORIGINE], m, 0), (v[V862], [b.F.PRESELECTIONNEE], m, 2)]
    par_type = lambda t, n: {C.colonne_par_type("operations", "jour_meme", t): n}
    vide = dict.fromkeys(C.RESULTATS_DES_VERSIONS, "")
    bon = dict(vide, **{C.COLONNE_P_HASARD_70: "0.3", C.COLONNE_TIRAGES_HASARD_70: C.SANS_TIRAGE_A_METEO_EGALE})
    agite = dict(bon, **par_type("BAISSE_AGITEE", "30"), **par_type("HAUSSE_CALME", "5"))
    calme = dict(bon, **par_type("HAUSSE_CALME", "30"))
    fixe = dict(vide, **{C.COLONNE_RAISON_E4_2_70: "hasard : " + J.PRIX_FIXE_NE_PROUVE_RIEN[:151]})
    dits = {}
    for nom, r in (("agite", agite), ("fixe", fixe), ("calme", calme)):
        lus = {V862: r, ORIGINE: calme}
        dits[nom] = (b.F.texte_court("Nom", deux, [V862], 2250, 0, "D.txt", resultats=lus), b.F.texte_detaille("Nom", SID, "E01", deux, [V862], 1400, resultats=lus))
    ok = {
        "agite": all(x.count("trop sévère") == 1 and "30 achats sur 35" in x for x in dits["agite"]),
        "fixe": all(x.count("ne prouve rien") == 1 and "fait pas mieux" not in x for x in dits["fixe"]),
        "calme": all("trop sévère" not in x and "ne prouve rien" not in x for x in dits["calme"]),
        "limites": all("26 à 34" in x and "97 à 98" in x and "12 à 13" in x and "4,8" in x for x in (dits["calme"][1],)) and "26 à 34" not in dits["calme"][0],
        "une fois": une_fois(b, v, m, dict(fixe, gain_net_euros_70="5", p70="0.01"), "ne prouve rien") and une_fois(b, v, m, dict(
            vide, gain_net_euros_70="5", p70="0.01", **{C.COLONNE_RAISON_E4_2_70: "hasard : %s, en marché haussier : elles" % J.DEBUT_TROP_REMUANTES}), "en marché haussier"),
        "raison au-dessus": [b.F.decision_sans_redite("Tri : pas retenu, parce que A.", [x]) for x in ("• B.", "• A.")] == [
            "Tri : pas retenu, parce que A.", "Tri : pas retenu, pour la raison ci-dessus."],
        "place": dits["agite"][0].find("trop sévère") < dits["agite"][0].find("LE RÉGLAGE D'ORIGINE"),
    }
    return all(ok.values()), "faux : %s" % [k for k, x in ok.items() if not x]


CAS = [f1_calibrage, f2_choix, f3_coupe, f4_autre_version, f5_mots, f6_avec_le_verdict, f7_echec, f8_aucune_operation,
       f9_ajout_seul, f10_empechements, f11_radar, f12_retenues, f13_fourchette, f14_raison_du_tri, f15_limites_du_hasard]

COUPE = ('mj.coupure_70_30(mj.operations_au_gain_juge(ops), seances, horizon=horizon, frontiere=frontiere,\n'
         '                               rendre_les_operations=True)["operations_70"]')
COMPTE = '    if len(gardees) != resume["n"] or abs('
# (nom, ce qui est retiré, programme, [(texte, texte saboté)…], le cas qui DOIT tomber)
SABOTAGES = [
    ("S15", "les limites se taisent au message court", FICHE, [('            o += limites_du_hasard(resultats[v["id_version"]])', "            pass")], f15_limites_du_hasard),
    ("S15c", "la raison se redit à la décision", FICHE, [("[decision_sans_redite(decision, o)]", "[decision]")], f15_limites_du_hasard),
    ("S15e", "un renvoi à une raison qui n'est pas au-dessus", FICHE, [('if raison and ("• " + raison).lower() in [x.lower() for x in dites] else', "if raison else")],
     f15_limites_du_hasard),
    ("S15d", "les familles mal jugées se taisent", FICHE, [('o += ["", FAMILLES_MAL_JUGEES]', "pass")], f15_limites_du_hasard),
    ("S15b", "les limites se taisent au détail", FICHE, [("o += limites_du_hasard(resultats[i]) if", "o += [] if")], f15_limites_du_hasard),
    ("S1", "la coupe 70/30 est retirée", FICHE, [(COUPE, "mj.operations_au_gain_juge(ops)")], f3_coupe),
    ("S1b", "la coupe et sa confrontation au circuit sont retirées", FICHE,
     [(COUPE, "mj.operations_au_gain_juge(ops)"), (COMPTE, "    if False and abs(")], f3_coupe),
    ("S1c", "le refus d'une opération achetée après la frontière est retiré", FICHE,
     [('partie(mj, ops, seances, horizon, frontiere)[1] or {"n": 0}', "{}"), (COMPTE, "    if False and abs(")], f3_coupe),
    ("S2", "le choix lit la période entière", FICHE,
     [('("operations_70", "gain_net_euros_70", "reuss', '("operations", "gain_net_euros", "reuss')], f2_choix),
    ("S2b", "une version sans durée maximale peut être choisie", FICHE,
     [('COMMUN.lire_horizon_ou_aucune(v["horizon"]) is not COMMUN.HORIZON_AUCUNE]', "True]")], f2_choix),
    ("S2c", "une version sans stop peut être choisie", FICHE,
     [('and not COMMUN.est_le_mot_du_stop_aucun(v["sl"])\n', "\n")], f2_choix),
    ("S2d", "le minimum d'opérations ne compte plus", FICHE, [(">= C.FICHE_OPERATIONS_AU_MOINS", ">= 1")], f2_choix),
    ("S3", "la durée de toutes les opérations passe pour celle de l'objectif", FICHE,
     [('sorted(d for f, d in durees if f == "TP")', "sorted(d for f, d in durees)")], f1_calibrage),
    ("S3b", "« un jeton » mesure tous les signaux", FICHE, [("(C.UN_JETON, un)", '(C.UN_JETON, p["ops"])')], f1_calibrage),
    ("S3c", "le gain sans le glissement", FICHE, [("mj.coupure_70_30(mj.operations_au_gain_juge(ops)",
                                                  "mj.coupure_70_30(ops")], f1_calibrage),
    ("S4", "la version rejouée n'est plus confrontée au tableau", FICHE, [("    if lu != ecrit:", "    if False:")],
     f4_autre_version),
    ("S5", "l'avertissement « après coup » est retiré", FICHE,
     [("            if ORIGINE not in roles:", "            if False:")], f5_mots),
    ("S5b", "« sans stop » se dit comme « sans durée »", FICHE, [("    if sans_fin:\n        o.append", "    if sans_fin or sans_stop:\n        o.append")],
     f5_mots),
    ("S5d", "rien n'est retenu, et le réglage est dit retenu", FICHE, [("if retenues else \"le moins mauvais réglage\"", "")], f5_mots),
    ("S6", "le lanceur n'imprime plus la fiche", LANCEUR, [('            print("\\n" + fh.read())', "            fh.read()")],
     f6_avec_le_verdict),
    ("S6b", "le lanceur ne la range plus au carnet", LANCEUR, [("        CARNET.completer(carnet, ident, fichiers)\n", "")],
     f6_avec_le_verdict),
    ("S6c", "la fiche est refaite à chaque relance", LANCEUR,
     [('    if etat.get("fiche", {}).get("id_lancement") == ident and os', "    if False and os")],
     f6_avec_le_verdict),
    ("S7", "une fiche manquante passe pour un lancement complet", LANCEUR, [("    return code or 2\n", "    return code\n")],
     f7_echec),
    ("S7b", "le contrôle du carnet ne réclame plus la fiche", CARNET,
     [("                   if l[\"resultat\"] != C.CARNET_ABANDONNE and not any(", "                   if False and not any(")],
     f7_echec),
    ("S8", "« aucune opération » sort sans fiche", LANCEUR,
     [("                        rendre_la_fiche(ch, etat, code)\n", "")], f8_aucune_operation),
    ("S9", "une fiche écrase celle du carnet", CARNET, [("            for n in set(fichiers) & set(garde):",
                                                        "            for n in ():")], f9_ajout_seul),
    ("S2e", "le plancher de réussite ne compte plus à la présélection", FICHE, [("key=lambda i: (sous[i], -lus", "key=lambda i: (-lus")],
     f2_choix),
    ("S2f", "la limite de creux ne compte plus au classement", FICHE, [("        return (not reussite, not creux, -ou(", "        return (not reussite, -ou(")],
     f2_choix),
    ("S2g", "le gain constaté remplace le gain au pire", FICHE, [('-ou(m["gain_net_par_an_borne_basse_eur"], float("-inf"))', "0")], f2_choix),
    ("S12", "l'origine retenue n'est pas dite retenue", FICHE, [("(RETENUE, i in lue", "(RETENUE, i != origine and i in lue")], f12_retenues),
    ("S12b", "le classement se fait sur tous les signaux", FICHE, [("f[2][C.UN_JETON] for f in fiches if", "f[2][C.JETONS_ILLIMITES] for f in fiches if")],
     f12_retenues),
    ("S10c", "une frontière changée depuis le jeu passe", FICHE, [('                if p["frontiere"] != r["frontiere_70_30"]:', "                if False:")],
     f10_empechements),
    ("S9e", "une fausse fiche « aucune opération » est rangée", CARNET, [('        if nom.endswith(".csv") and not table and', "        if False and")],
     f9_ajout_seul),
    ("S7c", "la raison de l'échec n'est plus dite", LANCEUR, [("dit[-1] if dit else FICHE", "FICHE")], f7_echec),
    ("S5e", "un gain au pire positif fait dire « gagnant »", FICHE,
     [('"EN CLAIR : cette fiche ne prouve aucun gain.', '"EN CLAIR : %s' % 'ce réglage est gagnant.')], f5_mots),
    ("S5f", "la mise de tous les signaux se tait", FICHE, [("il faudrait jusqu'à %s € en même temps.", "%s.")], f5_mots),
    ("S5c", "les positions jamais vendues se taisent", FICHE, [('    if m["positions_jamais_vendues"]:\n        o.', "    if False:\n        o."),
      ('    if m["positions_jamais_vendues"]:\n        lignes.', "    if False:\n        lignes.")], f5_mots),
    ("S9d", "une fiche demandée à la main est rangée", CARNET, [('        if any("DEMANDÉE" in', '        if False and any("DEMANDÉE" in')],
     f9_ajout_seul),
    ("S11", "les fiches absentes sont dites en dernier", CARNET, [("    a_verifier[:0] = [", "    a_verifier += [")], f11_radar),
    ("S11b", "un texte effacé n'est pas refait", LANCEUR,
     [('os.path.isfile(\n            os.path.join(ch, etat["fiche"].get("texte") or "ABSENT")):', '"texte" in etat["fiche"]:')], f11_radar),
    ("S9b", "la fiche d'autres résultats est rangée", CARNET, [('        if {l["empreinte_des_resultats"] for l in table} - {',
                                                              '        if False and {l["empreinte_des_resultats"] for l in table} - {')],
     f9_ajout_seul),
    ("S9c", "l'ajout perd les fichiers déjà rangés", CARNET, [("for l in garde.values()]", "for l in ()]")], f9_ajout_seul),
    ("S10", "un fichier changé après son témoin est lu", FICHE, [("or V.sha(chemins[etape]) != t[etape][1]:", "or False:")],
     f10_empechements),
    ("S13", "la fourchette lit aussi les signaux sans CCI", FICHE, [("else fourchettes(avec, p", 'else fourchettes(p["ops"], p')], f13_fourchette),
    ("S13b", "la fourchette n'est plus dite au message", FICHE, [('        o += lignes_de_la_fourchette(mesures.get(FOURCHETTE, ())) if m["operations"] else []\n', "")],
     f13_fourchette),
    ("S13c", "le rappel « cela ne prouve aucun gain » est retiré", FICHE, [("sans recouvrement. Cela ne prouve aucun gain.", "sans recouvrement.")], f13_fourchette),
    ("S13d", "une période trop courte se tait", FICHE, [('            o.append("Selon le jour où l\'on commence (%s) :', '            0 and o.append("Selon le jour où l\'on commence (%s) :')], f13_fourchette),
    ("S13g", "les euros sont écrits à l'unité", FICHE, [("n(round(l[c], -2), 0, True)", "n(l[c], 0, True)")], f13_fourchette),
    ("S7d", "une fiche neuve sans sa fourchette est rangée", CARNET, [("        if neuve:\n", "        if False:\n")], f7_echec),
    ("S7e", "le lanceur ne dit pas que la fiche est neuve", LANCEUR, [("neuve=not vide", "neuve=False")], f7_echec),
    ("S14", "les comptes du tri ne sont plus confrontés", FICHE, [("(int(compte[1]), int(compte[2])) != (essayees, retenues)", "False")], f14_raison_du_tri),
    ("S14b", "la raison non mesurée se tait", FICHE, [("+ [m for m, _quoi in dites])", ")")], f14_raison_du_tri),
    ("S14c", "une position redevient la première", FICHE, [("reglage(v) + bloc_tous(tous)\n", "reglage(v)\n"),
      ('+ bloc_court(m, v["tp"])\n', '+ bloc_court(m, v["tp"]) + bloc_tous(tous)\n')], f5_mots),
    ("S14d", "« elle n'écarte aucune stratégie » est retiré", FICHE, [("C'est une information : elle n'écarte aucune stratégie. ", "")], f5_mots),
    ("S14e", "« une perte ici ne veut pas dire » est retiré", FICHE, [('Une perte ici ne veut pas dire que la "\n              "règle est mauvaise."', '"')], f5_mots),
    ("S14f", "« 1 départ sur 20 fait pire » est retiré", FICHE, [("Mauvais cas : 1 départ sur 20 fait pire. ", "")], f13_fourchette),
    ("S14g", "« la position ouverte à la fin » est retiré", FICHE, [("La position ouverte à la fin est comptée jusqu'à sa vente. ", "")], f13_fourchette),
    ("S14h", "le carnet oublie ce que le tri a écrit", CARNET, [(", C.PREFIXE_DE_LA_SORTIE_DU_TRI)) and", ")) and")], f9_ajout_seul),
    ("S13e", "le carnet oublie la fourchette", CARNET, [("f.startswith((C.PREFIXE_DE_LA_FICHE, C.PREFIXE_DE_LA_FOURCHETTE,", "f.startswith((C.PREFIXE_DE_LA_FICHE,")],
     f9_ajout_seul),
    ("S13f", "le mauvais cas et le bon cas sont échangés au message", FICHE, [('for c in ("mauvais_eur", "normal_eur", "bon_eur")), n(', 'for c in ("bon_eur", "normal_eur", "mauvais_eur")), n(')],
     f13_fourchette),
    ("S10b", "un jeu qui ne donne rien passe", FICHE,
     [('    raise V.Impossible("fiche : le jeu de %s', '    return dict(pris, ops=[])\n    raise V.Impossible("fiche : le jeu de %s'),
      ("    except Exception as e:   # noqa", "    except KeyError:\n        return 0\n    except Exception as e:   # noqa")],
     f10_empechements),
]


def jouer(E, racine, cas, dossier):
    """Joue un cas sur les programmes de `racine` ; rend (vrai/faux, détail). [rend: 2] ①–⑪ : un banc neuf ; une exception est
    un cas tombé ; efface `dossier` ; rend la main. [sort: non]"""
    try:
        return cas(Banc(E, racine, dossier))
    except Exception as e:   # noqa: BLE001
        return False, "%s: %s" % (type(e).__name__, str(e)[:200])
    finally:
        shutil.rmtree(dossier, ignore_errors=True)


def main(argv):
    """Rend le code de sortie. [rend: 1] ①–⑪ : voir l'en-tête ; rend la main. [sort: non]"""
    pos = [a for a in argv[1:] if not a.startswith("--")]
    seuls = [a[len("--seulement="):].split(",") for a in argv[1:] if a.startswith("--seulement=")]
    if len(pos) != 1 or len(seuls) > 1 or any(a.startswith("--") and a != "--sans-sabotages" and
                                             not a.startswith("--seulement=") for a in argv[1:]):
        print("usage : %s <source> [--sans-sabotages] [--seulement=S1,S2]" % argv[0])
        return 2
    source = os.path.abspath(pos[0])
    prog = os.path.join(source, "programmes")
    matiere = [VRAIES % m for m in ("OPERATIONS_" + V862, "SEANCES_" + V862, "LIGNES_RESULTATS_%s_E01" % SID,
                                    "LIGNES_COMBINATOIRE_%s_E01" % SID)]
    manque = [f for f in [os.path.join(prog, p) for p in (FICHE, CARNET, LANCEUR)] + matiere + [EPREUVE_DU_CARNET]
              if not os.path.isfile(f)]
    if manque or shutil.which("git") is None:
        print("❌ IMPOSSIBLE — absent : %s" % (manque or "git"))
        return 2
    sys.path.insert(0, prog)
    E = charger(EPREUVE_DU_CARNET, "epreuve_du_carnet")
    E.L = charger(E.EPREUVE_DU_LANCEUR, "epreuve_du_lanceur")
    E.L.SOURCE_DES_PROGRAMMES = prog
    travail = tempfile.mkdtemp(prefix="fiche_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    rouge = False
    try:
        for cas in CAS:
            ok, detail = jouer(E, source, cas, os.path.join(travail, cas.__name__))
            print("%s %s : %s" % ("✅" if ok else "❌", " ".join(cas.__doc__.split("[rend")[0].split()), detail), flush=True)
            rouge |= not ok
        for nom, quoi, cible, changes, cas in [] if "--sans-sabotages" in argv else SABOTAGES:
            if seuls and nom not in seuls[0]:
                continue
            texte = open(os.path.join(prog, cible), encoding="utf-8").read()
            for avant, apres in changes:
                if texte.count(avant) != 1:
                    print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois dans %s" % (nom, texte.count(avant), cible))
                    return 2
                texte = texte.replace(avant, apres)
            ast.parse(texte)
            sab = os.path.join(travail, "racine_" + nom)
            os.makedirs(os.path.join(sab, "programmes"))
            for f in os.listdir(source):
                if f not in ("programmes", ".git"):
                    os.symlink(os.path.join(source, f), os.path.join(sab, f))
            for f in os.listdir(prog):
                if f.endswith(".py") and f != cible:
                    os.symlink(os.path.join(prog, f), os.path.join(sab, "programmes", f))
            with open(os.path.join(sab, "programmes", cible), "w", encoding="utf-8") as fh:
                fh.write(texte)
            ok, detail = jouer(E, sab, cas, os.path.join(travail, nom))
            print("%s %s %s (%s) → %s" % ("❌" if ok else "✅", nom, quoi, cible, "AUCUN CAS NE TOMBE" if ok else
                                          "%s tombe : %s" % (cas.__name__, detail)), flush=True)
            rouge |= ok
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
