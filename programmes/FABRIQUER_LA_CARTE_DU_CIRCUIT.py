#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FABRIQUER_LA_CARTE_DU_CIRCUIT — Sam 21-11-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Ce programme FABRIQUE `etudes/CARTE_DU_CIRCUIT.md` : l'enchaînement du circuit du soir et de la
moulinette, pas par pas, avec, pour chaque programme appelé, son rôle et son contexte d'appel TELS QUE SON CODE LES
ÉCRIT. Il ne lit que le code ; il n'écrit à la main aucun texte de la carte. À chaque évolution du code, on relance le
programme et on relit la carte.
POURQUOI UNE CARTE FABRIQUÉE, ET PAS ÉCRITE À LA MAIN. Décision de Jean-Luc du Sam 21-11-2026 à 14h36 (« 1 »), dont
les mots, à 14h35, étaient : « la lecture de l'enchaînement de ce circuit et les informations dans le code qui
permettent de déterminer précisément comment il fonctionne, et du coup à chaque évolution on pourra relire cet
enchaînement ». Une carte écrite à la main vieillit dès que le code change, et rien ne le dit : deux descriptions d'une
même chose divergent toujours (R-708). Avant ce programme, deux cartes écrites à la main existaient
(etudes/CARTE_ECOSYSTEME_Ven_11-09-2026_15h15.md, etudes/ETUDE_12_CARTE_DU_CIRCUIT_COMPLET_v2_Mer_26-08-2026_14h47.md) ;
elles décrivent le circuit de leur date, pas celui d'aujourd'hui. Ici, la seule source est le code : ce qui se calcule
ne s'écrit jamais à la main (R-728).
LES SOURCES, ET SEULEMENT ELLES. ① L'ordre du soir : `.github/workflows/collecte_abc.yml`, chaque pas et chaque
programme que son « run » lance, dans l'ordre du fichier. ② L'ordre de la moulinette :
`programmes/ENCHAINER_LA_MOULINETTE.py` — l'ordre de ses étapes est celui de son dictionnaire EXIGEES, le programme de
chaque étape est celui que sa fonction `faire` lance. ③ Pour chaque programme appelé : ses éléments « ① RÔLE » et
« ② CONTEXTE D'APPEL » (R-752), lus dans son texte de tête et recopiés tels quels.
LES ÉTAPES INTERNES DE LA MOULINETTE. Une branche de `faire` qui ne lance aucun programme mais appelle une fonction
d'un module de programmes/ importé par l'enchaîneur (« import VERIFIER_LA_CHAINE as V », puis « V.declarer_la_famille(…) »)
est une ÉTAPE INTERNE — à une condition : AUCUNE des fonctions qu'elle appelle n'est appelée par une branche qui lance
un programme. La carte la porte comme telle, avec le module et la fonction appelés, et recopie les éléments ① et ② du
texte de tête de LA FONCTION. La reconnaissance tient à la FORME du code (des appels « alias.fonction » dont l'alias
est un module de programmes/, comparés à ceux des autres branches), jamais au nom de l'étape : renommer l'étape ne
change pas la carte. POURQUOI LA CONDITION : toutes les branches à programme tiennent aussi la comptabilité de la
chaîne (V.temoigner, et V.lire, V.norme dans « juger ») ; une branche dont la chaîne « programmes/….py » a disparu (le
programme passé par une constante, par exemple) garde cette comptabilité, et sans la condition elle passait pour
interne, en silence (superviseur R-759 du 21-12-2026, sondes P1 « trier » et P5 « juger », code 0 au lieu de 1). Une
branche sans programme qui appelle une fonction de la comptabilité commune est donc une ANOMALIE, comme une branche
qui n'a NI programme NI appel. COMPLÉMENT (superviseur R-759 n°2 du 21-12-2026, sonde P6b) : il en va de même pour une
fonction LOCALE de l'enchaîneur (définie à son premier niveau) qu'une branche à programme appelle aussi — le
21-12-2026, `lancer` et `options_de_cours`. Raison : « juger » qui reçoit son programme par une constante ET dont le
V.temoigner sort de la branche n'appelle plus aucune fonction commune du module V, mais lance encore par `lancer` ;
sans le complément, elle passait pour interne, code 0, en silence. Raison : le 26-11-2026, le commit c37623a529 a
ajouté l'étape « declarer », qui appelle V.declarer_la_famille au lieu de lancer un programme ; le fabricant, qui
exigeait un programme par étape, a rougi, et l'épreuve « Carte » est restée rouge jusqu'au 21-12-2026.
LE MARQUAGE DE CHAQUE ÉTAPE, D'APRÈS LE TEXTE DU CODE. AUTOMATIQUE : l'étape appartient à un fichier de tâches qui se
réveille seul — il porte « schedule », ou un programme de programmes/ écrit son réveil (une ligne « - cron: » et le
nom du fichier ; le 21-11-2026, c'est programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py, qui fabrique le circuit du dépôt
public depuis collecte_abc.yml). À LA MAIN : le contexte d'appel de l'appelant commence par « À la main » (le cas de
l'enchaîneur de la moulinette). ATTEND JEAN-LUC : le contexte d'appel du programme appelé dit qu'il attend la
validation, la demande ou l'accord de Jean-Luc (motif MOTIF_ATTEND, calibré le 21-11-2026 : il prend PREPARER et
DECLINER, il ne prend pas METEO_DU_MARCHE, dont le contexte cite une « Décision de Jean-Luc » passée).
CE QUE LA CARTE NE VOIT PAS — SES LIMITES. ① Elle ne voit que ce que le code DÉCLARE : un programme lancé autrement que
par « python3 <chemin> » dans un « run », ou importé par un autre, n'apparaît pas comme étape — seule exception, la
fonction d'un module du dépôt qu'une branche de la moulinette appelle sans lancer de programme (étape interne). ② Elle recopie les
éléments ① et ② sans juger s'ils sont vrais : un texte de tête faux donne une carte fausse (R-756 : chercher le sens
reste au lecteur). ③ Le marquage est une lecture de mots : un contexte d'appel mal écrit est mal marqué. ④ L'AMONT DU
LABORATOIRE — de l'idée à la fiche — n'a pas encore de programme, donc pas de place sur la carte : il est décrit, à la
main, dans etudes/ETUDE_11_CIRCUIT_DU_LABORATOIRE_Dim_23-08-2026_20h42.md (étapes ① NAÎTRE et ② S'INSTRUIRE). ⑤ Les
autres fichiers de tâches (certifier.yml, rattrapage_du_matin.yml, collecte_consensus.yml…) ne sont pas cartographiés.
⑥ Le programme n'est PAS branché au circuit du soir : ce branchement est proposé à Jean-Luc, pas décidé.

USAGE
    python3 programmes/FABRIQUER_LA_CARTE_DU_CIRCUIT.py <racine> [<carte>]
    <carte> par défaut : <racine>/etudes/CARTE_DU_CIRCUIT.md

① RÔLE — Fabriquer la carte du circuit du soir et de la moulinette à partir du seul code, et rougir quand un programme
  cité est introuvable ou ne porte pas son élément ① RÔLE.
② CONTEXTE D'APPEL — À la main, par le Chat ou Cowork, après toute évolution du circuit ; par l'épreuve
  tests/EPREUVE_DE_LA_CARTE_DU_CIRCUIT_Sam_21-11-2026.py (code « Carte »). Aucune tâche automatique ne l'appelle.
③ ENTRÉE — La ligne de commande : la racine d'un dépôt ; facultatif, le chemin de la carte à écrire.
④ CONDITIONS D'ENTRÉE — La racine porte .github/workflows/collecte_abc.yml (YAML lisible, module yaml installé) et
  programmes/ENCHAINER_LA_MOULINETTE.py.
⑤ SORTIE — Le code de sortie : 0 carte écrite, aucune anomalie · 1 carte écrite, au moins une anomalie (programme
  ou fonction introuvable, élément ① absent, étape de la moulinette sans programme ni appel interne) — la carte les
  nomme · 2 la carte n'a pas pu
  être fabriquée (source absente ou illisible), rien n'est écrit (R-734).
  [rend: 1]
⑥ TRAITEMENT — ① lire les pas du soir · ② lire les étapes de la moulinette, programmes et étapes internes · ③ lire ①
  et ② de chaque programme et de chaque fonction interne cités · ④ marquer chaque étape · ⑤ écrire la carte, anomalies
  en tête.
⑦ UNITÉ — —
⑧ POURQUOI — Voir « POURQUOI UNE CARTE FABRIQUÉE » ci-dessus.
⑨ CE QUI CLOCHE — Voir « CE QUE LA CARTE NE VOIT PAS » ci-dessus ; la carte recopie ce paragraphe dans sa section
  « Limites », lu ici même, jamais recopié à la main.
⑩ EFFET — Écrit un seul fichier, la carte. Ne lance aucun programme, n'écrit rien d'autre.
⑪ TERMINAISON — Sort par sys.exit depuis le bloc final. Un de mes appels peut-il ne pas revenir ? Non : aucune
  attente, aucun réseau, aucun sous-processus.
  [sort: non]
"""
import ast
import datetime
import os
import re
import sys

sys.dont_write_bytecode = True

SOIR = os.path.join(".github", "workflows", "collecte_abc.yml")
MOULINETTE = os.path.join("programmes", "ENCHAINER_LA_MOULINETTE.py")
CARTE = os.path.join("etudes", "CARTE_DU_CIRCUIT.md")
LANCE = re.compile(r"python3?\s+(?:-\w+\s+)*[\"']?((?:programmes|tests)/[^\s\"']+\.py)")
ROLE = re.compile(r"^[ \t]*①[ \t]*R[ÔO]LE[ \t]*—(.*?)(?=^[ \t]*②|\Z)", re.M | re.S)
CONTEXTE = re.compile(r"^[ \t]*②[ \t]*CONTEXTE D.APPEL[ \t]*—(.*?)(?=^[ \t]*③|\Z)", re.M | re.S)
LIMITES = re.compile(r"^CE QUE LA CARTE NE VOIT PAS.*?(?=^\n|^USAGE)", re.M | re.S)
MOTIF_ATTEND = re.compile(r"(validation|demande|accord) de Jean-Luc|Jean-Luc (valide|décide)", re.I)
REVEIL = re.compile(r"^\s*- cron: \"", re.M)


def elements(racine, chemin, fonction=None):
    """Lit les éléments ① RÔLE et ② CONTEXTE D'APPEL du texte de tête d'un programme, ou d'une de ses fonctions.

    ① RÔLE — Donner, tels que le code les écrit, le rôle et le contexte d'appel d'un programme ou, pour une étape
      interne de la moulinette, de la fonction appelée.
    ② CONTEXTE D'APPEL — `fabriquer`, une fois par programme cité et une fois par fonction interne citée ; l'épreuve
      de la carte.
    ③ ENTRÉE — `racine` : la racine du dépôt ; `chemin` : le programme, relatif à la racine ; `fonction` : None pour
      le texte de tête du programme, sinon le nom d'une fonction définie au premier niveau du programme (exemple :
      « declarer_la_famille » dans programmes/VERIFIER_LA_CHAINE.py).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : le rôle ou None ; le contexte ou None ; l'anomalie ou None.
      [rend: 3]
    ⑥ TRAITEMENT — Lire le fichier ; prendre par l'arbre syntaxique le texte de tête du programme, ou celui de la
      fonction nommée (absente → anomalie « FONCTION … INTROUVABLE ») ; chercher ① et ② ; garder leur texte, chaque
      ligne débarrassée de ses blancs de bord.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un programme ou une fonction introuvable, ou sans ①, fait rougir la carte (R-734) : la carte ne doit
      pas taire un trou. Une étape interne a droit à la même lecture qu'un programme : son rôle est dans sa fonction.
    ⑨ CE QUI CLOCHE — Un ① écrit en commentaire et non dans le texte de tête n'est pas vu : il compte comme absent.
      Une fonction définie dans une classe ou dans une autre fonction n'est pas cherchée : elle compte comme
      introuvable.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    complet = os.path.join(racine, chemin)
    if not os.path.isfile(complet):
        return None, None, "%s : PROGRAMME INTROUVABLE" % chemin
    try:
        arbre = ast.parse(open(complet, encoding="utf-8").read())
    except (SyntaxError, UnicodeDecodeError, ValueError) as e:
        return None, None, "%s : ILLISIBLE (%s)" % (chemin, type(e).__name__)
    nom = chemin if fonction is None else "%s, fonction %s" % (chemin, fonction)
    if fonction is not None:
        arbre = next((n for n in arbre.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                      and n.name == fonction), None)
        if arbre is None:
            return None, None, "%s : FONCTION INTROUVABLE" % nom
    tete = ast.get_docstring(arbre, clean=False) or ""
    trouves = []
    for motif in (ROLE, CONTEXTE):
        m = motif.search(tete)
        trouves.append(" ".join(l.strip() for l in m.group(1).strip().splitlines()) if m else None)
    return trouves[0], trouves[1], (None if trouves[0] else "%s : ÉLÉMENT ① RÔLE ABSENT" % nom)


def pas_du_soir(racine):
    """Lit les pas du circuit du soir dans l'ordre du fichier de tâches.

    ① RÔLE — Rendre l'ordre du soir tel que le fichier de tâches l'écrit.
    ② CONTEXTE D'APPEL — `fabriquer`, une fois.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — SOIR existe et se lit en YAML ; sinon l'exception remonte (code 2 de `main`).
    ⑤ SORTIE — DEUX valeurs : le nom du circuit ; la liste des pas, chacun un dictionnaire (nom, programmes,
      non_bloquant, condition).
      [rend: 2]
    ⑥ TRAITEMENT — yaml.safe_load ; pour chaque job puis chaque pas : nom (ou « uses »), programmes lancés par son
      « run » (motif LANCE), « continue-on-error », « if ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le fichier de tâches est la seule source de l'ordre du soir.
    ⑨ CE QUI CLOCHE — Un programme lancé par une variable de l'interpréteur de commandes n'est pas vu (limite ①).
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ; lève ce que lèvent l'import de yaml et la lecture.
      [sort: non]
    """
    import yaml
    doc = yaml.safe_load(open(os.path.join(racine, SOIR), encoding="utf-8"))
    pas = []
    for job in (doc.get("jobs") or {}).values():
        for p in job.get("steps") or []:
            pas.append({"nom": p.get("name") or "uses: %s" % p.get("uses"),
                        "programmes": LANCE.findall(p.get("run") or ""),
                        "non_bloquant": bool(p.get("continue-on-error")),
                        "condition": p.get("if")})
    return doc.get("name") or SOIR, pas


def reveil_du_soir(racine):
    """Dit si le circuit du soir se réveille seul, et qui écrit son réveil.

    ① RÔLE — Marquer les pas du soir AUTOMATIQUE ou À LA MAIN d'après le code.
    ② CONTEXTE D'APPEL — `fabriquer`, une fois.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — SOIR existe.
    ⑤ SORTIE — DEUX valeurs : le marquage (« AUTOMATIQUE » ou « À LA MAIN ») ; la raison, lue dans le code.
      [rend: 2]
    ⑥ TRAITEMENT — « schedule » dans le fichier de tâches → AUTOMATIQUE ; sinon un programme de programmes/ qui porte
      une ligne « - cron: » et le nom du fichier → AUTOMATIQUE (réveil fabriqué) ; sinon À LA MAIN.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Depuis le 08-10-2026 (A-543), l'horaire n'est plus dans collecte_abc.yml mais au circuit public,
      fabriqué depuis lui : lire le seul fichier dirait à tort « À LA MAIN ».
    ⑨ CE QUI CLOCHE — La présence du réveil n'est pas la preuve qu'il tourne : la carte lit le code, pas GitHub.
    ⑩ EFFET — Lit les programmes de programmes/.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if re.search(r"^\s*schedule\s*:", open(os.path.join(racine, SOIR), encoding="utf-8").read(), re.M):
        return "AUTOMATIQUE", "le fichier de tâches porte « schedule »"
    dossier = os.path.join(racine, "programmes")
    for nom in sorted(os.listdir(dossier)):
        if nom.endswith(".py"):
            texte = open(os.path.join(dossier, nom), encoding="utf-8", errors="replace").read()
            if os.path.basename(SOIR) in texte and REVEIL.search(texte):
                return "AUTOMATIQUE", "réveil écrit par programmes/%s" % nom
    return "À LA MAIN", "aucun réveil trouvé dans le code"


def modules_du_depot(arbre, racine):
    """Relève les modules de programmes/ que l'enchaîneur importe, et l'alias sous lequel il les appelle.

    ① RÔLE — Dire quels noms de l'enchaîneur désignent un module du dépôt, pour reconnaître une étape interne.
    ② CONTEXTE D'APPEL — `etapes_de_la_moulinette`, une fois.
    ③ ENTRÉE — `arbre` : l'arbre syntaxique de l'enchaîneur ; `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un dictionnaire alias → chemin du module relatif à la racine (exemple : « V » →
      « programmes/VERIFIER_LA_CHAINE.py »).
      [rend: 1]
    ⑥ TRAITEMENT — Chaque « import X » ou « import X as Y » de tout l'arbre (premier niveau ET dans les fonctions) ;
      retenu seulement si programmes/X.py existe sous la racine — un module de la bibliothèque (os, shutil…) n'est
      pas un module du dépôt.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une étape interne se reconnaît à une PROPRIÉTÉ du code (elle appelle une fonction d'un module du
      dépôt), jamais au nom de l'étape : renommer l'étape ne change rien à ce relevé.
    ⑨ CE QUI CLOCHE — « from X import f » n'est pas relevé : un appel nu « f(…) » n'est donc pas reconnu comme interne
      et laisse l'étape en anomalie (elle rougit, elle ne se tait pas). Un alias réutilisé pour deux modules garde le
      dernier lu.
    ⑩ EFFET — Teste l'existence de fichiers.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    modules = {}
    for n in ast.walk(arbre):
        if isinstance(n, ast.Import):
            for a in n.names:
                chemin = "programmes/%s.py" % a.name
                if "." not in a.name and os.path.isfile(os.path.join(racine, chemin)):
                    modules[a.asname or a.name] = chemin
    return modules


def appels_internes(noeuds, modules):
    """Relève, dans une branche de `faire`, les appels « alias.fonction(…) » vers un module du dépôt.

    ① RÔLE — Donner les fonctions qu'une étape de la moulinette appelle directement, sans lancer de programme.
    ② CONTEXTE D'APPEL — `etapes_de_la_moulinette`, une fois par branche de `faire`.
    ③ ENTRÉE — `noeuds` : les instructions de la branche ; `modules` : le relevé de `modules_du_depot`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste ordonnée, sans doublon, des couples (alias.fonction, chemin du module) ; exemple
      sur la branche « declarer » le 21-12-2026 : [(« V.declarer_la_famille », « programmes/VERIFIER_LA_CHAINE.py »)].
      [rend: 1]
    ⑥ TRAITEMENT — Chaque appel dont la fonction est un attribut d'un NOM présent dans `modules`, dans l'ordre de
      l'arbre. Un attribut lu sans appel (« V.FICHIER_DE_FAMILLE ») n'est pas un appel : il n'est pas relevé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir la tête, « LES ÉTAPES INTERNES DE LA MOULINETTE ».
    ⑨ CE QUI CLOCHE — Un appel passé par une variable (« f = V.x ; f() ») n'est pas vu. Une branche qui lance un
      programme ET appelle des fonctions du dépôt (« V.temoigner ») est une étape à programme : ses appels ne sont pas
      portés sur la carte (`etapes_de_la_moulinette` ne les garde que pour une étape interne ; ils servent à relever
      la comptabilité commune).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    vus = []
    for b in noeuds:
        for c in ast.walk(b):
            if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and isinstance(c.func.value, ast.Name) \
                    and c.func.value.id in modules:
                appel = ("%s.%s" % (c.func.value.id, c.func.attr), modules[c.func.value.id])
                if appel not in vus:
                    vus.append(appel)
    return vus


def etapes_de_la_moulinette(racine):
    """Lit les étapes de la moulinette et, pour chacune, ses programmes ou ses appels internes, dans l'enchaîneur.

    ① RÔLE — Rendre l'ordre de la moulinette tel que l'enchaîneur l'exige.
    ② CONTEXTE D'APPEL — `fabriquer`, une fois.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — MOULINETTE existe et s'analyse ; sinon l'exception remonte (code 2 de `main`).
    ⑤ SORTIE — DEUX valeurs : la liste ordonnée des (étape, programmes, appels internes) — les appels internes ne sont
      remplis que pour une étape interne (point ④ du traitement) ; la liste des anomalies.
      [rend: 2]
    ⑥ TRAITEMENT — ① l'ordre : les clés du dictionnaire EXIGEES · ② dans `faire`, chaque branche « etape == "x" » :
      les chaînes « programmes/….py » qu'elle contient · ③ la branche finale « else » revient à la seule étape restante
      · ④ une branche sans programme dont les appels à un module du dépôt (`appels_internes`) existent ET dont AUCUN
      n'est fait par une branche à programme (la comptabilité commune), et qui n'appelle aucune fonction locale de
      l'enchaîneur qu'une branche à programme appelle aussi (`lancer`, `options_de_cours` le 21-12-2026), est une
      ÉTAPE INTERNE · ⑤ toute autre étape sans programme (sans appel, avec un appel commun — du module ou local —, ou
      sans branche) → anomalie, nommée.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — L'ordre vit dans le code de l'enchaîneur (A-919 : « la chaîne ne se saute pas ») ; le recopier ici le
      ferait diverger. L'étape interne : voir la tête, « LES ÉTAPES INTERNES DE LA MOULINETTE ».
    ⑨ CE QUI CLOCHE — ① Si `faire` change de forme (plus de chaîne de « if etape == »), les étapes sortent sans
      programme ni appel : la carte rougit, elle ne se tait pas. ② Une branche à programme dont le programme n'est
      plus écrit en chaîne littérale (constante, variable, os.path.join) n'est plus vue comme telle ; elle n'est PAS
      prise pour interne tant qu'elle appelle une fonction que font aussi les branches à programme — du module du
      dépôt (V.temoigner, le 21-12-2026) ou locale à l'enchaîneur (`lancer`, `options_de_cours`) : elle rougit.
      Éprouvé par les sondes P1, P5, P6b et P8 du superviseur R-759 et par les cas C8, C9, C10 de l'épreuve. CE QUI
      RESTE : une étape qui perdrait sa chaîne ET lancerait son programme sans aucune fonction commune (par exemple
      subprocess.run écrit dans la branche, sans `lancer`, et sans V.temoigner) passerait pour interne en silence —
      éprouvé par la sonde N1b du superviseur R-759 n°3 du 21-12-2026 (code 0, en silence) ; consigné au BACKLOG
      A-1596. ③ Une vraie étape interne qui se mettrait à appeler une fonction commune — V.temoigner, V.lire ou
      V.norme (ces deux-là appelées par « juger »), ou `lancer`, `options_de_cours` — rougirait à tort (sondes P7 et
      P10) : la carte rougit, elle ne se tait pas. ④ Si plus aucune branche ne lance de programme, la
      comptabilité commune est vide et la condition ne protège plus rien.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    arbre = ast.parse(open(os.path.join(racine, MOULINETTE), encoding="utf-8").read())
    modules = modules_du_depot(arbre, racine)
    locales = {n.name for n in arbre.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
    ordre, branches = [], {}

    def lire(corps):
        """Lit une branche.
        ① RÔLE — Les programmes et les appels internes d'une branche de `faire`.
        ② CONTEXTE D'APPEL — `etapes_de_la_moulinette`, une fois par branche.
        ③ ENTRÉE — `corps` : ses instructions.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — TROIS valeurs : les programmes, les appels internes, les noms des fonctions locales appelées.
          [rend: 3]
        ⑥ TRAITEMENT — les chaînes que LANCE reconnaît ; `appels_internes`, toujours (la comptabilité commune se
          relève sur les branches à programme) ; les appels nus « f(…) » dont f est une fonction de premier niveau de
          l'enchaîneur (`locales`).
        ⑦ UNITÉ — —
        ⑧ POURQUOI — une seule lecture pour les branches « if » et la branche finale « else ».
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        progs = [c.value for b in corps for c in ast.walk(b) if isinstance(c, ast.Constant)
                 and isinstance(c.value, str) and LANCE.search("python3 " + c.value)]
        appelees = {c.func.id for b in corps for c in ast.walk(b) if isinstance(c, ast.Call)
                    and isinstance(c.func, ast.Name) and c.func.id in locales}
        return progs, appels_internes(corps, modules), appelees

    for n in arbre.body:
        if isinstance(n, ast.Assign) and any(getattr(c, "id", "") == "EXIGEES" for c in n.targets):
            ordre = [ast.literal_eval(k) for k in n.value.keys]
        if isinstance(n, ast.FunctionDef) and n.name == "faire":
            noeud = next((s for s in n.body if isinstance(s, ast.If)), None)
            while noeud is not None:
                t = noeud.test
                cle = (t.comparators[0].value if isinstance(t, ast.Compare) and getattr(t.left, "id", "") == "etape"
                       and isinstance(t.comparators[0], ast.Constant) else None)
                branches[cle] = lire(noeud.body)
                suite = noeud.orelse
                if len(suite) == 1 and isinstance(suite[0], ast.If):
                    noeud = suite[0]
                else:
                    restantes = [e for e in ordre if e not in branches]
                    if suite and len(restantes) == 1:
                        branches[restantes[0]] = lire(suite)
                    noeud = None
    anomalies = ["moulinette : aucune étape lue (EXIGEES absent)"] if not ordre else []
    communs = {nom for progs, appels, _ in branches.values() if progs for nom, _ in appels}
    communes_locales = {nom for progs, _, appelees in branches.values() if progs for nom in appelees}
    etapes = []
    for e in ordre:
        progs, appels, appelees = branches.get(e) or ([], [], set())
        partages = sorted(nom for nom, _ in appels if not progs and nom in communs)
        partages += sorted(nom for nom in appelees if not progs and nom in communes_locales)
        internes = appels if not progs and appels and not partages else []
        if not progs and partages:
            anomalies.append("moulinette, étape %s : AUCUN PROGRAMME LU dans `faire`, et ses appels %s sont ceux des "
                             "étapes à programme (comptabilité commune) — programme perdu ?" % (e, ", ".join(partages)))
        elif not progs and not internes:
            anomalies.append("moulinette, étape %s : NI PROGRAMME NI APPEL INTERNE LU dans `faire`" % e)
        etapes.append((e, progs, internes))
    return etapes, anomalies


def marquer(mode_appelant, contexte):
    """Marque une étape AUTOMATIQUE, À LA MAIN ou ATTEND JEAN-LUC.

    ① RÔLE — Appliquer la règle de marquage écrite en tête.
    ② CONTEXTE D'APPEL — `fabriquer`, une fois par programme cité.
    ③ ENTRÉE — `mode_appelant` : le marquage de l'appelant ; `contexte` : le ② du programme appelé, ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le marquage.
      [rend: 1]
    ⑥ TRAITEMENT — MOTIF_ATTEND dans le contexte → ATTEND JEAN-LUC ; sinon le marquage de l'appelant.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — L'appelant décide comment l'étape part ; le programme appelé dit s'il attend Jean-Luc.
    ⑨ CE QUI CLOCHE — Lecture de mots : limite ③ de la tête.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return "ATTEND JEAN-LUC" if contexte and MOTIF_ATTEND.search(contexte) else mode_appelant


def fabriquer(racine):
    """Fabrique le texte de la carte.

    ① RÔLE — Assembler la carte depuis les lectures du code.
    ② CONTEXTE D'APPEL — `main`, une fois ; l'épreuve de la carte.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — Celles de `pas_du_soir` et `etapes_de_la_moulinette`.
    ⑤ SORTIE — DEUX valeurs : le texte de la carte ; la liste des anomalies.
      [rend: 2]
    ⑥ TRAITEMENT — Mention « FABRIQUÉE — ne pas éditer » en tête · anomalies · le soir, pas par pas · la moulinette,
      étape par étape, chaque étape interne avec sa fonction (`interne`) · les limites, lues dans ce programme même.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir la tête.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ; lève ce que lèvent les lectures des deux sources.
      [sort: non]
    """
    nom_soir, pas = pas_du_soir(racine)
    mode_soir, raison = reveil_du_soir(racine)
    etapes, anomalies = etapes_de_la_moulinette(racine)
    _, ctx_moul, an_moul = elements(racine, MOULINETTE.replace(os.sep, "/"))
    mode_moul = "À LA MAIN" if (ctx_moul or "").startswith("À la main") else "AUTOMATIQUE"
    corps = []

    def bloc(chemin, mode):
        """Écrit un programme cité.

        ① RÔLE — Une entrée de la carte.
        ② CONTEXTE D'APPEL — `fabriquer`, une fois par programme cité.
        ③ ENTRÉE — `chemin` : le programme ; `mode` : le marquage de l'appelant.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — `elements`, `marquer`, lignes ajoutées à `corps`, anomalie ajoutée à `anomalies`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Une seule mise en forme pour les deux circuits.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Modifie `corps` et `anomalies`.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        role, ctx, an = elements(racine, chemin)
        if an:
            anomalies.append(an)
        corps.append("- `%s` — **%s**" % (chemin, marquer(mode, ctx) if not an else "❌ " + an))
        corps.append("  - ① RÔLE — %s" % (role or "❌ ABSENT"))
        corps.append("  - ② CONTEXTE D'APPEL — %s" % (ctx or "❌ ABSENT"))

    def interne(appel, module, mode):
        """Écrit une étape interne citée.

        ① RÔLE — Une entrée de la carte pour une fonction que l'enchaîneur appelle sans lancer de programme.
        ② CONTEXTE D'APPEL — `fabriquer`, une fois par appel interne d'une étape de la moulinette.
        ③ ENTRÉE — `appel` : « alias.fonction » tel que l'enchaîneur l'écrit ; `module` : le chemin du module ;
          `mode` : le marquage de l'enchaîneur.
        ④ CONDITIONS D'ENTRÉE — `appel` porte un point.
        ⑤ SORTIE — —
          [rend: rien]
        ⑥ TRAITEMENT — `elements` sur la fonction, `marquer`, lignes ajoutées à `corps`, anomalie ajoutée à
          `anomalies`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — La carte dit ce que fait l'étape, comme pour un programme : le rôle est dans la fonction.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Modifie `corps` et `anomalies`.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        role, ctx, an = elements(racine, module, appel.split(".", 1)[1])
        if an:
            anomalies.append(an)
        corps.append("- étape interne : `%s` — fonction de `%s`, appelée dans l'enchaîneur, aucun programme lancé — **%s**"
                     % (appel, module, marquer(mode, ctx) if not an else "❌ " + an))
        corps.append("  - ① RÔLE — %s" % (role or "❌ ABSENT"))
        corps.append("  - ② CONTEXTE D'APPEL — %s" % (ctx or "❌ ABSENT"))

    corps += ["", "## 1 · LE CIRCUIT DU SOIR — « %s » (`%s`)" % (nom_soir, SOIR.replace(os.sep, "/")), "",
              "Marquage des pas : **%s** — %s." % (mode_soir, raison), ""]
    for i, p in enumerate(pas, 1):
        traits = [mode_soir] + (["non bloquant (continue-on-error)"] if p["non_bloquant"] else []) + \
                 (["seulement si : `%s`" % p["condition"]] if p["condition"] else [])
        corps.append("### Pas %d — %s · %s" % (i, p["nom"], " · ".join(traits)))
        if not p["programmes"]:
            corps.append("- aucun programme : commandes écrites dans le fichier de tâches")
        for prog in p["programmes"]:
            bloc(prog, mode_soir)
        corps.append("")
    corps += ["## 2 · LA MOULINETTE — `%s`" % MOULINETTE.replace(os.sep, "/"), "",
              "L'enchaîneur : **%s** — ② CONTEXTE D'APPEL — %s" % (mode_moul, ctx_moul or "❌ ABSENT"), ""]
    if an_moul:
        anomalies.append(an_moul)
    for i, (e, progs, internes) in enumerate(etapes, 1):
        corps.append("### Étape %d — %s%s" % (i, e, " · ÉTAPE INTERNE" if internes else ""))
        for prog in progs:
            bloc(prog, mode_moul)
        for appel, module in internes:
            interne(appel, module, mode_moul)
        corps.append("")
    limites = LIMITES.search(__doc__)
    corps += ["## 3 · LIMITES DE CETTE CARTE (lues dans le texte de tête du programme qui la fabrique)", "",
              " ".join(l.strip() for l in limites.group(0).splitlines()) if limites else "❌ LIMITES ILLISIBLES", ""]
    heure = datetime.datetime.now(_paris()).strftime("%Y-%m-%d_%Hh%M")
    tete = ["<!-- FABRIQUÉE — ne pas éditer : toute modification à la main sera écrasée. -->",
            "# CARTE DU CIRCUIT — FABRIQUÉE — ne pas éditer", "",
            "Fabriquée le %s (Paris) par `programmes/FABRIQUER_LA_CARTE_DU_CIRCUIT.py`, depuis le seul code." % heure,
            "Simulation uniquement : aucun ordre réel, jamais.", "",
            "## ANOMALIES : %s" % ("aucune" if not anomalies else "%d — LA CARTE ROUGIT" % len(anomalies))]
    tete += ["- ❌ %s" % a for a in anomalies]
    return "\n".join(tete + corps) + "\n", anomalies


def _paris():
    """Rend le fuseau de Paris.

    ① RÔLE — Horodater en Europe/Paris.
    ② CONTEXTE D'APPEL — `fabriquer`, une fois.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — La base des fuseaux est installée.
    ⑤ SORTIE — UNE valeur : le fuseau.
      [rend: 1]
    ⑥ TRAITEMENT — ZoneInfo.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Horodatage Europe/Paris exigé dans chaque en-tête.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève si la base des fuseaux manque.
      [sort: non]
    """
    from zoneinfo import ZoneInfo
    return ZoneInfo("Europe/Paris")


def main(argv):
    """Point d'entrée.

    ① RÔLE — Voir la tête.
    ② CONTEXTE D'APPEL — Le bloc final ; l'épreuve de la carte.
    ③ ENTRÉE — `argv` : la racine, puis facultativement le chemin de la carte.
    ④ CONDITIONS D'ENTRÉE — Voir la tête.
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2 (voir la tête).
      [rend: 1]
    ⑥ TRAITEMENT — Arguments · `fabriquer` (une erreur de lecture d'une source → 2, rien d'écrit) · écriture ·
      anomalies affichées.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un contrôle qui n'a pas pu tourner rend un code non nul.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit la carte.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if len(argv) not in (1, 2):
        print("usage : FABRIQUER_LA_CARTE_DU_CIRCUIT.py <racine> [<carte>]")
        return 2
    racine = os.path.abspath(argv[0])
    sortie = argv[1] if len(argv) == 2 else os.path.join(racine, CARTE)
    try:
        texte, anomalies = fabriquer(racine)
    except Exception as e:  # une source absente ou illisible : la carte n'a pas pu être fabriquée (R-734)
        print("ARRÊT : la carte n'a pas pu être fabriquée : %s: %s" % (type(e).__name__, e))
        return 2
    os.makedirs(os.path.dirname(os.path.abspath(sortie)), exist_ok=True)
    with open(sortie, "w", encoding="utf-8") as f:
        f.write(texte)
    print("carte écrite : %s" % sortie)
    for a in anomalies:
        print("ANOMALIE : %s" % a)
    return 1 if anomalies else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
