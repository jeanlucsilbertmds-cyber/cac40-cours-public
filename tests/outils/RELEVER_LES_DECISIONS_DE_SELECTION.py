#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RELEVER_LES_DECISIONS_DE_SELECTION.py — Dim 13-12-2026 (Paris). Outil de relevé. Simulation uniquement : aucun
ordre réel, jamais.

① RÔLE — Relever, PAR PROGRAMME et non à l'œil, toutes les actions du BACKLOG datées d'une période, sur main et sur
  toutes les branches travail-*, dire lesquelles touchent la sélection des stratégies, et si chacune est citée au
  « JOURNAL DES DÉCISIONS SUR LA SÉLECTION DES STRATÉGIES » (R-774).
② CONTEXTE D'APPEL — À la main, par celui qui tient le journal (A-1474), depuis la racine d'un clone à jour
  (`git fetch` fait) : `python3 -B tests/outils/RELEVER_LES_DECISIONS_DE_SELECTION.py [du JJ/MM] [au JJ/MM]
  [document <chemin>]` (`document` : lire un autre exemplaire du document, par exemple une version ancienne extraite
  par `git show`, pour éprouver le relevé sur un cas qui doit échouer).
③ ENTRÉE — Les bornes de la période (par défaut 10/12 et 13/12), les BACKLOG_DECISIONS.md de origin/main et de chaque
  origin/travail-*, le document gouvernance/COMMENT_UNE_STRATEGIE_EST_REGLEE_PUIS_JUGEE.md de l'arbre courant.
④ CONDITIONS D'ENTRÉE — Un dépôt git avec ses branches distantes à jour.
⑤ SORTIE — UNE valeur, le code : 0 si chaque action qui touche la sélection est citée au journal, 1 sinon ; et une
  ligne par action : « A-<n> <statut et date> DÉCISION|tâche · SÉLECTION oui|non · JOURNAL oui|non · <branche> ·
  <début de l'EN BREF> ».
  [rend: 1]
⑥ TRAITEMENT — ① pour chaque branche, les lignes « | A-<n> | … | <STATUT>·JJ/MM … | » du BACKLOG ; une action vue sur
  plusieurs branches est gardée UNE fois (celle de main d'abord, sinon la première branche dans l'ordre alphabétique) ·
  ② garder celles dont la date de la colonne de statut tombe dans la période · ③ DÉCISION si le statut est dans
  STATUTS_DE_DECISION ou si le texte porte une marque de MARQUES_DE_DECISION, sinon tâche ;
  une ligne sans colonne de statut datée prend la première date JJ-MM-AAAA de son texte · ④ SÉLECTION oui si c'est une décision et que le texte porte un mot de
  MOTS_DE_LA_SELECTION (sans accents, en minuscules) · ⑤ JOURNAL oui si « A-<n> » apparaît dans la section du journal
  (comme entrée, ou dans la liste des décisions laissées hors du journal, où chaque décision est classée).
⑦ UNITÉ — actions.
⑧ POURQUOI — Relecture de Cowork du 13-12-2026 à 15h33 (N1, BLOQUANT) : la première version du journal en omettait au
  moins douze (A-1369 … A-1415), relevées par un programme de Cowork ; la consigne de Jean-Luc du 13-12-2026 à 14h24
  dit « toutes les décisions ». Ce qu'un programme peut faire, un programme le fait (R-754).
⑨ CE QUI CLOCHE — Le classement « touche la sélection » est fait par mots : il SUR-DÉTECTE (une action d'organisation
  qui cite « juge » passe pour sélection) ; chaque « oui » est donc relu par celui qui écrit le journal, qui peut le
  verser à la liste des actions laissées hors du journal. Une action dont la date n'est pas dans la colonne de statut
  n'est pas vue.
⑩ EFFET — Lit git ; n'écrit rien.
⑪ TERMINAISON — Rend la main ; un appel à git qui échoue arrête le programme. [sort: oui — code]
"""
import re
import subprocess
import sys
import unicodedata

DOC = "gouvernance/COMMENT_UNE_STRATEGIE_EST_REGLEE_PUIS_JUGEE.md"
MOTS_DE_LA_SELECTION = ("juge", "jugement", "regl", "banc", "porte", "controle", "seuil", "univers", "verdict",
                        "sharpe", "pbo", "pire", "manque", "composition", "repetition", "tricheur", "examen",
                        "strategie", "moulinette", "filtre", "essais", "hasard", "calibr")
# les statuts qui disent une DÉCISION (de Jean-Luc, ou d'un choix à lui faire confirmer) ; « À FAIRE », « EN COURS »,
# « FAIT » disent une tâche : elle n'est pas une décision et n'entre pas au journal (le journal cite la décision qui
# l'a ouverte)
STATUTS_DE_DECISION = ("DECIDE", "TRANCHE", "REPORTE", "A DECIDER", "A TRANCHER", "NOTE POUR PLUS TARD")
LIGNE = re.compile(r"^\| (A-\d+) \|(.*)$")
DATE = re.compile(r"\|\s*([A-ZÀ-Ü' ]+?)\s*·\s*(\d\d)/(\d\d)([^|]*)\|")
# repli pour une ligne sans colonne de statut datée (exemple réel : A-1395, une seule cellule) : la première date
# « JJ-MM-AAAA » du texte
DATE_DU_TEXTE = re.compile(r"\b(\d\d)-(\d\d)-20\d\d\b")
# une décision rapportée dans le texte, quel que soit le statut (exemple réel : A-1469, statut « À FAIRE », porte
# « décision de Jean-Luc, 13-12-2026 à 01h18 »)
MARQUES_DE_DECISION = ("decision de jean-luc", "decide par jean-luc", "decisions de jean-luc", "jean-luc (decide)")


def plat(t):
    """Texte sans accents, en minuscules. ① RÔLE — comparer des mots. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — un texte.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — NFD sans marques. ⑦ UNITÉ — —.
    ⑧ POURQUOI — « contrôle » et « controle » sont le même mot. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn").lower()


def git(*a):
    """Lance git et rend sa sortie. ① RÔLE — lire les branches. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — arguments.
    ④ CONDITIONS D'ENTRÉE — dépôt git. ⑤ SORTIE — UNE valeur : texte. [rend: 1] ⑥ TRAITEMENT — subprocess. ⑦ UNITÉ — —.
    ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    return subprocess.run(["git"] + list(a), capture_output=True, text=True, check=True).stdout


def main(argv):
    """Le relevé. ① RÔLE — en-tête ①. ② CONTEXTE D'APPEL — ligne de commande. ③ ENTRÉE — argv. ④ CONDITIONS D'ENTRÉE —
    en-tête ④. ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — en-tête ⑥. ⑦ UNITÉ — actions.
    ⑧ POURQUOI — en-tête ⑧. ⑨ CE QUI CLOCHE — en-tête ⑨. ⑩ EFFET — imprime. ⑪ TERMINAISON — rend la main. [sort: non]"""
    du = argv[argv.index("du") + 1] if "du" in argv else "10/12"
    au = argv[argv.index("au") + 1] if "au" in argv else "13/12"
    cle = lambda jm: (jm[3:5], jm[0:2])
    refs = ["origin/main"] + sorted(r.strip() for r in git("branch", "-r", "--list", "origin/travail-*").splitlines())
    vues = {}
    for r in refs:
        try:
            texte = git("show", "%s:BACKLOG_DECISIONS.md" % r)
        except subprocess.CalledProcessError:
            continue
        for l in texte.splitlines():
            m = LIGNE.match(l)
            if m and m.group(1) not in vues:
                d = DATE.search(l)
                if d:
                    vues[m.group(1)] = (r.replace("origin/", ""), d.group(1).strip(), d.group(2) + "/" + d.group(3),
                                        d.group(4).strip(), l)
                else:
                    d = DATE_DU_TEXTE.search(l)
                    if d:
                        vues[m.group(1)] = (r.replace("origin/", ""), "SANS STATUT", d.group(1) + "/" + d.group(2), "", l)
    doc = open(argv[argv.index("document") + 1] if "document" in argv else DOC, encoding="utf-8").read()
    i = doc.find("## JOURNAL DES DÉCISIONS SUR LA SÉLECTION")
    journal = doc[i:doc.find("\n## ", i + 5)] if i >= 0 else ""
    manque = 0
    for a in sorted(vues, key=lambda x: int(x[2:])):
        br, statut, jm, heure, l = vues[a]
        if not (cle(du) <= cle(jm) <= cle(au)):
            continue
        decision = (plat(statut).strip() in [plat(s).lower() for s in STATUTS_DE_DECISION]
                    or any(m in plat(l) for m in MARQUES_DE_DECISION))
        sel = decision and any(m in plat(l) for m in MOTS_DE_LA_SELECTION)
        dans = re.search(r"\b%s\b" % re.escape(a), journal) is not None
        manque += sel and not dans
        bref = re.sub(r"\*\*EN BREF\*\* *: *", "", l.split("|")[2]).strip()[:90]
        print("%s %s·%s %s %s · SÉLECTION %s · JOURNAL %s · %s · %s" % (
            a, statut, jm, heure, "DÉCISION" if decision else "tâche", "oui" if sel else "non",
            "oui" if dans else "non", br, bref))
    print("BILAN : %d action(s) datée(s) du %s au %s ; %d touchant la sélection absente(s) du journal"
          % (sum(1 for a in vues if cle(du) <= cle(vues[a][2]) <= cle(au)), du, au, manque))
    return 1 if manque else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
