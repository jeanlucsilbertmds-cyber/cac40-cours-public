#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FAIRE_LA_FICHE_COMPLETE.py — Mer 23-12-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. Donner à Jean-Luc, à CHAQUE verdict et même quand « aucune version n'est retenue », la fiche de la
stratégie : son taux de réussite, le nombre de jours qu'il lui faut pour atteindre l'objectif, et les autres indicateurs
décidés le 14-11-2026 (A-788). Demande de Jean-Luc du 23-12-2026 à 19h10 (complément d'A-787) : « quand tu me dis […] il
n'y en a aucune que j'ai retenue, j'aimerais bien avoir les éléments de ces 2 stratégies ». Avant ce programme, le
circuit n'écrivait que le nombre d'opérations, la réussite et le gain, et n'affichait rien quand rien n'était retenu.
COMMENT : après le tri, ce programme choisit par une règle fixe une poignée de versions, les fait REJOUER par
programmes/JOUER_LES_VERSIONS.py, et mesure leurs opérations. Le format des résultats ne change pas : les 8 550 résultats
déjà rangés au carnet restent lisibles, et les tranches jouées sur GitHub ne s'alourdissent pas.
LES ANNÉES D'EXAMEN RESTENT FERMÉES (R-505) : seules les années de réglage (les 70 % les plus anciens) sont lues.

USAGE
    python3 -B programmes/FAIRE_LA_FICHE_COMPLETE.py <racine> <dossier de chaîne> [--sortie=<dossier>]
        [--versions=<id>,<id>] | --aucune-operation
    exemple : python3 -B programmes/FAIRE_LA_FICHE_COMPLETE.py . /home/claude/c35run/CHAINE_FORCE-REL-252_E01
        --sortie=/dev/shm/x --versions=FORCE-REL-252-E01-0862
    --sortie : où écrire (par défaut, le dossier de la chaîne) ; --versions : ces versions-là au lieu de la règle ; la
    fiche s'appelle alors DEMANDE_FICHE_… : elle ne remplace jamais la fiche officielle et le carnet la refuse ;
    --aucune-operation : la stratégie n'a rien acheté, la fiche le dit et rien n'est rejoué.

① RÔLE — Écrire la fiche d'une stratégie jouée : un texte court pour téléphone, et le tableau de tous les chiffres.
② CONTEXTE D'APPEL — programmes/LANCER_UNE_STRATEGIE.py (`faire_la_fiche`), après le tri et le rangement au carnet. À la
  main, pour une chaîne jouée avant le 23-12-2026. Éprouvé par tests/EPREUVES_DE_LA_FICHE_COMPLETE_Mer_23-12-2026.py.
③ ENTRÉE — `<racine>` : la copie du dépôt qui porte CE programme ; `<dossier de chaîne>` : un dossier CHAINE_<S>_<E>.
④ CONDITIONS D'ENTRÉE — Les étapes « 1-decliner », « 2-assembler » et « 3-trier » ont leur témoin au journal, et les
  fichiers sont ceux des témoins (sous --aucune-operation : « 1-decliner » seulement).
⑤ SORTIE — UNE valeur, le code : 0 la fiche est écrite · 1 une version rejouée ne retrouve pas la ligne du tableau des
  résultats · 2 la fiche n'a pas pu être faite (R-734). Fichiers : FICHE_<S>_<E>.txt et FICHE_<S>_<E>.csv (colonnes
  CONTRATS_DES_FICHIERS.FICHE_COMPLETE). Aucun des deux n'est écrit si le code n'est pas 0.
⑥ TRAITEMENT — ① lire la chaîne · ② choisir les versions (`choisir`) · ③ rejouer chacune et couper à la frontière 70/30
  AVANT tout indicateur (`rejouer`, `operations_de_reglage`) · ④ confronter au tableau des résultats (`confronter`) ·
  ⑤ mesurer dans les deux comptabilités (`mesurer`) · ⑥ écrire le tableau et le texte.
⑦ UNITÉ — euros pour 100 000 € simulés par opération ; pourcents ; jours de BOURSE pour l'objectif et la garde, jours
  CALENDAIRES pour les creux et le temps entre deux gains.
⑧ POURQUOI — A-787, A-788. Trois formes comparées : des colonnes de plus dans RESULTATS_DES_VERSIONS (le tri et
  l'assemblage refuseraient tous les anciens résultats, et une tranche de 50 versions, prévue à 5 966 s pour 6 000,
  déborderait) ; un second fichier écrit par chaque tranche (il faudrait changer le jeu, le transport et l'assemblage) ;
  un rejeu au centre après le tri (rien de tout cela ne change) : c'est la forme retenue. LES AUTRES CHOIX, une ligne
  chacun ; ce qui a été écarté, ce qu'on perd et quand rouvrir : BACKLOG_DECISIONS.md, « A-787 · DOSSIER ».
  · mesure du choix : réussite au-dessus de 55 % (borne basse de Wilson), puis le plus fort gain par an, parce que
    Jean-Luc l'a décidé pour les classer toutes (A-793, A-794, 14-11-2026) ;
  · stop, durée limitée et 100 opérations exigés : sans stop ni durée, plus de 90 % de réussite ne prouvent rien ; choisis
    par le Chat, non décidés ;
  · l'origine toujours montrée : c'est l'idée telle qu'écrite, la seule version que personne n'a choisie après coup ;
  · trois retenues au plus : une minute de rejeu chacune, et le tri peut en retenir des centaines ; choisi par le Chat ;
  · deux comparaisons : `operations_de_reglage` prouve que la coupe est celle du circuit, `confronter` que la version est
    celle du tableau ; un code changé passe la première et échoue à la seconde ;
  · faite avant le juge, imprimée après : le juge ajoute des lignes au registre que le rejeu relit ; et le verdict se lit
    en premier ;
  · délai de 1 800 s : quatre versions à 83 s au plus (165 s mesurées pour deux) font 330 s ; cinq fois plus, par marge ;
  · médiane et 9 sur 10 : quelques opérations très longues tirent la moyenne ; ces deux rangs disent le cas courant et le cas lent ;
  · point mort constaté, pas celui du juge : le juge suppose que tout sort à l'objectif ou au stop, or 44 opérations sur 100
    de la 0862 sortent par la durée ;
  · deux fonctions remplacées au vol : faire rendre ses opérations au jeu changerait l'empreinte de son code, et le carnet
    ne reconnaîtrait plus les 8 550 résultats rangés ;
  · jours de bourse pour l'objectif et la garde, comme la durée maximale d'une version ; jours de calendrier pour les creux
    et les gains, parce que c'est l'attente vécue ;
  · années de réglage seulement : les années d'examen ne se regardent qu'une fois (R-505) ;
  · deux comptabilités : tous les signaux jugent l'idée, une seule position dit ce qu'on aurait vécu (A-191, A-910) ;
  · tirages : les 2 000 du juge pour le cas défavorable du gain ; un seul pour le creux « 1 fois sur 20 », non montré ;
  · rangée au carnet, dans le dossier du lancement : l'index garde ses colonnes, la version officielle n'est pas touchée ;
  · les résultats se rangent avant elle : son échec ne perd ni des heures de calcul ni le verdict ;
  · confrontée au tableau au centime : le 23-12-2026, une Stochastique jouée avant une correction a été refusée ainsi.
⑨ CE QUI CLOCHE — ① JOUER_LES_VERSIONS ne rend pas ses opérations : elles sont prises au passage en remplaçant, le temps
  du rejeu, deux de ses fonctions (`rejouer`). Si l'une change de nom, ce programme sort en 2 ; si elle change de sens,
  la confrontation au tableau le voit. ② Chaque version rejouée relit les cours et refait le calibrage : environ une
  minute. ③ La borne de Wilson suppose des opérations indépendantes ; des achats du même jour se ressemblent : elle est
  optimiste. ④ « Un jeton » est UN parcours parmi beaucoup : quand plusieurs signaux tombent le même jour, l'action la
  plus survendue est prise (R-207bis). ⑤ La limite de creux d'A-796 n'entre pas dans le choix (`choisir`, ⑨ ②).
⑩ EFFET — Écrit deux fichiers. Affiche.
⑪ TERMINAISON — Sort avec 0, 1 ou 2. Aucun réseau ; la durée est bornée par l'appelant. [sort: oui — code]
⑫ DÉFINITIONS
  une version : la stratégie avec un jeu de réglages (objectif, stop, durée, quand jouer)
  une opération : un achat simulé et sa revente
  jetons illimités : tous les signaux sont joués ; un jeton : une seule position à la fois
  la frontière 70/30 : le jour où commencent les années d'examen
  la bande : les séances retirées juste avant la frontière, pour qu'aucune position ne soit à cheval ; jamais lues ici
  le tri : TRIER_LES_VARIANTES.py, qui garde les versions dignes de l'examen, sur les années de réglage
  le juge : JUGE_DES_STRATEGIES.py et sa porte JUGER_UNE_FICHE.py, qui décident sur les années d'examen, une seule fois
  R-207bis : la règle qui, entre plusieurs signaux du même jour, prend l'action la plus survendue (le CCI le plus bas)
"""
import csv
import os
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import COMMUN  # noqa: E402  comment « sans stop » et « aucune » durée s'écrivent (R-708)
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import VERIFIER_LA_CHAINE as V  # noqa: E402  le journal et les témoins (R-708)

ORIGINE, RETENUE, MOINS_MAUVAISE, DEMANDEE = "ORIGINE", "RETENUE", "MOINS MAUVAISE", "DEMANDÉE"
# LES SEULES colonnes de résultats que `choisir` lit : toutes de la partie de réglage (R-505).
COLONNES_DU_CHOIX = ("operations_70", "gain_net_euros_70", "reussite_pourcents_exacte_70")
MOIS = ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre",
        "décembre")


class Ecart(Exception):
    """Une version rejouée n'est pas celle du tableau des résultats.

    ① RÔLE — Distinguer ce refus (code 1) d'un empêchement (V.Impossible, code 2).
    ② CONTEXTE D'APPEL — Levée par `confronter` ; attrapée par `main`.
    ③ ENTRÉE — Une phrase.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une fiche qui ne décrit pas la version jugée tromperait sans bruit.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
      [sort: non]
    """


class _Pris(BaseException):
    """Les opérations sont prises : le jeu s'arrête avant ses tirages au sort et avant toute écriture.

    ① RÔLE — Sortir de `JOUER_LES_VERSIONS.main` au bon moment.
    ② CONTEXTE D'APPEL — Levée et attrapée dans `rejouer`.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — BaseException : aucun « except Exception » du jeu ne peut l'avaler ; son fichier provisoire est effacé
      par son propre « except BaseException ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
      [sort: non]
    """


def lire_la_chaine(ch, vide=False):
    """Rend ce que la fiche lit d'une chaîne jouée, chaque fichier confronté à son témoin.

    ① RÔLE — La seule lecture de la chaîne.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `vide` : vrai si la stratégie n'a produit aucune opération.
    ④ CONDITIONS D'ENTRÉE — Les témoins de l'en-tête, ④.
    ⑤ SORTIE — UNE valeur : un dictionnaire — `sid`, `essai`, `combinatoire` (chemin), `versions` (ses lignes par
      identifiant) et, sauf `vide`, `resultats` (lignes par identifiant), `retenues` (identifiants, dans l'ordre du tri),
      `empreinte` (sha256 des résultats).
      [rend: 1]
    ⑥ TRAITEMENT — lire les témoins ; refaire l'empreinte de chaque fichier ; lire.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un fichier changé après son témoin donnerait la fiche d'autres résultats que ceux du carnet.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    t, chemins = V.temoins(ch), {}
    for etape in ("1-decliner",) if vide else ("1-decliner", "2-assembler", "3-trier"):
        if etape not in t:
            raise V.Impossible("fiche : étape %s absente du journal de %s" % (etape, ch))
        chemins[etape] = os.path.join(ch, t[etape][0])
        if not os.path.isfile(chemins[etape]) or V.sha(chemins[etape]) != t[etape][1]:
            raise V.Impossible("fiche : %s absent, ou changé depuis son témoin" % chemins[etape])
    f = chemins["1-decliner"]
    sid, essai = os.path.basename(f)[len("COMBINATOIRE_"):-len(".csv")].rsplit("_", 1)
    lue = {"sid": sid, "essai": essai, "combinatoire": f, "versions": {l["id_version"]: l for l in V.lire(f)}}
    if not vide:
        lue.update(resultats={l["id_version"]: l for l in V.lire(chemins["2-assembler"], list(C.RESULTATS_DES_VERSIONS))},
                   retenues=[l["id_version"] for l in V.lire(chemins["3-trier"], ["id_version"])],
                   empreinte=t["2-assembler"][1])
    return lue


def choisir(versions, resultats, retenues):
    """Rend les versions à montrer, par une règle fixée d'avance qui ne lit que les années de réglage.

    ① RÔLE — Que personne ne choisisse à la main la version montrée.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `versions` : les réglages par identifiant (combinatoire) ; `resultats` : les lignes de résultats par
      identifiant ; `retenues` : les identifiants retenus par le tri.
    ④ CONDITIONS D'ENTRÉE — Une version, et une seule, est marquée identique à la fiche d'origine.
    ⑤ SORTIE — DEUX valeurs : la liste des couples (identifiant, rôles) ; le nombre de versions parmi lesquelles la moins
      mauvaise a été prise (None s'il y a des retenues).
      [rend: 2]
    ⑥ TRAITEMENT — ① la version d'origine, toujours · ② s'il y a des retenues : les C.FICHE_RETENUES_MONTREES premières dans l'ordre
      A-793 · ③ sinon la moins mauvaise : la première, dans le même ordre, parmi les versions qui ont un stop, une durée
      limitée et au moins C.FICHE_OPERATIONS_AU_MOINS opérations. L'ORDRE A-793 : d'abord celles dont la réussite passe
      le plancher (borne basse de Wilson, C.FICHE_PLANCHER_DE_REUSSITE_PCT), puis le plus fort gain ; aucune ne passe →
      le plus fort gain, et la fiche le dit. À égalité, le plus petit identifiant.
    ⑦ UNITÉ — pourcents ; euros sur toute la période, la même pour toutes : l'ordre est celui du gain par an.
    ⑧ POURQUOI — Sans stop ni durée limitée, une version affiche plus de 90 % de réussite parce qu'elle attend aussi
      longtemps qu'il faut : ce chiffre trompe (A-787). La mesure est celle de Jean-Luc, 14-11-2026 à 19h16 : « des
      limites (réussite, creux), puis le meilleur gain par an » (A-793), qui vaut pour les classer toutes. Le tri peut retenir des centaines de versions : trois suffisent, le nombre est écrit.
    ⑨ CE QUI CLOCHE — ① La seconde version est choisie APRÈS COUP : elle est flattée, et la fiche le dit. ② La limite de
      creux d'A-796 (20 000 €, en un jeton) ne s'applique pas : le tableau des résultats ne porte ni le creux ni la
      comptabilité en un jeton, et le gain lu est celui de tous les signaux.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    origine = [i for i, v in versions.items() if (v.get("version_de_la_fiche") or "").strip()]
    if len(origine) != 1:   # l'origine est toujours montrée : c'est l'idée telle qu'elle a été écrite, choisie avant tout
        raise V.Impossible("fiche : %d version(s) marquée(s) identiques à la fiche d'origine" % len(origine))
    import MODULE_JUGEMENT as MJ
    lus = {i: tuple(float(l[c] or 0) for c in COLONNES_DU_CHOIX) for i, l in resultats.items()}
    sous = {i: MJ.wilson_bas(int(n), taux) < C.FICHE_PLANCHER_DE_REUSSITE_PCT for i, (n, _g, taux) in lus.items() if n}
    ordre = lambda ids: sorted((i for i in ids if i in sous), key=lambda i: (sous[i], -lus[i][1], i))
    if retenues:
        role, parmi, prises = RETENUE, None, ordre(retenues)[:C.FICHE_RETENUES_MONTREES]
    else:
        admises = [i for i, v in versions.items() if i in lus and lus[i][0] >= C.FICHE_OPERATIONS_AU_MOINS
                   and not COMMUN.est_le_mot_du_stop_aucun(v["sl"])
                   and COMMUN.lire_horizon_ou_aucune(v["horizon"]) is not COMMUN.HORIZON_AUCUNE]
        role, parmi, prises = MOINS_MAUVAISE, len(admises), ordre(admises)[:1]
    roles = {origine[0]: [ORIGINE]}
    for i in prises:
        roles.setdefault(i, []).append(role)
    return list(roles.items()), parmi


def operations_de_reglage(partie, mj, ops, seances, horizon, frontiere):
    """Rend les seules opérations des années de réglage : LA COUPE, avant tout indicateur.

    ① RÔLE — Que rien des années d'examen n'entre dans la fiche (R-505).
    ② CONTEXTE D'APPEL — `rejouer`, une fois par version.
    ③ ENTRÉE — `partie` : la fonction `partie_de_reglage` de JOUER_LES_VERSIONS ; `mj` : le module de jugement ; `ops` :
      les opérations jouées ; `seances` : le calendrier de la fiche ; `horizon` ; `frontiere` : la date où commencent
      les années d'examen.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des opérations gardées, au gain qui juge (frais, taxe et glissement payés).
      [rend: 1]
    ⑥ TRAITEMENT — ① `partie` refuse déjà toute opération achetée dans la bande ou après la frontière · ② `coupure_70_30`,
      la seule coupe du circuit, rend les opérations gardées ; elle retire celles revendues à la frontière ou après ·
      ③ compte et total confrontés au résumé du circuit.
    ⑦ UNITÉ — euros.
    ⑧ POURQUOI — R-505 ; R-708 : la coupe n'est pas réécrite ici.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ; lève ValueError si une opération est dans les années d'examen, ou si le résumé diffère.
      [sort: non]
    """
    resume = partie(mj, ops, seances, horizon, frontiere)[1] or {"n": 0}
    gardees = mj.coupure_70_30(mj.operations_au_gain_juge(ops), seances, horizon=horizon, frontiere=frontiere,
                               rendre_les_operations=True)["operations_70"]
    if len(gardees) != resume["n"] or abs(sum(o["net"] for o in gardees) - resume.get("net", 0.0)) > 0.01:
        raise ValueError("fiche : %d opérations gardées, le circuit en compte %d" % (len(gardees), resume["n"]))
    return gardees


def rejouer(JV, racine, combinatoire, cours_joues, idv, travail):
    """Rejoue UNE version par le programme du circuit et rend ses opérations des années de réglage.

    ① RÔLE — Obtenir les opérations sans réécrire le jeu (R-708).
    ② CONTEXTE D'APPEL — `main`, une fois par version montrée.
    ③ ENTRÉE — `JV` : le module JOUER_LES_VERSIONS ; `racine` ; `combinatoire` : le chemin du tableau des versions ;
      `cours_joues` : la colonne de ce nom, par exemple « temoins/TEMOIN_VINGT_ANS_….csv » ; `idv` : la version ;
      `travail` : un dossier où rien ne sera écrit.
    ④ CONDITIONS D'ENTRÉE — La version est dans la combinatoire.
    ⑤ SORTIE — UNE valeur : un dictionnaire — `ops`, `cours` (coupés avant la bande), `seances` (jusqu'à la dernière lue),
      `derniere`, `frontiere`, `MJ`.
      [rend: 1]
    ⑥ TRAITEMENT — ① remplacer deux fonctions de JV : `cours_coupes_a`, pour garder les cours coupés, et
      `partie_de_reglage`, pour prendre les opérations par `operations_de_reglage` puis arrêter le jeu · ② lancer
      `JV.main` sur la seule tranche de cette version · ③ remettre les fonctions et la ligne de commande.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le jeu s'arrête avant ses tirages au sort, qui prennent l'essentiel du temps d'une version.
    ⑨ CE QUI CLOCHE — ⑨ ① de l'en-tête.
    ⑩ EFFET — Affiche ce qu'affiche le jeu. Le jeu ajoute une ligne à rapports/FICHES_MISES_A_PART.csv de la racine s'il
      refuse la stratégie, ce qu'il aurait déjà fait au premier jeu.
    ⑪ TERMINAISON — Rend la main ; lève V.Impossible si le jeu finit sans passer par la coupe, et ce que lève le jeu.
      [sort: non]
    """
    pris, avant, ligne = {}, (JV.cours_coupes_a, JV.partie_de_reglage), sys.argv
    ids = [l["id_version"] for l in V.lire(combinatoire, ["id_version"])]

    def cours_coupes(cours, derniere):
        """Garde au passage les cours coupés par le circuit.

        ① RÔLE — Donner à la fiche les cours mêmes du jeu, déjà coupés avant la bande.
        ② CONTEXTE D'APPEL — `JOUER_LES_VERSIONS.main`, à la place de `cours_coupes_a`.
        ③ ENTRÉE — `cours` : les séries lues ; `derniere` : la dernière séance permise.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : celle de `cours_coupes_a`.
          [rend: 1]
        ⑥ TRAITEMENT — appeler la vraie fonction, noter son résultat, le rendre.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Remplit `pris`.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        pris.update(cours=avant[0](cours, derniere), derniere=derniere)
        return pris["cours"]

    def partie(mj, ops, seances, horizon, frontiere):
        """Prend les opérations, coupées, et arrête le jeu.

        ① RÔLE — Le point où le jeu a fini de jouer la version et n'a encore rien écrit.
        ② CONTEXTE D'APPEL — `JOUER_LES_VERSIONS.main`, à la place de `partie_de_reglage`.
        ③ ENTRÉE — Les cinq arguments de la vraie fonction : `mj`, `ops`, `seances`, `horizon`, `frontiere`.
        ④ CONDITIONS D'ENTRÉE — `cours_coupes` a été appelée.
        ⑤ SORTIE — —
          [rend: rien]
        ⑥ TRAITEMENT — `operations_de_reglage`, puis lever _Pris.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Remplit `pris`.
        ⑪ TERMINAISON — Ne rend jamais la main : lève _Pris, ou ValueError si la coupe refuse.
          [sort: oui]
        """
        pris.update(ops=operations_de_reglage(avant[1], mj, ops, seances, horizon, frontiere), MJ=mj, frontiere=frontiere,
                    seances=sorted(d for d in seances if d <= pris["derniere"]))
        raise _Pris

    JV.cours_coupes_a, JV.partie_de_reglage = cours_coupes, partie
    sys.argv = ["JOUER_LES_VERSIONS.py", racine, combinatoire, os.path.join(travail, "JAMAIS_ECRIT_%s.csv" % idv),
                JV.OPTION_COURS + cours_joues, "%s%d/%d" % (JV.OPTION_TRANCHE, ids.index(idv), len(ids))]
    try:
        code = JV.main()
    except _Pris:
        return pris
    finally:
        (JV.cours_coupes_a, JV.partie_de_reglage), sys.argv = avant, ligne
    raise V.Impossible("fiche : le jeu de %s a rendu %r sans donner ses opérations" % (idv, code))


def confronter(idv, ops, ligne):
    """Vérifie que la version rejouée est bien celle du tableau des résultats.

    ① RÔLE — Le calibrage de chaque fiche, à chaque fois.
    ② CONTEXTE D'APPEL — `main`, avant toute mesure.
    ③ ENTRÉE — `idv` ; `ops` : les opérations gardées ; `ligne` : sa ligne de résultats.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — opérations, réussite et gain écrits comme JOUER les écrit, comparés texte à texte.
    ⑦ UNITÉ — pourcents à six décimales ; euros au centime.
    ⑧ POURQUOI — Un code ou des données changés depuis le jeu donneraient une autre version sous le même nom.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ou lève Ecart.
      [sort: non]
    """
    n = len(ops)
    lu = (str(n), "%.6f" % (100.0 * sum(o["net"] > 0 for o in ops) / n) if n else "",
          "%.2f" % sum(o["net"] for o in ops) if n else "0.00")
    ecrit = tuple(ligne[c] for c in ("operations_70", "reussite_pourcents_exacte_70", "gain_net_euros_70"))
    if lu != ecrit:
        raise Ecart("%s rejouée donne %s opérations, %s %% et %s € ; le tableau des résultats dit %s, %s %% et %s € — code "
                    "ou données changés depuis le jeu ?" % ((idv,) + lu + ecrit))


def en_un_jeton(ops, cours, seances, racine):
    """Rend les opérations qu'une seule position à la fois aurait prises, et le nombre de signaux écartés sans CCI.

    ① RÔLE — La seconde comptabilité (R-604).
    ② CONTEXTE D'APPEL — `main`, une fois par version.
    ③ ENTRÉE — `ops` : les opérations gardées ; `cours` : les cours coupés, par valeur ; `seances` ; `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des opérations prises ; un nombre.
      [rend: 2]
    ⑥ TRAITEMENT — ① le CCI de chaque signal, par la fonction du module C5 · ② `prendre_en_un_jeton`, dans l'ordre
      R-207bis (le même jour, l'action la plus survendue) · ③ un signal sans CCI est écarté et compté (R-505 ①).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les opérations du jeu ne portent pas leur CCI.
    ⑨ CE QUI CLOCHE — ⑨ ④ de l'en-tête.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    import MODULE_PARCOURS_A_UN_JETON as UJ
    J = UJ.MLI.charger_les_briques(racine)["JS"]
    module = J.charger_module(J.trouver(racine, "MODULE_C5_ETENDU_10"), "c5_cci")
    cle, cci, avec = {J.cle_valeur(k): k for k in cours}, {}, []
    for o in ops:
        k = o["valeur"] if o["valeur"] in cours else cle[J.cle_valeur(o["valeur"])]
        if k not in cci:
            cci[k] = dict(zip([b["date"] for b in cours[k]], module._c5e10_cci(cours[k])))
        if cci[k].get(o["date_signal"]) is not None:
            avec.append(dict(o, cci=cci[k][o["date_signal"]]))
    pris = UJ.prendre_en_un_jeton(avec, seances[0], UJ.ORDRE_R207BIS, racine)["pris"] if avec else []
    return pris, len(ops) - len(avec)


def sorties_et_durees(mj, ops, seances):
    """Rend comment et en combien de jours les opérations finissent.

    ① RÔLE — Les indicateurs que le dépôt ne calculait pas : le nombre de jours pour atteindre l'objectif, la durée de
      garde, la part des sorties par l'objectif, le stop et la durée (A-787 a), et le point mort constaté.
    ② CONTEXTE D'APPEL — `mesurer`.
    ③ ENTRÉE — `mj` : le module de jugement ; `ops` ; `seances` : le calendrier trié.
    ④ CONDITIONS D'ENTRÉE — Au moins une opération.
    ⑤ SORTIE — UNE valeur : un dictionnaire dont les clés sont des colonnes de C.FICHE_COMPLETE ; None pour une durée
      d'objectif quand aucune opération ne l'atteint.
      [rend: 1]
    ⑥ TRAITEMENT — ranger chaque opération par le début de son motif (TP, SL, HORIZON, sinon « autres ») ; sa durée par
      `MODULE_JUGEMENT.duree_observee`, ses rangs par `valeur_au_rang` ; le plus grand nombre de positions ouvertes le
      même jour, celles vendues ce jour-là comprises.
    ⑦ UNITÉ — jours de bourse après l'achat, 0 = le jour même ; pourcents.
    ⑧ POURQUOI — Sans la durée, un taux de réussite trompe (A-787).
    ⑨ CE QUI CLOCHE — `jours_pour_atteindre_l_objectif` ne compte que les opérations qui l'atteignent, avant la durée
      maximale : ce n'est pas le délai d'une opération quelconque. Une version à durée limitée vendue faute de cours
      (société disparue) porte le motif de la durée : elle n'est pas comptée « jamais vendue ».
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ; lève ValueError si une durée ne se mesure pas.
      [sort: non]
    """
    famille = lambda o: next((f for f in ("TP", "SL", "HORIZON") if str(o["motif"]).startswith(f)), "AUTRE")
    durees = [(famille(o), mj.duree_observee(o, None, seances)) for o in ops]
    if any(d is None for _f, d in durees):
        raise ValueError("fiche : durée non mesurable pour %d opération(s)" % sum(d is None for _f, d in durees))
    but, tous = sorted(d for f, d in durees if f == "TP"), sorted(d for _f, d in durees)
    part = lambda f: 100.0 * sum(g == f for g, _d in durees) / len(ops)
    ouvertes = maxi = 0
    for _jour, fin in sorted([(o["date_entree"], 0) for o in ops] + [(o["date_sortie"], 1) for o in ops]):
        ouvertes += -1 if fin else 1   # une position vendue compte encore ce jour-là : somme engagée au plus haut
        maxi = max(maxi, ouvertes)
    jamais = [o["net"] for o in ops if mj.est_non_terminee(o)]
    return {"positions_jamais_vendues": len(jamais), "gain_net_jamais_vendues_eur": sum(jamais), "sorties_objectif_pct": part("TP"), "sorties_stop_pct": part("SL"), "sorties_duree_pct": part("HORIZON"),
            "sorties_autres_pct": part("AUTRE") - 100.0 * len(jamais) / len(ops),
            C.jours_pour_atteindre_l_objectif: mj.valeur_au_rang(but, .5) if but else None,
            "jours_pour_atteindre_l_objectif_moyenne": sum(but) / len(but) if but else None,
            "jours_pour_atteindre_l_objectif_9_sur_10": mj.valeur_au_rang(but, .9) if but else None,
            "jours_de_garde": mj.valeur_au_rang(tous, .5), "jours_de_garde_moyenne": sum(tous) / len(tous),
            "positions_en_meme_temps": maxi}


def mesurer(mj, ops, comptabilite, periode, seances, racine):
    """Rend tous les indicateurs d'une liste d'opérations dans une comptabilité.

    ① RÔLE — Réunir `mesurer_les_indicateurs`, qui existe, et `sorties_et_durees`.
    ② CONTEXTE D'APPEL — `main`, deux fois par version.
    ③ ENTRÉE — `mj` ; `ops` ; `comptabilite` : C.UN_JETON ou C.JETONS_ILLIMITES ; `periode` : (première, dernière séance
      lue) ; `seances` ; `racine`.
    ④ CONDITIONS D'ENTRÉE — `ops` sort de `operations_de_reglage`.
    ⑤ SORTIE — UNE valeur : un dictionnaire de colonnes de C.FICHE_COMPLETE ; {operations : 0} sans opération.
      [rend: 1]
    ⑥ TRAITEMENT — ① `MESURER_LES_INDICATEURS.mesurer_les_indicateurs`, avec un seul tirage pour le creux « 1 fois sur
      20 », que la fiche ne montre pas · ② le plus profond des épisodes de creux · ③ le point mort constaté : la réussite
      qui donnerait zéro avec la gagnante et la perdante moyennes réelles · ④ `sorties_et_durees`.
    ⑦ UNITÉ — dans le nom des colonnes.
    ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — Jusqu'à 9,4 s mesurées pour 5 287 opérations, presque tout en tirages de la borne basse du gain.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ou lève ValueError.
      [sort: non]
    """
    import MESURER_LES_INDICATEURS as MI
    if not ops:
        return {"operations": 0}
    m = MI.mesurer_les_indicateurs(ops, comptabilite, periode, racine, tirages_du_seuil=1)
    creux = max(MI.episodes_sous_l_eau(ops, periode)["episodes"], key=lambda e: e["profondeur_eur"], default=None)
    gagne, perd = m["gagnante_moyenne_eur"], m["perdante_moyenne_eur"]
    m.update(sorties_et_durees(mj, ops, seances),
             jours_du_pire_creux=creux and creux["jours"], pire_creux_rattrape=creux and ("OUI" if creux["sorti"] else "NON"),
             point_mort_constate_pct=100.0 * -perd / (gagne - perd) if gagne and perd else None)
    return {k: v for k, v in m.items() if k in C.FICHE_COMPLETE and k not in ("comptabilite",)}


def nombre(x, decimales=0, signe=False):
    """Rend un nombre écrit à la française, « — » s'il manque.

    ① RÔLE — Une seule écriture des nombres dans le texte.
    ② CONTEXTE D'APPEL — `bloc`, `texte`.
    ③ ENTRÉE — `x` : un nombre ou None ; `decimales` ; `signe` : écrire le « + ». Exemple : (-1234.5, 0, True) rend
      « −1 234 ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un texte.
      [rend: 1]
    ⑥ TRAITEMENT — espace pour les milliers, virgule, vrai signe moins ; jamais « −0 ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if x is None:
        return "—"
    x = round(float(x), decimales) + 0.0
    return ("{:%s,.%df}" % ("+" if signe and x else "", decimales)).format(x).replace(",", " ").replace(".", ",").replace(
        "-", "−")


def bloc(m, court):
    """Rend les lignes d'une comptabilité, en mots simples.

    ① RÔLE — Dire les chiffres à quelqu'un qui lit sur un téléphone.
    ② CONTEXTE D'APPEL — `texte`.
    ③ ENTRÉE — `m` : une ligne de C.FICHE_COMPLETE, valeurs non arrondies ; `court` : vrai pour « une seule position ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes.
      [rend: 1]
    ⑥ TRAITEMENT — une idée par ligne ; `court` laisse au tableau les autres sorties, la gagnante et la perdante moyennes et
      la garde. Kelly, Sortino et Calmar ne sont qu'au tableau : sans repère, ils se liraient comme un conseil de mise.
    ⑦ UNITÉ — écrite à côté de chaque nombre.
    ⑧ POURQUOI — Demande de Jean-Luc : la réussite et le nombre de jours d'abord.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not m["operations"]:
        return ["• Aucune opération."]
    n, j = nombre, C.jours_pour_atteindre_l_objectif
    jours = lambda x, d=0: "%s jour%s de bourse" % (n(x, d), "s" if x >= 2 else "")
    calendrier = lambda x, d=0: "%s jour%s de calendrier" % (n(x, d), "s" if x >= 2 else "")
    fois = lambda c: "%s fois" % n(m[c])
    creux = "aucun" if not m["pire_creux_eur"] else "%s €, %s" % (
        n(-m["pire_creux_eur"]), "remonté %s après le plus haut" % calendrier(m["jours_du_pire_creux"])
        if m["pire_creux_rattrape"] == "OUI" else "PAS remonté, %s après le plus haut" % calendrier(m["jours_du_pire_creux"]))
    gagne, perd = m["gagnante_moyenne_eur"], m["perdante_moyenne_eur"]
    lignes = ["• Réussite : %s %% ; probablement au moins %s %%, à 95 %% de confiance.%s" % (
                  n(m["taux_reussite_pct"], 1), n(m["taux_reussite_borne_basse_pct"], 1),
                  "" if m["point_mort_constate_pct"] is None else
                  " Il en faut %s %% pour ne rien perdre." % n(m["point_mort_constate_pct"], 1)),
              "• Objectif jamais atteint." if m[j] is None else
              "• Objectif atteint %s sur 100. Quand il l'est : en %s ou moins une fois sur deux ; %s en moyenne ; en %s ou moins "
              "9 fois sur 10." % (fois("sorties_objectif_pct"), jours(m[j]), n(m[j + "_moyenne"], 1), jours(m[j + "_9_sur_10"])),
              "• Sinon : stop %s, durée finie %s%s." % (
                  fois("sorties_stop_pct"), fois("sorties_duree_pct"),
                  ", autre sortie %s" % fois("sorties_autres_pct") if m["sorties_autres_pct"] > 1e-9 else ""),
              "• %s opération%s, %s par mois%s." % (
                  n(m["operations"]), "s" if m["operations"] >= 2 else "", n(m["operations_par_mois"], 1),
                  " ; aucun gain" if m["jours_entre_deux_gains"] is None else
                  " ; un gain tous les %s" % calendrier(m["jours_entre_deux_gains"], 1)),
              "• Gain moyen : %s € par opération%s." % (
                  n(m["gain_moyen_eur"], 0, True), "" if m["gain_moyen_borne_basse_eur"] is None else
                  " ; probablement au moins %s €, à 95 %% de confiance" % n(m["gain_moyen_borne_basse_eur"], 0, True)),
              "• Par an : %s €, avec jusqu'à %s € engagés en même temps." % (
                  n(m["gain_net_par_an_eur"], 0, True), n(100000 * m["positions_en_meme_temps"])),
              "• %s ; %s." % ("Aucune gagnante" if gagne is None else "Une gagnante rapporte %s €" % n(gagne, 0, True),
                              "aucune perdante" if perd is None else "une perdante coûte %s €" % n(perd, 0, True)),
              "• Pire creux : %s." % creux,
              "• Pertes d'affilée, au plus : %s." % n(m["plus_longue_serie_de_pertes"])]
    if m["positions_jamais_vendues"]:
        lignes.append("• ⚠️ Jamais vendues à la fin des cours : %s, comptées au dernier cours : %s €." % (
            n(m["positions_jamais_vendues"]), n(m["gain_net_jamais_vendues_eur"], 0, True)))
    if court:
        return lignes[:2] + lignes[3:6] + lignes[7:]
    return lignes + ["• Gardée %s ou moins une fois sur deux ; %s en moyenne." % (
                         jours(m["jours_de_garde"]), n(m["jours_de_garde_moyenne"], 1))]


def texte(sid, essai, fiches, versions_essayees=None, retenues=0, parmi=None):
    """Rend la fiche à lire sur un téléphone.

    ① RÔLE — Ce que Jean-Luc reçoit avec le verdict.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `sid`, `essai` ; `fiches` : la liste des (réglages de la version, rôles, {comptabilité : mesures}, signaux
      sans CCI), vide si la stratégie n'a rien acheté ; `versions_essayees` ; `retenues` : leur nombre ; `parmi` : combien
      de versions étaient candidates à « la moins mauvaise ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte.
      [rend: 1]
    ⑥ TRAITEMENT — le verdict du tri, les années lues, puis une partie par version ; l'avertissement écrit au-dessus de
      chaque version choisie après coup, et ce que la règle de choix n'a pas pu regarder.
    ⑦ UNITÉ — écrite.
    ⑧ POURQUOI — Une version prise parmi des milliers parce qu'elle a le plus gros gain est flattée : le lecteur doit le
      savoir AVANT de lire ses chiffres.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    n = nombre
    tete = "FICHE DE LA STRATÉGIE %s, essai %s (simulation)" % (sid, essai)
    if not fiches:
        return "%s\nAUCUNE OPÉRATION : pendant les années de réglage, elle n'achète jamais. Il n'y a ni réussite ni durée à " \
               "mesurer.\n" % tete
    mois = lambda d: "%s %s" % (MOIS[int(d[5:7]) - 1], d[:4])
    ill = fiches[0][2][C.JETONS_ILLIMITES]
    o = [tete, "%s réglages essayés, %s." % (n(versions_essayees), "AUCUN retenu" if not retenues else
                                            "%s retenu(s) par le tri" % n(retenues)),
         "Années de réglage seulement : %s à %s. Les années d'examen ne sont ni lues ni montrées." % (
             mois(ill["periode_debut"]), mois(ill["periode_fin"]))]
    for rang, (v, roles, mesures, sans_cci) in enumerate(fiches, 1):
        ill = mesures[C.JETONS_ILLIMITES]
        titres = {ORIGINE: "LES RÉGLAGES D'ORIGINE", RETENUE: "RETENUE PAR LE TRI", MOINS_MAUVAISE: "LA MOINS MAUVAISE",
                  DEMANDEE: "VERSION DEMANDÉE"}
        o += ["", "%d. %s (%s)" % (rang, " ET ".join(titres[r] for r in roles), v["id_version"])]
        sans_stop = COMMUN.est_le_mot_du_stop_aucun(v["sl"])
        sans_fin = COMMUN.lire_horizon_ou_aucune(v["horizon"]) is COMMUN.HORIZON_AUCUNE
        quand = (v.get("quand_jouer") or "toujours").replace("_", " ").lower()
        o.append("Objectif +%s %% · %s · %s · %s" % (
            n(100 * float(v["tp"]), 1).removesuffix(",0"),
            "sans stop" if sans_stop else "stop −%s %%" % n(100 * float(v["sl"]), 1).removesuffix(",0"),
            "sans durée maximale" if sans_fin else "%s jours de bourse au plus" % v["horizon"],
            "achète toujours" if quand == "toujours" else "achète seulement en marché « %s »" % quand))
        if RETENUE in roles or MOINS_MAUVAISE in roles:
            o.append("⚠️ Choisie APRÈS COUP%s, pour sa réussite puis son gain : ses chiffres sont flattés, ce n'est pas une "
                     "preuve." % (" parmi %s réglages" % n(parmi) if MOINS_MAUVAISE in roles else ""))
            if ill["taux_reussite_borne_basse_pct"] < C.FICHE_PLANCHER_DE_REUSSITE_PCT:
                o.append(("⚠️ Aucun réglage n'atteint à coup presque sûr votre limite de %d %% de réussite : voici le plus fort "
                          "gain." if MOINS_MAUVAISE in roles else "⚠️ Sous votre limite de %d %% de réussite.") %
                         C.FICHE_PLANCHER_DE_REUSSITE_PCT)
        if sans_stop or sans_fin:
            o.append("⚠️ %s : sa réussite est gonflée, elle attend aussi longtemps qu'il faut." % (
                "Sans stop ni durée maximale" if sans_stop and sans_fin else "Sans stop" if sans_stop else
                "Sans durée maximale"))
        o += ["TOUS LES SIGNAUX JOUÉS"] + bloc(mesures[C.JETONS_ILLIMITES], False)
        o += ["UNE SEULE POSITION À LA FOIS"] + bloc(mesures[C.UN_JETON], True)
        if sans_cci:
            o.append("• Signaux écartés, leur rang du jour n'étant pas calculable : %s." % n(sans_cci))
    if retenues > C.FICHE_RETENUES_MONTREES:
        o += ["", "Les %d meilleures retenues seulement sont montrées." % C.FICHE_RETENUES_MONTREES]
    if not retenues and parmi == 0:
        o += ["", "Pas de « moins mauvaise » : aucun réglage n'a un stop, une durée limitée et au moins %d opérations."
              % C.FICHE_OPERATIONS_AU_MOINS]
    if any({RETENUE, MOINS_MAUVAISE} & set(f[1]) for f in fiches):
        o += ["", "Votre limite de creux (20 000 €, une position à la fois) n'a pas servi au choix : le tableau des résultats ne "
                  "porte pas ce creux."]
    o += ["", "Le pire creux est compté à chaque vente : il ignore les pertes des positions encore ouvertes. Tous les frais sont "
              "payés. Autres chiffres : fichier .csv."]
    return "\n".join(o) + "\n"


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — Lire les arguments, enchaîner, convertir les refus en codes.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` : voir l'usage.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
      [rend: 1]
    ⑥ TRAITEMENT — ⑥ de l'en-tête ; les deux fichiers sont écrits à la fin, par remplacement.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : tout empêchement, même imprévu, rend 2.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit la fiche ; affiche.
    ⑪ TERMINAISON — Rend la main ; `__main__` passe le code à `sys.exit`.
      [sort: non]
    """
    pos = [a for a in argv[1:] if not a.startswith("--")]
    lire = lambda nom: [a[len(nom):] for a in argv[1:] if a.startswith(nom)]
    sorties, voulues, vide = lire("--sortie="), lire("--versions="), "--aucune-operation" in argv
    if len(pos) != 2 or len(sorties) > 1 or len(voulues) > 1 or (vide and voulues) or \
            len(argv) != 3 + len(sorties) + len(voulues) + vide:
        print(__doc__.split("① RÔLE")[0])
        return 2
    racine, ch = os.path.abspath(pos[0]), os.path.abspath(pos[1])
    sortie = os.path.abspath(sorties[0]) if sorties else ch
    try:
        if os.path.realpath(ICI) != os.path.realpath(os.path.join(racine, "programmes")):
            raise V.Impossible("fiche : ce programme n'est pas celui de la racine %s" % racine)
        lue = lire_la_chaine(ch, vide)
        lignes, fiches, parmi = [], [], None
        if not vide:
            versions, resultats = lue["versions"], lue["resultats"]
            choisies, parmi = choisir(versions, resultats, lue["retenues"])
            if voulues:
                choisies, parmi = [(i, [DEMANDEE]) for i in voulues[0].split(",")], None
                if any(i not in resultats for i, _r in choisies):
                    raise V.Impossible("fiche : version inconnue dans %s" % voulues[0])
            import JOUER_LES_VERSIONS as JV
            for idv, roles in choisies:
                r, v = resultats[idv], versions[idv]
                p = rejouer(JV, racine, lue["combinatoire"], r["cours_joues"], idv, sortie)
                confronter(idv, p["ops"], r)
                periode = (r["periode_debut"], p["derniere"])
                un, sans_cci = en_un_jeton(p["ops"], p["cours"], p["seances"], racine)
                mesures = {}
                for compta, ops in ((C.JETONS_ILLIMITES, p["ops"]), (C.UN_JETON, un)):
                    m = dict.fromkeys(C.FICHE_COMPLETE)
                    m.update(mesurer(p["MJ"], ops, compta, periode, p["seances"], racine))
                    m.update({c: v.get(c) or "" for c in ("id_version", "strategie", "essai", "tp", "sl", "horizon",
                                                          "quand_jouer")},
                             roles="+".join(roles), comptabilite=compta, periode_debut=periode[0], periode_fin=periode[1],
                             frontiere_70_30=p["frontiere"], versions_essayees=len(versions),
                             retenues_par_le_tri=len(lue["retenues"]), candidates_a_la_moins_mauvaise=parmi,
                             signaux_sans_cci=sans_cci if compta == C.UN_JETON else 0,
                             empreinte_des_resultats=lue["empreinte"])
                    mesures[compta] = m
                    lignes.append(m)
                fiches.append((v, roles, mesures, sans_cci))
        t = texte(lue["sid"], lue["essai"], fiches, len(lue["versions"]), len(lue.get("retenues", ())), parmi)
        base = os.path.join(sortie, "%s%s%s_%s" % (C.PREFIXE_D_UNE_FICHE_DEMANDEE if voulues else "", C.PREFIXE_DE_LA_FICHE, lue["sid"], lue["essai"]))
        with open(base + ".csv.en_cours", "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, C.FICHE_COMPLETE, lineterminator="\n")
            w.writeheader()
            w.writerows({c: "" if x is None else x for c, x in l.items()} for l in lignes)
        with open(base + ".txt.en_cours", "w", encoding="utf-8") as fh:
            fh.write(t)
        for suffixe in (".csv", ".txt"):
            os.replace(base + suffixe + ".en_cours", base + suffixe)
    except Ecart as e:
        print("FICHE REFUSÉE : %s" % e)
        return 1
    except Exception as e:   # noqa: BLE001  R-734 : un empêchement, prévu ou non, ne passe jamais pour une fiche faite
        print("FICHE IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2
    print(t)
    print("ÉCRIT : %s.txt et .csv" % base)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
