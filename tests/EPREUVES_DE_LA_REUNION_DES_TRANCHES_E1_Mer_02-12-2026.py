#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_REUNION_DES_TRANCHES_E1_Mer_02-12-2026.py — Mer 02-12-2026 (Paris). Épreuve. Simulation uniquement :
aucun ordre réel.

LE SENS EN TÊTE. L'étape E1 du plan R505 (A-923, A-1077, A-1144) fait passer des CENTAINES de stratégies FACTICES par
toute la chaîne (tests/EPREUVES_PAR_PROPRIETES_DE_LA_CHAINE_Ven_20-11-2026.py, « --bout-en-bout --centaines=N »).
Jean-Luc, 02-12-2026 à 19h46 : « trouve le moyen d'optimiser, de paralléliser, d'utiliser GitHub comme tu veux, mais
on avance là et on livre ». E1 se joue donc en n tranches sur n places GitHub (`famille_des_centaines(n)`), et un
rassembleur (`rassembler`) en fait le bilan. Cette épreuve prouve, EN LOCAL, que la réunion des tranches donne
EXACTEMENT le même bilan qu'un passage d'un seul tenant, et qu'une tranche perdue, une fiche comptée deux fois, un
sabotage perdu ou un maillon changé font ROUGIR la réunion. Aucune stratégie n'est tirée de cours réels : les fiches
sont FACTICES (générateur à graine fixe de l'épreuve des centaines), les cours fabriqués sur 2024-2025.

USAGE
    python3 -B tests/EPREUVES_DE_LA_REUNION_DES_TRANCHES_E1_Mer_02-12-2026.py <racine> [--sorties=<dossier>]
    <racine> : une copie du dépôt (jamais modifiée). <dossier> : où garder les sorties des passages réels ; s'il porte
    déjà un_tenant.txt, T1.txt … T3.txt et sabots.txt, terminés (ligne « code N … s »), ils sont relus au lieu d'être
    rejoués (environ 15 min sur deux cœurs).

① RÔLE — Éprouver le découpage d'E1 en tranches et la réunion de leurs bilans.
② CONTEXTE D'APPEL — À la main, sur la machine du Chat ou d'un agent (lot E1GH du plan R505).
③ ENTRÉE — La ligne de commande (USAGE).
④ CONDITIONS D'ENTRÉE — Celles de l'épreuve des centaines (« --bout-en-bout ») sur <racine>.
⑤ SORTIE — UNE valeur, le code : 0 tous les cas tiennent, chaque sabotage rougit et chaque mutation du rassembleur
  est vue · 1 un cas rouge, un sabotage qui ne rougit pas, ou une mutation non vue · 2 l'épreuve n'a pas pu tourner
  (R-734). [rend: 1]
⑥ TRAITEMENT — ① cas R0 (pur) : `famille_des_centaines(4)` redonne la famille d'essai de travail-r505-E1b, recopiée ici
  comme TÉMOIN ; avec 18, les 9 tranches de fiches couvrent les 210 rangs une fois chacun et les 9 parts couvrent les
  42 sabotages une fois chacun · ② passages RÉELS : « --centaines=12 » d'un seul tenant (« --tranche=1,1 ») et en
  trois tranches (« --tranche=k,3 »), plus une tranche de sabotages réelle (« --part-des-sabotages=42,42 », un
  sabotage) · ③ cas R1 : la réunion des trois tranches est sans faute et `bilan_comparable` l'égale au passage d'un
  seul tenant · ④ cas R2 : avec les 42 parts de sabotages (la réelle, et 41 COPIES de son bilan où seuls la part et le
  nom du sabotage changent : FABRIQUÉES, dit tel quel), la réunion complète est sans faute · ⑤ SABOTAGES S1 à S8 sur
  les bilans (chacun doit faire rougir la réunion) · ⑥ MUTATIONS M1 à M6 du rassembleur (une copie du programme où
  un contrôle est éteint) : chacune doit laisser passer au moins un sabotage, sinon l'épreuve ne voit pas ce
  contrôle.
⑦ UNITÉ — —
⑧ POURQUOI — R-731 (un jeu d'épreuves se sabote contre sa propre correction) ; R-734 (une tranche perdue n'est jamais
  verte) ; A-923 (« des centaines ») : sans réunion contrôlée, un découpage faux couvrirait moins que prévu.
⑨ CE QUI CLOCHE — 41 des 42 bilans de sabotages sont FABRIQUÉS à partir du seul bilan réel (jouer les 42 sabotages en
  local prendrait plus d'une heure : c'est le travail des 9 tranches GitHub) ; le cas R1 porte sur 12 fiches tirées,
  pas 210 ; la pointe des sorties n'est pas vérifiée (voir `rassembler` ⑨).
⑩ EFFET — Écrit les sorties sous <dossier> (ou un dossier temporaire effacé) et une copie mutée du programme sous un
  dossier temporaire, effacé.
⑪ TERMINAISON — Chaque passage réel est borné (5 400 s). [sort: oui — code]
"""
import copy
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

ICI = os.path.dirname(os.path.abspath(__file__))
CHAINE = os.path.join(ICI, "EPREUVES_PAR_PROPRIETES_DE_LA_CHAINE_Ven_20-11-2026.py")
# TÉMOIN : la famille « Centaines » d'essai, telle qu'écrite sur travail-r505-E1b (3ce0ef26c), avant sa généralisation
TEMOIN_FAMILLE_4 = (
    ("--bout-en-bout", "--centaines=210", "--tranche=1,2", "--ecarts-connus-a-part"),
    ("--bout-en-bout", "--centaines=210", "--tranche=2,2", "--ecarts-connus-a-part"),
    ("--bout-en-bout", "--centaines=16", "--tranche=1,8", "--ecarts-connus-a-part", "--saboter",
     "--part-des-sabotages=1,2"),
    ("--bout-en-bout", "--centaines=16", "--tranche=1,8", "--ecarts-connus-a-part", "--saboter",
     "--part-des-sabotages=2,2"),
)
PETIT = 12                       # fiches tirées pour le cas R1 : 8 ancres, PROP-C008 (+0.01 %, E1-D2) et 3 autres
PASSAGES = (("un_tenant", ("--centaines=%d" % PETIT, "--tranche=1,1", "--ecarts-connus-a-part")),
            ("T1", ("--centaines=%d" % PETIT, "--tranche=1,3", "--ecarts-connus-a-part")),
            ("T2", ("--centaines=%d" % PETIT, "--tranche=2,3", "--ecarts-connus-a-part")),
            ("T3", ("--centaines=%d" % PETIT, "--tranche=3,3", "--ecarts-connus-a-part")),
            ("sabots", ("--centaines=16", "--tranche=1,8", "--ecarts-connus-a-part", "--saboter",
                        "--part-des-sabotages=42,42")))
# LES MUTATIONS DU RASSEMBLEUR : (nom, texte exact du programme, remplacement, sabotage qui doit alors passer)
MUTATIONS = (
    ("M1 contrôle des fiches comptées deux fois éteint", "            if vues[i] > 1:\n",
     "            if False:\n", "S2"),
    ("M2 contrôle des fiches perdues éteint", "        if perdues:\n", "        if False:\n", "S1"),
    ("M3 contrôle du numéro des tranches éteint", "            if ks[k] != 1:\n", "            if False:\n", "S3"),
    ("M4 contrôle des sabotages joués une fois éteint", "            if joues[nom] != 1:\n",
     "            if False:\n", "S5"),
    ("M5 contrôle des sabotages qui mordent éteint", '            if etat != "MORD":\n', "            if False:\n",
     "S6"),
    ("M6 maillons retirés de la comparaison", '"maillons": sorted(list(m) for m in b["maillons"]),',
     '"maillons": [],', "S4"),
)


def charger(chemin, nom):
    """Charge un programme Python comme module, sans le lancer.
    ① RÔLE — donner à l'épreuve les fonctions de l'épreuve des centaines, ou d'une copie mutée. ② CONTEXTE D'APPEL —
    `main`, `muter`. ③ ENTRÉE — chemin du fichier, nom du module. ④ CONDITIONS D'ENTRÉE — le fichier existe.
    ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — —. ⑧ POURQUOI — l'épreuve
    appelle les VRAIES fonctions (R-708). ⑨ CE QUI CLOCHE — —. ⑩ EFFET — exécute le haut du module (constantes,
    définitions : aucune écriture). ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, chemin)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def jouer_les_passages(racine, dossier):
    """Joue (ou relit) les passages réels de l'épreuve des centaines ; rend {nom: texte de la sortie}.
    ① RÔLE — les bilans RÉELS sur lesquels portent R1 et R2. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la racine, le
    dossier des sorties. ④ CONDITIONS D'ENTRÉE — celles de l'épreuve des centaines. ⑤ SORTIE — UNE valeur : le
    dictionnaire des sorties. [rend: 1] ⑥ TRAITEMENT — pour chaque passage de PASSAGES : si <dossier>/<nom>.txt porte
    déjà sa ligne finale « code N … s », le relire ; sinon lancer le programme en processus neuf (deux à la fois : la
    machine du Chat a deux cœurs) et écrire la sortie suivie de cette ligne. ⑦ UNITÉ — secondes. ⑧ POURQUOI — les
    passages coûtent 2 à 6 min chacun ; les relire permet de rejouer les cas sans les refaire. ⑨ CE QUI CLOCHE — une
    sortie relue n'est pas datée ni rattachée à une pointe : c'est à celui qui lance de vider le dossier après un
    changement du programme. ⑩ EFFET — écrit les sorties. ⑪ TERMINAISON — chaque passage est borné à 5 400 s ; un
    passage dépassé est tué, sa sortie notée « code délai ». [sort: non]"""
    sorties, en_cours = {}, []

    def finir(nom, proc, fh, t0):
        """Attend un passage et ferme sa sortie. ① RÔLE — fin d'un passage. ② CONTEXTE D'APPEL — `jouer_les_passages`.
        ③ ENTRÉE — nom, processus, fichier, départ. ④ —. ⑤ Aucune. [rend: 0] ⑥ attendre (borne 5 400 s), écrire la
        ligne finale. ⑦ secondes. ⑧ R-734 : un passage tué le dit. ⑨ —. ⑩ écrit. ⑪ rend la main. [sort: non]"""
        try:
            code = proc.wait(timeout=max(1, 5400 - (time.time() - t0)))
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
            code = "délai"
        fh.write("code %s %d s\n" % (code, time.time() - t0))
        fh.close()

    for nom, options in PASSAGES:
        ch = os.path.join(dossier, nom + ".txt")
        if os.path.isfile(ch) and open(ch, encoding="utf-8").read().rstrip().rsplit("\n", 1)[-1].startswith("code "):
            continue
        if len(en_cours) == 2:
            finir(*en_cours.pop(0))
        fh = open(ch, "w", encoding="utf-8")
        en_cours.append((nom, subprocess.Popen([sys.executable, "-B", CHAINE, racine, "--bout-en-bout"] + list(options),
                                               stdout=fh, stderr=subprocess.STDOUT), fh, time.time()))
    for e in en_cours:
        finir(*e)
    for nom, _o in PASSAGES:
        with open(os.path.join(dossier, nom + ".txt"), encoding="utf-8") as fh:
            sorties[nom] = fh.read()
    return sorties


def bilans_des_sabotages(E, reel):
    """Rend les 42 bilans de parts de sabotages : le réel (part 42/42) et 41 copies FABRIQUÉES.
    ① RÔLE — couvrir la réunion des sabotages sans rejouer 42 sabotages en local. ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — le module, le bilan réel. ④ CONDITIONS D'ENTRÉE — le bilan réel porte UN sabotage. ⑤ SORTIE — UNE
    valeur : la liste [(nom, bilan)]. [rend: 1] ⑥ TRAITEMENT — la part j porte le j-ième sabotage de SABOTAGES_BEB +
    SABOTAGES_CENT (l'ordre de `main_bout_en_bout`), avec l'état du réel. ⑦ UNITÉ — —. ⑧ POURQUOI — en-tête ⑨.
    ⑨ CE QUI CLOCHE — FABRIQUÉES : elles éprouvent la réunion, pas les sabotages. ⑩ EFFET — aucun. ⑪ TERMINAISON —
    rend la main. [sort: non]"""
    tous = [s[0] for s in E.SABOTAGES_BEB + E.SABOTAGES_CENT]
    etat = list(reel["sabotages"].values())[0]
    rendu = []
    for j, nom in enumerate(tous, start=1):
        b = copy.deepcopy(reel)
        b["part_des_sabotages"] = [j, len(tous)]
        b["sabotages"] = {nom: etat}
        rendu.append(("sabots_%02d%s" % (j, "" if j == len(tous) else "_fabrique"), b))
    return rendu


def cas_et_sabotages(E, un, tranches, sabots):
    """Joue R1, R2 et les sabotages S1 à S8 sur des bilans ; rend {cas: (rouge, détail)}.
    ① RÔLE — le cœur de l'épreuve, rejoué tel quel sous chaque mutation. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — le
    module (vrai ou muté), le bilan d'un seul tenant, les trois bilans de tranches [(nom, bilan)], les 42 bilans de
    sabotages. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le dictionnaire. [rend: 1] ⑥ TRAITEMENT — R1 :
    réunion des tranches sans sabotages, sans faute, comparable égal au seul tenant ; R2 : réunion complète, sans
    faute ; S1 une conforme retirée d'une tranche (PERDUE) ; S2 une conforme d'une tranche ajoutée à une autre
    (COMPTÉE DEUX FOIS) ; S3 une tranche renumérotée comme une autre ; S4 l'état d'un maillon d'une fiche changé
    (comparaison) ; S5 un sabotage retiré de sa part ; S6 un sabotage qui SURVIT ; S7 une sortie sans bilan ; S8 une
    tranche entière perdue. Un cas « R » est rouge s'il a une faute ou une différence ; un « S » doit l'être.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun (copies). ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    rendu = {}

    def reunion(ts, avec, comparer=False):
        """Réunit et compare. ① RÔLE — un cas. ② CONTEXTE D'APPEL — `cas_et_sabotages`. ③ ENTRÉE — bilans, drapeau
        des sabotages, drapeau de comparaison. ④ —. ⑤ DEUX valeurs : rouge (booléen), détail. [rend: 2]
        ⑥ `rassembler` puis, si demandé, `bilan_comparable`. ⑦ —. ⑧ un cas = une phrase. ⑨ —. ⑩ aucun.
        ⑪ rend la main. [sort: non]"""
        reuni, fautes = E.rassembler(ts, avec)
        if fautes:
            return True, "; ".join(fautes)[:300]
        if comparer and E.bilan_comparable(reuni) != E.bilan_comparable(un):
            a, b = E.bilan_comparable(reuni), E.bilan_comparable(un)
            return True, "différent du seul tenant sur : %s" % [k for k in a if a[k] != b[k]]
        return False, "sans faute%s, code %d" % (", égal au seul tenant" if comparer else "", reuni["code"])

    rendu["R1"] = reunion(tranches, False, True)
    rendu["R2"] = reunion(tranches + sabots, True)
    t = copy.deepcopy(tranches)
    t[1][1]["conformes"] = t[1][1]["conformes"][1:]
    rendu["S1"] = reunion(t, False)
    t = copy.deepcopy(tranches)
    t[2][1]["conformes"] = t[2][1]["conformes"] + [t[0][1]["conformes"][0]]
    rendu["S2"] = reunion(t, False)
    t = copy.deepcopy(tranches)
    t[1][1]["tranche"] = list(t[0][1]["tranche"])
    rendu["S3"] = reunion(t, False)
    t = copy.deepcopy(tranches)
    i = next(n for n, m in enumerate(t[0][1]["maillons"]) if E.NOTE_DE_CENTAINE in m[0])
    t[0][1]["maillons"][i] = [t[0][1]["maillons"][i][0], "EN ÉCHEC"]
    rendu["S4"] = reunion(t, False, True)
    s = copy.deepcopy(sabots)
    s[6][1]["sabotages"] = {}
    rendu["S5"] = reunion(tranches + s, True)
    s = copy.deepcopy(sabots)
    nom = list(s[3][1]["sabotages"])[0]
    s[3][1]["sabotages"][nom] = "SURVIT (VERT)"
    rendu["S6"] = reunion(tranches + s, True)
    bil, fautes = E.lire_les_bilans([("tranche qui a levé", "ÉPREUVE IMPOSSIBLE (R-734) : OSError: disque plein")])
    rendu["S7"] = (bool(fautes) or not bil, "; ".join(fautes)[:300])
    rendu["S8"] = reunion(tranches[:1] + tranches[2:], False)
    return rendu


def muter(remplacer, par, dossier):
    """Charge une copie du programme des centaines où `remplacer` (présent UNE fois) devient `par`.
    ① RÔLE — éteindre un contrôle du rassembleur. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — texte, remplacement,
    dossier temporaire. ④ CONDITIONS D'ENTRÉE — le texte est présent une fois (sinon ValueError : la mutation ne vise
    plus rien). ⑤ SORTIE — UNE valeur : le module muté. [rend: 1] ⑥ TRAITEMENT — copier, remplacer, `charger`.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. La copie mutée est posée sous `dossier`/tests/, à côté d'un lien « tests/outils »
    et d'un lien « programmes » vers ceux de la copie éprouvée : le programme des centaines calcule ses chemins depuis
    son propre emplacement (garde de « jouer » : dirname(__file__)/../programmes/ENCHAINER_LA_MOULINETTE.py ; outils :
    dirname(__file__)/outils). Posée nue sous `dossier`, elle cherchait `dossier`/../programmes et le chargement levait
    FileNotFoundError (certificat de main du 09-12-2026 à 09h55, tranche 9, superviseur R-759 du 09-12-2026). Le même
    montage que le programme des centaines pose lui-même pour ses voisins (ses liens « tests/outils » et
    « programmes »). ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit une copie et deux liens sous `dossier`.
    ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    texte = open(CHAINE, encoding="utf-8").read()
    if texte.count(remplacer) != 1:
        raise ValueError("mutation sans cible unique (%d) : %r" % (texte.count(remplacer), remplacer))
    voisins = os.path.join(dossier, "tests")
    if not os.path.isdir(voisins):
        os.makedirs(voisins)
        os.symlink(os.path.join(os.path.dirname(CHAINE), "outils"), os.path.join(voisins, "outils"))
        os.symlink(os.path.join(os.path.dirname(os.path.dirname(CHAINE)), "programmes"),
                   os.path.join(dossier, "programmes"))
    ch = os.path.join(voisins, "mute_%d.py" % abs(hash(remplacer)))
    with open(ch, "w", encoding="utf-8") as fh:
        fh.write(texte.replace(remplacer, par))
    return charger(ch, "mute_%d" % abs(hash(remplacer)))


def main(argv):
    """Le déroulé de l'en-tête ⑥. ① RÔLE — l'épreuve. ② CONTEXTE D'APPEL — `__main__`. ③ ENTRÉE — argv.
    ④ CONDITIONS D'ENTRÉE — en-tête ④. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — en-tête ⑥.
    ⑦ UNITÉ — —. ⑧ POURQUOI — en-tête ⑧. ⑨ CE QUI CLOCHE — en-tête ⑨. ⑩ EFFET — en-tête ⑩. ⑪ TERMINAISON — rend la
    main. [sort: non]"""
    args = [a for a in argv[1:] if not a.startswith("--")]
    if len(args) != 1 or not os.path.isdir(os.path.join(args[0], "programmes")):
        print(__doc__.split("① RÔLE")[0])
        return 2
    racine = os.path.abspath(args[0])
    dossier = next((a.split("=", 1)[1] for a in argv if a.startswith("--sorties=")), None)
    temporaire = tempfile.mkdtemp(prefix="reunion_e1_")
    t0 = time.time()
    rouge = False
    try:
        dossier = dossier or temporaire
        os.makedirs(dossier, exist_ok=True)
        E = charger(CHAINE, "centaines")
        print("ÉPREUVE DE LA RÉUNION DES TRANCHES D'E1 (lot E1GH ; A-923, A-1077, A-1144) — racine %s" % racine)
        # R0 — le découpage, pur
        r0 = []
        if tuple(E.famille_des_centaines(4)) != TEMOIN_FAMILLE_4:
            r0.append("famille de 4 différente du témoin travail-r505-E1b")
        f18 = E.famille_des_centaines(18)
        rangs, parts = [], []
        for o in f18:
            d = dict(x[2:].split("=", 1) for x in o if "=" in x)
            if "--saboter" in o:
                ks, ts = (int(x) for x in d["part-des-sabotages"].split(","))
                parts += [s[0] for s in (E.SABOTAGES_BEB + E.SABOTAGES_CENT)[ks - 1::ts]]
            else:
                k, t = (int(x) for x in d["tranche"].split(","))
                rangs += list(range(int(d["centaines"])))[k - 1::t]
        tous = [s[0] for s in E.SABOTAGES_BEB + E.SABOTAGES_CENT]
        if sorted(rangs) != list(range(E.CENT_FICHES)):
            r0.append("les tranches de fiches de la famille de 18 ne couvrent pas les %d rangs une fois chacun"
                      % E.CENT_FICHES)
        if sorted(parts) != sorted(tous):
            r0.append("les parts de sabotages de la famille de 18 ne couvrent pas les %d sabotages une fois chacun"
                      % len(tous))
        nf = sum(1 for o in f18 if "--saboter" not in o)
        print("  %s R0 découpage : famille de 4 = témoin ; famille de 18 = %d tranches de fiches (%d rangs) + %d parts "
              "de sabotages (%d sabotages)%s" % ("❌" if r0 else "✅", nf, len(rangs), len(f18) - nf, len(parts),
                                                  (" — " + "; ".join(r0)) if r0 else ""))
        rouge = rouge or bool(r0)
        # passages réels
        sorties = jouer_les_passages(racine, dossier)
        for nom, texte in sorties.items():
            print("  passage réel %-9s : %s · %s" % (nom, texte.rstrip().rsplit("\n", 1)[-1], next(
                (l for l in texte.splitlines() if l.startswith("VERDICT")), "pas de VERDICT")))
        lus, fautes = E.lire_les_bilans(list(sorties.items()))
        if fautes:
            print("ÉPREUVE IMPOSSIBLE (R-734) : %s" % "; ".join(fautes))
            return 2
        b = dict(lus)
        un, tranches = b["un_tenant"], [(n, b[n]) for n in ("T1", "T2", "T3")]
        sabots = bilans_des_sabotages(E, b["sabots"])
        print("  seul tenant : %d conforme(s), %d mutée(s), %d mise(s) à part, code %d ; tranches : %s" % (
            len(un["conformes"]), len(un["mutees"]), len(un["a_part"]), un["code"], ", ".join(
                "%s %d+%d code %d" % (n, len(x["conformes"]), len(x["mutees"]), x["code"]) for n, x in tranches)))
        cas = cas_et_sabotages(E, un, tranches, sabots)
        for nom in sorted(cas):
            r, det = cas[nom]
            bon = (not r) if nom.startswith("R") else r
            rouge = rouge or not bon
            print("  %s %s %s : %s" % ("✅" if bon else "❌", nom, ("tient" if not r else "ROUGE") if nom.startswith(
                "R") else ("MORD" if r else "SURVIT"), det))
        print("\n— MUTATIONS DU RASSEMBLEUR (chacune doit laisser passer SON sabotage) —")
        for nom, remplacer, par, vise in MUTATIONS:
            try:
                M = muter(remplacer, par, temporaire)
                c2 = cas_et_sabotages(M, un, tranches, sabots)
            except (ValueError, KeyError, IndexError, StopIteration) as e:
                print("  ❌ %s : NON JOUÉE — %s: %s" % (nom, type(e).__name__, e))
                rouge = True
                continue
            vue = not c2[vise][0]
            print("  %s %s → %s %s" % ("✅" if vue else "❌", nom, vise, "passe : la mutation est VUE" if vue else
                                       "rougit encore : le contrôle n'est pas isolé par son sabotage"))
            rouge = rouge or not vue
        print("\nDURÉE : %.0f s" % (time.time() - t0))
        print("VERDICT : %s" % ("TOUT TIENT" if not rouge else "NON CONFORME"))
        return 1 if rouge else 0
    except (OSError, LookupError, ValueError) as e:
        print("ÉPREUVE IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2
    finally:
        shutil.rmtree(temporaire, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
