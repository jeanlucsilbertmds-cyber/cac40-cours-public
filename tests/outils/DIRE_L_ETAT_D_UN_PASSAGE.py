#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DIRE_L_ETAT_D_UN_PASSAGE.py — Sam 19-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

① RÔLE — Écrire, EN FRANÇAIS ET PAR PROGRAMME, l'état d'un passage d'épreuves GitHub, épreuve par épreuve, sans
  regrouper deux états sous un même mot. Le Chat recopie cette sortie telle quelle dans son message à Jean-Luc.
② CONTEXTE D'APPEL — Par le Chat, chaque fois qu'il parle d'un passage :
  `python3 -B tests/outils/DIRE_L_ETAT_D_UN_PASSAGE.py <numéro du passage>` (outil gh authentifié, ou variable
  GH_TOKEN ; dépôt public jeanlucsilbertmds-cyber/cac40-cours-public par défaut, ou --depot=propriétaire/nom).
③ ENTRÉE — Le numéro du passage (argv) ; l'API GitHub actions/runs/<n> et actions/runs/<n>/jobs.
④ CONDITIONS D'ENTRÉE — gh installé et authentifié.
⑤ SORTIE — UNE valeur : le code (0 lu, 4 lecture impossible) ; et des lignes : l'heure de Paris de la lecture,
  l'état du passage entier traduit, puis une ligne par épreuve « <nom> : <état en français> », et un compte par état.
  [rend: 1]
⑥ TRAITEMENT — `lignes_d_un_passage` : lire le passage et ses épreuves ; traduire chaque couple (status, conclusion)
  par la table ETATS ; une ligne par épreuve, jamais une somme qui mêle deux états ; `main` imprime. La même fonction
  est APPELÉE par programmes/ADAPTATEUR_PILOTAGE_CAC40.py pour le MESSAGE D'AVANCEMENT (R-708, 19-12-2026).
⑦ UNITÉ — épreuves.
⑧ POURQUOI — Le 19-12-2026 à 14h25 et 14h28, le Chat a écrit « 3 épreuves en cours » alors que GitHub disait
  2 « in_progress » et 1 « pending » ; Jean-Luc, à 14h30 : « tu as encore dit n'importe quoi sans vérifier ce que
  tu me disais ». Consigne de Jean-Luc du 19-12-2026 à 12h45 : « tu ne dis ou ne fais plus rien sans verication
  totale en amont. » Ce qu'un programme peut faire, un programme le fait (R-754).
⑨ CE QUI CLOCHE — Le journal d'une épreuve en cours n'est pas publié par GitHub : l'avancement à l'intérieur d'une
  épreuve ne se lit pas. Un état absent de la table s'imprime tel quel, en anglais, avec « (état non traduit) ».
⑩ EFFET — Imprime.
⑪ TERMINAISON — Deux appels à gh, bornés à 60 s chacun.
"""
import json
import subprocess
import sys
from collections import Counter
from datetime import datetime
from zoneinfo import ZoneInfo

ETATS = {
    ("completed", "success"): "terminée, verte",
    ("completed", "failure"): "terminée, ROUGE",
    ("completed", "cancelled"): "annulée",
    ("completed", "skipped"): "sautée",
    ("in_progress", None): "en cours",
    ("queued", None): "en file",
    ("pending", None): "en attente (pas encore commencée)",
    ("waiting", None): "en attente d'une autorisation",
}


def lire(chemin):
    """① RÔLE — Lire une adresse de l'API par gh. ② CONTEXTE D'APPEL — main. ③ ENTRÉE — chemin d'API.
    ④ CONDITIONS D'ENTRÉE — gh authentifié. ⑤ SORTIE — UNE valeur : le JSON lu. [rend: 1] ⑥ TRAITEMENT — gh api.
    ⑦ UNITÉ — —. ⑧ POURQUOI — en-tête ⑧. ⑨ CE QUI CLOCHE — lève si gh échoue. ⑩ EFFET — —.
    ⑪ TERMINAISON — 60 s au plus. [sort: non]"""
    r = subprocess.run(["gh", "api", chemin], capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip()[:200])
    return json.loads(r.stdout)


def dire(etat, conclusion):
    """① RÔLE — Traduire un couple (status, conclusion). ② CONTEXTE D'APPEL — main. ③ ENTRÉE — deux textes.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le texte français. [rend: 1] ⑥ TRAITEMENT — table ETATS.
    ⑦ UNITÉ — —. ⑧ POURQUOI — en-tête ⑧. ⑨ CE QUI CLOCHE — état inconnu rendu tel quel, marqué. ⑩ EFFET — —.
    ⑪ TERMINAISON — immédiate. [sort: non]"""
    return ETATS.get((etat, conclusion), "%s/%s (état non traduit)" % (etat, conclusion))


def lignes_d_un_passage(depot, n, heure, lecteur=None):
    """① RÔLE — Rendre les lignes françaises de l'état d'un passage, épreuve par épreuve (LA seule écriture de ces
    lignes : `main` les imprime, ADAPTATEUR_PILOTAGE_CAC40.message_d_avancement les APPELLE — R-708).
    ② CONTEXTE D'APPEL — `main` ; programmes/ADAPTATEUR_PILOTAGE_CAC40.py (MESSAGE D'AVANCEMENT).
    ③ ENTRÉE — `depot` « propriétaire/nom » ; `n` numéro du passage (texte) ; `heure` texte de l'heure de Paris de la
    lecture ; `lecteur` : fonction chemin d'API → JSON (défaut `lire` ; les épreuves en donnent une factice).
    ④ CONDITIONS D'ENTRÉE — gh authentifié si `lecteur` est absent.
    ⑤ SORTIE — DEUX valeurs : le code (0 lu, 4 lecture impossible) et la liste des lignes. [rend: 2]
    ⑥ TRAITEMENT — Lire le passage et ses épreuves ; traduire chaque couple (status, conclusion) par `dire` ; une ligne
    par épreuve ; un compte par état, jamais une somme qui mêle deux états.
    ⑦ UNITÉ — épreuves. ⑧ POURQUOI — en-tête ⑧. ⑨ CE QUI CLOCHE — en-tête ⑨. ⑩ EFFET — lance gh (lecture).
    ⑪ TERMINAISON — deux lectures bornées à 60 s chacune. [sort: non]"""
    lecteur = lecteur or lire
    try:
        passage = lecteur("repos/%s/actions/runs/%s" % (depot, n))
        epreuves = lecteur("repos/%s/actions/runs/%s/jobs?per_page=100" % (depot, n))["jobs"]
    except Exception as e:  # lecture impossible : jamais un état inventé
        return 4, ["LECTURE IMPOSSIBLE à %s, passage %s : %s" % (heure, n, e)]
    etat_passage = dire(passage["status"], passage["conclusion"])
    if passage["status"] == "pending" and any(j["status"] == "in_progress" for j in epreuves):
        # GitHub met le passage entier « pending » dès qu'UNE épreuve attend, même si d'autres tournent (19-12-2026)
        etat_passage = "affiché « en attente » par GitHub parce qu'au moins une épreuve attend, d'autres sont en cours"
    lignes = ["Lu sur GitHub le %s (Paris), passage %s : %s" % (heure, n, etat_passage)]
    compte = Counter()
    for j in epreuves:
        texte = dire(j["status"], j["conclusion"])
        compte[texte] += 1
        lignes.append("- %s : %s" % (j["name"].replace("jouer ", ""), texte))
    lignes.append("Compte : " + " · ".join("%d %s" % (v, k) for k, v in sorted(compte.items())))
    return 0, lignes


def main(argv):
    """① RÔLE — en-tête ①. ② CONTEXTE D'APPEL — ligne de commande. ③ ENTRÉE — argv. ④ CONDITIONS D'ENTRÉE — en-tête ④.
    ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — `lignes_d_un_passage`, imprimées. ⑦ UNITÉ — épreuves.
    ⑧ POURQUOI — en-tête ⑧. ⑨ CE QUI CLOCHE — en-tête ⑨. ⑩ EFFET — imprime. ⑪ TERMINAISON — rend la main. [sort: non]"""
    depot = "jeanlucsilbertmds-cyber/cac40-cours-public"
    numeros = [a for a in argv if not a.startswith("--")]
    for a in argv:
        if a.startswith("--depot="):
            depot = a.split("=", 1)[1]
    if len(numeros) != 1 or not numeros[0].isdigit():
        print("ARRÊT — un seul numéro de passage attendu")
        return 2
    heure = datetime.now(ZoneInfo("Europe/Paris")).strftime("%d-%m-%Y %Hh%M")
    code, lignes = lignes_d_un_passage(depot, numeros[0], heure)
    print("\n".join(lignes))
    return code

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
