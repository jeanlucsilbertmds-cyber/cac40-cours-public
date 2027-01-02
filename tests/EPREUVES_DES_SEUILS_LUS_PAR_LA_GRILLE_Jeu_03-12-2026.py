#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DES SEUILS LUS PAR LA GRILLE — chaque clé que lit la grille de validation est dans la table de la loi de
référence, avec la même valeur. Jeudi 03-12-2026 (lot M1FUS10). Simulation uniquement : aucun cours, aucun ordre.

LE SENS EN TÊTE — Exigence B1 du superviseur R-759 du 03-12-2026 (décision du Chat par délégation, A-1160 et A-1184) :
la clé `refutation_borne_haute` manquait à la table que lit la porte du juge (table du REGISTRE, version 1, recouverte
par donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv) ; RÉFUTÉE était donc INATTEIGNABLE par la porte réelle, et
seules les épreuves, avec leur table synthétique, l'atteignaient. Le lot M1FUS9 avait trouvé la même dérive sur la PBO
(0,05 lu, 0,30 décidé, A-1157). Une réparation clé par clé ne voit pas la suivante : cette épreuve pose la PROPRIÉTÉ.
Pour CHAQUE clé que `MODULE_JUGEMENT.grille_de_validation` lit (relevée dans son arbre syntaxique, jamais énumérée ici),
la table de la porte (REGISTRE + fichier des seuils en attente, dans l'ordre de la porte) et la table de la loi de
référence (le corps de R-505 v2, copie CONTRATS.LOI_R505_V2_EN_ATTENTE_D_I1) portent LE MÊME NOMBRE.

① RÔLE — Rougir dès qu'une clé lue par la grille manque à la porte, manque à la loi, ou n'y vaut pas la même chose.
② CONTEXTE D'APPEL — À la main ; la certification (`programmes/CERTIFIER_LA_VERSION.py` lance chaque fichier de tests/
  avec la racine, puis avec « --saboter »).
③ ENTRÉE — `<racine> [--saboter]`.
④ CONDITIONS D'ENTRÉE — Sous la racine : programmes/MODULE_JUGEMENT.py, CONTRATS_DES_FICHIERS.py,
  gouvernance/REGISTRE_REGLES.md, le fichier des seuils en attente, la copie de la loi.
⑤ SORTIE — Le code de sortie : 0 tout vert (et, avec --saboter, chaque sabotage a rougi P1) ; 1 un cas rouge ou un
  sabotage resté vert ; 2 un fichier manque ou l'usage est faux (R-734). Une ligne par cas.
  [rend: 1]
⑥ TRAITEMENT — P0 calibre le relevé des clés sur des clés connues (cas qui doit trouver, cas qui doit échouer) · P1 la
  propriété sur les vrais fichiers · P2 la porte réelle rend RÉFUTÉE à une stratégie perdante franche, et plus jamais
  sans la ligne du fichier · P3 chaque seuil écrit dans la loi ET dans le fichier : une valeur changée dans la loi seule est
  une faute de CONTROLER_LA_GRILLE.controler, donc la porte se ferme (LR-2, 01-01-2027) · --saboter : S1 la clé retirée de la table de la porte (l'état d'avant ce lot), S2 la PBO
  remise à 0,05 dans la table de la porte, S3 la valeur de la loi changée, S4 (lot V) le niveau de RÉFUTÉE remis à
  0,05 d'un seul côté dans la table de la porte (la lecture « fourchette à 90 % » d'avant le lot V) ; chacun doit
  rougir P1.
  LOT V (03-12-2026, A-1074 lu au sens standard, DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160 ③) : une case de la loi qui
  dit « fourchette à N % » donne l'alpha TOTAL d'une fourchette BILATÉRALE ; la porte porte UN CÔTÉ, (1 − N ÷ 100) ÷ 2
  (« 0,05 (fourchette à 95 %) » → 0,025). La règle est une PROPRIÉTÉ du texte de la case (`nombre_attendu_a_la_porte`),
  jamais une liste de clés.
⑦ UNITÉ — Des nombres sans unité (probabilités, multiplicateurs) ; « N % » vaut N ÷ 100.
⑧ POURQUOI — B1 du superviseur ; R-708 (un chiffre écrit à deux endroits diverge) ; R-731 (une épreuve qui reste verte
  sans ce qu'elle teste est une décoration).
⑨ CE QUI CLOCHE — ① Les clés RETIRÉES par la loi (valeur « — ») et encore lues par la porte (aujourd'hui `voisins`,
  `frais_doubles`, drapeaux de la version 1 retirés par A-1066 et A-1068) sont SIGNALÉES, pas rouges : les retirer du
  code demande l'accord de Jean-Luc (R-751 ⑩). ①bis Les clés du domaine « rôle » (DOMAINES_DES_CLES_DE_LA_TABLE de
  MODULE_JUGEMENT : `borne_basse_du_gain`, `creux_un_jeton` le 03-12-2026) disent CONDITION ou AFFICHAGE, pas un seuil :
  elles sont montrées (RÔLE), hors de la propriété ; mesuré le 03-12-2026 : absentes des deux tables (Q-G2, Q-G3). ② Une clé renommée par la loi est retrouvée par sa SOURCE : la ligne du
  corps qui cite « <clé> de la version 1 » (aujourd'hui `epoque_perdante` → `type_de_marche_perdant`, « au seuil de
  5 % »). ③ Le nombre comparé est le PREMIER nombre de la case, suivi ou non de « % » et de « ÷ k » : une case qui
  mettrait sa valeur ailleurs tromperait la lecture. ④ L'ordre de construction de la table de la porte est recopié de
  JUGER_UNE_FICHE (deux appels) : si la porte change d'ordre, cette épreuve ne le voit pas. ⑤ Les clés lues par une
  fonction que la grille appelle hors de MODULE_JUGEMENT ne sont pas relevées. ⑥ Depuis le 01-01-2027, la loi de référence EST
  le REGISTRE (A-1679) : P1 ne compare plus deux textes que pour les clés du fichier en attente ; pour les autres, il compare
  le REGISTRE à lui-même et ne prouve que leur présence. Une valeur changée au REGISTRE se voit à l'empreinte de la grille.
⑩ EFFET — Lit des fichiers ; P3 écrit une loi changée dans un dossier temporaire, effacé.
⑪ TERMINAISON — Rend la main ; aucun appel externe.
"""
import ast
import importlib.util
import os
import re
import sys
import tempfile

NOMBRE = re.compile(r"(\d+(?:[  ]\d{3})*(?:[,.]\d+)?)\s*(%)?\s*(÷\s*k)?")


def charger(chemin, nom):
    """Charge un programme par son chemin.
    ① RÔLE — Lire les programmes de la racine donnée, jamais ceux d'ailleurs. ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — le chemin, un nom de module. ④ CONDITIONS D'ENTRÉE — le fichier existe. ⑤ SORTIE — UNE valeur : le module.
    [rend: 1] ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — —. ⑧ POURQUOI — R-708. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — exécute le
    module. ⑪ TERMINAISON — Rend la main ou lève. [sort: non]"""
    sp = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(sp)
    sys.modules[nom] = m
    sp.loader.exec_module(m)
    return m


def cles_lues_par_la_grille(texte_du_module):
    """Rend les clés de table que lit `grille_de_validation`, directement ou par les fonctions du module qu'elle appelle.

    ① RÔLE — Relever les clés dans le CODE, jamais dans une liste écrite ici (une liste se périme).
    ② CONTEXTE D'APPEL — P0, P1.
    ③ ENTRÉE — le texte de MODULE_JUGEMENT.py.
    ④ CONDITIONS D'ENTRÉE — le texte se lit en Python.
    ⑤ SORTIE — UNE valeur : l'ensemble des clés.
      [rend: 1]
    ⑥ TRAITEMENT — ① les fonctions du premier niveau du module · ② depuis `grille_de_validation`, fermeture par les
      appels de fonctions du module · ③ dans chacune : `seuil_de_la_loi(x, "K", …)`, `role_du_controle(x, "K")`,
      `table.get("K", …)`, `table["K"]`, `"K" in table`.
    ⑦ UNITÉ — Des noms de clés.
    ⑧ POURQUOI — B1.
    ⑨ CE QUI CLOCHE — Une clé lue par une variable (`seuil_de_la_loi(t, nom)`) n'est pas relevée.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    arbre = ast.parse(texte_du_module)
    defs = {n.name: n for n in arbre.body if isinstance(n, ast.FunctionDef)}
    vus, pile, cles = set(), ["grille_de_validation"], set()
    while pile:
        nom = pile.pop()
        if nom in vus or nom not in defs:
            continue
        vus.add(nom)
        for n in ast.walk(defs[nom]):
            if isinstance(n, ast.Call):
                f = n.func.id if isinstance(n.func, ast.Name) else (n.func.attr if isinstance(n.func, ast.Attribute)
                                                                    else None)
                if f in defs:
                    pile.append(f)
                if f in ("seuil_de_la_loi", "role_du_controle") and len(n.args) >= 2 \
                        and isinstance(n.args[1], ast.Constant) and isinstance(n.args[1].value, str):
                    cles.add(n.args[1].value)
                if f == "get" and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) \
                        and n.func.value.id == "table" and n.args and isinstance(n.args[0], ast.Constant):
                    cles.add(n.args[0].value)
            if isinstance(n, ast.Subscript) and isinstance(n.value, ast.Name) and n.value.id == "table" \
                    and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str):
                cles.add(n.slice.value)
            if isinstance(n, ast.Compare) and isinstance(n.left, ast.Constant) and isinstance(n.left.value, str) \
                    and any(isinstance(o, ast.In) for o in n.ops) \
                    and any(isinstance(c, ast.Name) and c.id == "table" for c in n.comparators):
                cles.add(n.left.value)
    return cles


def nombre_de_la_case(valeur):
    """Rend (nombre, « ÷ k » ou non) du premier nombre d'une case, ou None si la case n'en porte pas.
    ① RÔLE — Comparer deux écritures d'un seuil (« 0,30 » et « 0,30, FIGÉ (banc B2…) » ; « 5 % » et « 0,05 »).
    ② CONTEXTE D'APPEL — `confronter`. ③ ENTRÉE — le texte de la case. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : (float, bool) ou None. [rend: 1] ⑥ TRAITEMENT — premier nombre (milliers séparés par une
    espace admis, virgule ou point), « % » divise par 100, « ÷ k » noté. ⑦ UNITÉ — sans unité. ⑧ POURQUOI — B1.
    ⑨ CE QUI CLOCHE — voir ⑨ ③ du programme. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    m = NOMBRE.search(valeur or "")
    if not m or (valeur or "").strip().startswith("—"):
        return None
    x = float(re.sub(r"[  ]", "", m.group(1)).replace(",", "."))
    return (round(x / 100 if m.group(2) else x, 12), bool(m.group(3)))


FOURCHETTE = re.compile(r"fourchette\s+à\s+(\d+(?:[,.]\d+)?)\s*%")


def nombre_attendu_a_la_porte(valeur_de_la_loi):
    """Rend (nombre, « ÷ k » ou non) que la porte doit porter pour une case de la loi, ou None sans nombre.

    ① RÔLE — Lire une case de la loi comme la porte doit l'appliquer : une « fourchette à N % » est bilatérale, la porte
      en porte UN côté (lot V, 03-12-2026 ; A-1074, « même la fourchette haute à 95 % du gain moyen est sous zéro »,
      lue au sens standard : alpha 0,05 partagé, 0,025 par côté — DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160 ③).
    ② CONTEXTE D'APPEL — `confronter`, P2.
    ③ ENTRÉE — le texte de la case de la loi.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : (float, bool) ou None.
      [rend: 1]
    ⑥ TRAITEMENT — ① « fourchette à N % » dans la case → ((1 − N ÷ 100) ÷ 2, False) · ② sinon `nombre_de_la_case`.
    ⑦ UNITÉ — sans unité.
    ⑧ POURQUOI — La loi écrit l'alpha total (« 0,05 (fourchette à 95 %…) ») ; la grille compare une probabilité d'UN
      côté (`probabilite_epoque_perdante`, unilatérale) : recopier 0,05 faisait une fourchette à 90 %.
    ⑨ CE QUI CLOCHE — Le premier nombre de la case (0,05) n'est pas confronté au N % : une case « 0,10 (fourchette à
      95 %) » serait lue 0,025 sans alerte.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    m = FOURCHETTE.search(valeur_de_la_loi or "")
    if m and not (valeur_de_la_loi or "").strip().startswith("—"):
        return (round((1.0 - float(m.group(1).replace(",", ".")) / 100.0) / 2.0, 12), False)
    return nombre_de_la_case(valeur_de_la_loi)


def confronter(cles, table_porte, table_loi, domaines=None):
    """Rend, pour chaque clé, (état, détail) : VERT, SIGNALÉE (retirée par la loi, encore lue) ou ROUGE.
    ① RÔLE — La propriété B1. ② CONTEXTE D'APPEL — P1 et les sabotages. ③ ENTRÉE — les clés, les deux tables
    ({clé : {valeur, sens, source}}), `domaines` (MODULE_JUGEMENT.DOMAINES_DES_CLES_DE_LA_TABLE). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : {clé : (état, détail)}.
    [rend: 1] ⑥ TRAITEMENT — ⓪ clé du domaine « rôle » → RÔLE, hors propriété · ① la ligne de la loi : la clé elle-même, sinon la ligne dont la SOURCE cite
    « <clé> de la version 1 » · ② absente de la loi → ROUGE · ③ valeur de la loi sans nombre (« — ») → SIGNALÉE ·
    ④ absente de la porte, ou sans nombre → ROUGE · ⑤ nombres ou « ÷ k » différents → ROUGE. ⑦ UNITÉ — —.
    ⑧ POURQUOI — B1. ⑨ CE QUI CLOCHE — voir le ⑨ du programme. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    rendu = {}
    for c in sorted(cles):
        if (domaines or {}).get(c) == "rôle":
            rendu[c] = ("RÔLE", "rôle d'un contrôle (Q-G2, Q-G3), pas un seuil : porte « %s », loi « %s »"
                        % ((table_porte.get(c) or {}).get("valeur", "absente"),
                           (table_loi.get(c) or {}).get("valeur", "absente")))
            continue
        loi = table_loi.get(c)
        nom_loi = c
        if loi is None:
            for k, v in table_loi.items():
                if re.search(r"\b%s de la version 1\b" % re.escape(c), v.get("source", "")):
                    loi, nom_loi = v, k
                    break
        if loi is None:
            rendu[c] = ("ROUGE", "absente de la table de la loi")
            continue
        n_loi = nombre_attendu_a_la_porte(loi["valeur"])   # lot V : « fourchette à N % » → un côté
        porte = table_porte.get(c)
        if n_loi is None:
            rendu[c] = ("SIGNALÉE", "retirée par la loi (« %s »), encore lue par la porte (« %s »)"
                        % (loi["valeur"][:30], (porte or {}).get("valeur", "absente")[:40]))
            continue
        if porte is None:
            rendu[c] = ("ROUGE", "absente de la table de la porte ; la loi dit « %s »" % loi["valeur"][:60])
            continue
        n_porte = nombre_de_la_case(porte["valeur"])
        if n_porte != n_loi:
            rendu[c] = ("ROUGE", "porte « %s » %s ≠ loi « %s » %s" % (porte["valeur"][:30], n_porte,
                                                                    loi["valeur"][:40], n_loi))
            continue
        rendu[c] = ("VERT", "%s = %s%s" % (n_porte, n_loi, "" if nom_loi == c else " (loi : %s)" % nom_loi))
    return rendu


def tables(racine, J, C):
    """Rend (table de la porte, table de la loi de référence).
    ① RÔLE — Construire la table comme la porte (JUGER_UNE_FICHE, « ①ter LA TABLE DE LA LOI ») et lire celle du
    corps. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la racine, MODULE_JUGEMENT, CONTRATS. ④ CONDITIONS D'ENTRÉE — les
    fichiers existent. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — REGISTRE puis fichier des seuils en attente
    par-dessus ; loi : `table_de_la_loi` sur la copie du corps. ⑦ UNITÉ — —. ⑧ POURQUOI — B1. ⑨ CE QUI CLOCHE — voir
    ⑨ ④ du programme. ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main ou lève. [sort: non]"""
    porte = {}
    with open(os.path.join(racine, "gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as f:
        porte.update(J.table_de_la_loi(f.read()))
    porte.update(J.table_des_seuils_en_attente(racine))
    with open(os.path.join(racine, C.LOI_R505_V2_EN_ATTENTE_D_I1), encoding="utf-8") as f:
        loi = J.table_de_la_loi(f.read())
    return porte, loi


def main(argv):
    """Rend le code de sortie.
    ① RÔLE — Jouer P0, P1, P2 et les sabotages. ② CONTEXTE D'APPEL — `__main__`. ③ ENTRÉE — argv. ④ CONDITIONS D'ENTRÉE
    — voir l'en-tête. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — voir l'en-tête. ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Affiche. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    if len(argv) < 2 or not os.path.isdir(argv[1]) or any(a != "--saboter" for a in argv[2:]):
        print(__doc__.split("① RÔLE")[0])
        return 2
    racine = os.path.abspath(argv[1])
    try:
        sys.path.insert(0, os.path.join(racine, "programmes"))
        C = charger(os.path.join(racine, "programmes", "CONTRATS_DES_FICHIERS.py"), "CONTRATS_DES_FICHIERS")
        J = charger(os.path.join(racine, "programmes", "MODULE_JUGEMENT.py"), "MODULE_JUGEMENT")
        texte = open(os.path.join(racine, "programmes", "MODULE_JUGEMENT.py"), encoding="utf-8").read()
        porte, loi = tables(racine, J, C)
    except (OSError, ValueError, SyntaxError) as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s : %s" % (type(e).__name__, e))
        return 2
    rouges = []

    def ok(nom, vrai, detail):
        """Affiche un cas. ① RÔLE — une ligne par cas. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — nom, booléen, détail.
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — affiche, note le rouge. ⑦ UNITÉ — —.
        ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        print("  %s %s — %s" % ("VERT " if vrai else "ROUGE", nom, detail))
        if not vrai:
            rouges.append(nom)

    cles = cles_lues_par_la_grille(texte)
    # P0 — LE RELEVÉ CALIBRÉ : il trouve les clés connues (lues par seuil_de_la_loi, par _voisins_exiges via table.get)
    # et ne trouve pas une clé que la grille ne lit pas (`embargo_sans_duree`, lue par embargo_de_la_strategie seule)
    connues = {"refutation_borne_haute", "surapprentissage_maximum", "seuil_du_hasard", "voisins", "frais_doubles"}
    ok("P0 relevé des clés calibré", connues <= cles and "embargo_sans_duree" not in cles,
       "%d clés : %s" % (len(cles), ", ".join(sorted(cles))))
    # P1 — LA PROPRIÉTÉ sur les vrais fichiers
    dom = J.DOMAINES_DES_CLES_DE_LA_TABLE
    r = confronter(cles, porte, loi, dom)
    for c, (etat, d) in r.items():
        print("     %-32s %-8s %s" % (c, etat, d))
    signalees = sorted(c for c, (e, _d) in r.items() if e == "SIGNALÉE")
    ok("P1 chaque clé lue par la grille est dans la loi, avec la même valeur",
       not any(e == "ROUGE" for e, _d in r.values()),
       "rouges %s · SIGNALÉES (retirées par la loi, encore lues : accord de Jean-Luc requis, R-751 ⑩) %s"
       % (sorted(c for c, (e, _d) in r.items() if e == "ROUGE"), signalees))
    # P2 — LA PORTE RÉELLE ATTEINT RÉFUTÉE (seuil lu dans SA table), et plus jamais sans la ligne du fichier
    niveau, raison = J.seuil_de_la_loi(porte, "refutation_borne_haute")
    sans = {k: v for k, v in porte.items() if k != "refutation_borne_haute"}
    niveau_sans, _r = J.seuil_de_la_loi(sans, "refutation_borne_haute")
    attendu = nombre_attendu_a_la_porte(loi["refutation_borne_haute"]["valeur"])   # lot V : 0,025, lu dans la loi
    ok("P2 seuil de la voie RÉFUTÉE lu dans la table de la porte réelle, un côté de la fourchette de la loi",
       attendu is not None and niveau == attendu[0] and niveau_sans is None,
       "avec le fichier %s %s · attendu %s · sans la ligne %s" % (niveau, raison, attendu, niveau_sans))
    # P3 — LR-2 (01-01-2027) : TOUS les seuils écrits dans la loi ET dans le fichier, y compris ceux que P1 ne voit pas (lus
    # hors de la grille de validation). Par le contrôle entier, comme la porte : sain, aucune faute ; loi changée, une par clé
    G = charger(os.path.join(racine, "programmes", "CONTROLER_LA_GRILLE.py"), "CONTROLER_LA_GRILLE_p3")
    doubles = sorted(set(loi) & set(J.table_des_seuils_en_attente(racine)))
    chemin_loi = os.path.join(racine, C.LOI_R505_V2_EN_ATTENTE_D_I1)
    backlog = os.path.join(racine, C.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1)
    texte_loi = open(chemin_loi, encoding="utf-8").read()
    change = re.sub(r"(?m)^(\s*\| (?:%s) \| )[^|]*( \|)" % "|".join(map(re.escape, doubles)), r"\g<1>0,11\2", texte_loi)
    with tempfile.TemporaryDirectory(prefix="seuils_p3_") as d:
        f_loi = os.path.join(d, "loi.md")
        with open(f_loi, "w", encoding="utf-8") as f:
            f.write(change)
        nommees = {nom: sorted(c for c in doubles if any("le seuil « %s » vaut" % c in x for x in
                                                         G.controler(racine, source_loi=s, source_backlog=backlog)["fautes"]))
                   for nom, s in (("saine", chemin_loi), ("changée", f_loi))}
    ok("P3 un seuil changé dans la loi et pas dans le fichier ferme la porte, pour chaque clé écrite aux deux endroits",
       nommees == {"saine": [], "changée": doubles}, "%d clé(s) en double : %s · loi saine : %s · loi changée : %s"
       % (len(doubles), ", ".join(doubles), nommees["saine"], nommees["changée"]))
    if "--saboter" in argv:
        sabotages = {
            "S1_cle_retiree_de_la_porte": (sans, loi),
            "S2_pbo_remise_a_0_05": (dict(porte, surapprentissage_maximum=dict(porte["surapprentissage_maximum"],
                                                                               valeur="0,05")), loi),
            "S3_valeur_de_la_loi_changee": (porte, dict(loi, refutation_borne_haute=dict(
                loi["refutation_borne_haute"], valeur="0,10 (fourchette à 90 %)"))),
            # lot V : la lecture d'avant (0,05 d'un seul côté, fourchette à 90 %) remise à la porte
            "S4_refutation_remise_a_0_05_d_un_cote": (dict(porte, refutation_borne_haute=dict(
                porte["refutation_borne_haute"], valeur="0,05")), loi),
        }
        for nom, (tp, tl) in sabotages.items():
            mord = any(e == "ROUGE" for e, _d in confronter(cles, tp, tl, dom).values())
            print("  %s %s" % ("MORD       " if mord else "NE MORD PAS", nom))
            if not mord:
                rouges.append(nom)
    print("VERDICT : %s" % ("tout est conforme" if not rouges else "ÉCHEC — %s" % rouges))
    return 1 if rouges else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
