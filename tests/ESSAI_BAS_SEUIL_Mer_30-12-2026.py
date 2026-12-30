#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ESSAI À BAS SEUIL DU CONTRÔLE DU HASARD À MÉTÉO ÉGALE (A-1668) — FAUSSES STRATÉGIES SEULEMENT. SIMULATION UNIQUEMENT.

LE SENS : le juge emploie 5 sur 100 divisé par le nombre de versions essayées. Ce programme rejoue les 1 500 histoires de l'essai B et les 1 500
de l'essai B2, mêmes graines, et écrit pour chacune la note et sa probabilité au lieu d'une lettre. Une seconde version tire le sens par blocs de
20 séances, pour garder les rebonds du marché. La règle de lecture, écrite avant tout lancement :
etudes/METEO_EGALE_2026-12-28/ESSAI_BAS_SEUIL/REGLE_ECRITE_AVANT_LANCEMENT.txt.

① RÔLE — Mesurer les fausses alertes sous 5 sur 100, et à 5 quand les séances dépendent les unes des autres.
② CONTEXTE D'APPEL — familles « BasSeuil » et « BasSeuilBlocs » du circuit des épreuves longues, branche de calcul seulement ; la lecture, à la main.
③ ENTRÉE — jouer : `<racine> --sens=seance|blocs k n` ; en plus, à la main, `--histoires=N` (les N premières de la tranche), `--invente` (monde
  inventé), `--essai=B|B2`. Lire : `<racine> --sens=seance|blocs --assembler=D`, D contenant les sorties des tranches.
④ CONDITIONS D'ENTRÉE — numpy ; l'essai transporté à côté de ce fichier ; pour `--assembler --sens=seance`, les lettres de B et B2 dans etudes/.
⑤ SORTIE — tranche : 0 finie. Lecture : 0 tout est BON · 1 un NON · 2 INCONNU ou usage · 3 lettres différentes des anciennes, arrêt ·
  4 un seuil NON TRANCHÉ · 5 rebond du marché (blocs).
  [rend: 1]
⑥ TRAITEMENT — l'essai transporté fabrique les histoires et joue les règles ; `MODULE_JUGEMENT.comparer_a_meteo_egale` calcule, `Temoin` note ce
  qu'elle rend. Une ligne par histoire à l'écran.
⑦ UNITÉ — Parts sur 100 ; notes sans unité.
⑧ POURQUOI — Synthèse des quatre avis du 30-12-2026, point 1.
⑨ CE QUI CLOCHE — ① La barre du bêta n'entre pas dans la lecture, comme en B et B2. ② Pas de reprise : une tranche coupée se rejoue entière.
  ③ Les blocs commencent aux mêmes séances dans toutes les histoires.
⑩ EFFET — Lit des fichiers, écrit à l'écran.
⑪ TERMINAISON — Bornée ; durée affichée.
  [sort: non]
"""
import gc
import glob
import hashlib
import importlib.util
import json
import math
import os
import sys
import time

ICI = os.path.dirname(os.path.abspath(__file__))
TRANSPORTE = os.path.join(ICI, "ESSAI_SUR_VRAIS_COURS_TRANSPORTE_Mar_29-12-2026.py")
ANCIENS = {"B": "RESULTATS", "B2": "RESULTATS_B2"}       # sous etudes/METEO_EGALE_2026-12-28/
SEUILS = (0.01, 0.005, 0.0025, 0.001)
SEANCES_PAR_BLOC = 20
DISPERSION_AU_PLUS = 1.1
Z = 1.96
DUREES = (("", "toute la période"), ("/ex", "durée d'un examen"))


def charger_l_essai():
    """Charge l'essai transporté, au mot près celui de B2.

    ① RÔLE — Ne rien recopier. ② CONTEXTE D'APPEL — `principal`, les épreuves. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — le fichier est là.
    ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — —. ⑧ POURQUOI — son nom porte des tirets.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    spec = importlib.util.spec_from_file_location("essai_transporte", TRANSPORTE)
    E = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(E)
    return E


class Temoin:
    """Laisse passer tout MODULE_JUGEMENT et retient ce que rend la comparaison à météo égale.

    ① RÔLE — Lire la note et la probabilité sans toucher au juge ni à l'essai. ② CONTEXTE D'APPEL — `jouer_une_histoire`.
    ③ ENTRÉE — le module du juge. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — rien ; `vus` : couples (note, p), dans l'ordre des appels. [rend: rien]
    ⑥ TRAITEMENT — appelle la vraie fonction, garde deux cases. ⑦ UNITÉ — sans unité. ⑧ POURQUOI — l'essai ne rend que p.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun hors de lui. ⑪ TERMINAISON — Rend la main. [sort: non]
    """

    def __init__(self, J):
        """Garde le module du juge. [rend: rien] [sort: non]"""
        self.J, self.vus = J, []

    def __getattr__(self, nom):
        """Rend l'attribut du vrai module. [rend: 1] [sort: non]"""
        return getattr(self.J, nom)

    def comparer_a_meteo_egale(self, *a, **k):
        """Appelle la vraie comparaison et retient (note, p). [rend: 1] [sort: non]"""
        r = self.J.comparer_a_meteo_egale(*a, **k)
        self.vus.append((r["a_meteo_egale"]["note"], r["a_meteo_egale"]["p"]))
        return r


def sens_par_blocs(cours, indice, g):
    """Tire le sens de chaque BLOC de 20 séances, le même pour toutes les actions : +1 ou −1.

    ① RÔLE — Garder les rebonds et les tendances courtes, que le tirage par séance efface. ② CONTEXTE D'APPEL — `jouer_une_histoire`.
    ③ ENTRÉE — cours, indice, générateur. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : séance → sens. [rend: 1]
    ⑥ TRAITEMENT — mêmes séances que `pile_ou_face` ; un tirage tous les 20 rangs. ⑦ UNITÉ — séances. ⑧ POURQUOI — avis de l'économètre.
    ⑨ CE QUI CLOCHE — un bloc retourné change une baisse suivie d'un rebond en hausse suivie d'un recul.
    ⑩ EFFET — avance le générateur. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    sens, s = {}, 1.0
    for i, d in enumerate(sorted({x["date"] for l in cours.values() for x in l} | set(indice))):
        if i % SEANCES_PAR_BLOC == 0:
            s = 1.0 if g.random() < 0.5 else -1.0
        sens[d] = s
    return sens


def jouer_une_histoire(np, E, modules, monde, forme, i, blocs, controler):
    """Fabrique l'histoire i de l'essai B ou B2 et rend, par forme et durée, [note, p] ou None.

    ① RÔLE — Une histoire, les mêmes formes que l'essai. ② CONTEXTE D'APPEL — `principal`, les épreuves.
    ③ ENTRÉE — numpy, l'essai, (juge, quand jouer, types), (cours, indice, dedans, réglages), « B » ou « B2 », numéro, blocs ou non, comparer ou
      non 200 ventes à celles du dépôt. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : dictionnaire. [rend: 1]
    ⑥ TRAITEMENT — la graine et l'ordre des tirages de `principal` de l'essai. ⑦ UNITÉ — note sans unité, p une probabilité.
    ⑧ POURQUOI — retrouver les anciennes lettres. ⑨ CE QUI CLOCHE — cet ordre est écrit deux fois : la comparaison aux anciennes lettres le garde.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    J, QJ, D = modules
    cours, indice, dedans, reglages = monde
    g = np.random.default_rng([20261228, sorted(E.NOMBRES).index(forme), i])
    c, ind, _ = E.retourner(np, cours, indice, sens_par_blocs(cours, indice, g) if blocs else E.pile_ou_face(np, cours, indice, g))
    temoin = Temoin(J)
    jeu = E.Jeu(np, temoin, QJ, c, ind, dedans, reglages)
    essais = [(r,) + E.jouer_la_regle(np, jeu, r, controler=controler) for r in E.REGLES_DE_L_ESSAI[forme]]
    if forme == "B":
        essais += [(f + "-B",) + E.fausse_strategie(np, D, jeu, ind, f, g) for f in E.NOMBRES if f not in E.PILE_OU_FACE]
    rendu = {}
    for nom, ops, ordre in essais:
        temoin.vus = []
        jeu.probabilites(ops, ordre)
        for (duree, _), (note, p) in zip(DUREES, temoin.vus + [(None, None)]):
            rendu[nom + duree] = None if p is None else [note, p]
    return rendu


def lettre(E, x):
    """Rend la lettre de l'ancien essai : P, T, N ou X.

    ① RÔLE — Comparer aux essais B et B2. ② CONTEXTE D'APPEL — `assembler`, les épreuves. ③ ENTRÉE — l'essai ; [note, p] ou None.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — ses deux seuils. ⑦ UNITÉ — —. ⑧ POURQUOI — preuve d'identité.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    return "X" if x is None else "P" if x[1] < E.SEUIL else "T" if x[1] < E.BARRE_DU_TRI else "N"


def anciennes_lettres(racine):
    """Lit les lettres des essais B et B2 rangées au dépôt.

    ① RÔLE — Le point de comparaison. ② CONTEXTE D'APPEL — `assembler`, les épreuves. ③ ENTRÉE — racine. ④ CONDITIONS D'ENTRÉE — fichiers présents.
    ⑤ SORTIE — UNE valeur : (essai, numéro) → {forme: lettre}. [rend: 1] ⑥ TRAITEMENT — réunit les tranches. ⑦ UNITÉ — —. ⑧ POURQUOI — —.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    rendu = {}
    for forme, dossier in ANCIENS.items():
        for f in glob.glob(os.path.join(racine, "etudes", "METEO_EGALE_2026-12-28", dossier, forme + "_tranche_*.json")):
            with open(f, encoding="utf-8") as x:
                rendu.update({(forme, int(i)): t for i, t in json.load(x)["tirages"].items()})
    return rendu


def fourchette(J, lignes, seuil):
    """Compte les passages sous un seuil, toutes formes réunies, l'histoire étant l'unité.

    ① RÔLE — La fourchette de la règle ② d. ② CONTEXTE D'APPEL — `verdict_du_seuil`. ③ ENTRÉE — juge ; par histoire, la liste de ses p ; seuil.
    ④ CONDITIONS D'ENTRÉE — au moins deux histoires mesurées. ⑤ SORTIE — TROIS valeurs : part, borne basse, borne haute. [rend: 3]
    ⑥ TRAITEMENT — erreur type par histoire (quotient de deux sommes) ; nombre d'observations équivalent = part × (1 − part) ÷ erreur² ;
      jamais plus que le nombre de p ; sans aucun passage, le nombre d'histoires ; puis `MODULE_JUGEMENT.bornes_de_wilson`.
    ⑦ UNITÉ — parts de 0 à 1. ⑧ POURQUOI — les formes d'une histoire partagent leur chance. ⑨ CE QUI CLOCHE — approchée pour très peu de passages.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    lignes = [l for l in lignes if l]
    t, n = len(lignes), sum(len(l) for l in lignes)
    x = [sum(p < seuil for p in l) for l in lignes]
    part = sum(x) / n
    carre = sum((a - part * len(l)) ** 2 for a, l in zip(x, lignes)) / n ** 2 * t / (t - 1)
    utiles = t if not sum(x) or not carre else min(n, part * (1 - part) / carre)
    bas, haut = J.bornes_de_wilson(part * utiles, utiles, Z)
    return part, bas, haut


def verdict_du_seuil(seuil, bas, haut):
    """Lit un seuil : BON, NON ou NON TRANCHÉ.

    ① RÔLE — La règle e. ② CONTEXTE D'APPEL — `lire_les_petits_seuils`, les épreuves. ③ ENTRÉE — seuil, deux bornes. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — deux comparaisons. ⑦ UNITÉ — parts. ⑧ POURQUOI — règle écrite avant.
    ⑨ CE QUI CLOCHE — les deux ensemble (borne basse au-dessus du seuil, haute sous le double) : NON, le plus strict.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    return "NON" if bas > seuil else "BON" if haut < 2 * seuil else "NON TRANCHÉ"


def forme_en_alarme(J, x, n, seuil, formes):
    """Dit si une forme seule dépasse le double du seuil au test exact.

    ① RÔLE — La règle f. ② CONTEXTE D'APPEL — `lire_les_petits_seuils`, les épreuves. ③ ENTRÉE — juge, passages, mesures, seuil, nombre de formes.
    ④ CONDITIONS D'ENTRÉE — n ≥ x. ⑤ SORTIE — UNE valeur, vrai ou faux. [rend: 1] ⑥ TRAITEMENT — chance d'au moins x passages si le vrai taux est
      2 × seuil, par la bêta incomplète du juge. ⑦ UNITÉ — probabilité. ⑧ POURQUOI — une forme folle se cacherait dans la réunion.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    return x > 0 and J.beta_incomplete_regularisee(2 * seuil, x, n - x + 1) < 0.05 / formes


def lire_les_petits_seuils(E, J, histoires, noms):
    """Affiche les quatre seuils, réunion puis formes, et rend les verdicts.

    ① RÔLE — La lecture 1. ② CONTEXTE D'APPEL — `assembler`. ③ ENTRÉE — essai, juge, (essai, numéro) → mesures, formes lues.
    ④ CONDITIONS D'ENTRÉE — histoires complètes. ⑤ SORTIE — UNE valeur : la liste des verdicts. [rend: 1] ⑥ TRAITEMENT — règles c à f.
    ⑦ UNITÉ — sur 100. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit à l'écran. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    verdicts = []
    for duree, mot in DUREES:
        for seuil in SEUILS:
            part, bas, haut = fourchette(J, [[h[f + duree][1] for f in noms if h.get(f + duree)] for h in histoires.values()], seuil)
            v = verdict_du_seuil(seuil, bas, haut)
            comptes = {f: [sum(p < seuil for p in l), len(l)] for f in noms for l in [[h[f + duree][1] for h in histoires.values() if h.get(f + duree)]]}
            folles = [f for f, (x, n) in comptes.items() if forme_en_alarme(J, x, n, seuil, len(noms))]
            verdicts += [v] + ["NON"] * bool(folles)
            print("%-18s seuil %-5g : %.3f sur 100 [%.3f ; %.3f] · %s%s" % (mot, 100 * seuil, 100 * part, 100 * bas, 100 * haut, v,
                                                                         " · FORME NON : " + ", ".join(folles) if folles else ""))
            print("    " + " · ".join("%s %d" % (f, x) for f, (x, _) in comptes.items()))
    return verdicts


def lire_les_blocs(E, histoires, noms):
    """Affiche la part à 5 sur 100 et l'écart type des notes, par forme, et rend les verdicts à la durée d'un examen.

    ① RÔLE — La lecture 2. ② CONTEXTE D'APPEL — `assembler`, pour les deux essais (sans verdict pour le tirage par séance).
    ③ ENTRÉE — essai, histoires, formes. ④ CONDITIONS D'ENTRÉE — au moins deux mesures par forme. ⑤ SORTIE — UNE valeur : la liste des verdicts. [rend: 1]
    ⑥ TRAITEMENT — règle h ; écart type divisé par n − 1. ⑦ UNITÉ — sur 100 ; notes sans unité. ⑧ POURQUOI — une note décalée dit un rebond réel ;
      une note trop dispersée, un calcul faux. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit à l'écran. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    verdicts = []
    for duree, mot in DUREES:
        for f in noms:
            x = [h[f + duree] for h in histoires.values() if h.get(f + duree)]
            if len(x) < 2:
                print("%-18s %-6s : non mesurée" % (mot, f))
                continue
            part, m = sum(p < E.SEUIL for _, p in x) / len(x), sum(n for n, _ in x) / len(x)
            ecart = math.sqrt(sum((n - m) ** 2 for n, _ in x) / (len(x) - 1))
            v = "BON" if part <= 0.075 + 1e-12 else "REBOND DU MARCHÉ" if ecart <= DISPERSION_AU_PLUS else "NON"
            if duree and f not in E.A_PRIX_FIXE:
                verdicts.append(v)
            print("%-18s %-6s : %.1f sur 100 à 5 · notes : moyenne %+.2f, écart type %.2f%s" % (
                mot, f, 100 * part, m, ecart, " · " + v if duree and f not in E.A_PRIX_FIXE else ""))
    return verdicts


def assembler(racine, dossier, sens, E, J):
    """Réunit les sorties des tranches et lit l'essai selon la règle écrite avant.

    ① RÔLE — Une seule lecture, complète ou pas du tout. ② CONTEXTE D'APPEL — `principal`. ③ ENTRÉE — racine, dossier, « seance » ou « blocs », essai,
      juge. ④ CONDITIONS D'ENTRÉE — toutes les histoires. ⑤ SORTIE — UNE valeur : le code (⑤ de l'en-tête). [rend: 1]
    ⑥ TRAITEMENT — signature unique · 3 000 histoires · mêmes lettres que B et B2 (séance) · au plus 1 impossible sur 100 · lecture.
    ⑦ UNITÉ — —. ⑧ POURQUOI — une lecture partielle pousserait à ajouter des histoires. ⑨ CE QUI CLOCHE — rien n'empêche de lire deux fois.
    ⑩ EFFET — écrit à l'écran. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    signatures, histoires = set(), {}
    for f in sorted(glob.glob(os.path.join(dossier, "**", "*"), recursive=True)):
        if os.path.isfile(f):
            with open(f, encoding="utf-8", errors="replace") as x:
                for l in x:
                    if l.startswith("SIGNATURE "):
                        signatures.add(l.strip())
                    elif l.startswith("HISTOIRE "):
                        h = json.loads(l[9:])
                        if histoires.setdefault((h["essai"], h["i"]), h["mesures"]) != h["mesures"]:
                            print("INCONNU — l'histoire %s %d est écrite deux fois, différemment" % (h["essai"], h["i"]))
                            return 2
    if len(signatures) != 1 or json.loads(next(iter(signatures))[10:])["sens"] != sens:
        print("INCONNU — %d signature(s), une seule attendue, sens « %s »" % (len(signatures), sens))
        return 2
    attendues = {(f, i) for f in ANCIENS for i in range(E.NOMBRES[f])}
    if set(histoires) != attendues:
        print("INCONNU — %d histoires sur %d : rien n'est lu" % (len(set(histoires) & attendues), len(attendues)))
        return 2
    if sens == "seance":
        anciennes = anciennes_lettres(racine)
        ecarts = [c for c in sorted(attendues) if {f: lettre(E, x) for f, x in histoires[c].items()} != anciennes.get(c)]
        if ecarts:
            print("ARRÊT — %d histoires sur %d n'ont pas les lettres des essais B et B2 (la première : %s %d). Rien n'est lu." % (
                len(ecarts), len(attendues), *ecarts[0]))
            return 3
        print("Lettres à 5 et à 50 sur 100 : identiques aux essais B et B2, %d histoires." % len(attendues))
    toutes = [r for f in ANCIENS for r in E.REGLES_DE_L_ESSAI[f]] + ["A1-B", "A2-B", "A3-B", "A4-B"]
    noms = [f for f in toutes if f not in E.A_PRIX_FIXE]
    for f in noms:
        for duree, _ in DUREES:
            x = [h[f + duree] for h in histoires.values() if f + duree in h]
            if len(x) != 1500 or sum(y is None for y in x) > E.IMPOSSIBLES_AU_PLUS * len(x):
                print("INCONNU — %s : %d mesures, %d impossibles" % (f + duree, len(x), sum(y is None for y in x)))
                return 2
    petits = lire_les_petits_seuils(E, J, histoires, noms)
    a_cinq = lire_les_blocs(E, histoires, toutes)
    if sens == "blocs":
        print("Petits seuils ci-dessus : information, sans verdict.")
    v = petits if sens == "seance" else a_cinq
    code = 1 if "NON" in v else 4 if "NON TRANCHÉ" in v else 5 if "REBOND DU MARCHÉ" in v else 0
    print("LECTURE : %s (code %d)" % ({0: "tout est BON", 1: "au moins un NON", 4: "au moins un seuil NON TRANCHÉ", 5: "REBOND DU MARCHÉ"}[code], code))
    return code


def principal(argv):
    """Lit la commande, joue une tranche ou lit l'essai.

    ① RÔLE — L'entrée. ② CONTEXTE D'APPEL — le circuit, la main, les épreuves. ③ ENTRÉE — les mots de l'en-tête ③. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — la tranche k joue les histoires k, k + n, k + 2n… de B, puis de B2.
    ⑦ UNITÉ — —. ⑧ POURQUOI — même partage que B2. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit à l'écran. ⑪ TERMINAISON — Bornée. [sort: non]
    """
    pos = [a for a in argv if not a.startswith("--")]
    opts = dict(a[2:].partition("=")[::2] for a in argv if a.startswith("--"))
    sens, reunir = opts.get("sens"), opts.get("assembler")
    mauvais = sens not in ("seance", "blocs") or set(opts) - {"sens", "assembler", "histoires", "invente", "essai"} \
        or opts.get("essai", "B") not in ANCIENS or len(pos) != (1 if reunir else 3)
    if mauvais or (not reunir and not 0 <= int(pos[1]) < int(pos[2])) or (reunir and not os.path.isdir(reunir)):
        print("usage : <racine> --sens=seance|blocs k n   |   <racine> --sens=seance|blocs --assembler=DOSSIER")
        return 2
    racine = os.path.abspath(pos[0])
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import numpy as np
    import DATER_LES_TYPES_DE_MARCHE as D
    import MODULE_JUGEMENT as J
    import MODULE_QUAND_JOUER as QJ
    E = charger_l_essai()
    if reunir:
        return assembler(racine, reunir, sens, E, J)
    k, n, debut = int(pos[1]), int(pos[2]), time.time()
    with open(os.path.abspath(__file__), "rb") as f:
        moi = hashlib.sha256(f.read()).hexdigest()[:16]
    print("SIGNATURE " + json.dumps({"sens": sens, "tranches": n, "essai": E.signature(racine, "B+B2", 3000, n, "inventés" if "invente" in opts
                                                                                   else "vrais")["programmes"], "moi": moi,
                                     "cours": "inventés" if "invente" in opts else "vrais"}), flush=True)
    monde = E.inventer_un_monde(np, 1200, D.lire_les_reglages(racine)) if "invente" in opts else E.lire_les_vrais_cours(racine)
    if max(s["date"] for l in monde[0].values() for s in l) > E.FIN_DE_L_ESSAI or max(monde[1]) > E.FIN_DE_L_ESSAI:
        raise ValueError("un cours dépasse le %s" % E.FIN_DE_L_ESSAI)
    prepare, durees = time.time() - debut, {}
    for forme in ANCIENS:
        if opts.get("essai", forme) != forme:
            continue
        for i in list(range(k, E.NOMBRES[forme], n))[:int(opts.get("histoires", 10 ** 6))]:
            t = time.time()
            m = jouer_une_histoire(np, E, (J, QJ, D), monde, forme, i, sens == "blocs", controler=i == k)
            print("HISTOIRE " + json.dumps({"essai": forme, "i": i, "mesures": m}), flush=True)
            durees.setdefault(forme, []).append(time.time() - t)
            gc.collect()
    print("TRANCHE FINIE en %.0f s : préparation %.0f s ; par histoire %s. Aucune part n'est lue ici." % (
        time.time() - debut, prepare, ", ".join("%s %.2f s (%d)" % (f, sum(d) / len(d), len(d)) for f, d in durees.items())))
    return 0


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
