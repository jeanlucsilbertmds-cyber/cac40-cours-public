#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DE J1PREP AUTOMATIQUE — programmes/POSER_J1PREP_SUR_MAIN.py et son enchaînement par le lanceur (A-1377 ③).
Jeu 10-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Décision de Jean-Luc du Jeu 10-12-2026 à 17h33 (BACKLOG A-1377 ③, réponse « 1 » à « je suis mes
recommandations 1 à 3 ? ») : « la préparation de l'examen (J1PREP) devient AUTOMATIQUE : un programme la fait sur
GitHub avec ses propres contrôles, Cowork relit ce programme UNE fois et non chaque préparation ». J1PREP pose sur la
branche principale du dépôt jugé ce que la porte du juge lira (la chaîne de la moulinette, les fiches marquées, les
relevés des séries, les déclarations des versions ; A-1200). Le poseur le fait, le CONTRÔLE, le commite et le pousse ;
le lanceur (programmes/LANCER_UNE_STRATEGIE.py) l'enchaîne entre ④ et ⑤. Cette épreuve vérifie que chaque contrôle
qui remplace la relecture humaine REFUSE ce qu'il doit refuser, en le nommant, sans rien laisser dans le dépôt, et
que le chemin normal pose, pousse et enchaîne l'examen final :
  J1 chemin normal : code 0, « POSÉ ET POUSSÉ », un commit marqué sur la branche principale DISTANTE (un dépôt nu
     jetable joue le rôle de GitHub), dépôt propre et à la pointe distante ;
  J2 relance après J1 : code 0, « DÉJÀ POSÉ », aucun nouveau commit ;
  J3 une écriture hors de J1PREP (un programme ajouté) : refus « écriture hors de J1PREP », dépôt revenu au départ,
     rien poussé ;
  J4 une ligne existante du registre changée : refus « retirée ou changée » ;
  J5 une fiche ajoutée pour une version hors de l'envoi : refus « n'est pas une version de l'envoi » ;
  J6 les cours de la chaîne posée changés (et re-témoignés) : refus qui nomme le témoin des cours ;
  J7 le relevé des séries d'une version absent : refus « relevé des séries absent » ;
  J8 ④ inachevé dans la copie : refus « n'a pas examiné », J1PREP jamais appelé ;
  J9 dépôt en avance sur la branche principale (commit local non poussé) : refus « pas la branche principale » ;
  J10 envoi déjà posé une fois puis chaîne retirée de la branche principale : refus « DÉJÀ été posé une fois » ;
  J11 la branche principale distante bouge pendant J1PREP : poussée refusée, refus « git push refusé », dépôt revenu ;
  J12 le lanceur (`juger_les_retenues`, --depot) après ④ : J1PREP automatique PUIS ⑤ — commit marqué poussé, porte
     appelée une fois, état « RENDU », étape « j1prep » de code 0 ;
  J13 (24-12-2026, A-1647) le même lanceur, la fiche mère du dépôt jugé portant « EXAMEN FERMÉ » : ni J1PREP ni la porte ne
     sont appelés, rien n'est poussé, état TERMINÉ, code 0, et `examen_final` porte la raison du verrou ;
  J14 (24-12-2026, réserve R1) le même, le VRAI fichier du registre portant deux lignes de la fiche, l'ancienne marquée, la
     dernière sans marque : arrêt pareil, « MARQUE PERDUE ».
DOUBLURES. ① `PREPARER_J1PREP.py` de la COPIE est remplacé par une doublure qui écrit ce que J1PREP écrit (chaîne
recopiée, une fiche et une déclaration par version, un relevé par version) et, selon le mode écrit dans la copie
(.mode_j1prep), une faute. Raison : on éprouve ici les CONTRÔLES du poseur et l'enchaînement ; le vrai `preparer`
(morceaux de séries, empreintes, déclarations) a ses épreuves (répétition générale, lot M). ② La porte du juge du
dépôt est la doublure de tests/EPREUVES_DE_L_EXAMEN_FINAL_Jeu_10-12-2026.py, dont la fabrication est reprise telle
quelle (R-708 : `fabriquer`, `juger_a_quatre`). La VRAIE condition « branche principale » (`JUGER_UNE_FICHE.
_head_est_la_branche`, fetch compris) est celle que le poseur appelle, contre un dépôt nu local.

① RÔLE — Éprouver le poseur et son enchaînement, avec des sabotages qui doivent mordre.
② CONTEXTE D'APPEL — `python3 -B tests/EPREUVES_DE_J1PREP_AUTOMATIQUE_Jeu_10-12-2026.py <racine>` (Z0),
  `… <racine> --saboter`, `… <racine> --sabotage=<nom>` ; sur GitHub, code J1prepAuto de
  tests/LANCEMENT_DES_EPREUVES.json.
③ ENTRÉE — `<racine>` : un clone du dépôt (ses programmes/ sont copiés dans une copie jetable).
④ CONDITIONS D'ENTRÉE — git ; quelques dizaines de Mo libres dans /tmp.
⑤ SORTIE — UNE valeur, le code : 0 tout vert (et, sous --saboter, chaque sabotage mord) · 1 sinon · 2 usage faux ou
  épreuve qui n'a pas pu tourner (R-734).
⑥ TRAITEMENT — pour Z0 et chaque sabotage, dans un processus neuf : pour chaque cas, une copie et un dépôt neufs
  (fabrication de l'épreuve de l'examen final, puis dépôt nu « origin », registre et déclarations commités), la faute
  du cas, le poseur lancé par sa ligne de commande (ou le lanceur, J12), les constats.
⑦ UNITÉ — des cas.
⑧ POURQUOI — R-731 (tout code passe des épreuves avec sabotages), R-734 ; A-1377 ③.
⑨ CE QUI CLOCHE — ① `preparer` est une doublure (voir plus haut) : le vrai `preparer` enchaîné par le poseur n'est
  éprouvé que par la signature (le même appel que la répétition générale) — à rejouer en vrai par la répétition
  générale le jour où son étape E4 passera par le poseur (au BACKLOG). ② Le dépôt « distant » est un dépôt nu local :
  le droit de pousser sur le vrai dépôt privé depuis GitHub n'est pas éprouvé.
⑩ EFFET — Crée puis efface des dossiers /tmp/j1prep_auto_* ; lance git et python.
⑪ TERMINAISON — Chaque lancement est borné (poseur 300 s, lanceur 300 s, passage 900 s). [sort: oui — code]
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.abspath(__file__)
POSEUR = "programmes/POSER_J1PREP_SUR_MAIN.py"
LANCEUR = "programmes/LANCER_UNE_STRATEGIE.py"
EXAMEN = os.path.join(os.path.dirname(ICI), "EPREUVES_DE_L_EXAMEN_FINAL_Jeu_10-12-2026.py")

# LA DOUBLURE DE PREPARER_J1PREP, posée dans la copie à la place du vrai : elle note son appel (.appel_j1prep dans la
# copie) et écrit ce que J1PREP écrit, puis la faute du mode (.mode_j1prep de la copie).
DOUBLURE_J1PREP = r'''"""Doublure d'épreuve de PREPARER_J1PREP (EPREUVES_DE_J1PREP_AUTOMATIQUE) — DÉCIDÉ · épreuve. Simulation uniquement."""
import os
import shutil
import subprocess
import CONTRATS_DES_FICHIERS as C
import ENCHAINER_LA_MOULINETTE as EN
import VERIFIER_LA_CHAINE as V


def preparer(copie, depot, sid, essai, ids=None):
    """Pose comme J1PREP, puis la faute du mode. ①-⑪ — doublure d'épreuve. [rend: 1] [sort: non]"""
    open(os.path.join(copie, ".appel_j1prep"), "a").write("appel\n")
    mode = open(os.path.join(copie, ".mode_j1prep")).read().strip()
    ch_c, ch_d = V.dossier(copie, sid, essai), V.dossier(depot, sid, essai)
    versions = EN.versions_de_l_envoi(ch_c, V.temoins(ch_c))
    shutil.copytree(ch_c, ch_d)
    with open(os.path.join(depot, C.REGISTRE_DES_STRATEGIES), "a") as f:
        for v in versions:
            f.write("%s,1\n" % v)
    with open(os.path.join(depot, C.DECLARATIONS_DATEES), "a") as f:
        for v in versions:
            f.write("%s,declaree\n" % v)
    series = []
    for v in versions:
        p = C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=v)
        os.makedirs(os.path.dirname(os.path.join(depot, p)), exist_ok=True)
        if not (mode == "sans_releve" and v == versions[-1]):
            open(os.path.join(depot, p), "w").write("releve\n")
        series.append(p)
    if mode == "hors":
        open(os.path.join(depot, "programmes", "AJOUT_HORS_J1PREP.py"), "w").write("x = 1\n")
    if mode == "change":
        reg = os.path.join(depot, C.REGISTRE_DES_STRATEGIES)
        t = open(reg).read().replace("%s,1\n" % sid, "%s,9\n" % sid, 1)
        open(reg, "w").write(t)
    if mode == "etrangere":
        open(os.path.join(depot, C.REGISTRE_DES_STRATEGIES), "a").write("AUTRE-STRATEGIE-0001,1\n")
    if mode == "cours":
        open(os.path.join(ch_d, EN.FICHIER_DES_COURS), "w").write(EN.MOT_DU_MAITRE + "\n")
        V.temoigner(ch_d, EN.TEMOIN_DES_COURS, EN.FICHIER_DES_COURS)
    if mode == "course":    # un autre poste pousse sur la branche principale pendant J1PREP
        autre = os.path.join(os.path.dirname(depot), "autre_poste")
        for a in (["clone", "-q", os.path.join(os.path.dirname(depot), "origin.git"), autre],
                  ["-C", autre, "commit", "-q", "--allow-empty", "-m", "autre poste"],
                  ["-C", autre, "push", "-q", "origin", "HEAD:refs/heads/main"]):
            subprocess.run(["git"] + a, check=True, capture_output=True)
    return {"chaine": os.path.relpath(ch_d, depot), "versions": versions, "series": series, "declarations": []}
'''

# LES SABOTAGES : (fichier de la copie, texte visé, remplacement, cas qui DOIT rougir)
SABOTAGES = {
    "S1_ecriture_hors_non_vue": (POSEUR, "    return [x for x in ecrits if x not in permis and not x.startswith(prefixe)]\n",
                                 "    return []\n", "J3"),
    "S2_ligne_changee_non_vue": (POSEUR, '            if retrait != "0":\n', "            if False:\n", "J4"),
    "S3_fiche_etrangere_non_vue": (POSEUR, "        if V.norme(ident) not in voulues:\n", "        if False:\n", "J5"),
    "S4_chaine_posee_non_comparee": (POSEUR, "        e += EN.ecarts_de_la_chaine_du_depot(ch, depot, sid, essai)\n",
                                     "        e += []\n", "J6"),
    "S5_releve_non_verifie": (POSEUR, "              if not os.path.isfile(os.path.join(depot, C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=v)))]\n",
                              "              if False]\n", "J7"),
    "S6_copie_non_gardee": (POSEUR, "    if m:\n        raise Refus(\"la chaîne de la copie",
                            "    if False:\n        raise Refus(\"la chaîne de la copie", "J8"),
    "S7_branche_non_verifiee": (POSEUR, "    if not ok:\n        raise Refus(\"le dépôt jugé n'est pas la branche principale",
                                "    if False:\n        raise Refus(\"le dépôt jugé n'est pas la branche principale", "J9"),
    "S8_une_fois_non_gardee": (POSEUR, "    if deja.strip():\n", "    if False:\n", "J10"),
    "S9_refus_qui_laisse": (POSEUR, "        revenir(depot, depart)\n        if isinstance(x, Refus):\n",
                            "        pass\n        if isinstance(x, Refus):\n", "J3"),
    "S10_poussee_refusee_ignoree": (POSEUR, "        if code != 0:\n            revenir(depot, depart)\n            raise Refus(\"git %s refusé",
                                    "        if False:\n            revenir(depot, depart)\n            raise Refus(\"git %s refusé", "J11"),
    "S11_deja_pose_refait": (POSEUR, "    if not EN.ecarts_de_la_chaine_du_depot(ch, depot, sid, essai):\n        return (",
                             "    if False:\n        return (", "J2"),
    "S12_lanceur_sans_j1prep": (LANCEUR, '        code = E.lancer(racine, ch, "lanceur/j1prep", POSEUR, racine, depot, sid, essai, delai=DELAI_DE_J1PREP)\n',
                                "        code = 0\n", "J12"),
    "S13_lanceur_sans_verrou": (LANCEUR, "        attente = P._examen_ferme(depot, fiches, fiches.get(sid) or {})\n",
                                "        attente = \"\"\n", "J13"),
    "S14_histoire_ignoree": (os.path.join("programmes", "CONTRATS_DES_FICHIERS.py"),
                             "            if cle_d_identite(l.get(\"id\")) == cle_d_identite(identifiant)]\n",
                             "            if cle_d_identite(l.get(\"id\")) == cle_d_identite(identifiant)][-1:]\n", "J14"),
}


def examen():
    """Charge l'épreuve de l'examen final (sa fabrication, reprise telle quelle, R-708). ①-⑪ — outil d'épreuve.
    [rend: 1] [sort: non]"""
    spec = importlib.util.spec_from_file_location("epreuves_examen_final_pour_j1prep", EXAMEN)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def git(d, *a):
    """git dans `d` ; rend (code, sortie). ①-⑪ — outil d'épreuve. [rend: 2] [sort: non]"""
    r = subprocess.run(["git", "-C", d] + list(a), capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def monter(EX, source, travail, sabotage, mode, quatre="toutes"):
    """Fabrique une copie, un dépôt jugé et son « distant » ; rend (copie, depot, origine).

    ① RÔLE — L'état de départ d'un cas.
    ② CONTEXTE D'APPEL — `cas`, une fois par cas.
    ③ ENTRÉE — `EX` : l'épreuve de l'examen final chargée ; `source` ; `travail` : dossier vide ; `sabotage` : None ou
      (fichier, visé, remplacement) ; `mode` : la faute de la doublure ; `quatre` : « toutes » ou « une » (④ partiel).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : copie, dépôt, dépôt nu. [rend: 3]
    ⑥ TRAITEMENT — `EX.fabriquer` (copie ⓪-③, dépôt avec la doublure de la porte) · doublure de PREPARER_J1PREP dans la
      copie, mode écrit · ④ par `EX.juger_a_quatre` · dépôt : branche main, registre et déclarations, .gitignore des
      appels de la porte, premier commit · dépôt nu « origin.git » cloné du dépôt, branché comme distant.
    ⑦ UNITÉ — —. ⑧ POURQUOI — chaque cas part d'un état neuf. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — écrit sous `travail` ; lance git. ⑪ TERMINAISON — rend la main ; lève CalledProcessError, LookupError.
    [sort: non]
    """
    copie, depot = EX.fabriquer(source, travail, sabotage)
    open(os.path.join(copie, "programmes", "PREPARER_J1PREP.py"), "w", encoding="utf-8").write(DOUBLURE_J1PREP)
    open(os.path.join(copie, ".mode_j1prep"), "w", encoding="utf-8").write(mode + "\n")
    EX.juger_a_quatre(copie, EX.RETENUES if quatre == "toutes" else EX.RETENUES[:1])
    sys.path.insert(0, os.path.join(copie, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    for rel, texte in ((C.REGISTRE_DES_STRATEGIES, "id,tp\n%s,1\n" % EX.SID),
                       (C.DECLARATIONS_DATEES, "fiche_id,etat\n%s,declaree\n" % EX.SID),
                       (".gitignore", ".appels.jsonl\n")):
        os.makedirs(os.path.dirname(os.path.join(depot, rel)) or depot, exist_ok=True)
        open(os.path.join(depot, rel), "w", encoding="utf-8").write(texte)
    origine = os.path.join(travail, "origin.git")
    for a in (("symbolic-ref", "HEAD", "refs/heads/main"), ("add", "-A"),
              ("-c", "user.name=epreuve", "-c", "user.email=e@invalid", "commit", "-q", "-m", "départ")):
        c, o = git(depot, *a)
        if c:
            raise RuntimeError("git %s : %s" % (a, o))
    subprocess.run(["git", "clone", "-q", "--bare", depot, origine], check=True, capture_output=True)
    for a in (("remote", "add", "origin", origine), ("fetch", "-q", "origin"), ("branch", "-q", "-u", "origin/main")):
        c, o = git(depot, *a)
        if c:
            raise RuntimeError("git %s : %s" % (a, o))
    return copie, depot, origine


def poser(EX, copie, depot):
    """Lance le poseur de la copie par sa ligne de commande ; rend (code, sortie). ①-⑪ — outil d'épreuve, borné à
    300 s, identité git d'épreuve donnée par l'environnement. [rend: 2] [sort: non]"""
    env = dict(os.environ, GIT_AUTHOR_NAME="e", GIT_AUTHOR_EMAIL="e@invalid", GIT_COMMITTER_NAME="e",
               GIT_COMMITTER_EMAIL="e@invalid")
    r = subprocess.run([sys.executable, "-B", os.path.join(copie, POSEUR), copie, depot, EX.SID, EX.ESSAI],
                       capture_output=True, text=True, timeout=300, cwd=copie, env=env)
    return r.returncode, (r.stdout + r.stderr).strip()


def etat_du_distant(origine):
    """Rend (nombre de commits de main, messages) du dépôt nu. ①-⑪ — outil d'épreuve. [rend: 2] [sort: non]"""
    _c, o = git(origine, "log", "--format=%s", "main")
    return len(o.splitlines()), o


def propre_au_depart(depot, origine):
    """Dit si le dépôt est propre et au commit de la pointe distante. ①-⑪ — outil d'épreuve. [rend: 1] [sort: non]"""
    _c, st = git(depot, "status", "--porcelain", "--untracked-files=all")
    _c, h = git(depot, "rev-parse", "HEAD")
    _c, o = git(origine, "rev-parse", "main")
    return st == "" and h == o


def cas(source, travail, sabotage):
    """Joue J1 à J14 ; rend [(nom, vert, détail)].

    ① RÔLE — Les cas de l'en-tête. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — `source`, `travail`, `sabotage`.
    ④ CONDITIONS D'ENTRÉE — `travail` vide. ⑤ SORTIE — UNE valeur : la liste des cas. [rend: 1]
    ⑥ TRAITEMENT — un état neuf par cas (`monter`), sauf J2 et J10 qui suivent J1 sur le même état.
    ⑦ UNITÉ — —. ⑧ POURQUOI — voir l'en-tête. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous `travail`.
    ⑪ TERMINAISON — rend la main. [sort: non]
    """
    EX = examen()
    res = []
    marque = "J1PREP AUTOMATIQUE (A-1377"

    def neuf(nom, mode, quatre="toutes"):
        """Un état neuf sous `travail/<nom>`. ①-⑪ — outil d'épreuve. [rend: 3] [sort: non]"""
        d = os.path.join(travail, nom)
        os.makedirs(d)
        return monter(EX, source, d, sabotage, mode, quatre)

    # J1 — chemin normal
    copie, depot, origine = neuf("j1", "bon")
    n0, _m = etat_du_distant(origine)
    c, o = poser(EX, copie, depot)
    n1, msgs = etat_du_distant(origine)
    _c, arbre = git(origine, "ls-tree", "-r", "--name-only", "main")
    res.append(("J1 chemin normal : posé, commit marqué poussé, dépôt à la pointe distante",
                c == 0 and "POSÉ ET POUSSÉ" in o and n1 == n0 + 1 and msgs.splitlines()[0].startswith(marque)
                and propre_au_depart(depot, origine) and "CHAINE_%s_%s/JOURNAL_DE_LA_CHAINE.csv" % (EX.SID, EX.ESSAI) in arbre,
                "code %d · commits %d → %d · %s" % (c, n0, n1, o[-300:])))
    # J2 — relance : rien n'est refait
    c, o = poser(EX, copie, depot)
    n2, _m = etat_du_distant(origine)
    res.append(("J2 relance : « DÉJÀ POSÉ », aucun nouveau commit",
                c == 0 and "DÉJÀ POSÉ" in o and n2 == n1, "code %d · commits %d → %d · %s" % (c, n1, n2, o[-300:])))
    # J10 — l'envoi déjà posé, puis la chaîne retirée de la branche principale : J1PREP ne se refait pas
    git(depot, "rm", "-r", "-q", "CHAINE_%s_%s" % (EX.SID, EX.ESSAI))
    git(depot, "-c", "user.name=e", "-c", "user.email=e@invalid", "commit", "-q", "-m", "chaîne retirée")
    git(depot, "push", "-q", "origin", "HEAD:refs/heads/main")
    n3, _m = etat_du_distant(origine)
    c, o = poser(EX, copie, depot)
    n4, _m = etat_du_distant(origine)
    res.append(("J10 envoi déjà posé une fois : refus « DÉJÀ été posé une fois », rien poussé",
                c == 1 and "DÉJÀ été posé une fois" in o and n4 == n3 and propre_au_depart(depot, origine),
                "code %d · commits %d → %d · %s" % (c, n3, n4, o[-300:])))
    # J3 à J7 et J11 — une faute de J1PREP : refus nommé, rien laissé, rien poussé
    for nom, mode, attendu in (("J3 écriture hors de J1PREP", "hors", "écriture hors de J1PREP"),
                               ("J4 ligne existante du registre changée", "change", "ou changée(s) — J1PREP n'écrit qu'en ajout"),
                               ("J5 fiche d'une version hors de l'envoi", "etrangere", "n'est pas une version de l'envoi"),
                               ("J6 cours de la chaîne posée changés", "cours", "0-cours-de-la-chaine"),
                               ("J7 relevé des séries absent", "sans_releve", "relevé des séries absent"),
                               ("J11 la branche principale bouge pendant J1PREP", "course", "git push refusé")):
        copie, depot, origine = neuf(nom.split()[0].lower(), mode)
        _c, avant = git(depot, "rev-parse", "HEAD")
        c, o = poser(EX, copie, depot)
        n, msgs = etat_du_distant(origine)
        poussee = marque in msgs
        _c, st = git(depot, "status", "--porcelain", "--untracked-files=all")
        _c, apres = git(depot, "rev-parse", "HEAD")
        revenu = st == "" and apres == avant      # J11 : la pointe distante a bougé, le dépôt revient à SON départ
        res.append(("%s : refus nommé, dépôt revenu au départ, rien poussé" % nom,
                    c == 1 and attendu in o and not poussee and revenu,
                    "code %d · poussé %s · revenu %s · %s" % (c, poussee, revenu, o[-300:])))
    # J8 — ④ inachevé : refus, J1PREP jamais appelé
    copie, depot, origine = neuf("j8", "bon", quatre="une")
    c, o = poser(EX, copie, depot)
    appele = os.path.exists(os.path.join(copie, ".appel_j1prep"))
    res.append(("J8 ④ inachevé : refus « n'a pas examiné », J1PREP non appelé",
                c == 1 and "n'a pas examiné" in o and not appele, "code %d · appelé %s · %s" % (c, appele, o[-300:])))
    # J9 — dépôt en avance sur la branche principale distante
    copie, depot, origine = neuf("j9", "bon")
    git(depot, "-c", "user.name=e", "-c", "user.email=e@invalid", "commit", "-q", "--allow-empty", "-m", "local")
    c, o = poser(EX, copie, depot)
    appele = os.path.exists(os.path.join(copie, ".appel_j1prep"))
    res.append(("J9 dépôt en avance sur la branche principale : refus, J1PREP non appelé",
                c == 1 and "pas la branche principale" in o and not appele,
                "code %d · appelé %s · %s" % (c, appele, o[-300:])))
    # J12 — le lanceur après ④ : J1PREP automatique, puis ⑤
    copie, depot, origine = neuf("j12", "bon")
    lancer = lambda copie, depot: subprocess.run([sys.executable, "-B", "-c", r'''
import json, os, sys
sys.path.insert(0, os.path.join(sys.argv[1], "programmes"))
import LANCER_UNE_STRATEGIE as L, VERIFIER_LA_CHAINE as V
copie, sid, essai, depot = sys.argv[1:5]
ch = V.dossier(copie, sid, essai)
os.makedirs(os.path.join(ch, "lanceur"), exist_ok=True)
e = {"strategie": sid, "essai": essai, "etapes": []}
c = L.juger_les_retenues(copie, sid, essai, ch, e, depot)
print(json.dumps({"c": c, "x": e.get("examen_final"), "etapes": e["etapes"], "statut": e.get("statut")}, ensure_ascii=False))
''', copie, EX.SID, EX.ESSAI, depot], capture_output=True, text=True, timeout=300, cwd=copie,
        env=dict(os.environ, GIT_AUTHOR_NAME="e", GIT_AUTHOR_EMAIL="e@invalid", GIT_COMMITTER_NAME="e",
                 GIT_COMMITTER_EMAIL="e@invalid"))
    r = lancer(copie, depot)
    try:
        d = json.loads(r.stdout.strip().splitlines()[-1])
        _n, msgs = etat_du_distant(origine)
        j1 = [x for x in d["etapes"] if x["etape"] == "j1prep"]
        appels = EX.appels(depot)
        vert = (d["c"] == 0 and str(d["x"]).startswith("RENDU : ") and len(j1) == 1 and j1[0]["code"] == 0
                and msgs.splitlines()[0].startswith(marque) and len(appels) == 1
                and [x["etape"] for x in d["etapes"]] == ["j1prep", "verdict"])
        detail = "code %s · %r · étapes %s · appels %d · tête distante %r" % (
            d["c"], d["x"], [(x["etape"], x["code"]) for x in d["etapes"]], len(appels), msgs.splitlines()[0][:60])
    except Exception as e:      # noqa: BLE001 — un cas qui n'a pas pu tourner est rouge
        vert, detail = False, "%s: %s · %s" % (type(e).__name__, e, (r.stderr or r.stdout)[-600:])
    res.append(("J12 le lanceur après ④ : J1PREP automatique PUIS ⑤, une fois chacun", vert, detail))
    # J13, J14 — l'examen fermé par la fiche mère du dépôt jugé : le lanceur s'arrête après ④, comme sans dépôt
    import CONTRATS_DES_FICHIERS as C     # posé sur le chemin par `monter`
    for nom, dit, suite, debut in (
            ("J13", "examen fermé", "", "EXAMEN FERMÉ : "),
            ("J14", "marque perdue par une ligne ajoutée", "%s,1,\n" % EX.SID, "EXAMEN FERMÉ, MARQUE PERDUE ")):
        copie, depot, origine = neuf(nom.lower(), "bon")
        with open(os.path.join(depot, C.REGISTRE_DES_STRATEGIES), "w", encoding="utf-8") as h:
            h.write("id,tp,bloque_par\n%s,1,EXAMEN FERMÉ (épreuve)\n%s" % (EX.SID, suite))
        git(depot, "-c", "user.name=e", "-c", "user.email=e@invalid", "commit", "-q", "-a", "-m", "examen fermé")
        git(depot, "push", "-q", "origin", "HEAD:refs/heads/main")
        n5, _m = etat_du_distant(origine)
        r = lancer(copie, depot)
        try:
            d = json.loads(r.stdout.strip().splitlines()[-1])
            n6, _m = etat_du_distant(origine)
            appele, portes = os.path.exists(os.path.join(copie, ".appel_j1prep")), len(EX.appels(depot))
            vert = (d["c"] == 0 and str(d["x"]).startswith(debut) and "la fiche %s" % EX.SID in str(d["x"]) and d["etapes"] == []
                    and not appele and portes == 0 and n6 == n5 and d["statut"] == "TERMINÉ")
            detail = "code %s · %r · étapes %s · J1PREP appelé %s · porte %d · commits %d → %d" % (
                d["c"], d["x"], d["etapes"], appele, portes, n5, n6)
        except Exception as e:      # noqa: BLE001 — un cas qui n'a pas pu tourner est rouge
            vert, detail = False, "%s: %s · %s" % (type(e).__name__, e, (r.stderr or r.stdout)[-600:])
        res.append(("%s %s : le lanceur s'arrête après ④, ni J1PREP ni porte, rien poussé, code 0" % (nom, dit), vert, detail))
    return res


def jouer(source, sab):
    """Un passage (Z0 ou un sabotage) dans un processus neuf ; rend la liste des cas. ①-⑪ — outil d'épreuve : un
    dossier /tmp/j1prep_auto_* créé puis effacé ; borné à 900 s. [rend: 1] [sort: non]"""
    d = tempfile.mkdtemp(prefix="j1prep_auto_%s_" % sab)
    try:
        r = subprocess.run([sys.executable, "-B", ICI, "--cas", source, d, sab], capture_output=True, text=True,
                           timeout=900)
        try:
            return [tuple(x) for x in json.loads(r.stdout.strip().splitlines()[-1])]
        except (ValueError, IndexError):
            return [("passage", False, (r.stderr or r.stdout)[-800:])]
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main(argv):
    """Rend le code de sortie. ① RÔLE — chef d'orchestre. ② CONTEXTE D'APPEL — ligne de commande. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — « --cas » : jouer les cas
    d'un passage et écrire leur JSON ; sinon Z0, puis les sabotages ; un sabotage MORD si le cas qu'il vise rougit ;
    Z0 doit avoir ses 14 cas verts. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche.
    ⑪ TERMINAISON — rend la main. [sort: oui — code]"""
    if argv[:1] == ["--cas"]:
        source, travail, sab = argv[1], argv[2], argv[3]
        print(json.dumps(cas(source, travail, None if sab == "Z0" else SABOTAGES[sab][:3]), ensure_ascii=False))
        return 0
    args = [a for a in argv if not a.startswith("--")]
    choisis = [a.split("=", 1)[1] for a in argv if a.startswith("--sabotage=")]
    if len(args) != 1 or any(c not in SABOTAGES for c in choisis) or \
            any(a != "--saboter" and not a.startswith("--sabotage=") for a in argv if a.startswith("--")):
        print(__doc__.split("① RÔLE")[0])
        return 2
    source = os.path.abspath(args[0])
    z0 = jouer(source, "Z0")
    for nom, vert, detail in z0:
        print("  %s  %s%s" % ("VERT " if vert else "ROUGE", nom, "" if vert else "\n         " + str(detail)[:900]))
    rouges = [c for c in z0 if not c[1]]
    print("== Z0 : %d cas, %d rouge(s)" % (len(z0), len(rouges)))
    code = 1 if rouges or len(z0) < 14 else 0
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
