#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DE LA DÉCLARATION DATÉE À LA SECONDE (A-1288, A-1289 ; Ven 04-12-2026, Paris). Simulation uniquement :
aucune fiche n'est jouée, aucun cours n'est lu, le vrai fichier des déclarations est LU et jamais écrit.

LE SENS EN TÊTE — Jean-Luc a décidé (A-1288, A-1289, sur le superviseur R-759 du 04-12-2026 à 23h49) que la déclaration
datée se date À LA SECONDE et que l'attente vit DANS le déclarant : `DECLARER_UNE_STRATEGIE.preparer_une_declaration`
ne rend sa ligne qu'une fois la seconde de sa date finie. Raison : JOUER et le juge tronquent leur instant à la seconde
et retiennent la dernière déclaration datée STRICTEMENT avant lui (`CONTRATS_DES_FICHIERS.declaration_de_la_fiche`,
« date < limite »). À la minute, une déclaration écrite à 23:52:37 était datée 23:52 et un jeu lancé à 23:52:10, 27 s
AVANT elle, la retenait ; et un jeu lancé dans la seconde même de la date relisait EN SILENCE la déclaration précédente.
Ce fichier prouve huit propriétés, chacune avec un sabotage qui doit la faire rougir (R-731) :
S1 la forme de la date (AAAA-MM-JJTHH:MM:SS±HH:MM) · S2 la fenêtre de la même seconde fermée par l'écrivain, de façon
déterministe (appel calé à +0,01 s d'une seconde, horloge réelle) · S3 les anciennes lignes, à la minute, toujours lues
et jamais réécrites · S4 la comparaison stricte, à la lecture (CONTRATS) et au contrôle d'engagement (DECLARER) · S5 le
trou de la minute fermé · S6 k compté à la seconde de la déclaration · S7 l'attente calculée sur l'axe UTC (D1 : en heure murale, la
bascule d'hiver demandait 3600 s), au plus 1,01 s, et la ligne REFUSÉE si l'horloge a reculé pendant l'attente
(horloge et sommeil remplacés par des doublures : instantané, sans attente réelle) · S8 l'écrivain
`ajouter_une_declaration` REFUSE une date qui n'est pas à la seconde (minute, microseconde), SAUF la date recopiée
de la déclaration mère d'une version (A-1293, décision de Jean-Luc du 05-12-2026). Il reporte, contre l'écrivain réel, le cas et
les sabotages de la branche essai-e1t2 (attente posée dans l'outil d'épreuve, NON fusionnée : R-708, deux mises en
œuvre d'une même attente divergent toujours).

USAGE : python3 -B tests/EPREUVES_DE_LA_DECLARATION_A_LA_SECONDE_Ven_04-12-2026.py <racine> [--saboter | nom de sabotage]
CODE : 0 si Z0 (le code tel quel) est vert et que chaque sabotage joué fait rougir au moins un de ses cas visés ;
1 sinon ; 2 si une cible de sabotage est introuvable (ou présente plusieurs fois), un nom inconnu, une donnée réelle
manquante ou une condition du calage non tenue (R-734 : ce qui n'a pas pu tourner ne sort jamais 0).

① RÔLE — Prouver la réparation « déclaration datée à la seconde » et que chaque garde a des dents.
② CONTEXTE D'APPEL — À la main (moins de 2 minutes, règle A-1268) ; la certification lance chaque fichier de tests/ avec
  la racine, puis « --saboter ». Ce programme se relance lui-même en « --cas <copie> <racine> ».
③ ENTRÉE — La racine du dépôt ; « --saboter » (tous les sabotages) ou un nom de SABOTAGES, facultatif.
④ CONDITIONS D'ENTRÉE — Sous la racine : programmes/ (DECLARER_UNE_STRATEGIE.py, CONTRATS_DES_FICHIERS.py,
  JUGE_DES_STRATEGIES.py et leurs voisins) ; donnees/DECLARATIONS_DATEES.csv portant au moins deux lignes À LA MINUTE
  d'une même fiche ; le registre des stratégies ; git.
⑤ SORTIE — Le code de sortie dit en « CODE » ; une ligne par cas et par sabotage.
  [rend: 1]
⑥ TRAITEMENT — ① pour Z0 puis chaque sabotage : copier programmes/ dans un dossier temporaire, appliquer le sabotage
  (un texte présent UNE fois, sinon 2) · ② relancer ce programme en « --cas » sur la copie · ③ Z0 doit être tout vert ;
  un sabotage doit faire rougir au moins un des cas qu'il vise.
⑦ UNITÉ — Des instants en heure de Paris avec décalage ; des durées en secondes.
⑧ POURQUOI — R-731 (sabotages), R-732 (cas tirés de VRAIES lignes : les deux dernières lignes à la minute du vrai
  fichier et leur saisie, le vrai registre), R-734 (ce qui n'a pas pu tourner rend 2).
⑨ CE QUI CLOCHE — ① `empreintes_du_code` est remplacée par une doublure instantanée (les empreintes de la vraie ligne) :
  sans elle, ses 2 s environ rendraient le calage non déterministe ; l'empreinte réelle n'est pas éprouvée ici
  (EMPREINTE_DU_JUGE et B3 le font). ② S4b remplace `declaration_engagee` par une doublure qui rend la ligne datée à la
  seconde du regard : l'engagement par l'histoire git n'est pas éprouvé ici (B3, J_PORTE_D_ENTREE). ③ L'instant du jeu
  est formé comme JOUER et JUGER le forment (`isoformat(timespec="seconds")`), il n'est pas lu dans leur code. ④ S2
  repose sur l'horloge réelle : une machine assez chargée pour mettre plus de 0,9 s entre le calage et la lecture
  ferait passer le sabotage « attente retirée » pour vert ; la durée mesurée de l'appel est affichée et contrôlée.
  ⑤ Un jeu lancé EN PARALLÈLE pendant l'écriture n'est pas éprouvé : limite consignée au ⑨ de `declaration_de_la_fiche`.
  ⑥ S7 remplace `datetime` du module DECLARER, `time.time` et `time.sleep` par des doublures : il éprouve le calcul de
  l'attente, pas l'horloge système ; un recul d'horloge APRÈS le retour reste hors de portée.
⑩ EFFET — Écrit et efface des dossiers temporaires sous /tmp (préfixe SEC_) ; n'écrit rien sous la racine.
⑪ TERMINAISON — Chaque relance « --cas » est bornée à 120 secondes ; un dépassement compte comme rouge. Le calage
  attend au plus une dizaine de secondes.
  [sort: oui — code de sortie]
"""
import csv, importlib.util, io, json, math, os, re, shutil, subprocess, sys, tempfile, time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ICI = os.path.abspath(__file__)
PARIS = ZoneInfo("Europe/Paris")
DECL = "programmes/DECLARER_UNE_STRATEGIE.py"
CONTRATS = "programmes/CONTRATS_DES_FICHIERS.py"
FORME_A_LA_SECONDE = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d"
FORME_A_LA_MINUTE = r"\d{4}-\d\d-\d\dT\d\d:\d\d[+-]\d\d:\d\d"

REECRIRE_LES_ANCIENNES = (DECL, '    nouveau = avant + (b"" if',
                          '    nouveau = re.sub(rb"(T\\d\\d:\\d\\d)([+-]\\d\\d:\\d\\d,)", rb"\\1:00\\2", avant) '
                          '+ (b"" if')
# LES SABOTAGES : nom → ([(fichier, texte présent UNE fois, remplacement)], cas visés). Chacun retire ce qu'un cas teste.
SABOTAGES = {
    # S1, S5, S6 : l'écrivain revenu à la minute (l'état d'avant la réparation)
    "SA1_ecrivain_a_la_minute": ([(DECL, 'instant.isoformat(timespec="seconds")',
                                   'instant.isoformat(timespec="minutes")')], ("S1", "S5", "S6")),
    "SA2_ecrivain_a_la_microseconde": ([(DECL, 'instant.isoformat(timespec="seconds")',
                                         'instant.isoformat(timespec="microseconds")')], ("S1",)),
    # S2 : le cas de la branche essai-e1t2, reporté contre l'écrivain réel
    "SA3_attente_retiree": ([(DECL, "time.sleep(min(max(0.0, reste), 1.0) + 0.01)", "pass")], ("S2", "S7a")),
    "SA4_seuil_sans_la_seconde": ([(DECL, "math.floor(instant.timestamp()) + 1",
                                    "math.floor(instant.timestamp())")], ("S2",)),
    "SA5_attente_fixe": ([(DECL, "time.sleep(min(max(0.0, reste), 1.0) + 0.01)", "time.sleep(1.01)")], ("S2",)),
    # S7 : l'attente sur l'axe UTC, plafonnée, vérifiée après le sommeil (D1, superviseur R-759 du 05-12-2026)
    "SA9_calcul_en_heure_murale": ([(DECL, "reste = fin - time.time()",
                                     "from datetime import timedelta; reste = (instant.replace(microsecond=0) + "
                                     "timedelta(seconds=1) - datetime.now(instant.tzinfo)).total_seconds()")],
                                   ("S7a",)),
    "SA10_plafond_retire": ([(DECL, "min(max(0.0, reste), 1.0)", "max(0.0, reste)")], ("S7c",)),
    "SA11_verification_retiree": ([(DECL, "if time.time() < fin:", "if False:")], ("S7c",)),
    # S8 : le refus des dates qui ne sont pas à la seconde (A-1293)
    "SA13_refus_retire": ([(DECL, "if not re.fullmatch(", "if False and not re.fullmatch(")], ("S8a", "S8b")),
    "SA14_exception_elargie": ([(DECL, "if date != date_de_la_mere:", "if date_de_la_mere is None:")], ("S8e",)),
    "SA12_ancre_sur_une_autre_lecture": ([(DECL, "fin = math.floor(instant.timestamp()) + 1",
                                           "fin = math.floor(time.time()) + 1")], ("S7d",)),
    # S3 : l'écrivain qui réécrit les anciennes lignes à la seconde (l'append only rompu)
    "SA6_anciennes_reecrites": ([REECRIRE_LES_ANCIENNES], ("S3b",)),
    # le même, la garde interne de l'écrivain retirée : c'est alors la comparaison à l'octet de S3b qui doit mordre
    "SA6b_anciennes_reecrites_sans_garde": ([REECRIRE_LES_ANCIENNES,
                                             (DECL, 'if not relu.startswith(avant.rstrip(b"\\n")):', "if False:")],
                                            ("S3b",)),
    # S4 : les deux comparaisons strictes
    "SA7_lecture_inferieur_ou_egal": ([(CONTRATS, "        if date < limite:\n            retenue = ligne",
                                        "        if date <= limite:\n            retenue = ligne")], ("S4a",)),
    "SA8_engagement_superieur_strict": ([(DECL, 'if datetime.fromisoformat(ligne.get("date_declaration") or "") >= limite:',
                                          'if datetime.fromisoformat(ligne.get("date_declaration") or "") > limite:')],
                                        ("S4b",)),
}


class Introuvable(Exception):
    """Une donnée réelle ou une condition du calage manque : le cas ne peut pas tourner (code 2, R-734).
    ① RÔLE — distinguer « n'a pas pu tourner » de « rouge ». ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — un message.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — —. [rend: 0] ⑥ TRAITEMENT — —. ⑦ UNITÉ — —. ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — —. [sort: non]"""


def charger(dossier, nom):
    """Charge un programme de `dossier` par son chemin.
    ① RÔLE — charger le code éprouvé (copie sabotée ou non). ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — `dossier` : un
    dossier programmes/ · `nom` : le nom du module. ④ CONDITIONS D'ENTRÉE — le dossier porte le module et ses voisins.
    ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT — mettre le dossier en tête du chemin d'import, charger.
    ⑦ UNITÉ — —. ⑧ POURQUOI — chaque relance « --cas » est un processus neuf : aucun module d'une autre copie en cache.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — modifie sys.path et sys.modules. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    if dossier not in sys.path:
        sys.path.insert(0, dossier)
    if nom in sys.modules:
        return sys.modules[nom]
    spec = importlib.util.spec_from_file_location(nom, os.path.join(dossier, nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    sys.modules[nom] = m
    spec.loader.exec_module(m)
    return m


def instant_du_jeu():
    """L'instant d'un jeu lancé maintenant, formé comme JOUER (l. « _instant = … ») et JUGER le forment.
    ① RÔLE — la lecture à l'heure d'un jeu. ② CONTEXTE D'APPEL — S2. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : un texte ISO à la seconde, avec décalage. [rend: 1] ⑥ TRAITEMENT — horloge de Paris,
    tronquée à la seconde. ⑦ UNITÉ — un instant. ⑧ POURQUOI — c'est la troncature qui ouvre la fenêtre de la seconde.
    ⑨ CE QUI CLOCHE — recopie la forme, ne la lit pas dans JOUER (⑨ ③ de l'en-tête). ⑩ EFFET — lit l'horloge.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    return datetime.now(PARIS).isoformat(timespec="seconds")


def caler(fraction, secondes_permises=range(2, 56)):
    """Dort jusqu'à ce que l'horloge soit à `fraction` de seconde après une seconde entière permise.
    ① RÔLE — rendre S2 déterministe : l'appel commence juste après le début d'une seconde. ② CONTEXTE D'APPEL — S2.
    ③ ENTRÉE — `fraction` : la part de seconde visée (0.01 = +10 ms) · `secondes_permises` : les secondes de la minute
    où l'appel peut commencer (2 à 55 : S5 joue « une seconde avant » dans la même minute, S6 pose un commit une seconde
    avant et une seconde après, dans la même minute). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : l'heure
    atteinte. [rend: 1] ⑥ TRAITEMENT — dormir jusqu'à la prochaine seconde entière + `fraction`, calculée sur l'axe UTC
    (`time.time`), recommencer tant que la seconde n'est pas permise. ⑦ UNITÉ — secondes. ⑧ POURQUOI — voir ① ; l'axe
    UTC parce qu'une soustraction de deux heures de Paris se fait en heure murale et dormirait une heure à la bascule
    d'hiver (même défaut que D1, superviseur R-759 du 05-12-2026). ⑨ CE QUI CLOCHE — suppose que l'horloge ne recule
    pas. ⑩ EFFET — dort au plus une dizaine de secondes. ⑪ TERMINAISON — Rend la main ; boucle bornée à 70 tours.
    [sort: non]"""
    for _ in range(70):
        time.sleep(max(0.0, math.floor(time.time()) + 1 + fraction - time.time()))   # axe UTC (D1, 05-12-2026)
        heure = datetime.now(PARIS)
        if heure.second in secondes_permises:
            return heure
    raise Introuvable("calage impossible en 70 tours")


def cas(copie, racine):
    """Joue S1 à S8 avec le code de `copie/programmes` sur des données tirées de `racine`.
    ① RÔLE — les cas. ② CONTEXTE D'APPEL — `main` en « --cas ». ③ ENTRÉE — `copie` : un dossier qui porte programmes/
    (le code éprouvé) · `racine` : le dépôt, source des vraies données (LUES seulement). ④ CONDITIONS D'ENTRÉE — celles
    de l'en-tête. ⑤ SORTIE — UNE valeur : la liste des [nom, vert, détail]. [rend: 1] ⑥ TRAITEMENT — bâtir un faux dépôt
    avec le vrai fichier des déclarations et le vrai registre, jouer chaque groupe, l'effacer. ⑦ UNITÉ — —. ⑧ POURQUOI —
    R-731, R-732. ⑨ CE QUI CLOCHE — une exception dans un groupe le rend rouge, avec son message ; Introuvable remonte
    (code 2). ⑩ EFFET — écrit et efface /tmp/SEC_*. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    prog = os.path.join(copie, "programmes")
    D = charger(prog, "DECLARER_UNE_STRATEGIE")
    C = sys.modules["CONTRATS_DES_FICHIERS"]
    JS = charger(prog, "JUGE_DES_STRATEGIES")          # chargé AVANT le calage : son import est long
    res = []

    def ok(nom, vert, det=""):
        """Note un cas. ① RÔLE — un résultat. ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — `nom`, `vert`, `det`.
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune valeur. [rend: 0] ⑥ TRAITEMENT — ajouter. ⑦ UNITÉ — —.
        ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — modifie `res`. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        res.append([nom, bool(vert), str(det)[:300]])

    def essai(nom, f):
        """Joue un groupe ; une exception le rend rouge. ① RÔLE — isoler. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — `nom`,
        `f`. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune valeur. [rend: 0] ⑥ TRAITEMENT — appeler. ⑦ UNITÉ — —.
        ⑧ POURQUOI — un sabotage qui fait lever doit rougir. ⑨ CE QUI CLOCHE — Introuvable n'est pas un rouge : il
        remonte. ⑩ EFFET — modifie `res`. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        try:
            f()
        except Introuvable:
            raise
        except Exception as ex:                       # noqa: BLE001 — tout échec est un rouge
            ok(nom + " (exception)", False, "%s: %s" % (type(ex).__name__, ex))

    # LES VRAIES LIGNES (R-732) : les deux dernières lignes À LA MINUTE d'une même fiche, dans l'ordre du fichier
    vrai_fichier = os.path.join(racine, C.DECLARATIONS_DATEES)
    with open(vrai_fichier, "rb") as f:
        octets_reels = f.read()
    lignes = list(csv.DictReader(io.StringIO(octets_reels.decode("utf-8-sig"))))
    a_la_minute = [l for l in lignes if re.fullmatch(FORME_A_LA_MINUTE, l["date_declaration"])]
    if len(a_la_minute) < 2:
        raise Introuvable("moins de deux lignes à la minute au vrai fichier")
    derniere = a_la_minute[-1]
    fiche = derniere["fiche_id"]
    precedentes = [l for l in a_la_minute[:-1] if l["fiche_id"] == fiche]
    if not precedentes:
        raise Introuvable("aucune ligne à la minute avant la dernière pour %s" % fiche)
    precedente = precedentes[-1]
    saisie = {c: derniere.get(c, "") for c in C.DECLARATION_DATEE if c not in C.CHAMPS_CALCULES_DE_LA_DECLARATION}
    empreintes = (derniere["empreinte_code_juge"], derniere["empreinte_code_signal"])

    def doublure_des_empreintes(_racine, _module):
        """Les empreintes de la vraie ligne, instantanément (⑨ ① de l'en-tête). ① RÔLE — retirer les 2 s du calcul.
        ② CONTEXTE D'APPEL — `preparer_une_declaration`, `lire_la_declaration`. ③ ENTRÉE — ignorée. ④ — . ⑤ DEUX
        valeurs. [rend: 2] ⑥ rendre. ⑦ —. ⑧ calage déterministe. ⑨ —. ⑩ aucun. ⑪ Rend la main. [sort: non]"""
        return empreintes
    D.empreintes_du_code = doublure_des_empreintes

    d = tempfile.mkdtemp(prefix="SEC_depot_")
    try:
        for f in (C.DECLARATIONS_DATEES, C.REGISTRE_DES_STRATEGIES):
            os.makedirs(os.path.dirname(os.path.join(d, f)), exist_ok=True)
            shutil.copy(os.path.join(racine, f), os.path.join(d, f))
        # 06-12-2026 : la copie s'arrête à la DERNIÈRE LIGNE À LA MINUTE (incluse). Les vraies lignes écrites après elle
        # par le programme sont datées à la seconde (redéclaration d'IND-001 du 06-12-2026 09h11, A-1350) ; l'épreuve
        # éprouve le passage de la minute à la seconde et suppose que sa propre écriture suit la dernière ligne à la
        # minute — garder les lignes à la seconde fausserait S2c, S5 et S8d sans rien dire du code.
        texte = octets_reels.decode("utf-8-sig").splitlines(True)
        coupe = 1 + lignes.index(derniere) + 1   # en-tête + lignes jusqu'à « derniere » incluse
        if coupe < len(texte):
            with open(os.path.join(d, C.DECLARATIONS_DATEES), "w", encoding="utf-8", newline="") as f:
                f.write("".join(texte[:coupe]))
        etat = {}

        def s1_s2():
            # S2 : l'appel calé à +0,01 s d'une seconde ; l'instant du jeu est lu JUSTE APRÈS l'ajout
            etat.update(appel=caler(0.01))        # L'HEURE RÉELLE DE L'APPEL (S5, S6), pas la date écrite
            debut = time.monotonic()
            ligne = D.preparer_une_declaration(d, dict(saisie))
            duree = time.monotonic() - debut
            etat.update(ligne=ligne)
            D.ajouter_une_declaration(d, ligne)
            jeu = instant_du_jeu()
            ok("S1 forme de la date rendue par l'écrivain : AAAA-MM-JJTHH:MM:SS±HH:MM",
               re.fullmatch(FORME_A_LA_SECONDE, ligne["date_declaration"]) is not None, ligne["date_declaration"])
            vue = C.declaration_de_la_fiche(d, fiche, jeu)
            ok("S2a jeu lancé juste après le retour (%s) : la NOUVELLE ligne (%s), ni la précédente ni None"
               % (jeu, ligne["date_declaration"]),
               vue is not None and vue["date_declaration"] == ligne["date_declaration"],
               None if vue is None else vue["date_declaration"])
            ok("S2b l'appel calé à +0,01 s attend la fin de sa seconde : durée entre 0,95 et 1,5 s",
               0.95 <= duree <= 1.5, "%.3f s" % duree)
            # le défaut existe : un jeu DANS la seconde de la date relit la précédente (sinon S2a ne prouve rien)
            dans = C.declaration_de_la_fiche(d, fiche, ligne["date_declaration"])
            ok("S2c contrôle du défaut : à la seconde même de la date, la lecture rend la ligne PRÉCÉDENTE (%s)"
               % derniere["date_declaration"],
               dans is not None and dans["date_declaration"] == derniere["date_declaration"],
               None if dans is None else dans["date_declaration"])
            # une heure déjà avancée dans sa seconde n'attend que le reste (jamais une seconde entière fixe)
            caler(0.6)
            debut = time.monotonic()
            D.preparer_une_declaration(d, dict(saisie))
            duree2 = time.monotonic() - debut
            ok("S2d l'appel calé à +0,6 s n'attend que le reste de sa seconde : durée entre 0,3 et 0,6 s",
               0.3 <= duree2 <= 0.6, "%.3f s" % duree2)
        essai("S1-S2", s1_s2)
        def s7():
            # joué AVANT le retour anticipé : S7 ne dépend pas de la ligne de S2 (un sabotage qui fait lever S2 ne
            # doit pas le masquer)
            # instants POSTÉRIEURS à la règle d'univers de la vraie fiche (sinon `defauts_d_une_declaration` refuse) :
            # bascules de 2027 ; horloge figée (D1, superviseur R-759 du 05-12-2026) : `datetime.now` du module
            # DECLARER rend l'horloge puis la fait avancer de `pas` ; `time.time` la lit ; `time.sleep` note la durée et l'ajoute, plus `saut`
            horloge = {"t": 0.0, "pas": 0.0, "saut": 0.0}
            sommeils = []

            class Horloge(datetime):
                """Doublure de `datetime` dans DECLARER. ① RÔLE — l'horloge figée. ② CONTEXTE D'APPEL — S7.
                ③ ENTRÉE — —. ④ — . ⑤ —. [rend: 0] ⑥ —. ⑦ —. ⑧ calcul sans attente réelle. ⑨ —. ⑩ —. ⑪ —.
                [sort: non]"""
                @classmethod
                def now(cls, tz=None):
                    """L'heure figée, puis avance de `pas`. ① RÔLE — lire l'horloge. ② CONTEXTE D'APPEL — DECLARER.
                    ③ ENTRÉE — `tz`. ④ —. ⑤ UNE valeur : un datetime. [rend: 1] ⑥ lire, avancer. ⑦ secondes UTC.
                    ⑧ —. ⑨ —. ⑩ modifie `horloge`. ⑪ Rend la main. [sort: non]"""
                    v = datetime.fromtimestamp(horloge["t"], tz)
                    horloge["t"] += horloge["pas"]
                    return v

            def dormir(s):
                """Doublure de `time.sleep`. ① RÔLE — noter le sommeil. ② CONTEXTE D'APPEL — DECLARER. ③ ENTRÉE — `s`.
                ④ —. ⑤ aucune valeur. [rend: 0] ⑥ noter, avancer. ⑦ secondes. ⑧ —. ⑨ —. ⑩ modifie `horloge`.
                ⑪ Rend la main. [sort: non]"""
                sommeils.append(s)
                horloge["t"] += s + horloge["saut"]

            vrais = (D.datetime, time.time, time.sleep)
            D.datetime, time.time, time.sleep = Horloge, (lambda: horloge["t"]), dormir
            try:
                def jouer_a(t0, pas, saut=0.0):
                    """Un appel sur horloge figée. ① RÔLE — jouer un instant. ② CONTEXTE D'APPEL — S7. ③ ENTRÉE — `t0`
                    (secondes UTC), `pas`, `saut` (secondes). ④ —. ⑤ QUATRE valeurs : ligne ou None, refus, horloge au
                    retour, sommeils. [rend: 4] ⑥ régler, appeler. ⑦ secondes. ⑧ —. ⑨ —. ⑩ modifie `horloge`.
                    ⑪ Rend la main. [sort: non]"""
                    horloge.update(t=t0, pas=pas, saut=saut)
                    del sommeils[:]
                    try:
                        return D.preparer_une_declaration(d, dict(saisie)), "", horloge["t"], list(sommeils)
                    except ValueError as ex:
                        return None, str(ex), horloge["t"], list(sommeils)

                def borne(z):
                    """Un seul sommeil, entre 0,01 et 1,01 s. ① RÔLE — la borne de ⑥ ⑥. ② CONTEXTE D'APPEL — S7.
                    ③ ENTRÉE — `z` : les sommeils. ④ —. ⑤ UNE valeur : un booléen. [rend: 1] ⑥ comparer. ⑦ secondes.
                    ⑧ —. ⑨ —. ⑩ aucun. ⑪ Rend la main. [sort: non]"""
                    return len(z) == 1 and 0.01 <= z[0] <= 1.01

                for nom, iso, attendue in (
                        ("S7a bascule d'hiver", "2027-10-31T00:59:59.7+00:00", "2027-10-31T02:59:59+02:00"),
                        ("S7b bascule d'été", "2027-03-28T00:59:59.7+00:00", "2027-03-28T01:59:59+01:00")):
                    t0 = datetime.fromisoformat(iso).timestamp()
                    l7, refus, t_fin, z = jouer_a(t0, 0.3)
                    ecrite = None if l7 is None else l7["date_declaration"]
                    passee = l7 is not None and t_fin >= datetime.fromisoformat(ecrite).timestamp() + 1
                    # « maintenant » tombe pile sur la fin de la seconde : il reste 0 s, le sommeil vaut 0,01 s (la
                    # marge). Exiger 0,01 et non « au plus 1,01 » : le plafond masquerait un calcul mural (SA9).
                    ok("%s : instant %s, « maintenant » 0,3 s après → date %s, UN sommeil de 0,01 s, horloge passée "
                       "la seconde de la date au retour" % (nom, iso, attendue),
                       ecrite == attendue and len(z) == 1 and abs(z[0] - 0.01) < 1e-3 and passee,
                       (ecrite, refus, z, t_fin - t0))
                # recul d'une heure entre la date et l'attente : refus, sommeil plafonné
                t0 = datetime.fromisoformat("2027-10-31T01:00:10.5+00:00").timestamp()
                l7, refus, t_fin, z = jouer_a(t0, -3600.0)
                ok("S7c horloge qui recule d'une heure : ValueError « reculé », un sommeil entre 0,01 et 1,01 s",
                   l7 is None and "reculé" in refus and borne(z), (refus, z))
                # arrondi à la microseconde : la date écrite est la seconde N+1, la fin doit être N+2
                n = 1800000000
                if datetime.fromtimestamp(n + 0.9999996, PARIS).timestamp() != n + 1:   # condition de la machine
                    raise Introuvable("S7d : fromtimestamp n'arrondit pas %d,9999996 à la seconde suivante" % n)
                l7, refus, t_fin, z = jouer_a(n + 0.9999996, 0.0)
                ecrite = None if l7 is None else datetime.fromisoformat(l7["date_declaration"]).timestamp()
                ok("S7d instant %d,9999996 (date écrite à la seconde %d par arrondi) : rendue seulement après la "
                   "fin de la seconde ÉCRITE" % (n, n + 1),
                   ecrite == n + 1 and t_fin >= n + 2 and borne(z), (refus, z, t_fin - n))
            finally:
                D.datetime, time.time, time.sleep = vrais
        essai("S7", s7)

        def s8():
            # A-1293 : chaque cas sur un faux dépôt NEUF (vrai fichier des déclarations, vrai registre) ; une VERSION y
            # est ajoutée au registre : la vraie ligne de la fiche `fiche`, identifiant changé, marque de moulinette
            # dans la colonne du contrat (R-732 : la mère et ses dates à la minute sont les vraies)
            DLV = charger(prog, "DECLARER_LES_VERSIONS")
            version = fiche + "-VHIVER"

            def depot():
                """Un faux dépôt neuf, avec la version. ① RÔLE — isoler chaque cas. ② CONTEXTE D'APPEL — S8.
                ③ ENTRÉE — —. ④ —. ⑤ UNE valeur : le dossier. [rend: 1] ⑥ copier, ajouter la version au registre.
                ⑦ —. ⑧ un cas ne voit pas l'écriture d'un autre. ⑨ —. ⑩ écrit /tmp/SEC_s8_*. ⑪ Rend la main.
                [sort: non]"""
                d8 = tempfile.mkdtemp(prefix="SEC_s8_")
                for f in (C.DECLARATIONS_DATEES, C.REGISTRE_DES_STRATEGIES):
                    os.makedirs(os.path.dirname(os.path.join(d8, f)), exist_ok=True)
                    shutil.copy(os.path.join(racine, f), os.path.join(d8, f))
                # le vrai fichier coupé à sa dernière ligne à la minute (06-12-2026, même raison que plus haut ;
                # pas la copie `d`, où S1 a déjà écrit sa propre ligne)
                with open(os.path.join(d8, C.DECLARATIONS_DATEES), "w", encoding="utf-8", newline="") as f:
                    f.write("".join(octets_reels.decode("utf-8-sig").splitlines(True)[:1 + lignes.index(derniere) + 1]))
                chemin = os.path.join(d8, C.REGISTRE_DES_STRATEGIES)
                with open(chemin, encoding="utf-8-sig", newline="") as f:
                    texte = f.read()
                lus = list(csv.DictReader(io.StringIO(texte)))
                mere_au_registre = [r for r in lus if r["id"] == fiche][-1]
                tampon = io.StringIO()
                csv.DictWriter(tampon, fieldnames=list(lus[0]), lineterminator="\n").writerow(dict(
                    mere_au_registre, id=version,
                    **{C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: "%s %s E01" % (C.MARQUE_DE_MOULINETTE, fiche)}))
                with open(chemin, "a", encoding="utf-8", newline="") as f:
                    f.write(("" if texte.endswith("\n") else "\n") + tampon.getvalue())
                return d8

            def ecrire(ligne8, appel=None):
                """Écrit dans un dépôt neuf ; rend (accepté, date relue ou refus). ① RÔLE — un cas. ② CONTEXTE
                D'APPEL — S8. ③ ENTRÉE — `ligne8` ou `appel` (une fonction du dépôt). ④ —. ⑤ DEUX valeurs.
                [rend: 2] ⑥ écrire, relire la dernière ligne. ⑦ —. ⑧ —. ⑨ —. ⑩ écrit puis efface /tmp/SEC_s8_*.
                ⑪ Rend la main. [sort: non]"""
                d8 = depot()
                try:
                    try:
                        (appel or (lambda r: D.ajouter_une_declaration(r, ligne8)))(d8)
                    except ValueError as ex:
                        return False, str(ex)
                    with open(os.path.join(d8, C.DECLARATIONS_DATEES), encoding="utf-8-sig") as f:
                        der = list(csv.DictReader(f))[-1]
                    return True, (der["fiche_id"], der["date_declaration"])
                finally:
                    shutil.rmtree(d8, ignore_errors=True)

            base = {c: derniere.get(c, "") for c in C.DECLARATION_DATEE}
            for nom, date, attendu in (("S8a date à la minute", "2026-12-05T00:20+01:00", False),
                                       ("S8b date à la microseconde", "2026-12-05T00:20:00.123456+01:00", False),
                                       ("S8c date à la seconde", "2026-12-05T00:20:30+01:00", True)):
                accepte, det = ecrire(dict(base, date_declaration=date))
                ok("%s (%s), fiche %s qui n'est pas une version : %s"
                   % (nom, date, fiche, "ACCEPTÉE" if attendu else "REFUSÉE (A-1293)"),
                   accepte == attendu and (attendu or "A-1293" in det), det)
            # S8d : le vrai chemin, DECLARER_LES_VERSIONS, recopie la date à la minute de la mère
            accepte, det = ecrire(None, lambda r: DLV.declarer_les_versions(r, [version]))
            ok("S8d version %s déclarée par DECLARER_LES_VERSIONS : recopie la date à la minute de sa mère (%s), "
               "ACCEPTÉE" % (version, derniere["date_declaration"]),
               accepte and det == (version, derniere["date_declaration"]), det)
            # S8e : une version datée à la minute, mais une AUTRE minute que sa mère
            autre = (datetime.fromisoformat(derniere["date_declaration"]) + timedelta(minutes=1)).isoformat(
                timespec="minutes")
            accepte, det = ecrire(dict(base, fiche_id=version, date_declaration=autre))
            ok("S8e version %s datée à la minute %s, DIFFÉRENTE de sa mère (%s) : REFUSÉE (A-1293)"
               % (version, autre, derniere["date_declaration"]), not accepte and "A-1293" in det, det)
        essai("S8", s8)

        if "ligne" not in etat:
            return res
        ligne, t = etat["ligne"], datetime.fromisoformat(etat["ligne"]["date_declaration"])
        # l'heure réelle de l'appel, tronquée à la seconde : S5 et S6 la prennent, et non la date écrite, pour qu'un
        # écrivain saboté (date à la minute) se voie au lieu de déplacer le cas avec lui
        appel = etat["appel"].replace(microsecond=0)

        def s3():
            t_min = datetime.fromisoformat(derniere["date_declaration"])
            attendus = [(t_min - timedelta(seconds=1), precedente), (t_min, precedente),
                        (t_min + timedelta(seconds=1), derniere)]
            for instant, attendue in attendus:
                vue = C.declaration_de_la_fiche(racine, fiche, instant.isoformat(timespec="seconds"))
                ok("S3a vraie ligne à la minute %s, regard à %s : la ligne %s"
                   % (derniere["date_declaration"], instant.isoformat(timespec="seconds"), attendue["date_declaration"]),
                   vue is not None and vue["date_declaration"] == attendue["date_declaration"],
                   None if vue is None else vue["date_declaration"])
            # un ajout par l'écrivain sur une copie NEUVE du vrai fichier (indépendant de S2)
            d2 = tempfile.mkdtemp(prefix="SEC_s3_")
            try:
                for f in (C.DECLARATIONS_DATEES, C.REGISTRE_DES_STRATEGIES):
                    os.makedirs(os.path.dirname(os.path.join(d2, f)), exist_ok=True)
                    shutil.copy(os.path.join(racine, f), os.path.join(d2, f))
                try:
                    D.ajouter_une_declaration(d2, ligne)
                    refus = ""
                except ValueError as ex:
                    refus = str(ex)
                with open(os.path.join(d2, C.DECLARATIONS_DATEES), "rb") as f:
                    apres = f.read()
            finally:
                shutil.rmtree(d2, ignore_errors=True)
            ok("S3b après l'ajout d'une ligne à la seconde, les lignes réelles restent un préfixe EXACT à l'octet "
               "(append only) et l'écrivain ne refuse pas",
               refus == "" and apres.startswith(octets_reels) and len(apres) > len(octets_reels),
               "refus « %s » ; %d octets réels, %d après" % (refus, len(octets_reels), len(apres)))
        essai("S3", s3)

        def s4():
            nouvelle = ligne["date_declaration"]
            a_t = C.declaration_de_la_fiche(d, fiche, t.isoformat(timespec="seconds"))
            a_t1 = C.declaration_de_la_fiche(d, fiche, (t + timedelta(seconds=1)).isoformat(timespec="seconds"))
            ok("S4a ligne datée %s, regard à la même seconde : NON retenue (comparaison stricte)" % nouvelle,
               a_t is None or a_t["date_declaration"] != nouvelle, None if a_t is None else a_t["date_declaration"])
            ok("S4a ligne datée %s, regard une seconde après : retenue" % nouvelle,
               a_t1 is not None and a_t1["date_declaration"] == nouvelle,
               None if a_t1 is None else a_t1["date_declaration"])
        essai("S4a", s4)

        def s4b():
            # la ligne ENGAGÉE est datée à la seconde du regard (doublure de `declaration_engagee`, ⑨ ② de l'en-tête)
            vraie = D.declaration_engagee
            D.declaration_engagee = lambda _r, _f, _e: (dict(ligne), "doublure S4b")
            try:
                a_t = D.lire_la_declaration(d, fiche, t.isoformat(timespec="seconds"))
                a_t1 = D.lire_la_declaration(d, fiche, (t + timedelta(seconds=1)).isoformat(timespec="seconds"))
            finally:
                D.declaration_engagee = vraie
            phrase = "datée à l'instant du regard ou après"
            ok("S4b lire_la_declaration : ligne engagée datée À la seconde du regard → défaut « %s »" % phrase,
               phrase in json.dumps(a_t, ensure_ascii=False), a_t.get("raisons"))
            ok("S4b lire_la_declaration : regard une seconde après → pas ce défaut",
               phrase not in json.dumps(a_t1, ensure_ascii=False), a_t1.get("raisons"))
        essai("S4b", s4b)

        def s5():
            # la déclaration est écrite à la seconde s (2 ≤ s ≤ 55, `caler`) ; un jeu une seconde AVANT, même minute
            avant = (appel - timedelta(seconds=1)).isoformat(timespec="seconds")
            debut_de_minute = appel.replace(second=0).isoformat(timespec="seconds")
            for instant in (avant, debut_de_minute):
                vue = C.declaration_de_la_fiche(d, fiche, instant)
                ok("S5 déclaration écrite à %s, jeu à %s (avant elle, même minute) : NON retenue"
                   % (appel.isoformat(), instant),
                   vue is not None and vue["date_declaration"] == derniere["date_declaration"],
                   None if vue is None else vue["date_declaration"])
        essai("S5", s5)

        def s6():
            # dépôt git jetable : trois versions du VRAI registre, commits une heure avant, une seconde avant et une
            # seconde après la date de la déclaration ; k doit compter le registre de la seconde avant
            g_dir = tempfile.mkdtemp(prefix="SEC_k_")
            try:
                with open(os.path.join(racine, C.REGISTRE_DES_STRATEGIES), encoding="utf-8") as f:
                    reg = f.read().splitlines(True)
                if len(reg) < 4:
                    raise Introuvable("registre des stratégies trop court")
                if appel.second < 2 or appel.second > 57:
                    raise Introuvable("appel hors calage : %s" % appel.isoformat())
                quand = [appel - timedelta(hours=1), appel - timedelta(seconds=1), appel + timedelta(seconds=1)]
                os.makedirs(os.path.join(g_dir, os.path.dirname(C.REGISTRE_DES_STRATEGIES)), exist_ok=True)

                def g(*a, date=None):
                    """git jetable. ① RÔLE — bâtir l'histoire. ② CONTEXTE D'APPEL — S6. ③ ENTRÉE — `a`, `date`.
                    ④ CONDITIONS D'ENTRÉE — git. ⑤ SORTIE — aucune valeur. [rend: 0] ⑥ lancer. ⑦ —. ⑧ —. ⑨ —.
                    ⑩ écrit dans le dépôt jetable. ⑪ Rend la main. [sort: non]"""
                    env = dict(os.environ, GIT_AUTHOR_NAME="sec", GIT_AUTHOR_EMAIL="sec@x", GIT_COMMITTER_NAME="sec",
                               GIT_COMMITTER_EMAIL="sec@x", GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1")
                    if date:
                        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
                    subprocess.run(["git", "-C", g_dir] + list(a), capture_output=True, check=True, env=env)
                g("init", "-q", "-b", "main")
                for i, q in enumerate(quand):
                    with open(os.path.join(g_dir, C.REGISTRE_DES_STRATEGIES), "w", encoding="utf-8") as f:
                        f.writelines(reg[:len(reg) - 2 + i])
                    g("add", "-A")
                    g("commit", "-q", "-m", "registre %d" % i, date=q.isoformat(timespec="seconds"))
                g("update-ref", "refs/remotes/" + C.BRANCHE_PRINCIPALE, "HEAD")
                k, raison = JS.k_a_la_date(g_dir, ligne["date_declaration"], "aucun")
                attendu = len(reg) - 1 - 1                    # la version « une seconde avant » : en-tête retiré
                ok("S6 k à la date %s compte le registre du commit d'une seconde avant (%d lignes), ni celui d'une "
                   "heure avant ni celui d'une seconde après" % (ligne["date_declaration"], attendu),
                   raison == "" and k.get("lignes_du_registre") == attendu, (k.get("lignes_du_registre"), raison))
            finally:
                shutil.rmtree(g_dir, ignore_errors=True)
        essai("S6", s6)

    finally:
        shutil.rmtree(d, ignore_errors=True)
    return res


def jouer(racine, nom):
    """Joue Z0 (nom None) ou un sabotage dans un processus neuf ; rend (code, cas).
    ① RÔLE — un passage. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `racine`, `nom` (None = Z0). ④ CONDITIONS D'ENTRÉE —
    les cibles du sabotage présentes UNE fois. ⑤ SORTIE — DEUX valeurs : le code de la relance (0, 1, 2, ou 3 si la
    cible manque) et la liste des cas. [rend: 2] ⑥ TRAITEMENT — copier programmes/ dans /tmp/SEC_code_*, appliquer,
    relancer en « --cas », effacer. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit et efface
    un dossier temporaire. ⑪ TERMINAISON — relance bornée à 120 s. [sort: non]"""
    copie = tempfile.mkdtemp(prefix="SEC_code_")
    try:
        shutil.copytree(os.path.join(racine, "programmes"), os.path.join(copie, "programmes"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        for fichier, texte, remplacement in (SABOTAGES[nom][0] if nom else []):
            chemin = os.path.join(copie, fichier)
            with open(chemin, encoding="utf-8") as f:
                source = f.read()
            if source.count(texte) != 1:
                return 3, [["cible de %s dans %s présente %d fois" % (nom, fichier, source.count(texte)), False, ""]]
            with open(chemin, "w", encoding="utf-8") as f:
                f.write(source.replace(texte, remplacement))
        try:
            r = subprocess.run([sys.executable, "-B", ICI, "--cas", copie, racine], capture_output=True, text=True,
                               timeout=120)
        except subprocess.TimeoutExpired:
            return 1, [["relance dépassant 120 s", False, ""]]
        try:
            return r.returncode, json.loads(r.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            return r.returncode, [["sortie illisible", False, (r.stdout + r.stderr)[-300:]]]
    finally:
        shutil.rmtree(copie, ignore_errors=True)


def main(argv):
    """Point d'entrée. ① RÔLE — Z0 et les sabotages. ② CONTEXTE D'APPEL — la ligne de commande. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — « --cas » : jouer les cas et
    imprimer leur liste en JSON (code 2 si Introuvable) ; sinon Z0 puis le ou les sabotages demandés. ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    if argv[:1] == ["--cas"] and len(argv) == 3:
        try:
            res = cas(argv[1], argv[2])
        except Introuvable as ex:
            print(json.dumps([["INTROUVABLE : %s" % ex, False, ""]], ensure_ascii=False))
            return 2
        print(json.dumps(res, ensure_ascii=False))
        return 0 if res and all(v for _, v, _ in res) else 1
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__.split("USAGE")[1].split("\n")[0])
        return 2
    racine = os.path.abspath(args[0])
    noms = list(SABOTAGES) if "--saboter" in argv else args[1:]
    if any(n not in SABOTAGES for n in noms):
        print("sabotage inconnu : %s" % [n for n in noms if n not in SABOTAGES])
        return 2
    debut = time.monotonic()
    code, res = jouer(racine, None)
    for nom, vert, det in res:
        print("  %s %s%s" % ("VERT " if vert else "ROUGE", nom, "" if vert else " — " + det))
    print("Z0 : %s (%d cas, %.1f s)" % ("TOUT VERT" if code == 0 else "ROUGE", len(res), time.monotonic() - debut))
    if code == 2:
        return 2
    sortie = 0 if code == 0 else 1
    for nom in noms:
        code_s, res_s = jouer(racine, nom)
        if code_s in (2, 3):
            print("SABOTAGE %s : NE PEUT PAS TOURNER — %s" % (nom, res_s[0][0]))
            sortie = 2
            continue
        vises = SABOTAGES[nom][1]
        rouges = [n for n, v, _ in res_s if not v]
        mord = [n for n in rouges if any(c in n.split(" ")[0] for c in vises)]
        print("SABOTAGE %s (vise %s) : %s — %d rouge(s), dont visés : %s" % (
            nom, "/".join(vises), "MORD" if mord else "NE MORD PAS", len(rouges), "; ".join(mord)[:400] or "aucun"))
        if not mord and sortie == 0:
            sortie = 1
    print("DURÉE TOTALE : %.1f s — CODE %d" % (time.monotonic() - debut, sortie))
    return sortie


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
