#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""POSER_J1PREP_SUR_MAIN.py — Jeu 10-12-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. Une stratégie passe l'ENTRAÎNEMENT (la moulinette ⓪ à ④, sur les 70 % les plus anciens des 20 ans),
puis l'EXAMEN FINAL (⑤ « verdict » : la porte du juge R-505, programmes/JUGER_UNE_FICHE.py, sur les 30 % jamais vus,
UNE fois) — un seul chemin (A-1375, décision de Jean-Luc du Jeu 10-12-2026 à 13h01). Entre les deux, la porte exige
que ce qu'elle juge SOIT la branche principale du dépôt privé (HEAD = origin/main, arbre propre :
`JUGER_UNE_FICHE._head_est_la_branche`) et y lit la chaîne de la moulinette, la fiche marquée de chaque version, le
relevé de ses séries et sa déclaration. Les poser sur la branche principale s'appelle « J1PREP »
(programmes/PREPARER_J1PREP.py, décision A-1200 du 03-12-2026 à 08h36).
JUSQU'ICI, J1PREP passait par le chemin habituel : commit, relecture de Cowork, installation — à chaque préparation.
L'étape ⑤ ne suivait donc ④ qu'à la main.
DÉCISION A-1377 ③ (Jean-Luc, Jeu 10-12-2026 à 17h33, « 1 », réponse à la question du Chat de 17h32 : « je suis mes
recommandations 1 à 3 ? 1. Oui, les trois (recommandé) · 2. Une par une · 3. Attends » ; recommandation ③ : « la
préparation de l'examen (J1PREP) devient AUTOMATIQUE : un programme la fait sur GitHub avec ses propres contrôles,
Cowork relit ce programme UNE fois et non chaque préparation ») : CE PROGRAMME EST CE PROGRAMME. Il pose J1PREP, le
CONTRÔLE lui-même à la place de la relecture humaine, le commite et le pousse sur la branche principale ; ensuite
l'étape ⑤ peut suivre sans geste humain. Le lanceur unique (programmes/LANCER_UNE_STRATEGIE.py, `--depot=`)
l'enchaîne juste avant ⑤. Il N'APPELLE JAMAIS la porte du juge : il ne dépense aucun regard et ne touche à aucune de
ses gardes ; la porte refait elle-même tous ses contrôles avant le regard.

SES CONTRÔLES, CEUX QUI REMPLACENT LA RELECTURE DE CHAQUE PRÉPARATION (dans l'ordre de `poser`) :
  ① la CHAÎNE DE LA COPIE est intacte et finie : ⓪ à ③ témoignés, tous les fichiers témoignés à leur empreinte
    (`VERIFIER_LA_CHAINE.motifs`), ④ fait pour chaque version retenue, aucun verdict rendu, aucune tentative d'examen
    restée ouverte (`ENCHAINER_LA_MOULINETTE.motifs_du_verdict`) — les gardes mêmes de l'étape ⑤ (R-708) ;
  ② le dépôt jugé est un dépôt git ; si sa chaîne est DÉJÀ celle de la copie, rien n'est refait (③ bis) ;
  ③ le dépôt EST la branche principale distante, arbre propre (`JUGER_UNE_FICHE._head_est_la_branche`, la condition
    même de la porte, fetch compris) ;
  ④ UNE SEULE FOIS PAR ENVOI : aucun commit de la branche principale ne porte déjà la marque de cet envoi
    (MARQUE <stratégie> <essai>) ;
  ⑤ après `PREPARER_J1PREP.preparer` : AUCUNE AUTRE ÉCRITURE que celles de J1PREP — chaque chemin changé ou nouveau
    est sous le dossier de la chaîne, ou le registre, ou le fichier des déclarations, ou le relevé des séries d'une
    version de l'envoi (chemins tirés du CONTRAT et du tri de la copie, jamais du compte rendu de `preparer`) ;
  ⑥ le registre et les déclarations ne font que GRANDIR (aucune ligne retirée ni changée), et chaque ligne ajoutée au
    registre est la fiche d'une version de l'envoi ;
  ⑦ la chaîne posée est TÉMOIN POUR TÉMOIN celle de la copie, LES COURS COMPRIS (témoin « 0-cours-de-la-chaine » et
    empreinte du fichier des cours : `ENCHAINER_LA_MOULINETTE.ecarts_de_la_chaine_du_depot`) ;
  ⑧ le relevé des séries de chaque version de l'envoi existe ;
  ⑨ après la poussée : le dépôt est de nouveau la branche principale distante (③ refait).
UN REFUS EST NOMMÉ ET NE LAISSE RIEN : avant la poussée, tout ce que J1PREP a écrit est effacé (retour au commit de
départ, `git reset --hard` puis `git clean -fd` : l'arbre était propre au départ, ③, donc rien d'autre n'est effacé).

USAGE
    python3 -B programmes/POSER_J1PREP_SUR_MAIN.py <copie de la moulinette> <dépôt jugé> <STRATÉGIE> <ESSAI>
    exemple : python3 -B programmes/POSER_J1PREP_SUR_MAIN.py /dev/shm/m1c /dev/shm/depot IND-001-RETEST E01

① RÔLE — Faire J1PREP sans geste humain, sous ses propres contrôles, jusqu'à la branche principale poussée.
② CONTEXTE D'APPEL — programmes/LANCER_UNE_STRATEGIE.py (`juger_les_retenues`), juste avant l'étape ⑤, quand le dépôt
  jugé est donné (--depot=) ; à la main, autant de fois qu'il faut (un second appel ne refait rien). Éprouvé par
  tests/EPREUVES_DE_J1PREP_AUTOMATIQUE_Jeu_10-12-2026.py.
③ ENTRÉE — `<copie>` : la racine de la moulinette, SANS .git (A-861), où ⓪ à ④ sont témoignés ; `<dépôt jugé>` : un
  clone git du dépôt privé, sur sa branche principale, arbre propre, avec le droit de pousser sur elle ;
  `<STRATÉGIE>` `<ESSAI>` : exemple réel IND-001-RETEST E01.
④ CONDITIONS D'ENTRÉE — Voir ① à ④ des contrôles.
⑤ SORTIE — UNE valeur, le code : 0 J1PREP posé et poussé (ou déjà posé : rien refait) · 1 refus nommé (rien n'est
  laissé dans le dépôt) · 2 usage faux, ou contrôle qui n'a pas pu tourner (R-734).
⑥ TRAITEMENT — `poser`, puis le compte rendu affiché.
⑦ UNITÉ — Des fichiers ; des commits.
⑧ POURQUOI — A-1377 ③ (ci-dessus) ; A-1375 : « dès que la moulinette a fini, le juge est lancé automatiquement, sur
  les mêmes cours » ; R-754 (« ce qu'un programme peut faire, un programme le fait ») : la relecture de chaque
  préparation vérifiait des propriétés qu'un programme vérifie à l'identique à chaque fois — Cowork relit désormais CE
  programme une fois (A-1377 ③).
⑨ CE QUI CLOCHE — ① « SUR GITHUB » N'EST PAS ENCORE VRAI : aucun circuit de GitHub ne lance aujourd'hui le lanceur ni
  ce programme ; ils tournent là où tourne le centre de la moulinette (le rassemblement, le tri et ④ : la machine du
  Chat, A-1120). Le programme ne dépend d'aucune machine (git et python) ; il exige seulement le droit de pousser sur
  la branche principale du dépôt privé. Aucun garde « sur GitHub seulement » n'est posé : la variable GITHUB_ACTIONS
  est retirée de l'environnement des programmes lancés par `ENCHAINER_LA_MOULINETTE.lancer`, un tel garde refuserait
  donc partout. ② `PREPARER_J1PREP.preparer` recopie la chaîne ENTIÈRE de la copie (sauf l'assemblé des séries),
  y compris le dossier « lanceur/ » et l'état du lanceur ; ils partent donc sur la branche principale (dépôt privé).
  ③ Une poussée concurrente sur la branche principale entre ③ et la poussée fait refuser la poussée (pas de
  force) : refus nommé, rien laissé, relance possible. ④ Le délai du lanceur (LANCER_UNE_STRATEGIE.DELAI_DE_J1PREP)
  n'est pas mesuré. ⑤ L'identité du commit est fixe (AUTEUR) : la trace de qui l'a voulu est la marque et A-1377.
  ⑥ « DÉJÀ POSÉ » (contrôle ②) ne regarde que la CHAÎNE du dépôt : un J1PREP coupé par le délai APRÈS la copie de
  la chaîne et AVANT le commit passe pour posé ; la porte refuse alors avant tout regard (arbre sale, aucun regard
  dépensé) ; il faut remettre le dépôt à la branche principale distante et relancer. Le contrôle n'exige pas un arbre
  propre ici parce que l'étape ⑤ appelée à la main (et son épreuve, cas E9) accepte une chaîne posée sans commit.
⑩ EFFET — Écrit dans le dépôt jugé, y commite et pousse sur la branche principale (réseau) ; n'écrit rien dans la copie.
⑪ TERMINAISON — Rend la main ; git (fetch, push) peut ne pas revenir : aucun délai posé ici — le lanceur borne
  l'appel entier (`ENCHAINER_LA_MOULINETTE.lancer`, DELAI_DE_J1PREP). Un de mes appels peut-il ne pas revenir ? Oui,
  git en réseau, sauf sous le lanceur.
  [sort: oui — code]
"""
import csv
import io
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CONTRATS_DES_FICHIERS as C  # noqa: E402  registre, déclarations, relevés, branche principale (R-708)
import ENCHAINER_LA_MOULINETTE as EN  # noqa: E402  les gardes de ⑤ et la comparaison des chaînes (R-708)
import TENIR_LE_REGISTRE_DES_ESSAIS as TR  # noqa: E402  LE lanceur git du système du regard (R-708)
import VERIFIER_LA_CHAINE as V  # noqa: E402  la garde et le dossier de la chaîne (R-708)

# LA MARQUE D'UN ENVOI POSÉ — en tête du message de commit ; « une seule fois par envoi » se lit à elle (contrôle ④).
MARQUE = "J1PREP AUTOMATIQUE (A-1377 ③)"
# L'AUTEUR DES COMMITS de ce programme (⑨ ⑤ de l'en-tête).
AUTEUR = ("user.name=J1PREP automatique (A-1377)", "user.email=j1prep-automatique@invalid")


class Refus(Exception):
    """Un refus nommé de J1PREP automatique. ①-⑪ — exception : son texte est le motif. [rend: rien] [sort: non]"""


def git(depot, *args):
    """Lance git dans le dépôt par LE lanceur git du système ; rend (code, sortie texte, erreur).

    ① RÔLE — Une seule façon d'appeler git ici (R-708 : celle du registre des essais et de la porte).
    ② CONTEXTE D'APPEL — `poser` et ses aides.
    ③ ENTRÉE — `depot` : la racine du dépôt ; `args` : les arguments de git.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : le code, la sortie décodée (UTF-8, remplacement), l'erreur.
      [rend: 3]
    ⑥ TRAITEMENT — `TR.lancer_git`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — l'environnement purgé de ses variables de lieu (`TR.environnement_sans_lieu`) : git agit sur `depot`
      et sur lui seul.
    ⑨ CE QUI CLOCHE — aucun délai (⑪ de l'en-tête).
    ⑩ EFFET — celui de la commande git.
    ⑪ TERMINAISON — rend la main ; git en réseau peut ne pas revenir.
      [sort: non]
    """
    code, sortie, err = TR.lancer_git(depot, list(args))
    return code, sortie.decode("utf-8", "replace"), err


def marque_de_l_envoi(sid, essai):
    """Rend la marque d'un envoi, telle qu'écrite en tête du message de commit.

    ① RÔLE — Écrire UNE fois la forme de la marque (R-708), pour le commit et pour sa recherche.
    ② CONTEXTE D'APPEL — `poser` (contrôle ④ et commit).
    ③ ENTRÉE — `sid`, `essai` : exemple IND-001-RETEST, E01.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : « J1PREP AUTOMATIQUE (A-1377 ③) : IND-001-RETEST E01 — ».
      [rend: 1]
    ⑥ TRAITEMENT — MARQUE, la stratégie, l'essai, puis « — ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — le tiret final empêche « E01 » de reconnaître « E010 ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main.
      [sort: non]
    """
    return "%s : %s %s —" % (MARQUE, sid, essai)


def chemins_ecrits(depot):
    """Rend les chemins que l'arbre de travail change par rapport au commit courant (modifiés, nouveaux, retirés).

    ① RÔLE — Voir TOUTES les écritures dans le dépôt, fichiers non suivis compris.
    ② CONTEXTE D'APPEL — `poser` (contrôle ⑤).
    ③ ENTRÉE — `depot`.
    ④ CONDITIONS D'ENTRÉE — un dépôt git.
    ⑤ SORTIE — UNE valeur : la liste triée des chemins relatifs (séparateur « / »).
      [rend: 1]
    ⑥ TRAITEMENT — `git status --porcelain=v1 -z --untracked-files=all` ; chaque entrée « XY chemin » ; pour un
      renommage, les deux chemins.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « -z » garde les noms accentués tels quels ; « all » détaille chaque fichier d'un dossier nouveau.
    ⑨ CE QUI CLOCHE — les fichiers couverts par .gitignore ne sont pas vus (ils ne partiraient pas non plus).
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main ; lève Refus si git échoue.
      [sort: non]
    """
    code, sortie, err = git(depot, "status", "--porcelain=v1", "-z", "--untracked-files=all")
    if code != 0:
        raise Refus("git status impossible : %s" % err.strip()[:200])
    morceaux, chemins, i = sortie.split("\0"), [], 0
    while i < len(morceaux):
        m = morceaux[i]
        if len(m) > 3:
            chemins.append(m[3:])
            if m[0] in "RC":
                i += 1
                chemins.append(morceaux[i])
        i += 1
    return sorted(set(chemins))


def ecritures_hors_de_j1prep(ecrits, chaine, versions):
    """Rend les chemins écrits qui ne sont PAS des écritures de J1PREP (vide : aucune autre écriture).

    ① RÔLE — Le contrôle ⑤ : « aucune autre écriture que celle de J1PREP ».
    ② CONTEXTE D'APPEL — `poser`.
    ③ ENTRÉE — `ecrits` : `chemins_ecrits` ; `chaine` : le dossier de la chaîne relatif au dépôt (exemple
      « CHAINE_IND-001-RETEST_E01 ») ; `versions` : les versions de l'envoi, lues au tri de la copie.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des chemins refusés.
      [rend: 1]
    ⑥ TRAITEMENT — permis : sous « <chaine>/ » ; C.REGISTRE_DES_STRATEGIES ; C.DECLARATIONS_DATEES ;
      C.SERIES_DES_VERSIONS_ENVOYEES de chaque version ; tout autre chemin est rendu.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — les chemins viennent du CONTRAT et du tri, jamais du compte rendu de `preparer` : un `preparer` fautif
      ne peut pas élargir lui-même ce qui lui est permis (une propriété, pas une liste recopiée).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main.
      [sort: non]
    """
    permis = {C.REGISTRE_DES_STRATEGIES, C.DECLARATIONS_DATEES}
    permis |= {C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=v) for v in versions}
    prefixe = chaine.replace(os.sep, "/").rstrip("/") + "/"
    return [x for x in ecrits if x not in permis and not x.startswith(prefixe)]


def lignes_retirees_ou_etrangeres(depot, versions):
    """Rend les écarts du contrôle ⑥ : registre et déclarations en ajout seul ; registre : fiches de l'envoi seulement.

    ① RÔLE — Garantir que J1PREP n'a fait qu'AJOUTER, et seulement ce qui lui revient.
    ② CONTEXTE D'APPEL — `poser`, après `preparer`.
    ③ ENTRÉE — `depot` ; `versions` : les versions de l'envoi (tri de la copie).
    ④ CONDITIONS D'ENTRÉE — le commit courant est celui de départ.
    ⑤ SORTIE — UNE valeur : une liste de phrases.
      [rend: 1]
    ⑥ TRAITEMENT — pour le registre et les déclarations : `git diff --numstat` (lignes retirées > 0 → écart) ; puis les
      lignes ajoutées au registre (`git diff -U0`, lignes « + »), lues en CSV sous l'en-tête du commit courant : chaque
      « id » doit être une version de l'envoi (`V.norme`).
    ⑦ UNITÉ — des lignes.
    ⑧ POURQUOI — une fiche réécrite ou une déclaration changée changerait ce que le juge croit déclaré (A-1199).
    ⑨ CE QUI CLOCHE — un fichier encore absent du commit (non suivi) n'a pas de diff : il est neuf, donc en ajout seul.
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main ; lève Refus si git échoue.
      [sort: non]
    """
    e = []
    for f in (C.REGISTRE_DES_STRATEGIES, C.DECLARATIONS_DATEES):
        code, sortie, err = git(depot, "diff", "--numstat", "--", f)
        if code != 0:
            raise Refus("git diff %s impossible : %s" % (f, err.strip()[:200]))
        for l in sortie.splitlines():
            ajout, retrait = l.split("\t")[:2]
            if retrait != "0":
                e.append("%s : %s ligne(s) retirée(s) ou changée(s) — J1PREP n'écrit qu'en ajout" % (f, retrait))
    code, entete, _err = git(depot, "show", "HEAD:" + C.REGISTRE_DES_STRATEGIES)
    code2, diff, err = git(depot, "diff", "-U0", "--", C.REGISTRE_DES_STRATEGIES)
    if code != 0 or code2 != 0:
        raise Refus("registre illisible au commit courant : %s" % err.strip()[:200])
    champs = next(csv.reader(io.StringIO(entete.lstrip("﻿"))))
    ajoutees = [l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
    voulues = {V.norme(v) for v in versions}
    for ligne in csv.reader(io.StringIO("\n".join(ajoutees))):
        ident = dict(zip(champs, ligne)).get("id", "")
        if V.norme(ident) not in voulues:
            e.append("registre : ligne ajoutée pour %r, qui n'est pas une version de l'envoi" % ident)
    return e


def revenir(depot, depart):
    """Efface tout ce que J1PREP a écrit : retour au commit de départ, fichiers nouveaux retirés.

    ① RÔLE — « Un refus ne laisse rien ».
    ② CONTEXTE D'APPEL — `poser`, sur tout refus après `preparer`, et après une poussée refusée.
    ③ ENTRÉE — `depot` ; `depart` : le commit de départ (celui de la branche principale au contrôle ③).
    ④ CONDITIONS D'ENTRÉE — l'arbre était propre au départ (contrôle ③).
    ⑤ SORTIE — aucune.
      [rend: rien]
    ⑥ TRAITEMENT — `git reset -q --hard <depart>` puis `git clean -fdq` (sans « -x » : les fichiers ignorés restent).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — l'arbre étant propre au départ, tout fichier modifié ou nouveau est une écriture de J1PREP.
    ⑨ CE QUI CLOCHE — un échec de git ici n'est pas rattrapé : il est dit dans le refus (`poser`).
    ⑩ EFFET — écrit dans le dépôt (retour arrière).
    ⑪ TERMINAISON — rend la main.
      [sort: non]
    """
    git(depot, "reset", "-q", "--hard", depart)
    git(depot, "clean", "-fdq")


def poser(copie, depot, sid, essai, preparer=None):
    """Fait J1PREP automatiquement, sous ses contrôles ; rend le compte rendu, ou lève Refus.

    ① RÔLE — Le cœur du programme (voir les contrôles de l'en-tête, numérotés comme ici).
    ② CONTEXTE D'APPEL — `main` ; l'épreuve tests/EPREUVES_DE_J1PREP_AUTOMATIQUE_Jeu_10-12-2026.py.
    ③ ENTRÉE — `copie`, `depot` : chemins absolus ; `sid`, `essai` ; `preparer` : la fonction qui pose
      (`PREPARER_J1PREP.preparer` par défaut ; l'épreuve passe une doublure).
    ④ CONDITIONS D'ENTRÉE — voir l'en-tête.
    ⑤ SORTIE — UNE valeur : un texte (« DÉJÀ POSÉ … » ou « POSÉ ET POUSSÉ … commit <sha> »).
      [rend: 1]
    ⑥ TRAITEMENT — ① `V.motifs(copie, …, EN.EXIGEES["verdict"])` puis `EN.motifs_du_verdict` → Refus · ② `.git` du
      dépôt, sinon Refus ; `EN.ecarts_de_la_chaine_du_depot` vide → « DÉJÀ POSÉ », rien n'est fait · ③
      `JUGER_UNE_FICHE._head_est_la_branche(depot)`, sinon Refus ; le commit de départ · ④ `git log <branche
      principale> --fixed-strings --grep=<marque>` non vide → Refus · `preparer(copie, depot, sid, essai)` (ValueError
      ou autre → retour arrière, Refus) ; ses versions = celles du tri (`EN.versions_de_l_envoi`) · ⑤
      `ecritures_hors_de_j1prep` · ⑥ `lignes_retirees_ou_etrangeres` · ⑦ `EN.ecarts_de_la_chaine_du_depot` vide · ⑧
      chaque relevé présent — tout écart → retour arrière, Refus · `git add -A`, commit (MARQUE en tête, AUTEUR),
      `git push <distant> HEAD:refs/heads/<branche>` sans force ; refusée → retour arrière, Refus · ⑨ ③ refait.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1377 ③ (en-tête) ; chaque contrôle porte sa raison dans l'en-tête.
    ⑨ CE QUI CLOCHE — voir l'en-tête.
    ⑩ EFFET — voir ⑩ de l'en-tête.
    ⑪ TERMINAISON — rend la main, ou lève Refus, V.Impossible, OSError.
      [sort: non]
    """
    ch = V.dossier(copie, sid, essai)
    # ① LA CHAÎNE DE LA COPIE, INTACTE ET FINIE — les gardes mêmes de l'étape ⑤
    m = V.motifs(copie, sid, essai, EN.EXIGEES["verdict"])
    if not m:
        m = EN.motifs_du_verdict(ch, V.temoins(ch))
    if m:
        raise Refus("la chaîne de la copie n'est pas prête pour l'examen final : " + " ; ".join(m))
    versions = EN.versions_de_l_envoi(ch, V.temoins(ch))
    # ② LE DÉPÔT JUGÉ ; DÉJÀ POSÉ → RIEN N'EST REFAIT
    if not os.path.isdir(os.path.join(depot, ".git")):
        raise Refus("le dépôt jugé %s n'est pas un dépôt git" % depot)
    if not EN.ecarts_de_la_chaine_du_depot(ch, depot, sid, essai):
        return ("DÉJÀ POSÉ : le dépôt jugé porte déjà la chaîne entraînée (témoins et cours identiques) — rien n'est "
                "refait ; la porte du juge vérifie le reste (branche principale, arbre propre, fiches, séries, "
                "déclarations) avant tout regard")
    # ③ LE DÉPÔT EST LA BRANCHE PRINCIPALE DISTANTE, ARBRE PROPRE — la condition même de la porte (R-708)
    import JUGER_UNE_FICHE as JF
    ok, raison = JF._head_est_la_branche(depot)
    if not ok:
        raise Refus("le dépôt jugé n'est pas la branche principale propre : %s (un J1PREP coupé par le délai du "
                    "lanceur laisse un arbre sale : le remettre à la branche principale distante, puis relancer)"
                    % raison)
    code, depart, err = git(depot, "rev-parse", "HEAD")
    depart = depart.strip()
    # ④ UNE SEULE FOIS PAR ENVOI
    marque = marque_de_l_envoi(sid, essai)
    code, deja, err = git(depot, "log", C.BRANCHE_PRINCIPALE, "--format=%H", "--fixed-strings", "--grep=" + marque)
    if code != 0:
        raise Refus("histoire de la branche principale illisible : %s" % err.strip()[:200])
    if deja.strip():
        raise Refus("cet envoi a DÉJÀ été posé une fois (commit %s) et la chaîne du dépôt n'est plus celle de "
                    "l'entraînement : J1PREP ne se refait pas — décision de Jean-Luc" % deja.split()[0][:12])
    if preparer is None:
        import PREPARER_J1PREP as PJ
        preparer = PJ.preparer
    try:
        pose = preparer(copie, depot, sid, essai)
        if [V.norme(x) for x in pose["versions"]] != [V.norme(x) for x in versions]:
            raise Refus("J1PREP a posé les versions %s, le tri de la copie en retient %s" % (pose["versions"], versions))
        # ⑤ AUCUNE AUTRE ÉCRITURE QUE CELLE DE J1PREP
        e = ["écriture hors de J1PREP : %s" % x for x in
             ecritures_hors_de_j1prep(chemins_ecrits(depot), os.path.relpath(V.dossier(depot, sid, essai), depot),
                                      versions)]
        # ⑥ REGISTRE ET DÉCLARATIONS EN AJOUT SEUL
        e += lignes_retirees_ou_etrangeres(depot, versions)
        # ⑦ LA MÊME CHAÎNE, LES MÊMES COURS
        e += EN.ecarts_de_la_chaine_du_depot(ch, depot, sid, essai)
        # ⑧ LE RELEVÉ DES SÉRIES DE CHAQUE VERSION
        e += ["relevé des séries absent : %s" % C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=v) for v in versions
              if not os.path.isfile(os.path.join(depot, C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=v)))]
        if e:
            raise Refus("contrôles de J1PREP : " + " ; ".join(e))
    except Exception as x:  # noqa: BLE001 — tout échec après l'écriture : retour arrière, puis le refus nommé
        revenir(depot, depart)
        if isinstance(x, Refus):
            raise
        raise Refus("J1PREP refusé (%s: %s) — rien n'est laissé dans le dépôt" % (type(x).__name__, x))
    distant, branche = C.BRANCHE_PRINCIPALE.split("/", 1)
    message = ("%s chaîne, fiches marquées, relevés des séries, déclarations de %d version(s). Posé et contrôlé par "
               "programmes/POSER_J1PREP_SUR_MAIN.py (décision de Jean-Luc du 10-12-2026 à 17h33). Simulation "
               "uniquement." % (marque, len(versions)))
    for args in (("add", "-A"), ("-c", AUTEUR[0], "-c", AUTEUR[1], "commit", "-q", "-m", message),
                 ("push", "-q", distant, "HEAD:refs/heads/%s" % branche)):
        code, _s, err = git(depot, *args)
        if code != 0:
            revenir(depot, depart)
            raise Refus("git %s refusé (%s) — rien n'est laissé ; relance possible" % (args[0] if args[0] != "-c"
                                                                                       else "commit", err.strip()[:300]))
    # ⑨ LE DÉPÔT EST DE NOUVEAU LA BRANCHE PRINCIPALE DISTANTE
    ok, raison = JF._head_est_la_branche(depot)
    _c, sha, _e = git(depot, "rev-parse", "HEAD")
    if not ok:
        raise V.Impossible("après la poussée, le dépôt n'est pas la branche principale propre : %s" % raison)
    return "POSÉ ET POUSSÉ : %d version(s), chaîne %s, commit %s sur %s" % (
        len(versions), pose["chaine"], sha.strip()[:12], C.BRANCHE_PRINCIPALE)


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — Lire les arguments, appeler `poser`, convertir refus et erreurs en codes.
    ② CONTEXTE D'APPEL — `__main__` (le lanceur, par `ENCHAINER_LA_MOULINETTE.lancer`).
    ③ ENTRÉE — `argv` : [programme, copie, dépôt, STRATÉGIE, ESSAI].
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
      [rend: 1]
    ⑥ TRAITEMENT — 4 arguments, sinon usage et 2 · copie absente ou portant .git → 2 (A-861) · `poser` : compte rendu
      affiché, 0 · Refus → « REFUS J1PREP : … », 1 · V.Impossible, OSError, KeyError, ValueError, IndexError → 2.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un contrôle qui n'a pas pu tourner ne rend jamais 0.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — celui de `poser` ; affiche.
    ⑪ TERMINAISON — rend la main.
      [sort: non]
    """
    if len(argv) != 5:
        print(__doc__.split("① RÔLE")[0])
        return 2
    copie, depot = os.path.abspath(argv[1]), os.path.abspath(argv[2])
    if not os.path.isdir(copie) or os.path.lexists(os.path.join(copie, ".git")):
        print("ARRÊT : %s absente ou porteuse de .git — la moulinette ne tourne que sur une copie (A-861)" % copie)
        return 2
    try:
        print(poser(copie, depot, argv[3], argv[4]))
        return 0
    except Refus as e:
        print("REFUS J1PREP AUTOMATIQUE (A-1377 ③) : %s" % e)
        return 1
    except (V.Impossible, OSError, KeyError, ValueError, IndexError) as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
