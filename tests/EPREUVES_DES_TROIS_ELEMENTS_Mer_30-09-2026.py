#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_TROIS_ELEMENTS — Mer 30-09-2026 (Paris), refaite le Jeu 24-12-2026
DÉCIDÉ · Rôle : prouver que le contrôle du BACKLOG met en rouge toute ligne neuve mal écrite, compte seulement les anciennes, et que ce rouge arrive au rapport du soir ; et que chaque épreuve a des dents.
Quand l'appeler : avant toute livraison qui touche programmes/verif_backlog.py, ou `chemin_backlog` et le maillon 16 de
programmes/audit_ecosysteme.py (R-755 ②).

À QUOI ÇA SERT. Jean-Luc, 29-09-2026 à 22h09 : « trouve le moyen de systématiquement ajouter ces trois éléments en
en-tête de chaque future action ». Puis, le 24-12-2026 à 12h56, « 1 », à « Strict à partir d'aujourd'hui, avertissement
pour les anciennes » (R-757, A-1652). Le seuil est `PREMIERE_LIGNE_STRICTE`, LU dans programmes/verif_backlog.py.

LES ÉPREUVES, sur une COPIE du dépôt :
· Z0 le vrai BACKLOG : aucun ❌, code 0, et le compte annoncé égale le nombre de lignes « | A-n », compté ici à part ;
· Z1 le seuil est un vrai numéro à venir : aucune ligne du vrai BACKLOG qui l'atteint n'est mal écrite, et la première
  ligne qu'on ajoutera sera stricte ;
· E1 une ligne neuve bien écrite : aucun ❌ (serrée, sans espaces, ou portant « \\| » dans son texte aussi) ;
· N-<faute> pour chaque FAUTE du tableau FAUTES : ligne neuve → ❌ qui la nomme, avec la sorte attendue ;
· V-<faute> la même faute sur un ancien numéro libre → aucun ❌, code 0, et la ligne est nommée dans le ⚠ de sa sorte ;
· D1 un ancien numéro porté par deux lignes : ❌ · D2 un numéro neuf porté par deux lignes : ❌ ;
· D3 une ligne du tableau sans numéro lisible (« A-XXXX ») : ❌ · D4 la même, en dernière ligne ;
· T1 un second tableau plus bas qui cite une action : aucun ❌ · T2 une action de sept cases écrite là : ❌ ·
  T3 une ligne vide au milieu du tableau : UN ❌, tout reste compté · T5 un double et une ligne fautive derrière : ❌ · T4 plus d'en-tête « | ID | » : ❌ ;
· E11 le radar du soir montre le ❌ d'une ligne neuve, même derrière trois autres ;
· E15 le radar lit le BACKLOG de la racine et lui seul, pas une copie au nom daté plus tard ;
· E16 le BACKLOG manque à la racine, la copie reste : ❌ « ABSENT », et la copie n'est pas lue (A-1652) ;
· E17 le radar, sur le vrai BACKLOG : maillon 16 vert · E18 un autre BACKLOG désigné par DEPOT_CAC40, ou posé à
  /tmp/depot, n'est pas lu · E19 les avertissements du soir tiennent en 400 caractères.
La base des lignes ajoutées est la vraie ligne A-502 (R-732), dont seuls l'état et la faute changent.
LES SABOTAGES : chacun nomme l'épreuve qu'il doit faire rougir ; s'il ne la fait pas rougir, l'ensemble est NON CONFORME.
Ceux du contrôle ne rejouent pas les épreuves du radar (E11 à E19), sauf S1, qui les vise.

USAGE : python3 tests/EPREUVES_DES_TROIS_ELEMENTS_Mer_30-09-2026.py <racine du dépôt> [--saboter]
CODE : 0 si tout est vert sans sabotage et que chaque sabotage fait rougir l'épreuve qu'il vise ; 1 sinon.
"""
import importlib.util, os, re, shutil, subprocess, sys, tempfile

sys.dont_write_bytecode = True
_args = [a for a in sys.argv[1:] if not a.startswith("--")]
DEPOT = os.path.abspath(_args[0] if _args else ".")
VB, RAD = "programmes/verif_backlog.py", "programmes/audit_ecosysteme.py"
CHOIX_DU_BACKLOG = ('    p = os.path.abspath(os.path.join(PROJ, "BACKLOG_DECISIONS.md"))\n'
                    '    return p if os.path.isfile(p) else None')
MENER_AILLEURS = """
import builtins, os, runpy, sys
def mener(f):
    def g(p, *a, **k):
        if isinstance(p, str) and (p + "/").startswith("/tmp/depot/"):
            p = %r + p[len("/tmp/depot"):]
        return f(p, *a, **k)
    return g
os.stat, os.listdir, builtins.open = mener(os.stat), mener(os.listdir), mener(builtins.open)
sys.argv = sys.argv[1:]
sys.path.insert(0, os.path.dirname(sys.argv[0]))
runpy.run_path(sys.argv[0], run_name="__main__")
"""
DETOUR = ('    for c in (%s):\n        if c and os.path.isfile(os.path.join(c, "BACKLOG_DECISIONS.md")):\n'
          '            return os.path.join(c, "BACKLOG_DECISIONS.md")\n')
BASE_DE_PHRASE = "if not any(c.isalpha() for c in phrase) or len(phrase.split()) > MOTS_PAR_ELEMENT:"
RANGE = "if n>=PREMIERE_LIGNE_STRICTE: err.append("
SABOTAGES = {          # nom : (fichier, avant, après, épreuve qui doit rougir)
    "S1_neuve_jamais_rouge": (VB, RANGE, "if n>=PREMIERE_LIGNE_STRICTE: warn.append(", "E11"),
    "S2_seuil_trop_haut": (VB, "PREMIERE_LIGNE_STRICTE = ", "PREMIERE_LIGNE_STRICTE = 90000 + ", "Z1"),
    "S3_tout_accepte": (VB, '    t = (texte or "").strip()\n', '    return True\n    t = (texte or "").strip()\n', "N-sans_elements"),
    "S5_ancienne_rouge": (VB, RANGE, "if True: err.append(", "V-sans_elements"),
    "S6_seuil_trop_bas": (VB, "PREMIERE_LIGNE_STRICTE = ", "PREMIERE_LIGNE_STRICTE = 1600 or ", "Z0"),
    "S7_tete_ignoree": (VB, "    if not t.startswith(TROIS_ELEMENTS[0]):\n        return False\n    debuts", "    debuts", "N-pas_en_tete"),
    "S8_radar_trois_premieres": (RAD, "{' | '.join(_echecs) or _resume}", "{' | '.join(_alertes[:3]) or _resume}", "E11"),
    "S9_longueur_ignoree": (VB, BASE_DE_PHRASE, "if not any(c.isalpha() for c in phrase):", "N-enfouis"),
    "S10_tiret_ignore": (VB, "    if fin_tete < 0:\n        return False\n", "    if fin_tete < 0:\n        fin_tete = len(t)\n", "N-sans_tiret"),
    "S11_vide_accepte": (VB, BASE_DE_PHRASE, "if len(phrase.split()) > MOTS_PAR_ELEMENT:", "N-etiquette_seule"),
    "S12_lettre_ignoree": (VB, "if not any(c.isalpha() for c in phrase) or", "if not phrase or", "N-sans_lettre"),
    "S13_radar_date_la_plus_recente": (RAD, CHOIX_DU_BACKLOG,
        '    rel = trouve("BACKLOG_DECISIONS")\n    return os.path.abspath(os.path.join(PROJ, _le_plus_recent(rel))) if rel else None', "E15"),
    "S14_radar_repli_sur_une_copie": (RAD, CHOIX_DU_BACKLOG,
        '    rel = ["BACKLOG_DECISIONS.md"] if os.path.isfile(os.path.join(PROJ, "BACKLOG_DECISIONS.md")) '
        'else trouve("BACKLOG_DECISIONS")\n    return os.path.abspath(os.path.join(PROJ, rel[0])) if rel else None', "E16"),
    "S28_detour_par_la_variable": (RAD, CHOIX_DU_BACKLOG, DETOUR % 'os.environ.get("DEPOT_CAC40", ""),' + CHOIX_DU_BACKLOG, "E18"),
    "S29_detour_par_tmp_depot": (RAD, CHOIX_DU_BACKLOG, DETOUR % '"/tmp/depot", "/tmp/depot/d",' + CHOIX_DU_BACKLOG, "E18"),
    "S30_liste_entiere_au_rapport": (RAD, "                if len(_n) > 10:", "                if False:", "E19"),
    "S31_numero_cherche_au_bord": (VB, "(?:\\|[^|]*?|", "(?:\\|\\s*|", "N-numero_entoure"),
    "S32_derniere_ligne_oubliee": (VB, "    dedans=list(range(debut+2,fin))", "    dedans=list(range(debut+2,fin-1))", "D4"),
    "S33_tableau_jusqu_a_la_derniere_action": (VB, "    if debut is None: err.append(",
        "    fin=max(i for i,r in enumerate(lues) if r)+1\n    if debut is None: err.append(", "T1"),
    "S34_hors_du_tableau_ignoree": (VB, "        if r and i not in dedans and", "        if False and", "T2"),
    "S35_coupure_ignoree": (VB, " or r[1].lower() not in vus):", "):", "T2"),
    "S37_suite_ignoree": (VB, "    dedans+=suite\n", "", "T5"),
    "S38_coupure_tue": (VB, "    if suite: err.append(", "    if False: err.append(", "T3"),
    "S39_suite_prise_pour_un_autre_tableau": (VB, "        if any(lues[i:j]) and not", "        if False and not", "T3"),
    "S36_sans_entete_muet": (VB, "    if debut is None: err.append(", "    if debut is None: warn.append(", "T4"),
    "S15_ligne_courte_invisible": (VB, "    return int(m.group(1)), ", "    if len(re.findall(r' \\| ', ligne)) < 6:\n        return None\n    return int(m.group(1)), ", "N-quatre_cases"),
    "S16_cases_ignorees": (VB, "    if len(cases) != NOMBRE_DE_CASES:", "    if False:", "N-quatre_cases"),
    "S17_cases_en_trop_ignorees": (VB, "    if len(cases) != NOMBRE_DE_CASES:", "    if len(cases) < NOMBRE_DE_CASES:", "N-barre_dans_le_texte"),
    "S18_etat_ignore": (VB, "    if base not in STATUTS:", "    if False:", "N-etat_inconnu"),
    "S19_date_ignoree": (VB, "    if date_de_l_etat(etat) is None:", "    if False:", "N-sans_date"),
    "S20_date_impossible_acceptee": (VB, "        except ValueError:\n            continue", "        except ValueError:\n            return AUJ", "N-date_impossible"),
    "S21_preuve_ignoree": (VB, '    if base == "CLOSE" and preuve in', '    if False and preuve in', "N-close_sans_preuve"),
    "S22_numero_mal_ecrit_accepte": (VB, "    if cases[0] != aid:", "    if False:", "N-numero_en_gras"),
    "S23_doublon_ancien_tolere": (VB, "        if aid.lower() in vus: err", "        if aid.lower() in vus and n>=PREMIERE_LIGNE_STRICTE: err", "D1"),
    "S24_doublon_ignore": (VB, "        if aid.lower() in vus: err", "        if False: err", "D2"),
    "S25_sans_numero_ignoree": (VB, '        if not lues[i]:', "        if False:", "D3"),
    "S26_ancienne_tue": (VB, "            else: anciennes.setdefault(sorte,[]).append(aid)", "            else: pass", "V-sans_elements"),
    "S27_forme_exacte_exigee": (VB, 'r"^\\s*(?:\\|[^|]*?|[\\s*`~_\\[]*)\\bA-', 'r"^\\| A-', "N-serree_sans_elements"),
}
EB, SF, SP = "**EN BREF** :", "**SI ON LE FAIT** :", "**SI ON NE LE FAIT PAS** :"
BON_ETAT = "À FAIRE·24/12"


def fautes(corps):
    """Rend {faute : (sorte attendue, ligne à trou « %s » pour l'identifiant)}, à partir du texte de la vraie A-502."""
    sans = corps.split(" — ", 1)[1]
    def ligne(texte=corps, etat=BON_ETAT, preuve="—", fin=" | Chat | épreuve | — | "):
        return "| %s | " + texte.replace("%", "%%") + " | " + etat + fin + preuve + " |"
    TROIS, CASES, ETAT, DATE = "sans ses trois éléments en tête", "pas 7 cases", "état inconnu", "état sans date"
    return {
        "bonne": (None, ligne()),
        "bonne_close": (None, ligne(etat="CLOSE·24/12", preuve="commit")),
        "bonne_decidee": (None, ligne(etat="DÉCIDÉ·24/12")),
        "bonne_serree": (None, ligne().replace(" | ", "|").replace("| %s", "|%s")),
        "bonne_barre_echappee": (None, ligne(texte=corps + " a \\| b")),
        "sans_elements": (TROIS, ligne(texte=sans)),
        "serree_sans_elements": (TROIS, ligne(texte=sans).replace(" | ", "|").replace("| %s", "|%s")),
        "desordre": (TROIS, ligne(texte=f"{EB} x. {SP} z. {SF} y. — {sans}")),
        "element_manquant": (TROIS, ligne(texte=corps.replace(SP, "**SI ON NE FAIT RIEN** :", 1))),
        "enfouis": (TROIS, ligne(texte=f"{EB} x. {sans} {'mot ' * 90}{SF} y. {SP} z. — suite")),
        "etiquette_seule": (TROIS, ligne(texte=f"{EB} x. {SF} {SP} z. — {sans}")),
        "sans_tiret": (TROIS, ligne(texte=f"{EB} x. {SF} y. {SP} z. fin courte")),
        "pas_en_tete": (TROIS, ligne(texte=f"Texte d'abord. {EB} x. {SF} y. {SP} z. — suite")),
        "sans_lettre": (TROIS, ligne(texte=f"{EB} x. {SF} ... {SP} z. — {sans}")),
        "quatre_cases": (CASES, ligne(fin=" | ", preuve="Chat")),
        "trois_cases": (CASES, ligne(fin="", preuve="")),
        "barre_dans_le_texte": (CASES, ligne(texte=corps + " | coupure")),
        "etat_inconnu": (ETAT, ligne(etat="PROPOSÉ·24/12")),
        "etat_vide": (ETAT, ligne(etat="")),
        "sans_date": (DATE, ligne(etat="À FAIRE")),
        "date_impossible": (DATE, ligne(etat="À FAIRE·31/02")),
        "close_sans_preuve": ("CLOSE sans preuve", ligne(etat="CLOSE·24/12")),
        "en_retrait_sans_elements": (TROIS, "  " + ligne(texte=sans)),
        "tabulation_sans_elements": (TROIS, ligne(texte=sans).replace("| %s |", "|\t%s\t|", 1)),
        "sans_premiere_barre": (TROIS, ligne(texte=sans)[2:]),
        "gras_quatre_cases": (CASES, ligne(fin=" | ", preuve="Chat").replace("| %s |", "| **%s** |", 1)),
        "deux_cases": (CASES, "| %s | " + corps.replace("%", "%%") + " |"),
        "numero_entoure": ("numéro mal écrit", ligne().replace("| %s |", "| voir %s (neuf) |", 1)),
        "etat_fait": (ETAT, ligne(etat="FAIT·24/12")),
        "numero_en_gras": ("numéro mal écrit", ligne().replace("| %s |", "| **%s** |", 1)),
    }


def controler(r, lignes, en_bas="", remplacer=("", "")):
    """Écrit le vrai BACKLOG de la copie, plus `lignes` à la suite du tableau et `en_bas` en fin de fichier, à part ; rend (code, sortie)."""
    t = open(os.path.join(r, "BACKLOG_DECISIONS.md"), encoding="utf-8").read().replace(*remplacer) if remplacer[0] else \
        open(os.path.join(r, "BACKLOG_DECISIONS.md"), encoding="utf-8").read()
    f = os.path.join(r, "essai_du_backlog.md")
    open(f, "w", encoding="utf-8").write(ajouter(t, lignes) + en_bas)
    p = subprocess.run([sys.executable, "-B", os.path.join(r, VB), f], capture_output=True, text=True)
    os.remove(f)
    return p.returncode, p.stdout + p.stderr


def ajouter(t, lignes):
    L = t.split("\n")
    i = max(k for k, l in enumerate(L) if l.startswith("| A-"))
    return "\n".join(L[:i + 1] + list(lignes) + L[i + 1:])


def rouge(sortie, aid, sorte):
    return re.search(r"^  ❌ %s : %s" % (re.escape(aid), re.escape(sorte)), sortie, re.M) is not None


def detourne(r, t, fautive, radar):
    """Rend le rapport du radar quand DEPOT_CAC40, puis /tmp/depot, portent un BACKLOG fautif.

    Rien n'est écrit sous /tmp/depot, commun à toute la machine (superviseur du 24-12-2026, B3) : le vrai radar est lancé
    dans un Python où ce seul chemin mène à un dossier de l'épreuve. S29 prouve que le détour y serait vu."""
    ailleurs = os.path.join(os.path.dirname(r), "autre_depot")
    os.makedirs(ailleurs)
    try:
        open(os.path.join(ailleurs, "BACKLOG_DECISIONS.md"), "w", encoding="utf-8").write(ajouter(t, [fautive]))
        par_la_variable = radar(DEPOT_CAC40=ailleurs)
        return par_la_variable if "[16-Backlog] BACKLOG EN ÉCHEC" in par_la_variable else radar(par=(MENER_AILLEURS % ailleurs,))
    finally:
        shutil.rmtree(ailleurs, ignore_errors=True)


def epreuves(r, avec_le_radar):
    b = os.path.join(r, "BACKLOG_DECISIONS.md")
    t = open(b, encoding="utf-8").read()
    spec = importlib.util.spec_from_file_location("vb_de_la_copie", os.path.join(r, VB))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    S = m.PREMIERE_LIGNE_STRICTE
    numeros = [int(x) for x in re.findall(r"^\| A-(\d+)", t, re.M)]
    F = fautes(next(l for l in t.split("\n") if l.startswith("| A-502 | "))[len("| A-502 | "):].split(" | ")[0])
    res = []
    dire = lambda nom, ok: res.append((nom, bool(ok)))
    code, out = controler(r, [])
    dire("Z0 vrai BACKLOG : aucun ❌, code 0, %d lignes comptées" % len(numeros),
         code == 0 and "❌" not in out and "— %d actions au tableau" % len(numeros) in out)
    N = max(numeros) + 1            # la prochaine ligne qu'on écrira pour de vrai
    dire("Z1 la prochaine ligne, A-%d, est stricte (seuil A-%d)" % (N, S), N >= S)
    N = max(N, S)                   # la suite éprouve la règle, quel que soit le seuil
    bonnes = [k for k in F if F[k][0] is None]
    code, out = controler(r, [F[k][1] % ("A-%d" % (N + i)) for i, k in enumerate(bonnes)])
    dire("E1 lignes neuves bien écrites : aucun ❌", not re.search(r"❌ A-(%s) " % "|".join(str(N + i) for i in range(len(bonnes))), out))
    mal = [k for k in F if F[k][0]]
    _, out = controler(r, [F[k][1] % ("A-%d" % (N + i)) for i, k in enumerate(mal)])
    for i, k in enumerate(mal):
        dire("N-%s ligne neuve : ❌ « %s »" % (k, F[k][0]), rouge(out, "A-%d" % (N + i), F[k][0]))
    libres = [n for n in range(1, S) if n not in set(numeros)]
    code, out = controler(r, [F[k][1] % ("A-%d" % libres[i]) for i, k in enumerate(mal)])
    for i, k in enumerate(mal):
        avertie = re.search(r"^  ⚠ \d+ ligne\(s\) d'avant A-\d+ : %s : (.*)$" % re.escape(F[k][0]), out, re.M)
        dire("V-%s même faute, ancien numéro : ⚠, jamais ❌" % k,
             "❌ A-%d " % libres[i] not in out and avertie and "A-%d" % libres[i] in avertie.group(1).split(", "))
    dire("V anciennes fautives : code 0", code == 0)
    _, out = controler(r, [F["bonne"][1] % "A-502", F["bonne"][1] % ("A-%d" % N), F["bonne"][1] % ("A-%d" % N),
                           F["bonne"][1] % "A-XXXX", F["bonne"][1] % ("A-%d" % (N + 1))])
    dire("D1 ancien numéro porté par deux lignes : ❌", "❌ doublon au tableau : A-502 " in out)
    dire("D2 numéro neuf porté par deux lignes : ❌", "❌ doublon au tableau : A-%d " % N in out)
    dernier = controler(r, [F["bonne"][1] % "A-XXXX"])[1]
    dire("D4 la même, en toute dernière ligne : ❌", "sans numéro d'action lisible : « | A-XXXX" in dernier)
    dire("D3 ligne du tableau sans numéro lisible : ❌", "sans numéro d'action lisible : « | A-XXXX" in out)
    # un second tableau plus bas, qui CITE une action, et une phrase à barre : ce ne sont pas des lignes du tableau (B1)
    cite = "\n\n## DOSSIER D'ESSAI\n\n| Quoi | Fait |\n|---|---|\n| A-635 | fait |\n| autre | non |\n\nA-502 rend ceci | cela\n"
    code, out = controler(r, [], cite)
    dire("T1 second tableau plus bas, qui cite une action : aucun ❌", code == 0 and "❌" not in out)
    out = controler(r, [], cite.replace("| autre | non |", F["bonne"][1] % "A-635" + "\n| A-%d | fait |" % N))[1]
    dire("T2 dans ce second tableau, une action de sept cases, et un numéro inconnu : ❌",
         "❌ A-635 : ligne " in out and "❌ A-%d : ligne " % N in out)
    coupe = ("\n| A-700 |", "\n\n| A-700 |")      # une ligne vide au milieu du vrai tableau
    out = controler(r, [], "", coupe)[1]
    dire("T3 tableau coupé au milieu : UN seul ❌, qui le dit, et toutes les lignes comptées",
         out.count("❌") == 1 and "  ❌ tableau coupé à la ligne " in out and "— %d actions au tableau" % len(numeros) in out)
    out = controler(r, [F["quatre_cases"][1] % "A-635", F["quatre_cases"][1] % ("A-%d" % N)], "", coupe)[1]
    dire("T5 derrière la coupure : un double de quatre cases et une ligne neuve fautive restent ❌",
         "❌ doublon au tableau : A-635 " in out and rouge(out, "A-%d" % N, "pas 7 cases"))
    dire("T4 en-tête « | ID | » absent : ❌", "  ❌ en-tête « | ID | » introuvable" in controler(r, [], "", ("| ID | Action", "| Numéro | Action"))[1])
    if not avec_le_radar:
        return res
    radar = lambda par=(), **plus: subprocess.run([sys.executable, "-B"] + (["-c", par[0]] if par else []) + [os.path.join(r, RAD), r], capture_output=True, text=True,
                                   cwd=r, timeout=900, env=dict(os.environ, TMPDIR=os.path.dirname(r), **plus)).stdout
    faute = F["sans_elements"][1]
    derniere, autre = "A-%d" % (N + 3), "A-%d" % (N + 9)
    copie = os.path.join(r, "etudes", "BACKLOG_DECISIONS_COPIE_DE_L_EPREUVE_Jeu_31-12-2099.md")
    try:
        o = radar()
        dire("E17 radar, vrai BACKLOG : maillon 16 vert", re.search(r"^✅ \[16-Backlog\]", o, re.M))
        seize = [l for l in o.split("\n") if "[16-Backlog]" in l]
        dire("E19 radar : aucune ligne du maillon 16 ne dépasse 400 caractères, et le compte y est",
             seize and max(map(len, seize)) <= 400 and re.search(r"⚠ \d+ ligne\(s\) d'avant A-\d+ : sans ses trois.*… et \d+ autres", o))
        o = detourne(r, t, faute % autre, radar)
        dire("E18 radar : DEPOT_CAC40 et /tmp/depot portent un autre BACKLOG : aucun n'est lu",
             re.search(r"^✅ \[16-Backlog\]", o, re.M) and autre not in o)
        open(b, "w", encoding="utf-8").write(ajouter(t, [faute % ("A-%d" % (N + i)) for i in range(4)]))
        dire("E11 radar : le ❌ de la quatrième ligne neuve arrive au rapport", "❌ %s : sans ses trois" % derniere in radar())
        open(copie, "w", encoding="utf-8").write(ajouter(t, [faute % autre]))
        o = radar()
        dire("E15 radar : le BACKLOG de la racine est lu, pas la copie au nom daté plus tard",
             "❌ %s : sans ses trois" % derniere in o and autre not in o)
        os.remove(b)
        o = radar()
        dire("E16 radar : BACKLOG absent de la racine, copie ailleurs : ❌ ABSENT, copie non lue",
             re.search(r"^❌ \[16-Backlog\] BACKLOG_DECISIONS.md ABSENT de la racine", o, re.M)
             and "BACKLOG ABSENT" in o and autre not in o)
    finally:
        open(b, "w", encoding="utf-8").write(t)
        if os.path.exists(copie):
            os.remove(copie)
    return res


def main():
    bon = True
    d = tempfile.mkdtemp(prefix="trois_elements_")
    try:
        r = os.path.join(d, "r")
        shutil.copytree(DEPOT, r, ignore=shutil.ignore_patterns(".git", "_site_travail", "__pycache__"))
        res = epreuves(r, True)
        rouges = [n for n, ok in res if not ok]
        print("== sans sabotage : %d vertes, %d rouges" % (len(res) - len(rouges), len(rouges)))
        for n in rouges:
            print("     ROUGE " + n)
        bon = not rouges
        for nom, (f, avant, apres, cible) in (SABOTAGES.items() if "--saboter" in sys.argv else ()):
            p = os.path.join(r, f)
            t = open(p, encoding="utf-8").read()
            if t.count(avant) != 1:
                print("== %s : INAPPLICABLE, ancre trouvée %d fois — l'épreuve ne prouve plus rien" % (nom, t.count(avant)))
                bon = False
                continue
            open(p, "w", encoding="utf-8").write(t.replace(avant, apres))
            try:
                tombees = [n.split()[0] for n, ok in epreuves(r, f == RAD or cible.startswith("E")) if not ok]
            finally:
                open(p, "w", encoding="utf-8").write(t)
            mord = cible in tombees and cible not in [n.split()[0] for n in rouges]
            bon = bon and mord
            print("== %s : %s · vise %s · %d rouge(s) : %s" % (nom, "mord" if mord else "⚠ NE MORD PAS", cible, len(tombees), " ".join(tombees)[:150]))
    finally:
        shutil.rmtree(d, ignore_errors=True)
    print("VERDICT :", "tout est conforme" if bon else "NON CONFORME")
    return 0 if bon else 1


if __name__ == "__main__":
    sys.exit(main())
