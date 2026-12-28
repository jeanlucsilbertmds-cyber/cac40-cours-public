#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DE L'EXAMEN FINAL — l'étape ⑤ « verdict » de la chaîne (A-1375). Jeu 10-12-2026 (Paris).
Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Une stratégie passe deux épreuves, toujours dans cet ordre, par un seul chemin (A-1375, décision de
Jean-Luc du Jeu 10-12-2026 à 13h01 : « 1 et explication partout ou necessaire en autoportant total », réponse « 1 » à
« Ajouter l'examen à la fin de l'entraînement (recommandé) : dès que la moulinette a fini, le juge est lancé
automatiquement, sur les mêmes cours. Toute stratégie suit ce chemin, toujours le même ») :
  · l'ENTRAÎNEMENT, la moulinette ⓪ à ④ (programmes/ENCHAINER_LA_MOULINETTE.py), sur les 70 % les plus anciens ;
  · l'EXAMEN FINAL, l'étape ⑤ « verdict », qui appelle la porte du juge R-505 (programmes/JUGER_UNE_FICHE.py,
    `juger_un_envoi`) sur les 30 % jamais vus — UNE fois (le regard unique, R-505 ③ : « ne regarder qu'une seule fois
    les années d'examen », Jean-Luc, 31-10-2026 à 19h46).
Cette épreuve vérifie, sur une chaîne FABRIQUÉE (journal et témoins écrits par `VERIFIER_LA_CHAINE.temoigner`, la
fonction même de l'enchaîneur ; cours de la chaîne fixés par `ENCHAINER_LA_MOULINETTE.ecrire_les_cours`) et un dépôt
jugé FABRIQUÉ (git, chaîne recopiée comme J1PREP la pose), que l'étape ⑤ :
  E1 ne se lance pas avant ④ : une version retenue sans témoin « 4-juger-… » → refus nommé, la porte n'est pas appelée ;
  E2 après ④, appelle la porte UNE fois, avec la marque (stratégie, essai), TOUTES les versions retenues dans l'ordre
     du tri, le cas « 2 » (versions de moulinette, R-505 cas 2), et la racine du dépôt jugé ; écrit « 5-verdict » ;
  E3 une relance après le verdict inscrit est REFUSÉE, nommée (« le regard unique est dépensé »), porte non appelée ;
  E4 un dépôt dont la chaîne n'est pas celle de l'entraînement (fichier des cours changé) → refus, porte non appelée ;
  E5 une porte qui refuse l'envoi AVANT tout regard → tentative close « sans regard », relance PERMISE (2e appel) ;
  E6 une porte qui tombe APRÈS le regard (note LIGNE_REGARD_DEPENSE) → « REGARD UNIQUE DÉPENSÉ SANS VERDICT » dit,
     tentative OUVERTE, relance REFUSÉE ;
  E7 HORS CHAÎNE, LA VRAIE PORTE REFUSE AVANT TOUT REGARD : `JUGER_UNE_FICHE._cours_de_la_porte` sur une fiche sans
     marque rend (None, REFUS_HORS_CHAINE) ; sur une fiche marquée dont la chaîne a fixé ses cours (les 20 ans, le
     défaut, A-1076), le chemin du témoin des 20 ans ;
  E8 un dépôt jugé qui n'est pas un dépôt git → refus, porte non appelée ;
  E10 une porte qui tombe AVANT tout préenregistrement (note NOTE_AUCUN_REGARD_INSCRIT) → tentative close « sans
     regard », relance permise (superviseur R-759 du 10-12-2026, point 2 (c)) ;
  E11 le trou d'A-1375 signalé : `VERIFIER_LA_CHAINE.chaines_sans_examen_final` (lu par le radar du soir, maillon
     « 10quinquies-Examen final » de programmes/audit_ecosysteme.py) liste une chaîne entraînée sans verdict ni regard
     d'envoi au registre des essais ; un regard d'envoi au nom de la stratégie l'efface (superviseur R-759, point 3) ;
  E9 le lanceur (programmes/LANCER_UNE_STRATEGIE.py, `juger_les_retenues`) après ④ : sans dépôt jugé, l'attente de
     l'examen final est DITE (état et écran) et la porte n'est pas appelée ; avec --depot, il enchaîne ⑤ une fois.
LA PORTE DU DÉPÔT JUGÉ EST UNE DOUBLURE (E1 à E6, E8) : un `juger_un_envoi` d'épreuve qui note chaque appel et répond
selon un mode écrit dans le dépôt (regard, refus, panne). Raison : on éprouve ici l'ÉTAPE (quand et combien de fois elle
appelle, avec quoi, ce qu'elle écrit), pas la porte, qui a ses propres épreuves (J, répétition générale, sans stop).
E7 éprouve la VRAIE porte de la copie.

① RÔLE — Éprouver l'étape ⑤ « verdict » et le refus hors chaîne de la porte, avec sabotages qui doivent mordre.
② CONTEXTE D'APPEL — À la main : `python3 -B tests/EPREUVES_DE_L_EXAMEN_FINAL_Jeu_10-12-2026.py <racine>` (Z0),
  `… <racine> --saboter` (Z0 puis chaque sabotage), `… <racine> --sabotage=<nom>`.
③ ENTRÉE — `<racine>` : un clone du dépôt (ses programmes/ sont copiés dans une copie jetable).
④ CONDITIONS D'ENTRÉE — git ; quelques Mo libres dans /tmp.
⑤ SORTIE — UNE valeur, le code : 0 tout vert (et, sous --saboter, chaque sabotage mord) · 1 sinon · 2 usage faux ou
  épreuve qui n'a pas pu tourner (R-734).
⑥ TRAITEMENT — pour Z0 et chaque sabotage : copie neuve des programmes, sabotage posé dans la copie (texte visé
  présent UNE fois, sinon code 2), fabrication, cas E1 à E8 dans l'ordre (l'enchaîneur lancé dans un processus à part,
  comme le lance le lanceur), effacement.
⑦ UNITÉ — des cas.
⑧ POURQUOI — R-731 (toute écriture de code passe des épreuves avec sabotages), R-734 ; A-1375.
⑨ CE QUI CLOCHE — ① La porte d'E1-E6 est une doublure : que la VRAIE porte juge bien un envoi est l'affaire de
  tests/EPREUVES_J_PORTE_D_ENTREE_Mer_11-11-2026.py et de la répétition générale. ② Le dépôt jugé n'a ni branche des
  regards ni J1PREP réel : seule la chaîne y est posée. ③ La chaîne fabriquée a des fichiers témoignés FACTICES (une
  ligne par version) : seuls leur présence et leur empreinte comptent pour la garde.
⑩ EFFET — Crée puis efface des dossiers /tmp/examen_final_* ; lance git et python.
⑪ TERMINAISON — Chaque lancement de l'enchaîneur est borné à 120 s. [sort: oui — code]
"""
import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.abspath(__file__)
SID, ESSAI = "EXAMEN-FACTICE", "E01"
RETENUES = ["EXAMEN-FACTICE-E01-0002", "EXAMEN-FACTICE-E01-0001"]   # ordre du tri, pas l'ordre alphabétique
TOUTES = ["EXAMEN-FACTICE-E01-0001", "EXAMEN-FACTICE-E01-0002", "EXAMEN-FACTICE-E01-0003"]
ENCH = "programmes/ENCHAINER_LA_MOULINETTE.py"
PORTE = "programmes/JUGER_UNE_FICHE.py"

# LA DOUBLURE DE LA PORTE, posée dans le dépôt jugé fabriqué (programmes/JUGER_UNE_FICHE.py de CE dépôt) : elle note
# chaque appel dans .appels.jsonl et répond selon .mode (« regard », « refus », « panne »).
DOUBLURE = r'''"""Doublure d'épreuve de la porte du juge (EPREUVES_DE_L_EXAMEN_FINAL) — DÉCIDÉ · épreuve. Simulation uniquement."""
import json
import os


def juger_un_envoi(racine, marque, versions, cas):
    """Note l'appel et rend selon le mode. ①-⑪ — doublure d'épreuve. [rend: 1] [sort: non]"""
    with open(os.path.join(racine, ".appels.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"racine": racine, "marque": list(marque), "versions": list(versions), "cas": cas}) + "\n")
    mode = open(os.path.join(racine, ".mode"), encoding="utf-8").read().strip()
    if mode in ("panne", "avant"):
        # les notes d'issue de la VRAIE porte (JUGER_UNE_FICHE.LIGNE_REGARD_DEPENSE, NOTE_AUCUN_REGARD_INSCRIT),
        # recopiées à la fabrication depuis la porte de la copie
        e = RuntimeError("panne de la doublure (%s)" % mode)
        e.add_note(NOTE_DEPENSE if mode == "panne" else NOTE_AUCUN)
        raise e
    regard = "REGARD-DOUBLURE" if mode == "regard" else None
    refus = "" if regard else "la version X est refusée avant le regard (doublure)"
    return {v: {"verdict": "NON TRANCHÉE" if regard else "NON JUGEABLE", "motif": "doublure",
                "premier_controle_bloquant": "", "lu": {"envoi": {"regard": regard, "refus": refus}, "raisons": {}}}
            for v in versions}
'''

# LES SABOTAGES : (fichier de la copie, texte visé, remplacement, cas qui DOIT rougir)
SABOTAGES = {
    "S1_verdict_avant_quatre": (ENCH, "    if sans_quatre:\n", "    if False:\n", "E1"),
    "S2_relance_apres_verdict": (ENCH, "    if TEMOIN_DU_VERDICT in t:\n", "    if False:\n", "E3"),
    "S3_tentative_non_ecrite": (ENCH, "    V.temoigner(ch, TEMOIN_D_UNE_TENTATIVE % n, rel_t)\n", "    pass\n", "E6"),
    "S4_chaine_du_depot_non_comparee": (ENCH, "    if ecarts:\n", "    if False:\n", "E4"),
    "S5_hors_chaine_choisit_le_maitre": (PORTE, "            return None, REFUS_HORS_CHAINE\n",
                                         "            return os.path.relpath(JS.fichiers_de_cours(racine)[0], racine), \"\"\n",
                                         "E7"),
    "S6_sans_regard_non_close": (ENCH, "        V.temoigner(ch, TEMOIN_SANS_REGARD % n, \"e5/sans_regard_%d.txt\" % n)\n",
                                 "        pass\n", "E5"),
    "S7_une_seule_version_envoyee": (ENCH, "    versions = versions_de_l_envoi(ch, t)\n",
                                     "    versions = versions_de_l_envoi(ch, t)[:1]\n", "E2"),
    "S8_cas_un": (ENCH, 'CAS_DE_LA_MOULINETTE = "2"\n', 'CAS_DE_LA_MOULINETTE = "1"\n', "E2"),
    "S9_depot_sans_git_accepte": (ENCH, '    if not os.path.isdir(os.path.join(depot, ".git")):\n', "    if False:\n",
                                  "E8"),
    # superviseur R-759 du 10-12-2026, point 2 : l'issue d'une exception mal lue (tout pris pour « aucun regard ») ;
    # une exception avant le regard laissée sans clôture
    "S11_toute_exception_sans_regard": (ENCH, '    issue = ("aucun regard" if PORTE.NOTE_AUCUN_REGARD_INSCRIT in notes else\n',
                                        '    issue = ("aucun regard" if True else\n', "E6"),
    "S12_exception_avant_regard_non_close": (ENCH, '    sys.exit(0 if issue == "aucun regard" else 3)\n',
                                             '    sys.exit(3)\n', "E10"),
    "S13_chaine_sans_examen_tue": ("programmes/VERIFIER_LA_CHAINE.py",
                                   "        if \"3-trier\" in t and E.TEMOIN_DU_VERDICT not in t:\n",
                                   "        if False:\n", "E11"),
    "S10_lanceur_n_enchaine_pas_cinq": ("programmes/LANCER_UNE_STRATEGIE.py",
                                        "    if E.TEMOIN_DU_VERDICT not in V.temoins(ch):\n", "    if False:\n", "E9"),
}


def ecrire_csv(chemin, champs, lignes):
    """Écrit un CSV. ①-⑪ — outil d'épreuve : `chemin`, `champs`, `lignes` → fichier écrit. [rend: rien] [sort: non]"""
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=champs, lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)


def fabriquer(source, travail, sabotage):
    """Fabrique la copie (programmes + chaîne ⓪-③) et le dépôt jugé ; rend (copie, depot).

    ① RÔLE — Poser une chaîne d'entraînement complète jusqu'à ③ et un dépôt jugé qui la porte.
    ② CONTEXTE D'APPEL — `jouer`, une fois par passage (Z0, chaque sabotage).
    ③ ENTRÉE — `source` : le clone ; `travail` : un dossier vide ; `sabotage` : None ou (fichier, visé, remplacement).
    ④ CONDITIONS D'ENTRÉE — le texte visé d'un sabotage présent UNE fois.
    ⑤ SORTIE — DEUX valeurs : la copie (sans .git), le dépôt jugé (git). [rend: 2]
    ⑥ TRAITEMENT — programmes copiés, sabotage posé ; témoins ⓪ (réglages validés « Jean-Luc le 10-12-2026 »,
      proposition, cours de la chaîne par `ecrire_les_cours`), ① combinatoire, ② assemblé, ③ tri (RETENUES) écrits par
      `VERIFIER_LA_CHAINE.temoigner` ; dépôt : git init, doublure de la porte, chaîne recopiée, mode « regard ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — la garde lit le journal et les empreintes ; une chaîne réelle de la moulinette prendrait des minutes.
    ⑨ CE QUI CLOCHE — voir ⑨ ③ de l'en-tête.
    ⑩ EFFET — écrit sous `travail` ; lance git.
    ⑪ TERMINAISON — rend la main ; lève LookupError (sabotage), CalledProcessError (git).
      [sort: non]
    """
    copie, depot = os.path.join(travail, "copie"), os.path.join(travail, "depot")
    shutil.copytree(os.path.join(source, "programmes"), os.path.join(copie, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    if sabotage is not None:
        f, avant, apres = sabotage
        p = os.path.join(copie, f)
        texte = open(p, encoding="utf-8").read()
        if texte.count(avant) != 1:
            raise LookupError("sabotage : texte visé présent %d fois dans %s" % (texte.count(avant), f))
        open(p, "w", encoding="utf-8").write(texte.replace(avant, apres))
    # un fichier maître d'UNE ligne : que S5 (hors chaîne → le maître) rende un CHEMIN, et non une panne de lecture
    os.makedirs(os.path.join(copie, "donnees"))
    open(os.path.join(copie, "donnees", "cours_maitre.csv"), "w", encoding="utf-8").write(
        "valeur,date,open,high,low,close,volume,source\nAIRBUS,2024-01-02,1,1,1,1,1,epreuve\n")
    sys.path.insert(0, os.path.join(copie, "programmes"))
    import VERIFIER_LA_CHAINE as V
    import ENCHAINER_LA_MOULINETTE as E
    ch = V.dossier(copie, SID, ESSAI)
    os.makedirs(ch)
    var = "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI)
    reglages = [{"parametre": p, "jouable": "OUI", "valeurs": "x", "prepare_le": "2026-12-10 12h00",
                 "valide_par": "Jean-Luc le 10-12-2026"} for p in ("tp", "sl", "horizon", "univers")]
    for rel in ("valide/" + var, "e0/" + var):
        ecrire_csv(os.path.join(ch, rel), list(reglages[0]), reglages)
    V.temoigner(ch, "0-variables-validees", "valide/" + var)
    V.temoigner(ch, "0-proposition", "e0/" + var)
    E.ecrire_les_cours(ch, False)      # le défaut de la chaîne : les 20 ans (A-1076)
    rel = "e1/COMBINATOIRE_%s_%s.csv" % (SID, ESSAI)
    ecrire_csv(os.path.join(ch, rel), ["id_version"], [{"id_version": v} for v in TOUTES])
    V.temoigner(ch, "1-decliner", rel)
    rel = "e2/RESULTATS_%s_%s.csv" % (SID, ESSAI)
    ecrire_csv(os.path.join(ch, rel), ["id_version"], [{"id_version": v} for v in TOUTES])
    V.temoigner(ch, "2-assembler", rel)
    rel = "e3/TRI_%s_%s.csv" % (SID, ESSAI)
    ecrire_csv(os.path.join(ch, rel), ["id_version"], [{"id_version": v} for v in RETENUES])
    V.temoigner(ch, "3-trier", rel)
    os.makedirs(os.path.join(depot, "programmes"))
    import JUGER_UNE_FICHE as JF       # les notes d'issue de la vraie porte, recopiées dans la doublure (R-708)
    open(os.path.join(depot, PORTE), "w", encoding="utf-8").write(
        DOUBLURE + "\nNOTE_DEPENSE = %r\nNOTE_AUCUN = %r\n" % (JF.LIGNE_REGARD_DEPENSE + " (doublure) — regard X",
                                                            JF.NOTE_AUCUN_REGARD_INSCRIT)
        # les trois constantes que l'étape ⑤ lit sur la porte du dépôt (PROGRAMME_DU_VERDICT)
        + "LIGNE_REGARD_DEPENSE = %r\nNOTE_REGARD_INCERTAIN = %r\nNOTE_AUCUN_REGARD_INSCRIT = %r\n" % (
            JF.LIGNE_REGARD_DEPENSE, JF.NOTE_REGARD_INCERTAIN, JF.NOTE_AUCUN_REGARD_INSCRIT))
    open(os.path.join(depot, ".mode"), "w", encoding="utf-8").write("regard\n")
    subprocess.run(["git", "init", "-q", depot], check=True, capture_output=True)
    return copie, depot


def poser_la_chaine_au_depot(copie, depot):
    """Recopie la chaîne de la copie dans le dépôt jugé, comme J1PREP la pose. ①-⑪ — outil d'épreuve : copie, dépôt
    → dossier de la chaîne remplacé sous le dépôt. [rend: rien] [sort: non]"""
    import VERIFIER_LA_CHAINE as V
    src, dst = V.dossier(copie, SID, ESSAI), V.dossier(depot, SID, ESSAI)
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(src, dst)


def juger_a_quatre(copie, versions):
    """Écrit le témoin ④ de chaque version (fichier e4 factice). ①-⑪ — outil d'épreuve : copie, versions → témoins
    « 4-juger-<v> » au journal. [rend: rien] [sort: non]"""
    import VERIFIER_LA_CHAINE as V
    ch = V.dossier(copie, SID, ESSAI)
    os.makedirs(os.path.join(ch, "e4"), exist_ok=True)
    for v in versions:
        open(os.path.join(ch, "e4", "juge_%s.txt" % v), "w", encoding="utf-8").write("juge factice %s\n" % v)
        V.temoigner(ch, "4-juger-%s" % v, "e4/juge_%s.txt" % v)


def verdict(copie, depot):
    """Lance l'étape ⑤ par l'enchaîneur de la copie ; rend (code, sortie). ①-⑪ — outil d'épreuve, borné à 120 s.
    [rend: 2] [sort: non]"""
    r = subprocess.run([sys.executable, "-B", os.path.join(copie, ENCH), copie, SID, ESSAI, "verdict", depot],
                       capture_output=True, text=True, timeout=120, cwd=copie)
    return r.returncode, r.stdout + r.stderr


def appels(depot):
    """Rend les appels notés par la doublure. ①-⑪ — outil d'épreuve. [rend: 1] [sort: non]"""
    p = os.path.join(depot, ".appels.jsonl")
    return [json.loads(l) for l in open(p, encoding="utf-8")] if os.path.exists(p) else []


def mode(depot, m):
    """Écrit le mode de la doublure. ①-⑪ — outil d'épreuve. [rend: rien] [sort: non]"""
    open(os.path.join(depot, ".mode"), "w", encoding="utf-8").write(m + "\n")


def cas(source, travail, sabotage):
    """Joue E1 à E8 ; rend [(nom, vert, détail)].

    ① RÔLE — Les cas de l'en-tête, dans l'ordre (chacun s'appuie sur l'état laissé par le précédent).
    ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — `source`, `travail`, `sabotage`. ④ CONDITIONS D'ENTRÉE — `travail` vide.
    ⑤ SORTIE — UNE valeur : la liste des cas. [rend: 1]
    ⑥ TRAITEMENT — fabriquer ; E1 (④ partiel) ; E2 (④ complet, mode regard) ; E3 (relance) ; E4, E5, E6, E8 sur des
      chaînes neuves (essais E02, E03, E04 : un dossier de chaîne par essai) ; E7 sur la vraie porte de la copie.
    ⑦ UNITÉ — —. ⑧ POURQUOI — voir l'en-tête. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous `travail`.
    ⑪ TERMINAISON — rend la main. [sort: non]
    """
    global ESSAI
    res = []
    copie, depot = fabriquer(source, travail, sabotage)
    import VERIFIER_LA_CHAINE as V
    import ENCHAINER_LA_MOULINETTE as E
    ch = V.dossier(copie, SID, ESSAI)
    # E1 — ④ fait pour UNE seule des deux retenues : refus, la porte n'est pas appelée
    juger_a_quatre(copie, RETENUES[:1])
    poser_la_chaine_au_depot(copie, depot)
    c, o = verdict(copie, depot)
    res.append(("E1 ④ inachevé (une retenue sur deux) : refus nommé, porte non appelée",
                c == 1 and "n'a pas examiné 1 version(s) retenue(s) — %s" % RETENUES[1] in o and not appels(depot),
                "code %d · appels %d · %s" % (c, len(appels(depot)), o.strip().splitlines()[-1][:200] if o.strip() else "")))
    # E2 — ④ complet : UN appel, toutes les retenues dans l'ordre du tri, cas 2, marque, racine du dépôt
    juger_a_quatre(copie, RETENUES[1:])
    poser_la_chaine_au_depot(copie, depot)
    c, o = verdict(copie, depot)
    a = appels(depot)
    t = V.temoins(ch)
    res.append(("E2 après ④ : la porte appelée UNE fois, toutes les retenues, cas 2, témoin 5-verdict",
                c == 0 and len(a) == 1 and a[0]["versions"] == RETENUES and a[0]["cas"] == "2"
                and a[0]["marque"] == [SID, ESSAI] and os.path.realpath(a[0]["racine"]) == os.path.realpath(depot)
                and E.TEMOIN_DU_VERDICT in t,
                "code %d · appels %s · témoin %s · %s" % (c, a, E.TEMOIN_DU_VERDICT in t, o.strip()[-200:])))
    # E3 — relance après le verdict inscrit : refus nommé, aucun nouvel appel
    c, o = verdict(copie, depot)
    res.append(("E3 relance après verdict : refus « regard unique dépensé », porte non rappelée",
                c == 1 and "le regard unique est dépensé" in o and len(appels(depot)) == 1,
                "code %d · appels %d · %s" % (c, len(appels(depot)), o.strip()[-200:])))

    def neuve(essai):
        """Une chaîne neuve sous l'essai `essai` : les témoins ⓪-③ et les cours de la chaîne E01, recopiés et
        re-témoignés, sans ④ ni ⑤. ①-⑪ — outil d'épreuve. [rend: 1] [sort: non]"""
        src, dst = V.dossier(copie, SID, "E01"), V.dossier(copie, SID, essai)
        os.makedirs(dst)
        for e_, (f_, _h) in sorted(V.temoins(src).items()):
            if e_[0] in "0123":
                os.makedirs(os.path.dirname(os.path.join(dst, f_)), exist_ok=True)
                shutil.copy(os.path.join(src, f_), os.path.join(dst, f_))
                V.temoigner(dst, e_, f_)
        return dst
    n_avant = len(appels(depot))
    # E4 — la chaîne du dépôt n'est pas celle de l'entraînement : son fichier des cours a changé (re-témoigné au dépôt)
    ESSAI = "E02"
    neuve("E02")
    juger_a_quatre(copie, RETENUES)
    poser_la_chaine_au_depot(copie, depot)
    chd = V.dossier(depot, SID, ESSAI)
    open(os.path.join(chd, E.FICHIER_DES_COURS), "w", encoding="utf-8").write(E.MOT_DU_MAITRE + "\n")
    V.temoigner(chd, E.TEMOIN_DES_COURS, E.FICHIER_DES_COURS)
    c, o = verdict(copie, depot)
    res.append(("E4 dépôt dont la chaîne n'est pas celle de l'entraînement (cours changés) : refus, porte non appelée",
                c == 1 and "ne porte pas la chaîne entraînée" in o and E.TEMOIN_DES_COURS in o
                and len(appels(depot)) == n_avant,
                "code %d · appels %d → %d · %s" % (c, n_avant, len(appels(depot)), o.strip()[-220:])))
    # E5 — la porte refuse AVANT tout regard : close « sans regard » ; la relance est permise et appelle de nouveau
    ESSAI = "E03"
    neuve("E03")
    juger_a_quatre(copie, RETENUES)
    poser_la_chaine_au_depot(copie, depot)
    mode(depot, "refus")
    n0 = len(appels(depot))
    c1, o1 = verdict(copie, depot)
    t = V.temoins(V.dossier(copie, SID, ESSAI))
    mode(depot, "regard")
    c2, o2 = verdict(copie, depot)
    res.append(("E5 porte qui refuse avant tout regard : tentative close « sans regard », relance permise",
                c1 == 1 and "REFUS ⑤ AVANT TOUT REGARD" in o1 and (E.TEMOIN_SANS_REGARD % 1) in t
                and c2 == 0 and len(appels(depot)) == n0 + 2,
                "1er code %d (%s) · 2e code %d (%s) · appels %d → %d" % (c1, o1.strip()[-120:], c2, o2.strip()[-160:], n0,
                                                                        len(appels(depot)))))
    # E6 — la porte TOMBE : tentative ouverte, relance refusée, aucun nouvel appel
    ESSAI = "E04"
    neuve("E04")
    juger_a_quatre(copie, RETENUES)
    poser_la_chaine_au_depot(copie, depot)
    mode(depot, "panne")
    n0 = len(appels(depot))
    c1, o1 = verdict(copie, depot)
    mode(depot, "regard")
    c2, o2 = verdict(copie, depot)
    res.append(("E6 porte tombée APRÈS le regard : « REGARD UNIQUE DÉPENSÉ SANS VERDICT » dit, tentative OUVERTE, "
                "relance refusée",
                c1 == 1 and "REGARD UNIQUE DÉPENSÉ SANS VERDICT" in o1 and "reste OUVERTE" in o1 and c2 == 1
                and "sans verdict ni clôture" in o2
                and len(appels(depot)) == n0 + 1,
                "1er code %d · 2e code %d (%s) · appels %d → %d" % (c1, c2, o2.strip()[-160:], n0, len(appels(depot)))))
    # E10 — la porte tombe AVANT tout préenregistrement (note NOTE_AUCUN_REGARD_INSCRIT) : la tentative se clôt
    # « sans regard » et la relance est PERMISE (superviseur R-759 du 10-12-2026, point 2 (c))
    ESSAI = "E07"
    neuve("E07")
    juger_a_quatre(copie, RETENUES)
    poser_la_chaine_au_depot(copie, depot)
    mode(depot, "avant")
    n0 = len(appels(depot))
    c1, o1 = verdict(copie, depot)
    t = V.temoins(V.dossier(copie, SID, ESSAI))
    mode(depot, "regard")
    c2, o2 = verdict(copie, depot)
    res.append(("E10 porte tombée AVANT tout regard : tentative close « sans regard », relance permise",
                c1 == 1 and "exception avant tout regard" in o1 and (E.TEMOIN_SANS_REGARD % 1) in t and c2 == 0
                and len(appels(depot)) == n0 + 2,
                "1er code %d (%s) · 2e code %d · appels %d → %d" % (c1, o1.strip()[-160:], c2, n0, len(appels(depot)))))
    # E8 — dépôt jugé qui n'est pas un dépôt git : refus, porte non appelée
    ESSAI = "E05"
    neuve("E05")
    juger_a_quatre(copie, RETENUES)
    sans_git = os.path.join(travail, "depot_sans_git")
    shutil.copytree(depot, sans_git, ignore=shutil.ignore_patterns(".git"))
    poser_la_chaine_au_depot(copie, sans_git)
    n0 = len(appels(sans_git))
    c, o = verdict(copie, sans_git)
    res.append(("E8 dépôt jugé sans .git : refus, porte non appelée",
                c == 1 and "n'est pas un dépôt git" in o and len(appels(sans_git)) == n0,
                "code %d · %s" % (c, o.strip()[-160:])))
    # E9 — LE LANCEUR (programmes/LANCER_UNE_STRATEGIE.py, `juger_les_retenues`) après ④ : sans dépôt, l'attente est
    # DITE et la porte n'est pas appelée ; avec le dépôt, il enchaîne ⑤ (un appel, témoin 5-verdict, état « RENDU »)
    ESSAI = "E06"
    neuve("E06")
    juger_a_quatre(copie, RETENUES)
    poser_la_chaine_au_depot(copie, depot)
    # LE REGISTRE DU DÉPÔT JUGÉ (24-12-2026, A-1647) : le lanceur y lit si la fiche mère ferme l'examen, avant J1PREP ; un
    # vrai dépôt le porte toujours, le dépôt factice ne l'avait pas. Un registre absent arrête le lanceur (R-734).
    import CONTRATS_DES_FICHIERS as C
    os.makedirs(os.path.join(depot, "donnees"), exist_ok=True)
    with open(os.path.join(depot, C.REGISTRE_DES_STRATEGIES), "w", encoding="utf-8") as h:
        h.write("id,bloque_par\n%s,\n" % SID)
    n0 = len(appels(depot))
    r = subprocess.run([sys.executable, "-B", "-c", r'''
import json, os, sys
sys.path.insert(0, os.path.join(sys.argv[1], "programmes"))
import LANCER_UNE_STRATEGIE as L, VERIFIER_LA_CHAINE as V
copie, sid, essai, depot = sys.argv[1:5]
ch = V.dossier(copie, sid, essai)
os.makedirs(os.path.join(ch, "lanceur"), exist_ok=True)     # comme `executer`, qui appelle `juger_les_retenues`
e1 = {"strategie": sid, "essai": essai, "etapes": []}
c1 = L.juger_les_retenues(copie, sid, essai, ch, e1, None)
a1 = len(open(os.path.join(depot, ".appels.jsonl")).readlines()) if os.path.exists(os.path.join(depot, ".appels.jsonl")) else 0
e2 = {"strategie": sid, "essai": essai, "etapes": []}
c2 = L.juger_les_retenues(copie, sid, essai, ch, e2, depot)
print(json.dumps({"c1": c1, "x1": e1.get("examen_final"), "a1": a1, "c2": c2, "x2": e2.get("examen_final"),
                  "attente": L.EN_ATTENTE_DE_L_EXAMEN}, ensure_ascii=False))
''', copie, SID, ESSAI, depot], capture_output=True, text=True, timeout=300, cwd=copie)
    try:
        d = json.loads(r.stdout.strip().splitlines()[-1])
        vert = (d["c1"] == 0 and d["x1"] == d["attente"] and d["a1"] == n0
                and d["c2"] == 0 and str(d["x2"]).startswith("RENDU : e5/verdict_1.json")
                and len(appels(depot)) == n0 + 1 and E.TEMOIN_DU_VERDICT in V.temoins(V.dossier(copie, SID, ESSAI)))
        detail = "sans dépôt → code %s, %r · avec dépôt → code %s, %r · appels %d → %d" % (
            d["c1"], str(d["x1"])[:60], d["c2"], d["x2"], n0, len(appels(depot)))
    except Exception as e:      # noqa: BLE001
        vert, detail = False, "%s: %s · %s" % (type(e).__name__, e, (r.stderr or r.stdout)[-400:])
    res.append(("E9 le lanceur après ④ : sans dépôt, attente DITE ; avec --depot, ⑤ enchaîné une fois", vert, detail))
    # E11 — LE TROU D'A-1375 NE REVIENT PAS EN SILENCE (superviseur R-759 du 10-12-2026, point 3) :
    # `VERIFIER_LA_CHAINE.chaines_sans_examen_final` sur la copie — E01 (verdict rendu) n'est pas listée ; E02 (refusée
    # en E4, aucun verdict) l'est ; un registre des essais qui porte un préenregistrement d'ENVOI au nom de la
    # stratégie l'efface (le dépôt jugé : le regard y est inscrit) ; un autre nom ne l'efface pas.
    l1, r1 = V.chaines_sans_examen_final(copie, ({}, C.FAMILLE_D_UN_ENVOI))
    pre = {"x": {"nature": "PREENREGISTREMENT", "famille": C.FAMILLE_D_UN_ENVOI, "fiche_id": SID}}
    autre = {"x": {"nature": "PREENREGISTREMENT", "famille": C.FAMILLE_D_UN_ENVOI, "fiche_id": "AUTRE"}}
    l2, _r2 = V.chaines_sans_examen_final(copie, (pre, C.FAMILLE_D_UN_ENVOI))
    l3, _r3 = V.chaines_sans_examen_final(copie, (autre, C.FAMILLE_D_UN_ENVOI))
    ch01, ch02 = "CHAINE_%s_E01" % SID, "CHAINE_%s_E02" % SID
    res.append(("E11 une chaîne entraînée sans examen final est SIGNALÉE (radar, A-1375) ; un regard d'envoi l'efface",
                ch02 in l1 and ch01 not in l1 and not r1 and l2 == [] and ch02 in l3,
                "sans registre %r · regard de l'envoi → %r · regard d'une autre → %r" % (l1, l2, l3)))
    ESSAI = "E01"
    # E7 — LA VRAIE PORTE DE LA COPIE : hors chaîne → refus nommé ; marquée avec ses cours → un chemin
    r = subprocess.run([sys.executable, "-B", "-c", r'''
import json, os, sys
sys.path.insert(0, os.path.join(sys.argv[1], "programmes"))
import JUGER_UNE_FICHE as J, CONTRATS_DES_FICHIERS as C
nue = {"id": "HORS-CHAINE", C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: ""}
marquee = {"id": sys.argv[3], C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: "%s %s %s" % (C.MARQUE_DE_MOULINETTE, sys.argv[2], "E01")}
import ENCHAINER_LA_MOULINETTE as E
print(json.dumps({"nue": list(J._cours_de_la_porte(sys.argv[1], nue)), "marquee": list(J._cours_de_la_porte(sys.argv[1], marquee)),
                  "refus": J.REFUS_HORS_CHAINE, "vingt": E.COURS_DES_VINGT_ANS}, ensure_ascii=False))
''', copie, SID, RETENUES[0]], capture_output=True, text=True, timeout=120, cwd=copie)
    try:
        d = json.loads(r.stdout.strip().splitlines()[-1])
        vert = (d["nue"] == [None, d["refus"]] and "A-1375" in d["refus"] and "aucun regard n'est inscrit" in d["refus"]
                and d["marquee"] == [d["vingt"], ""])
        detail = "hors chaîne → %r · marquée → %r" % (d["nue"][0] if d["nue"][0] else (d["nue"][1] or "")[:90],
                                                     d["marquee"])
    except Exception as e:      # noqa: BLE001 — un cas qui n'a pas pu tourner est rouge
        vert, detail = False, "%s: %s · %s" % (type(e).__name__, e, (r.stderr or r.stdout)[-300:])
    res.append(("E7 la vraie porte : hors chaîne REFUSÉE avant tout regard (A-1375), chaîne marquée → ses cours",
                vert, detail))
    return res


def jouer(source, sab):
    """Un passage (Z0 ou un sabotage) dans un processus neuf ; rend la liste des cas. ①-⑪ — outil d'épreuve : un
    dossier /tmp/examen_final_* créé puis effacé ; relance borné à 600 s. [rend: 1] [sort: non]"""
    d = tempfile.mkdtemp(prefix="examen_final_%s_" % sab)
    try:
        r = subprocess.run([sys.executable, "-B", ICI, "--cas", source, d, sab], capture_output=True, text=True,
                           timeout=600)
        try:
            return [tuple(x) for x in json.loads(r.stdout.strip().splitlines()[-1])]
        except (ValueError, IndexError):
            return [("passage", False, (r.stderr or r.stdout)[-800:])]
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main(argv):
    """Rend le code de sortie. ① RÔLE — chef d'orchestre. ② CONTEXTE D'APPEL — ligne de commande. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — « --cas » : jouer les cas
    d'un passage et écrire leur JSON ; sinon Z0, puis les sabotages ; un sabotage MORD si le cas qu'il vise rougit ET
    si Z0 était vert. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche.
    ⑪ TERMINAISON — rend la main. [sort: oui — code]"""
    if argv[:1] == ["--cas"]:
        source, travail, sab = argv[1], argv[2], argv[3]
        print(json.dumps(cas(source, travail, None if sab == "Z0" else SABOTAGES[sab][:3]), ensure_ascii=False))
        return 0
    args = [a for a in argv if not a.startswith("--")]
    choisis = [a.split("=", 1)[1] for a in argv if a.startswith("--sabotage=")]
    if len(args) != 1 or any(c not in SABOTAGES for c in choisis) or \
            any(a not in ("--saboter",) and not a.startswith("--sabotage=") for a in argv if a.startswith("--")):
        print(__doc__.split("① RÔLE")[0])
        return 2
    source = os.path.abspath(args[0])
    z0 = jouer(source, "Z0")
    for nom, vert, detail in z0:
        print("  %s  %s%s" % ("VERT " if vert else "ROUGE", nom, "" if vert else "\n         " + str(detail)[:900]))
    rouges = [c for c in z0 if not c[1]]
    print("== Z0 : %d cas, %d rouge(s)" % (len(z0), len(rouges)))
    code = 1 if rouges or len(z0) < 11 else 0
    if "--saboter" in argv or choisis:
        for sab in (choisis or SABOTAGES):
            vise = SABOTAGES[sab][3]
            r = jouer(source, sab)
            mord = any(n.startswith(vise + " ") and not v for n, v, _d in r)
            autres = [n.split(" ")[0] for n, v, _d in r if not v and not n.startswith(vise + " ")]
            print("  %s %s — vise %s%s" % ("MORD  " if mord else "SURVIT", sab, vise,
                                          (" (rougissent aussi : %s)" % ", ".join(autres)) if autres else ""))
            code = code or (0 if mord else 1)
    print("VERDICT : %s" % ("conforme" if code == 0 else "NON CONFORME"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
