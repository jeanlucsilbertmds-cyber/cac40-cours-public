#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVE_DE_LA_CARTE_DU_CIRCUIT — Sam 21-11-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Épreuve COURTE (quelques secondes) de programmes/FABRIQUER_LA_CARTE_DU_CIRCUIT.py, le programme qui
fabrique etudes/CARTE_DU_CIRCUIT.md depuis le seul code (décision de Jean-Luc du 21-11-2026 à 14h36, « 1 », A-963).
Elle prouve que la carte SUIT le code et qu'elle ROUGIT sur un trou, sur le VRAI fichier de tâches (R-732) :
C1 la carte du vrai dépôt nomme chaque programme que le vrai collecte_abc.yml lance (relevé ici par une lecture
indépendante, ligne à ligne, sans YAML), s'ouvre par « FABRIQUÉE — ne pas éditer » et porte les trois marquages
(AUTOMATIQUE pour le soir, À LA MAIN et ATTEND JEAN-LUC pour la moulinette — vrais le 25-11-2026) ; C2 le vrai pas « Calculer la
meteo du marche » retiré du fichier de tâches → la carte change et ne nomme plus METEO_DU_MARCHE.py ; C3 le vrai
programme METEO_DU_MARCHE.py privé de son élément ① → code 1, anomalie nommée ; C4 le même programme renommé → code 1,
« INTROUVABLE » ; C5 le fichier de tâches absent → code 2, rien d'écrit (R-734).
ÉTAPES INTERNES DE LA MOULINETTE (ajout du 21-12-2026 : l'épreuve était rouge depuis le 26-11-2026, quand le commit
c37623a529 a ajouté l'étape « declarer », qui appelle V.declarer_la_famille au lieu de lancer un programme). C1 exige
aussi que la carte du vrai dépôt porte la vraie étape interne ETAPE_INTERNE (« declarer ») comme ÉTAPE INTERNE, avec
l'appel APPEL_INTERNE (« V.declarer_la_famille »). C6 la même étape RENOMMÉE dans l'enchaîneur (EXIGEES et `faire`) →
code 0, et la carte porte l'appel sous le nouveau nom : la reconnaissance tient à une propriété du code, pas au nom de
l'étape. C7 l'appel retiré de la branche (remplacé par « True ») → la branche n'a plus NI programme NI appel → code 1,
anomalie nommée : l'anomalie reste réservée à ce cas, et elle mord encore. C8 (superviseur R-759 du 21-12-2026) : le
programme de la vraie étape ETAPE_A_PROGRAMME (« trier ») sorti de sa branche en constante (sa chaîne remplacée par le
nom TRIEUR) → la branche ne garde que la comptabilité commune (V.temoigner) → code 1, anomalie « AUCUN PROGRAMME LU »
nommée : une étape qui a perdu son programme ne passe pas pour interne. C9 : la même chose sur la vraie étape
« juger » (branche finale « else », chaîne PROG_JUGE remplacée par le nom JUGE) ; sa branche appelle aussi des
fonctions PROPRES (V.lire, V.norme, KR.ecrire_le_releve_des_morceaux) : elle tombe quand même en anomalie parce
qu'elle appelle AUSSI la comptabilité commune (V.temoigner). C9 sépare la règle retenue (« aucun appel commun ») de
la règle plus faible « au moins un appel propre » (sabotage S12), qui la laissait passer pour interne en silence.
C10 (superviseur R-759 n°2, sonde P6b) : « juger » perd sa chaîne (JUGE) ET son V.temoigner (ligne TEMOIN_JUGE remplacée
par « pass ») → elle n'appelle plus aucune fonction commune de V, mais encore `lancer` et `options_de_cours`, fonctions
locales de l'enchaîneur que les branches à programme appellent → code 1, anomalie « AUCUN PROGRAMME LU » nommée.
Le sabotage S13 retire ce complément : C10 doit tomber.
Avec « --saboter », chaque garde du fabricant est retirée à son tour dans une copie (dictionnaire SABOTAGES) : au moins
un cas doit tomber, sinon le cas est une décoration.

① RÔLE — Éprouver le fabricant de la carte sur le vrai circuit, et ses gardes par sabotage.
② CONTEXTE D'APPEL — Le lancement des épreuves de GitHub (tests/LANCEMENT_DES_EPREUVES.json, code « Carte ») ; à la
  main : python3 -B tests/EPREUVE_DE_LA_CARTE_DU_CIRCUIT_Sam_21-11-2026.py <racine> [--saboter].
③ ENTRÉE — La ligne de commande : la racine d'un dépôt (lue, jamais écrite) ; « --saboter » facultatif.
④ CONDITIONS D'ENTRÉE — La racine porte le fabricant, .github/workflows/collecte_abc.yml avec le pas « Calculer la
  meteo du marche », programmes/METEO_DU_MARCHE.py et l'enchaîneur de la moulinette, dont l'étape ETAPE_INTERNE appelle
  APPEL_INTERNE (une fois chacun, sinon code 2) ; module yaml installé.
⑤ SORTIE — Le code de sortie : 0 tous les cas tiennent (et chaque sabotage mord) · 1 un cas tombe ou un sabotage ne
  mord pas · 2 l'épreuve n'a pas pu tourner (cas réel absent de la racine, sabotage inapplicable).
  [rend: 1]
⑥ TRAITEMENT — Une copie jetable des seuls fichiers utiles (.github/workflows, programmes/*.py) ; les cas C1 à C10 ;
  sous --saboter, chaque sabotage appliqué au fabricant de la copie, les cas rejoués, le fabricant remis.
⑦ UNITÉ — —
⑧ POURQUOI — R-731 : tout code est éprouvé, sabotages compris ; R-732 : un cas au moins vient du vrai fichier.
⑨ CE QUI CLOCHE — ① Les cas visent METEO_DU_MARCHE parce que c'est un vrai pas ; s'il quitte le circuit, l'épreuve
  rend 2 et le dit (elle ne se tait pas). ② La lecture indépendante de C1 ne voit, comme le fabricant, que
  « python3 programmes/….py » : une forme de lancement nouvelle échapperait aux deux. ③ Les cas C6 et C7 visent la
  vraie étape « declarer » ; si elle quitte l'enchaîneur ou n'appelle plus V.declarer_la_famille, l'épreuve rend 2 et
  le dit ; de même C8 à C10 si LANCEMENT_A_PROGRAMME, PROG_JUGE ou TEMOIN_JUGE n'est plus écrit une fois dans
  l'enchaîneur.
⑩ EFFET — Crée puis efface un dossier temporaire ; n'écrit rien dans la racine reçue.
⑪ TERMINAISON — Sort par sys.exit depuis le bloc final. Un de mes appels peut-il ne pas revenir ? Non : chaque
  lancement du fabricant est borné à DELAI secondes.
  [sort: non]
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True

FAB = "programmes/FABRIQUER_LA_CARTE_DU_CIRCUIT.py"
SOIR = ".github/workflows/collecte_abc.yml"
PAS_REEL = "Calculer la meteo du marche"
PROG_REEL = "programmes/METEO_DU_MARCHE.py"
MOULINETTE = "programmes/ENCHAINER_LA_MOULINETTE.py"
ETAPE_INTERNE = "declarer"
APPEL_INTERNE = "V.declarer_la_famille"
RENOMMEE = "declarer_renommee_par_l_epreuve"
ETAPE_A_PROGRAMME = "trier"
PROG_A_PROGRAMME = "programmes/TRIER_LES_VARIANTES.py"
PROG_JUGE = '"programmes/JUGE_DES_STRATEGIES.py"'
TEMOIN_JUGE = '        V.temoigner(ch, "4-juger-%s" % ident, "e4/juge_%s.txt" % ident)\n'
LANCEMENT_A_PROGRAMME = '"%s", ".",' % PROG_A_PROGRAMME   # l'argument de `lancer` dans la branche, pas le texte de tête
DELAI = 60
SABOTAGES = {
    "S1 element 1 absent ne rougit plus": ('(None if trouves[0] else', '(None if True else'),
    "S2 programme introuvable ne rougit plus": ('"%s : PROGRAMME INTROUVABLE" % chemin', 'None'),
    "S3 les programmes des pas ne sont plus lus": ('"programmes": LANCE.findall(p.get("run") or ""),',
                                                   '"programmes": [],'),
    "S4 une anomalie rend 0": ("return 1 if anomalies else 0", "return 0"),
    "S5 le marquage ATTEND JEAN-LUC n'est plus posé": (
        'return "ATTEND JEAN-LUC" if contexte and MOTIF_ATTEND.search(contexte) else mode_appelant',
        'return mode_appelant'),
    "S6 les étapes de la moulinette ne sont plus lues": ("ordre = [ast.literal_eval(k) for k in n.value.keys]",
                                                         "ordre = []"),
    "S7 le fabricant ignore les étapes internes": ("return progs, appels_internes(corps, modules)",
                                                   "return progs, []"),
    "S8 la carte omet les étapes internes": ("            interne(appel, module, mode_moul)\n",
                                             "            pass\n"),
    "S9 une étape sans programme ni appel ne rougit plus": ("if not progs and not internes:", "if False:"),
    "S10 l'étape interne reconnue par son nom (la rustine)": ("if not progs and not internes:",
                                                              'if not progs and e != "declarer":'),
    "S11 retour à la propriété large (tout appel du dépôt fait une étape interne)": (
        "internes = appels if not progs and appels and not partages else []",
        "internes, partages = (appels if not progs else []), []"),
    "S12 un seul appel propre suffit à faire une étape interne": (
        "partages = sorted(nom for nom, _ in appels if not progs and nom in communs)\n"
        "        partages += sorted(nom for nom in appelees if not progs and nom in communes_locales)\n",
        "partages = [] if any(nom not in communs for nom, _ in appels) else "
        "sorted(nom for nom, _ in appels if not progs and nom in communs)\n"),
    "S13 le complément des fonctions locales communes est retiré": (
        "        partages += sorted(nom for nom in appelees if not progs and nom in communes_locales)\n", ""),
}
MARQUES = ("**AUTOMATIQUE**", "**À LA MAIN**", "**ATTEND JEAN-LUC**")


def lancer(racine, sortie):
    """Lance le fabricant d'une racine. ① RÔLE — Un passage du fabricant. ② CONTEXTE D'APPEL — les cas.
    ③ ENTRÉE — racine, chemin de la carte. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : code, texte de la carte
    (ou None). [rend: 2] ⑥ TRAITEMENT — sous-processus borné. ⑦ UNITÉ — — ⑧ POURQUOI — éprouver le programme tel
    qu'il se lance. ⑨ CE QUI CLOCHE — — ⑩ EFFET — le fabricant écrit la carte. ⑪ TERMINAISON — Rend la main ; un
    dépassement de DELAI lève TimeoutExpired. [sort: non]"""
    r = subprocess.run([sys.executable, "-B", os.path.join(racine, FAB), racine, sortie],
                       capture_output=True, text=True, timeout=DELAI)
    texte = open(sortie, encoding="utf-8").read() if os.path.exists(sortie) else None
    if os.path.exists(sortie):
        os.remove(sortie)
    return r.returncode, texte


def sans_date(texte):
    """Retire la ligne d'horodatage. ① RÔLE — Comparer deux cartes sans l'heure. ② CONTEXTE D'APPEL — C2.
    ③ ENTRÉE — le texte. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le texte. [rend: 1] ⑥ TRAITEMENT — filtre.
    ⑦ UNITÉ — — ⑧ POURQUOI — l'heure change à chaque passage. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    return "\n".join(l for l in texte.splitlines() if not l.startswith("Fabriquée le "))


def copie(depuis, vers):
    """Copie les seuls fichiers utiles. ① RÔLE — Une racine jetable. ② CONTEXTE D'APPEL — cas et sabotages.
    ③ ENTRÉE — deux racines. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : `vers`. [rend: 1]
    ⑥ TRAITEMENT — .github/workflows entier, programmes/*.py. ⑦ UNITÉ — — ⑧ POURQUOI — rapide, et rien n'écrit dans la
    racine reçue. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit dans `vers`. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    shutil.copytree(os.path.join(depuis, ".github", "workflows"), os.path.join(vers, ".github", "workflows"))
    os.makedirs(os.path.join(vers, "programmes"))
    for n in os.listdir(os.path.join(depuis, "programmes")):
        if n.endswith(".py"):
            shutil.copy2(os.path.join(depuis, "programmes", n), os.path.join(vers, "programmes", n))
    return vers


def retirer_le_pas(texte):
    """Retire le vrai pas PAS_REEL du fichier de tâches. ① RÔLE — Cas C2. ② CONTEXTE D'APPEL — `cas`.
    ③ ENTRÉE — le YAML. ④ CONDITIONS D'ENTRÉE — le pas y est une fois. ⑤ SORTIE — UNE valeur : le YAML sans le pas.
    [rend: 1] ⑥ TRAITEMENT — de la ligne « - name: PAS_REEL » à la ligne « - name: » suivante. ⑦ UNITÉ — —
    ⑧ POURQUOI — R-732. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main ; lève ValueError.
    [sort: non]"""
    m = re.search(r"^ *- name: %s\n.*?(?=^ *- name: )" % re.escape(PAS_REEL), texte, re.M | re.S)
    if not m:
        raise ValueError("pas réel « %s » introuvable" % PAS_REEL)
    return texte[:m.start()] + texte[m.end():]


def porte_l_interne(carte, etape):
    """Dit si la carte porte l'étape interne. ① RÔLE — Lire, sous le titre de l'étape `etape`, la mention ÉTAPE
    INTERNE et l'appel APPEL_INTERNE. ② CONTEXTE D'APPEL — C1 et C6. ③ ENTRÉE — le texte de la carte (ou None), le nom
    de l'étape. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai ou faux. [rend: 1] ⑥ TRAITEMENT — le bloc qui
    va du titre « ### Étape N — <etape> · ÉTAPE INTERNE » au titre suivant doit contenir « étape interne : `APPEL` ».
    ⑦ UNITÉ — — ⑧ POURQUOI — l'appel doit être rangé sous SON étape, pas seulement nommé quelque part. ⑨ CE QUI
    CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    m = re.search(r"^### Étape \d+ — %s · ÉTAPE INTERNE\n(.*?)(?=^#|\Z)" % re.escape(etape), carte or "", re.M | re.S)
    return bool(m) and ("étape interne : `%s`" % APPEL_INTERNE) in m.group(1)


def cas(racine, travail):
    """Joue C1 à C5. ① RÔLE — Les cas de l'épreuve. ② CONTEXTE D'APPEL — `main`, puis une fois par sabotage.
    ③ ENTRÉE — la racine éprouvée, un dossier de travail. ④ CONDITIONS D'ENTRÉE — celles de la tête.
    ⑤ SORTIE — UNE valeur : la liste des cas tombés (vide si tout tient). [rend: 1] ⑥ TRAITEMENT — voir la tête.
    ⑦ UNITÉ — — ⑧ POURQUOI — voir la tête. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit dans `travail`.
    ⑪ TERMINAISON — Rend la main ; lève ValueError si un cas réel manque. [sort: non]"""
    faux = []
    sortie = os.path.join(travail, "carte.md")
    yml = open(os.path.join(racine, SOIR), encoding="utf-8").read()
    attendus = set(re.findall(r"python3 \"?(programmes/[A-Za-z0-9_\-]+\.py)", yml))
    if PROG_REEL not in attendus:
        raise ValueError("%s n'est plus lancé par le vrai circuit" % PROG_REEL)
    enchaineur = open(os.path.join(racine, MOULINETTE), encoding="utf-8").read()
    for motif in ('etape == "%s"' % ETAPE_INTERNE, APPEL_INTERNE + "("):
        if enchaineur.count(motif) != 1:
            raise ValueError("vraie étape interne : « %s » présent %d fois dans %s (attendu 1)"
                             % (motif, enchaineur.count(motif), MOULINETTE))
    if enchaineur.count(LANCEMENT_A_PROGRAMME) != 1:
        raise ValueError("vraie étape à programme : « %s » présent %d fois dans %s (attendu 1)"
                         % (LANCEMENT_A_PROGRAMME, enchaineur.count(LANCEMENT_A_PROGRAMME), MOULINETTE))
    if enchaineur.count(PROG_JUGE) != 1:
        raise ValueError("vraie étape juger : « %s » présent %d fois dans %s (attendu 1)"
                         % (PROG_JUGE, enchaineur.count(PROG_JUGE), MOULINETTE))
    if enchaineur.count(TEMOIN_JUGE) != 1:
        raise ValueError("vraie étape juger : son témoin « %s » présent %d fois dans %s (attendu 1)"
                         % (TEMOIN_JUGE.strip(), enchaineur.count(TEMOIN_JUGE), MOULINETTE))
    if '"%s": ' % ETAPE_INTERNE not in enchaineur:
        raise ValueError("vraie étape interne : « %s » n'est plus une clé écrite dans %s" % (ETAPE_INTERNE, MOULINETTE))
    code, carte = lancer(racine, sortie)
    manquent = sorted(p for p in attendus if carte is None or "`%s`" % p not in carte)
    marques = [m for m in MARQUES if carte is None or m not in carte]
    interne = porte_l_interne(carte, ETAPE_INTERNE)
    if code != 0 or carte is None or not carte.startswith("<!-- FABRIQUÉE — ne pas éditer") or manquent or marques \
            or not interne:
        faux.append("C1 vrai circuit : code %s, manquent %s, marquages absents %s, étape interne %s portée : %s"
                    % (code, manquent, marques, ETAPE_INTERNE, interne))
    for nom, geste in (("C2", "pas"), ("C3", "role"), ("C4", "renomme"), ("C5", "source"),
                       ("C6", "etape_renommee"), ("C7", "appel_retire"), ("C8", "programme_en_constante"),
                       ("C9", "juge_en_constante"), ("C10", "juge_en_constante_sans_temoin")):
        r = copie(racine, os.path.join(travail, nom))
        if geste == "pas":
            open(os.path.join(r, SOIR), "w", encoding="utf-8").write(retirer_le_pas(yml))
        elif geste == "role":
            p = os.path.join(r, PROG_REEL)
            t = open(p, encoding="utf-8").read()
            if not re.search(r"^[ \t]*①[ \t]*R[ÔO]LE", t, re.M):
                raise ValueError("%s ne porte pas d'élément ①" % PROG_REEL)
            open(p, "w", encoding="utf-8").write(re.sub(r"^([ \t]*)①([ \t]*R[ÔO]LE)", r"\1(1)\2", t, flags=re.M))
        elif geste == "renomme":
            os.rename(os.path.join(r, PROG_REEL), os.path.join(r, PROG_REEL[:-3] + "_RENOMME.py"))
        elif geste == "etape_renommee":
            open(os.path.join(r, MOULINETTE), "w", encoding="utf-8").write(
                enchaineur.replace('"%s"' % ETAPE_INTERNE, '"%s"' % RENOMMEE))   # EXIGEES, NB_ARGS, `faire`
        elif geste == "appel_retire":
            open(os.path.join(r, MOULINETTE), "w", encoding="utf-8").write(
                re.sub(re.escape(APPEL_INTERNE) + r"\([^()]*\)", "True", enchaineur))
        elif geste == "programme_en_constante":
            open(os.path.join(r, MOULINETTE), "w", encoding="utf-8").write(
                enchaineur.replace(LANCEMENT_A_PROGRAMME, 'TRIEUR, ".",'))
        elif geste == "juge_en_constante":
            open(os.path.join(r, MOULINETTE), "w", encoding="utf-8").write(enchaineur.replace(PROG_JUGE, "JUGE"))
        elif geste == "juge_en_constante_sans_temoin":
            open(os.path.join(r, MOULINETTE), "w", encoding="utf-8").write(
                enchaineur.replace(PROG_JUGE, "JUGE").replace(TEMOIN_JUGE, "        pass\n"))
        else:
            os.remove(os.path.join(r, SOIR))
        c, t = lancer(r, sortie)
        if geste == "pas" and (c != 0 or t is None or sans_date(t) == sans_date(carte or "") or PROG_REEL in t):
            faux.append("C2 pas retiré : code %s, carte inchangée ou %s encore nommé" % (c, PROG_REEL))
        if geste == "role" and (c != 1 or t is None or "%s : ÉLÉMENT ① RÔLE ABSENT" % PROG_REEL not in t):
            faux.append("C3 élément ① absent : code %s (attendu 1)" % c)
        if geste == "renomme" and (c != 1 or t is None or "%s : PROGRAMME INTROUVABLE" % PROG_REEL not in t):
            faux.append("C4 programme renommé : code %s (attendu 1)" % c)
        if geste == "source" and (c != 2 or t is not None):
            faux.append("C5 source absente : code %s (attendu 2, rien d'écrit)" % c)
        if geste == "etape_renommee" and (c != 0 or not porte_l_interne(t, RENOMMEE)):
            faux.append("C6 étape interne renommée : code %s (attendu 0), appel %s porté sous « %s » : %s"
                        % (c, APPEL_INTERNE, RENOMMEE, porte_l_interne(t, RENOMMEE)))
        if geste == "appel_retire" and (c != 1 or t is None or "moulinette, étape %s : NI PROGRAMME NI APPEL INTERNE"
                                        % ETAPE_INTERNE not in t):
            faux.append("C7 appel retiré : code %s (attendu 1, anomalie « NI PROGRAMME NI APPEL INTERNE » nommée)" % c)
        if geste == "programme_en_constante" and (c != 1 or t is None or "moulinette, étape %s : AUCUN PROGRAMME LU"
                                                  % ETAPE_A_PROGRAMME not in t):
            faux.append("C8 programme de « %s » en constante : code %s (attendu 1, anomalie « AUCUN PROGRAMME LU » "
                        "nommée)" % (ETAPE_A_PROGRAMME, c))
        if geste == "juge_en_constante" and (c != 1 or t is None or "moulinette, étape juger : AUCUN PROGRAMME LU"
                                             not in t):
            faux.append("C9 programme de « juger » en constante : code %s (attendu 1, anomalie « AUCUN PROGRAMME LU » "
                        "nommée)" % c)
        if geste == "juge_en_constante_sans_temoin" and (c != 1 or t is None or "moulinette, étape juger : AUCUN "
                                                         "PROGRAMME LU" not in t):
            faux.append("C10 « juger » en constante et sans témoin : code %s (attendu 1, anomalie « AUCUN PROGRAMME "
                        "LU » nommée)" % c)
    return faux


def main(argv):
    """Point d'entrée. ① RÔLE — voir la tête. ② CONTEXTE D'APPEL — le bloc final. ③ ENTRÉE — voir la tête.
    ④ CONDITIONS D'ENTRÉE — voir la tête. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — voir la tête.
    ⑦ UNITÉ — — ⑧ POURQUOI — voir la tête. ⑨ CE QUI CLOCHE — — ⑩ EFFET — dossier temporaire créé puis effacé.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    args = [a for a in argv if not a.startswith("--")]
    options = [a for a in argv if a.startswith("--")]
    if len(args) != 1 or any(o != "--saboter" for o in options):
        print("usage : EPREUVE_DE_LA_CARTE_DU_CIRCUIT_Sam_21-11-2026.py <racine> [--saboter]")
        return 2
    racine = os.path.abspath(args[0])
    tmp = tempfile.mkdtemp(prefix="epreuve_carte_")
    try:
        try:
            faux = cas(racine, os.path.join(tmp, "propre"))
        except (ValueError, OSError, subprocess.TimeoutExpired) as e:
            print("ARRÊT : l'épreuve n'a pas pu tourner : %s: %s" % (type(e).__name__, e))
            return 2
        for f in faux:
            print("TOMBÉ : " + f)
        if faux:
            return 1
        print("C1 à C10 : conformes (vrai circuit, pas retiré, ① absent, programme renommé, source absente, étape "
              "interne renommée, appel interne retiré, programme de trier puis de juger sorti en constante, juger sans programme ni témoin).")
        if "--saboter" not in options:
            return 0
        sale = copie(racine, os.path.join(tmp, "sabotee"))
        fab = os.path.join(sale, FAB)
        origine = open(fab, encoding="utf-8").read()
        ne_mord_pas = []
        for i, (nom, (avant, apres)) in enumerate(SABOTAGES.items()):
            if origine.count(avant) != 1:
                print("ARRÊT : sabotage %s inapplicable (motif présent %d fois)" % (nom, origine.count(avant)))
                return 2
            open(fab, "w", encoding="utf-8").write(origine.replace(avant, apres))
            try:
                f_s = cas(sale, os.path.join(tmp, "s%d" % i))
            finally:
                open(fab, "w", encoding="utf-8").write(origine)
            print("%s : %s" % (nom, "MORD (%s)" % f_s[0].split(" :")[0] if f_s else "NE MORD PAS"))
            if not f_s:
                ne_mord_pas.append(nom)
        if ne_mord_pas:
            print("SABOTAGES QUI NE MORDENT PAS : %s" % ne_mord_pas)
            return 1
        print("SABOTAGES JOUÉS : %d sur %d, tous mordent." % (len(SABOTAGES), len(SABOTAGES)))
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
