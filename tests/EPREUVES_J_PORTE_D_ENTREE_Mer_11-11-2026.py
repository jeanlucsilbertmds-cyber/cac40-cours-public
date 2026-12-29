#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DE J — LA PORTE D'ENTRÉE DU JUGEMENT, de bout en bout, sur un dépôt à vérité connue.
Simulation uniquement. Mercredi 11-11-2026.

LE SENS EN TÊTE — Le superviseur R-759 du 11-11-2026 (lot B, point 3 ③) demande « UNE épreuve à vérité connue, de bout
en bout, sur un faux dépôt construit par l'épreuve », et « Sabotage obligatoire : la porte qui renvoie [] au lieu de
lire doit rougir ». Cette épreuve FABRIQUE un dépôt git dans /tmp, où l'on sait d'avance la réponse :
  · trois valeurs réelles (AIRBUS, TOTALENERGIES, VINCI), aux séances réelles du calendrier 2024-2025, avec des cours
    FABRIQUÉS : un bruit faible qui ne baisse jamais de 3 % en un jour, et, environ toutes les cinq séances, sur une
    des trois valeurs, une baisse de 3,5 % suivie, 17 fois sur 20, de trois hausses de 2 % (sinon trois baisses de
    1,5 %) ;
  · une stratégie VRAIMENT BONNE : acheter le lendemain d'une baisse de 3 % ou plus — elle voit exactement l'événement
    fabriqué ;
  · une stratégie TIRÉE AU HASARD : des jours choisis par l'empreinte de la date, sans rapport avec les cours ;
  · des déclarations datées, commitées, et des fiches qui en manquent, en ont une incomplète, non commitée, dont les
    années d'examen recouvrent les années de réglage, ou dont une vente tombe après la fin des années d'examen.
Puis elle appelle la porte — rien d'autre — et confronte chaque verdict à la vérité.
UN SEUL CHEMIN DEPUIS A-1375 (décision de Jean-Luc du Jeu 10-12-2026 à 13h01 : « 1 et explication partout ou
necessaire en autoportant total », réponse « 1 » à « Ajouter l'examen à la fin de l'entraînement […]. Toute stratégie
suit ce chemin, toujours le même ») : la porte REFUSE, avant tout regard, une fiche qui n'est pas passée par la
moulinette (`JUGER_UNE_FICHE.REFUS_HORS_CHAINE`), et une fiche marquée ne se juge que par ENVOI. Chaque fiche J est donc
une VERSION MARQUÉE de SA chaîne d'épreuve CHAINE_<id>_J (sa propre « mère » : l'envoi porte UNE version), munie de ce
que la porte lit pour une version : sa combinatoire ① (réglage « quand jouer », « toujours »), le témoin des cours de la
chaîne (le fichier maître FABRIQUÉ, fixé par `ENCHAINER_LA_MOULINETTE.ecrire_les_cours`), ses séries en morceaux ; les
séries et les déclarations sont commitées ENSEMBLE (comme J1PREP, A-1200) ; la porte appelée est
`juger_un_envoi(racine, (id, "J"), [id], cas)`. Les cas et leurs attentes sont inchangés ; V14 éprouve la signature de
`juger_un_envoi` (S16 vise sa ligne `def`). Avant A-1375, 10 cas sur 18 rougissaient : chaque fiche, non marquée,
recevait le refus des cours hors chaîne (cause 7 d'A-1372).

① RÔLE — Éprouver la porte et ses lectures (déclaration, k, calendrier, registre des essais, jeu), pas la grille
  (gelée, éprouvée par le lot B).
② CONTEXTE D'APPEL — À la main : `python3 -B tests/EPREUVES_J_PORTE_D_ENTREE_Mer_11-11-2026.py <racine>` (Z0 seul),
  ou `… <racine> --saboter` (Z0 puis chaque sabotage), ou `… <racine> --sabotage=S01_…` (Z0 puis ce sabotage). La racine est celle d'un clone du dépôt (les programmes et les
  fichiers de l'indice et du calendrier sont copiés depuis elle).
③ ENTRÉE — La ligne de commande.
④ CONDITIONS D'ENTRÉE — git ; environ 10 Mo libres dans /tmp.
⑤ SORTIE — Code 0 si tout est vert (et, avec --saboter, si chaque sabotage mord), 1 sinon, 2 si l'usage est faux.
⑥ TRAITEMENT — Pour Z0 et chaque sabotage : fabriquer un dépôt neuf, appliquer le sabotage à SA copie de la porte,
  relancer ce programme en « --cas » dans un processus à part, lire les cas, effacer le dépôt.
⑦ UNITÉ — Des cas.
⑧ POURQUOI — R-731, R-732 (un cas vient d'une vraie ligne : la ligne C5E10-QA-V1 du registre sert de modèle aux
  fiches), R-734.
⑨ CE QUI CLOCHE — ① « Validée » n'est atteinte qu'avec les MESURES SANS AUTEUR simulées par l'épreuve (voisins, frais
  doublés, gain et creux en un jeton, et en cas 2 surapprentissage et Sharpe dégonflé) : sans elles, la porte rend
  NON TRANCHÉE (MESURE MANQUANTE voisins), ce que V1 vérifie. ② La table de la loi du dépôt fabriqué est la table
  synthétique du lot B (rôles de Q-G2 et Q-G3 posés), pas celle du REGISTRE, où ils manquent.
  ③ (lot essai-m1-porte, 03-12-2026) Le dépôt fabriqué porte SON indice FABRIQUÉ, SA frontière décidée (séance de rang
  int(0,70 × séances), écrite dans sa copie de CONTRATS) et SES quatre types figés par DATER_LES_TYPES_DE_MARCHE.py
  (fonctions de la répétition générale, importées) ; les déclarations nomment ce figé (A-1197), sauf ANCIEN-FORMAT,
  restée au format chronologique pour V16. Aucune option ne joue un sous-ensemble de cas : Z0 joue tout.
⑩ EFFET — Crée puis efface des dossiers /tmp/J_porte_* ; lance git et python. Depuis la mission REGARD (12-11-2026),
  chaque dépôt fabriqué a son dépôt distant NU LOCAL (`.depot_nu`, jamais GitHub), où la porte pousse ses regards ; un
  sabotage est commité et poussé (la porte exige HEAD = la branche principale et un arbre propre).
⑪ TERMINAISON — Chaque relance est bornée à DELAI_D_UN_PASSAGE secondes.
"""

import csv
import hashlib
import importlib.util
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.abspath(__file__)
# LE RÉGLAGE GIT DE LA MACHINE N'ENTRE PAS DANS LE VERDICT (étape MIN du plan V7, A-751 ⑤, RF-2 de Cowork du
# 13-11-2026) : une machine qui signe ses commits par un service réseau faisait rougir les commits jetables de cette
# épreuve, et le garde-fou criait « sortie fabriquée ». Voir tests/outils/GIT_SANS_LA_MACHINE.py.
_sp_git = importlib.util.spec_from_file_location("GIT_SANS_LA_MACHINE", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "outils", "GIT_SANS_LA_MACHINE.py"))
_git_sans_la_machine = importlib.util.module_from_spec(_sp_git)
_sp_git.loader.exec_module(_git_sans_la_machine)
_git_sans_la_machine.isoler_git_de_la_machine()
PORTE = "programmes/JUGER_UNE_FICHE.py"
VALEURS = (("AIRBUS", "AIR"), ("TOTALENERGIES", "TTE"), ("VINCI", "DG"))
# leurs ISIN, lus dans donnees/sources_indice/IDENTITES_DES_SOCIETES.csv (Airbus NL0000235190, TotalEnergies
# FR0000120271, Vinci FR0000125486) : la composition fabriquée de l'indice (A-1376, voir `fabriquer`)
ISIN_DES_VALEURS = ("NL0000235190", "FR0000120271", "FR0000125486")
DEBUT, FIN = "2024-01-02", "2025-12-31"
# LE MONDE LONG (29-12-2026, A-1668) : l'examen compare la version à un placement sans idée, avec l'historique de ses années de RÉGLAGE ; la porte
# refuse, regard intact, une version sans réglage dans sa chaîne. Un monde de deux ans, tout entier en années d'examen, n'en a pas. Le dépôt que
# la porte juge (`figer_les_types`) commence donc ici : 70 % des séances règlent, 30 % examinent, et la frontière tombe en janvier 2024, comme
# le début des années d'examen d'avant. Aucune barre n'est touchée : 20 achats comparables, bêta 1,06.
DEBUT_DU_REGLAGE = "2019-07-01"
FICHIERS_COPIES = ("emp.py", "donnees/CALENDRIER_EURONEXT.csv", "donnees/NATURE_DES_TROUS.csv",
                   "donnees/BAREME_FRAIS.csv", "donnees/VALEURS_TTF.csv", "donnees/sources_indice/INDICE_CAC40.csv",
                   "donnees/sources_indice/PASSAGES_DANS_LE_CAC40.csv",
                   "donnees/sources_indice/IDENTITES_DES_SOCIETES.csv", "donnees/REGLAGES_DU_REGISTRE_DES_ESSAIS.csv",
                   # (28-11-2026, lot I1FIX) le hasard du même type, mesuré le jour même (A-1105), se joue désormais
                   # dans la porte : le découpage du jour même lit ses réglages (MODULE_QUAND_JOUER.decoupage_par_defaut)
                   "donnees/REGLAGES_DES_TYPES_DE_MARCHE.csv",
                   # (28-11-2026, lot I1FIX) les seuils de R-505 v2 en attente du REGISTRE (lots L3 et W2bFIX) : sans
                   # eux, `table_des_seuils_en_attente` rend « ILLISIBLE » pour la PBO, le contrôle ⑧ du cas 2 est
                   # INCONNU quoi qu'il arrive, et S07 (le cas de l'appelant cru) SURVIVAIT (GitHub, 46167517547)
                   "donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv")
# LE DÉCOUPAGE FIGÉ DE L'ÉPREUVE (lot essai-m1-porte, 03-12-2026) : depuis A-1197 (décision de Jean-Luc du 03-12-2026 à
# 08h25), la case « epoques » d'une déclaration NOMME le découpage figé en quatre types de marché — « TYPES DE MARCHÉ
# FIGÉS : <chemin> @ <empreinte> » ; l'ancien format chronologique « début..fin ; … » est refusé NON JUGEABLE avant le
# regard. Le dépôt fabriqué fige SES types, tirés d'un indice FABRIQUÉ (jamais l'indice réel), par les fonctions de la
# répétition générale, importées et non recopiées (R-708 : deux implémentations d'une même chose divergent toujours).
REPETITION = "REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-2026.py"
FIGE_J = "donnees/types_de_marche/TYPES_DE_MARCHE_FIGES_EPREUVE_J.csv"
INDICE_REEL = "donnees/sources_indice/INDICE_CAC40.csv"
# LA TABLE DES NATURES DES TROUS DU DÉPÔT FABRIQUÉ : SON EN-TÊTE RÉEL, AUCUNE LIGNE (11-12-2026, couloir
# travail-mesure-objectif). Sens : un monde fabriqué ne porte aucune décision réelle DATÉE ; ses cours (2024-2025) n'ont
# aucun trou, donc aucune nature à dire. Même geste, même raison que TABLE_DES_DIVIDENDES plus bas (« jamais une donnée
# réelle de 2000-2023 ») et que le monde de l'épreuve par propriétés (EPREUVES_PAR_PROPRIETES_DE_LA_CHAINE, « aucune
# nature décidée »). LE DÉFAUT MESURÉ : jusqu'au 10-12-2026 la vraie table n'avait que son en-tête, et la copier ne
# coûtait rien ; la fusion de travail-tolerance-des-cours (b6e9b75d5, A-1386 ② : « une seule table des causes », 32
# séances transférées de donnees/CAUSES_DES_SEANCES_SANS_COURS.csv, la première AIR le 2000-10-13 DONNEE_PERDUE) l'a
# remplie ; le lecteur unique exige que chaque nature tombe une séance DU CALENDRIER LU (LIRE_LES_COURS.lire, ⑤ du
# traitement), et le calendrier du dépôt fabriqué est son indice FABRIQUÉ (2024-01-02 → 2025-12-31) : « ValueError:
# nature des trous : AIR le 2000-10-13 est hors du calendrier », 10 cas sur 18 de PorteEntree et toutes les étapes E2 de
# RepetitionGenerale ROUGES sur GitHub (passage 48695727904, pointe c3b9c44ad). Le lecteur a raison (« mieux vaut une
# alerte qu'un faux », CALENDRIER_DE_LA_BOURSE ⑨) : c'est la copie qui mêlait une table réelle à un calendrier fabriqué.
NATURES_DU_DEPOT = "donnees/NATURE_DES_TROUS.csv"
# L'ESSAI DE LA CHAÎNE D'ÉPREUVE DE CHAQUE FICHE : CHAINE_<id>_J (déjà celle des séries en morceaux, A-1294) ; depuis
# A-1375 (10-12-2026), la marque de moulinette de chaque fiche la nomme
ESSAI_J = "J"
# LE DÉLAI D'UN PASSAGE DES CAS (28-12-2026) : 600 s jusque-là, et la nuit coupait ICI (« plus de 600 s », certificat du
# 26-12-2026), pas au certificateur. Mesure : 410 s le 28-12-2026, sans couverture, machine partagée. Règle déjà écrite dans
# tests/LANCEMENT_DES_EPREUVES.json : mesure × 2,2 pour la couverture × 1,25, au multiple de 300 s supérieur : 410 × 2,2 ×
# 1,25 = 1 127,5 → 1 200 s. Les nuits où elle finissait, le lancement entier durait 373 à 512 s sous la couverture. Seconde
# mesure du même jour : 551 s, quatre calculs se partageant deux cœurs ; GitHub n'en fait pas tourner autant à la fois.
DELAI_D_UN_PASSAGE = 1200
DATE_REGISTRE = "2026-11-01T12:00:00+01:00"
DATE_DECLARATIONS = "2026-11-02T12:00:00+01:00"
DECLAREE_LE = "2026-11-02T10:00+01:00"

SIGNAL_BON = '''"""Signal de l'épreuve J.
DÉCIDÉ · module de signal · Rôle : acheter le lendemain d'une baisse de 3 % ou plus (épreuve J, vérité connue).
"""


def baisse(serie):
    """Rend les rangs des séances en baisse de 3 % ou plus."""
    return [{"i": i} for i in range(1, len(serie)) if serie[i]["close"] / serie[i - 1]["close"] - 1 <= -0.03]
'''
SIGNAL_HASARD = '''"""Signal de l'épreuve J.
DÉCIDÉ · module de signal · Rôle : acheter des jours tirés par l'empreinte de leur date (épreuve J, vérité connue).
"""
import hashlib


def tirage(serie):
    """Rend les rangs des séances dont l'empreinte de la date tombe sur 0 modulo 5."""
    return [{"i": i} for i in range(len(serie))
            if int(hashlib.sha256(str(serie[i]["date"]).encode()).hexdigest(), 16) % 5 == 0]
'''

# LES SABOTAGES : (fichier de la copie, texte visé, remplacement, cas qui DOIT rougir)
SABOTAGES = {
    "S01_regards_vides_au_lieu_de_lire": (
        PORTE, 'entrees["regards_anterieurs"] = bilan["regards"]', 'entrees["regards_anterieurs"] = []', "V3"),
    "S02_seances_hors_examen_a_zero": (PORTE, "    return n, \"\"\n", "    return 0, \"\"\n", "V6"),
    "S03_declaration_non_complete_jouee": (PORTE, 'if lecture["etat"] != C.ETATS_DE_LA_LECTURE_DE_LA_DECLARATION[0]:',
                                           "if False:", "V7"),
    "S04_le_regard_se_compte_lui_meme": (PORTE, 'decl["temoins"], sauf=(nom,))', 'decl["temoins"], sauf=())', "V2"),
    "S05_liste_vide_au_lieu_de_la_lecture": (PORTE, 'declaration_manquants=lecture["champs_en_defaut"])',
                                             "declaration_manquants=[])", "V5"),
    # S06 recalé le 28-11-2026 (lot I1FIX) : la porte ne calcule plus le nombre de tirages, elle appelle
    # `MODULE_CONTROLE_2_DU_HASARD.nombre_de_tirages` (réunion I1, R-708) ; même visée : deux tirages de moins
    # S06 recalé le 17-12-2026 (marge du Praticien) : le juge appelle `compter_les_tirages_avec_marge`, qui ne descend
    # jamais sous `nombre_de_tirages` ; même visée : le juge tire deux tirages de MOINS que le minimum de DÉL-D38
    # S06 REMPLACÉ LE 29-12-2026 (A-1668) : le contrôle « mieux que le hasard » ne tire plus rien, retirer deux tirages ne changeait plus V2
    # (mesuré : SURVIT). Même visée, le contrôle 2 privé de ce qu'il lui faut : l'historique du réglage n'arrive plus à l'examen
    "S06_historique_du_reglage_perdu": (PORTE, 'if mode == "meme_type" and jeu.get("reglage") is not None else {})))', "if False else {})))", "V2"),
    # S31 (29-12-2026, A-1668) : aucune bonne stratégie ne se valide si le plancher d'achats dépasse ce que l'examen en porte : V2 rougit, donc la
    # validation de V2 passe bien par le vrai plancher
    "S31_plancher_d_achats_hors_d_atteinte": ("programmes/MODULE_JUGEMENT.py", "ACHATS_MINIMUM_A_METEO_EGALE = 20 ", "ACHATS_MINIMUM_A_METEO_EGALE = 2000 ", "V2"),
    # S32 (29-12-2026, M1 du superviseur) : le contrôle du hasard accepte tout ; avant V18, les 19 cas restaient verts
    "S32_le_controle_du_hasard_accepte_tout": ("programmes/MODULE_CONTROLE_2_DU_HASARD.py", '    p = meteo["p"]\n', '    p = 1e-9\n', "V18"),
    "S07_cas_de_l_appelant_cru": (PORTE, 'cas_retenu = lu["cas_declare"] if str(cas).strip() == lu["cas_declare"] else None',
                                  "cas_retenu = str(cas).strip()", "V9"),
    # S08 RECIBLÉ LE 19-12-2026 sur V10b (superviseur 2 du 19-12-2026, points 5 et 6) : il visait V10, une vente après
    # la fin de l'examen dans FIN-COUPEE ; depuis le recul des achats (décision de Jean-Luc du 18-12-2026 à 16h30) et la
    # vente forcée à la clôture du dernier jour (19h07), aucune vente de FIN-COUPEE ne tombe hors de l'examen : S08 ne
    # mordait plus sur V10 (mesuré, voir V10b). V10b appelle le contrôle des dates sur des opérations FABRIQUÉES.
    "S08_vente_non_comptee": (PORTE, 'for cle in ("date_entree", "date_sortie"):', 'for cle in ("date_entree",):', "V10b"),
    # S30 (19-12-2026, A-1547) : l'ANCIENNE porte pour le recul — aucune fin des achats reculée, la période des
    # signaux est celle des années d'examen ; V10 doit rougir (achat le dernier jour, soldé ou refusé)
    "S30_fin_des_achats_non_reculee": (PORTE, "periode_jouee, r_recul = fin_des_achats_reculee(cours, univ, periode, delai)",
                                       'periode_jouee, r_recul = periode, ""', "V10"),
    "S12_calendrier_aminci": (PORTE, "CAL.seances_entre(bornes[0], bornes[1], sc)]",
                              "CAL.seances_entre(bornes[0], bornes[1], sc)][::2]", "V2"),
    "S13_k_vaut_un": (PORTE, 'entrees["k"] = k', 'entrees["k"] = 1', "V12"),
    # lot I1FIX2 (28-11-2026) — D2 : un instant ANCIEN passé à k_du_juge ne voit aucun jugement · D1 : la lecture du
    # dossier verdicts/ (que personne n'écrit) remise à la place du registre des essais → 0 autre jugée
    "S18_instant_ancien_pour_k": (PORTE, 'KR.k_du_juge(racine, fiche_id, datetime.now(PARIS).isoformat(timespec="seconds"), recu=nom)',
                                  'KR.k_du_juge(racine, fiche_id, "2000-01-01T00:00:00+01:00", recu=nom)', "V12"),  # appel recalé au lot M1FUS6 (recu=)
    "S19_k_relit_verdicts_au_lieu_du_registre": (
        "programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py", "        entrees, defauts = TR.lire_le_registre(racine)\n",
        "        _rep = os.path.join(racine, \"verdicts\")\n        entrees, defauts = ({n: json.load(open(os.path.join("
        "_rep, n))) for n in os.listdir(_rep)} if os.path.isdir(_rep) else {}), []\n", "V12"),
    "S16_branche_choisie_par_l_appelant": (PORTE, "def juger_un_envoi(racine, marque, versions, cas):",
                                           "def juger_un_envoi(racine, marque, versions, cas, branche=None):",
                                           "V14"),
    "S17_disque_sans_la_branche_accepte": (PORTE, "    if not est:\n", "    if False:\n", "V15"),
    "S15_bilan_d_une_autre_fiche": (PORTE, "bilan = TR.bilan_de_la_fiche(racine, fiche_id,",
                                    'bilan = TR.bilan_de_la_fiche(racine, "PERSONNE",', "V13"),
    "S14_la_porte_fabrique_la_liste_des_manquants": (
        PORTE, 'declaration_manquants=lecture["champs_en_defaut"])',
        'declaration_manquants=C.champs_de_la_declaration_manquants(lecture["declaration"]))', "V7b"),
    "S10_regard_non_preenregistre": (PORTE, "nom = TR.preenregistrer(racine, mere, hypothese, famille=C.FAMILLE_D_UN_ENVOI, "
                                     "octets=octets, declaration=decl0)", 'nom = "0000000000000000"', "V3"),
    "S11_annees_de_reglage_ignorees": (PORTE, "interdites = [reglage] + vues", "interdites = vues", "V6"),
    # lot essai-m1-porte (03-12-2026) — E1 du superviseur R-759 et A-1197 : la porte qui NOTE le motif des types puis
    # continue (regard inscrit, années jouées) au lieu de rendre NON JUGEABLE avant le regard (même geste que S11 de la
    # répétition générale)
    # A-1341 (05-12-2026) — VERDICT-FICHIER : la porte qui inscrit le résultat du regard mais n'écrit pas le verdict
    # S21 et S10 RECALÉS LE 10-12-2026 (A-1375) : la porte éprouvée est celle d'un ENVOI ; ils visent ses lignes (avant :
    # celles de `juger_une_fiche`, que plus aucun cas n'emprunte — ils SURVIVAIENT, mesuré le 10-12-2026)
    "S21_verdict_non_ecrit": (PORTE, "    rendus = {v: _inscrire_le_verdict(racine, etats[v], rendus[v]) for v in canons}\n",
                              "    rendus = {v: rendus[v] for v in canons}\n", "V17"),
    "S20_ancien_format_joue": (PORTE, '            raisons["epoques"] = motif_tm\n            return rendre(cas=None, '
                               'k="INCONNU", declaration_manquants=["epoques"])\n',
                               '            raisons["epoques"] = motif_tm\n', "V16"),
}


def seances(racine, debut=DEBUT):
    """Rend les séances du calendrier réel entre `debut` et FIN.
    ① RÔLE — Donner aux cours fabriqués les séances vraies. ② CONTEXTE D'APPEL — `fabriquer`. ③ ENTRÉE — la racine
    source, la première date. ④ CONDITIONS D'ENTRÉE — calendrier lisible. ⑤ SORTIE — UNE valeur : liste de textes AAAA-MM-JJ. [rend: 1]
    ⑥ TRAITEMENT — `CALENDRIER_DE_LA_BOURSE.seances_entre`. ⑦ UNITÉ — séances. ⑧ POURQUOI — le lecteur unique refuse
    une barre hors calendrier. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    from datetime import date
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CALENDRIER_DE_LA_BOURSE as CAL
    sc = CAL.lire_les_seances(racine)
    return [d.isoformat() for d, _ in CAL.seances_entre(date.fromisoformat(debut), date.fromisoformat(FIN), sc)]


def cours_fabriques(dates, hausse=False):
    """Fabrique les cours à vérité connue et rend les barres et les événements.
    ① RÔLE — Poser la vérité : une baisse de 3,5 % est suivie 17 fois sur 20 d'une hausse. ② CONTEXTE D'APPEL —
    `fabriquer`. ③ ENTRÉE — `dates` : les séances · `hausse` : vrai pour LE MONDE QUI MONTE (V18), sans événement, +0,15 % par séance. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : les lignes du fichier
    de cours, la liste des événements (rang, valeur, réussi). [rend: 2] ⑥ TRAITEMENT — bruit borné à ±1 %, moins une
    dérive qui compense les événements ; un événement toutes les 5 séances, sur une valeur à tour de rôle.
    ⑦ UNITÉ — euros, séances. ⑧ POURQUOI — sans dérive, le hasard ne gagne rien ; avec l'événement, le signal gagne.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    alea = random.Random(20261111)
    evenements = {}
    for e, t in enumerate(range(10, len(dates) - 6, 5)):
        evenements[(t, e % 3)] = (e * 7) % 20 >= 3
    lignes = []
    for v, (nom, _m) in enumerate(VALEURS):
        c, suite = 100.0, {}
        for t, d in enumerate(dates):
            ouverture = c * (1 + alea.uniform(-0.001, 0.001))
            if hausse:
                r = alea.uniform(-0.01, 0.01) + 0.0015
            elif (t, v) in evenements:
                r = -0.035
                for u in (1, 2, 3):
                    suite[t + u] = evenements[(t, v)]
            elif t in suite:
                r = 0.02 if suite[t] else -0.015
                ouverture = c * (1.002 if suite[t] else 0.998)
            else:
                r = alea.uniform(-0.01, 0.01) - 0.0007
            cloture = c * (1 + r)
            haut, bas = max(ouverture, cloture) * 1.004, min(ouverture, cloture) * 0.996
            lignes.append([nom, d, "%.4f" % ouverture, "%.4f" % haut, "%.4f" % bas, "%.4f" % cloture, "100000", "google"])
            c = cloture
    return lignes, sorted(evenements.items())


def fabriquer(source, dossier, figer_les_types=False, sabotage=None, hausse=False):
    """Fabrique le dépôt à vérité connue dans `dossier` et rend ce que l'épreuve doit en savoir.

    ① RÔLE — Construire la racine que la porte lira.
    ② CONTEXTE D'APPEL — `relancer` (Z0 et chaque sabotage), avec `figer_les_types=True` ; la répétition générale
      (tests/REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-2026.py, `chemin`, E0), SANS ce mot : elle pose
      elle-même l'indice, la frontière et ses types après l'appel, et juge ses propres fiches.
    ③ ENTRÉE — `source` : la racine d'un clone · `dossier` : un dossier vide · `figer_les_types` : True pour un dépôt
      que la porte réparée peut juger (A-1197, JQ-4), False pour l'ancien dépôt (cases « epoques » chronologiques,
      frontière et indice de la source) · `sabotage` : None, ou (fichier relatif à la racine, texte visé, remplacement),
      une entrée de SABOTAGES · `hausse` : vrai pour le monde qui monte, où la seule fiche est HASARD (V18).
    ④ CONDITIONS D'ENTRÉE — git ; avec `figer_les_types`, la répétition générale sous `source`/tests ; le texte visé
      d'un sabotage présent UNE fois dans la copie.
    ⑤ SORTIE — UNE valeur : {fin_coupee, frontiere, fige, debut_examen}. [rend: 1]
    ⑥ TRAITEMENT — copier programmes et fichiers, la table des natures des trous réduite à son en-tête réel
      (`NATURES_DU_DEPOT` : aucune décision réelle datée dans un monde fabriqué) ; appliquer le sabotage à la copie AVANT tout calcul d'empreinte ;
      SIMULER une grille R-505 v2 entièrement branchée (`poser_la_grille` de la répétition générale, lot M1FUS8 : le
      garde-fou A-1067 de la porte refuserait sinon tout verdict) ;
      écrire la table de la loi, les cours, les signaux, le registre des
      stratégies (modèle : la vraie ligne C5E10-QA-V1, R-732) ; avec `figer_les_types` : l'indice FABRIQUÉ sur les
      cours fabriqués (`indice_fabrique` de la répétition ; l'indice réel n'est jamais copié), la frontière décidée DU
      DÉPÔT FABRIQUÉ = la séance de rang int(0,70 × séances) écrite dans SA copie de CONTRATS (`poser_la_frontiere`),
      les quatre types figés par `DATER_LES_TYPES_DE_MARCHE.py figer` ; un commit daté ; les déclarations, dont la case
      « epoques » NOMME le figé (« TYPES DE MARCHÉ FIGÉS : <chemin> @ <empreinte> »), sauf ANCIEN-FORMAT, qui garde
      l'ancien format chronologique (V16), et dont les années d'examen commencent à la FRONTIÈRE 70/30 du dépôt
      (sans `figer_les_types` : DEBUT) ; le réglage de chaque fiche, écrit par `regler` ; un commit daté ; la branche principale ; puis une déclaration écrite sur le
      disque seulement (V8).
    ⑦ UNITÉ — Séances ; dates AAAA-MM-JJ.
    ⑧ POURQUOI — Vérité connue. A-1197 : la porte refuse NON JUGEABLE, avant tout regard, une case « epoques » qui ne
      nomme pas le découpage figé ; JQ-4 : la frontière d'un dépôt est la sienne (CONTRATS.FRONTIERE_70_30_DECIDEE).
    ⑨ CE QUI CLOCHE — ① Sans `figer_les_types` (appel de la répétition générale), les déclarations J portent encore
      l'ancien format : la porte réparée les refuserait ; la répétition ne les juge pas. ③ Les premières séances
      fabriquées (la fenêtre de volatilité : le réglage `fenetre_de_volatilite`, 21 séances depuis le lot T — A-1215, A-1218, 03-12-2026) n'ont
      pas de type (« INCONNU ») : une opération achetée ce jour-là rend le contrôle ⑦ INCONNU (« un jour sans type
      n'est jamais rangé d'office », R-505 v2 étape 3) ; les années d'examen commencent donc après elles — l'examen
      perd ces séances, les cas gardent leur sens. ② Les types sont figés sur les
      cours de TOUTES les séances fabriquées (2024-01-02 → 2025-12-31), comme la répétition : la datation après coup voit
      toute la période (⑨ ③ de DATER_LES_TYPES_DE_MARCHE).
    ⑩ EFFET — Écrit sous `dossier` ; lance git et python.
    ⑪ TERMINAISON — Rend la main ; git et le programme des types (borné à 900 s par `lancer`) peuvent bloquer ; lève
      RuntimeError si le figeage échoue, LookupError si le texte visé d'un sabotage n'est pas présent une fois.
      [sort: non]
    """
    shutil.copytree(os.path.join(source, "programmes"), os.path.join(dossier, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    for f in FICHIERS_COPIES:
        if figer_les_types and f == INDICE_REEL:
            continue        # jamais l'indice réel : le dépôt fabriqué reçoit le sien plus bas
        os.makedirs(os.path.dirname(os.path.join(dossier, f)) or dossier, exist_ok=True)
        if f == NATURES_DU_DEPOT:   # l'en-tête réel, aucune ligne réelle datée (voir NATURES_DU_DEPOT)
            with open(os.path.join(source, f), encoding="utf-8") as f_n:
                entete_n = f_n.readline()
            with open(os.path.join(dossier, f), "w", encoding="utf-8") as f_n:
                f_n.write(entete_n)
            continue
        shutil.copy(os.path.join(source, f), os.path.join(dossier, f))
    # LA COMPOSITION FABRIQUÉE DE L'INDICE (A-1376, décision de Jean-Luc du 10-12-2026 à 13h42) : l'examen final refuse
    # par RÈGLE un univers « liste de noms » (biais du survivant) et ne juge que la « COMPOSITION DU JOUR » (les actions
    # réellement dans l'indice à chaque date, A-780). Les fiches J jouent donc la composition du jour, et le dépôt
    # fabriqué porte SA table des passages : les trois sociétés FABRIQUÉES (AIRBUS, TOTALENERGIES, VINCI) dans l'indice
    # de 2000 à aujourd'hui ; chaque AUTRE société du référentiel garde UN passage, fabriqué, de deux séances en janvier
    # 2000 (le lecteur unique exige un passage pour chaque valeur du référentiel, LIRE_LES_COURS « sans aucun passage
    # dans l'indice ») — hors des cours fabriqués (2024-2025). La vérité connue est inchangée (les mêmes trois valeurs
    # jouées) et la garde M de la composition ne mesure aucun manque sur 2024-2025. ISIN et libellés : ceux de la vraie
    # table ; seules les dates sont fabriquées.
    passages = os.path.join(dossier, "donnees", "sources_indice", "PASSAGES_DANS_LE_CAC40.csv")
    with open(passages, encoding="utf-8", newline="") as f_p:
        lecteur_p = csv.DictReader(f_p)
        champs_p = lecteur_p.fieldnames
        une_par_isin = {}
        for l_p in lecteur_p:
            une_par_isin.setdefault(l_p["isin_bnains"], l_p)
    if not all(i in une_par_isin for i in ISIN_DES_VALEURS):
        raise RuntimeError("table des passages : ISIN des trois valeurs introuvables")
    with open(passages, "w", encoding="utf-8", newline="") as f_p:
        w_p = csv.DictWriter(f_p, fieldnames=champs_p, lineterminator="\n")
        w_p.writeheader()
        for isin, l_p in une_par_isin.items():
            dedans = isin in ISIN_DES_VALEURS
            w_p.writerow(dict(l_p, premiere_seance="2000-01-03", derniere_seance="" if dedans else "2000-01-04",
                              preuve_entree="épreuve J : composition fabriquée",
                              preuve_sortie="" if dedans else "épreuve J : composition fabriquée"))
    # LE SABOTAGE EST POSÉ AVANT LES DÉCLARATIONS (lot essai-m1-porte, 03-12-2026) : depuis A-1198, l'empreinte du juge
    # déclarée couvre JUGER_UNE_FICHE, MODULE_JUGEMENT et JUGE_DES_STRATEGIES (CONTRATS.PROGRAMMES_DU_JUGE). Posé APRÈS
    # (comme avant ce lot), un sabotage de la porte rendait CHAQUE fiche NON JUGEABLE « empreinte_code_juge » : le cas
    # visé rougissait pour cette raison-là, et le sabotage « mordait » sans rien prouver (mesuré : S20 rendait
    # « empreinte_code_juge : déclarée …, recalculée … »). Même geste que la répétition générale (SABOTAGES_DU_CODE).
    if sabotage is not None:
        f_s, avant_s, apres_s = sabotage
        p_s = os.path.join(dossier, f_s)
        texte_s = open(p_s, encoding="utf-8").read()
        if texte_s.count(avant_s) != 1:
            raise LookupError("sabotage : texte visé présent %d fois dans %s" % (texte_s.count(avant_s), f_s))
        open(p_s, "w", encoding="utf-8").write(texte_s.replace(avant_s, apres_s))
    # LA GRILLE SIMULÉE BRANCHÉE (lot M1FUS8, 03-12-2026) : depuis que la porte appelle le garde-fou A-1067
    # (`JUGER_UNE_FICHE._refus_de_la_grille`), tout verdict est refusé tant que la grille réelle a des lignes décidées non
    # branchées ; le dépôt fabriqué SIMULE une grille entièrement branchée pour que ses fiches passent le regard (la
    # fonction et sa raison : `poser_la_grille` de la répétition générale, R-708). Le garde-fou réel est éprouvé par
    # la répétition générale, étape E5G.
    charger(os.path.join(source, "tests", REPETITION), "repetition_pour_j_grille").poser_la_grille(dossier, source, True)
    ref = [f for f in os.listdir(os.path.join(source, "donnees")) if f.startswith("REFERENTIEL_VALEURS")]
    for f in ref:
        shutil.copy(os.path.join(source, "donnees", f), os.path.join(dossier, "donnees", f))
    # RÉUNION M1 (03-12-2026) : depuis le lot D (R-113, A-656) le juge lit donnees/TABLE_DES_DIVIDENDES.csv à chaque
    # opération (`MODULE_POSITIONS.dividendes_de_la_position`) et s'arrête si elle manque. Les valeurs du dépôt sont
    # FABRIQUÉES : elles ne détachent aucun dividende. La table posée ici porte l'EN-TÊTE réel (lu dans la source, une
    # seule écriture du contrat) et AUCUNE ligne — jamais une donnée réelle de 2000-2023.
    with open(os.path.join(source, "donnees", "TABLE_DES_DIVIDENDES.csv"), encoding="utf-8") as f_div:
        entete_div = f_div.readline()
    with open(os.path.join(dossier, "donnees", "TABLE_DES_DIVIDENDES.csv"), "w", encoding="utf-8") as f_div:
        f_div.write(entete_div)
    sys.path.insert(0, os.path.join(source, "tests"))
    b = charger(os.path.join(source, "tests", "EPREUVES_B_DU_BLOC_5A_Mer_11-11-2026.py"), "epreuve_b_table")
    os.makedirs(os.path.join(dossier, "gouvernance"))
    with open(os.path.join(dossier, "gouvernance", "REGISTRE_REGLES.md"), "w", encoding="utf-8") as f:
        f.write(b.TABLE_SYNTHETIQUE.format(c7="condition", emb="30"))
    premier_jour = DEBUT_DU_REGLAGE if figer_les_types else DEBUT
    dates = seances(source, premier_jour)
    # le second argument ne part que pour V18 : la répétition générale (envoi « REFUSEE ») remplace cette fonction par une à UN argument
    lignes, evenements = cours_fabriques(dates, hausse=True) if hausse else cours_fabriques(dates)
    with open(os.path.join(dossier, "donnees", "cours_maitre.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["valeur", "date", "open", "high", "low", "close", "volume", "source"])
        w.writerows(lignes)
    for nom, texte in (("SIGNAL_J_BON.py", SIGNAL_BON), ("SIGNAL_J_HASARD.py", SIGNAL_HASARD)):
        open(os.path.join(dossier, "programmes", nom), "w", encoding="utf-8").write(texte)
    frontiere, case_figee, debut_examen = None, None, DEBUT
    if figer_les_types:
        frontiere, case_figee, debut_examen = figer_les_types_du_depot(source, dossier, dates)
        debut_examen = frontiere        # A-1668 : les 30 % s'examinent, les 70 % d'avant ont réglé
    # LE REGISTRE DES STRATÉGIES : une VRAIE ligne (C5E10-QA-V1) comme modèle, R-732
    contrat_src = charger(os.path.join(source, "programmes", "CONTRATS_DES_FICHIERS.py"), "contrat_de_la_source_j")
    registre = contrat_src.REGISTRE_DES_STRATEGIES
    COLONNE_MARQUE, MARQUE = contrat_src.COLONNE_DE_LA_MARQUE_DE_MOULINETTE, contrat_src.MARQUE_DE_MOULINETTE  # le chemin du registre se lit au contrat (R-708 ; G1 de l'épreuve du registre des stratégies, enquête du 15-11-2026, C3)
    with open(os.path.join(source, registre), encoding="utf-8-sig", newline="") as f:
        lecteur = csv.DictReader(f)
        entete = lecteur.fieldnames
        modele = [l for l in lecteur if l["id"] == "C5E10-QA-V1"][-1]
    fiches = []
    for ident, module, fonction in (("BONNE-A", "SIGNAL_J_BON.py", "baisse"), ("BONNE-B", "SIGNAL_J_BON.py", "baisse"),
                                    ("BONNE-C", "SIGNAL_J_BON.py", "baisse"), ("HASARD", "SIGNAL_J_HASARD.py", "tirage"),
                                    ("SANS-DECL", "SIGNAL_J_BON.py", "baisse"), ("REGLAGE", "SIGNAL_J_BON.py", "baisse"),
                                    ("INCOMPLETE", "SIGNAL_J_BON.py", "baisse"),
                                    ("NON-ENGAGEE", "SIGNAL_J_BON.py", "baisse"),
                                    ("FIN-COUPEE", "SIGNAL_J_BON.py", "baisse"),
                                    ("FILLE-A", "SIGNAL_J_BON.py", "baisse"),
                                    ("ANCIEN-FORMAT", "SIGNAL_J_BON.py", "baisse")):
        if hausse and ident != "HASARD":
            continue
        l = dict(modele)
        l.update(id=ident, nom="épreuve J " + ident, note="épreuve J", univers=contrat_src.UNIVERS_COMPOSITION_DU_JOUR,
                 etat_vie="LABO",
                 periode="%s -> %s" % (premier_jour, FIN), module_signal="programmes/" + module, fonction_signal=fonction,
                 reglages_signal="", tp="+4.0%", sl="-2.5%", horizon="20")
        # UN SEUL CHEMIN (A-1375, décision de Jean-Luc du 10-12-2026 à 13h01) : la porte ne juge qu'une version de
        # moulinette, par envoi ; chaque fiche J porte donc la MARQUE de sa chaîne d'épreuve CHAINE_<id>_J (elle en est
        # la propre « mère » : un envoi d'UNE version, sa déclaration est celle de la mère, identifiant inchangé)
        l[COLONNE_MARQUE] = "%s %s %s" % (MARQUE, ident, ESSAI_J)
        fiches.append(l)
    with open(os.path.join(dossier, registre), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=entete)
        w.writeheader()
        w.writerows(fiches)
    git = lambda *a, date=None: subprocess.run(["git", "-C", dossier] + list(a), check=True, capture_output=True,
                                               env=dict(os.environ, GIT_AUTHOR_DATE=date or "",
                                                        GIT_COMMITTER_DATE=date or ""))
    git("init", "-q", "-b", "main")
    git("config", "user.email", "epreuve@j")
    git("config", "user.name", "epreuve J")
    # MISSION REGARD (12-11-2026) : la porte exige HEAD = la branche principale ET un arbre propre ; le registre des
    # essais vit sur la branche des regards d'un DÉPÔT DISTANT — ici un dépôt nu local, jamais GitHub.
    open(os.path.join(dossier, ".gitignore"), "w", encoding="utf-8").write("__pycache__/\n.depot_nu/\n")
    nu = os.path.join(dossier, ".depot_nu")
    subprocess.run(["git", "init", "-q", "--bare", nu], check=True, capture_output=True)
    git("remote", "add", "origin", nu)
    poser_le_depot_commun(dossier, nu)
    # LA RACINE JETABLE (lot C9a, 05-12-2026 ; C9-20 du RELU de Cowork 949295b93, superviseur R-759 SUPERVISEUR_C9.md) :
    # le FABRICANT déclare le dépôt qu'il vient de créer — ici, après `git init`, AVANT le premier commit (la
    # déclaration refuse un dépôt qui porte déjà un commit : un vrai clone en porte toujours). La marque vit dans .git :
    # ni le commit, ni la poussée au nu ne l'emportent. Le dépôt D de la répétition générale vient d'ici.
    charger(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "programmes",
                         "BANC_DES_STRATEGIES_SIMULEES.py"), "banc_racine_jetable_j").declarer_une_racine_jetable(dossier)
    git("add", "-A")
    git("commit", "-q", "-m", "dépôt à vérité connue", date=DATE_REGISTRE)
    # LES SÉRIES DES VERSIONS ENVOYÉES AU JUGE (28-11-2026, lot I1FIX ; C-5 du RELU de Cowork, I1-6) : depuis la réunion
    # I1, k vient de `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.k_du_juge` SEUL (A-1082, k par ressemblance) ; sans ces séries,
    # k est INCONNU et la porte ne tranche plus (V1, V2, V4, V12 rouges sur GitHub, passage 46154620266). Chaque fiche
    # reçoit DIX versions FICTIVES indépendantes (gains tirés à graine fixe, 30 % des séances) : la ressemblance en
    # compte dix (k_prudent mesuré 10,46 → plafonné au nombre de versions), comme les dix lignes que comptait le
    # registre avant — la barre 0,05 ÷ k reste aussi stricte qu'avant. Aucun programme n'écrit encore ces séries pour
    # les vraies fiches (hors de ce lot) : ce fichier est la donnée d'épreuve, pas une donnée du circuit.
    # J1PREP (A-1200) POSE LES SÉRIES ET LA DÉCLARATION D'UNE VERSION AU MÊME COMMIT, et la porte d'un envoi l'exige
    # (`JUGER_UNE_FICHE._series_fixees_au_commit_j1prep`, `_declarations_retouchees`) : depuis A-1375 (10-12-2026,
    # chaque fiche J est jugée par envoi), ce bloc est posé APRÈS le premier commit et part avec les déclarations.
    # A-1294 (05-12-2026) : le chemin du contrat porte le RELEVÉ des morceaux ; chaque fiche reçoit sa chaîne d'épreuve
    # CHAINE_<id>_J (un morceau : les mêmes lignes, tirées dans le même ordre), posée par l'outil unique
    # tests/outils/POSER_DES_SERIES_EN_MORCEAUX.py, qui appelle l'écrivain officiel du relevé
    sys.path.insert(0, os.path.join(dossier, "programmes"))
    import CONTRATS_DES_FICHIERS as contrat_j
    import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as KR_j
    import VERIFIER_LA_CHAINE as VC_j
    import ENCHAINER_LA_MOULINETTE as ENCH_j
    outil_j = charger(os.path.join(os.path.dirname(os.path.abspath(__file__)), "outils", "POSER_DES_SERIES_EN_MORCEAUX.py"),
                      "poser_des_series_j")
    import random as _rnd
    for l in fiches:
        g_s = _rnd.Random("series-" + l["id"])
        lignes_s = []
        for n_v in range(10):
            for d_s in dates[:300]:
                lignes_s.append(["%s-V%02d" % (l["id"], n_v), d_s,
                                 round(g_s.gauss(0.0, 100.0), 2) if g_s.random() < 0.3 else 0.0])
        ch_j = VC_j.dossier(dossier, l["id"], ESSAI_J)
        outil_j.poser(dossier, ch_j, [lignes_s], [l["id"]], KR_j, VC_j, contrat_j)
        # LA CHAÎNE D'ÉPREUVE COMPLÉTÉE (A-1375, 10-12-2026) : la porte lit, pour une version de moulinette, son réglage
        # « quand jouer » dans la combinatoire ① témoignée (`VERIFIER_LA_CHAINE.quand_jouer_de_la_chaine`, exigé) et
        # ses cours dans le témoin des cours de la chaîne (`JUGER_UNE_FICHE._cours_de_la_porte`) : une combinatoire
        # d'UNE ligne (la fiche, « toujours ») et les cours fixés par LA fonction de l'enchaîneur (R-708), au fichier
        # maître — les cours FABRIQUÉS de ce dépôt, comme avant (`JUGE_DES_STRATEGIES.fichiers_de_cours`)
        rel_c = "e1/COMBINATOIRE_%s_%s.csv" % (l["id"], ESSAI_J)
        os.makedirs(os.path.join(ch_j, "e1"), exist_ok=True)
        with open(os.path.join(ch_j, rel_c), "w", encoding="utf-8", newline="") as f_c:
            csv.writer(f_c, lineterminator="\n").writerows([["id_version", "quand_jouer"], [l["id"], ""]])
        VC_j.temoigner(ch_j, "1-decliner", rel_c)
        ENCH_j.ecrire_les_cours(ch_j, True)
    if figer_les_types:     # le réglage de chaque fiche, joué comme la moulinette le joue, par les programmes DU DÉPÔT (processus à part)
        r = subprocess.run([sys.executable, "-B", ICI, "--regler", dossier], capture_output=True, text=True, timeout=DELAI_D_UN_PASSAGE, cwd=dossier)
        if r.returncode != 0:
            raise RuntimeError("réglage du dépôt fabriqué : code %d : %s" % (r.returncode, (r.stdout + r.stderr)[-600:]))
    # LES DÉCLARATIONS
    sys.path.insert(0, os.path.join(dossier, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    import DECLARER_UNE_STRATEGIE as DS
    empreintes = {m: DS.empreintes_du_code(dossier, "programmes/" + m) for m in ("SIGNAL_J_BON.py", "SIGNAL_J_HASARD.py")}
    milieu = dates[len(dates) // 2]
    base = {c: "épreuve J" for c in C.DECLARATION_DATEE}
    base.update(date_declaration=DECLAREE_LE, cas="1", periode_conception="2022-01-03..2023-12-29",
                part_regardee="aucune", date_regle_univers="2026-11-01", lignee="aucune", parametres_libres="0",
                annees_d_examen="%s..%s" % (debut_examen, FIN), regard_sans_decision="", reglages="{}", temoins="aucun",
                epoques=case_figee or "%s..%s ; %s..%s" % (DEBUT, dates[len(dates) // 2 - 1], milieu, FIN))
    # L'ANCIEN FORMAT CHRONOLOGIQUE (R-505 v1), gardé pour UNE fiche : la preuve d'A-1197 et d'E1 (V16)
    ancien_format = "%s..%s ; %s..%s" % (DEBUT, dates[len(dates) // 2 - 1], milieu, FIN)
    # FIN-COUPEE : les années d'examen finissent le lendemain d'un événement réussi — l'achat y est, la vente non
    t_coupe = max(t for (t, _v), ok in evenements if ok and t < len(dates) - 30)
    fin_coupee = dates[t_coupe + 1]
    declarations = []
    for ident in ("BONNE-A", "BONNE-B", "BONNE-C", "HASARD", "REGLAGE", "INCOMPLETE", "FIN-COUPEE", "FILLE-A",
                  "ANCIEN-FORMAT"):
        if hausse and ident != "HASARD":
            continue
        d = dict(base, fiche_id=ident)
        juge, signal = empreintes["SIGNAL_J_HASARD.py" if ident == "HASARD" else "SIGNAL_J_BON.py"]
        d.update(empreinte_code_juge=juge, empreinte_code_signal=signal)
        if ident == "REGLAGE":
            d["periode_conception"] = "2025-01-02..2025-12-31"
        if ident == "INCOMPLETE":
            # l'hypothèse vide, et non la lignée : une lignée illisible dans UNE déclaration rend la lignée de TOUTES
            # les fiches inconnue chez B2 (mesuré à la fusion de B2, note J) — elle rendrait tout le dépôt NON JUGEABLE
            d["hypothese"] = ""
            # ET une forme fautive NON VIDE (12-11-2026) : « deux » n'est pas un champ manquant, seulement un champ en
            # défaut que SEULE la lecture contrôlée de B3 voit ; S14 (la porte refabrique la liste par
            # `champs_de_la_declaration_manquants`) survivait depuis que V8 ne lit plus la déclaration (arbre sali)
            d["parametres_libres"] = "deux"
        if ident == "FILLE-A":
            d["lignee"] = "BONNE-A → FILLE-A"
        if ident == "FIN-COUPEE":
            d.update(annees_d_examen="%s..%s" % (debut_examen, fin_coupee),
                     epoques=case_figee or "%s..%s ; %s..%s" % (DEBUT, dates[len(dates) // 2 - 1], milieu, fin_coupee))
        if ident == "ANCIEN-FORMAT":
            d["epoques"] = ancien_format
        declarations.append(d)
    chemin = os.path.join(dossier, C.DECLARATIONS_DATEES)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=C.DECLARATION_DATEE)
        w.writeheader()
        w.writerows(declarations)
    git("add", "-A")
    git("commit", "-q", "-m", "déclarations datées", date=DATE_DECLARATIONS)
    git("push", "-q", "origin", "main")
    git("fetch", "-q", "origin")
    # V8 : la ligne NON-ENGAGEE n'est PLUS écrite ici (elle salirait l'arbre de tous les cas) : V8 l'écrit, juge, efface.
    with open(os.path.join(dossier, ".ligne_non_engagee.json"), "w", encoding="utf-8") as f:
        json.dump(dict(base, fiche_id="NON-ENGAGEE", empreinte_code_juge=empreintes["SIGNAL_J_BON.py"][0],
                       empreinte_code_signal=empreintes["SIGNAL_J_BON.py"][1]), f, ensure_ascii=False)
    with open(os.path.join(dossier, ".git", "info", "exclude"), "a", encoding="utf-8") as f:
        f.write("\n.ligne_non_engagee.json\n")
    return {"fin_coupee": fin_coupee, "frontiere": frontiere, "fige": case_figee, "debut_examen": debut_examen}


def figer_les_types_du_depot(source, dossier, dates):
    """Donne au dépôt fabriqué SON indice, SA frontière décidée et SES quatre types figés ; rend la frontière et la case.

    ① RÔLE — Rendre le dépôt fabriqué jugeable par la porte réparée (A-1197, A-1198, JQ-4), sans indice réel.
    ② CONTEXTE D'APPEL — `fabriquer`, avec `figer_les_types`, une fois, après l'écriture des cours et avant le premier
      commit (le figé et la copie de CONTRATS entrent dans le commit « dépôt à vérité connue »).
    ③ ENTRÉE — `source` : la racine du clone (la répétition générale est lue sous `source`/tests) · `dossier` : le dépôt
      fabriqué, cours écrits · `dates` : les séances fabriquées (`seances`).
    ④ CONDITIONS D'ENTRÉE — donnees/cours_maitre.csv écrit ; le calendrier et donnees/REGLAGES_DES_TYPES_DE_MARCHE.csv
      copiés ; CONTRATS porte une seule ligne FRONTIERE_70_30_DECIDEE.
    ⑤ SORTIE — TROIS valeurs : la frontière (AAAA-MM-JJ) ; la case « epoques » (texte « TYPES DE MARCHÉ FIGÉS :
      <FIGE_J> @ <empreinte> », la marque lue au contrat) ; la première séance typée (AAAA-MM-JJ), celle qui suit la
      dernière séance « INCONNU » du figé. [rend: 3]
    ⑥ TRAITEMENT — Les fonctions de la répétition générale, importées (R-708) : ① `indice_fabrique` (moyenne des trois
      clôtures fabriquées et une tendance fabriquée, dans donnees/sources_indice/INDICE_CAC40.csv du dépôt fabriqué) ·
      ② `poser_la_frontiere` à la séance de rang int(0,70 × séances) (R-505 v2 : « la séance de rang int(0,70 ×
      nombre) ») · ③ `lancer` DATER_LES_TYPES_DE_MARCHE.py figer jusqu'à la dernière séance, vers FIGE_J · ④ la fiche
      du figé relue : elle doit couvrir exactement les séances fabriquées · ⑤ la première séance typée, lue au figé ;
      aucune, ou après la frontière → RuntimeError.
    ⑦ UNITÉ — Séances ; points d'indice.
    ⑧ POURQUOI — Consigne du 03-12-2026 (lot essai-m1-porte) : « un découpage figé tiré d'un indice FABRIQUÉ », « sa
      frontière doit être celle de la copie jetable » ; aucun indice réel.
    ⑨ CE QUI CLOCHE — ① La frontière ne décide rien des fiches J (toutes déclarées en cas 1 ; V9 annonce le cas 2 sans
      qu'il soit cru) : elle n'est confrontée par la porte qu'au cas 2 ; elle est posée pour que le dépôt fabriqué n'ait
      jamais la frontière du dépôt réel (2018-10-15), hors de ses cours. ② Dépend de la forme des fonctions de la
      répétition générale (noms, arguments) : un renommage là-bas fait tomber cette épreuve (AttributeError, rouge).
    ⑩ EFFET — Écrit l'indice, la copie de CONTRATS, le figé et sa fiche sous `dossier` ; lance python.
    ⑪ TERMINAISON — Rend la main ; le figeage est borné à 900 s ; lève RuntimeError s'il échoue ou si le figé n'a pas
      de séance typée avant la frontière.
      [sort: non]
    """
    RG = charger(os.path.join(source, "tests", REPETITION), "repetition_pour_j")
    RG.indice_fabrique(dossier)
    frontiere = dates[int(0.70 * len(dates))]
    RG.poser_la_frontiere(dossier, frontiere, dates[-1])      # lot M1FUS8 : et SA fin des années d'examen (R4-2)
    os.makedirs(os.path.dirname(os.path.join(dossier, FIGE_J)), exist_ok=True)
    code, dit = RG.lancer(dossier, "programmes/DATER_LES_TYPES_DE_MARCHE.py", dossier, "figer", dates[-1],
                          os.path.join(dossier, FIGE_J))
    if code != 0:
        raise RuntimeError("figeage des types du dépôt fabriqué : code %d : %s" % (code, dit[-400:]))
    with open(os.path.join(dossier, FIGE_J + ".fige.json"), encoding="utf-8") as f:
        fiche = json.load(f)
    if (fiche["premiere_seance"], fiche["derniere_seance"], fiche["seances"]) != (dates[0], dates[-1], len(dates)):
        raise RuntimeError("figé du dépôt fabriqué : %s, attendu %s → %s, %d séances" % (
            {c: fiche[c] for c in ("premiere_seance", "derniere_seance", "seances")}, dates[0], dates[-1], len(dates)))
    marque = charger(os.path.join(dossier, "programmes", "CONTRATS_DES_FICHIERS.py"),
                     "contrat_de_la_marque_j").MARQUE_DES_TYPES_DE_MARCHE_FIGES
    # LA PREMIÈRE SÉANCE TYPÉE : celle d'après la DERNIÈRE séance « INCONNU » du figé (les jours sans type sont la
    # fenêtre de volatilité du début, lue dans le figé, jamais un nombre écrit ici)
    with open(os.path.join(dossier, FIGE_J), encoding="utf-8") as f:
        types = [(l["date"], l["type"]) for l in csv.DictReader(f)]
    inconnus = [i for i, (_d, x) in enumerate(types) if x == "INCONNU"]
    if inconnus and inconnus[-1] + 1 >= len(types):
        raise RuntimeError("figé du dépôt fabriqué : aucune séance typée après la dernière « INCONNU »")
    debut_examen = types[inconnus[-1] + 1][0] if inconnus else types[0][0]
    if debut_examen >= frontiere:
        raise RuntimeError("figé du dépôt fabriqué : première séance typée %s après la frontière %s" % (debut_examen,
                                                                                                    frontiere))
    return frontiere, "%s %s @ %s" % (marque, FIGE_J, fiche["empreinte_sortie"]), debut_examen


def poser_le_depot_commun(dossier, adresse):
    """Écrit `adresse` comme dépôt commun au fichier des réglages du dépôt fabriqué (clé `depot_des_regards`).
    ① RÔLE — Depuis la mission REGARD (tour 2), seul le dépôt commun inscrit et lit les regards ; le dépôt fabriqué
    a pour dépôt commun son dépôt nu local. ② CONTEXTE D'APPEL — `fabriquer` ; l'épreuve du regard unique. ③ ENTRÉE —
    le dossier, l'adresse. ④ CONDITIONS D'ENTRÉE — le fichier des réglages est copié. ⑤ SORTIE — aucune valeur.
    [rend: 0] ⑥ TRAITEMENT — retirer la ligne `depot_des_regards`, en ajouter une. ⑦ UNITÉ — —. ⑧ POURQUOI — la
    vraie ligne nomme GitHub. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit le fichier. ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    chemin = os.path.join(dossier, "donnees", "REGLAGES_DU_REGISTRE_DES_ESSAIS.csv")
    lignes = [l for l in open(chemin, encoding="utf-8").read().splitlines(True) if not l.startswith("depot_des_regards,")]
    lignes[-1] = lignes[-1] if lignes[-1].endswith("\n") else lignes[-1] + "\n"
    open(chemin, "w", encoding="utf-8").write("".join(lignes) + "depot_des_regards,%s,épreuve,épreuve\n" % adresse)


def charger(chemin, nom):
    """Charge un programme par son chemin.
    ① RÔLE — prendre un module d'un dossier précis. ② CONTEXTE D'APPEL — `fabriquer`, `cas`. ③ ENTRÉE — chemin, nom.
    ④ CONDITIONS D'ENTRÉE — le fichier existe. ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT —
    spec_from_file_location. ⑦ UNITÉ — —. ⑧ POURQUOI — la copie, pas le dépôt. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — exécute
    le module. ⑪ TERMINAISON — Rend la main ; lève. [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    sys.modules[nom] = m
    spec.loader.exec_module(m)
    return m


def pieces_a_venir(P):
    """Simule les mesures qui n'ont pas encore d'auteur, avec des valeurs que la vérité fabriquée justifie.
    ① RÔLE — Atteindre « Validée » de bout en bout, en le disant. ② CONTEXTE D'APPEL — `cas`, V2 et V9. ③ ENTRÉE — le
    module de la porte. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : l'ancien MESUREURS. [rend: 1]
    ⑥ TRAITEMENT — un module de mesures simulées, rangé dans sys.modules ; les None de
    `CONTRATS_DES_FICHIERS.MESUREURS_DU_JUGE` remplacés par ses noms (depuis la mission REGARD, les mesureurs sont
    DÉCLARÉS au contrat, plus dans un dictionnaire de la porte). ⑦ UNITÉ — euros. ⑧ POURQUOI — la porte ne les écrit
    pas (R-708). ⑨ CE QUI CLOCHE — ce sont des SIMULATIONS : elles ne prouvent rien des futurs auteurs ; et c'est une
    mutation du contrat chargé en mémoire (limite J1 de la porte, écrite). ⑩ EFFET — modifie le contrat chargé.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    import types
    C = sys.modules["CONTRATS_DES_FICHIERS"]
    ancien = dict(C.MESUREURS_DU_JUGE)
    moy = lambda xs: sum(xs) / len(xs)
    simulees = types.ModuleType("MESURES_SIMULEES_DE_L_EPREUVE_J")
    sys.modules[simulees.__name__] = simulees
    fonctions = dict(
        voisins=lambda r, f, ops, **_k: ({"n_voisins": 26, "n_voisins_gagnants": 26, "ecart_pct": 10}, ""),
        frais_doubles=lambda r, f, ops, **_k: ({"gain_moyen_frais_doubles_eur": moy([o["net"] - o["frais"] for o in ops]),
                                                "multiplicateur_des_frais": 2}, ""),
        gain_un_jeton=lambda r, f, ops, **_k: ({"gain_un_jeton_eur": sum(o["net"] for o in ops)}, ""),
        creux_un_jeton=lambda r, f, ops, **_k: ({"creux_un_jeton_eur": 0.0}, ""),
        surapprentissage=lambda r, f, ops, **_k: ({"pbo": 0.1, "nombre_d_essais": 10 ** 6}, ""),
        # « **_k » (A-1375, 10-12-2026) : la porte d'un ENVOI passe aussi `envoi=` aux mesures d'un envoi
        sharpe_degonfle=lambda r, f, ops, **_k: ({"sharpe_degonfle": 0.9999, "nombre_d_essais": 10 ** 6}, ""))
    for cle, fn in fonctions.items():
        setattr(simulees, cle, fn)
        C.MESUREURS_DU_JUGE[cle] = "%s.%s" % (simulees.__name__, cle)
    return ancien


def vente_hors_examen(P):
    """Éprouve la ligne « date_sortie » du contrôle des séances hors examen de la porte, sur des opérations FABRIQUÉES.

    ① RÔLE — Le cas V10b : une VENTE (date de sortie) qui tombe dans une période interdite doit être comptée par
      `JUGER_UNE_FICHE._seances_hors_examen`, alors que son ACHAT (date d'entrée) est permis.
    ② CONTEXTE D'APPEL — `cas`, une fois, avant tout jugement (la fonction ne lit ni n'écrit le dépôt fabriqué).
    ③ ENTRÉE — `P` : le module de la porte chargé depuis la copie du dépôt fabriqué (sabotée ou non).
    ④ CONDITIONS D'ENTRÉE — `P._seances_hors_examen(ops, decl, seances_d_examen, parts)` existe et rend (n, raison).
    ⑤ SORTIE — DEUX valeurs : vert (booléen), détail (texte). [rend: 2]
    ⑥ TRAITEMENT — Un examen fabriqué de cinq séances (2025-06-02 → 2025-06-06), des années de réglage
      2022-01-03..2023-12-29, une part déjà regardée 2025-06-05..2025-06-06. Trois opérations fabriquées :
      ① achat 2025-06-02, vente 2025-06-10 (APRÈS la fin de l'examen) → la vente compte ;
      ② achat 2025-06-03, vente 2025-06-05 (séance d'examen, mais DÉJÀ REGARDÉE) → la vente compte ;
      ③ achat 2025-06-02, vente 2025-06-04 → rien ne compte. Attendu : n = 2, raison vide. Puis les mêmes opérations
      privées de leurs ventes hors examen (① et ② ramenées au 2025-06-04) → n = 0 : le cas rougit aussi si la porte
      compte trop.
    ⑦ UNITÉ — Des séances (une opération en apporte deux : son achat et sa vente).
    ⑧ POURQUOI — R-505 ② : « refuser toute séance qui n'est pas une année d'examen », et LA VENTE COMPTE (⑧ de
      `_seances_hors_examen`). Le sabotage S08 (la porte ne lit plus que `date_entree`) visait V10, une vente de
      FIN-COUPEE après la fin de l'examen. Depuis les décisions de Jean-Luc du 18-12-2026 — 16h30, « 1 » : les achats
      s'arrêtent « délai le plus long des versions jugées ensemble + 1 » séances avant la fin de l'examen ; 19h07,
      « 1 » : une position encore ouverte le dernier jour est vendue à la clôture de ce jour —, la vente de
      FIN-COUPEE reste dans l'examen : le superviseur 2 du 19-12-2026 (points 5 et 6) prédisait que S08 ne mordait
      plus, ce que la mesure du 19-12-2026 a confirmé (S08 « SURVIT » sur V10). Un sabotage qui ne mord pas laisse la
      ligne sans épreuve (R-731). Le recul et la vente forcée rendent une telle vente IMPOSSIBLE par le chemin complet
      d'aujourd'hui : seul un appel direct, sur des opérations fabriquées, atteint encore la ligne. Aucune vraie ligne
      de donnees/ (A-555) : dates et opérations sont fabriquées.
    ⑨ CE QUI CLOCHE — ① Appel d'une fonction PRIVÉE de la porte : un renommage la fait tomber (AttributeError, rouge,
      jamais vert à tort). ② Le cas n'éprouve pas que la porte APPELLE `_seances_hors_examen` sur ses vraies
      opérations : S02 (la fonction rend 0) et V6 le couvrent.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; une exception de la porte devient un rendu rouge. [sort: non]
    """
    examen = ["2025-06-02", "2025-06-03", "2025-06-04", "2025-06-05", "2025-06-06"]
    decl = {"periode_conception": "2022-01-03..2023-12-29", "regard_sans_decision": ""}
    parts = ["2025-06-05..2025-06-06"]
    ops = [{"date_entree": "2025-06-02", "date_sortie": "2025-06-10"},
           {"date_entree": "2025-06-03", "date_sortie": "2025-06-05"},
           {"date_entree": "2025-06-02", "date_sortie": "2025-06-04"}]
    propres = [dict(o, date_sortie="2025-06-04") for o in ops]
    try:
        n, raison = P._seances_hors_examen(ops, decl, examen, parts)
        n0, raison0 = P._seances_hors_examen(propres, decl, examen, parts)
    except Exception as e:
        return False, "%s: %s" % (type(e).__name__, e)
    return (n == 2 and raison == "" and n0 == 0 and raison0 == ""), \
        "ventes interdites : n=%r %r · ventes permises : n=%r %r" % (n, raison, n0, raison0)


def cas(dossier):
    """Juge chaque fiche du dépôt fabriqué par la porte de SA copie, et confronte à la vérité.
    ① RÔLE — Les cas V1 à V17, et V10b (appel direct du contrôle des dates, `vente_hors_examen`).
    ② CONTEXTE D'APPEL — `main` en « --cas ». ③ ENTRÉE — le dépôt fabriqué.
    ④ CONDITIONS D'ENTRÉE — fabriqué par `fabriquer`. ⑤ SORTIE — UNE valeur : liste de (nom, vert, détail). [rend: 1]
    ⑥ TRAITEMENT — appeler `juger_une_fiche`, lire verdict, motif, premier contrôle bloquant, états, k lu. ⑦ UNITÉ — —.
    ⑧ POURQUOI — la vérité est connue d'avance. ⑨ CE QUI CLOCHE — l'ordre compte : V3 rejuge BONNE-A après V1.
    ⑩ EFFET — la porte écrit au registre des essais du dépôt fabriqué. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    sys.path.insert(0, os.path.join(dossier, "programmes"))
    P = charger(os.path.join(dossier, PORTE), "porte_j")
    C = sys.modules["CONTRATS_DES_FICHIERS"]
    VAL, NJ, NT = C.MOTS_DU_VERDICT[0], C.MOTS_DU_VERDICT[3], C.MOTS_DU_VERDICT[2]
    T = sys.modules["TENIR_LE_REGISTRE_DES_ESSAIS"]
    nb_essais = lambda: len(T.lire_le_registre(dossier)[0])      # la branche des regards (mission REGARD)
    res = []

    def ok(nom, vert, detail):
        """Range un cas. ① RÔLE — noter. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — nom, booléen, détail.
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune. [rend: 0] ⑥ TRAITEMENT — ajouter. ⑦ UNITÉ — —.
        ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        res.append((nom, bool(vert), detail))

    def juger(fiche, c="1"):
        """Juge une fiche ; une exception devient un rendu. ① RÔLE — isoler. ② CONTEXTE D'APPEL — `cas`.
        ③ ENTRÉE — fiche, cas. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le rendu ou {"erreur"}. [rend: 1]
        ⑥ TRAITEMENT — appeler. ⑦ UNITÉ — —. ⑧ POURQUOI — un cas qui lève est rouge, pas une épreuve qui tombe.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui de la porte. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        try:
            # UN SEUL CHEMIN (A-1375) : la fiche, version marquée de sa chaîne d'épreuve, est jugée par envoi — un
            # envoi d'UNE version ; le rendu de la version est celui que `juger_une_fiche` rendait (grille + `lu`)
            return P.juger_un_envoi(dossier, (fiche, ESSAI_J), [fiche], c)[fiche]
        except Exception as e:
            return {"erreur": "%s: %s" % (type(e).__name__, e), "verdict": None, "motif": "", "controles": {},
                    "premier_controle_bloquant": ""}

    etats = lambda r: {k: v["etat"] for k, v in r.get("controles", {}).items()}
    dit = lambda r: "%s · %s · %s · %s" % (r.get("verdict"), r.get("motif"), r.get("premier_controle_bloquant"),
                                          r.get("erreur") or r.get("lu", {}).get("raisons"))
    mesures = ("declaration", "annees_d_examen", "regard_unique", "observations_independantes", "gain_bat_zero",
               "bat_le_hasard", "epoques", "kelly", "taux_face_au_point_mort", "borne_basse_du_gain")
    # V14 — la porte ne reçoit RIEN d'autre que la racine, la marque, les versions et le cas : ni branche, ni instant
    # du regard. Depuis A-1375 (10-12-2026), la porte éprouvée est celle d'un ENVOI, le seul chemin (avant : la
    # signature de `juger_une_fiche`, (racine, fiche_id, cas))
    import inspect
    noms = list(inspect.signature(P.juger_un_envoi).parameters)
    ok("V14 signature de la porte = (racine, marque, versions, cas) : branche et instant fixés par la porte, jamais choisis",
       noms == ["racine", "marque", "versions", "cas"], str(noms))
    # V10b — la ligne « date_sortie » du contrôle des séances hors examen, sur des opérations fabriquées (voir
    # `vente_hors_examen` : pourquoi V10 ne l'atteint plus depuis le recul des achats du 18-12-2026) ; cible de S08
    vert_10b, detail_10b = vente_hors_examen(P)
    ok("V10b vente hors examen (après la fin, ou dans une part déjà regardée) comptée, achat permis : 2 séances ; "
       "ventes ramenées dans l'examen : 0", vert_10b, detail_10b)
    r = juger("BONNE-A")
    e = etats(r)
    ok("V1 bonne, mesures sans auteur absentes : NON TRANCHÉE (MESURE MANQUANTE voisins), ①-⑦, ⑨ et C7/C8 PASSE",
       r["verdict"] == NT and r["motif"] == "MESURE MANQUANTE voisins" and all(e.get(m) == "PASSE" for m in mesures)
       and e.get("surapprentissage") == "SANS_OBJET", dit(r) + " · " + str(e))
    # V17 — VERDICT-FICHIER (A-1341, 05-12-2026) : le jugement de V1 a ÉCRIT son verdict dans verdicts/ de la branche des
    # regards, au nom rendu, pour CETTE fiche et CE regard, au contrat VERDICT ; une seconde fiche n'écrase rien
    nom_v = (r.get("lu") or {}).get("verdict_inscrit")
    try:
        sommet, _rs = T._sommet_distant(dossier)
        arbre = subprocess.run(["git", "-C", dossier, "ls-tree", "-r", "--name-only", sommet], capture_output=True,
                               text=True).stdout.split()
        chemin_v = "%s%s.json" % (T.DOSSIER_DES_VERDICTS, nom_v)
        lu_v = json.loads(subprocess.run(["git", "-C", dossier, "show", "%s:%s" % (sommet, chemin_v)],
                                         capture_output=True, text=True).stdout) if chemin_v in arbre else {}
        ecarts_v = C.ecarts_d_une_entree("V17", lu_v, "VERDICT") if lu_v else ["absent"]
        detail_v = "nom %s · présent %s · fiche %s · préenregistrement %s/%s · verdict %s · écarts %s" % (
            nom_v, chemin_v in arbre, lu_v.get("fiche_id"), lu_v.get("preenregistrement"),
            (r.get("lu") or {}).get("regard"), lu_v.get("verdict"), ecarts_v[:2])
        vert_v = (bool(nom_v) and chemin_v in arbre and not ecarts_v and lu_v.get("fiche_id") == "BONNE-A"
                  and lu_v.get("preenregistrement") == (r.get("lu") or {}).get("regard") and lu_v.get("verdict") == NT)
    except Exception as ex:
        vert_v, detail_v = False, "%s: %s" % (type(ex).__name__, ex)
    ok("V17 le verdict de V1 est écrit dans verdicts/ de la branche des regards, au contrat VERDICT (VERDICT-FICHIER)",
       vert_v, detail_v)
    # V2 — BONNE-B, mesures sans auteur SIMULÉES : Validée
    ancien = pieces_a_venir(P)
    r = juger("BONNE-B")
    ok("V2 bonne, pièces à venir simulées : Validée", r["verdict"] == VAL, dit(r) + " · " + str(etats(r)))
    # V12 — RECALÉ LE 28-11-2026 (lot I1FIX) : depuis la réunion I1, k vient de la RESSEMBLANCE des séries des versions
    # envoyées (A-1082, `k_du_juge`), plus du compte du registre (avant : « k lu au registre, 10 versions »). Les dix
    # versions fictives de BONNE-B sont indépendantes : la ressemblance en compte dix ; k = ces dix + les autres
    # stratégies déjà jugées (V1 vient de juger BONNE-A) ; le seuil de preuve est 0,05 ÷ CE k.
    # PRÉCISÉ LE 28-11-2026 (lot I1FIX2, D1 et D2 du relecteur neuf) : V1 vient de juger BONNE-A (NON TRANCHÉE, inscrit
    # au registre des essais, le journal des jugements d'A-1082) → BONNE-B voit EXACTEMENT une autre stratégie jugée,
    # k = 11 ; la valeur est épinglée (avant : tout entier passait, et un compte toujours nul restait vert).
    kk = (r.get("lu") or {}).get("k") or {}
    ok("V12 k par ressemblance (10 versions envoyées indépendantes → 10) + 1 autre jugée (BONNE-A, V1) = 11, seuil de "
       "preuve = 0,05 ÷ 11",
       kk.get("k_des_versions") == 10 and kk.get("autres_strategies_jugees") == 1
       and kk.get("k") == 11 and r.get("seuil_de_preuve") == 0.05 / 11,
       "k %r · seuil %r" % ({c: kk.get(c) for c in ("k", "k_des_versions", "autres_strategies_jugees")},
                            r.get("seuil_de_preuve")))
    # V9 — BONNE-C, l'appelant dit cas 2, la déclaration dit 1 : jamais Validée
    # RECALÉ (lot M1FUS7, S07 SURVIT sur GitHub, passages 46167517547 puis 47080205730) : depuis JQ-4 (la frontière
    # confrontée AVANT le regard, au cas 2 seulement), un appelant CRU sur « cas 2 » est refusé par la frontière (BONNE-C,
    # déclarée en cas 1, n'a pas d'années d'examen à la frontière décidée) : NON JUGEABLE, ⑧ INCONNU — les deux attentes
    # tenaient sans que le cas soit lu à la déclaration. V9 exige donc AUSSI ce qu'il dit éprouver : la porte NOMME
    # l'écart (raison « cas ») et le chemin du cas 2 n'a pas été pris (aucune raison « frontiere_70_30 »)
    r = juger("BONNE-C", "2")
    raisons_v9 = (r.get("lu") or {}).get("raisons") or {}
    ok("V9 cas 2 annoncé, cas 1 déclaré : pas Validée, ⑧ INCONNU", r["verdict"] != VAL
       and etats(r).get("surapprentissage") == "INCONNU" and "cas" in raisons_v9
       and "frontiere_70_30" not in raisons_v9, "%s · raisons %s" % (dit(r), sorted(raisons_v9)))
    # V10 — FIN-COUPEE : les années d'examen finissent le lendemain d'un événement réussi (l'achat y tombe, sa vente
    # tomberait après). RÉÉCRIT LE 19-12-2026 (A-1547). Avant, V10 exigeait « NON TRANCHÉE (DONNÉES DE CHOIX) par ② » :
    # c'était le comportement d'avant les décisions de Jean-Luc du 18-12-2026 (16h30, « 1 » : les achats s'arrêtent
    # « délai le plus long des versions jugées ensemble + 1 » séances avant la fin de l'examen ; 19h07, « 1 » : une
    # position encore ouverte le dernier jour est vendue à la clôture de ce jour, frais compris, et le verdict le dit).
    # MESURÉ le 19-12-2026 (Z0 sur lot-dette, partie de main d64dca64e) : la porte rend « Validée » (pièces à venir
    # simulées, comme V2), ② PASSE, le verdict dit « FIN DES ACHATS RECULÉE … 21 séance(s) avant la fin » et
    # « 0 position(s) » soldée : c'est LE RECUL qui supprime l'achat du dernier jour (horizon 20 + 1 = 21 séances), pas
    # la vente forcée. V10 exige donc ce nouveau comportement, et le sabotage S30 (le recul retiré, l'ancienne porte pour
    # ce geste) doit le faire rougir.
    r = juger("FIN-COUPEE")
    lignes_fin = r.get("lignes_de_la_fin_de_l_examen") or []
    recul_v10 = re.search(r"FIN DES ACHATS RECULÉE : .* (\d+) séance\(s\) avant la fin", " ".join(lignes_fin))
    soldees_v10 = re.search(r"POSITIONS SOLDÉES À LA FIN DE L'EXAMEN : (\d+) position", " ".join(lignes_fin))
    ok("V10 achat du dernier jour d'examen supprimé par le recul (20 + 1 = 21 séances), 0 position soldée : Validée, ② "
       "PASSE (décisions de Jean-Luc du 18-12-2026, 16h30 et 19h07)",
       r["verdict"] == VAL and etats(r).get("annees_d_examen") == "PASSE" and recul_v10 is not None
       and recul_v10.group(1) == "21" and soldees_v10 is not None and soldees_v10.group(1) == "0",
       "%s · ② %s · fin de l'examen : %s" % (dit(r), etats(r).get("annees_d_examen"), lignes_fin))
    C.MESUREURS_DU_JUGE.clear()
    C.MESUREURS_DU_JUGE.update(ancien)
    # V3 — BONNE-A rejugée : ses années ont déjà été regardées (V1)
    r = juger("BONNE-A")
    ok("V3 années déjà regardées (2e jugement de BONNE-A) : NON TRANCHÉE (DONNÉES DE CHOIX) par ③", r["verdict"] == NT
       and r["motif"] == "DONNÉES DE CHOIX" and r["premier_controle_bloquant"] == "regard_unique", dit(r))
    # V13 — FILLE-A, de la lignée de BONNE-A (déclarée « BONNE-A → FILLE-A ») : les années regardées par sa mère
    r = juger("FILLE-A")
    ok("V13 fille d'une fiche déjà regardée (lignée déclarée) : NON TRANCHÉE (DONNÉES DE CHOIX) par ③",
       r["verdict"] == NT and r["motif"] == "DONNÉES DE CHOIX" and r["premier_controle_bloquant"] == "regard_unique",
       dit(r))
    # V4 — HASARD : refusée
    r = juger("HASARD")
    ok("V4 stratégie tirée au hasard : refusée (gain ou hasard BLOQUE)", r["verdict"] in (NT, C.MOTS_DU_VERDICT[1])
       and (etats(r).get("gain_bat_zero") == "BLOQUE" or etats(r).get("bat_le_hasard") == "BLOQUE"), dit(r))
    # V5 — SANS-DECL : NON JUGEABLE, et AUCUN regard inscrit
    avant = nb_essais()
    r = juger("SANS-DECL")
    ok("V5 sans déclaration : NON JUGEABLE, aucun regard inscrit", r["verdict"] == NJ and nb_essais() == avant,
       dit(r) + " · essais %d → %d" % (avant, nb_essais()))
    # V6 — REGLAGE : années d'examen = années de réglage
    r = juger("REGLAGE")
    ok("V6 années de réglage dans les années d'examen : NON TRANCHÉE (DONNÉES DE CHOIX) par ②", r["verdict"] == NT
       and r["motif"] == "DONNÉES DE CHOIX" and r["premier_controle_bloquant"] == "annees_d_examen", dit(r))
    # V7 — INCOMPLETE : NON JUGEABLE, motif « hypothese »
    avant = nb_essais()
    r = juger("INCOMPLETE")
    ok("V7 déclaration sans hypothèse : NON JUGEABLE (hypothese), aucun regard", r["verdict"] == NJ
       and r["motif"] == "hypothese"
       and nb_essais() == avant, dit(r))
    raison_decl = str((r.get("controles", {}).get("declaration") or {}).get("raison"))
    ok("V7b la liste des champs en défaut est CELLE DE LA LECTURE (hypothese ET parametres_libres « deux »), "
       "jamais refabriquée par la porte", "hypothese" in raison_decl and "parametres_libres" in raison_decl, raison_decl)
    # V16 — ANCIEN-FORMAT (lot essai-m1-porte, 03-12-2026) : la case « epoques » au format chronologique de R-505 v1
    # (« début..fin ; début..fin ») est REFUSÉE NON JUGEABLE, motif « epoques », AVANT le regard (A-1197, décision de
    # Jean-Luc du 03-12-2026 à 08h25 ; exigence E1 du superviseur R-759 : sinon le seul regard est dépensé pour un
    # verdict qui ne peut être que « MESURE MANQUANTE epoques ») — aucun regard inscrit
    avant = nb_essais()
    r = juger("ANCIEN-FORMAT")
    ok("V16 case « epoques » à l'ancien format chronologique : NON JUGEABLE (epoques) avant le regard, aucun regard",
       r["verdict"] == NJ and r["motif"] == "epoques" and nb_essais() == avant and r.get("lu", {}).get("regard") is None
       and str(((r.get("lu") or {}).get("raisons") or {}).get("epoques")).startswith(
           "NON JUGEABLE — epoques : la case doit nommer le découpage figé"),
       dit(r) + " · essais %d → %d" % (avant, nb_essais()))
    # V8 — NON-ENGAGEE : écrite sur le disque, absente de la branche. Depuis la mission REGARD, la porte exige un arbre
    # PROPRE : l'arbre sali rend tout INCONNU avant même de lire la déclaration (l'ancienne attente, NON JUGEABLE
    # « date_declaration », ne se voit plus par ce chemin : le disque n'est plus jugé).
    chemin_d = os.path.join(dossier, C.DECLARATIONS_DATEES)
    # RESTITUÉ À L'OCTET (lot essai-m1-porte, 03-12-2026) : relu en texte, le fichier perdait ses fins de ligne « \r\n »
    # (écrites par csv) à la réécriture, et l'arbre restait SALI après V8 — V15 voyait « branche » pour cette raison-là
    with open(chemin_d, "rb") as f:
        texte_d = f.read()
    with open(chemin_d, "a", encoding="utf-8", newline="") as f:
        csv.DictWriter(f, fieldnames=C.DECLARATION_DATEE).writerow(
            json.load(open(os.path.join(dossier, ".ligne_non_engagee.json"), encoding="utf-8")))
    avant = nb_essais()
    r = juger("NON-ENGAGEE")
    with open(chemin_d, "wb") as f:
        f.write(texte_d)
    ok("V8 déclaration non commitée (arbre sali) : NON TRANCHÉE (MESURE MANQUANTE declaration), raison « branche », "
       "aucun regard", r["verdict"] == NT and r["motif"] == "MESURE MANQUANTE declaration" and nb_essais() == avant
       and "arbre de travail non propre" in str(((r.get("lu") or {}).get("raisons") or {}).get("branche")), dit(r))
    # V11 — chaque jugement joué a laissé un préenregistrement ET son résultat (A-226)
    entrees, defauts = T.lire_le_registre(dossier)
    natures = sorted(e["nature"] for e in entrees.values())
    ok("V11 registre des essais : 8 préenregistrements, 8 résultats, aucun défaut",
       not defauts and natures.count("PREENREGISTREMENT") == 8 and natures.count("RESULTAT") == 8,
       "%s · %s" % (natures, defauts[:2]))
    # V15 — cas (b) du superviseur de B2/B3 : le disque ne contient plus la branche principale → INCONNU, rien de joué
    sha = subprocess.run(["git", "-C", dossier, "commit-tree", "HEAD^{tree}", "-p", "HEAD", "-m", "poussé ailleurs"],
                         capture_output=True, text=True, check=True).stdout.strip()
    subprocess.run(["git", "-C", dossier, "update-ref", "refs/remotes/origin/main", sha], check=True)
    avant = nb_essais()
    r = juger("BONNE-B")
    ok("V15 disque sans la branche principale : NON TRANCHÉE (MESURE MANQUANTE declaration), aucun regard",
       r["verdict"] == NT and r["motif"] == "MESURE MANQUANTE declaration" and nb_essais() == avant
       and "branche" in ((r.get("lu") or {}).get("raisons") or {}), dit(r))
    return res


def cas_du_monde_qui_monte(dossier):
    """Juge la stratégie SANS TALENT dans un marché qui monte : seul le contrôle du hasard doit la refuser (V18).
    ① RÔLE — Prouver, à la porte, que le contrôle 2 sait dire non (superviseur du 29-12-2026, M1).
    ② CONTEXTE D'APPEL — `main`, « --cas-hausse ». ③ ENTRÉE — `dossier` : le dépôt fabriqué avec `hausse`.
    ④ CONDITIONS D'ENTRÉE — la fiche HASARD, réglée et déclarée. ⑤ SORTIE — UNE valeur : liste d'un cas (nom, vert, détail). [rend: 1]
    ⑥ TRAITEMENT — mesures sans auteur simulées, un jugement ; vert si le gain bat zéro, si le hasard BLOQUE, si rien d'autre ne bloque et si le
    verdict n'est pas « Validée ». ⑦ UNITÉ — —. ⑧ POURQUOI — dans l'autre monde, une stratégie au hasard perd de l'argent : le contrôle du gain
    suffit à la refuser, et la porte restait verte quand celui du hasard acceptait tout. ⑨ CE QUI CLOCHE — un seul tirage de cours : il ne
    mesure pas combien de fois le contrôle se trompe, l'épreuve à météo égale le fait. ⑩ EFFET — celui de la porte. ⑪ TERMINAISON — Rend la
    main ; une exception de la porte devient un rouge. [sort: non]"""
    sys.path.insert(0, os.path.join(dossier, "programmes"))
    P = charger(os.path.join(dossier, PORTE), "porte_j")
    C = sys.modules["CONTRATS_DES_FICHIERS"]
    pieces_a_venir(P)
    try:
        r = P.juger_un_envoi(dossier, ("HASARD", ESSAI_J), ["HASARD"], "1")["HASARD"]
    except Exception as e:
        r = {"verdict": "ERREUR", "erreur": "%s: %s" % (type(e).__name__, e), "controles": {}}
    e = {k: v["etat"] for k, v in r["controles"].items()}
    bloque = sorted(k for k, x in e.items() if x == "BLOQUE")
    return [("V18 sans talent, dans un marché qui monte : elle gagne, et le contrôle du hasard SEUL la refuse",
             r["verdict"] != C.MOTS_DU_VERDICT[0] and e.get("gain_bat_zero") == "PASSE" and bloque == ["bat_le_hasard"],
             "%s · %s · %s · %s" % (r["verdict"], r.get("erreur") or r.get("motif"), e, (r["controles"].get("bat_le_hasard") or {}).get("valeur")))]


def regler(dossier):
    """Joue le réglage de chaque fiche du dépôt fabriqué et l'écrit à sa chaîne, étape « 2-assembler ».

    ① RÔLE — Donner à la porte l'historique qu'elle exige (A-1668), sans jouer la moulinette entière.
    ② CONTEXTE D'APPEL — `main`, « --regler », lancé par `fabriquer` avant le commit des déclarations.
    ③ ENTRÉE — `dossier` : le dépôt fabriqué, chaînes posées.
    ④ CONDITIONS D'ENTRÉE — cours, registre des stratégies et frontière écrits.
    ⑤ SORTIE — aucune valeur. [rend: 0]
    ⑥ TRAITEMENT — par fiche : la frontière, la dernière séance du réglage et la fin des achats par les fonctions du dépôt ; `jouer` sous
      `jeton_de_reglage`, cours coupés ; la coupe de la moulinette (`partie_de_reglage`) ; une ligne au contrat RESULTATS_DES_VERSIONS.
    ⑦ UNITÉ — euros, séances. ⑧ POURQUOI — la porte rejoue le réglage et refuse une ligne différente : la ligne ne peut pas être inventée.
    ⑨ CE QUI CLOCHE — Les colonnes que la porte ne confronte pas restent vides ; les affichages des 70 % sont donc INCONNU.
    ⑩ EFFET — Écrit e2/RESULTATS_…csv et le journal de chaque chaîne. ⑪ TERMINAISON — Rend la main ; lève. [sort: non]"""
    sys.path.insert(0, os.path.join(dossier, "programmes"))
    import COMMUN
    import CONTRATS_DES_FICHIERS as C
    import JOUER_LES_VERSIONS as JV
    import JUGE_DES_STRATEGIES as JS
    import MODULE_JUGEMENT as MJ
    import VERIFIER_LA_CHAINE as VC
    mnemo = JS.table_mnemoniques(JS.trouver(dossier, "REFERENTIEL_VALEURS"))
    cours, lecture = JS.lire_par_le_lecteur(dossier, "donnees/cours_maitre.csv", mnemo)
    mod_pos = JS.charger_module(JS.trouver(dossier, "MODULE_POSITIONS.py"), "pos_reglage_j")
    toutes = {b["date"] for s in cours.values() for b in s}
    for fiche in C.lire_les_fiches(dossier).values():
        bornes = JS.porte_0(dict(fiche))[2]
        h = COMMUN.lire_horizon_ou_aucune(fiche["horizon"])
        frontiere = MJ.frontiere_de_la_fiche(fiche, toutes, bornes)
        fin = MJ.fin_de_la_partie_de_reglage(toutes, h, frontiere)[0]
        jeton, motif = JS.jeton_de_reglage(dossier, fiche, toutes, bornes, h, fin, MJ)
        if jeton is None:
            raise RuntimeError("%s : %s" % (fiche["id"], motif))
        coupes = JV.cours_coupes_a(cours, fin)
        fin_des_achats = JV.fin_utilisable({v: [b["date"] for b in s] for v, s in coupes.items() if s}, bornes[0], fin, h)[0]
        ops, _ = JS.jouer(fiche, coupes, mnemo, JS.signal_de_la_fiche(dossier, fiche), mod_pos, periode=(bornes[0], fin_des_achats), lecture=lecture,
                          recu=jeton, types_de_marche=JS.decoupage_pour_la_fiche(dossier, fiche))
        r70 = JV.partie_de_reglage(MJ, ops, toutes, h, frontiere)[1]
        ligne = dict.fromkeys(C.RESULTATS_DES_VERSIONS, "")
        ligne.update({"id_version": fiche["id"], "strategie": fiche["id"], "essai": ESSAI_J, "horizon": fiche["horizon"], "tp": fiche["tp"],
                      "sl": fiche["sl"], "frontiere_70_30": frontiere, "periode_debut": bornes[0], "periode_fin": fin_des_achats,
                      "operations_70": str(r70["n"]), "gain_net_euros_70": "%.2f" % r70["net"]})
        ch = VC.dossier(dossier, fiche["id"], ESSAI_J)
        rel = "e2/RESULTATS_%s_%s.csv" % (fiche["id"], ESSAI_J)
        os.makedirs(os.path.join(ch, "e2"), exist_ok=True)
        with open(os.path.join(ch, rel), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(C.RESULTATS_DES_VERSIONS), lineterminator="\n")
            w.writeheader()
            w.writerow(ligne)
        VC.temoigner(ch, "2-assembler", rel)


def relancer(source, sab, hausse=False):
    """Fabrique un dépôt, y applique un sabotage, relance « --cas » et rend les cas.
    ① RÔLE — un processus et un dépôt par passage. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `source`, `sab` : le sabotage ou
    « Z0 », `hausse` : vrai pour le monde qui monte (V18). ④ CONDITIONS D'ENTRÉE — chaque texte visé présent une fois. ⑤ SORTIE — UNE valeur : liste de cas. [rend: 1]
    ⑥ TRAITEMENT — fabriquer (types figés, sabotage posé AVANT les déclarations : lot essai-m1-porte), relancer
    (DELAI_D_UN_PASSAGE), effacer. ⑦ UNITÉ — —. ⑧ POURQUOI — les modules ont les mêmes
    noms. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — dossiers /tmp/J_porte_*. ⑪ TERMINAISON — Rend la main ; lève LookupError.
    [sort: non]"""
    d = tempfile.mkdtemp(prefix="J_porte_%s_" % sab)
    try:
        # LE SABOTAGE EST POSÉ PAR `fabriquer`, AVANT LES DÉCLARATIONS, puis commité et poussé avec le dépôt (lot
        # essai-m1-porte, 03-12-2026 ; voir `fabriquer`) : la porte exige HEAD = la branche principale et un arbre
        # propre (mission REGARD), et l'empreinte du juge déclarée couvre la porte (A-1198) — posé après, il rendait
        # tout NON JUGEABLE et « mordait » pour une autre raison.
        fabriquer(source, d, figer_les_types=True, sabotage=None if sab == "Z0" else SABOTAGES[sab][:3], hausse=hausse)
        try:
            r = subprocess.run([sys.executable, "-B", ICI, "--cas-hausse" if hausse else "--cas", d], capture_output=True, text=True,
                               timeout=DELAI_D_UN_PASSAGE, cwd=d)
        except subprocess.TimeoutExpired:
            return [("relance", False, "plus de %d s" % DELAI_D_UN_PASSAGE)]
        try:
            return [tuple(x) for x in json.loads(r.stdout.strip().splitlines()[-1])]
        except (ValueError, IndexError):
            return [("relance", False, (r.stderr or r.stdout)[-600:])]
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main(argv):
    """Joue Z0, puis chaque sabotage avec « --saboter ».
    ① RÔLE — Le chef d'orchestre. ② CONTEXTE D'APPEL — la ligne de commande. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — « --cas » : jouer les cas
    et écrire leur JSON ; sinon Z0, puis les sabotages ; un sabotage MORD si le cas qu'il vise rougit. ⑦ UNITÉ — —.
    « --monde-qui-monte » ne joue que V18.
    « --sabotage=NOM » (répétable) ne joue que ces sabotages : la série complète dure plus de 5 minutes.
    ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    if argv[:1] == ["--cas"]:
        print(json.dumps(cas(argv[1]), ensure_ascii=False))
        return 0
    if argv[:1] == ["--cas-hausse"]:
        print(json.dumps(cas_du_monde_qui_monte(argv[1]), ensure_ascii=False))
        return 0
    if argv[:1] == ["--regler"]:
        regler(argv[1])
        return 0
    if not argv:
        print(__doc__)
        return 2
    source = os.path.abspath(argv[0])
    z0 = ([] if "--monde-qui-monte" in argv else relancer(source, "Z0")) + relancer(source, "Z0", hausse=True)
    rouges = [c for c in z0 if not c[1]]
    for nom, vert, detail in z0:
        print("  %s  %s%s" % ("VERT " if vert else "ROUGE", nom, "" if vert else "\n         " + str(detail)[:900]))
    print("== Z0 : %d cas, %d rouge(s)" % (len(z0), len(rouges)))
    code = 1 if rouges else 0
    choisis = [a.split("=", 1)[1] for a in argv if a.startswith("--sabotage=")]
    if "--saboter" in argv or choisis:
        for sab in (choisis or SABOTAGES):
            vise = SABOTAGES[sab][3]
            r = relancer(source, sab, hausse=vise == "V18")
            mord = any(n.startswith(vise + " ") and not v for n, v, _d in r)
            print("  %s %s — %s" % ("MORD  " if mord else "SURVIT", sab, next((n for n, _v, _d in r if
                                                                              n.startswith(vise + " ")), r[0][0])))
            code = code or (0 if mord else 1)
    print("VERDICT : %s" % ("conforme" if code == 0 else "NON CONFORME"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
