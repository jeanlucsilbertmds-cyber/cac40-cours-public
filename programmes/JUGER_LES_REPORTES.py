#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""JUGER_LES_REPORTES — Mer 23-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Du lundi au vendredi, la certification ne joue pas les épreuves de 40 minutes ou plus qui ont leur propre
code d'épreuve longue (décision de Jean-Luc du 23-12-2026 à 14h09, « je suis OK pour A1 »). Chacune est jugée par ce code
propre, joué chaque week-end sur GitHub. Ce programme dit, pour chacune, si ce code a rendu un résultat VERT, de moins de
8 jours, sur le code de main ; il dit aussi quels codes le week-end doit rejouer.
LA LIMITE : un défaut qui touche une épreuve reportée peut attendre jusqu'à 8 jours avant d'être vu. Le point ③ d'A-1370
(l'installeur exige ces épreuves quand l'installation touche leur code) N'EST PAS CONSTRUIT au 23-12-2026.

① RÔLE — Le seul juge des épreuves reportées, et la seule liste des codes à rejouer.
② CONTEXTE D'APPEL — programmes/audit_ecosysteme.py, maillon 22, chaque soir (`juger`) ; programmes/ALIMENTER_GITHUB.py, le
  dimanche et le lundi (`codes_a_rejouer`) ; à la main : python3 programmes/JUGER_LES_REPORTES.py <racine>.
③ ENTRÉE — `sys.argv[1]` : la racine d'un clone COMPLET du dépôt privé, placé sur main.
④ CONDITIONS D'ENTRÉE — Les branches epreuves-longues/… sont récupérées dans le clone, et son historique est entier.
⑤ SORTIE — À la main : la phrase du jugement, et un code : 0 tout est vert, 1 alerte, 2 le jugement n'a pas pu se faire.
⑥ TRAITEMENT — `juger`.
⑦ UNITÉ — Des jours.
⑧ POURQUOI — Superviseur R-759 du 23-12-2026 : « RUSTINE, À REPRENDRE » sur un premier passage du week-end qui jugeait les
  reportés sous la mesure de couverture, où ils sont coupés. Construit le point ④ d'A-1370 (« une tâche hebdomadaire du
  week-end rejoue les épreuves en entier »).
⑨ CE QUI CLOCHE — Une épreuve dont le code propre ne sait plus tourner (code 2) ou dont le dernier résultat est illisible
  n'est plus reportée : elle disparaît d'ici et revient à la certification de la semaine. De même une épreuve rouge la
  dernière nuit (commentaire de SEUIL_DU_REPORT dans programmes/CERTIFIER_LA_VERSION.py).
⑩ EFFET — Lance git en lecture.
⑪ TERMINAISON — Sort par sys.exit quand il est lancé à la main ; chaque appel à git est borné.
  [sort: oui]
"""
import json
import os
import sys
import time
from datetime import datetime
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import CERTIFIER_LA_VERSION as CV  # noqa: E402  la règle du report (R-708)
import INSTALLER as I  # noqa: E402  la tolérance du code 1, la même qu'à l'installation (R-708)

LIMITE_DITE = (f"limite : un défaut touchant une épreuve reportée peut attendre {CV.AGE_MAX_D_UN_RESULTAT} jours ; "
               "l'installeur ne les exige pas encore (A-1370 ③, non construit)")


def faits_du_report(racine):
    """Rend ce que la règle du report lit au dépôt : épreuves, durées, table, et les candidats au report.

    ① RÔLE — Une seule lecture pour les deux listes qui suivent. ② CONTEXTE D'APPEL — `codes_des_reportes`,
    `codes_a_rejouer`. ③ ENTRÉE — `racine`. ④ CONDITIONS D'ENTRÉE — Voir la fiche en tête.
    ⑤ SORTIE — QUATRE valeurs : les lancements, les durées, la table, {clé : codes} des candidats. [rend: 4]
    ⑥ TRAITEMENT — les fonctions de CERTIFIER_LA_VERSION. ⑦ UNITÉ — Des secondes. ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit des fichiers. ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    lancements, _ = CV.lister_les_epreuves(racine)
    durees = CV.durees_relevees(racine)
    table = json.load(open(os.path.join(racine, CV.LANCEMENT), encoding="utf-8"))
    return lancements, durees, table, CV.candidats_au_report(lancements, durees, table)


def codes_a_rejouer(racine):
    """Rend les codes que le week-end rejoue : ceux de TOUTE épreuve longue qui a son code propre, reportée ou non.

    ① RÔLE — La liste de la demande du dimanche, calculée depuis la règle.
    ② CONTEXTE D'APPEL — ALIMENTER_GITHUB.demander_les_reportes.
    ③ ENTRÉE — `racine`. ④ CONDITIONS D'ENTRÉE — Voir la fiche en tête.
    ⑤ SORTIE — UNE valeur : la liste triée des codes. [rend: 1]
    ⑥ TRAITEMENT — les candidats (durée et code), sans regarder leur dernier résultat ni leur dernière nuit.
    ⑦ UNITÉ — — ⑧ POURQUOI — Une épreuve gardée en semaine parce qu'elle y est coupée, ou parce que son dernier résultat est
    illisible, n'en sort que par un résultat vert plus récent : ne pas la redemander l'y laisserait pour toujours.
    ⑨ CE QUI CLOCHE — Comblement, qui refuse de démarrer sur GitHub, est demandé pour rien (0 s) tant qu'il n'est pas réparé.
    ⑩ EFFET — Lit des fichiers. ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    return sorted({c for codes in faits_du_report(racine)[3].values() for c in codes})


def codes_des_reportes(racine):
    """Rend les lancements reportés en semaine, chacun avec les codes propres qui le jugent.

    ① RÔLE — La liste, calculée depuis la règle, jamais écrite à la main.
    ② CONTEXTE D'APPEL — `juger`.
    ③ ENTRÉE — `racine` : voir la fiche en tête.
    ④ CONDITIONS D'ENTRÉE — Voir la fiche en tête.
    ⑤ SORTIE — UNE valeur : {clé du lancement : liste de codes}.
      [rend: 1]
    ⑥ TRAITEMENT — les fonctions de CERTIFIER_LA_VERSION : épreuves, durées, candidats, derniers résultats, règle.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : deux rédactions de la règle divergeraient.
    ⑨ CE QUI CLOCHE — La liste est celle de maintenant ; la dernière nuit a pu en reporter une autre.
    ⑩ EFFET — Lit des fichiers, lance git.
    ⑪ TERMINAISON — Rend la main, ou lève (table ou épreuve illisible).
      [sort: non]
    """
    lancements, durees, table, candidats = faits_du_report(racine)
    sorties = CV.derniers_resultats_propres(racine, [c for v in candidats.values() for c in v], time.time(), table)
    return {cle: candidats[cle] for cle in CV.a_reporter_au_passage_complet(lancements, durees, table, sorties,
                                                                            CV.derniere_nuit(racine))}


def defaut_du_code(racine, code, entree, maintenant):
    """Dit ce qui manque au dernier résultat d'un code propre sur main, ou None s'il est bon.

    ① RÔLE — Le jugement d'UN code. ② CONTEXTE D'APPEL — `juger`, une fois par code.
    ③ ENTRÉE — `racine` · `code` · `entree` : l'entrée de la table (celle de la famille pour une tranche) · `maintenant` : une
      heure avec son fuseau.
    ④ CONDITIONS D'ENTRÉE — L'historique du clone est entier (vérifié par `juger`).
    ⑤ SORTIE — UNE valeur : None, ou « aucun résultat sur main », « vieux de N jours », « code N ».
      [rend: 1]
    ⑥ TRAITEMENT — garder les résultats lisibles dont la pointe jouée est un ancêtre de la version auditée (ou elle-même) ;
      le passage de plus grand numéro fait foi ; son âge (champ « fin », heure de Paris) ; son code : 0, ou 1 admis par
      INSTALLER.code_1_tolere.
    ⑦ UNITÉ — Des jours.
    ⑧ POURQUOI — Un vert rendu sur une version en attente jamais installée ne dit rien du code de main.
    ⑨ CE QUI CLOCHE — Un vert rendu sur un ancêtre d'il y a 7 jours vaut, même si le code a changé depuis : c'est la limite
      dite (LIMITE_DITE).
    ⑩ EFFET — Lance git en lecture. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    sur_main = [(p, res) for p, res in I.RL.resultats_d_une_epreuve(racine, code, I.L.git)
                if res and res.get("pointe_jouee")
                and I.L.git(racine, "merge-base", "--is-ancestor", res["pointe_jouee"], "HEAD").returncode == 0]
    if not sur_main:
        return "aucun résultat sur main"
    passage, res = sur_main[-1]
    try:
        fin = datetime.strptime(res.get("fin") or "", "%Y-%m-%d %H:%M:%S").replace(tzinfo=ZoneInfo("Europe/Paris"))
    except ValueError:
        return "date illisible"
    if res.get("code_de_sortie") != 0 and not I.code_1_tolere(racine, entree, code, passage, res):
        return f"code {res.get('code_de_sortie')} le {fin:%d-%m}"
    age = (maintenant - fin).total_seconds() / 86400
    return f"vieux de {age:.0f} jours" if age > CV.AGE_MAX_D_UN_RESULTAT else None


def juger(racine, maintenant):
    """Dit si chaque épreuve reportée a un résultat vert et récent de son code propre.

    ① RÔLE — L'alerte du radar. ② CONTEXTE D'APPEL — Le maillon 22 du radar ; `main`.
    ③ ENTRÉE — `racine` · `maintenant` : une heure avec son fuseau. ④ CONDITIONS D'ENTRÉE — Voir la fiche en tête.
    ⑤ SORTIE — DEUX valeurs : vrai si tout est vert ; la phrase, qui nomme chaque code en défaut et porte LIMITE_DITE.
      [rend: 2]
    ⑥ TRAITEMENT — refuser un clone superficiel ; `codes_des_reportes` ; `defaut_du_code` pour chaque code.
    ⑦ UNITÉ — Des jours. ⑧ POURQUOI — Voir la fiche en tête.
    ⑨ CE QUI CLOCHE — Avant le premier week-end, des reportés sans résultat récent sur main sont en alerte : elle est vraie.
    ⑩ EFFET — Lance git en lecture. ⑪ TERMINAISON — Rend la main, ou lève (clone superficiel, table illisible).
      [sort: non]
    """
    if I.L.git(racine, "rev-parse", "--is-shallow-repository").stdout.strip() != "false":
        raise ValueError("clone superficiel ou sans git : l'ascendance des résultats ne se lit pas")
    table = json.load(open(os.path.join(racine, CV.LANCEMENT), encoding="utf-8"))["epreuves_longues"]
    forme = {"forme_de_tranche": CV.voisin("FABRIQUER_LE_CIRCUIT_PUBLIC.py").FORME_D_UNE_TRANCHE}
    entrees = dict(I.entrees_des_tranches(table, forme), **table)
    reportes = codes_des_reportes(racine)
    defauts = []
    for codes in reportes.values():
        for code in codes:
            d = defaut_du_code(racine, code, entrees.get(code), maintenant)
            if d:
                defauts.append(f"{code} ({d})")
    if defauts:
        return False, (f"ÉPREUVES REPORTÉES SANS RÉSULTAT VERT DE LEUR CODE PROPRE — {len(defauts)} : " + ", ".join(defauts)
                       + " — " + LIMITE_DITE)
    return True, f"{len(reportes)} épreuve(s) reportée(s), chacune verte sous son code propre — " + LIMITE_DITE


def main():
    """Juge la racine donnée et sort.

    ① RÔLE — L'usage à la main. ② CONTEXTE D'APPEL — La ligne de commande. ③ ENTRÉE — `sys.argv[1]`.
    ④ CONDITIONS D'ENTRÉE — Voir la fiche en tête. ⑤ SORTIE — Le code : 0, 1 ou 2.
      [rend: 1]
    ⑥ TRAITEMENT — `juger` ; toute erreur est dite et rend 2 (R-734). ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit à l'écran. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        bon, texte = juger(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "."), datetime.now(ZoneInfo("Europe/Paris")))
    except Exception as e:   # noqa: BLE001 — R-734
        print(f"IMPOSSIBLE — {type(e).__name__} : {e}")
        return 2
    print(texte)
    return 0 if bon else 1


if __name__ == "__main__":
    sys.exit(main())
