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
  · la chaîne : `<dépôt>/CHAINE_<STRATÉGIE>_<ESSAI>/` entière (journal et fichiers témoignés : la porte lit le réglage
    « quand jouer » dans la combinatoire ① et la confronte à son témoin, `VERIFIER_LA_CHAINE.quand_jouer_de_la_chaine`) ;
  · la fiche MARQUÉE de chaque version : au registre `C.REGISTRE_DES_STRATEGIES`, écrite par LA fonction de
    l'enchaîneur (`ENCHAINER_LA_MOULINETTE.ajouter_la_fiche`, R-708) ;
  · les séries quotidiennes : `C.SERIES_DES_VERSIONS_ENVOYEES` de chaque version, copie octet pour octet des séries
    de l'assemblage (`C.chemin_des_series_a_cote`), comme l'étape juger de l'enchaîneur ; k par ressemblance les lit ;
  · la déclaration de chaque version : `C.DECLARATIONS_DATEES`, par `DECLARER_LES_VERSIONS` (T1, A-1199).

① RÔLE — `preparer` : poser dans un dépôt, depuis la copie de la moulinette, tout ce que le juge lira sur main.
② CONTEXTE D'APPEL — À la main, après M1 rassemblé, assemblé et trié, dans un worktree de la branche de livraison ;
  la répétition générale (tests/REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-2026.py). Ligne de commande :
  `python3 -B programmes/PREPARER_J1PREP.py <copie de la moulinette> <dépôt> <STRATÉGIE> <ESSAI> [<id_version> …]`.
③ ENTRÉE — Voir `preparer`.
④ CONDITIONS D'ENTRÉE — La chaîne de la copie a ses témoins ⓪ à ③ intacts (`VERIFIER_LA_CHAINE.motifs`, exigées 4) ;
  le registre du dépôt porte la fiche mère ; le fichier des déclarations du dépôt porte sa déclaration.
⑤ SORTIE — Ligne de commande : 0 posé · 1 refus (chaîne incomplète ou changée, version hors du tri, chaîne déjà
  présente et différente, déclaration refusée) · 2 usage faux.
⑥ TRAITEMENT — Définir les fonctions ; en ligne de commande, `main`.
⑦ UNITÉ — Des fichiers.
⑧ POURQUOI — Voir le sens en tête.
⑨ CE QUI CLOCHE — ① LA TAILLE : les séries de l'assemblage sont recopiées ENTIÈRES sous chaque version (comme
  l'enchaîneur le fait) ; mesuré au plan M1 : environ 14,6 Ko par version jouée, soit environ 46 Mo pour 3 150 versions,
  recopiés autant de fois que de versions envoyées au juge. Pour une vraie stratégie, la taille sur main est une
  question pour Jean-Luc (BACKLOG), pas tranchée ici. ② La chaîne entière part sur main (tranches comprises) : la
  porte ne lit que le journal et la combinatoire ①, mais le journal témoigne de tous les fichiers ; n'en porter
  qu'une partie ferait un journal qui ment. ③ Aucun contrôle que le dépôt est à la pointe d'origin/main : c'est la
  porte qui l'exige, au jugement.
⑩ EFFET — Écrit dans le dépôt (dossier de la chaîne, registre, séries, déclarations) ; ne lance ni git ni réseau.
⑪ TERMINAISON — Rend la main.
"""
import filecmp
import os
import shutil
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import DECLARER_LES_VERSIONS as DLV  # noqa: E402  T1 (A-1199)
import ENCHAINER_LA_MOULINETTE as EN  # noqa: E402  LA fonction qui écrit la fiche marquée (R-708)
import VERIFIER_LA_CHAINE as V  # noqa: E402  la garde de la chaîne et le lieu de son dossier


def memes_arbres(a, b):
    """Dit si deux dossiers portent les mêmes fichiers aux mêmes octets.
    ① RÔLE — refuser d'écraser une chaîne différente. ② CONTEXTE D'APPEL — `preparer`. ③ ENTRÉE — deux dossiers.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen. [rend: 1] ⑥ TRAITEMENT — listes relatives égales, puis
    chaque fichier comparé octet pour octet (`filecmp.cmp`, shallow=False). ⑦ UNITÉ — —. ⑧ POURQUOI — une chaîne déjà
    livrée ne se remplace pas en silence. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    def liste(r):
        """Rend les chemins relatifs des fichiers sous `r`.
        ① RÔLE — lister un arbre. ② CONTEXTE D'APPEL — `memes_arbres`. ③ ENTRÉE — un dossier. ④ CONDITIONS D'ENTRÉE — —.
        ⑤ SORTIE — UNE valeur : la liste triée des chemins relatifs. [rend: 1] ⑥ TRAITEMENT — os.walk. ⑦ UNITÉ — —.
        ⑧ POURQUOI — comparer deux arbres par leurs noms d'abord. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        return sorted(os.path.relpath(os.path.join(d, f), r) for d, _s, fs in os.walk(r) for f in fs)
    la, lb = liste(a), liste(b)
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
    """Pose dans `depot` la chaîne, les fiches marquées, les séries et les déclarations des versions envoyées au juge.

    ① RÔLE — La livraison J1PREP, sans le commit (A-1200).
    ② CONTEXTE D'APPEL — `main` ; la répétition générale.
    ③ ENTRÉE — `copie` : la racine de la moulinette (sans .git ; exemple du plan M1 : /dev/shm/m1c) · `depot` : le
      dépôt où poser (un worktree de la branche de livraison) · `sid`, `essai` : la mère et l'essai (exemple :
      IND-001-RETEST, E01) · `ids` : les versions envoyées au juge, ou None pour TOUTES les versions retenues par le tri
      (R-505 v2, étape 4 : « TOUTES les versions qui y gagnent nettement » ; A-1199) ; depuis le lot M (E4-TOUTES), une
      liste donnée doit être EXACTEMENT celle du tri (`envoi_qui_n_est_pas_le_tri`), sinon ValueError.
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — UNE valeur : un dictionnaire {chaine : chemin relatif, versions : [ids], series : [chemins relatifs],
      declarations : relevé de `DECLARER_LES_VERSIONS.declarer_les_versions`}.
      [rend: 1]
    ⑥ TRAITEMENT — ① garde de la chaîne de la copie (`V.motifs`, exigées 4 : ⓪ ① ② ③ témoignés, intacts) ; un motif →
      ValueError · ② les lignes du tri ; une version demandée absente du tri → ValueError ; aucune version → ValueError
      · ③ le dossier de la chaîne copié vers `V.dossier(depot, …)` ; s'il existe déjà : identique → gardé, différent →
      ValueError · ④ chaque fiche marquée par `EN.ajouter_la_fiche(depot, …)` · ⑤ les séries de l'assemblage
      (`C.chemin_des_series_a_cote` du fichier témoigné « 2-assembler », lu DANS LE DÉPÔT) recopiées à
      `C.SERIES_DES_VERSIONS_ENVOYEES` de chaque version ; absentes → ValueError · ⑥ `DLV.declarer_les_versions`.
    ⑦ UNITÉ — Des fichiers.
    ⑧ POURQUOI — Voir le sens en tête ; ① parce qu'une chaîne changée après son témoin ferait juger une autre stratégie
      sous le même identifiant (JQ-2).
    ⑨ CE QUI CLOCHE — Voir l'en-tête ; et : les étapes ③ à ⑥ ne sont pas atomiques — un refus à ⑥ laisse la chaîne, les
      fiches et les séries posées dans le dépôt (il n'est pas commité : `git checkout .` et `git clean` l'effacent).
    ⑩ EFFET — Écrit dans le dépôt.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (refus), V.Impossible, OSError.
      [sort: non]
    """
    copie, depot = os.path.abspath(copie), os.path.abspath(depot)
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
    ch_d = V.dossier(depot, sid, essai)
    if os.path.isdir(ch_d):
        if not memes_arbres(ch_c, ch_d):
            raise ValueError("le dépôt porte déjà une chaîne %s différente : elle ne se remplace pas en silence"
                             % os.path.relpath(ch_d, depot))
    else:
        shutil.copytree(ch_c, ch_d)
    f_s = C.chemin_des_series_a_cote(os.path.join(ch_d, V.temoins(ch_d)["2-assembler"][0]))
    if not os.path.isfile(f_s):
        raise ValueError("séries quotidiennes de l'assemblage absentes (%s) : k par ressemblance incalculable"
                         % os.path.relpath(f_s, depot))
    series = []
    for i in voulues:
        EN.ajouter_la_fiche(depot, sid, essai, par_id[i])
        f_j = os.path.join(depot, C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=par_id[i]["id_version"]))
        os.makedirs(os.path.dirname(f_j), exist_ok=True)
        shutil.copyfile(f_s, f_j)
        series.append(os.path.relpath(f_j, depot))
    ids_versions = [par_id[i]["id_version"] for i in voulues]
    return {"chaine": os.path.relpath(ch_d, depot), "versions": ids_versions, "series": series,
            "declarations": DLV.declarer_les_versions(depot, ids_versions)}


def main(argv):
    """Rend le code de sortie de la ligne de commande.
    ① RÔLE — Préparer J1PREP. ② CONTEXTE D'APPEL — `__main__`. ③ ENTRÉE — `argv` : [programme, copie, dépôt,
    STRATÉGIE, ESSAI, id…]. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT —
    `preparer`, relevé affiché ; refus → 1 avec le motif. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — celui de `preparer`. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    if len(argv) < 5:
        print(__doc__.split("① RÔLE")[0])
        return 2
    try:
        r = preparer(argv[1], argv[2], argv[3], argv[4], argv[5:] or None)
    except (ValueError, OSError, V.Impossible) as e:
        print("REFUS : %s: %s" % (type(e).__name__, e))
        return 1
    print("J1PREP POSÉ : chaîne %s · %d version(s) · séries %d · déclarations %s"
          % (r["chaine"], len(r["versions"]), len(r["series"]), r["declarations"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
