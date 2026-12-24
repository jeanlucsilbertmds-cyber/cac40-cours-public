#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""JUGER_LE_WEEK_END — Mer 23-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

① RÔLE — Dire si les épreuves longues que la certification de nuit ne joue plus (R, programmes/CERTIFIER_LA_VERSION.py,
  `codes_du_week_end`) ont toutes été jouées, et vertes, au passage du dernier week-end.
② CONTEXTE D'APPEL — Le maillon 21 du radar, chaque soir (`juger`) ; ALIMENTER_GITHUB, le week-end (`nom_de_la_semaine`,
  `codes_de_r`) ; à la main : python3 programmes/JUGER_LE_WEEK_END.py <racine>.
③ ENTRÉE — La racine d'un clone du dépôt privé.
④ CONDITIONS D'ENTRÉE — Ses branches epreuves-longues/… sont récupérées.
⑤ SORTIE — À la main : la phrase ; code 0 vert ou pas encore dû, 1 alerte, 2 jugement impossible.
⑥ TRAITEMENT — `juger`.
⑦ UNITÉ — Des semaines ISO.
⑧ POURQUOI — Décision de Jean-Luc du 23-12-2026 à 14h09 (« je suis OK pour A1 ») ; superviseur R-759 du même jour : une liste,
  un passage nommé par semaine, et le radar ne lit que lui. Aucun autre résultat ne compte, même plus récent.
⑨ CE QUI CLOCHE — Un défaut qui touche R peut attendre environ une semaine. Une épreuve entrée dans R depuis le week-end est
  dite absente jusqu'au suivant : c'est vrai, rien ne la joue. A-1370 ③ (l'installeur les exige) n'est pas construit.
⑩ EFFET — Lance git en lecture.
⑪ TERMINAISON — Sort par sys.exit quand il est lancé à la main.
  [sort: oui]
"""
import json
import os
import sys
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import CERTIFIER_LA_VERSION as CV  # noqa: E402
import INSTALLER as I  # noqa: E402  la lecture des résultats et la tolérance du code 1, comme à l'installation (R-708)


def premier_dimanche(racine):
    """Rend le premier dimanche qui suit l'arrivée de ce programme sur la version lue ; avant sa fin, rien n'est dû.

    ① RÔLE — Ne pas crier avant le premier week-end possible, sans date écrite à la main.
    ② CONTEXTE D'APPEL — `juger`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — L'historique est entier.
    ⑤ SORTIE — UNE valeur : une date.
      [rend: 1]
    ⑥ TRAITEMENT — la date du plus ancien commit de la première lignée (sur main : la fusion) qui ajoute ce fichier ; un
    ajout le dimanche même compte pour le suivant.
    ⑦ UNITÉ — Heure de Paris.
    ⑧ POURQUOI — R-728.
    ⑨ CE QUI CLOCHE — Sur une version installée sans commit de fusion, c'est la date d'écriture qui est lue.
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main, ou lève (fichier jamais enregistré, historique coupé).
      [sort: non]
    """
    coupe = I.L.git(racine, "rev-parse", "--is-shallow-repository").stdout.strip()
    if coupe != "false":
        raise ValueError(("clone superficiel" if coupe == "true" else "git ne répond pas sur ce dossier")
                         + " : l'arrivée de JUGER_LE_WEEK_END.py ne se lit pas")
    lu = I.L.git(racine, "log", "--first-parent", "-m", "--diff-filter=A", "--format=%ct", "--",
                 "programmes/JUGER_LE_WEEK_END.py").stdout.split()
    if not lu:
        raise ValueError("l'arrivée de JUGER_LE_WEEK_END.py ne se lit pas dans l'historique")
    arrive = datetime.fromtimestamp(int(lu[-1]), ZoneInfo("Europe/Paris")).date()
    return arrive + timedelta(days=6 - arrive.weekday() or 7)


def nom_de_la_semaine(jour):
    """Rend le nom du passage de la semaine de `jour`, « R2026S52 ».

    ① RÔLE — Une seule écriture du nom.
    ② CONTEXTE D'APPEL — `juger`, ALIMENTER_GITHUB.
    ③ ENTRÉE — `jour` : une date.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte.
      [rend: 1]
    ⑥ TRAITEMENT — l'année et la semaine ISO.
    ⑦ UNITÉ — Semaine ISO (lundi à dimanche).
    ⑧ POURQUOI — Le relais n'admet que lettres et chiffres dans une valeur.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    annee, semaine, _ = jour.isocalendar()
    return f"R{annee}S{semaine:02d}"


def codes_de_r(racine):
    """Rend R au dépôt donné : {lancement : codes}, par la règle du certificateur.

    ① RÔLE — Calculer la liste, jamais l'écrire.
    ② CONTEXTE D'APPEL — `juger`, ALIMENTER_GITHUB.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur.
      [rend: 1]
    ⑥ TRAITEMENT — `codes_du_week_end` sur les épreuves, les
    durées et la table de la racine.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    return CV.codes_du_week_end(CV.lister_les_epreuves(racine)[0], CV.durees_relevees(racine),
                                json.load(open(os.path.join(racine, CV.LANCEMENT), encoding="utf-8")))


def juger(racine, jour):
    """Juge le passage nommé du dernier week-end fini, et lui seul.

    ① RÔLE — Le verdict du radar.
    ② CONTEXTE D'APPEL — Le maillon 21, `main`.
    ③ ENTRÉE — `racine` · `jour` : aujourd'hui.
    ④ CONDITIONS D'ENTRÉE — Voir la fiche en tête.
    ⑤ SORTIE — DEUX valeurs : vrai, faux, ou None (« pas encore dû ») · la phrase.
      [rend: 2]
    ⑥ TRAITEMENT — ⓪ une copie sans « .git » → None, « NON VÉRIFIABLE » (comme le maillon 20) · ① le dernier dimanche avant
      `jour` ; avant `premier_dimanche` → None · ② parmi les branches de résultats
      commitées depuis le samedi, le passage de plus grand numéro dont NOM.txt porte le nom de cette semaine · ③ chaque code
      de R doit y avoir un RESULTAT.json de code 0, ou 1 admis par INSTALLER.code_1_tolere.
      R vide → faux : une liste vide ne prouve rien.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir la fiche en tête.
    ⑨ CE QUI CLOCHE — Une relance dont aucun job n'a déposé de branche ne se voit pas : le passage d'avant fait foi. Une relance
      demande TOUS les codes de R : un code qu'elle ne joue pas est dit absent, même vert au passage d'avant.
      R est celui du jour du jugement, pas celui de la demande : une épreuve entrée dans R depuis le week-end est dite absente
      jusqu'au suivant. C'est vrai, rien ne la joue ; juger sur la demande la dirait verte (RN-3, superviseur du 23-12-2026).
      Remède : déposer à la main une demande NEUVE, avec tous les codes de R du jour (`codes_de_r`), sous le nom du dernier
      week-end, celui que le radar affiche ; redéposer l'ancienne ne jouerait pas le nouveau code.
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main, ou lève (aucune branche de résultats dans le clone).
      [sort: non]
    """
    dimanche = jour - timedelta(days=jour.weekday() + 1)
    if not os.path.exists(os.path.join(racine, ".git")):
        return None, "NON VÉRIFIABLE — épreuves du week-end : cette copie n'a pas d'historique git"
    premier = premier_dimanche(racine)
    if dimanche < premier:
        return None, f"PAS ENCORE DÛ — épreuves du week-end : premier passage attendu le {premier:%d-%m-%Y}"
    nom, tete, dossier = nom_de_la_semaine(dimanche), I.RL.BRANCHES_DES_RESULTATS, I.RL.DOSSIER_DES_RESULTATS
    samedi = datetime.combine(dimanche - timedelta(days=1), datetime.min.time(), ZoneInfo("Europe/Paris")).timestamp()
    refs = [l.split() for l in I.L.git(racine, "for-each-ref", "--format=%(refname) %(committerdate:unix)", tete).stdout.splitlines()]
    if not refs:
        raise ValueError("aucune branche de résultats dans ce clone")
    passages = {}
    for ref, quand in refs:
        passage, _, code = ref[len(tete):].partition("/")
        if passage.isdigit() and int(quand) >= samedi:
            passages.setdefault(int(passage), []).append(code)

    def lire(passage, code, fichier):
        """Rend le texte d'un fichier de résultat, ou None.
        ① RÔLE — Une lecture.
        ② CONTEXTE D'APPEL — `juger`.
        ③ ENTRÉE — `passage` · `code` · `fichier`.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur.
          [rend: 1]
        ⑥ TRAITEMENT — git show.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lance git.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]"""
        r = I.L.git(racine, "show", f"{tete}{passage}/{code}:{dossier}/{passage}/{code}/{fichier}")
        return r.stdout if r.returncode == 0 else None
    passage = next((p for p in sorted(passages, reverse=True)
                    if any((lire(p, c, "NOM.txt") or "").strip() == nom for c in passages[p])), None)
    if passage is None:
        return False, f"ÉPREUVES DU WEEK-END NON JOUÉES — aucun passage {nom}"
    longues = json.load(open(os.path.join(racine, CV.LANCEMENT), encoding="utf-8"))["epreuves_longues"]
    entrees = dict(I.entrees_des_tranches(longues, I.L.constantes_du_fabricant(racine, os.path.join(
        ICI, "FABRIQUER_LE_CIRCUIT_PUBLIC.py"))), **longues)
    defauts, codes = [], sorted({c for v in codes_de_r(racine).values() for c in v})
    if not codes:
        return False, f"ÉPREUVES DU WEEK-END — la liste R est vide : le passage {passage} ({nom}) ne prouve rien"
    for code in codes:
        try:
            res = json.loads(lire(passage, code, "RESULTAT.json") or "")
            sortie = res["code_de_sortie"]
        except (ValueError, KeyError, TypeError):
            defauts.append(f"{code} (absent, annulé ou sans résultat)")
            continue
        if sortie != 0 and not I.code_1_tolere(racine, entrees.get(code), code, passage, res):
            defauts.append(f"{code} (code {sortie})")
    if defauts:
        return False, f"ÉPREUVES DU WEEK-END — passage {passage} ({nom}), {len(defauts)} défaut(s) sur {len(codes)} : " + ", ".join(defauts)
    return True, f"épreuves du week-end : passage {passage} ({nom}), {len(codes)} codes, tous verts"


def main():
    """Juge et sort.
    ① RÔLE — L'usage à la main.
    ② CONTEXTE D'APPEL — La ligne de commande.
    ③ ENTRÉE — sys.argv[1].
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Le code.
      [rend: 1]
    ⑥ TRAITEMENT — `juger` ; une erreur rend 2 (R-734).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit à l'écran.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        bon, texte = juger(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "."), datetime.now(ZoneInfo("Europe/Paris")).date())
    except Exception as e:   # noqa: BLE001
        print(f"IMPOSSIBLE — {type(e).__name__} : {e}")
        return 2
    print(texte)
    return 1 if bon is False else 0


if __name__ == "__main__":
    sys.exit(main())
