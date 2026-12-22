#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EPREUVES_DE_LA_COUPURE_A_LA_FRONTIERE_Mer_02-12-2026.py — Mer 02-12-2026 (Paris)
EN ESSAI · épreuve · Rôle : prouver qu'aucune position rangée dans les 70 % ne se revend sur la frontière 70/30 ou
après, quel que soit l'horizon (A-1144, lot COUPURE du plan R505), et qu'aucune position d'une fenêtre glissante ne se
revend sur la première séance de la fenêtre suivante. Simulation uniquement : aucun ordre réel.

USAGE
    python3 -B tests/EPREUVES_DE_LA_COUPURE_A_LA_FRONTIERE_Mer_02-12-2026.py <copie_sans_.git> [--sans-sabotages]
    Rien n'est écrit dans la copie : les sabotages vivent dans un dossier temporaire, effacé à la fin.

LE SENS EN TÊTE — Banc B2 du plan R505 (02-12-2026, passage GitHub 46905037473, tranches T0 et T1) : 4 idées sur 240
tombaient sur « entrée ou sortie hors des séances de la période jugée ». Cause prouvée le 02-12-2026 : la bande retirée
de la coupure (le plus grand de 21 séances et de l'horizon) se range sur la date du SIGNAL ; l'achat se fait le
lendemain (R-601), la vente à l'horizon h séances après l'achat ; dès que h ≥ 21, un signal posé h + 1 séances avant
la frontière passe la bande et se revend SUR la frontière (monde fictif du banc : achat 1987-12-08, vente 1988-01-19 =
la frontière). Réparation : `MODULE_JUGEMENT.deborde`, une propriété, appliquée par `coupure_70_30` et
`fenetres_glissantes`. Cette épreuve repose sur des cours FICTIFS (cas E1 à E3, E5, E6) et sur une VRAIE ligne (R-732,
cas E4) : la fiche réelle C5-EI-PARAMS (horizon 30, +5 % / −2 %, période 2024-04-29 -> 2026-03-11) jouée sur les
vrais cours du fichier maître 2024-2026, un achat à chaque séance de chaque valeur — aucune stratégie n'est créée ni
jugée, aucun cours de 2000-2023 n'est lu.

① RÔLE — Jouer les cas E1 à E7 (E7 : COUP-5, réunion 2 du 02-12-2026) sur les programmes de la copie, puis chaque SABOTAGE sur un dossier de programmes où
  seul MODULE_JUGEMENT est faussé : chacun doit faire tomber au moins un cas.
② CONTEXTE D'APPEL — À la main ; épreuve courte du lot COUPURE.
③ ENTRÉE — La copie (sans .git) ; `--sans-sabotages` ; `--interne <programmes> <racine>` est l'appel de soi-même.
④ CONDITIONS D'ENTRÉE — La copie porte programmes/ et donnees/ (cours_maitre.csv, cac40_strategies.csv).
⑤ SORTIE — Le code de sortie : 0 si tous les cas tiennent ET si chaque sabotage fait tomber un cas ; 1 sinon ;
  2 si l'épreuve n'a pas pu tourner (R-734).
⑥ TRAITEMENT — ① les cas, dans un processus neuf (`--interne`) · ② pour chaque sabotage : un dossier de programmes en
  liens durs, MODULE_JUGEMENT recopié faussé, les cas rejoués dans un processus neuf · ③ verdict.
⑦ UNITÉ — Séances, dates AAAA-MM-JJ.
⑧ POURQUOI — Une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration (instructions §7). Le
  sabotage S5 rejoue la réparation « par un cas » (bande de h + 1, sans purge) : E1 la fait tomber parce qu'il attend
  la bande de la loi, et E2 (une séance sans cours, horizon 20) la fait tomber QUELLE QUE SOIT la largeur — c'est
  pourquoi la réparation est une propriété.
⑨ CE QUI CLOCHE — ① Le cas E4 lit le fichier maître avec le module csv, pas par le lecteur unique des cours
  (`JUGE_DES_STRATEGIES.lire_par_le_lecteur`) : il ne sert qu'à fournir de vraies séances à `MODULE_POSITIONS.vendre`.
  ② E4 achète à CHAQUE séance de chaque valeur, pas sur le signal de la fiche : c'est la mécanique de vente qui est
  éprouvée, pas la stratégie. ③ Le banc B2 (travail-r505-B2) n'est pas joué ici : il n'est pas sur main.
⑩ EFFET — Écrit et efface un dossier temporaire ; lance des sous-processus.
⑪ TERMINAISON — Sort lui-même ; chaque sous-processus borné à 600 s. Un de mes appels peut-il ne pas revenir ? Non.
"""
import csv
import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile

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

# LA COPIE DE CERTIFICATION (cause 01 a, superviseur R-759 du 09-12-2026) : cette épreuve ne tourne que sur une copie
# SANS .git ; elle le DÉCLARE ici, et programmes/CERTIFIER_LA_VERSION.py (`copie_declaree`) la joue sur une copie
# sans .git, vérifiée. Sans cette ligne, elle recevait la copie commune et s'arrêtait (« porte .git »).
COPIE_DE_CERTIFICATION = "sans_git"

# LES SABOTAGES — (nom, ce qu'il fausse, ancre, remplacement), tous dans programmes/MODULE_JUGEMENT.py
SABOTAGES = [
    ("S1", "la purge à la frontière retirée",
     "purgees = [o for o in avant if deborde(o, cal[i_frontiere])]", "purgees = []"),
    ("S2", "`deborde` laisse passer une vente SUR la limite",
     "return bool(sortie) and not sortie < limite", "return bool(sortie) and sortie > limite"),
    ("S3", "les fenêtres sans la propriété",
     "dedans = [o for o in dedans if not deborde(o, cal[i_fin])]", "dedans = dedans"),
    ("S4", "purge trop large (au début de la bande)",
     "purgees = [o for o in avant if deborde(o, cal[i_frontiere])]",
     "purgees = [o for o in avant if deborde(o, cal[max(i_frontiere - embargo_seances, 0)])]"),
    ("S5", "réparation par un cas : bande de h + 1, sans purge",
     "purgees = [o for o in avant if deborde(o, cal[i_frontiere])]",
     "purgees = []"),
    # Réunion 2 (COUP-5) : la largeur des fenêtres réécrite en dur ; puis « aucune » qui retombe dans int(horizon)
    ("S6", "fenêtres : 21 remis en dur (R-708)",
     "embargo = EMBARGO_PUBLIE_SEANCES if aucune else max(EMBARGO_PUBLIE_SEANCES, int(horizon or 0))",
     "embargo = EMBARGO_PUBLIE_SEANCES if aucune else max(21, int(horizon or 0))"),
    ("S7", "fenêtres : « aucune » passée à int() (TypeError, COUP-5)",
     "embargo = EMBARGO_PUBLIE_SEANCES if aucune else max(EMBARGO_PUBLIE_SEANCES, int(horizon or 0))",
     "embargo = max(EMBARGO_PUBLIE_SEANCES, int(horizon or 0))"),
]
# S5 change AUSSI la largeur : second remplacement, appliqué dans le même fichier
S5_LARGEUR = ("embargo_seances = EMBARGO_PUBLIE_SEANCES if aucune else max(EMBARGO_PUBLIE_SEANCES, int(horizon or 0))",
              "embargo_seances = EMBARGO_PUBLIE_SEANCES if aucune else max(EMBARGO_PUBLIE_SEANCES, int(horizon or 0) + 1)")


def calendrier_fictif(n, debut=datetime.date(1987, 1, 2)):
    """Rend n dates de jours ouvrés AAAA-MM-JJ. [rend: 1] ① des séances fictives · ② les cas · ③ `n`, `debut` · ④ n > 0
    · ⑤ UNE liste · ⑥ jours du lundi au vendredi · ⑦ dates · ⑧ cours fictifs (préambule du plan R505, §4) · ⑨ — ·
    ⑩ — · ⑪ rend la main. [sort: non]"""
    cal, d = [], debut
    while len(cal) < n:
        if d.weekday() < 5:
            cal.append(d.isoformat())
        d += datetime.timedelta(days=1)
    return cal


def plate(cal, sauf=()):
    """Rend une série plate à 100 € sur `cal`, sans les dates de `sauf`. [rend: 1] ① une valeur fictive · ② les cas ·
    ③ `cal`, `sauf` · ④ — · ⑤ UNE liste de séances · ⑥ — · ⑦ euros · ⑧ un cours plat n'atteint ni objectif ni stop :
    la vente tombe à l'horizon · ⑨ — · ⑩ — · ⑪ rend la main. [sort: non]"""
    return [{"date": x, "open": 100.0, "high": 100.0, "low": 100.0, "close": 100.0, "volume": 1}
            for x in cal if x not in sauf]


def cas(prog, racine):
    """Joue E1 à E7 ; rend la liste (nom, vrai/faux, détail). [rend: 1] ① les cas · ② `interne` · ③ `prog` (dossier
    des programmes), `racine` (données) · ④ — · ⑤ UNE liste · ⑥ voir le nom de chaque cas · ⑦ séances · ⑧ en-tête ·
    ⑨ — · ⑩ aucun · ⑪ rend la main ; une erreur d'un cas le rend faux. [sort: non]"""
    sys.path.insert(0, prog)
    import MODULE_JUGEMENT as J
    import MODULE_POSITIONS as MP
    import MODULE_COURBE_DU_COMPTE as CC
    import COMMUN
    r = []

    def faire(nom, f):
        try:
            ok, detail = f()
        except Exception as e:
            ok, detail = False, "%s: %s" % (type(e).__name__, e)
        r.append((nom, bool(ok), detail))

    cal = calendrier_fictif(200)
    fr = J.frontiere_de_la_fiche({}, cal, None)
    i_f = cal.index(fr)

    def op_de_bord(h, serie=None):
        # le DERNIER signal que la bande range dans les 70 %, joué par la vraie mécanique de vente
        emb = J.coupure_70_30([], cal, horizon=h, frontiere=fr)["embargo_seances"]
        s = i_f - emb - 1
        serie = serie or plate(cal)
        j = next(k for k, b in enumerate(serie) if b["date"] == cal[s + 1])
        v = MP.vendre(serie, j, {"tp": 0.03, "sl": 0.03, "horizon": h}, "vendre", seances=cal)
        return {"date_signal": cal[s], "date_entree": cal[s + 1], "date_sortie": v["date_sortie"], "net": 0.0}

    # E1 — horizons 21, 30, 40 : l'achat de bord se revend sur la frontière → purgé, la courbe des 70 % se fabrique ;
    # horizons 5 et 20 : l'achat de bord se revend avant → GARDÉ (rien ne change pour un horizon de 20 au plus)
    for h, garde in ((5, True), (20, True), (21, False), (30, False), (40, False)):
        def e1(h=h, garde=garde):
            o = op_de_bord(h)
            c = J.coupure_70_30([o], cal, horizon=h, frontiere=fr)
            CC.courbe_du_compte([o] if c["n_70"] else [], cal[:i_f], None)
            attendu = (1, 0) if garde else (0, 1)
            return (c["n_70"], c["n_purgees"]) == attendu, "sortie %s frontière %s (n_70, n_purgees) = %r attendu %r" % (
                o["date_sortie"], fr, (c["n_70"], c["n_purgees"]), attendu)
        faire("E1-h%d" % h, e1)

    # E2 — UNE SÉANCE SANS COURS : horizon 20, la valeur ne cote pas le jour de l'échéance (veille de la frontière) ;
    # `vendre` la revend à l'ouverture de la séance suivante = la frontière → purgée
    def e2():
        serie = plate(cal, sauf={cal[i_f - 1]})
        o = op_de_bord(20, serie)
        c = J.coupure_70_30([o], cal, horizon=20, frontiere=fr)
        return (o["date_sortie"] == fr and c["n_70"] == 0 and c["n_purgees"] == 1,
                "sortie %s (frontière %s) n_70=%s n_purgees=%s" % (o["date_sortie"], fr, c["n_70"], c["n_purgees"]))
    faire("E2-seance-sans-cours", e2)

    # E3 — LES FENÊTRES : 3 fenêtres de 66 séances ; l'achat de bord de la 1re fenêtre (horizon 30) se revend sur la
    # 1re séance de la 2e → hors de la 1re, compté dans les écartées ; à l'horizon 20, gardé
    def e3():
        c3 = calendrier_fictif(198)
        out = []
        for h, n_attendu in ((30, 0), (20, 1)):
            emb = max(21, h)
            s = 66 - emb - 1
            v = MP.vendre(plate(c3), s + 1, {"tp": 0.03, "sl": 0.03, "horizon": h}, "vendre", seances=c3)
            o = {"date_signal": c3[s], "date_sortie": v["date_sortie"], "net": 1.0}
            f = J.fenetres_glissantes([o], c3, n=3, horizon=h)
            out.append((h, v["date_sortie"], c3[66], f["fenetres"][0]["n"], f["n_ecartees_embargo"], n_attendu))
        ok = all(x[3] == x[5] and x[4] == 1 - x[5] for x in out)
        return ok, "(h, sortie, 1re séance de la fenêtre 2, n fenêtre 1, écartées, attendu) = %r" % out
    faire("E3-fenetres", e3)

    # E4 — LA VRAIE LIGNE (R-732) : fiche C5-EI-PARAMS du registre, vrais cours 2024-2026 ; chaque achat possible
    # dans la zone de bord ; oracle INDÉPENDANT (par rang, sans `deborde`) ; puis la courbe des 70 % se fabrique.
    # E4 garde l'objectif et le stop de la fiche (mesuré le 02-12-2026 : aucun achat de bord n'atteint l'horizon, la
    # réparation ne change rien à cette fiche) ; E4b les écarte à 50 % pour que l'horizon soit atteint et que la
    # purge doive mordre (purgées > 0 exigé).
    def e4(ecart=None):
        fiche = next(x for x in csv.DictReader(open(os.path.join(racine, *REGISTRE_DES_STRATEGIES.split("/")),
                                                    encoding="utf-8")) if x["id"] == "C5-EI-PARAMS")
        h = int(fiche["horizon"])
        tp = abs(float(fiche["tp"].strip("%+"))) / 100
        sl = abs(float(fiche["sl"].strip("%+-"))) / 100
        if ecart is not None:
            tp = sl = ecart
        b0, b1 = [x.strip() for x in fiche["periode"].split("->")]
        series = {}
        for l in csv.DictReader(open(os.path.join(racine, "donnees", "cours_maitre.csv"), encoding="utf-8")):
            series.setdefault(l["valeur"], {})[l["date"]] = {"date": l["date"], "open": float(l["open"]),
                                                             "high": float(l["high"]), "low": float(l["low"]),
                                                             "close": float(l["close"]), "volume": 0}
        if min(d for s_ in series.values() for d in s_) < "2024-01-01":
            return False, "le maître porte des cours avant 2024 : E4 ne lit pas 2000-2023"
        tout = sorted({d for s_ in series.values() for d in s_})
        calb = [d for d in tout if b0 <= d <= b1]
        frb = J.frontiere_de_la_fiche(fiche, calb, (b0, b1))
        ib = calb.index(frb)
        emb = J.coupure_70_30([], calb, horizon=h, frontiere=frb)["embargo_seances"]
        ops, purgees_oracle = [], 0
        for v, s_ in sorted(series.items()):
            serie = [s_[d] for d in sorted(s_)]
            for j, b in enumerate(serie):
                if b["date"] not in calb or not (ib - emb - 6 <= calb.index(b["date"]) <= ib - emb):
                    continue
                vente = MP.vendre(serie, j, {"tp": tp, "sl": sl, "horizon": h}, "vendre", seances=tout)
                if vente is None:
                    continue
                o = {"date_signal": calb[calb.index(b["date"]) - 1], "date_entree": b["date"],
                     "date_sortie": vente["date_sortie"], "net": 0.0}
                ops.append(o)
                if calb.index(o["date_signal"]) < ib - emb and o["date_sortie"] >= frb:
                    purgees_oracle += 1
        c = J.coupure_70_30(ops, calb, horizon=h, frontiere=frb)
        o70 = [o for o in ops if calb.index(o["date_signal"]) < ib - emb and o["date_sortie"] < frb]
        CC.courbe_du_compte(o70, calb[:ib], None)
        ok = (ecart is None or purgees_oracle > 0) and c["n_purgees"] == purgees_oracle and c["n_70"] == len(o70)
        return ok, "%s (objectif %.2f, stop %.2f) h=%d frontière %s bande %d : %d achats de bord, purgées %d (oracle %d), n_70 %d (oracle %d)" % (
            fiche["id"], tp, sl, h, frb, emb, len(ops), c["n_purgees"], purgees_oracle, c["n_70"], len(o70))
    faire("E4-vraie-ligne-C5-EI-PARAMS", e4)
    faire("E4b-vraie-ligne-horizon-atteint", lambda: e4(0.50))

    # E5 — « SANS DÉLAI » INCHANGÉ (A-1106) : refermée avant la bande gardée, refermée dans la bande purgée
    def e5():
        a = COMMUN.HORIZON_AUCUNE
        ok_ = {"date_signal": cal[10], "date_sortie": cal[20], "net": 1.0, "motif": "TP"}
        dans = {"date_signal": cal[11], "date_sortie": cal[i_f - 5], "net": 1.0, "motif": "TP"}
        c = J.coupure_70_30([ok_, dans], cal, horizon=a, frontiere=fr)
        return (c["n_70"], c["n_purgees"], c["embargo_seances"]) == (1, 1, 21), \
            "(n_70, n_purgees, bande) = %r" % ((c["n_70"], c["n_purgees"], c["embargo_seances"]),)
    faire("E5-sans-delai-inchange", e5)

    # E6 — UNE OPÉRATION SANS DATE DE SORTIE reste rangée par son signal (⑨ de `deborde`, comportement déclaré)
    def e6():
        c = J.coupure_70_30([{"date_signal": cal[0], "net": 1.0}], cal, horizon=30, frontiere=fr)
        return (c["n_70"], c["n_purgees"]) == (1, 0), "(n_70, n_purgees) = %r" % ((c["n_70"], c["n_purgees"]),)
    faire("E6-sans-date-de-sortie", e6)

    # E7 — COUP-5 (RELU Cowork de COUPURE, 02-12-2026 17h57), réparé à la réunion 2 : ① horizon « aucune » : les trois
    # fenêtres se mesurent (plus de TypeError, que le juge affichait « TROIS FENETRES non mesurees »), bande de la loi
    # `bande_retiree_sans_delai` (A-1106 : la largeur publiée, la purge tient la durée) · ② la largeur publiée est LUE
    # dans EMBARGO_PUBLIE_SEANCES, jamais recopiée (R-708 : deux écritures d'une même chose divergent toujours) — portée
    # à 30 le temps du cas, un horizon de 5 doit donner une bande de 30, aux fenêtres comme à la coupure.
    def e7():
        a = COMMUN.HORIZON_AUCUNE
        ops = [{"date_signal": cal[10], "date_sortie": cal[20], "net": 1.0, "motif": "TP"},
               {"date_signal": cal[50], "date_sortie": cal[70], "net": 1.0, "motif": "TP"}]
        f = J.fenetres_glissantes(ops, cal, n=3, horizon=a)
        aucune_ok = len(f.get("fenetres", [])) == 3 and f["embargo_seances"] == J.EMBARGO_PUBLIE_SEANCES
        garde = J.EMBARGO_PUBLIE_SEANCES
        try:
            J.EMBARGO_PUBLIE_SEANCES = 30
            b_f = J.fenetres_glissantes(ops, cal, n=3, horizon=5)["embargo_seances"]
            b_c = J.coupure_70_30(ops, cal, horizon=5, frontiere=fr)["embargo_seances"]
        finally:
            J.EMBARGO_PUBLIE_SEANCES = garde
        return aucune_ok and (b_f, b_c) == (30, 30), "aucune : %d fenêtre(s), bande %s ; publiée portée à 30, " \
            "horizon 5 : bande fenêtres %s, coupure %s (attendu 30, 30)" % (
                len(f.get("fenetres", [])), f.get("embargo_seances"), b_f, b_c)
    faire("E7-fenetres-sans-delai-et-bande-publiee", e7)
    return r


def interne(prog, racine):
    """Joue les cas et les écrit en JSON. [rend: rien] ① · ② `main` (sous-processus) · ③ `prog`, `racine` · ④ — ·
    ⑤ — · ⑥ `cas` · ⑦ — · ⑧ un processus neuf par dossier de programmes : les modules faussés ne se mêlent jamais aux
    vrais · ⑨ — · ⑩ affiche · ⑪ rend la main. [sort: non]"""
    try:
        r = cas(prog, racine)
    except Exception as e:
        r = [("interrompu", False, "%s: %s" % (type(e).__name__, e))]
    print("@@RESULTATS@@" + json.dumps(r, ensure_ascii=False, default=str))


def jouer(prog, racine):
    """Lance `interne` dans un processus neuf. [rend: 1] ① · ② `main` · ③ `prog`, `racine` · ④ — · ⑤ UNE liste ·
    ⑥ sous-processus borné · ⑦ — · ⑧ — · ⑨ une sortie illisible rend un cas faux · ⑩ lance · ⑪ délai 600 s.
    [sort: non]"""
    p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--interne", prog, racine],
                       capture_output=True, text=True, timeout=600)
    for l in p.stdout.splitlines():
        if l.startswith("@@RESULTATS@@"):
            return [tuple(x) for x in json.loads(l[len("@@RESULTATS@@"):])]
    return [("sortie illisible", False, (p.stdout + p.stderr)[-400:])]


def main(argv):
    """Verdict. [rend: rien] ① · ② le bas du fichier · ③ `argv` · ④ — · ⑤ sort avec 0, 1 ou 2 · ⑥ cas vrais, puis un
    jeu par sabotage · ⑦ — · ⑧ instructions §7 · ⑨ — · ⑩ dossier temporaire effacé · ⑪ sort. [sort: oui]"""
    if argv[1:2] == ["--interne"]:
        interne(argv[2], argv[3])
        return 0
    opts = [a for a in argv[1:] if a.startswith("--")]
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--sans-sabotages"}:
        print(__doc__.split("LE SENS")[0])
        return 2
    source = os.path.abspath(pos[0])
    if os.path.lexists(os.path.join(source, ".git")):
        print("❌ IMPOSSIBLE — %s porte .git : l'épreuve ne tourne que sur une copie" % source)
        return 2
    travail = tempfile.mkdtemp(prefix="coupure_frontiere_")
    rouge = False
    try:
        for nom, ok, detail in jouer(os.path.join(source, "programmes"), source):
            rouge |= not ok
            print("%s %s : %s" % ("✅" if ok else "❌", nom, str(detail)[:300]))
        if rouge or "--sans-sabotages" in opts:
            return 1 if rouge else 0
        cible = os.path.join(source, "programmes", "MODULE_JUGEMENT.py")
        texte = open(cible, encoding="utf-8").read()
        for nom, quoi, avant, apres in SABOTAGES:
            remplacements = [(avant, apres)] + ([S5_LARGEUR] if nom == "S5" else [])
            faux = texte
            for a, b in remplacements:
                if faux.count(a) != 1:
                    print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois" % (nom, faux.count(a)))
                    return 2
                faux = faux.replace(a, b)
            prog = os.path.join(travail, nom)

            def lier(a, b):
                try:
                    os.link(a, b)
                except OSError:
                    shutil.copy2(a, b)
            shutil.copytree(os.path.join(source, "programmes"), prog, symlinks=True, copy_function=lier)
            os.remove(os.path.join(prog, "MODULE_JUGEMENT.py"))
            open(os.path.join(prog, "MODULE_JUGEMENT.py"), "w", encoding="utf-8").write(faux)
            tombes = [n for n, ok, _ in jouer(prog, source) if not ok]
            rouge |= not tombes
            print("%s %s %s → %s" % ("✅" if tombes else "❌", nom, quoi,
                                     "tombe(nt) : " + " · ".join(tombes) if tombes else "AUCUN CAS NE TOMBE"))
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
