#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EPREUVES_DE_LA_PORTE_0_A_TROIS_VALEURS_Mer_02-12-2026.py — Mer 02-12-2026 (Paris)
EN ESSAI · épreuve · Rôle : prouver qu'une fiche du registre à période illisible est refusée SEULE, avec son motif, et
que les autres fiches passent la porte 0 du juge normalement (défaut E1-D1, lot E1FIX du plan R505 ; A-923, A-1077).
Simulation uniquement : aucun ordre réel.

USAGE
    python3 -B tests/EPREUVES_DE_LA_PORTE_0_A_TROIS_VALEURS_Mer_02-12-2026.py <copie_sans_.git> [--sans-sabotages]
    Rien n'est écrit dans la copie : tout va dans un dossier temporaire, effacé à la fin.

LE SENS EN TÊTE — L'épreuve E1 (02-12-2026, 02h40, sortie /tmp/e1_sorties/cent_essai1.txt) a mesuré qu'UNE fiche du
registre dont la période vaut « banane » (ou une période inversée, ou une date inexistante) faisait lever le juge pour
TOUTES les fiches : `porte_0` rendait DEUX valeurs sur ce chemin, ses appelants en déballent TROIS (« ValueError: not
enough values to unpack (expected 3, got 2) »), et JOUER_LES_VERSIONS en tirait « CALIBRAGE PAR LE JUGE SEUL : ÉCHEC ».
Cette épreuve repose sur une VRAIE ligne (R-732) : la fiche C5-EI-PARAMS du registre, dont seule la période est faussée.
Le juge n'est lancé que JUSQU'À SA PORTE 0 et arrêté dès la ligne « … peuvent passer devant le juge des stratégies » :
aucune stratégie n'est jouée (préambule du plan R505, §4 : aucun regard sur 2000-2023).

① RÔLE — Jouer trois cas sur une racine, puis chaque SABOTAGE sur une racine de liens où un seul programme est faussé :
  chaque sabotage doit faire tomber au moins un cas.
  · P1 PORTE : sur chaque fiche du registre, telle quelle puis avec chacune des trois périodes fausses du cas E1,
    `porte_0` rend TROIS valeurs, des bornes si la fiche passe et `None` sinon ; une période fausse donne non, son motif EN TÊTE des manques, puis exactement les
    manques que la même fiche aurait avec une période juste, et des bornes `None`.
  · P2 JUGE : le juge lancé (`main`) sur le registre réel augmenté de la fiche E1FIX-BANANE (C5-EI-PARAMS, période
    « banane ») ne lève pas, refuse E1FIX-BANANE en nommant « periode illisible », et laisse passer exactement les
    fiches qui passent sans elle.
  · P3 APPELANTS : dans programmes/, chaque appel à `porte_0` dont le résultat est déballé l'est en TROIS noms, et
    chaque indice lu sur son résultat est 0, 1 ou 2 (relevé par l'arbre syntaxique, jamais par une liste de noms).
② CONTEXTE D'APPEL — À la main (lot E1FIX) ; sur GitHub par le circuit des épreuves si le Chat l'y inscrit.
③ ENTRÉE — La copie (sans .git) ; `--sans-sabotages` ; `--interne <racine>` est l'appel de soi-même (cas P1 et P3).
④ CONDITIONS D'ENTRÉE — La copie porte programmes/, donnees/ (registre des stratégies, cours, référentiel),
  gouvernance/, temoins/ et emp.py : ce qu'il faut au juge pour atteindre sa porte 0.
⑤ SORTIE — Le code de sortie : 0 si les trois cas tiennent ET si chaque sabotage fait tomber un cas ; 1 sinon ; 2 si
  l'épreuve n'a pas pu tourner (R-734). Une ligne affichée par cas et par sabotage.
⑥ TRAITEMENT — ① cas sur la copie · ② pour chaque sabotage : racine de liens durs, programme visé recopié faussé, cas
  rejoués · ③ verdict.
⑦ UNITÉ — Nombres de valeurs rendues, de fiches.
⑧ POURQUOI — Une porte existe pour refuser une fiche SANS arrêter le travail ; une épreuve qui reste verte quand on
  retire ce qu'elle teste est une décoration (instructions §7).
⑨ CE QUI CLOCHE — ① Le juge est arrêté à sa porte : le calibrage et le jeu des fiches qui passent ne sont pas joués ici
  (ils le sont par l'épreuve E1 des centaines, sur GitHub). ② JOUER_LES_VERSIONS n'est pas lancé ici : le cas P3 prouve
  que ses deux appels déballent trois valeurs, pas son calibrage en processus.
⑩ EFFET — Écrit et efface un dossier temporaire ; lance des sous-processus.
⑪ TERMINAISON — Sort lui-même ; chaque sous-processus borné (300 s). Un de mes appels peut-il ne pas revenir ? Non.
"""
import ast
import csv
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

# LA COPIE DE CERTIFICATION (cause 01 a, superviseur R-759 du 09-12-2026) : cette épreuve ne tourne que sur une copie
# SANS .git ; elle le DÉCLARE ici, et programmes/CERTIFIER_LA_VERSION.py (`copie_declaree`) la joue sur une copie
# sans .git, vérifiée. Sans cette ligne, elle recevait la copie commune et s'arrêtait (« porte .git »).
COPIE_DE_CERTIFICATION = "sans_git"

sys.dont_write_bytecode = True
FICHE_REELLE, FICHE_FAUSSE = "C5-EI-PARAMS", "E1FIX-BANANE"
PERIODES_FAUSSES = ("banane", "2025-01-01 -> 2024-01-01", "2024-02-30 -> 2025-01-01")   # les trois du cas E1
FIN_DE_LA_PORTE = "peuvent passer devant le juge des strat"
JUGE, TRIER = "JUGE_DES_STRATEGIES.py", "TRIER_LES_VARIANTES.py"
_MOTIF = "    manq = [] if _motif_periode is None else [_motif_periode]\n"

# LES SABOTAGES : (nom, quoi, programme, texte d'origine, texte saboté)
SABOTAGES = [
    ("S1", "retour à deux valeurs (le défaut E1-D1 remis)", JUGE, _MOTIF,
     "    if _motif_periode is not None:\n        return False, [_motif_periode]\n    manq = []\n"),
    ("S2", "motif de période perdu (la fiche passerait)", JUGE, _MOTIF, "    manq = []\n"),
    ("S3", "trois valeurs mais les autres manques tus", JUGE, _MOTIF,
     "    if _motif_periode is not None:\n        return False, [_motif_periode], None\n    manq = []\n"),
    ("S5", "bornes rendues aussi sur refus (FIX-4 de Cowork)", JUGE,
     "    _b = _bornes_lues if (not manq and _p) else None\n", "    _b = _bornes_lues\n"),
    ("S4", "un appelant déballe deux valeurs", TRIER, "    ok, manques, bornes = J.porte_0(fiche)\n",
     "    ok, manques = J.porte_0(fiche)[:2]; bornes = None\n"),
]


def cas_internes(racine):
    """Joue P1 et P3 dans ce processus, sur la racine donnée.

    ① RÔLE — Les deux cas qui n'ont pas besoin de lancer le juge : la forme de sortie de `porte_0`, et ses appelants.
    ② CONTEXTE D'APPEL — `main`, sous l'option `--interne`, dans un sous-processus lancé par `jouer_les_cas`.
    ③ ENTRÉE — `racine` : la copie (ou la racine de sabotage) dont on importe programmes/.
    ④ CONDITIONS D'ENTRÉE — programmes/JUGE_DES_STRATEGIES.py et CONTRATS_DES_FICHIERS.py importables ; le registre
      des stratégies présent sous donnees/.
    ⑤ SORTIE — UNE valeur : la liste des cas, chacun un triplet (nom, tenu, détail).
    ⑥ TRAITEMENT — ① P1 sur chaque fiche du registre et ses trois variantes à période fausse · ② P3 sur l'arbre
      syntaxique de chaque programme.
    ⑦ UNITÉ — Nombres de valeurs, de fiches, d'appels.
    ⑧ POURQUOI — La propriété porte sur TOUTES les fiches et TOUS les appelants, pas sur un exemple.
    ⑨ CE QUI CLOCHE — P3 ne voit pas un appel par un autre nom (`getattr(J, "porte_0")`) : aucun n'existe au 02-12-2026.
    ⑩ EFFET — Importe des programmes de la racine ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève si l'import lève. Un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import JUGE_DES_STRATEGIES as J
    import CONTRATS_DES_FICHIERS as C
    fiches = C.fiches_du_registre(os.path.join(racine, C.REGISTRE_DES_STRATEGIES))
    fautes, vues = [], 0
    bonne = fiches[FICHE_REELLE]["periode"]
    for sid, f in fiches.items():
        r = J.porte_0(dict(f))
        vues += 1
        if not isinstance(r, tuple) or len(r) != 3:
            fautes.append("%s telle quelle : %r valeurs" % (sid, len(r)))
            continue
        # LA TROISIÈME VALEUR (FIX-4 du RELU de Cowork, 02-12-2026) : des bornes si la fiche passe, `None` sinon.
        if (r[2] is None) == bool(r[0]):
            fautes.append("%s telle quelle : passe=%r, bornes=%r" % (sid, r[0], r[2]))
        # ... y compris pour une fiche refusée dont la période, elle, est lisible (aucune au registre réel : toutes
        # les refusées ont une période vide) : la période juste de C5-EI-PARAMS, l'horizon vidé.
        rv = J.porte_0(dict(f, periode=bonne, horizon=""))
        if len(rv) != 3 or rv[0] or rv[2] is not None:
            fautes.append("%s période juste, horizon vide : rendu %r" % (sid, rv))
        for p in PERIODES_FAUSSES:
            rf = J.porte_0(dict(f, periode=p))
            if len(rf) != 3:
                fautes.append("%s « %s » : %d valeurs" % (sid, p, len(rf)))
                continue
            attendu = list(J.porte_0(dict(f, periode=bonne))[1])
            ok_f, manq_f, b_f = rf
            if ok_f or b_f is not None or not manq_f or not str(manq_f[0]).startswith("periode ") \
                    or list(manq_f[1:]) != attendu:
                fautes.append("%s « %s » : rendu %r, autres manques attendus %r" % (sid, p, rf, attendu))
    cas = [("P1 PORTE", not fautes and vues > 0,
            "%d fiches × (1 + %d périodes fausses) : %s" % (vues, len(PERIODES_FAUSSES),
                                                           "; ".join(fautes[:3]) or "trois valeurs, motif en tête"))]
    mauvais, appels = [], 0
    for p in sorted(glob.glob(os.path.join(racine, "programmes", "*.py"))):
        arbre = ast.parse(open(p, encoding="utf-8").read())
        for n in ast.walk(arbre):
            appel = n.value if isinstance(n, (ast.Assign, ast.Subscript)) else None
            if isinstance(n, ast.Assign) and isinstance(appel, ast.Subscript):
                appel = appel.value   # « a, b = porte_0(f)[:2] » : le déballage d'une tranche compte
            if not (isinstance(appel, ast.Call) and (getattr(appel.func, "attr", None) or
                                                     getattr(appel.func, "id", None)) == "porte_0"):
                continue
            appels += 1
            ou = "%s l.%d" % (os.path.basename(p), n.lineno)
            if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Tuple) and len(n.targets[0].elts) != 3:
                mauvais.append("%s déballe %d" % (ou, len(n.targets[0].elts)))
            if isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant) and n.slice.value not in (0, 1, 2):
                mauvais.append("%s lit l'indice %r" % (ou, n.slice.value))
    cas.append(("P3 APPELANTS", not mauvais and appels > 0,
                "%d appels relevés : %s" % (appels, "; ".join(mauvais) or "tous déballent trois valeurs")))
    return cas


def cas_du_juge(racine, travail):
    """Joue P2 : le juge, jusqu'à sa porte 0, sur le registre réel augmenté de la fiche à période illisible.

    ① RÔLE — Prouver de bout en bout qu'une fiche illisible n'arrête plus le juge, et ne change pas le sort des autres.
    ② CONTEXTE D'APPEL — `jouer_les_cas`, une fois par racine.
    ③ ENTRÉE — `racine` : la copie ou la racine de sabotage ; `travail` : un dossier temporaire à elle.
    ④ CONDITIONS D'ENTRÉE — Ce qu'il faut au juge pour atteindre sa porte 0 (voir l'en-tête).
    ⑤ SORTIE — UNE valeur : le triplet (nom, tenu, détail).
    ⑥ TRAITEMENT — ① racine de liens durs, registre recopié (jamais écrit à travers un lien) avec la ligne de
      C5-EI-PARAMS dupliquée sous E1FIX-BANANE, période « banane » · ② le juge lancé deux fois, sans puis avec cette
      ligne, arrêté à la fin de sa porte · ③ comparaison des lignes PASSE et du refus nommé.
    ⑦ UNITÉ — Nombres de fiches.
    ⑧ POURQUOI — Le défaut E1-D1 se voyait au lancement du juge, pas dans une fonction isolée.
    ⑨ CE QUI CLOCHE — Le juge est arrêté à sa porte (voir l'en-tête, ⑨ ①).
    ⑩ EFFET — Écrit sous `travail` ; lance deux sous-processus, tués dès la fin de la porte.
    ⑪ TERMINAISON — Rend la main ; chaque lancement est borné à 300 s. Un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    def lancer(rac):
        """Lance le juge sur `rac` et rend ses lignes jusqu'à la fin de la porte 0.

        ① RÔLE — Lire la porte du juge sans le laisser jouer une seule stratégie.
        ② CONTEXTE D'APPEL — `cas_du_juge`, deux fois.
        ③ ENTRÉE — `rac` : la racine sur laquelle lancer le juge.
        ④ CONDITIONS D'ENTRÉE — programmes/JUGE_DES_STRATEGIES.py présent sous `rac`.
        ⑤ SORTIE — DEUX valeurs : les lignes lues (jusqu'à la fin de la porte incluse), et vrai si la fin a été vue.
        ⑥ TRAITEMENT — Sous-processus, lecture ligne à ligne, arrêt dès la fin de la porte, du processus ou du délai.
        ⑦ UNITÉ — Lignes ; secondes pour le délai.
        ⑧ POURQUOI — Aucun regard sur les résultats des stratégies (préambule du plan R505, §4).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lance puis tue un processus.
        ⑪ TERMINAISON — Rend la main ; bornée à 300 s. Un de mes appels peut-il ne pas revenir ? Non.
          [sort: non]
        """
        pr = subprocess.Popen([sys.executable, "-B", "-u", os.path.join(rac, "programmes", JUGE), rac], cwd=rac,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                              errors="replace")
        lignes, vue, t0 = [], False, time.time()
        try:
            for ligne in pr.stdout:
                lignes.append(ligne.rstrip("\n"))
                if FIN_DE_LA_PORTE in ligne:
                    vue = True
                    break
                if time.time() - t0 > 300:
                    break
        finally:
            pr.kill()
            pr.wait()
        return lignes, vue

    def passees(lignes):
        """Rend l'ensemble des identifiants que la porte a laissés passer.

        ① RÔLE — Relever les lignes « <id> PASSE ».
        ② CONTEXTE D'APPEL — `cas_du_juge`.
        ③ ENTRÉE — `lignes` : la sortie du juge jusqu'à la fin de sa porte.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : un ensemble d'identifiants.
        ⑥ TRAITEMENT — Deuxième mot d'une ligne égal à « PASSE ».
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Comparer le sort des autres fiches avec et sans la fiche illisible.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        return {l.split()[0] for l in lignes if len(l.split()) > 1 and l.split()[1] == "PASSE"}

    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    sans, vue_sans = lancer(racine)
    rac = os.path.join(travail, "registre_banane")
    _lier(racine, rac)
    f_reg = os.path.join(rac, C.REGISTRE_DES_STRATEGIES)
    with open(f_reg, encoding="utf-8", newline="") as fh:
        rangs = list(csv.reader(fh))
    i_id, i_p = rangs[0].index("id"), rangs[0].index("periode")
    ligne = list([r for r in rangs[1:] if r and r[i_id] == FICHE_REELLE][-1])
    ligne[i_id], ligne[i_p] = FICHE_FAUSSE, PERIODES_FAUSSES[0]
    os.remove(f_reg)   # le registre est un lien dur vers la copie : on le remplace, on n'écrit pas à travers
    with open(f_reg, "w", encoding="utf-8", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerows(rangs + [ligne])
    avec, vue_avec = lancer(rac)
    refus = [l for l in avec if l.split()[:2] == [FICHE_FAUSSE, "refusee"] and "periode illisible" in l]
    leve = [l for l in avec if "Traceback" in l or "Error" in l]
    ok = vue_sans and vue_avec and not leve and len(refus) == 1 and passees(avec) == passees(sans) \
        and len(passees(sans)) > 0
    return ("P2 JUGE", ok, "fin de porte vue sans/avec : %s/%s · %d passent sans, %d avec · refus nommé : %d · %s"
            % (vue_sans, vue_avec, len(passees(sans)), len(passees(avec)), len(refus),
               (leve[-1] if leve else (avec[-1] if avec else "aucune sortie"))[:160]))


def _lier(source, cible):
    """Fabrique une racine de liens durs (repli : copie) de `source` sous `cible`.

    ① RÔLE — Une racine où l'on peut remplacer UN fichier sans toucher la copie.
    ② CONTEXTE D'APPEL — `cas_du_juge` et `main` (sabotages).
    ③ ENTRÉE — `source`, `cible` : deux chemins de dossier ; `cible` n'existe pas.
    ④ CONDITIONS D'ENTRÉE — Même système de fichiers pour les liens durs ; sinon la copie.
    ⑤ SORTIE — Aucune valeur (0).
    ⑥ TRAITEMENT — copytree avec un lien dur par fichier.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le juge ne suit pas un dossier-lien (mesure du 27-11-2026, épreuve de la partie de réglage).
    ⑨ CE QUI CLOCHE — Écrire à travers un lien dur écrirait dans la copie : les appelants remplacent, n'écrivent pas.
    ⑩ EFFET — Crée `cible`.
    ⑪ TERMINAISON — Rend la main ; lève ce que lève copytree.
      [sort: non]
    """
    def lier(a, b):
        """Lien dur, ou copie si impossible.

        ① RÔLE — Copier un fichier sans le dupliquer sur le disque.
        ② CONTEXTE D'APPEL — copytree, par `_lier`.
        ③ ENTRÉE — `a` : source ; `b` : destination.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Aucune valeur (0).
        ⑥ TRAITEMENT — os.link, repli shutil.copy2.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Le disque n'a que quelques Go libres.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Crée `b`.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        try:
            os.link(a, b)
        except OSError:
            shutil.copy2(a, b)
    shutil.copytree(source, cible, symlinks=True, copy_function=lier)


def jouer_les_cas(racine, travail):
    """Rend les trois cas joués sur `racine`.

    ① RÔLE — Réunir P1, P3 (sous-processus `--interne`, pour importer les programmes de cette racine) et P2.
    ② CONTEXTE D'APPEL — `main`, sur la copie puis sur chaque racine de sabotage.
    ③ ENTRÉE — `racine` ; `travail` : dossier temporaire propre à ce passage.
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — UNE valeur : la liste des triplets (nom, tenu, détail).
    ⑥ TRAITEMENT — Sous-processus interne (JSON sur sa dernière ligne), puis P2.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un sabotage doit être vu par un processus neuf, jamais par un module déjà importé.
    ⑨ CE QUI CLOCHE — Un sous-processus interne qui lève rend un cas « INTERNE » tombé, avec sa dernière ligne.
    ⑩ EFFET — Crée `travail` ; lance des sous-processus.
    ⑪ TERMINAISON — Rend la main ; sous-processus borné à 300 s.
      [sort: non]
    """
    os.makedirs(travail, exist_ok=True)
    r = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--interne", racine], capture_output=True,
                       text=True, timeout=300)
    try:
        cas = [tuple(c) for c in json.loads(r.stdout.strip().splitlines()[-1])]
    except (ValueError, IndexError):
        cas = [("INTERNE", False, ((r.stderr or r.stdout).strip().splitlines() or ["aucune sortie"])[-1])]
    return cas + [cas_du_juge(racine, travail)]


def main(argv):
    """Joue les cas sur la copie, puis chaque sabotage, et rend le verdict.

    ① RÔLE — Point d'entrée.
    ② CONTEXTE D'APPEL — La ligne de commande.
    ③ ENTRÉE — `argv` : voir USAGE.
    ④ CONDITIONS D'ENTRÉE — La copie ne porte pas .git.
    ⑤ SORTIE — UNE valeur : le code de sortie 0, 1 ou 2 (voir l'en-tête).
    ⑥ TRAITEMENT — Cas sur la copie ; si tous tiennent, chaque sabotage doit en faire tomber un.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir l'en-tête.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Dossier temporaire créé puis effacé ; sous-processus.
    ⑪ TERMINAISON — Rend la main (le module sort avec sa valeur).
      [sort: non]
    """
    if len(argv) == 3 and argv[1] == "--interne":
        print(json.dumps(cas_internes(os.path.abspath(argv[2])), ensure_ascii=False))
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
    travail = tempfile.mkdtemp(prefix="porte_0_trois_")
    rouge = False
    try:
        for nom, ok, detail in jouer_les_cas(source, os.path.join(travail, "vrai")):
            rouge |= not ok
            print("%s %s : %s" % ("✅" if ok else "❌", nom, str(detail)[:400]))
        if rouge or "--sans-sabotages" in opts:
            return 1 if rouge else 0
        for nom, quoi, cible, avant, apres in SABOTAGES:
            texte = open(os.path.join(source, "programmes", cible), encoding="utf-8").read()
            if texte.count(avant) != 1:
                print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois dans %s" % (nom, texte.count(avant), cible))
                return 2
            sab = os.path.join(travail, "racine_" + nom)
            _lier(source, sab)
            os.remove(os.path.join(sab, "programmes", cible))
            open(os.path.join(sab, "programmes", cible), "w", encoding="utf-8").write(texte.replace(avant, apres))
            tombes = [n for n, ok, _ in jouer_les_cas(sab, os.path.join(travail, nom)) if not ok]
            rouge |= not tombes
            print("%s %s %s (%s) → %s" % ("✅" if tombes else "❌", nom, quoi, cible,
                                          "tombe(nt) : " + " · ".join(tombes) if tombes else "AUCUN CAS NE TOMBE"))
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
