#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_L_ALLONGEMENT_DE_L_INDICE_Sam_28-11-2026.py — Sam 28-11-2026 (Paris), lot INDICE du plan R505.
Simulation uniquement : des opérations FICTIVES, aucun ordre réel, aucune stratégie réelle jouée.

LE SENS EN TÊTE — donnees/sources_indice/INDICE_CAC40.csv s'arrêtait au 02-10-2026 ; le contrôle 2 « mieux que le
hasard » rendait INCONNU pour toute opération dont le jour manque au découpage (A-1118 (b), Jean-Luc, 28-11-2026
15h48). programmes/ALLONGER_L_INDICE_CAC40.py l'allonge par la même source et la même lecture que l'outil qui l'a écrit
(A-1120). Ces épreuves vérifient, une propriété par cas : la lecture est celle d'origine, l'ajout ne réécrit rien, les
garde-fous arrêtent, et le contrôle 2 ne rend plus INCONNU pour jour absent entre le 05-10 et le 11-11-2026.

① RÔLE — Les épreuves du lot INDICE (cas A0 à A11 ; A0, A9 à A11 : le registre de provenance, A-1139) et leurs
  sabotages.
② CONTEXTE D'APPEL — À la main ou par GitHub : `python3 -B tests/EPREUVES_DE_L_ALLONGEMENT_DE_L_INDICE_Sam_28-11-2026.py
  <racine> [--saboter]`.
③ ENTRÉE — La racine d'un dépôt : programmes/, donnees/sources_indice/ (l'indice allongé et les deux réponses de Yahoo
  rangées, bruts_yahoo_24-10-2026 et bruts_yahoo_28-11-2026), donnees/indice_cac40_quotidien.csv,
  donnees/CALENDRIER_EURONEXT.csv, donnees/REGLAGES_DES_TYPES_DE_MARCHE.csv, donnees/PROVENANCE_DES_FICHIERS.csv (où
  l'indice allongé est inscrit à son empreinte, A-1139).
④ CONDITIONS D'ENTRÉE — Ces fichiers existent ; aucune connexion réseau n'est faite (les réponses de Yahoo sont lues au
  dépôt).
⑤ SORTIE — Le code de sortie : 0 tout vert (et, avec --saboter, chaque sabotage mord) ; 1 sinon ; 2 si le contrôle n'a
  pas pu tourner ou si une cible de sabotage est introuvable (R-734).
⑥ TRAITEMENT — Copier les fichiers utiles dans un dossier temporaire, y jouer A1 à A8 ; avec --saboter, refaire la
  copie pour chaque sabotage, y fausser le programme ou le fichier, relancer ce fichier dessus et exiger un rouge.
⑦ UNITÉ — Points d'indice ; euros fictifs.
⑧ POURQUOI — R-731 : une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration. R-732 : A1, A2
  et A8 portent sur les VRAIES lignes de l'indice et les vraies réponses de Yahoo.
⑨ CE QUI CLOCHE — ① A8 ne joue pas le juge entier : il appelle `etalon_hasard` et `controle_2` sur le découpage réel,
  avec des opérations fictives (aucune stratégie réelle, préambule §4). ② L'heure de A2 à A7 est fixée (28-11-2026 à
  12 h, Paris) ; le calendrier, lui, lit l'horloge réelle pour refuser une date future.
⑩ EFFET — Dossiers temporaires, effacés.
⑪ TERMINAISON — Chaque relance est bornée à 600 s.
"""
import csv
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from zoneinfo import ZoneInfo

INDICE = os.path.join("donnees", "sources_indice", "INDICE_CAC40.csv")
BRUT_24_10 = os.path.join("donnees", "sources_indice", "bruts_yahoo_24-10-2026", "FCHI_2000_2026.json")
BRUT_28_11 = os.path.join("donnees", "sources_indice", "bruts_yahoo_28-11-2026", "FCHI_2026-08-18_2026-11-28.json")
FIN_D_ORIGINE = "2026-10-02"
MIDI = datetime.datetime(2026, 11, 28, 12, 0, tzinfo=ZoneInfo("Europe/Paris"))
PROVENANCE = os.path.join("donnees", "PROVENANCE_DES_FICHIERS.csv")   # A-1139 : le programme y réinscrit sa ligne
A_COPIER = ["programmes", os.path.join("donnees", "sources_indice"), PROVENANCE, os.path.join("donnees", "indice_cac40_quotidien.csv"),
            os.path.join("donnees", "CALENDRIER_EURONEXT.csv"), os.path.join("donnees", "REGLAGES_DES_TYPES_DE_MARCHE.csv")]
PROG = os.path.join("programmes", "ALLONGER_L_INDICE_CAC40.py")
SABOTAGES = {
    "S1_desaccord_tu": [(PROG, "            if ecrit.strip() and round(float(ecrit), 2) != yahoo[d]:",
                         "            if False:")],
    "S2_trou_tu": [(PROG, "        elif d < derniere:\n            trous.append(d)", "        elif False:\n            pass")],
    "S3_abc_tu": [(PROG, "            if d in abc and abs(yahoo[d] / abc[d] - 1) > ecart_max:", "            if False:")],
    "S4_seance_du_jour_gardee": [(PROG, "        if c is not None and c > 0 and d < avant:",
                                  "        if c is not None and c > 0:")],
    "S5_fichier_reecrit": [(PROG, '    neuf = avant + "".join(',
                            '    neuf = avant.replace(b"\\r", b"").replace(b"5917.37,5917.37", b"5917.37,5917.4") + "".join(')],
    "S6_date_retiree_du_fichier": "retirer 2026-10-20",
    # A-1139 : l'inscription au registre retirée → A9 doit rougir ; la vérification d'avant écriture retirée → A10, A11
    "S7_provenance_non_inscrite": [(PROG, "        inscrire_la_provenance(racine, avant, source, adresse, aujourd_hui, "
                                          "neuves, derniere)", "        pass")],
    "S8_verification_tuee": [(PROG, "    refus = verifier_la_provenance(racine, avant, None if adresse else source)",
                              '    refus = ""')],
}


def copier(racine):
    """Copie dans un dossier temporaire ce que les cas lisent ; rend son chemin.

    ① RÔLE — Ne jamais écrire dans le dépôt : le programme éprouvé écrit l'indice. ② CONTEXTE D'APPEL — `main`,
    `saboter`. ③ ENTRÉE — `racine`. ④ CONDITIONS D'ENTRÉE — Les chemins de A_COPIER existent (sinon OSError).
    ⑤ SORTIE — UNE valeur : le chemin du dossier. [rend: 1] ⑥ TRAITEMENT — copier dossiers et fichiers. ⑦ UNITÉ — —
    ⑧ POURQUOI — Les programmes du circuit écrivent tous (R-752). ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Écrit un dossier
    temporaire. ⑪ TERMINAISON — Rend la main ou lève. [sort: non]"""
    t = tempfile.mkdtemp(prefix="epreuve_indice_")
    for p in A_COPIER:
        src, dst = os.path.join(racine, p), os.path.join(t, p)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        (shutil.copytree if os.path.isdir(src) else shutil.copy2)(src, dst)
    return t


def jouer(racine):
    """Joue les cas A1 à A8 sur une copie ; rend le nombre d'échecs.

    ① RÔLE — Éprouver chaque propriété du lot INDICE. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `racine` : une COPIE
    (le programme y écrit). ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête. ⑤ SORTIE — UNE valeur : le nombre d'échecs
    (entier). [rend: 1] ⑥ TRAITEMENT — voir chaque cas. ⑦ UNITÉ — Points d'indice. ⑧ POURQUOI — R-731.
    ⑨ CE QUI CLOCHE — Les cas A2 à A7 réécrivent l'indice de la copie ; ils le remettent à la version d'origine
    avant chaque cas. ⑩ EFFET — Écrit dans la copie ; affiche. ⑪ TERMINAISON — Rend la main ou lève. [sort: non]"""
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import ALLONGER_L_INDICE_CAC40 as A
    import MODULE_QUAND_JOUER as Q
    import MODULE_JUGEMENT as J
    import MODULE_CONTROLE_2_DU_HASARD as C2
    echecs = []

    def ok(nom, cond, detail=""):
        print(("OK    " if cond else "ÉCHEC ") + nom + ("" if cond else f" — {detail}"))
        if not cond:
            echecs.append(nom)

    cible = os.path.join(racine, INDICE)
    allonge = open(cible, "rb").read()
    lignes = allonge.decode("utf-8").splitlines(keepends=True)
    n_origine = next(i for i, l in enumerate(lignes) if l.startswith(FIN_D_ORIGINE)) + 1
    origine = "".join(lignes[:n_origine]).encode("utf-8")
    fichier = {r["date"]: r for r in csv.DictReader(lignes)}

    # A1 (R-732, vraie donnée) : la lecture du programme, appliquée à la réponse de Yahoo du 24-10-2026, rend EXACTEMENT
    # la colonne yahoo du fichier d'origine — la preuve qu'on lit comme l'outil qui l'a écrit (A-1120).
    y24 = A.seances_de_yahoo(json.load(open(os.path.join(racine, BRUT_24_10), encoding="utf-8")), "2026-10-03")
    col = {d: float(r["yahoo"]) for d, r in fichier.items() if r["yahoo"] and d <= FIN_D_ORIGINE}
    ok("A1 lecture d'origine : réponse du 24-10 = colonne yahoo du fichier jusqu'au 02-10 (%d séances)" % len(col),
       y24 == col and len(col) > 6000, (len(y24), len(col), sorted(set(y24) ^ set(col))[:5]))

    registre = os.path.join(racine, PROVENANCE)
    registre_allonge = open(registre, "rb").read()      # le registre du dépôt : il décrit le fichier allongé
    empreinte = lambda o: hashlib.sha256(o).hexdigest()
    # le même registre, la ligne de l'indice ramenée à l'état d'origine (seule l'empreinte compte pour l'écriture)
    # (la colonne sha256 seule : l'empreinte figure aussi dans la preuve des trois fichiers gardés, A-1139 ②)
    tete = (INDICE.replace(os.sep, "/") + ",").encode()
    registre_origine = registre_allonge.replace(tete + empreinte(allonge).encode(), tete + empreinte(origine).encode())
    n0 = [r["sha256"] for r in csv.DictReader(registre_allonge.decode("utf-8").splitlines())
          if r["fichier"] == INDICE.replace(os.sep, "/")]
    ok("A0 le registre du dépôt inscrit l'indice allongé à son empreinte, une ligne",
       n0 == [empreinte(allonge)] and registre_origine != registre_allonge, (n0, empreinte(allonge)[:16]))

    def remettre(octets=origine, reg=None):
        open(cible, "wb").write(octets)
        open(registre, "wb").write(reg if reg is not None else (registre_origine if octets == origine
                                                                else registre_allonge))

    def lancer(maintenant=MIDI, brut=BRUT_28_11):
        return A.main([racine, "--brut", os.path.join(racine, brut)], maintenant=maintenant)

    # A2 : depuis le fichier d'origine, la réponse du 28-11 refait le fichier allongé à l'octet ; les octets d'avant
    # sont en tête, inchangés ; les lignes neuves commencent le 05-10-2026, colonne bnains vide.
    remettre()
    code = lancer()
    apres = open(cible, "rb").read()
    neuves = apres[len(origine):].decode("utf-8").splitlines()
    ok("A2 allongement refait à l'octet (%d lignes neuves), en-tête d'avant intact" % len(neuves),
       code == 0 and apres == allonge and apres.startswith(origine) and neuves and neuves[0].startswith("2026-10-05,,"),
       (code, len(apres), len(allonge)))
    # A9 (A-1139 ①) : le programme a réinscrit LUI-MÊME la ligne de l'indice — empreinte du fichier allongé,
    # producteur, dernière séance contenue, état précédent cité, réponse lue en `lu` — et K23 (la vraie fonction,
    # CONTROLER_L_HISTORIQUE_LONG.maillons_manquants) remonte la chaîne sans refus.
    import CONTROLER_L_HISTORIQUE_LONG as H
    lignes_reg = [r for r in csv.DictReader(open(registre, encoding="utf-8", newline=""))
                  if r["fichier"] == INDICE.replace(os.sep, "/")]
    l9 = lignes_reg[0] if len(lignes_reg) == 1 else {}
    k23 = H.maillons_manquants(racine, [INDICE.replace(os.sep, "/")])
    ok("A9 registre réinscrit par le programme : empreinte, producteur, dernière séance 2026-11-27, état d'avant, "
       "réponse lue ; K23 sans refus",
       len(lignes_reg) == 1 and l9["sha256"] == empreinte(allonge) and l9["produit_par"] == A.MOI
       and "DERNIÈRE SÉANCE CONTENUE : 2026-11-27" in l9["preuve"] and empreinte(origine) in l9["preuve"]
       and BRUT_28_11.replace(os.sep, "/") in l9["lu"].split(";") and k23 == [],
       (len(lignes_reg), l9.get("sha256", "")[:16], l9.get("produit_par"), k23[:2]))
    # A3 : relancé, rien à ajouter, rien ne change
    code = lancer()
    ok("A3 relance : rien à ajouter, fichier inchangé", code == 0 and open(cible, "rb").read() == allonge, code)
    # A4 : une séance déjà au fichier que Yahoo rend autrement → signalée, rien n'est écrit (A-231)
    brut = json.load(open(os.path.join(racine, BRUT_28_11), encoding="utf-8"))
    r = brut["chart"]["result"][0]
    jour = [datetime.datetime.fromtimestamp(t, datetime.timezone.utc).date().isoformat() for t in r["timestamp"]]
    faux = json.loads(json.dumps(brut))
    faux["chart"]["result"][0]["indicators"]["quote"][0]["close"][jour.index("2026-09-30")] += 5.0
    chemin_faux = os.path.join(racine, "faux.json")
    json.dump(faux, open(chemin_faux, "w", encoding="utf-8"))
    remettre()
    code = lancer(brut="faux.json")
    ok("A4 désaccord le 2026-09-30 (+5 points chez Yahoo) → code 3, fichier d'origine intact",
       code == 3 and open(cible, "rb").read() == origine, code)
    # A5 : un trou dans la période du fichier (le 2026-09-15 retiré) → code 3, rien n'est écrit
    troue = origine.replace(b"2026-09-15,,%s\n" % fichier["2026-09-15"]["yahoo"].encode(), b"")
    remettre(troue)
    code = lancer()
    ok("A5 trou le 2026-09-15 → code 3, rien n'est écrit", troue != origine and code == 3
       and open(cible, "rb").read() == troue, code)
    # A6 : une clôture d'ABC qui s'écarte de plus de 0,1 % → code 3, rien n'est écrit
    q = os.path.join(racine, "donnees", "indice_cac40_quotidien.csv")
    q_avant = open(q, "rb").read()
    lq = q_avant.decode("utf-8").splitlines(keepends=True)
    lq = [l if not l.startswith("2026-10-20,") else "2026-10-20,%.2f,abc\n" % (float(l.split(",")[1]) * 1.01)
          for l in lq]
    open(q, "w", encoding="utf-8").write("".join(lq))
    remettre()
    code = lancer()
    ok("A6 ABC à +1 % le 2026-10-20 → code 3, rien n'est écrit", code == 3 and open(cible, "rb").read() == origine,
       code)
    open(q, "wb").write(q_avant)
    # A7 : la séance du jour n'est jamais prise (cours provisoire) : le 27-11-2026 à midi, la dernière ajoutée est le 26
    remettre()
    code = lancer(maintenant=datetime.datetime(2026, 11, 27, 12, 0, tzinfo=ZoneInfo("Europe/Paris")))
    der = open(cible, "rb").read().decode("utf-8").splitlines()[-1]
    ok("A7 le 27-11 à midi : dernière séance ajoutée le 26-11", code == 0 and der.startswith("2026-11-26,"), (code, der))
    # A10 (A-1139) : une réponse --brut que le registre n'inscrit pas comme téléchargement → code 2, rien n'est écrit
    copie = os.path.join(os.path.dirname(BRUT_28_11), "COPIE_NON_INSCRITE.json")
    shutil.copy2(os.path.join(racine, BRUT_28_11), os.path.join(racine, copie))
    remettre()
    code = lancer(brut=copie)
    ok("A10 réponse non inscrite au registre → code 2, indice et registre intacts",
       code == 2 and open(cible, "rb").read() == origine and open(registre, "rb").read() == registre_origine, code)
    os.remove(os.path.join(racine, copie))
    # A11 (A-1139) : l'état présent de l'indice n'est pas celui que le registre inscrit → code 2, rien n'est écrit
    remettre(origine, reg=registre_allonge)
    code = lancer()
    ok("A11 état d'avant non inscrit au registre → code 2, indice et registre intacts",
       code == 2 and open(cible, "rb").read() == origine and open(registre, "rb").read() == registre_allonge, code)
    remettre(allonge)

    # A8 (l'épreuve demandée, sur le découpage RÉEL du fichier allongé) : une fiche fictive dont chaque signal tombe une
    # séance du 2026-10-05 au 2026-11-11 ; le contrôle 2 ne rend plus INCONNU pour jour absent.
    dec = Q.decoupage_par_defaut(racine)
    # les séances viennent de la RÉPONSE de Yahoo (jamais du fichier éprouvé : un jour retiré du fichier disparaîtrait
    # aussi des signaux, et le cas resterait vert — sabotage S6)
    y28 = A.seances_de_yahoo(brut, "2026-11-28")
    seances = sorted(d for d in y28 if "2026-10-05" <= d <= "2026-11-11")
    sortie = {"motif": "OBJECTIF", "date_sortie": "2026-11-20"}
    ops = [dict(sortie, valeur="A", date_signal=d, net=(50.0 if i % 2 == 0 else -20.0)) for i, d in enumerate(seances)]
    # RECALÉ LE 28-12-2026 (A-1668) : la comparaison à météo égale lit des cours, inventés ici (A monte, B oscille), et le prix de vente
    cours = {v: [{"date": d, "open": 100.0 + i * p_, "close": 100.0 + i * p_ + (0.5 if i % 2 else -0.3)}
                 for i, d in enumerate(x for x in sorted(y28) if x >= "2026-09-01")] for v, p_ in (("A", 0.2), ("B", 0.0))}
    fin_a = {b["date"]: b["close"] for b in cours["A"]}[sortie["date_sortie"]]
    ops = [dict(o, px=fin_a) for o in ops]
    h = J.etalon_hasard(ops, cours, ["A", "B"], None, None, None, None, mode="meme_type", n_tirages=20, graine=1,
                        entree=lambda v, j: dict(sortie, net=10.0), admis=lambda v, j: True, periode=None,
                        decoupage=dec)
    # part « 70 » avec une largeur donnée, comme R13 de la réunion I1 : en « 30 » sans table de R-505, le contrôle
    # s'arrête AVANT la vérification d'A-1118 (seuil absent) et le cas ne prouverait rien.
    res = C2.controle_2(ops, h, "70", largeur=0.2)
    ok("A8 contrôle 2, %d signaux fictifs du 05-10 au 11-11-2026 : aucun jour absent, pas d'INCONNU A-1118"
       % len(ops), len(ops) >= 27 and h.get("signaux_absents_du_decoupage") == [] and res["etat"] in ("PASSE", "BLOQUE")
       and res["operations_absentes_du_decoupage"] == 0 and "A-1118" not in res["raison"],
       (len(ops), h.get("signaux_absents_du_decoupage"), res["etat"], res["raison"][:120]))
    print(f"      (A8 : état {res['etat']} — {res['raison'][:140]})")
    return len(echecs)


def saboter(racine):
    """Rejoue les épreuves sur une copie faussée, sabotage par sabotage ; rend le nombre de sabotages qui ne mordent pas.

    ① RÔLE — Montrer que chaque cas rougit quand on retire ce qu'il teste. ② CONTEXTE D'APPEL — `main` (--saboter).
    ③ ENTRÉE — `racine`. ④ CONDITIONS D'ENTRÉE — Chaque texte visé existe une fois (sinon code 2, R-734).
    ⑤ SORTIE — UNE valeur : le nombre de sabotages restés verts, ou None si une cible manque. [rend: 1]
    ⑥ TRAITEMENT — Pour chaque sabotage : copie, remplacement (ou retrait d'une date de l'indice allongé), relance de ce
    fichier sur la copie, rouge exigé. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — S6 retire la date de la COPIE
    de l'indice : A2 rougit aussi (le fichier n'est plus celui que l'allongement refait) ; c'est A8 qui est visé, et
    son rouge est exigé par le texte de la sortie. ⑩ EFFET — Dossiers temporaires, effacés ; affiche.
    ⑪ TERMINAISON — Chaque relance bornée à 600 s. [sort: non]"""
    verts = 0
    for nom, gestes in SABOTAGES.items():
        t = copier(racine)
        try:
            if isinstance(gestes, str):
                p = os.path.join(t, INDICE)
                l = [x for x in open(p, encoding="utf-8").readlines() if not x.startswith("2026-10-20,")]
                open(p, "w", encoding="utf-8").writelines(l)
                attendu = "ÉCHEC A8"
            else:
                attendu = "ÉCHEC "
                for f, avant, apres in gestes:
                    p = os.path.join(t, f)
                    texte = open(p, encoding="utf-8").read()
                    if texte.count(avant) != 1:
                        print(f"CIBLE INTROUVABLE {nom} : {avant[:60]!r} ({texte.count(avant)} fois)")
                        return None
                    open(p, "w", encoding="utf-8").write(texte.replace(avant, apres))
            r = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), t], capture_output=True, text=True,
                               timeout=600)
            mord = r.returncode != 0 and attendu in r.stdout
            rouges = [x for x in r.stdout.splitlines() if x.startswith("ÉCHEC")]
            print(("MORD  " if mord else "VERT  ") + nom + " : " + "; ".join(x[:70] for x in rouges))
            verts += 0 if mord else 1
        finally:
            shutil.rmtree(t, ignore_errors=True)
    return verts


def main(argv):
    """Point d'entrée ; rend le code de sortie.

    ① RÔLE — Lancer les cas, puis les sabotages. ② CONTEXTE D'APPEL — La ligne de commande. ③ ENTRÉE — `argv` :
    la racine, puis « --saboter » éventuellement. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2 (voir
    l'en-tête). [rend: 1] ⑥ TRAITEMENT — copier, jouer, effacer ; saboter si demandé. ⑦ UNITÉ — —. ⑧ POURQUOI — R-734 :
    un contrôle qui n'a pas pu tourner ne rend jamais 0. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Affiche. ⑪ TERMINAISON — Rend
    la main. [sort: oui]"""
    if not argv or not os.path.isdir(argv[0]):
        print("USAGE : EPREUVES_DE_L_ALLONGEMENT_DE_L_INDICE_Sam_28-11-2026.py <racine> [--saboter]")
        return 2
    t = copier(argv[0])
    try:
        echecs = jouer(t)
    except Exception as e:  # noqa: BLE001 — R-734 : un contrôle qui n'a pas tourné rend 2, jamais 0
        print(f"ARRÊT — le contrôle n'a pas pu tourner : {type(e).__name__} : {e}")
        return 2
    finally:
        shutil.rmtree(t, ignore_errors=True)
    print(f"{echecs} échec(s)")
    if "--saboter" in argv[1:]:
        verts = saboter(argv[0])
        if verts is None:
            return 2
        print(f"{verts} sabotage(s) restés verts sur {len(SABOTAGES)}")
        return 1 if (echecs or verts) else 0
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
