#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RESULTATS_DES_EPREUVES_LONGUES — LE lecteur des résultats rendus par GitHub pour UNE épreuve longue.
Écrit le Jeu 10-12-2026 (Paris), branche travail-portes-du-premier-verdict (A-1371 ①). Simulation uniquement : aucun
ordre réel, jamais.

LE SENS EN TÊTE. Le circuit des épreuves longues joue chaque épreuve sur GitHub et pousse son résultat au dépôt privé,
sur une branche `epreuves-longues/<passage>/<CODE>`, dans le fichier `rapports/epreuves_longues/<passage>/<CODE>/
RESULTAT.json` (champs lus ici : « pointe_jouee », le commit joué ; « code_de_sortie »). Jusqu'au 10-12-2026, cette
lecture n'existait qu'à l'intérieur de `INSTALLER.prouver_les_epreuves`. La porte du premier verdict
(programmes/PORTES_DU_PREMIER_VERDICT, condition E5-K-CALIBRAGE-VERT : « l'épreuve EssaisRessemblance est verte avant le
premier verdict réel ») doit lire la même chose : deux lectures d'une même chose divergent toujours (R-708). La lecture
est donc sortie ici, une fois, et les deux l'appellent. Ce module n'importe rien du dépôt : le juge le charge sans
tirer dans son empreinte les programmes de livraison.

① RÔLE — Rendre, pour un code d'épreuve, chaque passage rendu au dépôt et son RESULTAT.json lu.
② CONTEXTE D'APPEL — `INSTALLER.prouver_les_epreuves` (avec `LIVRER.git`) ; `PORTES_DU_PREMIER_VERDICT.refus_du_calibrage`
  (avec le lanceur git du juge) ; l'épreuve tests/EPREUVES_DES_PORTES_DU_PREMIER_VERDICT_Jeu_10-12-2026.py.
③ ENTRÉE — Voir `resultats_d_une_epreuve`.
④ CONDITIONS D'ENTRÉE — Les branches de résultat ont été récupérées dans le clone (références de suivi
  `refs/remotes/origin/epreuves-longues/…`).
⑤ SORTIE — Voir `resultats_d_une_epreuve`.
⑥ TRAITEMENT — Voir `resultats_d_une_epreuve`.
⑦ UNITÉ — Des numéros de passage GitHub (entiers).
⑧ POURQUOI — R-708 (deux implémentations d'une même chose divergent toujours) ; le git est REÇU de l'appelant pour que
  chaque appelant garde son lanceur (INSTALLER : `LIVRER.git`, que son épreuve remplace ; le juge : le lanceur unique du
  regard, `TENIR_LE_REGISTRE_DES_ESSAIS.lancer_git`).
⑨ CE QUI CLOCHE — Deux autres lectures des mêmes fichiers restent à part : `ETAT_DES_TRAVAUX.resultats_github` (tous les
  codes de toutes les branches, avec un repli sur le journal du circuit quand la pointe manque) et
  `LIVRER.lire_les_resultats` (les fichiers rapatriés sous tests/resultats/). Les réunir ici est à faire (BACKLOG).
⑩ EFFET — Lance git en lecture, par la fonction reçue.
⑪ TERMINAISON — Rend la main. Un de mes appels peut-il ne pas revenir ? Seulement si le git reçu ne revient pas.
"""
import json

# Le préfixe des branches de résultat au dépôt privé (EPREUVES_BRANCHES du fabricant du circuit public), vu depuis un
# clone ; et le dossier où le circuit range RESULTAT.json sur ces branches. Écrits ICI une fois ; INSTALLER les reprend.
BRANCHES_DES_RESULTATS = "refs/remotes/origin/epreuves-longues/"
DOSSIER_DES_RESULTATS = "rapports/epreuves_longues"


def resultats_d_une_epreuve(racine, code, git):
    """Rend chaque passage rendu pour l'épreuve `code`, avec son RESULTAT.json lu (ou None s'il ne se lit pas).

    ① RÔLE — La seule lecture, par code, des résultats GitHub d'une épreuve longue (R-708).
    ② CONTEXTE D'APPEL — `INSTALLER.prouver_les_epreuves`, une fois par code à prouver ;
      `PORTES_DU_PREMIER_VERDICT.refus_du_calibrage`, une fois par porte du juge ; l'épreuve des portes (C1 à C6).
    ③ ENTRÉE — `racine` : le clone · `code` : le code de l'épreuve, tel que dans tests/LANCEMENT_DES_EPREUVES.json
      (exemple réel : « EssaisRessemblance ») · `git` : une fonction git(racine, *arguments) qui rend un objet portant
      `returncode` (entier) et `stdout` (texte), comme `LIVRER.git`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste, triée par numéro de passage croissant, des couples (passage, résultat), où
      `passage` est un entier et `résultat` le dictionnaire lu, ou None quand RESULTAT.json manque, ne se lit pas ou
      n'est pas un dictionnaire. Liste vide : aucune branche de ce code (ou `for-each-ref` en échec : sa sortie vide).
      [rend: 1]
    ⑥ TRAITEMENT — ① `git for-each-ref --format=%(refname) BRANCHES_DES_RESULTATS` ; ② garder les références
      `…/<passage>/<code>` dont le passage est fait de chiffres et le code égal à `code` ; ③ pour chacune, `git show
      <référence>:DOSSIER_DES_RESULTATS/<passage>/<code>/RESULTAT.json`, lu en JSON. Exactement la lecture
      qu'`INSTALLER.prouver_les_epreuves` faisait elle-même jusqu'au 10-12-2026.
    ⑦ UNITÉ — Numéros de passage GitHub.
    ⑧ POURQUOI — Voir l'en-tête du module.
    ⑨ CE QUI CLOCHE — Un `for-each-ref` en échec se confond avec « aucune branche » (comportement repris tel quel
      d'INSTALLER, qui refuse alors « aucune preuve GitHub ») : c'est à l'appelant de vérifier d'abord que git
      fonctionne dans `racine` s'il doit dire pourquoi. Les branches non récupérées dans le clone ne sont pas vues.
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main. Un de mes appels peut-il ne pas revenir ? Seulement si `git` ne revient pas.
      [sort: non]
    """
    rendus = []
    for ref in git(racine, "for-each-ref", "--format=%(refname)", BRANCHES_DES_RESULTATS).stdout.split():
        morceaux = ref[len(BRANCHES_DES_RESULTATS):].split("/")
        if len(morceaux) != 2 or morceaux[1] != code or not morceaux[0].isdigit():
            continue
        lu = git(racine, "show", f"{ref}:{DOSSIER_DES_RESULTATS}/{morceaux[0]}/{code}/RESULTAT.json")
        try:
            res = json.loads(lu.stdout) if lu.returncode == 0 else None
        except ValueError:
            res = None
        rendus.append((int(morceaux[0]), res if isinstance(res, dict) else None))
    return sorted(rendus, key=lambda x: x[0])
