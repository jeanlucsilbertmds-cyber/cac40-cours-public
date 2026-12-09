#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Épreuves de programmes/ADAPTATEUR_PILOTAGE_CIRCUIT_CAC40.py. Mer 09-12-2026 (Paris).
Simulation uniquement : aucun ordre réel, jamais.

① RÔLE — Prouver, sur un petit dépôt git fabriqué, que chaque préfixe de l'adaptateur (installee, relu, epreuves,
  backlog, contient) et la mesure de la ressource « installation » rendent le bon état ; puis que des copies abîmées
  exprès de l'adaptateur font rougir au moins une épreuve (--sabotages), chacune dans un dossier à part.
② CONTEXTE D'APPEL — À la main : python3 -I tests/EPREUVES_DE_L_ADAPTATEUR_DU_CIRCUIT_Mer_09-12-2026.py [--sabotages]
③ ENTRÉE — l'option --sabotages, facultative.
④ CONDITIONS D'ENTRÉE — git installé ; programmes/ du dépôt à côté de tests/.
⑤ SORTIE — une ligne par épreuve, et UNE valeur : code 0 si tout passe (et, avec --sabotages, si chaque sabotage
  fait rougir au moins une épreuve), 1 sinon, 2 si un sabotage ne trouve plus son texte (R-734).
⑥ TRAITEMENT — fabrique « amont » (dépôt nu) et un clone ; branches, RELU signés ou non, installation par fusion
  avec le message d'INSTALLER, résultats d'épreuves au format de ETAT_DES_TRAVAUX.resultats_github ; appelle les
  fonctions de l'adaptateur et un passage complet du cœur (gh=/bin/false : mesures impossibles voulues).
⑦ UNITÉ — —
⑧ POURQUOI — R-731 : épreuves à la main avec sabotages, une épreuve verte quand on retire ce qu'elle teste n'est
  qu'une décoration. Un cas au moins vient d'une VRAIE ligne (R-732) : le message d'installation est celui du commit
  088932382 de main (« Installation de travail-indice-gr-mensuel (pointe relue b8d7e0d647bd, DÉPLOYABLE par Cowork) »).
⑨ CE QUI CLOCHE — INSTALLER.passages_en_cours est remplacé par des faux (aucun appel à GitHub ici) ; le passage
  complet du cœur ne vérifie que l'intégration (préfixes déclarés, états observables), pas les mesures réelles.
⑩ EFFET — dossiers temporaires, effacés à la fin.
⑪ TERMINAISON — git local borné à 60 s par appel ; aucun appel réseau.
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import datetime
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
PROG = os.path.normpath(os.path.join(ICI, "..", "programmes"))
NOM = "ADAPTATEUR_PILOTAGE_CIRCUIT_CAC40.py"
ENV = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null", GIT_AUTHOR_NAME="e",
           GIT_AUTHOR_EMAIL="e@e", GIT_COMMITTER_NAME="e", GIT_COMMITTER_EMAIL="e@e")
JOBS_REELS_48402490807 = {"77": '{"jobs": [{"name": "jouer RG3", "status": "completed"}, {"name": "jouer Autre", "status": "queued"}]}',
                          "48402490807": '{"jobs": [{"completedAt": "2026-12-09T20:57:15Z", "conclusion": "success", '
                          '"databaseId": 148655718400, "name": "preparer", "startedAt": "2026-12-09T20:56:41Z", '
                          '"status": "completed"}, {"completedAt": "0001-01-01T00:00:00Z", "conclusion": "", '
                          '"databaseId": 148659461062, "name": "jouer RepetitionGenerale", '
                          '"startedAt": "2026-12-09T20:57:18Z", "status": "in_progress"}]}'}
# (texte de l'adaptateur, texte abîmé) : chaque sabotage doit faire rougir au moins une épreuve
SABOTAGES = [
    ("if not ancetre(depot, relue, \"origin/main\"):", "if False:"),
    ("if not E.meme_code(depot, relue, pointe):", "if False:"),
    ("if not (m and m.group(1) == branche):", "if not m:"),
    ("if sig and ancetre(depot, sig, \"origin/main\"):", "if False:"),
    ("    if installee:\n        return {\"etat\": \"fait\"", "    if False:\n        return {\"etat\": \"fait\""),
    ("if pourquoi:\n        return {\"etat\": \"a_faire\"", "if False:\n        return {\"etat\": \"a_faire\""),
    ("if q:\n        return {\"etat\": \"a_verifier\"", "if False:\n        return {\"etat\": \"a_verifier\""),
    ("if v and (E.est_deployable(v) or", "if v and (True or"),
    ("if rouges:\n        return {\"etat\": \"a_verifier\", \"detail\": f\"{branche} {f[", "if False:\n        return {\"etat\": \"a_verifier\", \"detail\": f\"{branche} {f["),
    ("if not manque:\n        return {\"etat\": \"fait\", \"detail\": f\"{branche}", "if len(manque) < 2:\n        return {\"etat\": \"fait\", \"detail\": f\"{branche}"),
    ("if relue:\n        return {\"etat\": \"fait\", \"detail\": f\"{branche} installée", "if False:\n        return {\"etat\": \"fait\", \"detail\": f\"{branche} installée"),
    ("if vivants and f[\"passages_vivants\"]:", "if False:"),
    ("\"depuis\": depart_reel(vivants, branche, [res[c][\"passage\"] for c in codes if c in res],", "\"depuis\": None and (0,"),
    ("depart_reel(vivants, branche, [res[c][\"passage\"] for c in codes if c in res],", "depart_reel(vivants, branche, [],"),
    ("finies = [h for h in lire([(creations or {}).get(str(n)) for n in finis]) if h.astimezone(PARIS).date() in jours]",
     "finies = []"),
    ("if h.astimezone(PARIS).date() in jours]", "]"),
    ("obs[e] = observer_epreuves(depot, arg, resultats, vivants, creations)", "obs[e] = observer_epreuves(depot, arg, resultats, vivants)"),
    ("return min(heures).isoformat() if heures else None", "return max(heures).isoformat() if heures else None"),
    ("vivantes = lire([v.get(\"cree\") for v in vivants or [] if v.get(\"branche\") == branche])", "vivantes = lire([v.get(\"cree\") for v in vivants or []])"),
    ("ok = re.search(rf\"(?m)^\\|\\s*{re.escape(motif)}\\s*\\|\", texte_du_backlog) is not None",
     "ok = motif in texte_du_backlog"),
    ("ok = ancetre(depot, relue, f\"origin/{cible}\")", "ok = True"),
    ("and ancetre(depot, pointe, \"origin/main\")", ""),
    ("return all(ancetre(depot, x, pointe) for x in installations)", "return True or all(ancetre(depot, x, pointe) for x in installations)"),
    ("and compte(f\"origin/{v['branche']}\")]", "]"),
    ("if rouges:\n        return {\"etat\": \"a_verifier\", \"detail\": f\"après", "if False:\n        return {\"etat\": \"a_verifier\", \"detail\": f\"après"),
    ("if not manque:\n        return {\"etat\": \"fait\", \"detail\": f\"après", "if True:\n        return {\"etat\": \"fait\", \"detail\": f\"après"),
    ("    if manquent:\n        return {\"etat\": \"a_faire\"", "    if False:\n        return {\"etat\": \"a_faire\""),
    ("bloquants = r[0] if isinstance(r, tuple) else r", "bloquants = r"),
    ("if bloquants:\n        return {\"occupees\": 0, \"capacite\": 0", "if False:\n        return {\"occupees\": 0, \"capacite\": 0"),
    ("return {\"occupees\": None, \"detail\": f\"INSTALLER.passages_en_cours illisible", "return {\"occupees\": 0, \"detail\": f\"INSTALLER.passages_en_cours illisible"),
    # Tour 4 : la mesure en jobs
    ("en_cours = sum(j[\"en_cours\"] for j in jobs.values())", "en_cours = sum(v.get(\"places\") or 0 for v in vivants or [])"),
    ("if set(manque) & jeu(v).get(\"codes_en_jeu\", set())),", "if True),"),
    ("    if attente:\n        return {\"etat\": \"a_verifier\"", "    if False:\n        return {\"etat\": \"a_verifier\""),
    ("\"codes_en_jeu\": {j[\"name\"][len(\"jouer \"):] for j in vivants if", "\"codes_en_jeu\": {j[\"name\"][len(\"jouer \"):] for j in js if"),
]


def charger(chemin, nom):
    """① RÔLE — Charger un module par son chemin. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — chemin, nom.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le module. ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — —
    ⑧ POURQUOI — charger une copie abîmée sans toucher au dépôt. ⑨ CE QUI CLOCHE — — ⑩ EFFET — exécute le module.
    ⑪ TERMINAISON — revient.
    """
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def g(*a, cwd=None, auteur=None):
    """① RÔLE — Lancer git. ② CONTEXTE D'APPEL — fabrique du dépôt. ③ ENTRÉE — arguments, dossier, auteur.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la sortie. ⑥ TRAITEMENT — subprocess. ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — un RELU de Cowork se reconnaît à son auteur git « cowork ». ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — écrit dans le dépôt fabriqué. ⑪ TERMINAISON — borné à 60 s.
    """
    env = dict(ENV, GIT_AUTHOR_NAME=auteur) if auteur else ENV
    return subprocess.run(["git", *a], cwd=cwd, env=env, capture_output=True, text=True, check=True, timeout=60).stdout


def ecrire(racine, chemin, texte):
    """① RÔLE — Écrire un fichier. ② CONTEXTE D'APPEL — fabrique. ③ ENTRÉE — racine, chemin, texte.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — ⑥ TRAITEMENT — crée les dossiers. ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — écrit. ⑪ TERMINAISON — revient.
    """
    c = os.path.join(racine, chemin)
    os.makedirs(os.path.dirname(c), exist_ok=True)
    with open(c, "w", encoding="utf-8") as f:
        f.write(texte)


def fabriquer(t):
    """① RÔLE — Fabriquer le dépôt de l'épreuve et rendre son clone et les pointes utiles.
    ② CONTEXTE D'APPEL — `epreuves`, une fois par suite.
    ③ ENTRÉE — `t` : dossier temporaire.
    ④ CONDITIONS D'ENTRÉE — git installé.
    ⑤ SORTIE — DEUX valeurs : le clone ; {nom: commit}.
    ⑥ TRAITEMENT — voir les commentaires.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — un cas par propriété de l'adaptateur, plus un cas de chaque bord.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — écrit dans `t`.
    ⑪ TERMINAISON — bornée par git.
    """
    amont, w = os.path.join(t, "amont.git"), os.path.join(t, "w")
    g("init", "-q", "--bare", "-b", "main", amont)
    g("clone", "-q", amont, w)
    ecrire(w, "programmes/a.py", "x = 1\n")
    ecrire(w, "echanges/.garde", "")
    ecrire(w, "BACKLOG_DECISIONS.md", "| N | quoi |\n|---|---|\n| A-70 | soixante-dix |\n"
           "| A-9 | voir A-8 en passant |\nSÉVÉRITÉ DU JUGE (DSR) TRANCHÉE le 10-12\n")
    g("add", "-A", cwd=w); g("commit", "-qm", "base", cwd=w); g("push", "-q", "origin", "main", cwd=w)
    p = {}

    def branche(nom, code, relu=None, auteur="cowork", depuis="main"):
        """① RÔLE — Une branche avec du code et, si demandé, un RELU sur ce code. ② CONTEXTE D'APPEL — `fabriquer`.
        ③ ENTRÉE — nom, texte du code, verdict du RELU (None : pas de RELU), auteur du RELU, base.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la pointe du code. ⑥ TRAITEMENT — commits et poussée.
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — git. ⑪ TERMINAISON — bornée.
        """
        g("checkout", "-q", depuis, cwd=w); g("checkout", "-qb", nom, cwd=w)
        ecrire(w, f"programmes/{nom}.py", code)
        g("add", "-A", cwd=w); g("commit", "-qm", f"code {nom}", cwd=w)
        sha = g("rev-parse", "HEAD", cwd=w).strip()
        if relu is not None:
            ecrire(w, "echanges/RELU.md", f"RELU PAR : Cowork\npointe relue {sha[:12]}\n\nVERDICT : {relu}\n")
            g("add", "-A", cwd=w); g("commit", "-qm", f"RELU {nom}", cwd=w, auteur=auteur)
        g("push", "-q", "origin", nom, cwd=w)
        g("checkout", "-q", "main", cwd=w)
        return sha

    def resultat(passage, code, pointe, sortie):
        """① RÔLE — Une branche de résultat au format lu par ETAT_DES_TRAVAUX.resultats_github.
        ② CONTEXTE D'APPEL — `fabriquer`. ③ ENTRÉE — passage, code, pointe jouée, code de sortie.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — ⑥ TRAITEMENT — branche orpheline, RESULTAT.json, poussée.
        ⑦ UNITÉ — — ⑧ POURQUOI — même format que les vraies (origin/epreuves-longues/<passage>/<CODE>).
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — git. ⑪ TERMINAISON — bornée.
        """
        g("checkout", "-q", "--orphan", f"r{passage}{code}", cwd=w)
        g("rm", "-rq", "--cached", ".", cwd=w)
        ecrire(w, f"rapports/epreuves_longues/{passage}/{code}/RESULTAT.json",
               json.dumps({"pointe_jouee": pointe, "code_de_sortie": sortie}))
        g("add", f"rapports/epreuves_longues/{passage}/{code}/RESULTAT.json", cwd=w)
        g("commit", "-qm", "resultat", cwd=w)
        g("push", "-q", "origin", f"HEAD:refs/heads/epreuves-longues/{passage}/{code}", cwd=w)
        g("checkout", "-qf", "main", cwd=w)
        g("clean", "-qfd", cwd=w)

    # installée par fusion, avec le message réel d'INSTALLER (R-732 : commit 088932382)
    p["ok"] = branche("travail-ok", "ok = 1\n", "DÉPLOYABLE")
    g("merge", "-q", "--no-ff", "origin/travail-ok", "-m",
      f"Installation de travail-ok (pointe relue {p['ok'][:12]}, DÉPLOYABLE par Cowork)", cwd=w)
    # installée puis SUPPRIMÉE : seul le message de main la dit installée
    p["sup"] = branche("travail-sup", "sup = 1\n", "DÉPLOYABLE")
    g("merge", "-q", "--no-ff", "origin/travail-sup", "-m",
      f"Installation de travail-sup (pointe relue {p['sup'][:12]}, DÉPLOYABLE par Cowork)", cwd=w)
    g("push", "-q", "origin", "main", cwd=w)
    g("push", "-q", "origin", "--delete", "travail-sup", cwd=w)
    # une branche dont le NOM prolonge celui d'une installée (travail-ok-2) : pas installée
    p["ok2"] = branche("travail-ok-2", "ok2 = 1\n", None)
    # message d'installation qui nomme travail-faux, jamais installée (pointe hors de main)
    p["faux"] = branche("travail-faux", "faux = 1\n", "DÉPLOYABLE")
    g("commit", "-q", "--allow-empty", "-m", f"Installation de travail-faux (pointe relue {p['faux'][:12]}, DÉPLOYABLE par Cowork)", cwd=w)
    g("push", "-q", "origin", "main", cwd=w)
    g("push", "-q", "origin", "--delete", "travail-faux", cwd=w)
    p["dep"] = branche("travail-dep", "dep = 1\n", "DÉPLOYABLE")                  # relu fait, pas installée
    p["non"] = branche("travail-non", "non = 1\n", "NON DÉPLOYABLE — à reprendre")  # relu à vérifier
    p["sign"] = branche("travail-sign", "sign = 1\n", "DÉPLOYABLE", auteur="Claude")  # non signé Cowork
    p["per"] = branche("travail-per", "per = 1\n", "DÉPLOYABLE")                  # code changé après le RELU
    g("checkout", "-q", "travail-per", cwd=w); ecrire(w, "programmes/travail-per.py", "per = 2\n")
    g("add", "-A", cwd=w); g("commit", "-qm", "code après le RELU", cwd=w); g("push", "-q", "origin", "travail-per", cwd=w)
    g("checkout", "-q", "main", cwd=w)
    # installée puis reprise : du code non installé après la pointe relue
    p["rep"] = branche("travail-rep", "rep = 1\n", "DÉPLOYABLE")
    g("merge", "-q", "--no-ff", "origin/travail-rep", "-m", f"Installation de travail-rep (pointe relue {p['rep'][:12]})", cwd=w)
    g("push", "-q", "origin", "main", cwd=w)
    g("checkout", "-q", "travail-rep", cwd=w); g("merge", "-q", "origin/travail-rep", cwd=w)
    ecrire(w, "programmes/travail-rep.py", "rep = 2\n"); g("add", "-A", cwd=w); g("commit", "-qm", "reprise", cwd=w)
    g("push", "-q", "origin", "travail-rep", cwd=w); g("checkout", "-q", "main", cwd=w)
    # question pour Jean-Luc
    g("checkout", "-q", "travail-dep", cwd=w); g("checkout", "-qb", "travail-q", cwd=w)
    ecrire(w, "echanges/RELU.md", f"RELU PAR : Cowork\npointe relue {p['dep'][:12]}\nQUESTION POUR JEAN-LUC : oui ?\nVERDICT : DÉPLOYABLE\n")
    g("add", "-A", cwd=w); g("commit", "-qm", "RELU q", cwd=w, auteur="cowork"); g("push", "-q", "origin", "travail-q", cwd=w)
    g("checkout", "-q", "main", cwd=w)
    # épreuves : travail-ep (A=0, B absent), puis une note seule après (même code), travail-rouge (A=1)
    p["ep"] = branche("travail-ep", "ep = 1\n", None)
    g("checkout", "-q", "travail-ep", cwd=w); ecrire(w, "echanges/A_RELIRE.md", "note\n")
    g("add", "-A", cwd=w); g("commit", "-qm", "note", cwd=w); g("push", "-q", "origin", "travail-ep", cwd=w)
    g("checkout", "-q", "main", cwd=w)
    p["rouge"] = branche("travail-rouge", "rouge = 1\n", None)
    p["vide"] = branche("travail-vide", "", None)
    g("checkout", "-q", "travail-vide", cwd=w); g("rm", "-q", "programmes/travail-vide.py", cwd=w)
    g("commit", "-qm", "plus de code", cwd=w); g("push", "-q", "origin", "travail-vide", cwd=w); g("checkout", "-q", "main", cwd=w)
    resultat("101", "CodeA", p["ep"], 0)
    resultat("102", "CodeA", p["rouge"], 1)
    resultat("103", "CodeA", p["ok"], 0)
    # après installation : RG verte sur le commit qui a installé travail-ok, rouge sur celui de travail-sup ; un
    # résultat sur la pointe de travail-dep (jamais installée) ne compte pour personne
    p["inst_ok"] = g("log", "origin/main", "--format=%H", "--grep", "Installation de travail-ok (", cwd=w).split()[0]
    p["inst_sup"] = g("log", "origin/main", "--format=%H", "--grep", "Installation de travail-sup (", cwd=w).split()[0]
    resultat("104", "RG", p["inst_ok"], 0)
    resultat("105", "RG", p["inst_sup"], 1)
    resultat("106", "RG", p["dep"], 0)
    # Tour 3 (filiation) : RG2 verte sur la tête de main (descend de travail-ok ET de travail-sup), RG2 rouge sur la
    # pointe de travail-dep (hors de main : ne compte pour personne) ; travail-rg-main pointe sur la tête de main
    p["tete_main"] = g("rev-parse", "origin/main", cwd=w).strip()
    resultat("107", "RG2", p["tete_main"], 0)
    resultat("108", "RG2", p["dep"], 1)
    g("push", "-q", "origin", f"{p['tete_main']}:refs/heads/travail-rg-main", cwd=w)
    # contient : travail-cible fusionne main (qui contient travail-ok installée) ; travail-cible2 part d'avant
    racine_main = g("rev-list", "--max-parents=0", "origin/main", cwd=w).strip()
    g("checkout", "-q", "-b", "travail-cible2", racine_main, cwd=w); g("push", "-q", "origin", "travail-cible2", cwd=w)
    g("checkout", "-q", "-b", "travail-cible", p["dep"], cwd=w); g("merge", "-q", "origin/main", "-m", "fusion de main", cwd=w)
    g("push", "-q", "origin", "travail-cible", cwd=w); g("checkout", "-q", "main", cwd=w)
    g("fetch", "-q", "origin", "--prune", cwd=w)
    return w, p


def epreuves(chemin_adaptateur, parler=True):
    """① RÔLE — Toutes les épreuves de l'adaptateur, sur un dépôt fabriqué.
    ② CONTEXTE D'APPEL — `main` (original) et `sabotages` (copies abîmées).
    ③ ENTRÉE — `chemin_adaptateur` : le fichier à éprouver, posé à côté des programmes qu'il charge ; `parler`.
    ④ CONDITIONS D'ENTRÉE — git.
    ⑤ SORTIE — UNE valeur : le nombre d'échecs.
    ⑥ TRAITEMENT — fabriquer, appeler chaque observation, comparer ; puis un passage complet du cœur.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731.
    ⑨ CE QUI CLOCHE — voir ⑨ du module.
    ⑩ EFFET — dossier temporaire effacé.
    ⑪ TERMINAISON — bornée par git.
    """
    echecs = 0

    def voir(nom, ok, detail=""):
        """① RÔLE — Compter et afficher. ② à ⑪ — — (fonction de comptage locale)."""
        nonlocal echecs
        echecs += not ok
        if parler:
            print(f"{'OK   ' if ok else 'ÉCHEC'} {nom}{'' if ok else ' — ' + str(detail)}")

    t = tempfile.mkdtemp(prefix="adaptateur_circuit_")
    try:
        A = charger(chemin_adaptateur, "adaptateur_circuit_eprouve")
        E = A.E
        w, p = fabriquer(t)
        X = A._charger("ADAPTATEUR_EXECUTION_CAC40.py", "x_epreuve")
        I = X._installer()
        etat = lambda o: o["etat"]
        for b, attendu in (("travail-ok", "fait"), ("travail-sup", "fait"), ("travail-ok-2", "a_faire"),
                           ("travail-faux", "a_faire"), ("travail-dep", "a_faire"), ("travail-rep", "a_faire"), ("travail-vide", "a_faire"),
                           ("travail.ok", "a_faire"), ("travail-absente", "a_faire")):
            o = A.observer_installee(w, b)
            voir(f"installee:{b} → {attendu}", etat(o) == attendu, o)
        for b, attendu in (("travail-dep", "fait"), ("travail-non", "a_verifier"), ("travail-sign", "a_faire"),
                           ("travail-per", "a_faire"), ("travail-q", "a_verifier"), ("travail-ok", "fait"), ("travail-vide", "a_faire"),
                           ("travail-absente", "a_faire")):
            o = A.observer_relu(w, b, X, I)
            voir(f"relu:{b} → {attendu}", etat(o) == attendu, o)
        res, _ = E.resultats_github(w)
        for arg, viv, attendu in (("travail-ep|CodeA", [], "fait"),
                                  ("travail-ep|CodeA,CodeB", [], "a_faire"),
                                  ("travail-ep|CodeA,CodeB", [{"branche": "travail-ep", "passage": "9"}], "en_cours"),
                                  ("travail-ep|CodeA,CodeB", None, "a_faire"),
                                  ("travail-rouge|CodeA", [], "a_verifier"),
                                  ("travail-ok|CodeZ", [], "fait"),
                                  ("travail-vide|CodeA", [], "a_faire"),
                                  ("travail-absente|CodeA", [], "a_faire")):
            o = A.observer_epreuves(w, arg, res, viv)
            voir(f"epreuves:{arg} vivants={viv!r:.20} → {attendu}", etat(o) == attendu, o)
        # Départ réel (constat du 09-12-2026 à 20h30) : la création du plus ancien passage vivant de la branche
        viv = [{"branche": "travail-ep", "passage": "9", "cree": "2026-12-09T17:32:00Z"},
               {"branche": "travail-ep", "passage": "8", "cree": "2026-12-09T17:40:00Z"},
               {"branche": "autre", "passage": "7", "cree": "2026-12-09T16:00:00Z"},
               {"branche": "travail-ep", "passage": "6", "cree": "illisible"}]
        o = A.observer_epreuves(w, "travail-ep|CodeA,CodeB", res, viv)
        voir("epreuves: en cours → depuis = création du plus ancien passage vivant DE LA BRANCHE (17h32 UTC = 18h32 Paris)",
             etat(o) == "en_cours" and o.get("depuis") == "2026-12-09T17:32:00+00:00", o)
        voir("depart_reel : aucune heure lisible → None", A.depart_reel([{"branche": "b", "cree": None}], "b") is None)
        # Tour 2 du relecteur neuf : étape à passages SUCCESSIFS — CodeA fini (passage 101, sur la pointe de travail-ep)
        # puis CodeB vivant : le départ est la création du passage FINI de la pointe (16h50 UTC), pas du vivant (17h32) ;
        # le passage 102 (CodeA sur une AUTRE branche, 15h00) et 103 (autre pointe, 14h00) ne comptent pas.
        crea = {"101": "2026-12-09T16:50:00Z", "102": "2026-12-09T15:00:00Z", "103": "2026-12-09T14:00:00Z",
                "9": "2026-12-09T17:32:00Z"}
        o = A.observer_epreuves(w, "travail-ep|CodeA,CodeB", res, viv, crea)
        voir("epreuves: passages successifs → depuis = création du plus ancien passage DE LA POINTE, fini compris "
             "(101 à 16h50 UTC), ni 102 ni 103",
             etat(o) == "en_cours" and o.get("depuis") == "2026-12-09T16:50:00+00:00", o)
        crea_hier = dict(crea, **{"101": "2026-12-08T16:50:00Z"})
        o = A.observer_epreuves(w, "travail-ep|CodeA,CodeB", res, viv, crea_hier)
        voir("epreuves: le passage fini 101 créé la VEILLE (08-12) est écarté → depuis = vivant le plus ancien (17h32 UTC)",
             etat(o) == "en_cours" and o.get("depuis") == "2026-12-09T17:32:00+00:00", o)
        try:
            A.observer_epreuves(w, "travail-ep|", res, [])
            voir("epreuves: sans codes → ValueError", False, "aucune erreur")
        except ValueError:
            voir("epreuves: sans codes → ValueError", True)
        for arg, attendu in (("travail-sup|RG", "a_verifier"), ("travail-ok+travail-sup|RG2", "fait"),
                             ("travail-sup|RG2", "fait"), ("travail-ok+travail-dep|RG2", "a_faire"),
                             ("travail-ok|RG2,CodeB", "a_faire"), ("travail-dep|RG", "a_faire"), ("travail-ok-2|RG", "a_faire")):
            o = A.observer_apres_installation(w, arg, res)
            voir(f"apres_installation:{arg} → {attendu}", etat(o) == attendu, o)
        o = A.observer_apres_installation(w, "travail-ok+travail-dep|RG2", res)
        voir("apres_installation : une branche du lot pas installée (travail-dep) → à faire, et le détail la nomme",
             etat(o) == "a_faire" and "travail-dep pas encore installée" in o.get("detail", ""), o)
        # Tour 3 : la RG du commit de travail-sup est ROUGE (105) — elle descend aussi de travail-ok, donc compte pour
        # travail-ok (filiation) ; seule la RG du commit EXACT de travail-ok (104, verte) comptait au tour 2
        o = A.observer_apres_installation(w, "travail-ok|RG", {k: v for k, v in res.items() if k != p["inst_ok"]})
        voir("apres_installation par FILIATION : la RG rouge d'un commit de main qui descend de travail-ok compte → à vérifier",
             etat(o) == "a_verifier", o)
        viv = [{"branche": "travail-rg-main", "passage": 48402490807, "cree": "2026-12-09T21:30:00Z", "places": 1},
               {"branche": "travail-dep", "passage": 9, "cree": "2026-12-09T20:00:00Z", "places": 1}]
        # Tour 4 : la VRAIE réponse « gh run view 48402490807 --json jobs » du 09-12-2026 (R-732 ; « steps » retirés)
        ghd = tempfile.mkdtemp(prefix="faux_gh_jobs_")
        faux = os.path.join(ghd, "gh")
        ecrire(ghd, "gh", "#!/usr/bin/env python3\nimport sys\nR = " + repr(JOBS_REELS_48402490807) + "\n"
               "print(R.get(sys.argv[3], '{\"jobs\": []}'))\n")
        os.chmod(faux, 0o755)
        J = A.jobs_des_passages(faux, "x/y", viv)
        voir("jobs_des_passages sur la vraie réponse de 48402490807 : 1 en cours, 0 en file, codes en jeu "
             "{RepetitionGenerale} (« preparer » exclu) ; le passage 9 sans job → sans_job",
             J["48402490807"] == {"en_cours": 1, "en_file": 0, "codes_en_jeu": {"RepetitionGenerale"}, "sans_job": False}
             and J["9"]["sans_job"], J)
        J77 = A.jobs_des_passages(faux, "x/y", [{"passage": 77, "places": 2}])
        voir("jobs_des_passages : un job « jouer RG3 » FINI n'est plus en jeu ; « jouer Autre » en file l'est",
             J77["77"] == {"en_cours": 0, "en_file": 1, "codes_en_jeu": {"Autre"}, "sans_job": False}, J77)
        o = A.observer_apres_installation(w, "travail-ok+travail-sup|RepetitionGenerale", res, viv, J)
        voir("apres_installation : RepetitionGenerale sans résultat, joué par 48402490807 sur travail-rg-main (tête de "
             "main) → en cours, depuis 21h30 UTC, passage_du_depart 48402490807 ; travail-dep (hors de main) ignorée",
             etat(o) == "en_cours" and o.get("depuis") == "2026-12-09T21:30:00+00:00"
             and o.get("passage_du_depart") == "48402490807" and "travail-dep" not in o["detail"], o)
        o = A.observer_apres_installation(w, "travail-ok+travail-sup|RG3", res, viv, J)
        voir("apres_installation : la branche à la pointe de main joue un AUTRE code (RepetitionGenerale, pas RG3) → "
             "elle ne compte pas : à faire", etat(o) == "a_faire", o)
        Jp = {"48402490807": {"en_cours": 0, "en_file": 0, "codes_en_jeu": set(), "sans_job": True}}
        o = A.observer_apres_installation(w, "travail-ok+travail-sup|RG3", res, viv, Jp)
        voir("apres_installation : passage PENDING sans job sur une pointe qui compte → à vérifier, « passage en "
             "attente, codes illisibles avant démarrage »",
             etat(o) == "a_verifier" and "passage en attente, codes illisibles avant démarrage" in o["detail"], o)
        m = A.mesurer_le_reservoir([{"passage": 1, "places": 40}, {"passage": 2, "places": 30}, {"passage": 3, "places": 5}],
                                   {"1": {"en_cours": 9, "en_file": 6, "codes_en_jeu": set(), "sans_job": False},
                                    "2": {"en_cours": 4, "en_file": 4, "codes_en_jeu": set(), "sans_job": False},
                                    "3": {"en_cours": 0, "en_file": 0, "codes_en_jeu": set(), "sans_job": True}})
        voir("mesurer_le_reservoir : titres 70 + 5 annoncés, jobs in_progress 13 → occupées 13 (jamais la somme des "
             "titres), détail « en cours 13 · en file 10 + passages en attente 1 (5 annoncés) »",
             m == {"occupees": 13, "detail": "en cours 13 · en file 10 + passages en attente 1 (5 annoncés)"}, m)
        texte = E.git(w, "show", "origin/main:BACKLOG_DECISIONS.md")
        for motif, attendu in (("A-70", "fait"), ("A-7", "a_faire"), ("A-8", "a_faire"), ("A-9", "fait"),
                               ("SÉVÉRITÉ DU JUGE (DSR) TRANCHÉE", "fait"), ("AUTRE TEXTE", "a_faire")):
            o = A.observer_backlog(texte, motif)
            voir(f"backlog:{motif} → {attendu}", etat(o) == attendu, o)
        for arg, attendu in (("travail-cible|travail-ok", "fait"), ("travail-cible2|travail-ok", "a_faire"),
                             ("travail-cible|travail-dep", "a_faire"), ("travail-absente|travail-ok", "a_faire")):
            o = A.observer_contient(w, arg)
            voir(f"contient:{arg} → {attendu}", etat(o) == attendu, o)

        class Faux:
            """① RÔLE — Faux INSTALLER (aucun appel à GitHub). ② à ⑪ — —"""
            def __init__(self, rendu):
                self.rendu = rendu

            def passages_en_cours(self, racine):
                """① RÔLE — Rendre la valeur prévue, ou lever. ② à ⑪ — —"""
                if isinstance(self.rendu, Exception):
                    raise self.rendu
                return self.rendu
        m = A.mesurer_l_installation(Faux(["public « Epreuves » 1 in_progress"]), w)
        voir("installation : liste non vide (main) → capacité 0", m.get("capacite") == 0 and m["occupees"] == 0, m)
        m = A.mesurer_l_installation(Faux(([], ["toléré"])), w)
        voir("installation : couple sans bloquant (A-818 assouplie) → libre", "capacite" not in m and m["occupees"] == 0, m)
        m = A.mesurer_l_installation(Faux((["bloquant"], [])), w)
        voir("installation : couple avec bloquant → capacité 0", m.get("capacite") == 0, m)
        m = A.mesurer_l_installation(Faux(RuntimeError("gh")), w)
        voir("installation : INSTALLER illisible → mesure impossible (None)", m["occupees"] is None, m)
        # passage complet du cœur : préfixes déclarés, états observables, ressource installation mesurée
        C = charger(os.path.join(PROG, "PILOTER_UN_PLANNING.py"), "coeur_epreuve")
        pl = os.path.join(t, "planning")
        ecrire(pl, "planning.csv", f"cle;valeur\nnom;épreuve\ndelai_de_confirmation_min;20\nadaptateur;{chemin_adaptateur}\n"
               f"racine;{w}\ngh;/bin/false\n")
        ecrire(pl, "ressources.csv", "ressource;capacite;palier_initial;pas;source;mesure\nagents;2;2;1;épreuve;\n"
               "installation;1;1;1;épreuve;installation\n")
        ecrire(pl, "etapes.csv", "etape;libelle;depend_de;executant;ressource;duree_h;preuve;etat\n"
               "INS;i;;x;installation;1;installee:travail-ok;\nREL;r;;x;agents;1;relu:travail-dep;\n"
               "EP;e;;x;agents;1;epreuves:travail-rouge|CodeA;\nBL;b;;x;agents;1;backlog:A-70;\n"
               "CO;c;;x;agents;1;contient:travail-cible|travail-ok;\nSUITE;s;INS|REL|BL|CO;x;agents;1;installee:travail-dep;\n")
        r = C.passage(pl, datetime.datetime(2026, 12, 9, 19, 45, tzinfo=ZoneInfo("Europe/Paris")),
                      dossier_etat=os.path.join(t, "etat"), ecrire=False, controles=False)
        e = {k: v["etat"] for k, v in r["etats"].items()}
        voir("cœur : INS, REL, BL, CO faits ; EP à vérifier ; SUITE lancée",
             e == {"INS": "fait", "REL": "fait", "EP": "a_verifier", "BL": "fait", "CO": "fait", "SUITE": "a_faire"}
             and r["lancer"] == ["SUITE"], (e, r["lancer"]))
        voir("cœur : installation mesurée par INSTALLER (gh absent → mesure impossible, code 4)",
             r["ressources"]["installation"]["mesure_impossible"] and r["code"] == 4, (r["ressources"]["installation"], r["code"]))
        # Tour 2 : le câblage observer → passages_github(tous=…) → depart_reel, par un passage complet du cœur.
        # gh est remplacé dans le module ETAT_DES_TRAVAUX déjà chargé (celui qu'importe l'adaptateur) : CodeA fini au
        # passage 101 (créé 16h50 UTC), CodeB vivant au passage 9 (créé 17h32 UTC) → départ réel 16h50 UTC.
        ED = sys.modules["ETAT_DES_TRAVAUX"]
        vrais = (ED.passages_github, ED.largeur_publiee)

        def faux_passages(gh, public, fiches, par_fiche=False, tous=None):
            """① RÔLE — Faux gh. ② à ⑪ — rend un passage vivant de travail-ep ; remplit `tous` (fini 101 compris)."""
            if tous is not None:
                tous.update({"101": "2026-12-09T16:50:00Z", "9": "2026-12-09T17:32:00Z"})
            return [{"passage": 9, "circuit": "x", "branche": "travail-ep", "statut": "in_progress", "places": 0,
                     "cree": "2026-12-09T17:32:00Z"}], 1
        try:
            ED.passages_github, ED.largeur_publiee = faux_passages, (lambda depot: {"fiches_longues": []})
            ecrire(pl, "etapes.csv", "etape;libelle;depend_de;executant;ressource;duree_h;preuve;etat\n"
                   "EP2;e;;x;agents;1;epreuves:travail-ep|CodeA,CodeB;\n")
            r = C.passage(pl, datetime.datetime(2026, 12, 9, 19, 45, tzinfo=ZoneInfo("Europe/Paris")),
                          dossier_etat=os.path.join(t, "etat"), ecrire=False, controles=False)
        finally:
            ED.passages_github, ED.largeur_publiee = vrais
        d2 = r["etats"]["EP2"].get("depuis")
        voir("cœur + adaptateur : EP2 en cours, départ réel = passage FINI de la pointe (101, 16h50 UTC = 17h50 Paris)",
             r["etats"]["EP2"]["etat"] == "en_cours" and d2 is not None
             and d2.astimezone(ZoneInfo("Europe/Paris")).strftime("%H:%M") == "17:50", (r["etats"]["EP2"], d2))
    finally:
        shutil.rmtree(t, ignore_errors=True)
    return echecs


def sabotages():
    """① RÔLE — Pour chaque sabotage, une copie abîmée de l'adaptateur, posée dans une copie de programmes/ ; la suite
      doit rougir.
    ② CONTEXTE D'APPEL — `main --sabotages`.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — chaque texte de SABOTAGES existe UNE fois dans l'adaptateur.
    ⑤ SORTIE — UNE valeur : 0 tous tués · 1 un survivant · 2 un texte introuvable (R-734).
    ⑥ TRAITEMENT — copie de programmes/, remplacement, `epreuves` en silence.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — un jeu d'épreuves se sabote contre sa propre correction (R-731).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — dossiers temporaires.
    ⑪ TERMINAISON — bornée par git.
    """
    src = open(os.path.join(PROG, NOM), encoding="utf-8").read()
    code = 0
    for k, (avant, apres) in enumerate(SABOTAGES, 1):
        if src.count(avant) != 1:
            print(f"SABOTAGE {k} : texte trouvé {src.count(avant)} fois — l'épreuve ne peut pas tourner")
            return 2
        d = tempfile.mkdtemp(prefix="sabotage_")
        try:
            shutil.copytree(PROG, os.path.join(d, "programmes"))
            c = os.path.join(d, "programmes", NOM)
            open(c, "w", encoding="utf-8").write(src.replace(avant, apres))
            try:
                n = epreuves(c, parler=False)
            except Exception as x:  # une copie abîmée qui LÈVE a fait tomber la suite : tuée, et le dire
                # (sabotage 18 du 09-12-2026 20h31 : « if not sha » retiré → E.meme_code(…, "") lève Impossible,
                # et la boucle s'arrêtait là, sabotages 19 à 21 jamais joués)
                print(f"         sabotage {k} : la suite a levé {type(x).__name__} : {str(x)[:120]}")
                n = 1
        finally:
            shutil.rmtree(d, ignore_errors=True)
        print(f"{'TUÉ    ' if n else 'SURVIT '} sabotage {k} : {avant.splitlines()[0][:70]} ({n} échec(s))")
        code = code or (0 if n else 1)
    return code


def main(argv):
    """① RÔLE — Lancer les épreuves, et les sabotages sur demande. ② CONTEXTE D'APPEL — ligne de commande.
    ③ ENTRÉE — argv. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code de sortie (voir ⑤ du module).
    ⑥ TRAITEMENT — `epreuves` puis `sabotages`. ⑦ UNITÉ — — ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — affiche. ⑪ TERMINAISON — revient.
    """
    n = epreuves(os.path.join(PROG, NOM))
    print(f"BILAN : {n} échec(s)")
    code = 1 if n else 0
    if "--sabotages" in argv:
        s = sabotages()
        print(f"SABOTAGES : {'tous tués' if s == 0 else 'SURVIVANT(S)' if s == 1 else 'IMPOSSIBLE'}")
        code = code or s
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
