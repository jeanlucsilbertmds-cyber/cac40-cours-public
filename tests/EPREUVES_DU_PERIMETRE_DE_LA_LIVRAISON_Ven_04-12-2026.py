#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Éprouve le périmètre du garde-fou des livraisons (A-1262), et le sabote pour vérifier que ses épreuves mordent.

Simulation uniquement : aucun ordre réel, jamais.

USAGE : python3 tests/EPREUVES_DU_PERIMETRE_DE_LA_LIVRAISON_Ven_04-12-2026.py <racine du dépôt>

① RÔLE — Prouver la décision de Jean-Luc du 04-12-2026 à 22h07 (A-1262, « Il ne juge que ce que la livraison
  modifie ») sur programmes/CONTROLER_MA_LIVRAISON.py : un défaut de code APPORTÉ par la livraison refuse toujours ;
  un défaut ANCIEN, hors de ce que la livraison modifie, est affiché en dette sans refuser ; une base absente ou
  illisible rend un code non nul. Puis saboter le périmètre (« tout », « rien », « sans les faits recalculés ») et
  exiger que le cas précis qui le surveille rougisse. Depuis le 05-12-2026 (A-1297, décision de Jean-Luc vers 00h48 :
  la base est la base commune avec origin/main), saboter aussi la BASE : (d4) remettre l ancienne base, la pointe
  relue nommée par echanges/RELU.md ; (d5) prendre la pointe de origin/main au lieu de la base commune.
② CONTEXTE D APPEL — À la main, après toute modification du périmètre du garde-fou ; cité dans la livraison A-1262.
③ ENTRÉE — Un argument : la racine du dépôt, qui porte programmes/CONTROLER_MA_LIVRAISON.py et
  programmes/EPREUVES_DU_GARDE_FOU.py (dont les cas « A-1262 : … » et le dépôt jetable sont réemployés, R-708).
④ CONDITIONS D ENTRÉE — git installé ; pouvoir créer des dossiers temporaires ; les voisins du garde-fou présents
  (ceux que `copie_du_garde_fou` recopie).
⑤ SORTIE — Le code : 0 si tout est vert, 1 si un cas tombe à côté ou si un sabotage n est vu par aucun des cas qu il
  doit faire rougir, 2 si une ligne à saboter est introuvable ou multiple (le sabotage ne peut rien conclure, R-734).
⑥ TRAITEMENT — ① charger les cas A-1262 et A-1297 et le document de référence d EPREUVES_DU_GARDE_FOU · ② les jouer sur le vrai
  garde-fou (le témoin) : tous doivent rendre leur verdict · ③ pour chaque sabotage, écrire une copie du garde-fou
  où une seule ligne est remplacée, rejouer les mêmes cas, et exiger que CHAQUE cas nommé par le sabotage rougisse.
⑦ UNITÉ — Des NOMBRES DE CAS et des CODES DE SORTIE.
⑧ POURQUOI — Un jeu d épreuves se sabote contre sa propre correction : une épreuve qui reste verte quand on retire
  ce qu elle teste est une décoration (R-731). Consigne du Chat du 04-12-2026 : « sabotage périmètre = tout → (b) doit
  rougir ; sabotage périmètre = rien → (a) doit rougir ». Consigne du Chat du 05-12-2026 (A-1297) : le sabotage
  « remettre l ancienne base » doit rougir — sur le cas réel du 04-12-2026, cette base rangeait en dette 106 défauts
  jamais entrés dans main.
⑨ CE QUI CLOCHE — Les sabotages remplacent des lignes par leur texte exact : une réécriture du garde-fou les rend
  introuvables, et le programme sort alors en 2 au lieu de conclure. Le refus « BASE DE LA LIVRAISON ILLISIBLE » est
  surveillé par le sabotage général d EPREUVES_DU_GARDE_FOU (neutralisation de chaque refus), pas ici.
⑩ EFFET — Crée et efface des dépôts jetables et des copies du garde-fou ; n écrit rien dans le dépôt.
⑪ TERMINAISON — Sort du programme par sa dernière ligne ; chaque garde-fou lancé l est sans délai maximal.
"""
import os
import shutil
import sys

_args = [a for a in sys.argv[1:] if not a.startswith("--")]
RACINE = os.path.abspath(_args[0] if _args else ".")
sys.path.insert(0, os.path.join(RACINE, "programmes"))
import EPREUVES_DU_GARDE_FOU as E  # noqa: E402

CAS = [c for c in E.CAS if c[0].startswith(("A-1262", "A-1297")) or c[0] == "document correct"]
NEUF = ("A-1262 : fonction neuve sans onze éléments", "A-1262 : marque fausse apportée",
        "A-1262 : défaut neuf à côté de la dette")
ANCIEN = ("A-1262 : défaut ancien hors du diff",)
INDIRECT = ("A-1262 : marque rendue fausse par une autre fonction",)
VU_PAR_UN_RELU = ("A-1297 : défaut jamais entré dans main, vu par un RELU",)
MAIN_A_AVANCE = ("A-1297 : main a avancé, base commune",)
# A-1297 (05-12-2026) : la ligne qui prend la base commune avec origin/main, dans `base_commune_avec_main`
LIGNE_DE_LA_BASE = '    m = _git(racine, "merge-base", BASE_DE_MAIN, "HEAD")\n'
# (d4) remettre l ANCIENNE base d A-1262 : la pointe relue nommée par echanges/RELU.md
ANCIENNE_BASE = ('    m = _git(racine, "rev-parse", re.search(r"pointe relue\\W*([0-9a-f]{7,40})", open(os.path.join(racine, '
                 '"echanges", "RELU.md"), encoding="utf-8").read()).group(1))\n')
# (d5) la POINTE de origin/main au lieu de la base commune
POINTE_DE_MAIN = '    m = _git(racine, "rev-parse", BASE_DE_MAIN)\n'
LIGNE_DU_PERIMETRE = ("    return perimetre is None or (chemin in perimetre and (perimetre[chemin] is TOUT or not cle "
                      "or cle in perimetre[chemin]))\n")
LIGNE_DES_FAITS = ("                    or lire.faits_de_la_fonction(f0, arbre0) != lire.faits_de_la_fonction(f, arbre)):\n")
SABOTAGES = [
    # (nom, ligne visée, remplacement, cas qui DOIVENT rougir)
    ("(d1) périmètre = tout", LIGNE_DU_PERIMETRE, "    return True\n", ANCIEN),
    ("(d2) périmètre = rien", LIGNE_DU_PERIMETRE, "    return False\n", NEUF + INDIRECT),
    ("(d3) sans les faits recalculés", LIGNE_DES_FAITS, "                    ):\n", INDIRECT),
    ("(d4) remettre l ancienne base (pointe relue du RELU)", LIGNE_DE_LA_BASE, ANCIENNE_BASE, VU_PAR_UN_RELU),
    ("(d5) pointe de origin/main au lieu de la base commune", LIGNE_DE_LA_BASE, POINTE_DE_MAIN, MAIN_A_AVANCE),
]


def jouer_tous(garde):
    """Joue chaque cas retenu avec un garde-fou donné et rend le nom des cas qui tombent à côté.

    ① RÔLE — Une passe complète des cas A-1262 et A-1297.
    ② CONTEXTE D APPEL — Le corps du programme : le témoin, puis chaque sabotage.
    ③ ENTRÉE — `garde` : le chemin du garde-fou à lancer.
    ④ CONDITIONS D ENTRÉE — Celles du module.
    ⑤ SORTIE — UNE valeur : la liste des noms des cas dont le verdict n est pas celui attendu.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque cas, `E.lancer_un_cas`, puis comparer le code et le texte exigé (`sortie_contient`).
    ⑦ UNITÉ — Des cas.
    ⑧ POURQUOI — Même jugement que `E.jouer`, recopié à l identique sur un garde-fou choisi.
    ⑨ CE QUI CLOCHE — La règle du verdict est écrite ici ET dans `E.jouer` (R-708) : à garder alignées.
    ⑩ EFFET — Dépôts jetables créés et effacés.
    ⑪ TERMINAISON — Rend la main ; chaque garde-fou lancé l est sans délai maximal.
      [sort: non]
    """
    rouges = []
    for c in CAS:
        nom, texte, attendu = c[0], c[1], c[2]
        programmes = c[4] if len(c) > 4 else E._DEFAUT
        montage = c[5] if len(c) > 5 else None
        r = E.lancer_un_cas(garde, texte, programmes, montage)
        ok = r.returncode == attendu and all(x in r.stdout for x in (montage or {}).get("sortie_contient", ()))
        if not ok:
            rouges.append(nom)
    return rouges


print(f"  PÉRIMÈTRE DU GARDE-FOU (A-1262, A-1297) — {len(CAS)} cas, {len(SABOTAGES)} sabotages")
temoin = jouer_tous(E.GARDE)
for c in CAS:
    print(f"  {'❌' if c[0] in temoin else 'OK'}  témoin · {c[0]} (attendu {c[2]})")
code = 1 if temoin else 0
source = open(E.GARDE, encoding="utf-8").read()
for nom, avant, apres, doivent in SABOTAGES:
    if source.count(avant) != 1:
        print(f"  ❌ {nom} : ligne visée introuvable ou multiple ({source.count(avant)}) — rien n est conclu")
        sys.exit(2)
    d, g = E.copie_du_garde_fou(source.replace(avant, apres).split("\n"))
    try:
        rouges = jouer_tous(g)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    manquent = [x for x in doivent if x not in rouges]
    print(f"  {'OK' if not manquent else '❌'}  sabotage {nom} → rouges : {', '.join(rouges) or 'aucun'}"
          + (f" · DEVAIENT ROUGIR : {', '.join(manquent)}" if manquent else ""))
    if manquent:
        code = 1
print(f"  CODE {code}")
sys.exit(code)
