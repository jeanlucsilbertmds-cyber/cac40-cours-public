#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PREPARER_J1PREP.py — Jeu 03-12-2026 (Paris). Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE — Entre M1 (la moulinette, sur une copie sans .git) et J1 (le juge), une livraison « J1PREP » porte
sur main, par le chemin habituel (épreuves, relecture Cowork, INSTALLER), les résultats de la moulinette — chaîne,
fiches marquées des versions, séries — et la déclaration de CHAQUE version envoyée au juge ; le juge reste inchangé et
ne juge que main propre (décision de Jean-Luc du 03-12-2026 à 08h36, réponse « A », BACKLOG A-1200 ; A-708). Ce trou
s'appelait T2 : la chaîne et les fiches marquées vivaient dans la copie jetable de la moulinette, alors que la porte
du juge exige HEAD = origin/main et un arbre propre (`JUGER_UNE_FICHE._head_est_la_branche`) et lit tout SOUS SA
RACINE (preuve : PLAN_R505/preuves/M1FIX_sorties/preuve_t1_t2_avant.txt). Ce programme POSE les fichiers dans un
dépôt ; il ne commite ni ne pousse : la livraison suit le chemin habituel.

OÙ VA CHAQUE FICHIER — là où la porte du juge le lit (CONTRATS_DES_FICHIERS ne nomme pas le dossier de la chaîne ;
la porte le lit par `VERIFIER_LA_CHAINE.dossier`) :
  · la chaîne : `<dépôt>/CHAINE_<STRATÉGIE>_<ESSAI>/`, entière SAUF l'assemblé des séries (journal et fichiers
    témoignés : la porte lit le réglage « quand jouer » dans la combinatoire ① et la confronte à son témoin,
    `VERIFIER_LA_CHAINE.quand_jouer_de_la_chaine` ; les séries À CÔTÉ DES TRANCHES y sont les MORCEAUX que le juge lit,
    A-1294) ;
  · la fiche MARQUÉE de chaque version : au registre `C.REGISTRE_DES_STRATEGIES`, écrite par LA fonction de
    l'enchaîneur (`ENCHAINER_LA_MOULINETTE.ajouter_la_fiche`, R-708) ;
  · les séries quotidiennes : depuis A-1294 (décision de Jean-Luc, option ① ; conception du superviseur R-759 du
    05-12-2026, jugée « DE FOND »), elles ne sont PLUS recopiées sous chaque version (195 Mo × 131 pour IND-001, au-delà
    de la limite de 100 Mo par fichier de GitHub) : elles vivent en morceaux dans la chaîne, et
    `C.SERIES_DES_VERSIONS_ENVOYEES` de chaque version porte le RELEVÉ des morceaux (quelques Ko, colonnes
    `C.RELEVE_DES_MORCEAUX`), écrit par `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.ecrire_le_releve_des_morceaux`, comme
    l'étape juger de l'enchaîneur ; k par ressemblance, la PBO et le Sharpe dégonflé les lisent par lui ;
  · la déclaration de chaque version : `C.DECLARATIONS_DATEES`, par `DECLARER_LES_VERSIONS` (T1, A-1199).

① RÔLE — `preparer` : poser dans un dépôt, depuis la copie de la moulinette, tout ce que le juge lira sur main.
② CONTEXTE D'APPEL — Depuis A-1377 ③ (décision de Jean-Luc du 10-12-2026 à 17h33 : « la préparation de l'examen
  (J1PREP) devient AUTOMATIQUE : un programme la fait […] avec ses propres contrôles, Cowork relit ce programme UNE
  fois et non chaque préparation ») : programmes/POSER_J1PREP_SUR_MAIN.py, après ④, qui contrôle ce que `preparer` a
  écrit, le commite et le pousse sur la branche principale (le lanceur l'enchaîne avant ⑤) ; à la main, après M1
  rassemblé, assemblé et trié, dans un worktree de la branche de livraison ; la répétition générale
  (tests/REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-2026.py). Ligne de commande :
  `python3 -B programmes/PREPARER_J1PREP.py <copie de la moulinette> <dépôt> <STRATÉGIE> <ESSAI> [<id_version> …]`.
③ ENTRÉE — Voir `preparer`.
④ CONDITIONS D'ENTRÉE — La chaîne de la copie a ses témoins ⓪ à ③ intacts (`VERIFIER_LA_CHAINE.motifs`, exigées 4) ;
  le registre du dépôt porte la fiche mère ; le fichier des déclarations du dépôt porte sa déclaration.
⑤ SORTIE — Ligne de commande : 0 posé · 1 refus (chaîne incomplète ou changée, version hors du tri, chaîne déjà
  présente et différente, déclaration refusée) · 2 usage faux.
⑥ TRAITEMENT — Définir les fonctions ; en ligne de commande, `main`.
⑦ UNITÉ — Des fichiers.
⑧ POURQUOI — Voir le sens en tête.
⑨ CE QUI CLOCHE — ① LA TAILLE, MESURÉE (superviseur R-759 du 05-12-2026, sur IND-001-RETEST E01) : 195 315 931 octets
  de séries pour 3 150 versions, soit environ 62 Ko par version jouée, en 18 morceaux de 6,4 à 14,4 Mo, posés UNE fois ;
  main grossit d'environ 195 Mo par essai de moulinette (environ 49 Mo compressés) — question de taille du DÉPÔT, au
  BACKLOG, distincte de la limite par fichier. Un morceau grossit avec les versions par TRANCHE (DECOUPER) : le geste ④
  refuse un morceau qui ne reste pas sous `C.TAILLE_MAXIMALE_D_UN_FICHIER_POSE` (50 Mio), avant toute écriture ; que le
  PLAN de DECOUPER borne lui-même la taille des tranches est au BACKLOG. ② La chaîne part sur main SAUF l'assemblé des
  séries (`fichiers_de_la_chaine_a_poser`) : la porte ne lit que le journal, la combinatoire ①, les morceaux et le
  fichier de résultats assemblé (versions jouées) ; le journal ne témoigne d'AUCUN fichier de séries (vérifié par le
  superviseur : seulement les tranches, les résultats, le tri…), il ne ment donc pas ; porter l'assemblé ferait deux
  fois les mêmes octets, et un fichier de 195 Mo que GitHub refuse. ③ Aucun contrôle que le dépôt est à la pointe
  d'origin/main : c'est la porte qui l'exige, au jugement.
⑩ EFFET — Écrit dans le dépôt (dossier de la chaîne, registre, relevés des morceaux, déclarations) ; ne lance ni git
  ni réseau.
⑪ TERMINAISON — Rend la main.
"""
import filecmp
import hashlib
import os
import shutil
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as KR  # noqa: E402  l'écrivain unique du relevé des morceaux (A-1294)
import DECLARER_LES_VERSIONS as DLV  # noqa: E402  T1 (A-1199)
import ENCHAINER_LA_MOULINETTE as EN  # noqa: E402  LA fonction qui écrit la fiche marquée (R-708)
import VERIFIER_LA_CHAINE as V  # noqa: E402  la garde de la chaîne et le lieu de son dossier


def fichiers_de_la_chaine_a_poser(ch):
    """Rend les fichiers d'une chaîne qui partent sur main : tous, SAUF l'assemblé des séries.

    ① RÔLE — Nommer UNE fois (R-708) l'ensemble posé par J1PREP, que partagent la copie et la comparaison d'idempotence
      (A-1294 ; superviseur R-759 du 05-12-2026, §1 points 2 et 5 ⑤ : « l'idempotence compare le même ensemble »).
    ② CONTEXTE D'APPEL — `preparer` (la copie) ; `memes_arbres`.
    ③ ENTRÉE — `ch` : le dossier d'une chaîne (exemple : `/dev/shm/m1c/CHAINE_IND-001-RETEST_E01`).
    ④ CONDITIONS D'ENTRÉE — Le journal de la chaîne témoigne « 2-assembler ».
    ⑤ SORTIE — UNE valeur : la liste triée des chemins relatifs à `ch` (séparateur du système).
      [rend: 1]
    ⑥ TRAITEMENT — ① tous les fichiers sous `ch` (os.walk) · ② moins UN : `C.chemin_des_series_a_cote` du fichier
      témoigné « 2-assembler » (exemple : `e2/RESULTATS_IND-001-RETEST_E01_SERIES_QUOTIDIENNES.csv`).
    ⑦ UNITÉ — Des fichiers.
    ⑧ POURQUOI — L'assemblé des séries (195 Mo pour IND-001) dépasse la limite de GitHub et ses octets sont déjà
      ceux des morceaux réunis (geste ③ de `preparer`) : c'est la seule exclusion, nommée par le contrat.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit le dossier et le journal.
    ⑪ TERMINAISON — Rend la main ; lève V.Impossible (journal illisible) ou KeyError (pas de témoin « 2-assembler »).
      [sort: non]
    """
    assemble = os.path.normpath(C.chemin_des_series_a_cote(V.temoins(ch)["2-assembler"][0]))
    tous = sorted(os.path.relpath(os.path.join(d, f), ch) for d, _s, fs in os.walk(ch) for f in fs)
    return [x for x in tous if os.path.normpath(x) != assemble]


def memes_arbres(a, b):
    """Dit si la chaîne déjà posée `b` porte exactement, aux mêmes octets, les fichiers à poser de la chaîne `a`.
    ① RÔLE — refuser d'écraser une chaîne différente.
    ② CONTEXTE D'APPEL — `preparer`.
    ③ ENTRÉE — `a` : la chaîne de
    la copie ; `b` : celle du dépôt.
    ④ CONDITIONS D'ENTRÉE — `a` témoigne « 2-assembler ».
    ⑤ SORTIE — UNE valeur :
    booléen.
    [rend: 1]
    ⑥ TRAITEMENT — `fichiers_de_la_chaine_a_poser(a)` égale à la liste de TOUS les fichiers de
    `b`, puis chaque fichier comparé octet pour octet (`filecmp.cmp`, shallow=False).
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — une
    chaîne déjà livrée ne se remplace pas en silence ; le même ensemble que la copie (A-1294) : un assemblé reposé
    dans `b` est une différence.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    la = fichiers_de_la_chaine_a_poser(a)
    lb = sorted(os.path.relpath(os.path.join(d, f), b) for d, _s, fs in os.walk(b) for f in fs)
    return la == lb and all(filecmp.cmp(os.path.join(a, x), os.path.join(b, x), shallow=False) for x in la)


def envoi_qui_n_est_pas_le_tri(envoyees, triees):
    """Dit pourquoi un envoi au juge n'est pas EXACTEMENT la liste des versions retenues par le tri.

    ① RÔLE — E4-TOUTES (lot M) : « partent au juge TOUTES les versions bonnes sur les 70 % » (loi R-505 v2, étape 4,
      A-775, A-1078), ni plus, ni moins.
    ② CONTEXTE D'APPEL — `preparer`, une fois ; l'épreuve tests/EPREUVES_DU_LOT_M_Jeu_03-12-2026.py (M6).
    ③ ENTRÉE — `envoyees` : les identifiants demandés (normés) · `triees` : ceux du fichier trié ③ (normés).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le motif du refus, ou "" si l'envoi est la liste triée.
      [rend: 1]
    ⑥ TRAITEMENT — ① un identifiant demandé deux fois · ② une version triée non envoyée · ③ une version envoyée non
      triée ; chacun nommé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Choisir à la main une partie des versions retenues serait une sélection hors de la règle : le juge
      compense le nombre d'essais (k), pas un choix fait après avoir vu les 70 %. La liste vient du tri, par programme
      (R-754).
    ⑨ CE QUI CLOCHE — L'ordre n'est pas contrôlé (il ne change pas le jugement).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    motifs = []
    doubles = sorted({i for i in envoyees if envoyees.count(i) > 1})
    if doubles:
        motifs.append("version(s) demandée(s) deux fois : %s" % ", ".join(doubles))
    manquent = [i for i in triees if i not in set(envoyees)]
    if manquent:
        motifs.append("%d version(s) retenue(s) par le tri ③ et non envoyée(s) au juge : %s — TOUTES partent (R-505 v2, "
                      "étape 4, A-775)" % (len(manquent), ", ".join(manquent[:10])))
    en_trop = [i for i in envoyees if i not in set(triees)]
    if en_trop:
        motifs.append("version(s) envoyée(s) hors du tri ③ : %s" % ", ".join(en_trop))
    return " ; ".join(motifs)


def preparer(copie, depot, sid, essai, ids=None):
    """Pose dans `depot` la chaîne, les fiches marquées, les relevés des séries et les déclarations des versions envoyées.

    ① RÔLE — La livraison J1PREP, sans le commit (A-1200) ; les séries en morceaux posés une fois (A-1294).
    ② CONTEXTE D'APPEL — `main` ; la répétition générale.
    ③ ENTRÉE — `copie` : la racine de la moulinette (sans .git ; exemple du plan M1 : /dev/shm/m1c) · `depot` : le
      dépôt où poser (un worktree de la branche de livraison) · `sid`, `essai` : la mère et l'essai (exemple :
      IND-001-RETEST, E01) · `ids` : les versions envoyées au juge, ou None pour TOUTES les versions retenues par le tri
      (R-505 v2, étape 4 : « TOUTES les versions qui y gagnent nettement » ; A-1199) ; depuis le lot M (E4-TOUTES), une
      liste donnée doit être EXACTEMENT celle du tri (`envoi_qui_n_est_pas_le_tri`), sinon ValueError.
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — UNE valeur : un dictionnaire {chaine : chemin relatif, versions : [ids], series : [chemins relatifs des
      relevés], declarations : relevé de `DECLARER_LES_VERSIONS.declarer_les_versions`}.
      [rend: 1]
    ⑥ TRAITEMENT — Dans l'ordre (superviseur R-759 du 05-12-2026, §1 point 5) : ① garde de la chaîne de la copie
      (`V.motifs`, exigées 4 : ⓪ ① ② ③ témoignés, intacts) ; un motif → ValueError ; les lignes du tri ; une version
      demandée absente du tri, un envoi qui n'est pas le tri, aucune version → ValueError · ② les morceaux témoignés
      (`KR.morceaux_temoignes` : n = le nombre de témoins « 2-tranche-* », rangs exactement 0 … n − 1) et
      `V.decoupage_mele(chaîne, n)` vide, sinon ValueError · ③ le sha256 du flux « en-tête + corps des morceaux
      0 … n − 1 » (`KR.releve_des_morceaux`) doit être celui de l'assemblé des séries de la copie, sinon ValueError
      (« les morceaux ne refont pas l'assemblage ») · ④ chaque morceau sous `C.TAILLE_MAXIMALE_D_UN_FICHIER_POSE`, sinon
      ValueError — ①, ② ③ et ④ AVANT toute écriture · ⑤ la chaîne copiée vers `V.dossier(depot, …)` SANS l'assemblé
      (`fichiers_de_la_chaine_a_poser`) ; si elle existe déjà : identique (`memes_arbres`) → gardée, différente →
      ValueError · ⑥ chaque fiche marquée par `EN.ajouter_la_fiche(depot, …)` · ⑦ UN relevé écrit par
      `KR.ecrire_le_releve_des_morceaux(depot, chaîne du dépôt, versions)`, posé sous chaque version ·
      ⑧ `DLV.declarer_les_versions`.
    ⑦ UNITÉ — Des fichiers ; des octets (④).
    ⑧ POURQUOI — Voir le sens en tête ; ① parce qu'une chaîne changée après son témoin ferait juger une autre stratégie
      sous le même identifiant (JQ-2) ; ③ parce que c'est ce qui rend la réparation DE FOND : le juge lit les morceaux
      comme UN flux, et ce flux EST l'assemblé, octet pour octet (mesuré sur IND-001-RETEST E01, sha256 5e683ad9…).
    ⑨ CE QUI CLOCHE — Voir l'en-tête ; et : les étapes ⑤ à ⑧ ne sont pas atomiques — un refus à ⑧ laisse la chaîne, les
      fiches et les relevés posés dans le dépôt (il n'est pas commité : `git checkout .` et `git clean` l'effacent) ;
      une taille refusée (④) n'écrit rien.
    ⑩ EFFET — Écrit dans le dépôt.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (refus), V.Impossible, OSError, KeyError (pas de témoin
      « 2-assembler »).
      [sort: non]
    """
    copie, depot = os.path.abspath(copie), os.path.abspath(depot)
    # ① LA GARDE, LE TRI, L'ENVOI
    m = V.motifs(copie, sid, essai, 4)
    if m:
        raise ValueError("chaîne de la copie incomplète ou changée : " + " ; ".join(m))
    ch_c = V.dossier(copie, sid, essai)
    t = V.temoins(ch_c)
    tri = V.lire(os.path.join(ch_c, t["3-trier"][0]), ["id_version"])
    par_id = {V.norme(r["id_version"]): r for r in tri}
    voulues = list(par_id) if ids is None else [V.norme(i) for i in ids]
    hors = [i for i in voulues if i not in par_id]
    if hors:
        raise ValueError("version(s) absente(s) du tri ③ de la chaîne : %s" % ", ".join(hors))
    # E4-TOUTES (lot M) : l'envoi au juge est EXACTEMENT la liste triée, ni plus ni moins
    ecart = envoi_qui_n_est_pas_le_tri(voulues, list(par_id))
    if ecart:
        raise ValueError(ecart)
    if not voulues:
        raise ValueError("aucune version retenue par le tri ③ : rien à envoyer au juge")
    # ② LES MORCEAUX TÉMOIGNÉS, D'UN SEUL DÉCOUPAGE
    morceaux, r_m = KR.morceaux_temoignes(ch_c)
    if morceaux is None:
        raise ValueError("morceaux des séries : %s" % r_m)
    mele = V.decoupage_mele(ch_c, len(morceaux))
    if mele:
        raise ValueError("tranches de deux découpages : " + " ; ".join(mele))
    # ③ LES MORCEAUX REFONT L'ASSEMBLAGE, À L'OCTET
    f_s = C.chemin_des_series_a_cote(os.path.join(ch_c, t["2-assembler"][0]))
    if not os.path.isfile(f_s):
        raise ValueError("séries quotidiennes de l'assemblage absentes (%s) : k par ressemblance incalculable"
                         % os.path.relpath(f_s, copie))
    lignes, r_l = KR.releve_des_morceaux(copie, ch_c)
    if lignes is None:
        raise ValueError("morceaux des séries : %s" % r_l)
    h = hashlib.sha256()
    with open(f_s, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    if lignes[0]["sha256_reuni"] != h.hexdigest():
        raise ValueError("les morceaux ne refont pas l'assemblage : sha256 du flux réuni %s, de l'assemblé %s"
                         % (lignes[0]["sha256_reuni"][:16], h.hexdigest()[:16]))
    # ④ AUCUN MORCEAU À LA LIMITE DE GITHUB — avant toute écriture
    gros = [(l["fichier"], int(l["octets"])) for l in lignes if int(l["octets"]) >= C.TAILLE_MAXIMALE_D_UN_FICHIER_POSE]
    if gros:
        raise ValueError("morceau(x) de séries de %s octets ou plus (TAILLE_MAXIMALE_D_UN_FICHIER_POSE) : %s"
                         % (C.TAILLE_MAXIMALE_D_UN_FICHIER_POSE, gros))
    # ⑤ LA CHAÎNE, SANS L'ASSEMBLÉ
    ch_d = V.dossier(depot, sid, essai)
    if os.path.isdir(ch_d):
        if not memes_arbres(ch_c, ch_d):
            raise ValueError("le dépôt porte déjà une chaîne %s différente : elle ne se remplace pas en silence"
                             % os.path.relpath(ch_d, depot))
    else:
        for x in fichiers_de_la_chaine_a_poser(ch_c):
            os.makedirs(os.path.dirname(os.path.join(ch_d, x)), exist_ok=True)
            shutil.copy2(os.path.join(ch_c, x), os.path.join(ch_d, x))
    # ⑥ LES FICHES MARQUÉES
    for i in voulues:
        EN.ajouter_la_fiche(depot, sid, essai, par_id[i])
    ids_versions = [par_id[i]["id_version"] for i in voulues]
    # ⑦ UN RELEVÉ, POSÉ SOUS CHAQUE VERSION
    series = KR.ecrire_le_releve_des_morceaux(depot, ch_d, ids_versions)
    # ⑧ LES DÉCLARATIONS
    return {"chaine": os.path.relpath(ch_d, depot), "versions": ids_versions, "series": series,
            "declarations": DLV.declarer_les_versions(depot, ids_versions)}


def main(argv):
    """Rend le code de sortie de la ligne de commande.
    ① RÔLE — Préparer J1PREP.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` : [programme, copie, dépôt,
    STRATÉGIE, ESSAI, id…].
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
    [rend: 1]
    ⑥ TRAITEMENT —
    `preparer`, relevé affiché ; refus → 1 avec le motif.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — —.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — celui de `preparer`.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    if len(argv) < 5:
        print(__doc__.split("① RÔLE")[0])
        return 2
    try:
        r = preparer(argv[1], argv[2], argv[3], argv[4], argv[5:] or None)
    except (ValueError, OSError, V.Impossible) as e:
        print("REFUS : %s: %s" % (type(e).__name__, e))
        return 1
    print("J1PREP POSÉ : chaîne %s · %d version(s) · relevés des séries %d · déclarations %s"
          % (r["chaine"], len(r["versions"]), len(r["series"]), r["declarations"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
