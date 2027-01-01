#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py — Mer 25-11-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Éprouve le LANCEUR UNIQUE, programmes/LANCER_UNE_STRATEGIE.py (A-965), en moins de deux minutes : il
enchaîne ⓪ → ① → ② → ③ → ④ par le VRAI enchaîneur (programmes/ENCHAINER_LA_MOULINETTE.py) et sa VRAIE garde
(programmes/VERIFIER_LA_CHAINE.py), sur une copie fabriquée qui porte une FICHE FACTICE (FAUX-LANCEUR-V1, essai E01) et
des cours FABRIQUÉS, tous datés de 2024 ou après ; les programmes de la moulinette de cette copie (PREPARER, DECLINER,
JOUER, TRIER, et le JUGE) sont des DOUBLURES de quelques lignes qui écrivent ce que l'enchaîneur attend. Aucun cours réel n'est lu,
aucun cours de 2000 à 2023 n'est regardé : la doublure de JOUER refuse (code 3) toute date d'avant 2024. Puis des
SABOTAGES du lanceur, de la garde (VERIFIER_LA_CHAINE.py) et de l'enchaîneur (une copie du programme, texte changé) :
chacun doit faire tomber au moins un cas ; un sabotage qui ne fait rien tomber rend l'épreuve rouge (« une épreuve qui
reste verte quand on retire ce qu'elle teste est une décoration »). Depuis le RELU Cowork du 25-11-2026 (pointe
c83732b53) : la famille se lit au CODE du module (L-1 : graphies du chemin, copie sous un autre nom), la garde vit à la
porte de ④ et tient contre l'enchaîneur appelé à la main (L-2), le découpage se lit dans le journal (L-3), la famille
est refusée avant ⓪ (L-4). Depuis le RELU Cowork du 25-11-2026 à 14h20 (pointe c5a0f4c5b) et le superviseur R-759
du même jour : la garde compte aussi la VERSION visée et le module de la fiche jugée (L-6, cas C15, C15c) ; la doublure
de JOUER lit la tranche par la vraie fonction (L-12, cas C16) ; l'enchaîneur refuse une tranche écrite avec un zéro de
tête ou hors du découpage (L-10, L-7, cas C17) ; la déclaration se lit au journal, pas au fichier seul (L-8, cas C18).
Depuis le RELU Cowork du 25-11-2026 à 15h03 et la décision de Jean-Luc du même jour à 15h09 : la VRAIE porte du juge
passe le module de la fiche jugée à la garde (N-1, cas C19, juge factice) ; « jouer 3 3 » est refusé (N-2, C17) ; la
version visée « fiche elle-même » et le module vide ont leurs cas (N-4, C20, C21) ; la référence de la famille est
FIGÉE au contrat (L-11, C13 fermés : C13, C13b) et s'auto-vérifie (C22).

USAGE
    python3 -B tests/EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py <source> [--sans-sabotages] [--seulement=S1,SG7x]

① RÔLE — Prouver que le lanceur enchaîne, reprend, s'arrête sur la validation des réglages, refuse ④ pour une famille
  déjà jouée sur 2000-2023 sans déclaration (A-777, C12), juge toutes les versions retenues, et rougit quand une étape
  est sautée.
② CONTEXTE D'APPEL — À la main, ou par la certification (qui lance chaque tests/*.py avec la seule copie).
③ ENTRÉE — `<source>` : la racine d'une copie du dépôt (ses programmes/ sont éprouvés) ; `--sans-sabotages` : les cas
  seulement ; `--seulement=<noms>` : les seuls sabotages nommés, séparés par des virgules (un nom inconnu → 2), pour
  ménager la mémoire partagée (20-12-2026).
④ CONDITIONS D'ENTRÉE — `<source>/programmes/LANCER_UNE_STRATEGIE.py` existe.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 un cas tombe ou un sabotage ne mord pas · 2 l'épreuve n'a pas pu
  tourner (ancre de sabotage absente, usage faux — R-734).
⑥ TRAITEMENT — ① un dossier de travail sous /dev/shm (sinon /tmp) · ② les cas C1 à C22 sur les vrais programmes ·
  ③ chaque sabotage : une copie du dossier des programmes faite de liens (et emp.py lié à côté, que LIRE_LE_CODE
  cherche au-dessus de programmes/), le programme visé remplacé par son texte saboté, les cas rejoués, au moins un doit
  tomber · ④ le dossier de travail effacé.
⑦ UNITÉ — secondes.
⑧ POURQUOI — R-731 : épreuves avec sabotages ; A-965.
⑨ CE QUI CLOCHE — ① Les programmes de la moulinette sont des doublures : leur vrai comportement est éprouvé par
  tests/EPREUVES_ENCHAINER_LA_MOULINETTE_Jeu_19-11-2026.py, pas ici. ② Le contrôle « code 0 sans témoin » du lanceur
  n'a aucun cas : le vrai enchaîneur n'écrit jamais l'un sans l'autre (nommé à la passe ④). ③ La branche
  « github-non-branche » de l'ancienne `ou_jouer` a disparu le 19-12-2026 (A-1559) ; ses quatre réponses actuelles
  sont jouées par G0, chaque cas avec SON environnement posé par le pilote (GITHUB_ACTIONS retirée, ou posée pour G0g :
  sur une machine de GitHub, « local » est la bonne réponse) — Lanceur du passage 50563024162 rouge sur G0 parce que
  le cas héritait de GITHUB_ACTIONS=true. ④ La porte du
  VRAI juge n'est pas jouée (doublure) : C11b appelle `V.motifs` comme elle, avec une version visée. ⑤ La doublure de
  JOUER découpe par la VRAIE fonction `JOUER_LES_VERSIONS.tranche` de la source, et sa doublure d'assemblage refuse un
  doublon ou un manque comme la vraie (MINEUR de L-3) ; elle LIT la tranche par la VRAIE
  `JOUER_LES_VERSIONS.lire_la_tranche` (L-12). Depuis le lot SERIESTR (02-12-2026), elle écrit les séries quotidiennes
  à côté de chaque tranche et son assemblage les exige et les réunit, comme le vrai (lot SERIESK). C16 n'a PAS de sabotage propre : la doublure vit dans l'épreuve, pas
  dans programmes/ (accepté par le superviseur R-759 du 25-11-2026, Q5). ⑥ L-11 et C13 FERMÉS par la décision de Jean-Luc
  du 25-11-2026 à 15h09 (« 1 » à « graver au contrat les empreintes du code de C5 ») : la référence de la famille est
  l'ensemble FIGÉ de CONTRATS.CODE_DES_FAMILLES_DEJA_JOUEES ; C13 (lignes C5E10-QA-V1 retirées) et C13b (une ligne
  C5E10-QA-V1 ajoutée sur un autre module) REFUSENT désormais, C22 prouve l'auto-vérification (code de C5 changé sous
  la racine → code 2). Les modules « C5 » de la copie fabriquée portent donc le VRAI code de C5, lu dans la source
  (jamais exécuté ici : seule son empreinte compte). ⑦ `porte_du_juge` est jouée par C19 avec un juge FACTICE
  (`porte_du_juge_factice`, ⑨ ①) : le VRAI juge ne l'est pas.
  ⑧ (A-1559) Les cas G0, G7-G9 jouent le VRAI lanceur et de VRAIS dépôts git LOCAUX ; TRANSPORTER
  (envoyer, attendre, recevoir), T.famille et D.lire_la_strategie_a_jouer sont des BOUCHONS (PILOTE) — ni le relais,
  ni GitHub, ni la vraie famille MoulGen, ni le vrai `attendre` ne sont joués ; la machine et le rassemblement sont
  remplacés par l'enchaîneur lancé sur la copie. Les sabotages « SG » ne rejouent que ces cas. Depuis le 20-12-2026
  (superviseur R-759, B1-B3 et N3) : G0c famille MoulGen sur une autre commande ; G7x, G7y la branche de jeu ne porte
  que des données ; G9x une exception imprévue de l'envoi écrit « ÉCHEC ». Reprise du 20-12-2026 (superviseur R-759,
  B1-bis, B3-bis, N1, N2) : G9, G9u N par la capacité de MoulGen (aucune tranche vide), G9e/G9f la garde « trop de
  versions » et sa limite (coût de référence remplacé par le pilote), G9o l'option --mesure= retirée, G9n un N fixé
  qui contredit la capacité ; G7t, G7z la branche de jeu ne porte que les fichiers de ce lancement (la table des
  épreuves refusée), G7x2, G7y2 le second filet « s'exécute » ; G9b, G9w, G9p les passages présents AVANT l'envoi
  écartés (renvoi, numéros décroissants, premier tour d'une reprise) — le bouchon d'attente RELÈVE `deja`, le vrai
  filtre est éprouvé par G5c et G6d de l'épreuve du transport. Superviseur R-759 du 20-12-2026 sur RJ-3, B1 : G7j main
  avancé et un témoin de tranche déjà au journal → refus « repartir d'une chaîne neuve » (sabotage SG7j) ; réparé
  par la propriété (base des tranches inscrite dans l'état) : G7k ancienne branche supprimée → refus, G7r2 tranche
  reçue sur la branche neuve puis relance au même main → reprise, G7l témoin sans base inscrite → refus (sabotages
  SG7j, SG7l, SG7i). A-1583 du 20-12-2026 : G10, G10m, G10i, G10d, G10r — la REPRISE attend les passages vivants
  (bouchon `attendre_les_vivants`, qui le journalise), reçoit les tranches déjà VERTES sur la pointe (bouchon
  `resultats_de_la_pointe`), renvoie les rouges et les absentes, n'envoie rien sur un relevé impossible (sabotages
  SG10a à SG10e) ; le cas réel (63 tranches toutes vertes) est reproduit à 7 tranches, la taille de la fiche factice ;
  les VRAIS `passages_vivants`, `attendre_les_vivants` et `resultats_de_la_pointe` sont éprouvés par G7 et G8 de
  l'épreuve du transport. A-1584 du 20-12-2026 : G11, G11r, G11x — une branche de jeu par paquet au même commit,
  réservoir réduit à 3 places par le pilote (sabotages SG11a à SG11d) ; la VRAIE répartition et la largeur lue dans le
  fabricant sont éprouvées par G9 de l'épreuve du transport ; le vrai envoi (ENVOYER) n'est pas joué ici.
⑩ EFFET — Écrit sous le dossier de travail seulement.
⑪ TERMINAISON — Chaque lancement est borné à 120 s. [sort: oui — code]
"""

# LA GARDE DE « JOUER » (lot P ; A-1696, 30-12-2026) : hors de GitHub, l'enchaîneur n'admet « jouer » que sur un accord écrit au BACKLOG
# officiel pour CETTE stratégie et CET essai. L'épreuve en fabrique un, factice, pour ses fiches factices ; il vaut pour ce processus et
# ses enfants, ici ET sur GitHub (elle retire, ou peut retirer, GITHUB_* de l'environnement de l'enchaîneur).
import os as _os_garde, re as _re_garde, sys as _sys_garde  # noqa: E401,E402
_sys_garde.path.insert(0, _os_garde.path.join(_os_garde.path.dirname(_os_garde.path.abspath(__file__)), "outils"))
import PREPARER_UNE_CHAINE_D_EPREUVE as _outil_garde  # noqa: E402
_outil_garde.accord_hors_github([("FAUX-LANCEUR-V1", "E01"), ("C5E10-QA-V1", "E01"), ("FAUX-SUIVANTE", "E01"), ("FAUX-NON-VALIDEE", "E01")])
import hashlib
import json
import os
import csv
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
# LE CHEMIN DU REGISTRE DES STRATÉGIES SE LIT AU CONTRAT, jamais recopié ici (R-708 : deux écritures d'une même chose
# divergent toujours ; garde-fou G1 de tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py, réparé le
# 21-12-2026). Le contrat du dépôt de cette épreuve est chargé sous un nom propre, sans toucher sys.path ni
# sys.modules : un `import CONTRATS_DES_FICHIERS` fait plus loin depuis une copie reste celui de la copie.
import importlib.util as _iu_du_registre  # noqa: E402
_spec_du_registre = _iu_du_registre.spec_from_file_location("_contrat_du_registre", os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "programmes", "CONTRATS_DES_FICHIERS.py"))
_contrat_du_registre = _iu_du_registre.module_from_spec(_spec_du_registre)
_spec_du_registre.loader.exec_module(_contrat_du_registre)
REGISTRE_DES_STRATEGIES = _contrat_du_registre.REGISTRE_DES_STRATEGIES     # « donnees/<nom du registre> »
SID, ESSAI, N = "FAUX-LANCEUR-V1", "E01", 3
CH = "CHAINE_%s_%s" % (SID, ESSAI)
LANCEUR = "LANCER_UNE_STRATEGIE.py"
FIN = "TERMINÉ : ⓪ ① ② ③ ④ faits"
DECL = "--famille-deja-jouee-declaree=Jean-Luc, essai factice de l'épreuve"

# LES DOUBLURES — chacune écrit ce que l'enchaîneur attend d'elle, au nom qu'il lui donne.
DOUBLURES = {
    "PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py": r'''
import os, shutil, sys
reg, sid, vois, essai, sortie = sys.argv[1:6]
nom = "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (sid, essai)
shutil.copyfile(os.path.join("donnees", "combinatoires", nom), os.path.join(sortie, nom))
''',
    "DECLINER_LES_STRATEGIES.py": r'''
import csv, os, sys
reg, variables, sortie = sys.argv[1:4]
sid, essai = os.path.basename(variables)[len("VARIABLES_DE_DECLINAISON_"):-4].rsplit("_", 1)
with open(os.path.join(sortie, "COMBINATOIRE_%s_%s.csv" % (sid, essai)), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["id_version", "tp", "sl", "horizon", "univers"])
    for i in range(1, 8):
        w.writerow(["%s-%s-%04d" % (sid, essai, i), 2 + i, 2, 10, "CAC40"])
''',
    "JOUER_LES_VERSIONS.py": r'''
import csv, os, sys
sys.path.insert(0, SOURCE_DES_PROGRAMMES)
from JOUER_LES_VERSIONS import tranche as decouper, lire_la_tranche   # LE découpage et SA lecture, les vraies (R-708)
def lire(p):
    with open(p, newline="") as fh:
        return list(csv.DictReader(fh))
def ecrire(p, lignes):
    with open(p, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CHAMPS, lineterminator="\n")
        w.writeheader(); w.writerows(lignes)
CHAMPS = ["id_version", "tp", "sl", "horizon", "univers", "gain", "periode_fin", "frontiere_70_30"]
if sys.argv[1] == "--assembler":
    # « --cours=… » (l'enchaîneur le passe depuis le 27-11-2026, A-1076) n'est pas une tranche
    comb, sortie, tranches = sys.argv[2], sys.argv[3], [a for a in sys.argv[4:] if not a.startswith("--")]
    toutes = [l for t in tranches for l in lire(t)]
    par_id = {l["id_version"]: l for l in toutes}
    ids = [l["id_version"] for l in lire(comb)]
    if len(par_id) != len(toutes) or set(par_id) != set(ids):
        print("doublure : assemblage refusé, version en double ou manquante"); sys.exit(1)
    # depuis le lot SERIESK (02-12-2026, A-1082) le vrai assemblage RÉUNIT, à côté du fichier assemblé, les séries
    # quotidiennes écrites à côté de CHAQUE tranche, et refuse une tranche sans séries ; l'enchaîneur (étape juger) les
    # pose pour k. Depuis le lot SERIESTR (02-12-2026), la doublure fait de même : nom et en-tête lus au CONTRAT
    # (R-708), refus d'une tranche sans séries, d'une série d'une version hors de sa tranche, et d'un fichier de séries
    # déjà présent (rien n'est écrasé) — sinon le transport des tranches sans leurs séries restait vert (panne M1PREP).
    import CONTRATS_DES_FICHIERS as C
    series = {}
    for t in tranches:
        f_s = C.chemin_des_series_a_cote(t)
        if not os.path.isfile(f_s):
            print("doublure : séries de la tranche absentes (%s)" % f_s); sys.exit(1)
        dans = {l["id_version"] for l in lire(t)}
        for l in lire(f_s):
            if l["id_version"] not in dans:
                print("doublure : série d'une version hors de sa tranche (%s)" % l["id_version"]); sys.exit(1)
            series.setdefault(l["id_version"], []).append([l["id_version"], l["date"], l["gain_eur"]])
    f_series = C.chemin_des_series_a_cote(sortie)
    if os.path.exists(f_series):
        print("doublure : le fichier des séries existe déjà"); sys.exit(1)
    ecrire(sortie, [par_id[i] for i in ids])
    with open(f_series, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(C.SERIE_D_UNE_VERSION_ENVOYEE)
        w.writerows(l for i in ids for l in series.get(i, []))
    sys.exit(0)
comb, sortie, tranche = sys.argv[2], sys.argv[3], sys.argv[4]
import CONTRATS_DES_FICHIERS as C
derniere = max(c["date"] for c in lire(os.path.join("donnees", "cours_factices_2024.csv")))
if C.OPTION_DIRE_LA_PARTIE in sys.argv:   # les bornes seules, comme le vrai JOUER depuis le 31-12-2026 : rien n'est joué
    if not os.path.exists("SANS_PARTIE_JOUER"):
        print("%s%s,%s" % (C.LIGNE_DE_LA_PARTIE_JOUEE, derniere, derniere))
    sys.exit(0)
try:
    k, n = lire_la_tranche([tranche])      # refuse k >= N comme le vrai (L-12 du RELU Cowork du 25-11-2026)
except ValueError as e:
    print("doublure : %s" % e); sys.exit(2)
if os.path.exists("SABOTAGE_JOUER_%d" % k):
    print("doublure : tranche %d en échec demandé" % k); sys.exit(1)
cours = lire(os.path.join("donnees", "cours_factices_2024.csv"))
if any(c["date"] < "2024-01-01" for c in cours):
    print("doublure : date d'avant 2024 refusée"); sys.exit(3)
somme = sum(float(c["cloture"]) for c in cours)
jouees = [dict(l, gain=round(somme * float(l["tp"]) / 1000, 2), periode_fin=derniere, frontiere_70_30="2030-01-01")
          for l in decouper(lire(comb), k, n)]
ecrire(sortie, jouees)
# LA PARTIE DE RÉGLAGE JOUÉE, comme le vrai JOUER depuis le 18-12-2026 (relue par l'étape ④ de l'enchaîneur ; ligne au
# CONTRAT, R-708) ; le fichier SANS_PARTIE_JOUER dans la copie la fait omettre (l'étape ④ doit alors refuser)
if not os.path.exists("SANS_PARTIE_JOUER"):
    print("%s%s,%s" % (C.LIGNE_DE_LA_PARTIE_JOUEE, derniere, derniere))
# LES SÉRIES À CÔTÉ DE LA TRANCHE, comme le vrai JOUER hors essai déclaré (lot SERIESK) : une ligne par version, au nom
# et à l'en-tête du CONTRAT ; le fichier SANS_SERIES_JOUER_<k> dans la copie les fait omettre (épreuve de DECOUPER).
if not os.path.exists("SANS_SERIES_JOUER_%d" % k):
    import CONTRATS_DES_FICHIERS as C
    with open(C.chemin_des_series_a_cote(sortie), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(C.SERIE_D_UNE_VERSION_ENVOYEE)
        w.writerows([l["id_version"], "2024-01-02", repr(float(l["gain"]))] for l in jouees)
''',
    "TRIER_LES_VARIANTES.py": r'''
import csv, sys
sortie, resultats = sys.argv[2], sys.argv[3]
with open(resultats, newline="") as fh:
    lignes = sorted(csv.DictReader(fh), key=lambda l: -float(l["gain"]))[:2]
with open(sortie, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(lignes[0]), lineterminator="\n")
    w.writeheader(); w.writerows(lignes)
''',
    # LA FICHE COMPLÈTE (A-787, 23-12-2026) : le texte et le tableau que le lanceur range au carnet et imprime ; le
    # fichier SABOTAGE_FICHE dans la copie la fait échouer ; SABOTAGE_FOURCHETTE lui fait oublier la fourchette (A-1669).
    "FAIRE_LA_FICHE_COMPLETE.py": r'''
import csv, os, sys
sys.path.insert(0, SOURCE_DES_PROGRAMMES)
import CONTRATS_DES_FICHIERS as C, VERIFIER_LA_CHAINE as V
if os.path.exists("SABOTAGE_FICHE"):
    print("FICHE REFUSÉE : doublure en échec demandé"); sys.exit(1)
ch, vide, t = sys.argv[2], "--aucune-operation" in sys.argv, V.temoins(sys.argv[2])
base = os.path.join(ch, t["1-decliner"][0].split("/")[-1].replace("COMBINATOIRE_", C.PREFIXE_DE_LA_FICHE)[:-4])
with open(base + ".csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, C.FICHE_COMPLETE, lineterminator="\n")
    w.writeheader()
    if not vide:
        w.writerow({"id_version": "factice", "empreinte_des_resultats": t["2-assembler"][1]})
if not vide and not os.path.exists("SABOTAGE_FOURCHETTE"):
    with open(base.replace(C.PREFIXE_DE_LA_FICHE, C.PREFIXE_DE_LA_FOURCHETTE) + ".csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, C.FOURCHETTE_SELON_LE_DEPART, lineterminator="\n")
        w.writeheader()
        for ans, x in ((5, 0), (1, 9)):
            w.writerow({"id_version": "factice", "duree_ans": ans, "mauvais_eur": -2749 - x, "normal_eur": 4330 + x, "bon_eur": 9788 + x, "departs_perdants_pct": 18 + x,
                        "periodes_separees": 3, "departs_essayes": 3295, "empreinte_des_resultats": t["2-assembler"][1]})
with open(base + ".txt", "w", encoding="utf-8") as fh:
    fh.write("FICHE FACTICE%s\n" % (" SANS OPÉRATION" if vide else ""))
''',
    "JUGE_DES_STRATEGIES.py": r'''
import os, sys
racine, ident = sys.argv[1:3]
if os.path.exists(os.path.join(racine, "SABOTAGE_JUGE")):
    print("doublure : juge en échec demandé"); sys.exit(1)
if os.path.exists(os.path.join(racine, "SABOTAGE_JUGE_" + ident)):   # une seule version refusée, avec les mots du vrai juge
    print("    TEST EN SUPPOSANT LE PIRE (A-1388) : NON FAIT — fiche « sans stop » : motif de %s" % ident)
    print("une ligne sans rapport\nFICHES EN ÉCHEC (1) : %s — code de sortie 1 (R-734)" % ident); sys.exit(1)
if os.path.exists(os.path.join(racine, "PANNE_DU_JUGE")):   # une machine en panne n'est pas un refus
    quoi = open(os.path.join(racine, "PANNE_DU_JUGE")).read()
    print("doublure : début du jugement de %s" % ident, flush=True)
    if quoi.startswith("    "):   # une panne que le juge rattrape : il écrit sa ligne, puis la même fin que pour un refus
        print("%s\nFICHES EN ÉCHEC (1) : %s — code de sortie 1 (R-734)" % (quoi, ident)); sys.exit(1)
    if quoi == "code 2":
        print("REFUS : cours illisibles"); sys.exit(2)
    if quoi == "tué":
        os.kill(os.getpid(), 9)
    raise MemoryError("plantage voulu")
print("doublure du juge : %s jugée (aucun cours lu)" % ident)
print("doublure du juge, options : %s" % " ".join(sys.argv[3:]))
''',
}


# LES MODULES DE SIGNAL FACTICES — du CODE (la famille se lit à l'empreinte du code, sans les textes explicatifs).
def code_de_c5():
    """Rend (chemin de référence, texte du VRAI module C5) lus dans la source. [rend: 2]

    ①–⑪ : ① la famille déjà vue de l'épreuve est C5 elle-même, depuis que sa référence est FIGÉE au contrat (L-11,
    décision de Jean-Luc du 25-11-2026 à 15h09) · ② `fabriquer` · ③ — (SOURCE_DES_PROGRAMMES) · ④ la source porte le
    contrat et le module · ⑤ DEUX valeurs · ⑥ le chemin vient de CONTRATS.CODE_DES_FAMILLES_DEJA_JOUEES de la source
    (jamais recopié, R-708), le texte du fichier de la source · ⑦ — · ⑧ le code n'est jamais exécuté : seule son
    empreinte compte · ⑨ — · ⑩ lit · ⑪ rend la main. [sort: non]
    """
    import importlib.util
    spec = importlib.util.spec_from_file_location("contrats_de_la_source",
                                                  os.path.join(SOURCE_DES_PROGRAMMES, "CONTRATS_DES_FICHIERS.py"))
    C = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(C)
    chemin = C.CODE_DES_FAMILLES_DEJA_JOUEES["C5E10-QA-V1"][0]
    return chemin, open(os.path.join(os.path.dirname(SOURCE_DES_PROGRAMMES), chemin), encoding="utf-8").read()


MODULE_NEUF = '''"""Module factice d'une famille neuve."""
def signal(cours):
    return [c < 100 for c in cours]
'''


def ecrire_dans_la_copie(dossier, rel, texte):
    """Écrit un fichier d'une racine jetable, sans jamais suivre un lien vers le vrai dépôt. [rend: rien]

    ① RÔLE — Une épreuve ne doit pas pouvoir écrire dans le vrai dépôt. ② CONTEXTE D'APPEL — `poser_la_fiche_de_l_idee`.
    ③ ENTRÉE — `dossier` : la racine jetable ; `rel` : le chemin sous elle ; `texte`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — aucune valeur. ⑥ TRAITEMENT — ① refuser un dossier qui, liens suivis, sort de la racine · ② si le fichier est
      un lien, retirer le LIEN, pas ce qu'il vise · ③ écrire. ⑦ UNITÉ — —
    ⑧ POURQUOI — le 26-12-2026 à 18h29, l'épreuve « un seul réglage », dont donnees/ est fait de liens, a remplacé le vrai
      catalogue des idées, 326 lignes, par une ligne factice. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — écrit sous `dossier`. ⑪ TERMINAISON — rend la main, ou lève ValueError. [sort: non]
    """
    chemin = os.path.join(dossier, *rel.split("/"))
    if not (os.path.realpath(os.path.dirname(chemin)) + os.sep).startswith(os.path.realpath(dossier) + os.sep):
        raise ValueError("%s mène hors de la racine jetable : rien n'est écrit" % rel)
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    if os.path.islink(chemin):
        os.remove(chemin)
    with open(chemin, "w", encoding="utf-8") as fh:
        fh.write(texte)


def poser_la_fiche_de_l_idee(dossier, strategie):
    """Écrit sous `dossier` un catalogue d'une idée factice, C-01, reliée à `strategie`, et sa fiche complète. [rend: rien]

    ① RÔLE — Une stratégie factice est « nouvelle » : le lanceur exige la fiche de son idée (Jean-Luc, 26-12-2026).
    ② CONTEXTE D'APPEL — `fabriquer` ; tests/EPREUVES_D_UN_SEUL_REGLAGE_SANS_STOP_Ven_25-12-2026.py.
    ③ ENTRÉE — `dossier` : une racine jetable, avec donnees/ ; `strategie`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — aucune valeur. ⑥ TRAITEMENT — deux fichiers, aux colonnes et aux titres du contrat. ⑦ UNITÉ — —
    ⑧ POURQUOI — le refus lui-même est éprouvé par tests/EPREUVES_DES_FICHES_DES_IDEES_Sam_26-12-2026.py.
    ⑨ CE QUI CLOCHE — remplace le catalogue de la racine jetable. ⑩ EFFET — écrit sous `dossier`, jamais ailleurs.
    ⑪ TERMINAISON — rend la main. [sort: non]
    """
    K = _contrat_du_registre
    ecrire_dans_la_copie(dossier, K.CATALOGUE_DES_IDEES,
                         ";".join(K.CATALOGUE_DES_IDEES_COLONNES) + "\nC-01" + ";factice" * 8 + ";FICHE:%s\n" % strategie)
    ecrire_dans_la_copie(dossier, K.DOSSIER_DES_FICHES_DES_IDEES + "/C-01.md", "# C-01 · factice\n" + "".join(
        "\n## %d · %s\n\nnon dit\n" % x for x in enumerate(K.RUBRIQUES_D_UNE_FICHE, 1)))


def fabriquer(dossier, valide=True, module="programmes/MODULE_FAUX_NEUF.py"):
    """Fabrique une racine factice ; rend son chemin. [rend: 1]

    ① RÔLE — La copie jetable : fiche factice, réglages, cours de 2024, doublures, modules de signal factices.
    ② CONTEXTE D'APPEL — chaque cas.
    ③ ENTRÉE — `dossier` (absent) ; `valide` : la mention de validation est-elle écrite ? `module` : le module de
      signal de la fiche factice, tel qu'écrit au registre (programmes/MODULE_FAUX_C5.py porte le VRAI code de C5,
      `code_de_c5`, et fait donc une famille déjà jouée ; « ./programmes/… » ou la copie MODULE_COPIE_DU_C5.py aussi).
    ④ CONDITIONS D'ENTRÉE — SOURCE_DES_PROGRAMMES est posé par `main`.
    ⑤ SORTIE — UNE valeur : le chemin. ⑥ TRAITEMENT — fichiers écrits. ⑦ UNITÉ — —
    ⑧ POURQUOI — aucun cours réel, aucune date d'avant 2024 (consigne du 25-11-2026). ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — écrit sous `dossier`. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    os.makedirs(os.path.join(dossier, "donnees", "combinatoires"))
    os.makedirs(os.path.join(dossier, "programmes"))
    for nom, texte in DOUBLURES.items():
        with open(os.path.join(dossier, "programmes", nom), "w", encoding="utf-8") as fh:
            fh.write(texte.lstrip().replace("SOURCE_DES_PROGRAMMES", repr(SOURCE_DES_PROGRAMMES)))
    ref, c5 = code_de_c5()
    # Le VRAI code de C5 : au chemin de référence (l'auto-vérification le lit), sous un autre nom (MODULE_FAUX_C5.py),
    # et recopié avec un commentaire de plus (MODULE_COPIE_DU_C5.py : L-1, A1c du RELU Cowork).
    for nom, texte in ((os.path.basename(ref), c5), ("MODULE_FAUX_C5.py", c5),
                       ("MODULE_COPIE_DU_C5.py", "# un commentaire qui n'est pas du code\n" + c5),
                       ("MODULE_FAUX_NEUF.py", MODULE_NEUF)):
        with open(os.path.join(dossier, "programmes", nom), "w", encoding="utf-8") as fh:
            fh.write(texte)
    with open(os.path.join(dossier, *REGISTRE_DES_STRATEGIES.split("/")), "w", encoding="utf-8") as fh:
        fh.write("id,tp,sl,horizon,univers,etat_vie,statut,origine,module_signal\n")
        fh.write("C5E10-QA-V1,4,2,10,CAC40,LABO,fiche factice,,programmes/MODULE_FAUX_C5.py\n")
        fh.write("%s,4,2,10,CAC40,LABO,fiche factice de l'épreuve,,%s\n" % (SID, module))
    poser_la_fiche_de_l_idee(dossier, SID)
    mention = "Jean-Luc le 25-11-2026" if valide else "à valider"
    with open(os.path.join(dossier, "donnees", "combinatoires",
                           "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI)), "w", encoding="utf-8") as fh:
        fh.write("strategie,essai,parametre,valeur_fiche,valeurs_a_essayer,unite,jouable,raison,valide_par,prepare_le\n")
        # TOUTE LA LISTE COMMUNE, lue dans le vrai VOISINAGE.csv (A-1696) : l'enchaîneur refuse un tableau raccourci ; la doublure
        # de DECLINER en fait sept versions quoi qu'il porte
        commune = os.path.join(SOURCE_DES_PROGRAMMES, "..", "donnees", "combinatoires", "VOISINAGE.csv")
        shutil.copyfile(commune, os.path.join(dossier, "donnees", "combinatoires", "VOISINAGE.csv"))
        with open(commune, encoding="utf-8-sig", newline="") as fc:
            listes = {l["parametre"]: l["liste"] for l in csv.DictReader(fc)}
        for p, v in (("tp", listes["tp"] or "2;3;4;5;6;7;8"), ("sl", listes["sl"]), ("horizon", listes["horizon"]),
                     ("quand_jouer", listes["quand_jouer"]), ("univers", "CAC40")):
            fh.write("%s,%s,%s,x,%s,u,OUI,factice,%s,2026-11-25 12h00 Paris\n" % (SID, ESSAI, p, v, mention))
    with open(os.path.join(dossier, "donnees", "cours_factices_2024.csv"), "w", encoding="utf-8") as fh:
        fh.write("date,cloture\n")
        for j in range(1, 21):
            fh.write("2024-03-%02d,%d\n" % (j, 100 + j))
    # LE CARNET (A-768 ③) relève l'empreinte des cours fixés à ⓪ : les 20 ans par défaut, ou le maître. Deux fichiers
    # FACTICES à leurs noms, lus dans le programme qui les porte ; aucune doublure ne les lit.
    vingt_ans = _re_garde.search(r'^COURS_DES_VINGT_ANS = "([^"]+)"', open(os.path.join(
        SOURCE_DES_PROGRAMMES, "PREPARER_LA_MOULINETTE_D_ESSAI.py"), encoding="utf-8").read(), _re_garde.M).group(1)
    os.makedirs(os.path.join(dossier, "temoins"))
    for rel in (vingt_ans, "donnees/cours_maitre.csv"):
        with open(os.path.join(dossier, rel), "w", encoding="utf-8") as fh:
            fh.write("date,cloture\n2024-03-01,101\n")
    with open(os.path.join(dossier, "donnees", "REGLAGES_DU_REGISTRE_DES_ESSAIS.csv"), "w", encoding="utf-8") as fh:
        fh.write(reglages_du_carnet())
    return dossier


# LE CARNET DES RÉSULTATS (A-768 ③, 23-12-2026) : le lanceur le lit avant la première tranche et y range les résultats.
# L'épreuve lui donne un dépôt LOCAL jetable, dont l'adresse ÉCRITE est celle-ci et dont le transport est un dossier
# (`url.<dossier>.insteadOf`) : la même vérification du « dépôt commun » que pour le vrai dépôt.
ADRESSE_DU_CARNET = "https://epreuve.invalid/carnet"


def poser_le_premier_commit(distant):
    """Crée la branche du carnet d'un dépôt nu, avec son index vide ; rend le commit. [rend: 1]

    ①–⑪ : ① le carnet « déjà installé » des épreuves · ② `depots`, `carnet_d_epreuve`, `reglages_du_carnet` · ③ `distant` :
    un dépôt nu · ④ — · ⑤ UNE valeur : 40 caractères, TOUJOURS les mêmes (auteur et date fixes) · ⑥ l'en-tête lu au
    contrat, commit-tree, update-ref · ⑦ — · ⑧ le lanceur exige que le carnet contienne le commit écrit aux réglages ·
    ⑨ — · ⑩ écrit dans `distant` · ⑪ rend la main, ou lève. [sort: non]"""
    env = dict(os.environ, **{"GIT_%s_%s" % (q, c): v for q in ("AUTHOR", "COMMITTER") for c, v in (
        ("NAME", "epreuve"), ("EMAIL", "epreuve@local"), ("DATE", "2026-12-23T12:00:00+0100"))})

    def g(entree, *args):
        """git dans `distant`, avec une entrée. [rend: 1] ①–⑪ : outil ; borné ; lève. [sort: non]"""
        return subprocess.run(["git", "-C", distant] + list(args), input=entree, capture_output=True, text=True,
                              timeout=120, check=True, env=env).stdout.strip()
    objet = g(",".join(_contrat_du_registre.CARNET_DES_RESULTATS) + "\n", "hash-object", "-w", "--stdin")
    arbre = g("100644 blob %s\t%s\n" % (objet, _contrat_du_registre.INDEX_DU_CARNET), "mktree")
    commit = g("", "commit-tree", arbre, "-m", "carnet de l'épreuve")
    g("", "update-ref", "refs/heads/" + _contrat_du_registre.BRANCHE_DU_CARNET, commit)
    return commit


def reglages_du_carnet(_garde=[]):
    """Rend le texte des réglages des épreuves, premier commit du carnet compris. [rend: 1] ①–⑪ : calculé une fois, sur un
    dépôt nu temporaire ; rend la main. [sort: non]"""
    if not _garde:
        with tempfile.TemporaryDirectory() as d:
            git_local(d, "init", "-q", "--bare")
            _garde.append("cle,valeur,statut,source\npoussees_des_regards,3,épreuve,épreuve\n"
                          "depot_des_regards,%s,épreuve,épreuve\n%s,%s,épreuve,épreuve\n" % (
                              ADRESSE_DU_CARNET, _contrat_du_registre.CLE_DU_PREMIER_COMMIT_DU_CARNET,
                              poser_le_premier_commit(d)))
    return _garde[0]


def brancher(clone, distant):
    """Donne au clone l'adresse ADRESSE_DU_CARNET, transportée par le dossier `distant`. [rend: rien]

    ①–⑪ : ① le dépôt commun des épreuves · ② `depots`, `carnet_d_epreuve` · ③ deux chemins · ④ `clone` a un dépôt
    distant « origin » · ⑤ — · ⑥ deux réglages git · ⑦ — · ⑧ `REGISTRE._depot_commun` compare l'adresse configurée ·
    ⑨ — · ⑩ écrit la configuration du clone · ⑪ rend la main, ou lève. [sort: non]"""
    git_local(clone, "remote", "set-url", "origin", ADRESSE_DU_CARNET)
    git_local(clone, "config", "url.%s.insteadOf" % distant, ADRESSE_DU_CARNET)


def carnet_d_epreuve(racine):
    """Rend le clone jetable qui porte le carnet de cette racine, fabriqué au premier appel. [rend: 1]

    ①–⑪ : ① un carnet par racine, pour qu'un cas ne voie pas les résultats d'un autre · ② `lancer` · ③ `racine` · ④ — ·
    ⑤ UNE valeur : le chemin · ⑥ dépôt nu, clone, réglages, `brancher` · ⑦ — · ⑧ A-768 ③ · ⑨ — · ⑩ écrit à côté de la
    racine · ⑪ rend la main, ou lève. [sort: non]"""
    base = racine.rstrip("/") + "_carnet"
    clone, distant = os.path.join(base, "clone"), os.path.join(base, "distant.git")
    if not os.path.isdir(clone):
        os.makedirs(os.path.join(clone, "donnees"))
        git_local(base, "init", "-q", "--bare", "-b", "main", distant)
        poser_le_premier_commit(distant)
        git_local(clone, "init", "-q", "-b", "main")
        git_local(clone, "remote", "add", "origin", distant)
        with open(os.path.join(clone, "donnees", "REGLAGES_DU_REGISTRE_DES_ESSAIS.csv"), "w", encoding="utf-8") as fh:
            fh.write(reglages_du_carnet())
        brancher(clone, distant)
    return clone


def lancer(prog, racine, *opts):
    """Lance le lanceur ; rend (code, sortie). Borné à 120 s. [rend: 2]

    ①–⑪ : ① lancer · ② chaque cas · ③ `prog` : chemin du lanceur, `racine`, options · ④ — · ⑤ DEUX valeurs ·
    ⑥ subprocess · ⑦ secondes · ⑧ — · ⑨ — · ⑩ le lanceur écrit sous la racine · ⑪ borné. [sort: non]
    """
    if os.path.isdir(racine) and not any(o.startswith("--carnet=") for o in opts):
        opts += ("--carnet=" + carnet_d_epreuve(racine),)
    p = subprocess.run([sys.executable, "-B", prog, racine, SID, ESSAI] + list(opts), capture_output=True, text=True,
                       timeout=120)
    return p.returncode, p.stdout + p.stderr


def ench(prog, racine, *args):
    """Lance l'enchaîneur À LA MAIN, sans le lanceur ; rend (code, sortie). Borné à 120 s. [rend: 2]

    ①–⑪ : ① l'enchaîneur voisin du lanceur `prog` · ② C11, C12 · ③ `racine`, l'étape et ses arguments · ④ — ·
    ⑤ DEUX valeurs · ⑥ subprocess · ⑦ secondes · ⑧ L-2, L-3 : un chemin vers ④ qui ne passe pas par le lanceur ·
    ⑨ — · ⑩ l'enchaîneur écrit sous la racine · ⑪ borné. [sort: non]
    """
    p = subprocess.run([sys.executable, "-B", os.path.join(os.path.dirname(prog), "ENCHAINER_LA_MOULINETTE.py"),
                        racine, SID, ESSAI] + list(args), capture_output=True, text=True, timeout=120, cwd=racine)
    return p.returncode, p.stdout + p.stderr


def motifs_de_la_porte(prog, racine, version, module=None):
    """Rend la sortie de `V.motifs` (chaîne complète, version visée), comme la porte du juge l'appelle. [rend: 1]

    ①–⑪ : ① C11b, C15, C15c · ② `les_cas` · ③ `prog` : le lanceur (la garde est sa voisine), `racine`, `version`,
    `module` : le module de la fiche jugée, comme la porte le passe (None : non passé) · ④ — ·
    ⑤ UNE valeur : le texte affiché · ⑥ un python neuf importe VERIFIER_LA_CHAINE voisin et affiche les motifs ·
    ⑦ — · ⑧ L-2 : la garde vit dans `motifs`, que la porte du juge appelle aussi · ⑨ — · ⑩ lit · ⑪ borné. [sort: non]
    """
    code = ("import sys; sys.path.insert(0, %r); import VERIFIER_LA_CHAINE as V; "
            "print(V.motifs(%r, %r, %r, len(V.ORDRE), %r, module=%r))" % (os.path.dirname(prog), racine, SID, ESSAI,
                                                                           version, module))
    p = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, timeout=120, cwd=racine)
    return p.stdout + p.stderr


def porte_du_juge_factice(prog, racine, version, module):
    """Rend la sortie de la VRAIE `V.porte_du_juge`, appelée avec un juge factice ; rend le texte affiché. [rend: 1]

    ① RÔLE — C19 : faire passer un cas par la ligne de `porte_du_juge` qui donne à la garde le module de la fiche jugée
      (Q4 du superviseur R-759 du 25-11-2026), que C15c ne traverse pas (N-1 du RELU Cowork du 25-11-2026, 14h58).
    ② CONTEXTE D'APPEL — `les_cas`, C19.
    ③ ENTRÉE — `prog` : le lanceur (la garde est sa voisine) ; `racine` : une copie fabriquée dont la chaîne est faite
      jusqu'à ③ ; `version` : l'identifiant de la fiche jugée, ABSENT du registre de la copie (la branche « version
      visée », L-6, ne voit donc rien : seul le module passé par la porte peut refuser) ; `module` : sa case
      module_signal. Exemple : version FAUX-LANCEUR-V1-E01-0007, module programmes/MODULE_FAUX_C5.py.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte affiché (la liste des motifs, ou la trace d'une exception).
    ⑥ TRAITEMENT — un python neuf importe la garde voisine, puis NEUTRALISE ce que la copie fabriquée ne porte pas :
      le juge est un espace de noms factice (lecture des modules : la VRAIE `lire_module_du_jour` ; empreinte des
      réglages et nom du barème : des constantes) ; `JOUER_LES_VERSIONS.empreinte_du_bareme` et
      `CONTRATS_DES_FICHIERS.manques_du_contrat` : des constantes ; `V.motifs` est enveloppée pour recevoir
      empreinte=None et bareme=None (la doublure de ② n'écrit pas ces colonnes) — TOUT LE RESTE, dont l'argument
      `module`, est passé tel que `porte_du_juge` l'a écrit. Puis `V.porte_du_juge(racine, fiche, J=…, mod_pos=…)`
      sur une fiche marquée « MOULINETTE (A-919) <SID> <ESSAI> ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731 : une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration ; le RELU de
      14h58 (mutation M2) a retiré l'argument `module` de la porte sans qu'aucun cas ne tombe.
    ⑨ CE QUI CLOCHE — ① le VRAI juge n'est pas joué : son empreinte des réglages, son barème et le contrat sont
      neutralisés ; ce cas ne prouve QUE le passage du module par la porte à la garde. ② Le texte des neutralisations
      suppose les noms `empreinte_des_reglages`, `lire_module_du_jour`, `bareme_des_verdicts`, `empreinte_du_bareme`,
      `manques_du_contrat` : un renommage fait tomber C19 en trace (rouge), pas en vert.
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — bornée à 120 s. [sort: non]
    """
    code = "\n".join([
        "import sys, types",
        "sys.path.insert(0, %r)" % os.path.dirname(prog),
        "import VERIFIER_LA_CHAINE as V, JOUER_LES_VERSIONS as JOUER, CONTRATS_DES_FICHIERS as C",
        "import JUGE_DES_STRATEGIES as VRAI",
        # la VRAIE lecture du signal : la porte passe par elle depuis le 28-12-2026 (R-708)
        "J = types.SimpleNamespace(lire_module_du_jour=VRAI.lire_module_du_jour,",
        "                          declaration_du_signal=VRAI.declaration_du_signal,",
        "                          empreinte_des_reglages=lambda f, l: ('neutralisee',),",
        "                          bareme_des_verdicts=lambda *a: 'bareme-factice')",
        "JOUER.empreinte_du_bareme = lambda *a: 'neutralisee'",
        "C.manques_du_contrat = lambda *a, **k: []",
        "vrai = V.motifs",
        "import inspect",
        "def enveloppe(*a, **k):",
        "    b = inspect.signature(vrai).bind(*a, **k)",
        "    b.arguments['empreinte'], b.arguments['bareme'] = None, None",
        "    return vrai(*b.args, **b.kwargs)",
        "V.motifs = enveloppe",
        "fiche = {'id': %r, C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: C.MARQUE_DE_MOULINETTE + ' %s %s', "
        "'module_signal': %r}" % (version, SID, ESSAI, module),
        "print(V.porte_du_juge(%r, fiche, J=J, mod_pos=object()))" % racine,
    ])
    p = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, timeout=120, cwd=racine)
    return p.stdout + p.stderr


def famille_directe(prog, racine, version, module=None):
    """Rend la sortie de `V.famille_deja_jouee(racine, SID, None, version, module)`. [rend: 1]

    ①–⑪ : ① C20 · ② `les_cas` · ③ `prog` : le lanceur (la garde est sa voisine), `racine`, `version`, `module` · ④ — ·
    ⑤ UNE valeur : le texte affiché · ⑥ un python neuf importe VERIFIER_LA_CHAINE voisin et affiche le résultat, ou la
      trace d'une exception · ⑦ — · ⑧ N-4 du RELU Cowork du 25-11-2026 : la branche « version visée = la fiche déjà vue
      elle-même » n'est atteinte par aucun cas passant par `motifs` (une version hors du tri ③ y est refusée avant) ·
      ⑨ — · ⑩ lit · ⑪ bornée à 120 s. [sort: non]
    """
    code = ("import sys; sys.path.insert(0, %r); import VERIFIER_LA_CHAINE as V; "
            "print(V.famille_deja_jouee(%r, %r, None, %r, %r))" % (os.path.dirname(prog), racine, SID, version, module))
    p = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, timeout=120, cwd=racine)
    return p.stdout + p.stderr


def etat(racine):
    """Rend l'état du lanceur, ou {} s'il est absent. [rend: 1] ①–⑪ : lecture seule, rend la main. [sort: non]"""
    p = os.path.join(racine, CH, "ETAT_DU_LANCEUR.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def journal(racine):
    """Rend l'ensemble des étapes témoignées. [rend: 1] ①–⑪ : lecture seule, rend la main. [sort: non]"""
    p = os.path.join(racine, CH, "JOURNAL_DE_LA_CHAINE.csv")
    return {l.split(",")[0] for l in open(p, encoding="utf-8").read().splitlines()[1:]} if os.path.exists(p) else set()


def sha(p):
    """Empreinte sha256 d'un fichier. [rend: 1] ①–⑪ : lecture seule, rend la main. [sort: non]"""
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def refuse_avant_zero(code, out, racine):
    """Vrai si le lanceur a refusé la famille AVANT ⓪ : code 1, la décision citée, aucun témoin. [rend: 1]
    ①–⑪ : lecture seule, rend la main. [sort: non]"""
    m = etat(racine).get("message", "")
    return code == 1 and "REFUS ④ avant ⓪" in out and "A-777" in m and "C12" in m and not journal(racine)


def les_cas(prog, travail):
    """Joue les cas ; rend la liste (nom, vrai/faux, détail). [rend: 1]

    ① RÔLE — Les cas. ② CONTEXTE D'APPEL — `main`, une fois pour les vrais programmes, une fois par sabotage.
    ③ ENTRÉE — `prog` : le lanceur (l'enchaîneur et la garde sont ses voisins) ; `travail` : un dossier vide.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE liste de triplets. ⑥ TRAITEMENT — voir chaque cas. ⑦ UNITÉ — —
    ⑧ POURQUOI — A-965 : enchaîner, reprendre, s'arrêter sur Jean-Luc, rougir sur une étape sautée ; L-1 à L-4.
    ⑨ CE QUI CLOCHE — voir ⑨ de l'en-tête. ⑩ EFFET — écrit sous `travail`. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    r = []
    # C1 — passage complet ⓪→④, deux versions jugées, registre augmenté, état complet, aucune déclaration (famille neuve).
    a = fabriquer(os.path.join(travail, "c1"))
    reg = sha(os.path.join(a, *REGISTRE_DES_STRATEGIES.split("/")))
    code, out = lancer(prog, a, "--tranches=%d" % N)
    e, j = etat(a), journal(a)
    # « 0-cours-de-la-chaine » : les cours fixés à ⓪ par l'enchaîneur (A-1076, lot L1 du 27-11-2026)
    attendu = {"0-variables-validees", "0-proposition", "0-cours-de-la-chaine", "1-decliner", "2-assembler",
               "3-trier"} | {"2-tranche-%d" % k for k in range(N)}
    juges = {"4-juger-%s-%s-%04d" % (SID, ESSAI, i) for i in (7, 6)}   # la doublure de TRIER garde les 2 meilleures
    ok = code == 0 and FIN in out and e.get("statut") == "TERMINÉ" and e.get("message", "").startswith(FIN) \
        and j == attendu | juges and sha(os.path.join(a, *REGISTRE_DES_STRATEGIES.split("/"))) != reg \
        and len(e.get("etapes", [])) == N + 6 \
        and e.get("ou_jouer", {}).get("ou") == "local" and "accord hors GitHub" in e.get("ou_jouer", {}).get("raison", "")
    r.append(("C1 passage complet ⓪→④, deux versions jugées", ok, "code %d, %d étapes, témoins %d" %
              (code, len(e.get("etapes", [])), len(j))))
    # C2 — reprise d'une chaîne finie : rien n'est relancé, même arrêt.
    code, out = lancer(prog, a, "--tranches=%d" % N)
    ok = code == 0 and FIN in out and len(etat(a).get("etapes", [])) == N + 6
    r.append(("C2 reprise : aucune étape relancée", ok, "code %d" % code))
    # C3 — réglages non validés : arrêt code 3 AVANT ⓪, rien de figé.
    b = fabriquer(os.path.join(travail, "c3"), valide=False)
    code, out = lancer(prog, b, "--tranches=%d" % N)
    ok = code == 3 and "validation des réglages" in out and not journal(b) and \
        not os.path.exists(os.path.join(b, CH, "e0")) and etat(b).get("statut") == "ATTEND JEAN-LUC"
    r.append(("C3 réglages non validés : arrêt avant ⓪", ok, "code %d" % code))
    # C4 — la tranche 1 échoue : ÉCHEC code 1, assembler non fait ; C4b : sabotage retiré, la reprise finit sans
    # rejouer la tranche 0.
    c = fabriquer(os.path.join(travail, "c4"))
    open(os.path.join(c, "SABOTAGE_JOUER_1"), "w").close()
    code, out = lancer(prog, c, "--tranches=%d" % N)
    e, j = etat(c), journal(c)
    ok = code == 1 and e.get("statut") == "ÉCHEC" and "a rendu le code 1" in e.get("message", "") and \
        "2-assembler" not in j and "2-tranche-0" in j and "2-tranche-1" not in j
    r.append(("C4 une tranche échoue : ÉCHEC, rien après", ok, "code %d" % code))
    # C4c — le motif d'une étape AUTRE que le juge va dans l'état (le séquenceur efface le dossier) ; rien ne renvoie à un fichier effacé
    r.append(("C4c le motif de la tranche tombée est dans le message", "il a dit : " in e.get("message", "") and "tranche 1 en échec demandé" in e.get("message", "")
              and "sortie : lanceur/" not in e.get("message", ""), e.get("message", "")[:300]))
    os.remove(os.path.join(c, "SABOTAGE_JOUER_1"))
    code, out = lancer(prog, c, "--tranches=%d" % N)
    jouees0 = [x for x in etat(c).get("etapes", []) if x["etape"] == "jouer" and x["arguments"][0] == "0"]
    ok = code == 0 and FIN in out and len(jouees0) == 1 and "3-trier" in journal(c)
    r.append(("C4b reprise après échec : tranche 0 non rejouée", ok, "code %d, tranche 0 jouée %d fois" %
              (code, len(jouees0))))
    # C5 — reprise d'une chaîne finie, avec un autre découpage, fichier d'état présent : refus code 1.
    code, out = lancer(prog, a, "--tranches=%d" % (N + 1))
    r.append(("C5 autre nombre de tranches : refus", code == 1 and "mêlerait" in out, "code %d" % code))
    # C6 — racine portant .git : code 2, rien écrit.
    d = fabriquer(os.path.join(travail, "c6"))
    os.makedirs(os.path.join(d, ".git"))
    code, out = lancer(prog, d, "--tranches=%d" % N)
    r.append(("C6 racine avec .git : code 2", code == 2 and not os.path.exists(os.path.join(d, CH)), "code %d" % code))
    # C7 — usage faux : code 2.
    code, out = lancer(prog, a, "--tranches=0")
    r.append(("C7 --tranches=0 : code 2", code == 2, "code %d" % code))
    # C8 — famille déjà jouée (même module que C5E10-QA-V1) : refus AVANT ⓪ (L-4), la décision citée, rien de calculé.
    f = fabriquer(os.path.join(travail, "c8"), module="programmes/MODULE_FAUX_C5.py")
    code, out = lancer(prog, f, "--tranches=%d" % N)
    r.append(("C8 famille déjà jouée sans déclaration : refus avant ⓪", refuse_avant_zero(code, out, f),
              "code %d, témoins %d" % (code, len(journal(f)))))
    # C8b — la même, reprise avec une déclaration explicite : écrite au journal par l'enchaîneur, ④ fait.
    code, out = lancer(prog, f, "--tranches=%d" % N, DECL)
    e, j = etat(f), journal(f)
    ok = code == 0 and FIN in out and "0-famille-declaree" in j and any(x.startswith("4-juger") for x in j) and \
        e.get("famille_deja_jouee_declaree", {}).get("declaration") == DECL.split("=", 1)[1]
    r.append(("C8b la même avec déclaration : au journal, ④ fait", ok, "code %d" % code))
    # C8c — L-1 : la même famille, chemin écrit « ./programmes/… » puis « programmes/./… » : refus avant ⓪.
    oks = []
    for i, graphie in enumerate(("./programmes/MODULE_FAUX_C5.py", "programmes/./MODULE_FAUX_C5.py")):
        g = fabriquer(os.path.join(travail, "c8c%d" % i), module=graphie)
        code, out = lancer(prog, g, "--tranches=%d" % N)
        oks.append(refuse_avant_zero(code, out, g))
    r.append(("C8c graphies du chemin (L-1) : refus avant ⓪", all(oks), "%s" % oks))
    # C8d — L-1 : une COPIE du code C5 sous un autre nom, texte explicatif et commentaire changés : refus avant ⓪.
    g = fabriquer(os.path.join(travail, "c8d"), module="programmes/MODULE_COPIE_DU_C5.py")
    code, out = lancer(prog, g, "--tranches=%d" % N)
    r.append(("C8d copie du code sous un autre nom (L-1) : refus avant ⓪", refuse_avant_zero(code, out, g),
              "code %d" % code))
    # C8e — famille neuve avec une déclaration inutile : rien n'est écrit au journal, ④ fait.
    g = fabriquer(os.path.join(travail, "c8e"))
    code, out = lancer(prog, g, "--tranches=%d" % N, DECL)
    ok = code == 0 and FIN in out and "0-famille-declaree" not in journal(g) and \
        "famille_deja_jouee_declaree" not in etat(g)
    r.append(("C8e famille neuve, déclaration inutile : non écrite", ok, "code %d" % code))
    # C9 — module de signal vide : la famille est inconnue, code 2, rien de lancé.
    g = fabriquer(os.path.join(travail, "c9"), module="")
    code, out = lancer(prog, g, "--tranches=%d" % N)
    ok = code == 2 and not journal(g)
    r.append(("C9 famille inconnue : code 2", ok, "code %d" % code))
    # C10 — le juge échoue : ÉCHEC code 1.
    h = fabriquer(os.path.join(travail, "c10"))
    open(os.path.join(h, "SABOTAGE_JUGE"), "w").close()
    code, out = lancer(prog, h, "--tranches=%d" % N)
    ok = code == 1 and etat(h).get("statut") == "ÉCHEC" and not any(x.startswith("4-juger") for x in journal(h))
    r.append(("C10 le juge échoue : ÉCHEC", ok, "code %d" % code))
    # C10b — A-1701 ① : la PREMIÈRE des deux versions retenues est refusée : l'autre est jugée quand même ; les motifs gardés ;
    # ÉCHEC et code 1, jamais d'examen, même avec un dépôt jugé. C10c : les deux refusées, deux motifs. Puis la reprise ne refait
    # que la refusée, et finit.
    une, deux = ["%s-%s-%04d" % (SID, ESSAI, i) for i in (7, 6)]
    for refusees in ([une], [une, deux]):
        h = fabriquer(os.path.join(travail, "c10bc%d" % len(refusees)))   # un dossier, donc un carnet, par cas
        for v in refusees:
            open(os.path.join(h, "SABOTAGE_JUGE_" + v), "w").close()
        faux_depot = os.path.join(travail, "depot_jamais_lu")
        code, out = lancer(prog, h, "--tranches=%d" % N, "--depot=" + faux_depot)
        e = etat(h)
        ok = code == 1 and e.get("statut") == "ÉCHEC" and "examen_final" not in e and not any(x["etape"] in ("j1prep", "verdict") for x in e.get("etapes", [])) \
            and sorted(e.get("versions_refusees", {})) == sorted(refusees) and all("sans stop » : motif de " + v in m and "FICHES EN ÉCHEC" in m
            and m in e.get("message", "") for v, m in e.get("versions_refusees", {}).items()) and "%d version(s) refusée(s) sur 2" % len(refusees) in out \
            and {x for x in journal(h) if x.startswith("4-juger")} == {"4-juger-" + v for v in (une, deux) if v not in refusees} \
            and ("les autres sont jugées" in e.get("message", "")) == (len(refusees) == 1)
        r.append(("C10%s %d version(s) refusée(s) sur 2 : l'autre est jugée, les motifs gardés, l'examen fermé" % ("bc"[len(refusees) - 1], len(refusees)),
                  ok, "code %d ; %s" % (code, e.get("message", "")[:200])))
    for v in (une, deux):
        os.remove(os.path.join(h, "SABOTAGE_JUGE_" + v))
    # C10p — superviseur R-759 du 01-01-2027, § 4 : le juge rend 2, est tué, ou plante, et l'enchaîneur rend 1 comme pour un refus. C'est une
    # PANNE : arrêt à la première version, rien n'est dit « refusé », alors que la même version vient d'être refusée pour de vrai (C10c)
    pire = "    TEST EN SUPPOSANT LE PIRE (A-1388) : "
    for quoi, dit in (("code 2", "cours illisibles"), ("tué", ""), ("plante", "plantage voulu"), ("    EN ÉCHEC (ce n'est pas un refus) : MemoryError : x", "MemoryError"),
                      (pire + "EN ÉCHEC — MemoryError : x", "MemoryError"), (pire + "NON FAIT — règle du pire illisible (OSError : x)", "OSError"),
                      ("    UNE PHRASE QUE PERSONNE NE CONNAÎT", "PERSONNE NE CONNAÎT")):
        with open(os.path.join(h, "PANNE_DU_JUGE"), "w") as fh:
            fh.write(quoi)
        jugees = len([x for x in etat(h).get("etapes", []) if x["etape"] == "juger"])
        code, out = lancer(prog, h, "--tranches=%d" % N)
        e = etat(h)
        r.append(("C10p le juge %s : une panne, pas un refus, arrêt aussitôt, le motif gardé" % quoi.strip(), code == 1 and dit in e.get("message", "") and e.get("versions_refusees") == {} and "refusée" not in e.get("message", "")
                  and "l'enchaîneur a rendu le code 1" in e.get("message", "") and len([x for x in e.get("etapes", []) if x["etape"] == "juger"]) == jugees + 1, e.get("message", "")[:160]))
        os.makedirs(os.path.join(h, CH, "e4"), exist_ok=True)
        with open(os.path.join(h, CH, "e4", "juge_%s.txt" % une), "w", encoding="utf-8") as fh:   # un vieux refus reste là
            fh.write(pire + "NON FAIT — fiche « sans stop » : vieux\nFICHES EN ÉCHEC (1) : %s — code de sortie 1 (R-734)\n" % une)
    # C10q — la machine tombe AVANT que le juge n'écrive : le vieux refus ne doit pas expliquer la panne
    os.rename(os.path.join(h, "programmes", "JUGE_DES_STRATEGIES.py"), os.path.join(h, "programmes", "JUGE_RANGE.py"))
    essai = ("import sys; sys.path.insert(0, %r)\nimport LANCER_UNE_STRATEGIE as L\nvrai = L.E.lancer\n"
             "L.E.lancer = lambda racine, ch, nom, *a, **k: 1 if 'juger' in a else vrai(racine, ch, nom, *a, **k)\n"
             "sys.exit(L.main(['x', %r, %r, %r, '--tranches=%d', '--carnet=' + %r]))" % (os.path.dirname(prog), h, SID, ESSAI, N, carnet_d_epreuve(h)))
    p = subprocess.run([sys.executable, "-B", "-c", essai], capture_output=True, text=True, timeout=600)
    r.append(("C10q un vieux refus sur le disque n'explique pas une panne neuve", p.returncode == 1 and etat(h).get("versions_refusees") == {}
              and "refusée" not in etat(h).get("message", "") and "il a dit" not in etat(h).get("message", ""), etat(h).get("message", "")[:200]))
    # C10r — l'enchaîneur refuse AVANT de lancer le juge : aucune sortie du juge, le motif vient de la sienne
    essai = essai.replace("1 if 'juger' in a", "(open(ch + '/' + nom + '.txt', 'w').write('REFUS ④ : séries introuvables'), 1)[1] if 'juger' in a")
    p = subprocess.run([sys.executable, "-B", "-c", essai], capture_output=True, text=True, timeout=600)
    r.append(("C10r refus de l'enchaîneur avant le juge : le motif gardé", p.returncode == 1 and "séries introuvables" in etat(h).get("message", "")
              and etat(h).get("versions_refusees") == {}, etat(h).get("message", "")[:200]))
    os.rename(os.path.join(h, "programmes", "JUGE_RANGE.py"), os.path.join(h, "programmes", "JUGE_DES_STRATEGIES.py"))
    os.remove(os.path.join(h, "PANNE_DU_JUGE"))
    code, out = lancer(prog, h, "--tranches=%d" % N)
    r.append(("C10d la reprise juge les refusées et finit", code == 0 and FIN in out and etat(h).get("versions_refusees") == {}, "code %d" % code))
    # C10e — un juge qui ne finit pas (code 2 de l'enchaîneur) arrête aussitôt : ce n'est pas un refus
    h = fabriquer(os.path.join(travail, "c10e"))
    essai = ("import sys; sys.path.insert(0, %r)\nimport LANCER_UNE_STRATEGIE as L\nvrai, vus = L.E.lancer, []\n"
             "def lancer(racine, ch, nom, *a, **k):\n    if 'juger' in a:\n        vus.append(nom)\n        return 2\n    return vrai(racine, ch, nom, *a, **k)\n"
             "L.E.lancer = lancer\ncode = L.main(['x', %r, %r, %r, '--tranches=%d', '--carnet=' + %r])\nprint('VUS', len(vus), code)" % (
                 os.path.dirname(prog), h, SID, ESSAI, N, carnet_d_epreuve(h)))
    p = subprocess.run([sys.executable, "-B", "-c", essai], capture_output=True, text=True, timeout=600)
    r.append(("C10e code 2 au jugement : arrêt à la première, ce n'est pas un refus", "VUS 1 1" in p.stdout and not etat(h).get("versions_refusees"),
              (p.stdout + p.stderr)[-200:]))
    # C3b — A-1703 ② : le tableau d'un autre essai, recopié sous ce nom : arrêt avant ⓪, rien de figé
    h = fabriquer(os.path.join(travail, "c3b"))
    f = os.path.join(h, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI))
    texte = open(f, encoding="utf-8").read().replace("%s,%s," % (SID, ESSAI), "%s,E09," % SID)
    open(f, "w", encoding="utf-8").write(texte)
    code, out = lancer(prog, h, "--tranches=%d" % N)
    r.append(("C3b tableau d'un autre essai : arrêt avant ⓪ (A-1703)", code == 3 and "E09 (A-1703)" in out and not journal(h), "code %d" % code))
    # C11 — L-2 : famille C5, chaîne faite À LA MAIN par l'enchaîneur, SANS le lanceur : juger refusé (code 1, la
    # décision citée) ; C11b : `V.motifs` avec une version visée — l'appel de la porte du juge — refuse aussi ;
    # C11c : après « declarer », juger passe.
    k = fabriquer(os.path.join(travail, "c11"), module="programmes/MODULE_FAUX_C5.py")
    codes = [ench(prog, k, *x)[0] for x in (["preparer"], ["decliner"], ["jouer", "0", "1"], ["assembler"], ["trier"])]
    version = "%s-%s-0007" % (SID, ESSAI)
    code, out = ench(prog, k, "juger", version)
    ok = codes == [0] * 5 and code == 1 and "REFUS ④" in out and "C12" in out and \
        not any(x.startswith("4-juger") for x in journal(k))
    r.append(("C11 enchaîneur à la main, famille C5 : juger refusé (L-2)", ok, "codes %s puis %d" % (codes, code)))
    porte = motifs_de_la_porte(prog, k, version)
    r.append(("C11b V.motifs, version visée (porte du juge) : refus", "REFUS ④" in porte and "A-777" in porte,
              porte.strip()[2:100]))
    c1, o1 = ench(prog, k, "declarer", "Jean-Luc, essai factice de l'épreuve C11")
    code, out = ench(prog, k, "juger", version)
    ok = c1 == 0 and code == 0 and "4-juger-%s" % version in journal(k) and "[]" in motifs_de_la_porte(prog, k, version)
    r.append(("C11c après declarer : juger passe", ok, "declarer %d, juger %d" % (c1, code)))
    # C12 — L-3 : chaîne commencée À LA MAIN en 3 tranches, sans fichier d'état ; le lanceur en 5 : refus, rien joué ;
    # C12b : l'enchaîneur « jouer 3 5 » à la main : refus ; C12c : le lanceur en 3 finit la même chaîne.
    m = fabriquer(os.path.join(travail, "c12"))
    codes = [ench(prog, m, *x)[0] for x in (["preparer"], ["decliner"], ["jouer", "0", "3"], ["jouer", "1", "3"],
                                            ["jouer", "2", "3"])]
    code, out = lancer(prog, m, "--tranches=5")
    j = journal(m)
    ok = codes == [0] * 5 and code == 1 and "mêlerait" in out and "2-tranche-3" not in j and "2-assembler" not in j
    r.append(("C12 trois tranches à la main, lanceur en 5 : refus (L-3)", ok, "codes %s puis %d" % (codes, code)))
    code, out = ench(prog, m, "jouer", "3", "5")
    r.append(("C12b enchaîneur « jouer 3 5 » après 3 tranches en 3 : refus", code == 1 and "découpage" in out and
              "2-tranche-3" not in journal(m), "code %d" % code))
    code, out = lancer(prog, m, "--tranches=3")
    r.append(("C12c le lanceur dans le même découpage finit", code == 0 and FIN in out, "code %d" % code))
    # C13 — L-11 et C13 du RELU Cowork du 25-11-2026, FERMÉS par la décision de Jean-Luc du 25-11-2026 à 15h09 : la
    # fiche déjà vue retirée du registre de la copie, la famille C5 est TOUJOURS vue (référence figée au contrat) :
    # refus avant ⓪. Sous l'ancien code (référence lue au registre), ce cas passait (code 0).
    q = fabriquer(os.path.join(travail, "c13"), module="programmes/MODULE_FAUX_C5.py")
    reg = os.path.join(q, *REGISTRE_DES_STRATEGIES.split("/"))
    lignes = open(reg, encoding="utf-8").read().splitlines()
    open(reg, "w", encoding="utf-8").write("\n".join(l for l in lignes if not l.startswith("C5E10-QA-V1,")) + "\n")
    code, out = lancer(prog, q, "--tranches=%d" % N)
    r.append(("C13 fiche déjà vue retirée du registre : C5 refusée avant ⓪ (L-11 fermé)", refuse_avant_zero(code, out, q),
              "code %d" % code))
    # C13b — le cas X3 du RELU Cowork de 15h03 : une ligne C5E10-QA-V1 AJOUTÉE sur le module neuf (la dernière ligne
    # faisait foi) ; refus avant ⓪ quand même.
    q = fabriquer(os.path.join(travail, "c13b"), module="programmes/MODULE_FAUX_C5.py")
    with open(os.path.join(q, *REGISTRE_DES_STRATEGIES.split("/")), "a", encoding="utf-8") as fh:
        fh.write("C5E10-QA-V1,4,2,10,CAC40,LABO,ligne ajoutée (X3),,programmes/MODULE_FAUX_NEUF.py\n")
    code, out = lancer(prog, q, "--tranches=%d" % N)
    r.append(("C13b ligne C5E10-QA-V1 ajoutée sur un autre module : C5 refusée avant ⓪ (L-11 fermé)",
              refuse_avant_zero(code, out, q), "code %d" % code))
    # C22 — AUTO-VÉRIFICATION (A-957) : le code du module de référence de C5 changé sous la racine (une instruction
    # ajoutée), empreinte absente de l'ensemble figé : contrôle impossible, code 2, rien de lancé — même pour une
    # famille neuve, pour forcer à refiger.
    q = fabriquer(os.path.join(travail, "c22"))
    ref = os.path.join(q, code_de_c5()[0])
    with open(ref, "a", encoding="utf-8") as fh:
        fh.write("\n_INSTRUCTION_AJOUTEE_PAR_L_EPREUVE = 1\n")
    code, out = lancer(prog, q, "--tranches=%d" % N)
    r.append(("C22 code de C5 changé sous la racine, hors de l'ensemble figé : code 2 (A-957)",
              code == 2 and "A-957" in out and not journal(q), "code %d" % code))
    # C15 — L-6 : stratégie sur un module NEUF, chaîne faite à la main jusqu'à ③ ; puis une ligne de VERSION ajoutée
    # sur le module C5 : la garde (`V.motifs`, version visée) refuse. C15c : sans ligne de version, le module C5 passé
    # comme la porte du juge passe celui de la fiche jugée : refus aussi (Q4 du superviseur R-759 du 25-11-2026).
    q = fabriquer(os.path.join(travail, "c15"))
    codes = [ench(prog, q, *x)[0] for x in (["preparer"], ["decliner"], ["jouer", "0", "1"], ["assembler"], ["trier"])]
    version = "%s-%s-0007" % (SID, ESSAI)
    sans = motifs_de_la_porte(prog, q, version, "programmes/MODULE_FAUX_C5.py")
    neuf = motifs_de_la_porte(prog, q, version, "programmes/MODULE_FAUX_NEUF.py")
    r.append(("C15c module de la fiche jugée sur C5 (Q4) : refus ; sur un module neuf : rien", codes == [0] * 5 and
              "REFUS ④" in sans and neuf.strip() == "[]", "codes %s, porte %s" % (codes, sans.strip()[:60])))
    with open(os.path.join(q, *REGISTRE_DES_STRATEGIES.split("/")), "a", encoding="utf-8") as fh:
        fh.write("%s,4,2,10,CAC40,LABO,version sur le module C5 (L-6),,programmes/MODULE_FAUX_C5.py\n" % version)
    porte = motifs_de_la_porte(prog, q, version)
    r.append(("C15 version visée sur le module C5 (L-6) : refus", "REFUS ④" in porte, porte.strip()[:80]))
    # C16 — L-12 : la doublure de JOUER refuse k >= N, comme le vrai (`lire_la_tranche`). Sans sabotage propre (⑨ ⑤).
    q = fabriquer(os.path.join(travail, "c16"))
    p = subprocess.run([sys.executable, "-B", os.path.join(q, "programmes", "JOUER_LES_VERSIONS.py"), ".", "x", "y",
                        "--tranche=5/3"], capture_output=True, text=True, timeout=120, cwd=q)
    r.append(("C16 doublure de JOUER, --tranche=5/3 : refus comme le vrai (L-12)", p.returncode == 2,
              "code %d" % p.returncode))
    # C17 — L-10, L-7 : « jouer 00 3 », « jouer 5 3 » et « jouer 3 3 » (la borne exacte k < N, N-2 du RELU Cowork de
    # 14h58) refusés par l'enchaîneur (usage, code 2), aucun témoin écrit.
    q = fabriquer(os.path.join(travail, "c17"))
    codes = [ench(prog, q, *x)[0] for x in (["preparer"], ["decliner"], ["jouer", "0", "3"], ["jouer", "00", "3"],
                                            ["jouer", "5", "3"], ["jouer", "3", "3"])]
    j = journal(q)
    r.append(("C17 « jouer 00 3 », « jouer 5 3 » et « jouer 3 3 » refusés (L-10, L-7)", codes == [0, 0, 0, 2, 2, 2] and
              "2-tranche-00" not in j and "2-tranche-5" not in j and "2-tranche-3" not in j, "codes %s" % codes))
    # C18 — L-8 : famille C5, chaîne faite à la main jusqu'à ③, le FICHIER de déclaration écrit à la main SANS témoin
    # au journal : juger refusé (la garde lit le journal, pas le fichier).
    q = fabriquer(os.path.join(travail, "c18"), module="programmes/MODULE_FAUX_C5.py")
    codes = [ench(prog, q, *x)[0] for x in (["preparer"], ["decliner"], ["jouer", "0", "1"], ["assembler"], ["trier"])]
    with open(os.path.join(q, CH, "famille_declaree.txt"), "w", encoding="utf-8") as fh:
        fh.write("écrite à la main, sans témoin au journal\n")
    code, out = ench(prog, q, "juger", "%s-%s-0007" % (SID, ESSAI))
    r.append(("C18 fichier de déclaration sans témoin au journal (L-8) : juger refusé", codes == [0] * 5 and
              code == 1 and "REFUS ④" in out, "codes %s puis %d" % (codes, code)))
    # C19 — N-1 du RELU Cowork du 25-11-2026 (14h58) : la VRAIE `porte_du_juge` (juge factice, ⑨ ① de
    # `porte_du_juge_factice`), stratégie sur un module NEUF, chaîne faite à la main jusqu'à ③, fiche jugée ABSENTE du
    # registre (la version visée ne voit rien) : sa case module_signal sur C5 → refus ; sur le module neuf → rien.
    # Seule la ligne Q4 de la porte peut faire ce refus.
    q = fabriquer(os.path.join(travail, "c19"))
    codes = [ench(prog, q, *x)[0] for x in (["preparer"], ["decliner"], ["jouer", "0", "1"], ["assembler"], ["trier"])]
    version = "%s-%s-0007" % (SID, ESSAI)
    c5 = porte_du_juge_factice(prog, q, version, "programmes/MODULE_FAUX_C5.py")
    neuf = porte_du_juge_factice(prog, q, version, "programmes/MODULE_FAUX_NEUF.py")
    r.append(("C19 porte_du_juge, fiche jugée sur C5 hors registre (Q4, N-1) : refus ; module neuf : rien",
              codes == [0] * 5 and "REFUS ④" in c5 and "A-777" in c5 and neuf.strip() == "[]",
              "codes %s, porte %s | %s" % (codes, c5.strip()[:60], neuf.strip()[:40])))
    # C21 — N-4 (M4) : module de la fiche jugée vide ou blanc → contrôle impossible, jamais accepté en silence.
    vides = [motifs_de_la_porte(prog, q, version, m) for m in ("", "   ")]
    r.append(("C21 module de la fiche jugée vide ou blanc (N-4) : contrôle impossible",
              all("Impossible" in v and "famille de la fiche jugée inconnue" in v for v in vides),
              "%d sur 2 : « famille de la fiche jugée inconnue »" % sum("famille de la fiche jugée inconnue" in v
                                                                        for v in vides)))
    # C20 — N-4 (M3) : la version visée EST la fiche déjà vue, absente du registre de la copie : « c'est la fiche
    # elle-même » — la seule branche qui la voit, puisque l'absente du registre n'est pas comparée (⑨ ④ de la garde).
    q = fabriquer(os.path.join(travail, "c20"))
    reg = os.path.join(q, *REGISTRE_DES_STRATEGIES.split("/"))
    lignes = open(reg, encoding="utf-8").read().splitlines()
    open(reg, "w", encoding="utf-8").write("\n".join(l for l in lignes if not l.startswith("C5E10-QA-V1,")) + "\n")
    out = famille_directe(prog, q, "C5E10-QA-V1")
    r.append(("C20 version visée = la fiche déjà vue, hors registre (N-4) : « c'est la fiche elle-même »",
              "C5E10-QA-V1 : c'est la fiche elle-même" in out, out.strip()[:80]))
    return r


# ② SUR GITHUB (A-1559, 19-12-2026) — G7, G8, G9. Les fonctions de TRANSPORTER (envoyer, attendre, recevoir), la famille
# de la table (T.famille) et le lecteur du fichier à jouer (D.lire_la_strategie_a_jouer, d'un autre lot) sont des
# BOUCHONS posés dans un python neuf (PILOTE) ; les dépôts « distant » et « clone » sont LOCAUX ; la poussée, la
# comparaison des octets, ⓪ ① et ③ ④ sont les vrais (la moulinette, des doublures, comme C1).
PILOTE = r'''
import json, os, subprocess, sys
prog_dir, mode, a = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
sys.path.insert(0, prog_dir)
if a.get("sans_exception"):
    import ENCHAINER_LA_MOULINETTE as E0
    os.environ.pop(E0.VARIABLE_D_EXCEPTION, None)
import LANCER_UNE_STRATEGIE as L
journal = {"envois": [], "attentes": [], "receptions": [], "ordre": []}
FICHIER = os.path.join("donnees", "combinatoires", "STRATEGIE_A_JOUER.json")
def lire_la_strategie_a_jouer(racine):
    return json.load(open(os.path.join(racine, FICHIER), encoding="utf-8"))
L.D.lire_la_strategie_a_jouer = lire_la_strategie_a_jouer
n_table = a.get("n_table", 64)
def famille(racine, nom):
    if a.get("sans_famille") or nom != "MoulGen":
        raise ValueError("famille de tranches inconnue de la table de %s : %r" % (racine, nom))
    commande = "tranche" if a.get("autre_commande") else "tranche-generique"
    return n_table, [commande, "{copie}", "0", str(n_table)], ["MoulGenT%d" % k for k in range(n_table)]
L.T.famille = famille
def arrivee(clone, commit, sid, essai):
    # la vraie : épreuves du séquenceur, C24 ; ici, QUEL commit le lanceur lui donne : celui que GitHub joue, jamais main
    vu = subprocess.run(["git", "-C", clone, "for-each-ref", "--points-at", commit, "refs/remotes/origin/travail-jouer-*"], capture_output=True, text=True).stdout
    return a.get("sans_preuve", "") or ("" if vu else "contrôle fait sur %r, pas sur la branche de jeu" % commit)
L.arrivee_non_prouvee = arrivee
def envoyer(racine, branche, nom, texte):
    # A-1584 : le lanceur passe la LISTE des branches de jeu (une par paquet, au même commit) ; chacune doit exister
    branches = [branche] if isinstance(branche, str) else list(branche)
    pointes = [subprocess.run(["git", "-C", racine, "ls-remote", "origin", "refs/heads/" + b], capture_output=True,
                              text=True).stdout.split()[:1] for b in branches]
    journal["envois"].append([branches, texte, all(pointes), [p[0] if p else "" for p in pointes]])
    if a.get("envoi_plante"):
        raise RuntimeError("envoi planté (épreuve G9x)")
    return a.get("envoi_code", 0)
L.T.envoyer = envoyer
crees = []
def attendre(clone, famille_, codes, pointe, delai_s, pas_s, horloge=None, deja=None):
    horloge.sleep(0)
    journal["attentes"].append([famille_, codes, pointe, delai_s > 0, deja])
    i = len(journal["attentes"])
    crees.append("%d" % ((9100 - i) if a.get("decroissants") else (9000 + i)))
    return [crees[-1]]
L.T.attendre = attendre
def passages_de_la_pointe(clone, famille_, codes, pointe, deja=None):
    return [(p, c) for p in list(a.get("presents", [])) + crees for c in codes if not deja or p not in deja]
L.T.passages_de_la_pointe = passages_de_la_pointe
# A-1583 (G10) : les résultats DÉJÀ présents sur la pointe, avec leur code de sortie — « presents » : tombés (1) pour
# chaque code ; « verts » : {passage : [k…]} rendus avec 0 ; et les passages vivants sur la branche de jeu.
def resultats_de_la_pointe(clone, famille_, codes, pointe, deja=None):
    journal["ordre"].append("resultats")
    if a.get("resultats_impossibles"):
        raise L.T.ReleveImpossible("relevé des résultats impossible (épreuve G10r)")
    r = [(p, c, 1) for p in a.get("presents", []) for c in codes]
    r += [(p, "MoulGenT%d" % k, 0) for p, ks in a.get("verts", {}).items() for k in ks if "MoulGenT%d" % k in codes]
    if a.get("dernier_apres") and "vivants" not in journal["ordre"]:   # la dernière tranche finit pendant l'attente
        r = [x for x in r if x[1] != codes[-1]]
    return [x for x in r if not deja or x[0] not in deja]
L.T.resultats_de_la_pointe = resultats_de_la_pointe
def attendre_les_vivants(racine, branches, delai_s, pas_s, horloge=None):
    journal["ordre"].append("vivants")
    journal.setdefault("vivants", []).append([list(branches), delai_s > 0])
    horloge.sleep(0)
    if a.get("vivants_impossibles"):
        raise L.T.ReleveImpossible("gh run list en échec (épreuve G10i)")
    if a.get("vivants_sans_fin"):
        raise L.T.AttenteDepassee("ÉCHEC — attente dépassée : passages encore vivants (épreuve G10d)", [], ["7001"])
L.T.attendre_les_vivants = attendre_les_vivants
if a.get("places"):   # A-1584 (G11) : un réservoir étroit, pour que 7 tranches fassent plusieurs paquets
    L.T.PLACES_DE_LA_MOULINETTE = L.T.CODES_D_UN_PAQUET = a["places"]
if a.get("cout"):
    L.E.COUT_DE_REFERENCE_D_UNE_VERSION = a["cout"]
if a.get("elargir"):
    vrai_f = L.fichiers_de_ce_lancement
    L.fichiers_de_ce_lancement = lambda sid, essai: vrai_f(sid, essai) | set(a["elargir"])
def recevoir(racine, copie, nom, passages, branche=None, depuis="origin"):
    n = lire_la_strategie_a_jouer(copie)["tranches"]
    journal["ordre"].append("recevoir")
    verts = a.get("verts", {})
    if passages and all(p in verts for p in passages):   # A-1583 : les passages déjà joués, reçus avant tout envoi
        ks = sorted({k for p in passages for k in verts[p]})
    else:
        ks = [int(k) for k in journal["envois"][-1][1].split(",")]
    tour = len(journal["receptions"]) + 1
    manque = (n - 1) if a.get("manque") == "dernier" else a.get("manque")
    joues = ks if manque is None or (a.get("manque_une_fois") and tour > 1) else [k for k in ks if k != manque]
    for k in joues:   # la machine k et le rassemblement, remplacés par l'enchaîneur sur la copie (exception dite)
        subprocess.run([sys.executable, "-B", os.path.join(prog_dir, "ENCHAINER_LA_MOULINETTE.py"), copie,
                        a["sid"], a["essai"], "jouer", str(k), str(n)], capture_output=True, cwd=copie, timeout=120)
    journal["receptions"].append(list(passages))
    return 0 if set(joues) == set(ks) else 3
L.T.recevoir = recevoir
r = {}
if mode == "poser":
    if a.get("octet_change"):
        vrai = L.ecrire_un_blob
        def faux(clone, octets):
            return vrai(clone, octets[:-1] + bytes([octets[-1] ^ 1]) if octets else b"x")
        L.ecrire_un_blob = faux
    if a.get("copie_change"):
        vrai2 = L.ecrire_un_blob
        def change(clone, octets):
            sha = vrai2(clone, octets)
            for c in a["copie_change"]:
                with open(os.path.join(a["copie"], c), "ab") as fh:
                    fh.write(b"#")
            return sha
        L.ecrire_un_blob = change
    # L'ÉTAT, COMME À UNE RELANCE (B1 du superviseur R-759 du 20-12-2026) : relu du fichier de la chaîne s'il existe,
    # réécrit par ecrire_l_etat après un rendu si la chaîne a un journal (sinon le dossier voyagerait sur la branche),
    # comme jouer_sur_github l'écrit avant le premier envoi.
    ch = L.V.dossier(a["copie"], a["sid"], a["essai"])
    f_etat = os.path.join(ch, L.ETAT)
    etat = json.load(open(f_etat, encoding="utf-8")) if os.path.isfile(f_etat) else {}
    try:
        r["rendu"] = list(L.poser_la_branche_de_jeu(a["clone"], a["copie"], a["sid"], a["essai"], etat))
        if os.path.isfile(os.path.join(ch, L.V.JOURNAL)):
            L.ecrire_l_etat(ch, etat, "EN COURS", "pilote : branche de jeu posée")
    except L.Refus as e:
        r["refus"] = str(e)
    r["base_inscrite"] = etat.get(L.BASE_DES_TRANCHES)
elif mode == "n":
    rendus = []
    for v, nt in a["cas_n"]:
        L.compter_les_versions = lambda ch, v=v: v
        try:
            n, plan = L.nombre_de_tranches(None, nt)
            rendus.append([v, nt, n, plan["versions_par_tranche"]])
        except L.TropDeVersions as e:
            rendus.append([v, nt, "trop", str(e)[:120]])
    r["rendu"] = rendus
elif mode == "ou":
    # L'ENVIRONNEMENT DE CHAQUE CAS EST POSÉ ICI, jamais hérité (Lanceur, passage 50563024162 : sur une machine de
    # GitHub, GITHUB_ACTIONS=true faisait rendre « local » au cas « sans clone ni exception »). Nom et valeur lus dans
    # l'enchaîneur (R-708).
    if a.get("sur_github"):
        os.environ[L.E.VARIABLE_DE_GITHUB] = L.E.VALEUR_SUR_GITHUB
    else:
        os.environ.pop(L.E.VARIABLE_DE_GITHUB, None)
    r["rendu"] = list(L.ou_jouer(a["copie"], a.get("clone"), "FAUX-LANCEUR-V1", "E01"))
else:
    try:
        r["code"] = L.main(["lanceur", a["copie"], a["sid"], a["essai"]] + a.get("options", []))
    except Exception as e:
        r["exception"] = "%s: %s" % (type(e).__name__, e)
r.update(journal)
print("RESULTAT " + json.dumps(r, ensure_ascii=False))
'''


def piloter(prog, travail, mode, **a):
    """Lance PILOTE dans un python neuf ; rend son dictionnaire RESULTAT ({} s'il manque). [rend: 1]

    ①–⑪ : ① les cas G · ② `les_cas_github` · ③ `prog` : le lanceur (ses voisins importés), `travail`, `mode`
    (poser, ou, main), `a` : les arguments du pilote · ④ — · ⑤ UNE valeur · ⑥ PILOTE écrit sous `travail`, lancé, la
    ligne RESULTAT relue, la sortie affichée (2 000 derniers caractères) ajoutée sous « sortie » · ⑦ secondes · ⑧ un python neuf par cas : chaque sabotage importe SON lanceur · ⑨ — ·
    ⑩ celui du pilote · ⑪ borné à 600 s. [sort: non]
    """
    pilote = os.path.join(travail, "pilote.py")
    with open(pilote, "w", encoding="utf-8") as fh:
        fh.write(PILOTE)
    a.setdefault("sid", SID)
    a.setdefault("essai", ESSAI)
    p = subprocess.run([sys.executable, "-B", pilote, os.path.dirname(prog), mode, json.dumps(a)], capture_output=True,
                       text=True, timeout=600)
    for ligne in p.stdout.splitlines():
        if ligne.startswith("RESULTAT "):
            rendu = json.loads(ligne[len("RESULTAT "):])
            rendu.setdefault("sortie", "\n".join(x for x in p.stdout.splitlines() if not x.startswith("RESULTAT "))
                             [-2000:])
            return rendu
    return {"plantage": (p.stdout + p.stderr)[-600:]}


def git_local(dossier, *args):
    """git dans `dossier` ; rend la sortie texte, lève si le code n'est pas 0. [rend: 1] ①–⑪ : outil des cas G, borné
    à 120 s. [sort: non]"""
    return subprocess.run(["git", "-C", dossier] + list(args), capture_output=True, text=True, timeout=120,
                          check=True).stdout


def depots(dossier, copie, avant_main=None):
    """Fabrique un dépôt distant nu et un clone dont main porte la copie ; rend le chemin du clone. [rend: 1]

    ①–⑪ : ① le « dépôt privé » des cas G · ② `les_cas_github` · ③ `dossier` (absent), `copie`, `avant_main` :
    {chemin relatif : texte} posé sur main à la place du fichier de la copie (la copie en différera) · ④ — ·
    ⑤ UNE valeur · ⑥ git init --bare, clone, copie recopiée, commit, poussée · ⑦ — · ⑧ G7, G8, G9 sans réseau ·
    ⑨ — · ⑩ écrit sous `dossier` · ⑪ rend la main. [sort: non]
    """
    os.makedirs(dossier)
    distant, clone = os.path.join(dossier, "distant.git"), os.path.join(dossier, "clone")
    git_local(dossier, "init", "-q", "--bare", "-b", "main", distant)
    poser_le_premier_commit(distant)
    git_local(dossier, "clone", "-q", distant, clone)
    for c in ("user.name", "user.email"):
        git_local(clone, "config", c, "epreuve@local")
    shutil.copytree(copie, clone, dirs_exist_ok=True)
    for rel, texte in (avant_main or {}).items():
        with open(os.path.join(clone, rel), "w", encoding="utf-8") as fh:
            fh.write(texte)
    git_local(clone, "checkout", "-q", "-b", "main")
    git_local(clone, "add", "-A")
    git_local(clone, "commit", "-q", "-m", "main de l'épreuve")
    git_local(clone, "push", "-q", "origin", "main")
    git_local(clone, "fetch", "-q", "origin")
    brancher(clone, distant)
    return clone


def a_jouer(racine, n):
    """Écrit le fichier de la stratégie à jouer de la copie (n tranches, 20 ans). [rend: rien] ①–⑪ : outil des cas
    G8 ; écrit ; rend la main. [sort: non]"""
    with open(os.path.join(racine, "donnees", "combinatoires", "STRATEGIE_A_JOUER.json"), "w", encoding="utf-8") as fh:
        json.dump({"strategie": SID, "essai": ESSAI, "tranches": n, "cours_du_maitre": False}, fh, indent=1)
        fh.write("\n")


def les_cas_github(prog, travail):
    """Les cas G7, G8, G9 et ceux de `ou_jouer` ; rend la liste (nom, vrai/faux, détail). [rend: 1]

    ① RÔLE — Éprouver ② sur GitHub (A-1559) sans GitHub. ② CONTEXTE D'APPEL — `main` (vrais programmes, puis les
    sabotages SG). ③ ENTRÉE — `prog`, `travail`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE liste. ⑥ TRAITEMENT — voir
    chaque cas. ⑦ UNITÉ — — ⑧ POURQUOI — R-731 ; conception du 19-12-2026 §4.3. ⑨ CE QUI CLOCHE — ⑨ ⑧ de l'en-tête.
    ⑩ EFFET — écrit sous `travail`. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    r = []
    os.makedirs(travail, exist_ok=True)
    variables = "donnees/combinatoires/VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI)
    a_valider = open(os.path.join(fabriquer(os.path.join(travail, "modele"), valide=False), variables),
                     encoding="utf-8").read()
    branche = "travail-jouer-%s-%s-tranches" % (SID, ESSAI)
    # OU — où jouer : les quatre réponses.
    c = fabriquer(os.path.join(travail, "ou"))
    sans = piloter(prog, travail, "ou", copie=c, sans_exception=True).get("rendu", [None, ""])
    local = piloter(prog, travail, "ou", copie=c).get("rendu", [None, ""])
    gh = piloter(prog, travail, "ou", copie=c, clone="/x").get("rendu", [None, ""])
    sans_fam = piloter(prog, travail, "ou", copie=c, clone="/x", sans_famille=True).get("rendu", [None, ""])
    autre = piloter(prog, travail, "ou", copie=c, clone="/x", autre_commande=True).get("rendu", [None, ""])
    machine_gh = piloter(prog, travail, "ou", copie=c, sans_exception=True, sur_github=True).get("rendu", [None, ""])
    r.append(("G0c clone + MoulGen qui joue une autre commande que la générique → manque (N3)",
              autre[0] == "manque" and "tranche-generique" in autre[1], "%s %s" % (autre[0], autre[1][:120])))
    r.append(("G0 ou_jouer : sans clone ni exception → manque ; exception dite → local ; clone + MoulGen → github ; "
              "clone sans MoulGen → manque",
              sans[0] == "manque" and "--sur-github=" in sans[1] and local[0] == "local" and gh[0] == "github"
              and sans_fam[0] == "manque" and "MoulGen" in sans_fam[1] and "à créer" not in " ".join(
                  [sans[1], local[1], gh[1], sans_fam[1]]), "%s %s %s %s" % (sans[0], local[0], gh[0], sans_fam[0])))
    r.append(("G0g sur une machine de GitHub (GITHUB_ACTIONS=true posé par le cas), sans clone ni exception → local",
              machine_gh[0] == "local" and "EN LOCAL" in machine_gh[1], "%s %s" % (machine_gh[0], machine_gh[1][:120])))
    # G7 — la branche de jeu porte EXACTEMENT les octets de la copie pour les fichiers qui diffèrent de main ; la chaîne
    # (dossier à journal) ne voyage pas ; parent = origin/main ; pointe relue = pointe poussée.
    c = fabriquer(os.path.join(travail, "g7"))
    clone = depots(os.path.join(travail, "g7d"), c, {variables: a_valider})
    a_jouer(c, 3)
    os.makedirs(os.path.join(c, CH, "e0"))
    for f in ("JOURNAL_DE_LA_CHAINE.csv", "e0/x.csv"):
        with open(os.path.join(c, CH, f), "w") as fh:
            fh.write("etape,fichier,sha256,ecrit_le\n")
    res = piloter(prog, travail, "poser", copie=c, clone=clone)
    attendus = sorted([variables, "donnees/combinatoires/STRATEGIE_A_JOUER.json"])
    ok = False
    if res.get("rendu"):
        b, pointe, poses, reprise = res["rendu"]
        distant = git_local(clone, "ls-remote", "origin", "refs/heads/" + b).split()
        memes = all(subprocess.run(["git", "-C", clone, "show", "%s:%s" % (pointe, p)], capture_output=True).stdout ==
                    open(os.path.join(c, p), "rb").read() for p in attendus)
        arbre = git_local(clone, "ls-tree", "-r", "--name-only", pointe)
        ok = b == branche and poses == attendus and not reprise and distant[:1] == [pointe] and memes and \
            CH not in arbre and git_local(clone, "rev-parse", pointe + "^").strip() == \
            git_local(clone, "rev-parse", "origin/main").strip()
    r.append(("G7 branche de jeu : octets de la copie, chaîne exclue, parent main, pointe relue", ok, str(res)[:200]))
    # G7r — reprise : la même copie → la branche existante est reprise, rien n'est poussé.
    res2 = piloter(prog, travail, "poser", copie=c, clone=clone)
    ok = bool(res2.get("rendu")) and res.get("rendu") and res2["rendu"][1] == res["rendu"][1] and res2["rendu"][3]
    r.append(("G7r branche de jeu déjà poussée, copie identique → reprise, même pointe", bool(ok), str(res2)[:160]))
    # G7d — la copie a changé depuis : la branche existante diffère → refus, pointe inchangée.
    with open(os.path.join(c, variables), "a", encoding="utf-8") as fh:
        fh.write("\n")
    res3 = piloter(prog, travail, "poser", copie=c, clone=clone)
    distant = git_local(clone, "ls-remote", "origin", "refs/heads/" + branche).split()
    r.append(("G7d branche de jeu existante qui diffère de la copie → refus, rien de poussé",
              "existe déjà et ses fichiers de ce lancement diffèrent" in res3.get("refus", "") and variables in
              res3.get("refus", "") and res.get("rendu") and distant[:1] == [res["rendu"][1]], str(res3)[:160]))
    # G7m — RJ-3 du RELU Cowork du 20-12-2026 : main a AVANCÉ depuis la branche de jeu (un programme ajouté sur main,
    # la copie refaite depuis le nouveau main) → la branche ancienne reste telle quelle, une branche NEUVE nommée par
    # le main courant est posée sur lui ; G7m2 : relancée encore, c'est elle qui est reprise.
    c = fabriquer(os.path.join(travail, "g7m"))
    clone = depots(os.path.join(travail, "g7md"), c, {variables: a_valider})
    a_jouer(c, 3)
    res = piloter(prog, travail, "poser", copie=c, clone=clone)
    for d in (clone, c):
        with open(os.path.join(d, "programmes", "AVANCE_DE_MAIN.py"), "w", encoding="utf-8") as fh:
            fh.write("print('main a avancé')\n")
    git_local(clone, "add", "-A")
    git_local(clone, "commit", "-q", "-m", "main avance")
    git_local(clone, "push", "-q", "origin", "main")
    neuf = git_local(clone, "rev-parse", "HEAD").strip()
    res4 = piloter(prog, travail, "poser", copie=c, clone=clone)
    ancienne = git_local(clone, "ls-remote", "origin", "refs/heads/" + branche).split()
    nouvelle = "travail-jouer-%s-%s-%s-tranches" % (SID, ESSAI, neuf[:9])
    ok = bool(res.get("rendu")) and bool(res4.get("rendu")) and res4["rendu"][0] == nouvelle and \
        not res4["rendu"][3] and ancienne[:1] == [res["rendu"][1]] and \
        git_local(clone, "rev-parse", res4["rendu"][1] + "^").strip() == neuf and "MAIN A AVANCÉ" in \
        res4.get("sortie", "")
    r.append(("G7m main avancé depuis la branche de jeu → branche neuve sur le main courant, l'ancienne intacte (RJ-3)",
              ok, str(res4)[:200]))
    res5 = piloter(prog, travail, "poser", copie=c, clone=clone)
    r.append(("G7m2 relancée sur le même main → la branche neuve est reprise, même pointe (RJ-3)",
              bool(res5.get("rendu")) and bool(res4.get("rendu")) and res5["rendu"][0] == nouvelle and
              res5["rendu"][3] and res5["rendu"][1] == res4["rendu"][1], str(res5)[:200]))
    # G7s — RJ-3 : même main, la copie diffère d'origin/main HORS de ce lancement (un programme changé) → refus qui le
    # nomme et dit « refaire la copie depuis origin/main », rien n'est envoyé, pointe inchangée.
    with open(os.path.join(c, "programmes", "AVANCE_DE_MAIN.py"), "a", encoding="utf-8") as fh:
        fh.write("# copie salie\n")
    res6 = piloter(prog, travail, "poser", copie=c, clone=clone)
    distant = git_local(clone, "ls-remote", "origin", "refs/heads/" + nouvelle).split()
    r.append(("G7s reprise, copie salie hors de ce lancement → refus « refaire la copie », pointe inchangée (RJ-3)",
              "refaire la copie depuis origin/main" in res6.get("refus", "") and "programmes/AVANCE_DE_MAIN.py" in
              res6.get("refus", "") and bool(res4.get("rendu")) and distant[:1] == [res4["rendu"][1]],
              str(res6)[:200]))
    # G7j — B1 du superviseur R-759 du 20-12-2026 : main a AVANCÉ depuis la branche de jeu ET la chaîne de la copie
    # porte déjà un témoin de tranche (« 2-tranche-0 », joué par l'ancien code) → refus qui dit de repartir d'une chaîne
    # neuve ; aucune branche neuve au distant, l'ancienne intacte, le journal intact (rien n'est effacé).
    c = fabriquer(os.path.join(travail, "g7j"))
    clone = depots(os.path.join(travail, "g7jd"), c, {variables: a_valider})
    a_jouer(c, 3)
    os.makedirs(os.path.join(c, CH, "e2"))
    with open(os.path.join(c, CH, "e2", "t0.csv"), "w", encoding="utf-8") as fh:
        fh.write("x\n")
    journal_t = os.path.join(c, CH, "JOURNAL_DE_LA_CHAINE.csv")
    with open(journal_t, "w", encoding="utf-8") as fh:
        fh.write("etape,fichier,sha256,ecrit_le\n")
    # la base est inscrite au premier passage (chaîne encore sans tranche), puis la tranche 0 est reçue
    res7 = piloter(prog, travail, "poser", copie=c, clone=clone)
    with open(journal_t, "a", encoding="utf-8") as fh:
        fh.write("2-tranche-0,e2/t0.csv,%s,2026-12-20T10:00:00\n" % hashlib.sha256(b"x\n").hexdigest())
    avant_t = open(journal_t, "rb").read()
    for d in (clone, c):
        with open(os.path.join(d, "programmes", "AVANCE_DE_MAIN.py"), "w", encoding="utf-8") as fh:
            fh.write("print('main a avancé')\n")
    git_local(clone, "add", "-A")
    git_local(clone, "commit", "-q", "-m", "main avance")
    git_local(clone, "push", "-q", "origin", "main")
    neuf_t = git_local(clone, "rev-parse", "HEAD").strip()
    res8 = piloter(prog, travail, "poser", copie=c, clone=clone)
    ancienne = git_local(clone, "ls-remote", "origin", "refs/heads/" + branche).split()
    nouvelle_t = git_local(clone, "ls-remote", "origin",
                           "refs/heads/travail-jouer-%s-%s-%s-tranches" % (SID, ESSAI, neuf_t[:9])).strip()
    r.append(("G7j main avancé ET témoin de tranche déjà au journal → refus « chaîne neuve », aucune branche neuve, "
              "rien d'effacé (B1)", bool(res7.get("rendu")) and "mêlerait deux codes" in res8.get("refus", "") and
              "repartir d'une chaîne neuve" in res8.get("refus", "") and "2-tranche-0" in res8.get("refus", "") and
              not nouvelle_t and ancienne[:1] == [res7["rendu"][1]] and open(journal_t, "rb").read() == avant_t,
              str(res8)[:220]))
    # G7k — B1, réparé par la propriété (superviseur R-759 du 20-12-2026, cas A de sa sonde) : la même chaîne, base
    # inscrite au premier passage, main avancé, et l'ANCIENNE BRANCHE DE JEU SUPPRIMÉE au distant → refus quand même ;
    # aucune branche reposée au distant, sous aucun nom ; journal intact.
    def chaine_avec_temoin(nom):
        c = fabriquer(os.path.join(travail, nom))
        clone = depots(os.path.join(travail, nom + "d"), c, {variables: a_valider})
        a_jouer(c, 3)
        os.makedirs(os.path.join(c, CH, "e2"))
        with open(os.path.join(c, CH, "e2", "t0.csv"), "w", encoding="utf-8") as fh:
            fh.write("x\n")
        journal = os.path.join(c, CH, "JOURNAL_DE_LA_CHAINE.csv")
        with open(journal, "w", encoding="utf-8") as fh:
            fh.write("etape,fichier,sha256,ecrit_le\n")
        return c, clone, journal

    def temoigner_tranche_0(journal):
        with open(journal, "a", encoding="utf-8") as fh:
            fh.write("2-tranche-0,e2/t0.csv,%s,2026-12-20T10:00:00\n" % hashlib.sha256(b"x\n").hexdigest())

    def avancer_main(c, clone, texte):
        for d in (clone, c):
            with open(os.path.join(d, "programmes", "AVANCE_DE_MAIN.py"), "w", encoding="utf-8") as fh:
                fh.write(texte)
        git_local(clone, "add", "-A")
        git_local(clone, "commit", "-q", "-m", "main avance")
        git_local(clone, "push", "-q", "origin", "main")
        return git_local(clone, "rev-parse", "HEAD").strip()

    c, clone, journal_k = chaine_avec_temoin("g7k")
    res_k1 = piloter(prog, travail, "poser", copie=c, clone=clone)
    base_k1 = git_local(clone, "rev-parse", "origin/main").strip()
    temoigner_tranche_0(journal_k)
    avancer_main(c, clone, "print('main a avancé')\n")
    # la suppression peut échouer si le premier passage n'a pas posé la branche (sous un sabotage, SG7c : passage
    # 50582726113 du 20-12-2026, l'épreuve PLANTAIT au lieu de faire tomber le cas) : le cas tombe, l'épreuve continue
    supprimee = subprocess.run(["git", "-C", clone, "push", "-q", "origin", "--delete", branche], capture_output=True,
                               text=True, timeout=120).returncode == 0
    avant_k = open(journal_k, "rb").read()
    res_k2 = piloter(prog, travail, "poser", copie=c, clone=clone)
    restantes = git_local(clone, "ls-remote", "origin", "refs/heads/travail-jouer-*").strip()
    r.append(("G7k ancienne branche de jeu SUPPRIMÉE, base inscrite, témoin de tranche, main avancé → refus « deux "
              "codes », aucune branche au distant (B1, propriété)",
              supprimee and bool(res_k1.get("rendu")) and res_k1.get("base_inscrite") == base_k1 and len(base_k1) == 40 and
              "mêlerait deux codes" in res_k2.get("refus", "") and "2-tranche-0" in res_k2.get("refus", "") and
              base_k1[:9] in res_k2.get("refus", "") and not restantes and open(journal_k, "rb").read() == avant_k,
              str(res_k2)[:220]))
    # G7r2 — « À REJOUER » sur la branche NEUVE puis relance au même main (coût noté au commit f54927464, levé) :
    # premier passage sur main M0, main avance à M1, branche neuve posée sur M1 (base M1 inscrite), une tranche reçue
    # (témoin), relance au même M1 → reprise de la branche neuve, même pointe, base toujours M1.
    c, clone, journal_r = chaine_avec_temoin("g7r2")
    res_r1 = piloter(prog, travail, "poser", copie=c, clone=clone)
    m1 = avancer_main(c, clone, "print('main a avancé')\n")
    res_r2 = piloter(prog, travail, "poser", copie=c, clone=clone)
    temoigner_tranche_0(journal_r)
    res_r3 = piloter(prog, travail, "poser", copie=c, clone=clone)
    neuve_r = "travail-jouer-%s-%s-%s-tranches" % (SID, ESSAI, m1[:9])
    r.append(("G7r2 tranche reçue sur la branche neuve puis relance au même main → reprise, même pointe (B1, propriété)",
              bool(res_r1.get("rendu")) and bool(res_r2.get("rendu")) and res_r2["rendu"][0] == neuve_r and
              res_r2.get("base_inscrite") == m1 and bool(res_r3.get("rendu")) and res_r3["rendu"][0] == neuve_r and
              res_r3["rendu"][3] and res_r3["rendu"][1] == res_r2["rendu"][1] and res_r3.get("base_inscrite") == m1,
              str(res_r3)[:220]))
    # G7l — une chaîne SANS base inscrite (tranches jouées en local, ou avant l'inscription) qui porte un témoin de
    # tranche → refus au passage par GitHub, même main inchangé (échec fermé, ⑨ de poser_la_branche_de_jeu).
    c, clone, journal_l = chaine_avec_temoin("g7l")
    temoigner_tranche_0(journal_l)
    res_l = piloter(prog, travail, "poser", copie=c, clone=clone)
    r.append(("G7l témoin de tranche sans base inscrite (tranches locales) → refus « base non inscrite », rien poussé",
              "mêlerait deux codes" in res_l.get("refus", "") and "base non inscrite" in res_l.get("refus", "") and
              not git_local(clone, "ls-remote", "origin", "refs/heads/travail-jouer-*").strip(), str(res_l)[:220]))
    # G7b, G7e — sabotage DANS l'épreuve : un octet changé à l'écriture dans le dépôt, puis la copie changée sous le
    # lanceur → refus AVANT la poussée, aucune branche au distant.
    for nom, quoi, opt in (("G7b", "un octet changé à l'écriture dans le dépôt", {"octet_change": True}),
                           ("G7e", "la copie changée après l'écriture", {"copie_change": [variables]})):
        c = fabriquer(os.path.join(travail, nom))
        clone = depots(os.path.join(travail, nom + "d"), c, {variables: a_valider})
        a_jouer(c, 3)
        res = piloter(prog, travail, "poser", copie=c, clone=clone, **opt)
        distant = git_local(clone, "ls-remote", "origin", "refs/heads/" + branche).strip()
        r.append(("%s %s → refus avant poussée" % (nom, quoi), "rien n'est poussé" in res.get("refus", "") and
                  not distant, str(res)[:160]))
    # G7x — B3 du superviseur R-759 du 20-12-2026 : un programme modifié (ou ajouté) dans la copie → refus AVANT la
    # poussée, au sens d'INSTALLER.code_entre ; aucune branche au distant.
    c = fabriquer(os.path.join(travail, "g7x"))
    clone = depots(os.path.join(travail, "g7xd"), c, {variables: a_valider})
    a_jouer(c, 3)
    with open(os.path.join(c, "programmes", "x.py"), "w", encoding="utf-8") as fh:
        fh.write("print('code non relu')\n")
    res = piloter(prog, travail, "poser", copie=c, clone=clone)
    distant = git_local(clone, "ls-remote", "origin", "refs/heads/" + branche).strip()
    r.append(("G7x programmes/x.py dans la copie → refus avant poussée (B3, B3-bis)",
              "programmes/x.py" in res.get("refus", "") and "rien n'est poussé" in res.get("refus", "") and
              not distant, str(res)[:200]))
    # G7x2 — le SECOND FILET (B3) : programmes/x.py compté comme fichier de ce lancement (le pilote élargit
    # `fichiers_de_ce_lancement`) → `ce_qui_s_execute` refuse encore, avant la poussée.
    res = piloter(prog, travail, "poser", copie=c, clone=clone, elargir=["programmes/x.py"])
    distant = git_local(clone, "ls-remote", "origin", "refs/heads/" + branche).strip()
    r.append(("G7x2 second filet : x.py admis comme fichier du lancement → refus « s'exécute » (B3)",
              "s'exécute" in res.get("refus", "") and "programmes/x.py" in res.get("refus", "") and not distant,
              str(res)[:200]))
    # G7t — B3-bis du superviseur R-759 du 20-12-2026 : la table des épreuves (une DONNÉE qui porte la commande de
    # chaque machine) modifiée dans la copie → refus avant poussée, la liste affichée ; aucune branche au distant.
    c = fabriquer(os.path.join(travail, "g7t"))
    os.makedirs(os.path.join(c, "tests"))
    with open(os.path.join(c, "tests", "LANCEMENT_DES_EPREUVES.json"), "w", encoding="utf-8") as fh:
        fh.write('{"MoulGen": {"chemin": "programmes/DECOUPER_LA_MOULINETTE.py", "arguments": []}}\n')
    clone = depots(os.path.join(travail, "g7td"), c, {variables: a_valider})
    with open(os.path.join(c, "tests", "LANCEMENT_DES_EPREUVES.json"), "w", encoding="utf-8") as fh:
        fh.write('{"MoulGen": {"chemin": "programmes/INSTALLER.py", "arguments": ["autre"]}}\n')
    a_jouer(c, 3)
    res = piloter(prog, travail, "poser", copie=c, clone=clone)
    distant = git_local(clone, "ls-remote", "origin", "refs/heads/" + branche).strip()
    r.append(("G7t tests/LANCEMENT_DES_EPREUVES.json modifié dans la copie → refus avant poussée (B3-bis)",
              "tests/LANCEMENT_DES_EPREUVES.json" in res.get("refus", "") and "rien n'est poussé" in
              res.get("refus", "") and "ce lancement" in res.get("refus", "") and not distant, str(res)[:220]))
    # G7y — B3 : une branche de jeu EXISTANTE qui porte du code (poussée avant la réparation) n'est pas reprise. Des
    # dépôts NEUFS : sous le sabotage SG7x, G7x a poussé la branche, et la poussée faite ici serait refusée.
    c = fabriquer(os.path.join(travail, "g7y"))
    clone = depots(os.path.join(travail, "g7yd"), c, {variables: a_valider})
    a_jouer(c, 3)
    with open(os.path.join(c, "programmes", "x.py"), "w", encoding="utf-8") as fh:
        fh.write("print('code non relu')\n")
    git_local(clone, "checkout", "-q", "-b", branche, "origin/main")
    for rel in (variables, "donnees/combinatoires/STRATEGIE_A_JOUER.json", "programmes/x.py"):
        shutil.copyfile(os.path.join(c, rel), os.path.join(clone, rel))
    git_local(clone, "add", "-A")
    git_local(clone, "commit", "-q", "-m", "branche de jeu ancienne, avec du code")
    git_local(clone, "push", "-q", "origin", branche)
    git_local(clone, "checkout", "-q", "main")
    res = piloter(prog, travail, "poser", copie=c, clone=clone)
    r.append(("G7y branche de jeu existante qui porte du code → refus « hors de ce lancement » (B3-bis)",
              "ne sont pas ceux de ce lancement" in res.get("refus", "") and "programmes/x.py" in res.get("refus", ""),
              str(res)[:200]))
    res = piloter(prog, travail, "poser", copie=c, clone=clone, elargir=["programmes/x.py"])
    r.append(("G7y2 second filet en reprise : x.py admis comme fichier du lancement → refus « s'exécute » (B3)",
              "porte du code qui s'exécute" in res.get("refus", "") and "programmes/x.py" in res.get("refus", ""),
              str(res)[:200]))
    # G7z — B3-bis en reprise : une branche de jeu existante qui porte une DONNÉE hors de ce lancement (la table des
    # épreuves) n'est pas reprise, même si la copie lui est identique.
    c = fabriquer(os.path.join(travail, "g7z"))
    clone = depots(os.path.join(travail, "g7zd"), c, {variables: a_valider})
    a_jouer(c, 3)
    os.makedirs(os.path.join(c, "tests"))
    with open(os.path.join(c, "tests", "LANCEMENT_DES_EPREUVES.json"), "w", encoding="utf-8") as fh:
        fh.write('{"MoulGen": {"chemin": "programmes/INSTALLER.py", "arguments": ["autre"]}}\n')
    git_local(clone, "checkout", "-q", "-b", branche, "origin/main")
    os.makedirs(os.path.join(clone, "tests"), exist_ok=True)
    for rel in (variables, "donnees/combinatoires/STRATEGIE_A_JOUER.json", "tests/LANCEMENT_DES_EPREUVES.json"):
        shutil.copyfile(os.path.join(c, rel), os.path.join(clone, rel))
    git_local(clone, "add", "-A")
    git_local(clone, "commit", "-q", "-m", "branche de jeu ancienne, avec la table des épreuves")
    git_local(clone, "push", "-q", "origin", branche)
    git_local(clone, "checkout", "-q", "main")
    res = piloter(prog, travail, "poser", copie=c, clone=clone)
    r.append(("G7z branche de jeu existante qui porte la table des épreuves → refus, rien n'est envoyé (B3-bis)",
              "ne sont pas ceux de ce lancement" in res.get("refus", "") and "tests/LANCEMENT_DES_EPREUVES.json" in
              res.get("refus", ""), str(res)[:200]))
    # G8a — reprise : ⓪ ① et les 3 tranches déjà au journal → aucun envoi, ni attente, ni branche ; ③ ④ faits.
    c = fabriquer(os.path.join(travail, "g8"))
    for etape in (("preparer",), ("decliner",), ("jouer", "0", "3"), ("jouer", "1", "3"), ("jouer", "2", "3")):
        ench(prog, c, *etape)
    a_jouer(c, 3)
    res = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + os.path.join(travail, "nulle_part")])
    e = etat(c)
    r.append(("G8a reprise, toutes les tranches au journal → aucun envoi, chaîne finie",
              res.get("code") == 2 and res.get("envois") == [], "code %s (clone absent : refusé AVANT tout) %s"
              % (res.get("code"), str(res)[:120])))
    clone = depots(os.path.join(travail, "g8d"), fabriquer(os.path.join(travail, "g8m")))
    # n_table = 3 : la fiche factice a 7 versions ; ⌈7 ÷ ⌈7 ÷ 3⌉⌉ = 3, le N fixé par a_jouer (B1-bis)
    res = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + clone], n_table=3)
    e = etat(c)
    r.append(("G8a' reprise, clone propre, toutes les tranches au journal → aucun envoi, TERMINÉ",
              res.get("code") == 0 and res.get("envois") == [] and res.get("attentes") == [] and
              e.get("statut") == "TERMINÉ" and "branche_de_jeu" not in e, "code %s %s" % (res.get("code"),
                                                                                          str(res)[:120])))
    # G8b — reprise partielle : tranches 0 et 1 au journal, 2 absente → seule la 2 part ; chaîne finie.
    c = fabriquer(os.path.join(travail, "g8b"))
    clone = depots(os.path.join(travail, "g8bd"), c, {variables: a_valider})
    for etape in (("preparer",), ("decliner",), ("jouer", "0", "3"), ("jouer", "1", "3")):
        ench(prog, c, *etape)
    a_jouer(c, 3)
    # les tranches 0 et 1 tiennent lieu de tranches REÇUES de GitHub sur le main courant : l'état porte la base que
    # poser_la_branche_de_jeu aurait inscrite au premier envoi (B1 du superviseur R-759 du 20-12-2026 ; sans elle,
    # c'est le refus de G7l)
    with open(os.path.join(c, CH, "ETAT_DU_LANCEUR.json"), "w", encoding="utf-8") as fh:
        json.dump({"strategie": SID, "essai": ESSAI, "etapes": [],
                   "base_des_tranches": git_local(clone, "rev-parse", "origin/main").strip()}, fh)
    res = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + clone], n_table=3)
    r.append(("G8b reprise partielle → seule la tranche 2 est envoyée, chaîne finie",
              res.get("code") == 0 and [x[1] for x in res.get("envois", [])] == ["2"] and
              etat(c).get("statut") == "TERMINÉ", "code %s %s" % (res.get("code"), str(res)[:200])))
    # G9 — bout à bout : copie neuve, N par la capacité de MoulGen (B1-bis), fichier à jouer, branche poussée, envoi
    # de 0…N-1 après la poussée, attente, réception, ③ ④ ; l'état nomme la branche et le plan. La fiche factice a 7
    # versions (lu dans le plan de l'état, 20-12-2026) : N = ⌈7 ÷ ⌈7 ÷ 64⌉⌉ = 7.
    for nom, opts, attendu in (
            ("G9", {}, "fini"),
            ("G9b", {"manque": "dernier", "manque_une_fois": True}, "renvoi"),
            ("G9w", {"manque": "dernier", "manque_une_fois": True, "decroissants": True}, "renvoi_decroissant"),
            ("G9p", {"presents": ["8999"]}, "reprise_presents"),
            ("G9c", {"manque": "dernier"}, "a_rejouer"),
            # budget = DELAI_DE_JOUER ÷ MARGE_DU_DELAI : 6 000 ÷ 2,5 = 2 400 s jusqu'au 21-12-2026, 15 000 ÷ 2,5 = 6 000 s
            # depuis (A-1609, décision de Jean-Luc du 21-12-2026 à 20h14 : sa règle d'A-1478, 2,5 × 5 966 s, MoulGenT58,
            # arrondi à 15 000 s) ; le coût est choisi pour que ⌊budget ÷ coût⌋ vaille 6 (trop pour 7 versions) ou 7
            # (limite).
            ("G9e", {"n_table": 1, "cout": 6000 / 6.5}, "trop"),
            ("G9f", {"n_table": 1, "cout": 6000 / 7.5}, "limite"),
            ("G9o", {"options": ["--mesure=/x"]}, "option_retiree"),
            ("G9n", {"fixe": 99}, "contredit"),
            ("G12", {"sans_preuve": "« ne voit pas l'avenir » : aucune épreuve verte"}, "sans_preuve"),
            ("G9x", {"envoi_plante": True}, "plante")):
        c = fabriquer(os.path.join(travail, nom))
        clone = depots(os.path.join(travail, nom + "d"), c, {variables: a_valider})
        if opts.get("fixe"):
            for etape in (("preparer",), ("decliner",)):
                ench(prog, c, *etape)
            a_jouer(c, opts["fixe"])
        o = dict(opts)
        o.pop("fixe", None)
        res = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + clone] + o.pop("options", []), **o)
        e = etat(c)
        envois = res.get("envois", [])
        deja = [x[4] for x in res.get("attentes", [])]
        msg = e.get("message", "")
        pousse = git_local(clone, "ls-remote", "origin", "refs/heads/" + branche).strip()
        sur_branche = subprocess.run(["git", "-C", clone, "show", "origin/%s:donnees/combinatoires/STRATEGIE_A_JOUER."
                                      "json" % branche], capture_output=True, text=True).stdout
        git_local(clone, "fetch", "-q", "origin")
        p = e.get("plan_des_tranches", {})
        if attendu == "sans_preuve":   # lancé à la main, sans le séquenceur : la branche de jeu est posée, aucun morceau ne part
            r.append(("G12 signal sans épreuve « ne voit pas l'avenir » verte : refusé avant tout envoi", res.get("code") == 1 and not envois
                      and msg.startswith("REFUS : « ne voit pas l'avenir »"), "%s %s" % (res.get("code"), msg[:120])))
            continue
        if attendu == "fini":
            n = e.get("tranches")
            ok = res.get("code") == 0 and e.get("statut") == "TERMINÉ" and n == 7 and \
                [x[1] for x in envois] == ["0,1,2,3,4,5,6"] and all(x[2] for x in envois) and \
                json.loads(sur_branche or "{}").get("tranches") == 7 and e.get("branche_de_jeu", {}).get("branche") \
                == branche and p.get("tranches") == 7 and p.get("capacite") == 64 and p.get("versions") == 7 and \
                e.get("ou_jouer", {}).get("ou") == "github" and p.get("budget_s") == 6000 and deja == [[]]
        elif attendu == "renvoi":
            # N1 : la seconde attente écarte le passage présent avant le renvoi (9001), relevé, pas supposé
            ok = res.get("code") == 0 and [x[1] for x in envois] == ["0,1,2,3,4,5,6", "6"] and \
                e.get("statut") == "TERMINÉ" and deja == [[], ["9001"]]
        elif attendu == "renvoi_decroissant":
            # N1 : des numéros qui DÉCROISSENT (9099 puis 9098) ne trompent pas le renvoi
            ok = res.get("code") == 0 and [x[1] for x in envois] == ["0,1,2,3,4,5,6", "6"] and \
                e.get("statut") == "TERMINÉ" and deja == [[], ["9099"]]
        elif attendu == "reprise_presents":
            # N2 : au PREMIER tour, un passage déjà présent sur la pointe (8999, lancement précédent) est écarté
            ok = res.get("code") == 0 and deja == [["8999"]] and e.get("statut") == "TERMINÉ"
        elif attendu == "a_rejouer":
            ok = res.get("code") == 1 and len(envois) == 2 and e.get("statut") == "À REJOUER" and \
                "2-assembler" not in journal(c)
        elif attendu == "trop":
            ok = res.get("code") == 2 and envois == [] and "TROP DE VERSIONS" in msg and "au plus 6" in msg and \
                not pousse
        elif attendu == "limite":
            ok = res.get("code") == 0 and e.get("tranches") == 1 and p.get("plafond_versions") == 7 and \
                e.get("statut") == "TERMINÉ"
        elif attendu == "option_retiree":
            ok = res.get("code") == 2 and envois == [] and not pousse
        elif attendu == "contredit":
            ok = res.get("code") == 1 and not envois and not pousse and "fixe 99 tranches" in msg and \
                "en donne 7" in msg
        else:
            ok = "RuntimeError" in res.get("exception", "") and e.get("statut") == "ÉCHEC" and \
                "exception non prévue" in msg
        r.append(("%s bout à bout sur dépôts locaux (%s)" % (nom, attendu), ok, "code %s, statut %s, envois %s, deja "
                  "%s, message %s %s" % (res.get("code"), e.get("statut"), [x[1] for x in envois], deja, msg[:160],
                                         res.get("plantage", "")[-200:])))
    # G10 — A-1583 (BACKLOG, 20-12-2026) : la REPRISE reçoit ce qui est déjà vert sur la pointe, n'envoie que ce qui n'a
    # ni résultat vert ni passage vivant, et n'envoie RIEN sur un relevé impossible. Premier lancement : l'envoi rend 1
    # (la branche de jeu est posée, l'état écrit) ; puis la reprise sur la même copie. Cas réel reproduit à 7 tranches
    # (la fiche factice a 7 versions) : le 20-12-2026 à 21h19, les 63 tranches d'IND-001-RETEST étaient TOUTES vertes
    # sur la pointe, et la reprise les a renvoyées.
    tout = list(range(7))
    for nom, opts, attendu in (
            ("G10", {"verts": {"8990": tout}}, "toutes_vertes"),
            ("G10s", {"verts": {"8990": tout}, "sans_preuve": "la preuve a disparu"}, "toutes_vertes"),   # un calcul fini reste jugeable
            ("G10m", {"verts": {"8990": [0, 1, 2], "8991": [3, 4]}, "presents": ["8999"]}, "mêlé"),
            ("G10i", {"verts": {"8990": tout[:4]}, "vivants_impossibles": True}, "vivants_impossibles"),
            ("G10d", {"verts": {"8990": tout[:4]}, "vivants_sans_fin": True}, "vivants_sans_fin"),
            ("G10r", {"resultats_impossibles": True}, "resultats_impossibles")):
        c = fabriquer(os.path.join(travail, nom))
        clone = depots(os.path.join(travail, nom + "_depots"), c, {variables: a_valider})   # « G10 » + « d » = « G10d »
        premier = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + clone], envoi_code=1)
        res = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + clone], **opts)
        e = etat(c)
        envois = [x[1] for x in res.get("envois", [])]
        ordre = res.get("ordre", [])
        msg = e.get("message", "")
        base = premier.get("code") == 1 and [x[1] for x in premier.get("envois", [])] == ["0,1,2,3,4,5,6"] and \
            not premier.get("vivants") and res.get("vivants") == (   # toutes vertes : rien à envoyer, donc rien à attendre
                None if attendu in ("toutes_vertes", "resultats_impossibles") else [[[branche], True]])
        if attendu == "toutes_vertes":
            ok = base and res.get("code") == 0 and envois == [] and res.get("attentes") == [] and \
                res.get("receptions") == [["8990"]] and e.get("statut") == "TERMINÉ" and \
                e.get("passages_deja_joues") == ["8990"] and ordre[:2] == ["resultats", "recevoir"]
        elif attendu == "mêlé":
            # 0-4 vertes reçues ; 5 et 6 rouges (8999) ou sans résultat : renvoyées, et seulement elles
            ok = base and res.get("code") == 0 and envois == ["5,6"] and res.get("receptions", [[]])[0] == \
                ["8990", "8991"] and e.get("statut") == "TERMINÉ" and [x[4] for x in res.get("attentes", [])] == \
                [["8999"]]
        elif attendu in ("vivants_impossibles", "resultats_impossibles"):
            ok = base and res.get("code") == 2 and envois == [] and res.get("receptions") == [] and \
                e.get("statut") == "ÉCHEC" and "rien n'est envoyé" in msg
        else:
            ok = base and res.get("code") == 1 and envois == [] and res.get("receptions") == [] and \
                e.get("statut") == "ÉCHEC" and "encore vivants" in msg
        r.append(("%s reprise A-1583 (%s)" % (nom, attendu), ok,
                  "premier : code %s envois %s vivants %s ; reprise : code %s, statut %s, envois %s, réceptions %s, "
                  "ordre %s, vivants %s, message %s %s" % (
                      premier.get("code"), [x[1] for x in premier.get("envois", [])], premier.get("vivants"),
                      res.get("code"), e.get("statut"), envois, res.get("receptions"), ordre, res.get("vivants"),
                      msg[:160], (res.get("plantage", "") + res.get("exception", ""))[-200:])))
    # G11 — A-1584 (BACKLOG, 20-12-2026) : une branche de jeu PAR PAQUET, au même commit. Réservoir réduit à 3 places
    # et paquets de 3 (le pilote change T.PLACES_DE_LA_MOULINETTE et, depuis A-1619, T.CODES_D_UN_PAQUET) : 7 tranches → 3 paquets → la branche de jeu et « -b2- », « -b3- »,
    # toutes au distant à la même pointe ; l'état les nomme, et liste les deux supplémentaires « en trop » une fois
    # tout reçu. G11x : une « -b2- » déjà là à une autre pointe → refus, rien n'est envoyé ni écrasé. G11r : reprise,
    # les passages vivants sont relevés sur les TROIS branches.
    b2, b3 = branche[:-len("-tranches")] + "-b2-tranches", branche[:-len("-tranches")] + "-b3-tranches"
    c = fabriquer(os.path.join(travail, "G11"))
    clone = depots(os.path.join(travail, "G11_depots"), c, {variables: a_valider})
    res = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + clone], places=3)
    e = etat(c)
    envois = res.get("envois", [])
    pointes = {b: git_local(clone, "ls-remote", "origin", "refs/heads/" + b).split()[:1] for b in (branche, b2, b3)}
    ok = res.get("code") == 0 and len(envois) == 1 and envois[0][0] == [branche, b2, b3] and envois[0][2] and \
        len({tuple(p) for p in pointes.values()}) == 1 and all(pointes.values()) and \
        e.get("branche_de_jeu", {}).get("branches") == [branche, b2, b3] and \
        e.get("branches_de_jeu_en_trop") == [b2, b3] and e.get("statut") == "TERMINÉ"
    r.append(("G11 7 tranches, 3 places → 3 branches de jeu au même commit, listées en trop à la fin (A-1584)", ok,
              "code %s, envois %s, pointes %s, état %s / %s, message %s %s" % (
                  res.get("code"), envois, pointes, e.get("branche_de_jeu", {}).get("branches"),
                  e.get("branches_de_jeu_en_trop"), e.get("message", "")[:120],
                  (res.get("plantage", "") + res.get("exception", ""))[-200:])))
    # G11r — reprise du même lancement (l'envoi rend 1 au premier passage) : vivants relevés sur les trois branches
    c = fabriquer(os.path.join(travail, "G11r"))
    clone = depots(os.path.join(travail, "G11r_depots"), c, {variables: a_valider})
    premier = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + clone], places=3, envoi_code=1)
    res = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + clone], places=3,
                  verts={"8990": list(range(7))}, dernier_apres=True)
    r.append(("G11r reprise : passages vivants relevés sur la branche de jeu ET ses branches supplémentaires (A-1584)",
              premier.get("code") == 1 and res.get("code") == 0 and res.get("vivants") == [[[branche, b2, b3], True]]
              and res.get("envois") == [] and etat(c).get("branches_de_jeu_en_trop") == [b2, b3],
              "premier %s ; reprise code %s, vivants %s, envois %s" % (premier.get("code"), res.get("code"),
                                                                      res.get("vivants"), res.get("envois"))))
    # G11j — D4 du superviseur R-759 du 20-12-2026 : une jumelle posée sous un autre nom reconnu par
    # CONTRATS.branche_de_jeu, au même commit (cas réel A-1585 : « …-E01-bis-tranches »), est surveillée en reprise et
    # listée en trop ; « …-ter-tranches » à un AUTRE commit ne l'est pas.
    c = fabriquer(os.path.join(travail, "G11j"))
    clone = depots(os.path.join(travail, "G11j_depots"), c, {variables: a_valider})
    premier = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + clone], places=3, envoi_code=1)
    bis, ter = branche[:-len("-tranches")] + "-bis-tranches", branche[:-len("-tranches")] + "-ter-tranches"
    pointe_j = git_local(clone, "ls-remote", "origin", "refs/heads/" + branche).split()[:1]
    if pointe_j:
        git_local(clone, "push", "-q", "origin", "%s:refs/heads/%s" % (pointe_j[0], bis))
    git_local(clone, "push", "-q", "origin", "origin/main:refs/heads/" + ter)
    res = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + clone], places=3,
                  verts={"8990": list(range(7))}, dernier_apres=True)
    r.append(("G11j jumelle « -bis- » au même commit surveillée et listée ; « -ter- » d'un autre commit écartée (D4)",
              premier.get("code") == 1 and res.get("code") == 0 and
              res.get("vivants") == [[[branche, b2, b3, bis], True]] and res.get("envois") == [] and
              etat(c).get("branches_de_jeu_en_trop") == [b2, b3, bis],
              "premier %s ; reprise code %s, vivants %s, en trop %s" % (premier.get("code"), res.get("code"),
                                                                       res.get("vivants"),
                                                                       etat(c).get("branches_de_jeu_en_trop"))))
    # G11x — une branche supplémentaire déjà au distant à une AUTRE pointe : refus, rien n'est envoyé, rien d'écrasé
    c = fabriquer(os.path.join(travail, "G11x"))
    clone = depots(os.path.join(travail, "G11x_depots"), c, {variables: a_valider})
    git_local(clone, "push", "-q", "origin", "HEAD:refs/heads/" + b2)
    avant = git_local(clone, "ls-remote", "origin", "refs/heads/" + b2).split()[:1]
    res = piloter(prog, travail, "main", copie=c, options=["--sur-github=" + clone], places=3)
    e = etat(c)
    r.append(("G11x « -b2- » déjà là à une autre pointe → refus, rien n'est envoyé, rien d'écrasé (A-1584)",
              res.get("code") == 1 and res.get("envois") == [] and e.get("statut") == "ÉCHEC" and
              "autre pointe" in e.get("message", "") and
              git_local(clone, "ls-remote", "origin", "refs/heads/" + b2).split()[:1] == avant,
              "code %s, envois %s, message %s" % (res.get("code"), res.get("envois"), e.get("message", "")[:160])))
    # G9u — B1-bis, la règle de N seule (sans chaîne) : capacité 64, coût de référence lu (5 966 / 50 s depuis le
    # 21-12-2026, A-1609 ; 2 538 / 68 s avant) : plafond 64 × ⌊(15 000 / 2,5) / 119,32⌋ = 64 × 50 = 3 200 versions.
    res = piloter(prog, travail, "n", cas_n=[[3150, 64], [3200, 64], [3201, 64], [65, 64], [10, 64], [3, 64]])
    attendu = [[3150, 64, 63, 50], [3200, 64, 64, 50], [3201, 64, "trop"], [65, 64, 33, 2], [10, 64, 10, 1],
               [3, 64, 3, 1]]
    vu = [x[:4] if x[2] != "trop" else x[:3] for x in res.get("rendu", [])]
    r.append(("G9u N par la capacité : 3150→63×50, 3200→64×50, 3201 refusé, 65→33×2 (aucune tranche vide)",
              vu == attendu, str(vu)[:220]))
    return r

# LES SABOTAGES — (nom, ce qui est retiré, programme visé, texte d'origine, texte saboté). Chacun doit faire tomber au
# moins un cas.
L, V, EN = "LANCER_UNE_STRATEGIE.py", "VERIFIER_LA_CHAINE.py", "ENCHAINER_LA_MOULINETTE.py"
SABOTAGES = [
    ("S1", "étape ① sautée", L,
     '    tout = [("preparer", (), E.FAITE["preparer"]), ("decliner", (), E.FAITE["decliner"])]',
     '    tout = [("preparer", (), E.FAITE["preparer"])]'),
    ("S2", "validation des réglages non vérifiée", L,
     "    if not os.path.exists(chemin):\n        return [",
     "    return []\n    if not os.path.exists(chemin):\n        return ["),
    ("S3", "état jamais écrit", L,
     "    os.replace(tmp, os.path.join(ch, ETAT))",
     "    os.remove(tmp)"),
    # S4 recalé le 10-12-2026 : depuis A-1375, le lanceur passe aussi le dépôt jugé (--depot=) à `juger_les_retenues`
    ("S4", "④ sauté", L,
     "    return rendre_la_fiche(ch, etat, juger_les_retenues(racine, sid, essai, ch, etat, depot))",
     "    return rendre_la_fiche(ch, etat, 0)"),
    ("S5", "code de l'enchaîneur ignoré", L,
     "    if code != 0:\n        ecrire_l_etat(ch, etat, \"ÉCHEC\", \"étape", "    if False:\n        ecrire_l_etat(ch, etat, \"ÉCHEC\", \"étape"),
    ("S6", "étapes déjà témoignées relancées", L,
     "    return [x for x in tout if x[2] not in t]", "    return tout"),
    ("S7", "découpage non comparé par le lanceur (L-3)", L,
     "    mele = V.decoupage_mele(ch, n) if n is not None else []", "    mele = []"),
    ("S7e", "découpage non comparé par l'enchaîneur (L-3)", EN,
     "            m += V.decoupage_mele(V.dossier(racine, sid, essai), int(args[1]))", "            pass"),
    ("S7v", "découpage : la garde ne compare plus rien (L-3)", V,
     "    if not faites:\n        return []", "    if True:\n        return []"),
    ("S8", ".git non refusé", L,
     ' or os.path.lexists(os.path.join(racine, ".git")):', ":"),
    ("S9", "famille non lue avant ⓪ (L-4)", L,
     "        deja = V.famille_deja_jouee(racine, sid)", "        deja = []"),
    ("S10", "déclaration du lanceur ignorée", L,
     "        if deja and not declaration:", "        if deja:"),
    ("S11", "seule la première version retenue jugée", L,
     "    for ident in retenues:", "    for ident in retenues[:1]:"),
    ("S12b", "arrêt à la première version refusée (A-1701 ①)", L,
     "            refusees[ident] = motif\n            continue", "            refusees[ident] = motif\n            break"),
    ("S12c", "versions refusées tues : l'examen s'ouvre", L, "    if refusees:\n", "    if False:\n"),
    ("S12d", "motif d'un refus perdu", L, "refusees[ident] = motif\n", "refusees[ident] = ''\n"),
    ("S12e", "code 2 pris pour un refus", L, 'motif_du_refus(ch, ident) if code == 1 else ""', 'motif_du_refus(ch, ident) or ("code 2" if code == 2 else "")'),
    ("S12f", "une panne du juge dite « refusée »", L, "    if not JV.seul_empechement_sans_stop(sortie, ident):", "    if not sortie:"),
    ("S12g", "l'ancienne sortie du juge n'est pas effacée", L, "                os.remove(vieille)\n", "                pass\n"),
    ("S12i", "motif d'une panne perdu", L, "    for nom in noms:\n        if os.path", "    for nom in ():\n        if os.path"),
    ("S12j", "motif d'une étape autre que le juge perdu", L, 'code) + ce_qui_a_ete_dit(ch, nom))', "code))"),
    ("SG12c", "② : contrôle de l'avenir fait sur main, pas sur la branche de jeu", L, "arrivee_non_prouvee(clone, pointe, sid, essai)", "arrivee_non_prouvee(clone, 'refs/remotes/origin/main', sid, essai)"),
    ("S12h", "« les autres sont jugées » même sans autre", L, 'if len(refusees) < len(retenues) else ""', 'if True else ""'),
    ("S2b", "tableau d'un autre essai admis (A-1703)", L, "    if autre:\n        return autre\n    lignes =", "    lignes ="),
    ("SG12b", "② : la preuve redemandée pour un calcul déjà fini", L, "        manquants, code = recevoir_ce_qui_est_deja_joue(",
     "        if arrivee_non_prouvee(clone, pointe, sid, essai):\n            raise Refus('trop tôt')\n        manquants, code = recevoir_ce_qui_est_deja_joue("),
    ("SG12", "② : lancement à la main sans la preuve « ne voit pas l'avenir »", L, "    if sans_preuve:\n", "    if False:\n"),
    ("S12", "échec du juge ignoré", L,
     "        if code != 0 or temoin not in V.temoins(ch):", "        if False:"),
    ("S13", "famille vue au TEXTE du chemin, pas au code (L-1)", V,
     "        touches = sorted(e for e in mien if e in ensemble)",
     "        touches = sorted(e for e, ch in mien.items() if ch == chemin_ref)"),
    ("S14", "garde de famille retirée de la porte de ④ (L-2)", V,
     "        m += garde_de_famille(racine, sid, essai, version=version, module=module)", "        pass"),
    ("S15", "déclaration au journal ignorée par la garde", V,
     "    if TEMOIN_DE_FAMILLE in temoins(dossier(racine, sid, essai)):\n        return []\n",
     ""),
    ("S17", "version visée ignorée par la garde (L-6)", V,
     "    deja = famille_deja_jouee(racine, sid, J, version, module)",
     "    deja = famille_deja_jouee(racine, sid, J, None, module)"),
    ("S18", "module de la fiche jugée ignoré par la garde (Q4)", V,
     "    deja = famille_deja_jouee(racine, sid, J, version, module)",
     "    deja = famille_deja_jouee(racine, sid, J, version, None)"),
    ("S19a", "tranche écrite avec un zéro de tête acceptée (L-10)", EN,
     "a.isascii() and a.isdigit() and a == str(int(a)) for a in argv[5:]",
     "a.isascii() and a.isdigit() for a in argv[5:]"),
    ("S19b", "tranche hors du découpage acceptée, k >= N (L-7)", EN,
     "0 <= int(argv[5]) < int(argv[6])", "int(argv[6]) >= 1"),
    ("S20", "la garde croit le fichier de déclaration, pas le journal (L-8, SC1 du RELU de 14h12)", V,
     "    if TEMOIN_DE_FAMILLE in temoins(dossier(racine, sid, essai)):\n        return []\n    deja",
     "    if os.path.exists(os.path.join(dossier(racine, sid, essai), FICHIER_DE_FAMILLE)):\n        return []\n    deja"),
    ("S24", "ensemble figé vidé (L-11)", V,
     "        chemin_ref, ensemble = C.CODE_DES_FAMILLES_DEJA_JOUEES[f]",
     "        chemin_ref, ensemble = C.CODE_DES_FAMILLES_DEJA_JOUEES[f][0], frozenset()"),
    ("S25", "la garde relit la référence au registre de la copie (L-11, l'ancien code)", V,
     "        chemin_ref, ensemble = C.CODE_DES_FAMILLES_DEJA_JOUEES[f]",
     "        chemin_ref, ensemble = C.CODE_DES_FAMILLES_DEJA_JOUEES[f][0], {module_de(f)[1]}"),
    ("S26", "auto-vérification retirée : code de C5 changé sans refiger (A-957)", V,
     "        if emp_ref is not None and emp_ref not in ensemble:", "        if False:"),
    ("SG0", "② : « manque » devenu « local » sans exception dite", L,
     "    if not hors:\n        return \"local\"", "    if True:\n        return \"local\""),
    ("SG7a", "② : empreintes non comparées avant la poussée", L,
     "        if dans_l_arbre != blob or hashlib.sha256", "        if False and hashlib.sha256"),
    ("SG7c", "② : la chaîne (dossier à journal) voyage sur la branche", L,
     "        sous[:] = sorted(d for d in sous if not os.path.isfile(os.path.join(dossier, d, V.JOURNAL))",
     "        sous[:] = sorted(d for d in sous if True"),
    ("SG7d", "② : branche existante reprise sans comparer la copie", L,
     "        if a_moi:\n            raise Refus(\"la branche de jeu", "        if False:\n            raise Refus(\"la branche de jeu"),
    # RELU Cowork du 20-12-2026, RJ-3
    ("SG7m", "② : branche de jeu reprise sur un ancien main (RJ-3)", L, "        if depart != base:\n            # MAIN",
     "        if False:\n            # MAIN"),
    ("SG7s", "② : reprise d'une copie salie hors de ce lancement (RJ-3)", L, "        if sale:\n", "        if False:\n"),
    # superviseur R-759 du 20-12-2026, B1
    ("SG7j", "② : témoins de tranche joués sur une autre base que le main courant, jeu poursuivi (B1)", L,
     "    if deja and inscrite != base:\n", "    if False:\n"),
    ("SG7l", "② : base non inscrite tenue pour bonne (B1, tranches locales)", L,
     "    if deja and inscrite != base:\n", "    if deja and inscrite is not None and inscrite != base:\n"),
    ("SG7i", "② : base non inscrite à la poussée d'une branche (B1)", L,
     "    etat[BASE_DES_TRANCHES] = base\n    return branche, pointe, sorted(poses), False",
     "    return branche, pointe, sorted(poses), False"),
    ("SG8", "② : reprise, toutes les tranches renvoyées", L,
     "    manquants = tranches_manquantes(ch, n)\n    if not manquants:\n        return 0",
     "    manquants = list(range(n))\n    if not manquants:\n        return 0"),
    ("SG8p", "② : avant N, toute étape d'avant « jouer » du découpage provisoire est lancée", L,
     "                if etape not in (\"preparer\", \"decliner\"):", "                if etape == \"jouer\":"),
    ("SG9a", "② : aucun renvoi des manquantes", L, "    for tour in (1, 2):", "    for tour in (1,):"),
    ("SG9b", "② : renvoi sans fin (trois tours)", L, "    for tour in (1, 2):", "    for tour in (1, 2, 3):"),
    ("SG9e", "② : trop de versions accepté (B1-bis)", L, "    if versions > plafond:", "    if False:"),
    ("SG9m", "② : N tapé (8, le plancher des places) au lieu de la capacité (B1-bis)", L,
     "                n, plan = nombre_de_tranches(ch, T.famille(racine, FAMILLE_GENERIQUE)[0])",
     "                n, plan = 8, {\"tranches\": 8, \"versions_par_tranche\": 1}"),
    ("SG9t", "② : N = la capacité même si des tranches restent vides (B1-bis)", L,
     "    n = max(1, -(-versions // taille))", "    n = n_table"),
    # superviseur R-759 du 20-12-2026 : B1, B2, B3, N3
    ("SG0c", "② : MoulGen accepté quelle que soit sa commande", L,
     "        if not arguments or arguments[0] != D.COMMANDE_GENERIQUE:", "        if False:"),
    ("SG7x", "② : du code posé sur la branche de jeu (B3)", L,
     "    if code:\n        raise Refus(\"fichier(s) qui s'exécute(nt)", "    if False:\n        raise Refus(\"fichier(s) qui s'exécute(nt)"),
    ("SG7y", "② : branche de jeu existante reprise avec du code (B3)", L,
     "        if code:\n            raise Refus(\"la branche de jeu %s existante",
     "        if False:\n            raise Refus(\"la branche de jeu %s existante"),
    ("SG9g", "② : budget sans la marge de 2,5 (B1, N5)", L,
     "    budget = E.DELAI_DE_JOUER / E.MARGE_DU_DELAI", "    budget = E.DELAI_DE_JOUER"),
    ("SG9n", "② : N fixé qui contredit la capacité ignoré (B1-bis)", L,
     "            if fixe is not None and fixe != n:", "            if False:"),
    ("SG9r", "② : l'attente ne reçoit pas les passages présents avant l'envoi (N1, N2)", L,
     "PAS_D_ATTENTE, horloge=Releveur(horloge, ecrire), deja=deja)",
     "PAS_D_ATTENTE, horloge=Releveur(horloge, ecrire), deja=None)"),
    ("SG9q", "② : au premier tour (reprise), aucun relevé des passages présents (N2)", L,
     "            deja = sorted({p for p, _c in T.passages_de_la_pointe(",
     "            deja = [] if tour == 1 else sorted({p for p, _c in T.passages_de_la_pointe("),
    ("SG7h", "② : copie hors de ce lancement posée sur la branche de jeu (B3-bis)", L,
     "    if hors:\n        print(\"COPIE", "    if False:\n        print(\"COPIE"),
    ("SG7k", "② : branche de jeu existante reprise avec des fichiers hors de ce lancement (B3-bis)", L,
     "        if hors:\n            print(\"BRANCHE DE JEU", "        if False:\n            print(\"BRANCHE DE JEU"),
    ("SG9x", "② : exception de l'envoi qui laisse l'état EN COURS (N3)", L,
     "            echec_imprevu(ch, etat, \"l'envoi des tranches %s\" % texte, e)\n", "            pass\n"),
    # A-1583 (20-12-2026) : la reprise reçoit ce qui est déjà vert, attend les vivants, n'envoie rien sur un relevé raté
    ("SG10a", "② : reprise sans relevé avant l'envoi, tout est renvoyé (A-1583)", L,
     "    if reprise:   # A-1583", "    if False:   # A-1583"),
    ("SG10b", "② : un résultat rouge présent reçu comme vert (A-1583)", L,
     "    verts = sorted({str(p) for p, _c, cs in presents if cs == 0}, key=int)",
     "    verts = sorted({str(p) for p, _c, cs in presents}, key=int)"),
    ("SG10c", "② : relevé impossible, envoi quand même (A-1583)", L,
     "        return manquants, 2\n", "        return manquants, None\n"),
    ("SG10d", "② : passages vivants non attendus (A-1583)", L,
     "            T.attendre_les_vivants(clone, branches, delai, PAS_D_ATTENTE, horloge=Releveur(horloge, ecrire))\n",
     "            pass\n"),
    ("SG10f", "② : toutes vertes, doublons vivants attendus quand même (23-12-2026)", L,
     "        if {codes[k] for k in manquants} - {c for _p, c, cs in presents if cs == 0}:", "        if True:"),
    ("SG10e", "② : passages encore vivants au délai, envoi quand même (A-1583)", L,
     "        return manquants, 1\n", "        return manquants, None\n"),
    # A-1584 (20-12-2026) : une branche de jeu par paquet, au même commit
    ("SG11a", "② : une seule branche de jeu quel que soit le nombre de paquets (A-1584)", L,
     "                                                          len(T.paquets([codes[k] for k in manquants])))",
     "                                                          1)"),
    ("SG11b", "② : branche supplémentaire à une autre pointe acceptée (A-1584)", L,
     "        if distante and distante[0].decode() != pointe:\n            raise Refus",
     "        if False:\n            raise Refus"),
    ("SG11c", "② : reprise, vivants relevés sur la seule branche de jeu (A-1584)", L,
     "[branche] + jumelles, pointe, codes,", "[branche], pointe, codes,"),
    # D4 du superviseur R-759 du 20-12-2026 : les jumelles par propriété (G11j)
    ("SG11e", "② : seules les jumelles « -b<i>- » reconnues, pas « -bis- » (D4)", L,
     "and C.branche_de_jeu(nom) and sha.strip() == pointe:",
     "and C.branche_de_jeu(nom) and sha.strip() == pointe and nom[len(prefixe):][:1] == \"b\" and "
     "nom[len(prefixe) + 1:][:1].isdigit():"),
    ("SG11f", "② : jumelle d'un autre commit comptée (D4)", L,
     "and C.branche_de_jeu(nom) and sha.strip() == pointe:", "and C.branche_de_jeu(nom):"),
    ("SG11d", "② : branches en trop non listées dans l'état (A-1584)", L,
     '    etat["branches_de_jeu_en_trop"] = en_trop\n', "    pass\n"),
    ("S19c", "borne k <= N au lieu de k < N, « jouer 3 3 » accepté (N-2 du RELU Cowork de 14h58)", EN,
     "0 <= int(argv[5]) < int(argv[6])", "0 <= int(argv[5]) <= int(argv[6])"),
    ("S21", "porte du juge : module de la fiche jugée non passé à la garde (Q4, N-1 du RELU Cowork de 14h58)", V,
     '                      module=J.declaration_du_signal(fiche)[0], bareme=', "                      bareme="),
    ("S22", "version visée retirée de « moi » (N-4, M3 du RELU Cowork de 14h58)", V,
     "    moi = {norme(sid)} | ({norme(version)} if version else set())", "    moi = {norme(sid)}"),
    ("S23", "module de la fiche jugée vide accepté en silence (N-4, M4 du RELU Cowork de 14h58)", V,
     "        if emp is None:\n            raise Impossible(\"famille de la fiche jugée inconnue",
     "        if emp is None and chemin:\n            raise Impossible(\"famille de la fiche jugée inconnue"),
]


def main(argv):
    """Rend le code de sortie. [rend: 1]

    ① RÔLE — Jouer les cas, puis les sabotages. ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `<source>` [--sans-sabotages]. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2. ⑥ TRAITEMENT — voir ⑥ de l'en-tête. ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — voir l'en-tête. ⑩ EFFET — dossier de travail, effacé à la fin.
    ⑪ TERMINAISON — rend la main. [sort: non]
    """
    global SOURCE_DES_PROGRAMMES
    opts = [a for a in argv[1:] if a.startswith("--")]
    pos = [a for a in argv[1:] if not a.startswith("--")]
    seulement = [o[len("--seulement="):].split(",") for o in opts if o.startswith("--seulement=")]
    opts = [o for o in opts if not o.startswith("--seulement=")]
    if len(pos) != 1 or set(opts) - {"--sans-sabotages"} or len(seulement) > 1:
        print("usage : %s <source> [--sans-sabotages] [--seulement=S1,SG7x]" % argv[0])
        return 2
    choisis = [x for x in SABOTAGES if not seulement or x[0] in seulement[0]]
    if seulement and len(choisis) != len(set(seulement[0])):
        print("❌ IMPOSSIBLE — sabotage(s) inconnu(s) : %s" % ", ".join(set(seulement[0]) - {x[0] for x in choisis}))
        return 2
    source = os.path.abspath(pos[0])
    prog_dir = SOURCE_DES_PROGRAMMES = os.path.join(source, "programmes")
    prog = os.path.join(prog_dir, LANCEUR)
    if not os.path.exists(prog) or not os.path.exists(os.path.join(source, "emp.py")):
        print("❌ IMPOSSIBLE — %s ou emp.py absent" % prog)
        return 2
    base = "/dev/shm" if os.path.isdir("/dev/shm") else None
    travail = tempfile.mkdtemp(prefix="lanceur_", dir=base)
    rouge = False
    try:
        for nom, ok, detail in les_cas(prog, os.path.join(travail, "vrai")) + \
                les_cas_github(prog, os.path.join(travail, "vrai_github")):
            print("%s %s : %s" % ("✅" if ok else "❌", nom, detail))
            rouge |= not ok
        if "--sans-sabotages" in opts:
            return 1 if rouge else 0
        os.symlink(os.path.join(source, "emp.py"), os.path.join(travail, "emp.py"))  # LIRE_LE_CODE le cherche là
        for nom, quoi, cible, avant, apres in choisis:
            texte = open(os.path.join(prog_dir, cible), encoding="utf-8").read()
            if texte.count(avant) != 1:
                print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois dans %s" % (nom, texte.count(avant), cible))
                return 2
            sab = os.path.join(travail, "prog_" + nom)
            os.makedirs(sab)
            for f in os.listdir(prog_dir):
                if f.endswith(".py") and f != cible:
                    os.symlink(os.path.join(prog_dir, f), os.path.join(sab, f))
            with open(os.path.join(sab, cible), "w", encoding="utf-8") as fh:
                fh.write(texte.replace(avant, apres))
            cas = les_cas_github if nom.startswith("SG") else les_cas
            tombes = [c for c, ok, _ in cas(os.path.join(sab, LANCEUR), os.path.join(travail, nom)) if not ok]
            mord = bool(tombes)
            print("%s %s %s (%s) → %s" % ("✅" if mord else "❌", nom, quoi, cible,
                                          ("tombe(nt) : " + " · ".join(c.split()[0] for c in tombes)) if mord
                                          else "AUCUN CAS NE TOMBE"))
            rouge |= not mord
            shutil.rmtree(os.path.join(travail, nom))
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


SOURCE_DES_PROGRAMMES = None

if __name__ == "__main__":
    sys.exit(main(sys.argv))
