#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FAIRE_LA_FICHE_COMPLETE.py — Mer 23-12-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. Donner à Jean-Luc, à CHAQUE verdict et même quand « aucune version n'est retenue », la fiche de la
stratégie : son taux de réussite, le nombre de jours qu'il lui faut pour atteindre l'objectif, et les autres indicateurs
décidés le 14-11-2026 (A-788). Demande de Jean-Luc du 23-12-2026 à 19h10 (complément d'A-787) : « quand tu me dis […] il
n'y en a aucune que j'ai retenue, j'aimerais bien avoir les éléments de ces 2 stratégies ». Avant ce programme, le
circuit n'écrivait que le nombre d'opérations, la réussite et le gain, et n'affichait rien quand rien n'était retenu.
COMMENT : après le tri, ce programme présélectionne cinq réglages par une règle fixe, les fait REJOUER avec l'origine par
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

① RÔLE — Écrire la fiche d'une stratégie jouée : un message court pour téléphone, un texte détaillé, et le tableau.
② CONTEXTE D'APPEL — programmes/LANCER_UNE_STRATEGIE.py (`faire_la_fiche`), après le tri et le rangement au carnet. À la
  main, pour une chaîne jouée avant le 23-12-2026. Éprouvé par tests/EPREUVES_DE_LA_FICHE_COMPLETE_Mer_23-12-2026.py.
③ ENTRÉE — `<racine>` : la copie du dépôt qui porte CE programme ; `<dossier de chaîne>` : un dossier CHAINE_<S>_<E>.
④ CONDITIONS D'ENTRÉE — Les étapes « 1-decliner », « 2-assembler » et « 3-trier » ont leur témoin au journal, et les
  fichiers sont ceux des témoins (sous --aucune-operation : « 1-decliner » seulement).
⑤ SORTIE — UNE valeur, le code : 0 la fiche est écrite · 1 une version rejouée ne retrouve pas la ligne du tableau des
  résultats · 2 la fiche n'a pas pu être faite (R-734). Fichiers : FICHE_<S>_<E>.txt, le message court imprimé avec
  le verdict ; FICHE_<S>_<E>_DETAIL.txt, tous les réglages rejoués ; FICHE_<S>_<E>.csv (colonnes
  CONTRATS_DES_FICHIERS.FICHE_COMPLETE) ; FOURCHETTE_<S>_<E>.csv (colonnes FOURCHETTE_SELON_LE_DEPART). Aucun n'est écrit
  si le code n'est pas 0. Sans aucune opération : ni détail ni fourchette. SORTIE_DU_TRI_<S>_<E>.txt : copie de ce que le tri a écrit,
  si la chaîne le porte.
⑥ TRAITEMENT — ① lire la chaîne · ② présélectionner (`choisir`) · ③ rejouer chacune et couper à la frontière 70/30
  AVANT tout indicateur (`rejouer`, `operations_de_reglage`) · ④ confronter au tableau des résultats (`confronter`) ·
  ⑤ mesurer dans les deux comptabilités (`mesurer`), et la fourchette selon le jour de départ, en un jeton · ⑥ classer les présélectionnés en un jeton (`classer`) · ⑦ écrire le
  tableau et les deux textes.
⑦ UNITÉ — euros pour 100 000 € simulés par opération ; pourcents ; jours de BOURSE pour l'objectif et la garde, jours
  CALENDAIRES pour les creux et le temps entre deux gains.
⑧ POURQUOI — A-787, A-788. Trois formes comparées : des colonnes de plus dans RESULTATS_DES_VERSIONS (le tri et
  l'assemblage refuseraient tous les anciens résultats, et une tranche de 50 versions, prévue à 5 966 s pour 6 000,
  déborderait) ; un second fichier écrit par chaque tranche (il faudrait changer le jeu, le transport et l'assemblage) ;
  un rejeu au centre après le tri (rien de tout cela ne change) : c'est la forme retenue. LES AUTRES CHOIX, une ligne
  chacun ; ce qui a été écarté, ce qu'on perd et quand rouvrir : BACKLOG_DECISIONS.md, « A-787 · DOSSIER ».
  · mesure du choix : réussite au pire de 55 % (A-794), baisse probable de 20 000 € au plus (A-796), puis plus fort gain par
    an au pire (A-793), en une seule position (A-796) : ce sont les décisions de Jean-Luc du 14-11-2026 ;
  · deux temps, cinq présélectionnés : le tableau ne porte que « tous les signaux » ; tout rejouer prendrait une vingtaine
    d'heures ; le meilleur peut être hors des cinq, la fiche le dit ; « cinq » est choisi par le Chat ;
  · si aucun ne passe les limites, le même ordre : non décidé par Jean-Luc, choisi par le Chat ;
  · « LE MOINS MAUVAIS », jamais « le meilleur », quand rien n'est retenu : « meilleur » ferait croire qu'il est bon ;
  · deux textes : la première fiche faisait 103 lignes pour quatre réglages, illisible sur un téléphone ;
  · Kelly, Sortino et Calmar au texte détaillé seulement : sans repère, ils se liraient comme un conseil de mise ;
  · 95 % pour « au pire » : le niveau déjà employé par le juge ;
  · un avertissement pour « sans stop », un autre pour « sans durée » : la perte sans limite n'est pas la réussite gonflée ;
  · stop, durée limitée et 100 opérations exigés : sans stop ni durée, plus de 90 % de réussite ne prouvent rien ; choisis
    par le Chat, non décidés ;
  · l'origine toujours montrée : c'est l'idée telle qu'écrite, la seule version que personne n'a choisie après coup ;
  · des retenus : les cinq se prennent parmi eux, une seule règle pour les deux cas ;
  · deux comparaisons : `operations_de_reglage` prouve que la coupe est celle du circuit, `confronter` que la version est
    celle du tableau ; un code changé passe la première et échoue à la seconde ;
  · faite avant le juge, imprimée après : le juge ajoute des lignes au registre que le rejeu relit ; et le verdict se lit
    en premier ;
  · délai de 1 800 s : six rejeux ont pris 452 s le 23-12-2026, machine chargée ; quatre fois plus, par marge ;
  · médiane et 9 sur 10 : quelques opérations très longues tirent la moyenne ; ces deux rangs disent le cas courant et le cas lent ;
  · point mort constaté, pas celui du juge : le juge suppose que tout sort à l'objectif ou au stop, or 44 opérations sur 100
    de la 0862 sortent par la durée ;
  · deux fonctions remplacées au vol : faire rendre ses opérations au jeu changerait l'empreinte de son code, et le carnet
    ne reconnaîtrait plus les 8 550 résultats rangés ;
  · jours de bourse pour l'objectif et la garde, comme la durée maximale d'une version ; jours de calendrier pour les creux
    et les gains, parce que c'est l'attente vécue ;
  · années de réglage seulement : les années d'examen ne se regardent qu'une fois (R-505) ;
  · deux comptabilités : tous les signaux jugent l'idée, une seule position dit ce qu'on aurait vécu (A-191, A-910) ;
  · tirages : les 2 000 du juge pour le cas défavorable du gain ; ceux du module pour la
    baisse probable « 1 fois sur 20 », en un jeton ; un seul en jetons illimités, où elle ne sert à rien et ne s'écrit pas ;
  · rangée au carnet, dans le dossier du lancement : l'index garde ses colonnes, la version officielle n'est pas touchée ;
  · les résultats se rangent avant elle : son échec ne perd ni des heures de calcul ni le verdict ;
  · la fourchette dans un fichier à part : une colonne de plus à FICHE_COMPLETE rendrait illisibles les fiches déjà au carnet ;
  · confrontée au tableau au centime : le 23-12-2026, une Stochastique jouée avant une correction a été refusée ainsi.
⑨ CE QUI CLOCHE — ① JOUER_LES_VERSIONS ne rend pas ses opérations : elles sont prises au passage en remplaçant, le temps
  du rejeu, deux de ses fonctions (`rejouer`). Si l'une change de nom, ce programme sort en 2 ; si elle change de sens,
  la confrontation au tableau le voit. ② Chaque version rejouée relit les cours et refait le calibrage : environ une
  minute. ③ La borne de Wilson suppose des opérations indépendantes ; des achats du même jour se ressemblent : elle est
  optimiste. ④ « Un jeton » est UN parcours parmi beaucoup : quand plusieurs signaux tombent le même jour, l'action la
  plus survendue est prise (R-207bis). ⑤ Le choix ne vaut que parmi les présélectionnés (`choisir`, ⑨). ⑥ À prix fixé, une position
  n'est pas mesurée, et les présélectionnés gardent l'ordre de la présélection ; le nombre d'ordres placés n'est pas dit : le jeu ne
  rend que les achats (relecture du 27-12-2026, D1 et D4).
⑩ EFFET — Écrit quatre ou cinq fichiers. Affiche.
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
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import COMMUN  # noqa: E402  comment « sans stop » et « aucune » durée s'écrivent (R-708)
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import VERIFIER_LA_CHAINE as V  # noqa: E402  le journal et les témoins (R-708)

# À PRIX FIXÉ (A-1666, relecture du 27-12-2026, D1) : ni « une position », ni fourchette, ni limites pour jouer en direct. Le calcul
# choisissait parmi les ordres EXÉCUTÉS le lendemain : il regardait l'avenir. Un avertissement aurait laissé un chiffre embelli.
UNE_POSITION_A_PRIX_FIXE = (
    "2. UNE POSITION À LA FOIS — non mesuré. La veille, on ne sait pas quels ordres à prix fixé passeront ; ce calcul choisissait parmi ceux qui "
    "étaient passés, et son résultat serait embelli. Les chiffres qui en viennent (jour de départ, limites pour jouer en direct) ne sont donc "
    "pas donnés.")
FOURCHETTE = "fourchette"   # à côté des deux comptabilités dans les mesures d'une version : ses lignes C.FOURCHETTE_SELON_LE_DEPART
ORIGINE, RETENUE, PRESELECTIONNEE, DEMANDEE = "ORIGINE", "RETENUE", "PRÉSÉLECTIONNÉE", "DEMANDÉE"
# LES SEULES colonnes de résultats que `choisir` lit : toutes de la partie de réglage (R-505).
COLONNES_DU_CHOIX = ("operations_70", "gain_net_euros_70", "reussite_pourcents_exacte_70")
MOIS = ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre",
        "décembre")
MARCHES = {"HAUSSE_CALME": "monte calmement", "HAUSSE_AGITEE": "monte avec de fortes secousses",
           "BAISSE_CALME": "baisse calmement", "BAISSE_AGITEE": "baisse avec de fortes secousses"}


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
      `empreinte` (sha256 des résultats), `sortie_du_tri` (ce que le tri a écrit, ou None).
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
                   empreinte=t["2-assembler"][1], sortie_du_tri=None)
        sortie = os.path.join(os.path.dirname(chemins["3-trier"]), "sortie.txt")      # écrite par ENCHAINER_LA_MOULINETTE, « trier »
        if os.path.isfile(sortie):
            with open(sortie, encoding="utf-8") as fh:
                lue["sortie_du_tri"] = fh.read()
    return lue


def choisir(versions, resultats, retenues):
    """Rend le réglage d'origine et les réglages à rejouer pour les comparer : la PRÉSÉLECTION, premier temps du choix.

    ① RÔLE — Que personne ne choisisse à la main le réglage montré.
    ② CONTEXTE D'APPEL — `main` ; le second temps est `classer`.
    ③ ENTRÉE — `versions` : les réglages par identifiant (combinatoire) ; `resultats` : les lignes de résultats par
      identifiant ; `retenues` : les identifiants retenus par le tri.
    ④ CONDITIONS D'ENTRÉE — Une version, et une seule, est marquée identique à la fiche d'origine.
    ⑤ SORTIE — TROIS valeurs : l'identifiant d'origine ; la liste des présélectionnés, C.FICHE_PRESELECTION au plus ; le
      nombre de réglages parmi lesquels ils ont été pris.
      [rend: 3]
    ⑥ TRAITEMENT — les candidats : les retenus s'il y en a ; sinon ceux qui ont un stop, une durée limitée et au moins
      C.FICHE_OPERATIONS_AU_MOINS opérations. L'ordre : d'abord ceux dont la réussite passe C.FICHE_PLANCHER_DE_REUSSITE_PCT
      (borne basse de Wilson), puis le plus fort gain, puis l'identifiant.
    ⑦ UNITÉ — pourcents ; euros sur toute la période, la même pour toutes.
    ⑧ POURQUOI — Le tableau des résultats ne porte que « tous les signaux joués », et les décisions de Jean-Luc demandent
      une seule position (A-796) : il sert donc à présélectionner, pas à choisir. Sans stop ni durée limitée, plus de 90 %
      de réussite ne prouvent rien (A-787).
    ⑨ CE QUI CLOCHE — Le meilleur en une seule position peut être hors des présélectionnés : mesurer les 1 400 candidats
      de FORCE-REL-252 prendrait une vingtaine d'heures. Le 23-12-2026, sur 51 mesurés, le meilleur était dans les cinq.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    origine = [i for i, v in versions.items() if (v.get("version_de_la_fiche") or "").strip()]
    if len(origine) != 1:
        raise V.Impossible("fiche : %d version(s) marquée(s) identiques à la fiche d'origine" % len(origine))
    import MODULE_JUGEMENT as MJ
    lus = {i: tuple(float(l[c] or 0) for c in COLONNES_DU_CHOIX) for i, l in resultats.items()}
    candidats = [i for i in retenues if i in lus] if retenues else [
        i for i, v in versions.items() if i in lus and lus[i][0] >= C.FICHE_OPERATIONS_AU_MOINS
        and not COMMUN.est_le_mot_du_stop_aucun(v["sl"])
        and COMMUN.lire_horizon_ou_aucune(v["horizon"]) is not COMMUN.HORIZON_AUCUNE]
    sous = {i: MJ.wilson_bas(int(lus[i][0]), lus[i][2]) < C.FICHE_PLANCHER_DE_REUSSITE_PCT for i in candidats if lus[i][0]}
    return origine[0], sorted(sous, key=lambda i: (sous[i], -lus[i][1], i))[:C.FICHE_PRESELECTION], len(candidats)


def limites(m):
    """Dit si un réglage, en une seule position, passe les deux limites de Jean-Luc.

    ① RÔLE — Une seule écriture de ces deux comparaisons.
    ② CONTEXTE D'APPEL — `classer`, `texte_court`, `texte_detaille`.
    ③ ENTRÉE — `m` : les mesures en un jeton.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs vrai/faux : réussite au pire d'au moins C.FICHE_PLANCHER_DE_REUSSITE_PCT (A-794) ; creux
      « 1 fois sur 20 sur 5 ans » d'au plus C.FICHE_CREUX_AU_PLUS_EUR (A-796).
      [rend: 2]
    ⑥ TRAITEMENT — une mesure absente ne passe pas.
    ⑦ UNITÉ — pourcents ; euros.
    ⑧ POURQUOI — Ne pas savoir n'est pas réussir (R-734).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    reussite, creux = m["taux_reussite_borne_basse_pct"], m["creux_1_sur_20_sur_5_ans_eur"]
    return (reussite is not None and reussite >= C.FICHE_PLANCHER_DE_REUSSITE_PCT,
            creux is not None and creux <= C.FICHE_CREUX_AU_PLUS_EUR)


def classer(mesures):
    """Rend les identifiants des présélectionnés, du réglage à montrer au dernier : le second temps du choix.

    ① RÔLE — Appliquer les décisions de Jean-Luc du 14-11-2026, en une seule position.
    ② CONTEXTE D'APPEL — `main`, après le rejeu des présélectionnés.
    ③ ENTRÉE — `mesures` : {identifiant : mesures en un jeton}.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des identifiants, rangés.
      [rend: 1]
    ⑥ TRAITEMENT — dans l'ordre : passe la limite de réussite · passe la limite de creux (`limites`) · plus fort gain net
      par an au pire (A-793 ③) · à égalité, plus petit creux, puis meilleure réussite au pire (A-797) · l'identifiant.
    ⑦ UNITÉ — euros par an ; pourcents.
    ⑧ POURQUOI — A-793, A-794, A-796, A-797. Quand aucun ne passe les limites, le même ordre s'applique : ce cas n'est pas
      décidé par Jean-Luc, il est choisi par le Chat.
    ⑨ CE QUI CLOCHE — A-797 parle d'un gain « égal » quand l'écart n'est pas net ; ici, égal veut dire exactement
      égal, sans arrondi : le départage ne sert presque jamais. Écart dit au détail ; à coder ou à trancher : BACKLOG.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    def cle(i):
        """La clé de rangement d'un réglage.

        ① RÔLE — Porter l'ordre en une valeur.
        ② CONTEXTE D'APPEL — `classer`.
        ③ ENTRÉE — `i` : un identifiant.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : un sextuplet, le plus petit en tête.
          [rend: 6]
        ⑥ TRAITEMENT — une mesure absente passe en dernier.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        ou = lambda x, sinon: sinon if x is None else x
        m, (reussite, creux) = mesures[i], limites(mesures[i])
        return (not reussite, not creux, -ou(m["gain_net_par_an_borne_basse_eur"], float("-inf")),
                ou(m["creux_1_sur_20_sur_5_ans_eur"], float("inf")), -ou(m["taux_reussite_borne_basse_pct"], 0), i)

    return sorted(mesures, key=cle)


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
    """Rend les opérations qu'une seule position à la fois aurait prises, et celles parmi lesquelles elle a choisi.

    ① RÔLE — La seconde comptabilité (R-604).
    ② CONTEXTE D'APPEL — `main`, une fois par version.
    ③ ENTRÉE — `ops` : les opérations gardées ; `cours` : les cours coupés, par valeur ; `seances` ; `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des opérations prises ; celle des opérations qui ont un CCI, où elles sont prises.
      [rend: 2]
    ⑥ TRAITEMENT — ① le CCI de chaque signal, par la fonction du module C5 · ② `prendre_en_un_jeton`, dans l'ordre
      R-207bis (le même jour, l'action la plus survendue) · ③ un signal sans CCI est écarté ; l'appelant les compte par différence (R-505 ①).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les opérations du jeu ne portent pas leur CCI. La seconde liste sert à la fourchette : une seule règle (R-708).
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
    return pris, avec


def fourchettes(avec, seances, racine):
    """Rend, pour chaque durée, ce qu'un jeton aurait gagné par an en commençant chacun des jours possibles.

    ① RÔLE — Trois cas au lieu d'un seul chiffre : mauvais, normal, bon (A-1669, Jean-Luc le 27-12-2026 à 00h34 et 12h47).
    ② CONTEXTE D'APPEL — `main`, une fois par version.
    ③ ENTRÉE — `avec` : la seconde liste d'`en_un_jeton` ; `seances` : celles des années de réglage ; `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une ligne par durée, aux colonnes C.FOURCHETTE_SELON_LE_DEPART sauf l'identifiant et l'empreinte ;
      les chiffres manquent si la période est trop courte.
      [rend: 1]
    ⑥ TRAITEMENT — `MODULE_PARCOURS_A_UN_JETON.fourchette_selon_le_depart`, avec SES durées ; arrondi à l'entier.
    ⑦ UNITÉ — euros par an ; pourcents.
    ⑧ POURQUOI — R-708. Aucun hasard : la même fiche refaite rend les mêmes octets, sinon le carnet la refuserait.
    ⑨ CE QUI CLOCHE — ① Les signaux sans CCI n'y sont pas ; leur nombre est à la fiche (`signaux_sans_cci`). ② Un simple affichage peut
      bloquer la fiche entière : une donnée anormale lève ici, la fiche n'est pas rangée, code 2. C'est voulu pour une donnée fausse ; le
      résultat et le tri, eux, sont déjà au carnet.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    import MODULE_PARCOURS_A_UN_JETON as UJ
    lues = [(a, UJ.fourchette_selon_le_depart(avec, seances, a, racine) or {}) for a in UJ.DUREES_DE_LA_FOURCHETTE]
    return [dict({c: round(x) for c, x in r.items()}, duree_ans=a) for a, r in lues]


def fourchettes_non_mesurees():
    """Rend les lignes de la fourchette d'un achat à prix fixé : une par durée, la raison à la place des chiffres.

    ① RÔLE — Que le fichier existe, au contrat, sans un chiffre : le carnet refuse une fiche neuve sans fourchette.
    ② CONTEXTE D'APPEL — `main`, à la place de `fourchettes`.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une ligne par durée ; C.NON_MESURE_A_PRIX_FIXE dans les trois cas et les départs perdants.
      [rend: 1]
    ⑥ TRAITEMENT — les durées de MODULE_PARCOURS_A_UN_JETON.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Des cases vides se liraient « période trop courte ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import MODULE_PARCOURS_A_UN_JETON as UJ
    return [dict(dict.fromkeys(("mauvais_eur", "normal_eur", "bon_eur", "departs_perdants_pct"), C.NON_MESURE_A_PRIX_FIXE), duree_ans=a)
            for a in UJ.DUREES_DE_LA_FOURCHETTE]


def a_prix_fixe(m):
    """Dit si « une position à la fois » n'est pas mesurée parce que l'achat est à prix fixé.

    ① RÔLE — Une seule écriture de cette question.
    ② CONTEXTE D'APPEL — `texte_court`, `texte_detaille`, `main`.
    ③ ENTRÉE — `m` : la ligne en un jeton.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — la case `operations` comparée à C.NON_MESURE_A_PRIX_FIXE.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le même signe pour les textes et pour les lecteurs du tableau. Tous les réglages d'un essai achètent à prix fixé, ou aucun.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return m["operations"] == C.NON_MESURE_A_PRIX_FIXE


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
    return {"gagnantes_en_fin_de_duree": sum(famille(o) == "HORIZON" and o["net"] > 0 for o in ops), "positions_jamais_vendues": len(jamais), "gain_net_jamais_vendues_eur": sum(jamais), "sorties_objectif_pct": part("TP"), "sorties_stop_pct": part("SL"), "sorties_duree_pct": part("HORIZON"),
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
    ⑥ TRAITEMENT — ① `MESURER_LES_INDICATEURS.mesurer_les_indicateurs` ; le creux « 1 fois sur 20 sur 5 ans » n'est
      mesuré qu'en un jeton, avec les tirages du module : en jetons illimités, un seul tirage, et la case reste vide · ② le plus profond des épisodes de creux · ③ le point mort constaté : la réussite
      qui donnerait zéro avec la gagnante et la perdante moyennes réelles · ④ `sorties_et_durees`.
    ⑦ UNITÉ — dans le nom des colonnes.
    ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — En un jeton, 7 à 33 s par réglage (superviseur, 23-12-2026). En jetons illimités, jusqu'à 9,4 s mesurées pour 5 287 opérations, presque tout en tirages de la borne basse du gain.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ou lève ValueError.
      [sort: non]
    """
    import MESURER_LES_INDICATEURS as MI
    if not ops:
        return {"operations": 0}
    m = MI.mesurer_les_indicateurs(ops, comptabilite, periode, racine,
                                   **({} if comptabilite == C.UN_JETON else {"tirages_du_seuil": 1}))
    if comptabilite != C.UN_JETON:
        m["creux_1_sur_20_sur_5_ans_eur"] = None
    creux = max(MI.episodes_sous_l_eau(ops, periode)["episodes"], key=lambda e: e["profondeur_eur"], default=None)
    gagne, perd = m["gagnante_moyenne_eur"], m["perdante_moyenne_eur"]
    m.update(sorties_et_durees(mj, ops, seances),
             jours_du_pire_creux=creux and creux["jours"], pire_creux_rattrape=creux and ("OUI" if creux["sorti"] else "NON"),
             point_mort_constate_pct=100.0 * -perd / (gagne - perd) if gagne and perd else None)
    return {k: v for k, v in m.items() if k in C.FICHE_COMPLETE and k not in ("comptabilite",)}


def nombre(x, decimales=0, signe=False):
    """Rend un nombre écrit à la française, « — » s'il manque.

    ① RÔLE — Une seule écriture des nombres dans le texte.
    ② CONTEXTE D'APPEL — les textes.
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


def reglage(v):
    """Rend, en une ligne claire, quand un réglage achète et quand il vend, et l'avertissement qui va avec.

    ① RÔLE — Une seule phrase pour le message court et le texte détaillé.
    ② CONTEXTE D'APPEL — `texte_court`, `texte_detaille`.
    ③ ENTRÉE — `v` : la ligne de la combinatoire (tp, sl, horizon, quand_jouer, reglages_signal s'il varie, entree si l'achat est à prix fixé).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste d'une ou deux lignes.
      [rend: 1]
    ⑥ TRAITEMENT — le moment d'achat lu par `MODULE_QUAND_JOUER.lire_quand_jouer` ; un avertissement différent sans stop et
      sans durée.
    ⑦ UNITÉ — pourcents ; jours de bourse.
    ⑧ POURQUOI — Sans durée, la réussite est gonflée par l'attente ; sans stop, c'est la perte qui n'a pas de limite : dire
      l'un pour l'autre était faux (relecture du 23-12-2026, M2).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ou lève ValueError (réglage inconnu, ou règle qui ne vendrait jamais).
      [sort: non]
    """
    import MODULE_QUAND_JOUER as QJ
    pc = lambda x: nombre(100 * float(x), 1).removesuffix(",0")
    sans_stop = COMMUN.est_le_mot_du_stop_aucun(v["sl"])
    sans_fin = COMMUN.lire_horizon_ou_aucune(v["horizon"]) is COMMUN.HORIZON_AUCUNE
    quand = v.get("quand_jouer") or QJ.TOUJOURS
    types = QJ.lire_quand_jouer(quand) if quand != QJ.TOUJOURS else ()
    signal = COMMUN.lire_vente_sur_signal(v["tp"])   # A-645, 25-12-2026 : la vente de Connors remplace l'objectif
    sans_objectif = COMMUN.est_le_mot_de_l_objectif_aucun(v["tp"])   # A-1666, 27-12-2026 : la durée vend, ou le stop
    ventes = ([] if sans_objectif else ["le matin qui suit la %s" % signal.en_francais()
              if signal else "à +%s %%" % pc(v["tp"])]) + ([] if sans_stop else ["à −%s %%" % pc(v["sl"])]) + (
        [] if sans_fin else ["après %s jours de bourse" % v["horizon"]])
    if not ventes:
        raise ValueError(COMMUN.MOTIF_NE_VENDRAIT_JAMAIS)
    if sans_objectif and sans_stop:
        ventes = ["à la clôture, %s jour%s de bourse après celui de l'achat, qu'il gagne ou qu'il perde" % (
            v["horizon"], "s" if int(v["horizon"]) >= 2 else "")]
    vend = ventes[0] if len(ventes) == 1 else "%s ou %s" % (", ".join(ventes[:-1]) + ("," if len(ventes) > 2 else ""), ventes[-1])
    achat = COMMUN.lire_achat_a_prix_fixe(v.get("entree"))   # A-1666, 27-12-2026 ; absent : l'ouverture du lendemain, comme avant
    o = ["Il achète %s. Il vend %s." % ("toujours" if not types else "seulement quand le marché " + " ou ".join(
        MARCHES[t] for t in QJ.TYPES_DE_MARCHE if t in types), vend)]
    if achat:
        o.append("Prix d'achat : %s." % achat.en_francais())
    if "reglages_signal" in v:   # seulement quand la moulinette les a fait varier (A-542, 25-12-2026)
        import JUGE_DES_STRATEGIES as J   # la seule lecture des colonnes du signal (R-708)
        o.append("Réglages de l'achat : %s." % ", ".join(
            "%s %s" % (k.replace("_", " "), x) for k, x in J.reglages_du_texte(J.declaration_du_signal(v)[2]).items()))
    if sans_fin:
        o.append("⚠️ Sans durée maximale : il attend aussi longtemps qu'il faut, sa réussite est gonflée.")
    if sans_stop:
        o.append("⚠️ Sans stop : rien ne limite une perte avant la vente.")
    return o


# Ce qui remplace la raison quand aucun fichier ne la porte : jamais recalculée (Jean-Luc, 27-12-2026 à 12h50)
RAISON_ABSENTE = "raison absente des fichiers du tri"


def limite_en_clair(raison):
    """Rend, en français simple, pourquoi la comparaison à un placement sans idée n'a rien conclu.

    ① RÔLE — Qu'un contrôle muet ne se lise jamais comme « il ne fait pas mieux ».
    ② CONTEXTE D'APPEL — `raison_du_tri` ; `limites_du_hasard`.
    ③ ENTRÉE — `raison` : le texte de `TRIER_LES_VARIANTES.raison_du_hasard_non_mesure`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un texte sans point final.
      [rend: 1]
    ⑥ TRAITEMENT — les quatre raisons connues, reconnues par leurs propres mots (constantes du jugement) ; « en marché haussier » se garde ; une autre
      raison se recopie.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Jean-Luc, 28-12-2026 à 23h02 : les limites écrites dans chaque fiche concernée ; à prix fixé, « ce contrôle ne prouve rien ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import MODULE_JUGEMENT as J
    for debut, clair in ((J.PRIX_FIXE_NE_PROUVE_RIEN[:30], "il achète à prix fixé : le contrôle « contre un placement sans idée » ne prouve rien"),
                         (J.DEBUT_TROP_REMUANTES, "les actions achetées%s bougent plus fort que le marché : le contrôle « contre un placement sans idée » "
                                                  "prendrait ce risque pour du talent, il ne conclut pas"),
                         (J.DEBUT_PAS_ASSEZ_D_ACHATS, "il y a trop peu d'achats comparables : le contrôle « contre un placement sans idée » ne conclut pas"),
                         ("ancien calcul", "le contrôle « contre un placement sans idée » date de l'ancien calcul : à refaire")):
        if raison.startswith(debut):
            return clair.replace("%s", " en marché haussier" if "en marché haussier" in raison else "")
    return "le contrôle « contre un placement sans idée » n'a pas pu se mesurer : " + raison


def raison_du_tri(sortie, essayees, retenues):
    """Rend, en français simple, pourquoi le tri a écarté des réglages, LU dans ce que le tri a écrit.

    ① RÔLE — Que « pas retenu » ne se lise pas comme la suite des pertes en une position.
    ② CONTEXTE D'APPEL — `decision_du_tri` ; `JOUER_UNE_LISTE_DE_REGLES.tableau`.
    ③ ENTRÉE — `sortie` : le texte écrit par TRIER_LES_VARIANTES.py, ou None ; `essayees`, `retenues` : les comptes connus par ailleurs.
    ④ CONDITIONS D'ENTRÉE — Un réglage au moins est écarté.
    ⑤ SORTIE — UNE valeur : un texte sans point final ; RAISON_ABSENTE si la sortie manque, ne se lit pas ou compte autre chose.
      [rend: 1]
    ⑥ TRAITEMENT — ① les comptes de la ligne « VERSIONS ESSAYÉES » confrontés aux deux reçus · ② un seul réglage : les raisons « NON
      MESURABLE », et le premier contrôle manqué s'il n'est pas déjà dit par elles · ③ plusieurs : combien par premier contrôle manqué.
    ⑦ UNITÉ — des réglages.
    ⑧ POURQUOI — La décision est celle du tri : la refaire ici serait une seconde règle (R-708).
    ⑨ CE QUI CLOCHE — Les mots du tri sont lus par ses constantes, mais deux de ses phrases le sont par leur forme : si elles changent, la
      raison est dite absente.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import TRIER_LES_VARIANTES as T
    compte = re.search(r"^VERSIONS ESSAYÉES : (\d+) .* RETENUES : (\d+) ·", sortie or "", re.M)
    ligne = next((l for l in (sortie or "").splitlines() if l.startswith(T.MARQUE_DES_BARRES)), "")
    lus = {b: re.search(re.escape(b) + r" (\d+) ·", ligne) for b in T.BARRES_DU_TRI}
    if not compte or (int(compte[1]), int(compte[2])) != (essayees, retenues) or not all(lus.values()) or \
            sum(int(x[1]) for x in lus.values()) != essayees - retenues:
        return RAISON_ABSENTE
    barres = {T.BARRE_NON_MESURABLE: "un contrôle exigé n'a pas pu se mesurer", T.BARRE_E4_3: "il perd à coup sûr dans un type de marché",
              T.BARRE_GAIN: "son gain n'atteint pas le critère, tous les signaux joués", T.BARRE_P70: "la chance suffit à expliquer son gain",
              T.BARRE_FILTRE_LARGE: "il ne fait pas mieux qu'un placement sans idée dans la même météo du marché"}
    manquees = [b for b in T.BARRES_DU_TRI if int(lus[b][1])]
    muets = {}
    for r, k in re.findall(r"^  %s — (.*) : (\d+) version" % re.escape(T.MARQUE_DU_FILTRE_NON_MESURE), sortie, re.M):
        muets[limite_en_clair(r)] = muets.get(limite_en_clair(r), 0) + int(k)
    if essayees > 1:
        comptes = {b: int(lus[b][1]) for b in manquees}
        if muets:
            comptes[T.BARRE_FILTRE_LARGE] = comptes.get(T.BARRE_FILTRE_LARGE, 0) - sum(muets.values())
        elif T.RAISON_HASARD_70 in sortie:      # un tri d'avant le 29-12-2026 ne sépare pas « refusé » et « non mesuré » : cela se dit
            barres[T.BARRE_FILTRE_LARGE] += ", ou cette comparaison n'a pas pu se faire"
        if min(comptes.values(), default=0) < 0:
            return RAISON_ABSENTE
        return "écartés, selon le premier contrôle manqué ou non mesuré : " + " ; ".join(
            ["%s (%s)" % (nombre(k), barres[b]) for b, k in comptes.items() if k]
            + ["%s (%s)" % (nombre(k), r) for r, k in sorted(muets.items())])
    # raison écrite par le tri → (en français, les contrôles qu'elle explique)
    mots = {T.RAISON_HASARD_70: ("le contrôle « contre un placement sans idée » n'a pas pu se mesurer, ou date de l'ancien calcul", (T.BARRE_FILTRE_LARGE,)),
            # les deux raisons que le tri écrivait avant le 28-12-2026 (ancien tirage au sort, A-1668) : les fiches déjà rangées se relisent
            "jour au hasard des 70 % non mesuré (case vide, tirages illisibles ou trop peu nombreux : DÉL-D38)":
                ("le contrôle « contre des achats faits d'autres jours » n'a pas pu se mesurer", (T.BARRE_FILTRE_LARGE,)),
            "non retenue faute de preuve : trop peu de placements distincts du jour au hasard des 70 % pour que p puisse passer sous la largeur "
            "(règle des placements du juge, A-1471)":
                ("trop peu de dates sont possibles pour le comparer à des achats faits d'autres jours", (T.BARRE_FILTRE_LARGE,)),
            T.RAISON_P70: ("le contrôle « gain dû à la chance » n'a pas pu se mesurer", (T.BARRE_NON_MESURABLE,)),
            T.RAISON_ZERO: ("il n'a rien acheté pendant les années de réglage", (T.BARRE_NON_MESURABLE,)),
            T.RAISON_CASE_VIDE: ("une mesure exigée manque", (T.BARRE_E4_3, T.BARRE_GAIN))}
    raisons = [r for x in re.findall(r"^  NON MESURABLE — (.*) : \d+ version", sortie, re.M) for r in x.split(" ; ")]
    if muets:
        mots[T.RAISON_HASARD_70] = (next(iter(muets)), (T.BARRE_FILTRE_LARGE,))
    dites = [mots.get(r, (r, (T.BARRE_NON_MESURABLE,))) for r in raisons]
    return " ; ".join([barres[b] for b in manquees if not any(b in quoi for _m, quoi in dites)] + [m for m, _quoi in dites])


def decision_du_tri(sortie, essayees, retenues):
    """Rend la phrase « Décision du tri », avec sa raison.

    ① RÔLE — Dire la décision à côté de ce qui la fonde : tous les signaux.
    ② CONTEXTE D'APPEL — `texte_court`.
    ③ ENTRÉE — `sortie` : le texte écrit par TRIER_LES_VARIANTES.py, ou None · `essayees`, `retenues` : combien de réglages essayés, retenus.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une phrase.
      [rend: 1]
    ⑥ TRAITEMENT — `raison_du_tri`, sauf si tout est retenu.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-505 : le tri et l'examen final n'utilisent que tous les signaux (Jean-Luc, 27-12-2026 à 12h50).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    debut = "Décision du tri, avec tous les signaux : "
    if essayees == retenues:
        return debut + ("retenu." if essayees == 1 else "tous retenus.")
    raison = raison_du_tri(sortie, essayees, retenues)
    lien = " ; " if raison == RAISON_ABSENTE or essayees > 1 else ", parce qu'" if raison.startswith(("il ", "un")) else ", parce que "
    return debut + ("pas retenu" if essayees == 1 else "aucun retenu" if not retenues else "%s retenu%s" % (nombre(retenues), "s" if retenues > 1 else "")) + lien + raison + "."


def decision_sans_redite(decision, dites):
    """Rend la décision du tri sans répéter une raison que la fiche vient de donner.

    ① RÔLE — Une même raison se lit une fois (superviseur du 29-12-2026, tour 2).
    ② CONTEXTE D'APPEL — `texte_court`, pour un seul réglage.
    ③ ENTRÉE — `decision` : la phrase de `decision_du_tri` · `dites` : les lignes déjà écrites.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la phrase. Exemple : « pas retenu, parce que le contrôle … ne conclut pas. » → « pas retenu, pour la raison
      ci-dessus. ».
      [rend: 1]
    ⑥ TRAITEMENT — la raison qui suit « parce que » est comparée, sans casse, aux lignes des limites ; égale à l'une : renvoi ; sinon la phrase entière.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Elle se lisait trois fois.
    ⑨ CE QUI CLOCHE — Deux raisons jointes ne sont pas raccourcies.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    debut, _, raison = decision.partition(", parce qu")
    raison = raison.removeprefix("e ").removeprefix("'")
    return debut + ", pour la raison ci-dessus." if raison and ("• " + raison).lower() in [x.lower() for x in dites] else decision


# UNE VENTE EN FIN DE DURÉE N'EST PAS TOUJOURS À LA DATE PRÉVUE (superviseur du 29-12-2026, P2) : une action suspendue ce jour-là se vend
# à la reprise, et les cours qui s'arrêtent avant la date vendent au dernier jour ; les deux portent le même motif, « HORIZON ».
VENDU_A_LA_DATE = "Vendu à la date prévue, ou au plus près (action suspendue, fin des cours),"
# CE QUE LE CONTRÔLE « CONTRE UN PLACEMENT SANS IDÉE » JUGE MAL (superviseur R-759 du 29-12-2026, tour 2 ; cours INVENTÉS ; A-1668)
FAMILLES_MAL_JUGEES = (
    "À savoir sur le contrôle « contre un placement sans idée » : ses limites, mesurées sur des cours inventés. Il ne conclut pas 26 à 34 fois "
    "sur 100 pour une règle honnête qui achète des actions très tombées (15 % sous leur moyenne de 200 jours), et 97 à 98 fois sur 100 "
    "pour une règle qui achète des actions très agitées, à la durée d'un examen. Il accepte 12 à 13 fois sur 100, au lieu de 5, une règle qui achète "
    "les plus hauts et suit la tendance, sur 20 ans et dans un marché à longues hausses et longues baisses ; à la durée d'un examen : 4,8.")


def bloc_tous(m):
    """Rend le bloc « tous les signaux » du message court.

    ① RÔLE — Mettre en premier ce qui juge la règle.
    ② CONTEXTE D'APPEL — `texte_court`.
    ③ ENTRÉE — `m` : les mesures en jetons illimités.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes.
      [rend: 1]
    ⑥ TRAITEMENT — les phrases du relecteur du 27-12-2026, plus le gain par an ; une mesure absente retire sa phrase.
    ⑦ UNITÉ — écrite.
    ⑧ POURQUOI — R-505 ; Jean-Luc, 27-12-2026 à 12h50.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    n, titre = nombre, "1. TOUS LES SIGNAUX — pour juger la règle."
    if not m["operations"]:
        return [titre + " Aucun achat."]
    pire = lambda c: "" if m[c] is None else " (au pire %s €)" % n(m[c], 0, True)
    return ["%s %s achat%s." % (titre, n(m["operations"]), "s" if m["operations"] >= 2 else ""),
            "• Réussite %s %% (au pire %s %%)%s." % (n(m["taux_reussite_pct"], 1), n(m["taux_reussite_borne_basse_pct"], 1),
                "" if m["point_mort_constate_pct"] is None else " ; il faut %s %% pour ne pas perdre" % n(m["point_mort_constate_pct"], 1)),
            "• Gain moyen par achat : %s €%s. Gain par an : %s €%s." % (n(m["gain_moyen_eur"], 0, True), pire("gain_moyen_borne_basse_eur"),
                n(m["gain_net_par_an_eur"], 0, True), pire("gain_net_par_an_borne_basse_eur")),
            "• Personne ne pourrait tout acheter : il faudrait jusqu'à %s € en même temps." % n(100000 * m["positions_en_meme_temps"])]


def bloc_court(m, tp):
    """Rend les six indicateurs d'un réglage, en une seule position, pour le message court.

    ① RÔLE — Ce que Jean-Luc lit de chaque réglage : réussite, jours pour l'objectif, fréquence des gains, gain, plus forte
      baisse, pertes d'affilée.
    ② CONTEXTE D'APPEL — `texte_court`.
    ③ ENTRÉE — `m` : les mesures en un jeton ; `tp` : l'objectif, en fraction, une vente sur signal ou « sans objectif ». Exemples :
      « 0.04 », « clôture > MM5 », « sans objectif ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes.
      [rend: 1]
    ⑥ TRAITEMENT — le modèle du superviseur du 23-12-2026, ligne à ligne ; une mesure absente retire sa phrase.
    ⑦ UNITÉ — écrite.
    ⑧ POURQUOI — Relecture du 23-12-2026 : 103 lignes sur un téléphone ne se lisent pas.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not m["operations"]:
        return ["Aucun achat."]
    n, delai = nombre, m[C.jours_pour_atteindre_l_objectif]
    pluriel = lambda x, mot: "%s %s%s" % (n(x), mot, "s" if round(x) >= 2 else "")
    signal = COMMUN.lire_vente_sur_signal(tp)
    sans_objectif = COMMUN.est_le_mot_de_l_objectif_aucun(tp)   # A-1666
    objectif = "" if signal or sans_objectif else "+%s %%" % n(100 * float(tp), 1).removesuffix(",0")
    fin = " Les autres gains viennent de ventes en fin de durée." if m["gagnantes_en_fin_de_duree"] else ""
    if signal:
        deux = "Vendu sur le signal %s fois sur 100." % n(m["sorties_autres_pct"])
    elif sans_objectif:
        deux = "%s %s fois sur 100." % (VENDU_A_LA_DATE, n(m["sorties_duree_pct"]))
    elif delai is None:
        deux = "Objectif de %s jamais atteint.%s" % (objectif, fin.replace("autres ", ""))
    else:
        deux = "Objectif de %s atteint %s fois sur 100, et la moitié de ces fois %s.%s" % (
            objectif, n(m["sorties_objectif_pct"]),
            "en %s de bourse ou moins" % pluriel(delai, "jour") if delai else "le jour même de l'achat", fin)
    mois = m["jours_du_pire_creux"] and m["jours_du_pire_creux"] / 30.4
    baisse = "aucune" if not m["pire_creux_eur"] else "%s €, %s" % (
        n(-m["pire_creux_eur"]), "pas encore rattrapée à la fin" if m["pire_creux_rattrape"] != "OUI" else
        "rattrapée en %s mois" % n(mois) if mois >= 1 else "rattrapée en moins d'un mois")
    achats = "(%s en tout)" % pluriel(m["operations"], "achat")
    pire = m["gain_net_par_an_borne_basse_eur"]
    o = ["• Réussite : %s %% (au pire %s %%).%s" % (
             n(m["taux_reussite_pct"], 1), n(m["taux_reussite_borne_basse_pct"], 1),
             "" if m["point_mort_constate_pct"] is None else
             " Il faut %s %% pour ne pas perdre d'argent." % n(m["point_mort_constate_pct"], 1)),
         "• " + deux,
         "• Aucun gain %s." % achats if m["jours_entre_deux_gains"] is None else
         "• Un gain tous les %s environ %s." % (pluriel(m["jours_entre_deux_gains"], "jour"), achats),
         "• Gain : %s € par an.%s" % (n(m["gain_net_par_an_eur"], 0, True),
                                       "" if pire is None else " Au pire : %s € par an." % n(pire, 0, True)),
         "• Plus forte baisse du compte : %s." % baisse,
         "• Pertes d'affilée : %s au plus." % n(m["plus_longue_serie_de_pertes"])]
    if m["positions_jamais_vendues"]:
        o.append("⚠️ Pas encore vendues à la fin : %s, comptées au dernier cours (%s €)." % (
            n(m["positions_jamais_vendues"]), n(m["gain_net_jamais_vendues_eur"], 0, True)))
    return o


def lignes_de_la_fourchette(lignes):
    """Rend, en français simple, la fourchette selon le jour de départ.

    ① RÔLE — Dire ce qu'on aurait pu vivre en commençant un autre jour, et ce que cela ne prouve pas.
    ② CONTEXTE D'APPEL — `texte_court`, juste après `bloc_court` ; `texte_detaille`.
    ③ ENTRÉE — `lignes` : celles de `fourchettes` ; vide si elles n'ont pas été mesurées.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes, vide sans fourchette.
      [rend: 1]
    ⑥ TRAITEMENT — la plus longue durée d'abord ; une période trop courte se dit ; puis le rappel, avec le nombre de périodes
      séparées de la plus longue durée mesurée.
    ⑦ UNITÉ — écrite ; euros à la centaine : à l'unité, ils paraîtraient plus sûrs qu'ils ne sont.
    ⑧ POURQUOI — Des milliers de départs qui se recouvrent se liraient comme des milliers de preuves : 18 ans ne contiennent que
      3 fois 5 ans.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    n, o, mesurees = nombre, [], []
    ans = lambda l: "%s an%s" % (n(l["duree_ans"]), "s" if l["duree_ans"] >= 2 else "")
    for l in sorted(lignes, key=lambda l: -l["duree_ans"]):
        if l.get("normal_eur") is None:
            o.append("Selon le jour où l'on commence (%s) : non mesuré, la période est trop courte." % ans(l))
            continue
        d = l["departs_essayes"]
        o.append("Selon le jour où l'on commence (%s jour%s essayé%s, %s), par an : mauvais cas %s €, cas normal %s €, bon cas %s €. %s départs sur 100 perdent." % (
            n(d), *(("s" if d >= 2 else "",) * 2), ans(l),
            *(n(round(l[c], -2), 0, True) for c in ("mauvais_eur", "normal_eur", "bon_eur")), n(l["departs_perdants_pct"])))
        mesurees.append(l)
    if mesurees:
        o.append("Mauvais cas : 1 départ sur 20 fait pire. Bon cas : 1 sur 20 fait mieux. La position ouverte à la fin est comptée jusqu'à sa vente. Ces départs se recouvrent : la période ne "
                 "contient que %s fois %s sans recouvrement. Cela ne prouve aucun gain." % (
                     n(mesurees[0]["periodes_separees"]), ans(mesurees[0])))
    return o


def avertissement_du_hasard(r):
    """Rend la ligne qui dit que le contrôle du hasard est trop sévère pour ce réglage, s'il achète surtout dans l'agitation.

    ① RÔLE — Écrire dans la fiche la limite acceptée par Jean-Luc le 28-12-2026 à 23h02 (A-1668).
    ② CONTEXTE D'APPEL — `lignes_du_seul_reglage` ; `limites_du_hasard`, pour chaque réglage montré ; les épreuves.
    ③ ENTRÉE — `r` : la ligne du réglage au tableau des résultats (colonnes des opérations par type, météo du jour même).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste d'une ligne, ou vide.
      [rend: 1]
    ⑥ TRAITEMENT — les comptes par type → `MODULE_JUGEMENT.avertissement_de_l_agitation`, la seule règle (R-708).
    ⑦ UNITÉ — Achats.
    ⑧ POURQUOI — Un lecteur qui voit un refus doit savoir que le contrôle peut se tromper dans ce cas.
    ⑨ CE QUI CLOCHE — Un tableau sans ces colonnes ne dit rien.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import MODULE_JUGEMENT as J
    par_type = {t: r.get(C.colonne_par_type("operations", "jour_meme", t)) for t in C.TYPES_DE_MARCHE_ADMIS if t != "INCONNU"}
    texte = J.avertissement_de_l_agitation({t: int(n) for t, n in par_type.items() if (n or "").strip().isdigit()})
    return ["• %s." % texte] if texte else []


def limites_du_hasard(r):
    """Rend les limites de la comparaison au hasard qui touchent CE réglage : trop sévère, ou sans conclusion.

    ① RÔLE — Les deux limites de Jean-Luc dans toute fiche concernée, quel que soit le nombre de réglages.
    ② CONTEXTE D'APPEL — `texte_court` et `texte_detaille`, pour chaque réglage montré quand plusieurs ont été essayés.
    ③ ENTRÉE — `r` : sa ligne au tableau des résultats.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste de lignes, vide si rien n'est à dire.
      [rend: 1]
    ⑥ TRAITEMENT — probabilité mesurée à météo égale → `avertissement_du_hasard` ; sinon la raison, par `limite_en_clair`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecture du 29-12-2026, D1 : seule la fiche d'un réglage unique les écrivait.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import TRIER_LES_VARIANTES as T
    if r.get(C.COLONNE_P_HASARD_70) and r.get(C.COLONNE_TIRAGES_HASARD_70) == C.SANS_TIRAGE_A_METEO_EGALE:
        return avertissement_du_hasard(r)
    clair = limite_en_clair(T.raison_du_hasard_non_mesure(r))
    return ["• %s." % (clair[0].upper() + clair[1:])]


def lignes_du_seul_reglage(r):
    """Rend, pour une grille d'UN SEUL réglage, ce que la chance et le jour au hasard en disent.

    ① RÔLE — Remplacer à la lecture la condition « p70 < 1 ÷ N », sans force quand N = 1.
    ② CONTEXTE D'APPEL — `texte_court`, quand une seule version a été essayée.
    ③ ENTRÉE — `r` : sa ligne au tableau des résultats (cases gain_net_euros_70, p70, p_hasard_70, tirages_hasard_70,
      types_perdants_70, raison_e4_2_70).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes.
      [rend: 1]
    ⑥ TRAITEMENT — p70 comparée au repère C.REPERE_DE_LA_CHANCE ; p_hasard_70 à météo égale, avec l'avertissement de l'agitation s'il y a
      lieu ; mesurée par l'ancien calcul, elle se dit « ancien calcul, à refaire » (A-1668) ; une case vide se dit, avec sa raison.
    ⑦ UNITÉ — probabilités ; tirages ; tous les signaux joués, et non une seule position.
    ⑧ POURQUOI — A-1656 (Jean-Luc, 25-12-2026) : la règle du livre se joue avec un seul réglage. RIEN ICI NE DÉCIDE.
    ⑨ CE QUI CLOCHE — Le repère 0,05 est l'usage courant, choisi par le Chat ; le juge, lui, exigera 0,05 ÷ k.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    p, h, t = r[C.COLONNE_P70], r[C.COLONNE_P_HASARD_70], r[C.COLONNE_TIRAGES_HASARD_70]
    repere = nombre(C.REPERE_DE_LA_CHANCE, 2)
    o = ["• Avec un seul réglage, le tri n'exige presque rien contre la chance. Il exige que la comparaison avec un placement sans idée soit mesurée."]
    if float(r["gain_net_euros_70"]) <= 0:
        o.append("• Gain dû à la chance : sans objet, il perd de l'argent quand tous les signaux sont joués.")
    elif p:
        o.append("• Gain dû à la chance : probabilité %s, %s de %s%s." % (
            nombre(float(p), 3), *(("sous le repère", repere, "") if float(p) < C.REPERE_DE_LA_CHANCE else
                                   ("au-dessus du repère", repere, " : la chance peut suffire à l'expliquer"))))
    else:
        o.append("• Gain dû à la chance : non mesuré.")
    if h and t == C.SANS_TIRAGE_A_METEO_EGALE:
        o.append("• Contre un placement sans idée, fait dans la même météo du marché : probabilité %s d'arriver à ce résultat sans talent "
                 "(repère %s)." % (nombre(float(h), 3) if float(h) >= 0.0005 else "de moins de 0,001", repere))
        o += avertissement_du_hasard(r)
    elif h and t:
        o.append("• Contre un placement sans idée : à refaire. Ce tableau porte l'ancien calcul, qui acceptait trop de fausses stratégies.")
    else:
        o += limites_du_hasard(r)
    perdants = r[C.COLONNE_DES_TYPES_PERDANTS_70]
    o.append("• Types de marché où il perd à coup sûr : %s." % (perdants or "non mesuré"))
    autre = (r[C.COLONNE_RAISON_E4_2_70] or "").partition("hasard : ")[0].strip(" ;")      # celle du hasard est déjà dite, en clair
    if autre:
        o.append("• Raison du non mesuré : %s." % autre)
    return o


def texte_court(nom, fiches, rangs, versions_essayees, retenues, detail, seul=None, sortie_du_tri=None, resultats=None):
    """Rend le message que Jean-Luc reçoit avec le verdict : deux réglages au plus, sur un téléphone.

    ① RÔLE — Dire ce que vaut la stratégie : tous les signaux d'abord, qui la jugent ; une position ensuite, pour information.
    ② CONTEXTE D'APPEL — `main` ; imprimé par `LANCER_UNE_STRATEGIE.rendre_la_fiche`.
    ③ ENTRÉE — `nom` : celui du registre ; `fiches` : la liste des (réglage, rôles, {comptabilité : mesures, FOURCHETTE : ses lignes}, signaux sans
      CCI), vide si la stratégie n'a rien acheté ; `rangs` : les identifiants rangés par `classer` ; `versions_essayees` ;
      `retenues` : leur nombre ; `detail` : le nom du fichier détaillé ; `seul` : la ligne de résultats de l'unique
      version essayée, ou None quand il y en a plusieurs ; `sortie_du_tri` : ce que le tri a
      écrit, ou None ; `resultats` : {identifiant : ligne du tableau des résultats}, ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte.
      [rend: 1]
    ⑥ TRAITEMENT — l'en-tête ; le premier de `rangs` : tous les signaux (`bloc_tous`), la décision du tri et sa raison, puis une position, sa
      fourchette selon le jour de départ et les deux limites de Jean-Luc (à prix fixé, rien des trois : UNE_POSITION_A_PRIX_FIXE) ;
      l'origine ; « EN CLAIR », la même phrase dans tous les cas. Un seul bloc si les deux sont le même réglage, sans
      l'avertissement « après coup » : l'origine n'a pas été choisie après coup.
    ⑦ UNITÉ — écrite.
    ⑧ POURQUOI — « LE MOINS MAUVAIS RÉGLAGE » et non « le meilleur » quand rien n'est retenu : « meilleur » ferait croire
      qu'il est bon. « Gagnant » ne s'écrit jamais d'un réglage : ces années ne prouvent rien, et la
      fiche, faite avant l'examen, s'imprime parfois après lui sans en connaître le résultat.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    n = nombre
    tete = "FICHE — %s (simulation)" % nom
    if not fiches:
        return "%s\nAucun achat pendant les années mesurées : ni réussite ni durée à montrer.\n" % tete
    mois = lambda d: "%s %s" % (MOIS[int(d[5:7]) - 1], d[:4])
    premier = fiches[0][2][C.UN_JETON]
    o = [tete, "Un seul réglage essayé : %s." % ("il est retenu" if retenues else "il n'est pas retenu") if seul else
         "%s réglages essayés : %s." % (n(versions_essayees), "aucun n'est retenu" if not retenues else
                                             "1 est retenu" if retenues == 1 else "%s sont retenus" % n(retenues)),
         "Période mesurée : %s à %s." % (mois(premier["periode_debut"]), mois(premier["periode_fin"])),
         "Comment lire : TOUS LES SIGNAUX servent à juger la règle. Le tri et l'examen final n'utilisent qu'eux. Frais payés." if a_prix_fixe(premier) else
         "Comment lire : TOUS LES SIGNAUX servent à juger la règle. Le tri et l'examen final n'utilisent qu'eux. UNE POSITION montre ce qu'on "
         "aurait vécu avec 100 000 €. C'est une information : elle n'écarte aucune stratégie. Frais payés.",
         "« Au pire » = estimation prudente, qui tient compte de la chance."]
    decision = decision_du_tri(sortie_du_tri, versions_essayees, retenues)
    if not seul:
        o.insert(2, decision)
    par_id = {f[0]["id_version"]: f for f in fiches}
    choisi = ("le réglage retenu" if retenues == 1 else "un des %s réglages retenus" % n(retenues)) if retenues else "le moins mauvais réglage"
    montres = []
    if rangs:
        f = par_id[rangs[0]]
        montres.append((choisi + " : celui d'origine" if ORIGINE in f[1] else choisi, f))
    montres += [("le réglage d'origine" + (", retenu lui aussi" if RETENUE in f[1] else "") if ORIGINE in f[1] else "réglage demandé " + f[0]["id_version"], f) for f in fiches
                if {ORIGINE, DEMANDEE} & set(f[1]) and f[0]["id_version"] not in rangs[:1]]
    for titre, (v, roles, mesures, _sans) in montres:
        m, tous = mesures[C.UN_JETON], mesures[C.JETONS_ILLIMITES]
        o += ["", titre[:1].upper() + titre[1:] if DEMANDEE in roles else titre.upper()] + reglage(v) + bloc_tous(tous)
        if seul:
            o += lignes_du_seul_reglage(seul) if tous["operations"] else []
            o += [decision_sans_redite(decision, o)]
        elif tous["operations"] and v["id_version"] in (resultats or {}):
            o += limites_du_hasard(resultats[v["id_version"]])
        if a_prix_fixe(m):
            o.append(UNE_POSITION_A_PRIX_FIXE)
            if v["id_version"] in rangs and ORIGINE not in roles:
                o.append("⚠️ Choisi après coup, sur tous les signaux : ses chiffres sont embellis.")
            continue
        o += ["2. UNE POSITION À LA FOIS — pour information. On ne prend qu'une partie des signaux. Une perte ici ne veut pas dire que la "
              "règle est mauvaise."] + bloc_court(m, v["tp"])
        o += lignes_de_la_fourchette(mesures.get(FOURCHETTE, ())) if m["operations"] else []
        if (v["id_version"] in rangs or seul) and m["operations"]:
            reussite, creux = limites(m)
            o.append("Vos limites pour jouer en direct. Elles serviront plus tard, à choisir parmi les stratégies validées : réussite au pire d'au moins %d %% → %s ; baisse du compte d'au plus %s € dans 19 cas sur 20, sur 5 ans → %s (%s)." % (
                C.FICHE_PLANCHER_DE_REUSSITE_PCT, "OUI" if reussite else "NON", n(C.FICHE_CREUX_AU_PLUS_EUR),
                "OUI" if creux else "NON", "non mesurée" if m["creux_1_sur_20_sur_5_ans_eur"] is None else
                n(m["creux_1_sur_20_sur_5_ans_eur"]) + " €"))
            if ORIGINE not in roles:
                o.append("⚠️ Choisi après coup parmi %d réglage%s présélectionné%s et comparé%s : ses chiffres sont embellis." % (
                    (len(rangs),) + ("s" if len(rangs) > 1 else "",) * 3))
    if not seul and not rangs and any(ORIGINE in f[1] for f in fiches):
        o += ["", "Aucun autre réglage à montrer : aucun n'a un stop, une durée limitée et au moins %d achats."
              % C.FICHE_OPERATIONS_AU_MOINS]
    o += ["", "EN CLAIR : cette fiche ne prouve aucun gain. Elle ne montre que les années de réglage ; seul l'examen final des "
              "réglages retenus, sur les années récentes, décide.",
          "Tous les autres chiffres : fichier %s." % detail]
    return "\n".join(o) + "\n"


def bloc(m):
    """Rend toutes les lignes d'une comptabilité, pour le texte détaillé.

    ① RÔLE — Garder en mots tout ce que le message court laisse de côté.
    ② CONTEXTE D'APPEL — `texte_detaille`.
    ③ ENTRÉE — `m` : une ligne de C.FICHE_COMPLETE, valeurs non arrondies.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes.
      [rend: 1]
    ⑥ TRAITEMENT — une idée par ligne.
    ⑦ UNITÉ — écrite à côté de chaque nombre.
    ⑧ POURQUOI — Kelly, Sortino et Calmar ne sont que là, dits « pour comparer » : sans repère, ils se liraient comme un
      conseil de mise. A-788 les dit « affichés » : ils le sont, ici.
    ⑨ CE QUI CLOCHE — En jetons illimités, le montant du pire creux est pris opération par opération et sa durée jour par jour
      (1 779 € d'écart sur 419 400 pour la 0862) : défaut consigné à sa source, MESURER_LES_INDICATEURS.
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
    creux = "aucun" if not m["pire_creux_eur"] else "%s €, %s après le plus haut" % (
        n(-m["pire_creux_eur"]), ("rattrapée %s" if m["pire_creux_rattrape"] == "OUI" else "toujours pas rattrapée à la fin, %s") %
        calendrier(m["jours_du_pire_creux"]))
    gagne, perd, pire = m["gagnante_moyenne_eur"], m["perdante_moyenne_eur"], m["gain_net_par_an_borne_basse_eur"]
    if COMMUN.lire_vente_sur_signal(m.get("tp")):   # A-645 : pas d'objectif, et « autre sortie » EST le signal
        ventes = ["• Vendu sur le signal %s sur 100, au stop %s, en fin de durée %s." % (
            fois("sorties_autres_pct"), fois("sorties_stop_pct"), fois("sorties_duree_pct"))]
    elif COMMUN.est_le_mot_de_l_objectif_aucun(m.get("tp")):   # A-1666 : ni objectif ni signal, la durée vend
        ventes = ["• %s %s sur 100, au stop %s." % (VENDU_A_LA_DATE, fois("sorties_duree_pct"), fois("sorties_stop_pct"))]
    else:
        ventes = ["• Objectif jamais atteint." if m[j] is None else
              "• Objectif atteint %s sur 100 : la moitié en %s au plus, 9 sur 10 en %s au plus, %s en moyenne." % (
                  fois("sorties_objectif_pct"), jours(m[j]), jours(m[j + "_9_sur_10"]), n(m[j + "_moyenne"], 1)),
              "• Sinon : stop %s, durée finie %s%s. Gains venus d'une vente en fin de durée : %s." % (
                  fois("sorties_stop_pct"), fois("sorties_duree_pct"),
                  ", autre sortie %s" % fois("sorties_autres_pct") if m["sorties_autres_pct"] > 1e-9 else "",
                  n(m["gagnantes_en_fin_de_duree"]))]
    lignes = ["• Réussite : %s %% ; au pire %s %%.%s" % (
                  n(m["taux_reussite_pct"], 1), n(m["taux_reussite_borne_basse_pct"], 1),
                  "" if m["point_mort_constate_pct"] is None else
                  " Il faut %s %% pour ne pas perdre d'argent." % n(m["point_mort_constate_pct"], 1)),
              *ventes,
              "• %s opération%s, %s par mois%s." % (
                  n(m["operations"]), "s" if m["operations"] >= 2 else "", n(m["operations_par_mois"], 1),
                  " ; aucun gain" if m["jours_entre_deux_gains"] is None else
                  " ; un gain tous les %s" % calendrier(m["jours_entre_deux_gains"], 1)),
              "• Gain moyen : %s € par opération%s." % (
                  n(m["gain_moyen_eur"], 0, True), "" if m["gain_moyen_borne_basse_eur"] is None else
                  " ; au pire %s €" % n(m["gain_moyen_borne_basse_eur"], 0, True)),
              "• Par an : %s €%s, avec jusqu'à %s € engagés en même temps." % (
                  n(m["gain_net_par_an_eur"], 0, True), "" if pire is None else " ; au pire %s €" % n(pire, 0, True),
                  n(100000 * m["positions_en_meme_temps"])),
              "• %s ; %s." % ("Aucune gagnante" if gagne is None else "Une gagnante rapporte %s €" % n(gagne, 0, True),
                              "aucune perdante" if perd is None else "une perdante coûte %s €" % n(perd, 0, True)),
              "• Plus forte baisse du compte : %s." % creux,
              "• Pertes d'affilée, au plus : %s." % n(m["plus_longue_serie_de_pertes"]),
              "• Action gardée : la moitié %s au plus ; %s en moyenne." % (
                  jours(m["jours_de_garde"]), n(m["jours_de_garde_moyenne"], 1))]
    notes = [(t, m[c]) for t, c in (("Kelly", "kelly"), ("Sortino", "sortino"), ("Calmar", "calmar")) if m[c] is not None]
    if notes:
        lignes.append("• Notes pour comparer, pas un conseil de mise (plus haut, mieux) : %s." % " · ".join(
            "%s %s" % (t, n(x, 3)) for t, x in notes))
    if m["creux_1_sur_20_sur_5_ans_eur"] is not None:
        lignes.append("• Baisse probable du compte (dépassée 1 fois sur 20 en 5 ans) : %s €." % n(m["creux_1_sur_20_sur_5_ans_eur"]))
    if m["positions_jamais_vendues"]:
        lignes.append("• ⚠️ Jamais vendues à la fin des cours : %s, comptées au dernier cours : %s €." % (
            n(m["positions_jamais_vendues"]), n(m["gain_net_jamais_vendues_eur"], 0, True)))
    return lignes


def texte_detaille(nom, sid, essai, fiches, rangs, parmi, resultats=None):
    """Rend le texte détaillé : tous les réglages rejoués, dans les deux comptabilités.

    ① RÔLE — Garder ce que le message court ne dit pas, et comment le réglage montré a été choisi.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `nom`, `sid`, `essai` ; `fiches` et `rangs` : comme pour `texte_court` ; `parmi` : combien de réglages
      pouvaient être présélectionnés, ou None (réglages demandés) ; `resultats` : comme pour `texte_court`.
    ④ CONDITIONS D'ENTRÉE — Au moins une fiche.
    ⑤ SORTIE — UNE valeur : le texte.
      [rend: 1]
    ⑥ TRAITEMENT — l'en-tête et la règle du choix, puis un réglage par partie : ceux de `rangs` dans l'ordre, puis les autres.
    ⑦ UNITÉ — écrite.
    ⑧ POURQUOI — La limite du choix (« parmi les présélectionnés, pas parmi tous ») doit se lire à côté de ses chiffres.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    n, m0 = nombre, fiches[0][2][C.UN_JETON]
    o = ["DÉTAIL DE LA FICHE — %s (%s, essai %s ; simulation)" % (nom, sid, essai),
         "Séances du %s au %s. Les années d'examen n'entrent dans aucun chiffre." % (m0["periode_debut"], m0["periode_fin"])]
    if rangs and a_prix_fixe(m0):
        o += ["COMMENT LE RÉGLAGE MONTRÉ EST CHOISI : dans l'ordre du tableau des résultats, tous les signaux joués : d'abord une réussite au pire d'au "
              "moins %d %%, puis le plus fort gain. Aucun classement en une seule position : elle n'est pas mesurée." % C.FICHE_PLANCHER_DE_REUSSITE_PCT]
    elif rangs:
        o += ["COMMENT LE RÉGLAGE MONTRÉ EST CHOISI : %s, %d sont présélectionnés sur le tableau des résultats (tous les signaux "
              "joués), rejoués, puis classés en une seule position : réussite au pire d'au moins %d %%, baisse probable d'au plus "
              "%s €, puis le plus fort gain par an au pire. À gain égal : la plus petite baisse, puis la meilleure réussite. « Égal » "
              "veut dire ici exactement le même gain ; Jean-Luc a décidé plus large le 14-11-2026 (A-797) : deux gains trop proches "
              "pour être départagés. Ce test n'est pas encore fait. Les autres n'ont pas été mesurés en une seule position : l'un d'eux "
              "pourrait faire mieux. Si aucun ne passe les limites, le même ordre s'applique (choisi par le Chat, non décidé)."
              % ("sur %s réglage%s possible%s" % ((n(parmi),) + ("s" if parmi > 1 else "",) * 2), len(rangs),
                 C.FICHE_PLANCHER_DE_REUSSITE_PCT, n(C.FICHE_CREUX_AU_PLUS_EUR))]
    place = lambda f: rangs.index(f[0]["id_version"]) if f[0]["id_version"] in rangs else len(rangs)
    for v, roles, mesures, sans_cci in sorted(fiches, key=place):
        i, m = v["id_version"], mesures[C.UN_JETON]
        titres = (["CLASSÉ %d SUR %d" % (rangs.index(i) + 1, len(rangs))] if i in rangs else []) + [
            t for r, t in ((ORIGINE, "RÉGLAGE D'ORIGINE"), (RETENUE, "RETENU PAR LE TRI"), (DEMANDEE, "RÉGLAGE DEMANDÉ")) if r in roles]
        o += ["", "%s — %s" % (i, " · ".join(titres))] + reglage(v)
        if i in rangs and ORIGINE not in roles:
            o.append("⚠️ Comparé après coup : ses chiffres sont embellis, ce n'est pas une preuve.")
        o += ["TOUS LES SIGNAUX JOUÉS — pour juger la règle"] + bloc(mesures[C.JETONS_ILLIMITES])
        o += limites_du_hasard(resultats[i]) if i in (resultats or {}) else []
        if a_prix_fixe(m):
            o.append(UNE_POSITION_A_PRIX_FIXE)
            continue
        o += ["UNE SEULE POSITION À LA FOIS — pour information, n'écarte aucune stratégie"] + bloc(m) + [
            "• " + x for x in lignes_de_la_fourchette(mesures.get(FOURCHETTE, ())) if m["operations"]]
        o.append("• Limites de Jean-Luc pour jouer en direct, après validation : réussite %s, baisse probable %s." % tuple("OUI" if x else "NON" for x in limites(m)))
        if sans_cci:
            o.append("• Signaux laissés de côté en une seule position, faute de pouvoir les départager : %s." % n(sans_cci))
    o += ["", FAMILLES_MAL_JUGEES]
    o += ["", "La baisse du compte se compte à chaque vente : elle ignore les pertes des positions encore ouvertes. « Au pire » : à "
              "95 % de confiance, le niveau déjà employé par le juge. Tous les frais sont payés."]
    return "\n".join(o) + "\n"


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — Lire les arguments, enchaîner, convertir les refus en codes.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` : voir l'usage.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
      [rend: 1]
    ⑥ TRAITEMENT — ⑥ de l'en-tête ; les fichiers sont écrits à la fin, par remplacement.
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
        lignes, fiches, parmi, rangs, nom = [], [], None, [], (C.fiches_du_registre(os.path.join(
            racine, *C.REGISTRE_DES_STRATEGIES.split("/"))).get(lue["sid"]) or {}).get("nom") or lue["sid"]
        if not vide:
            versions, resultats = lue["versions"], lue["resultats"]
            origine, cinq, parmi = choisir(versions, resultats, lue["retenues"])
            choisies = [(i, [r for r, vrai in ((ORIGINE, i == origine), (RETENUE, i in lue["retenues"]),
                                               (PRESELECTIONNEE, i in cinq)) if vrai])
                        for i in [origine] + [i for i in cinq if i != origine]]
            if voulues:
                cinq, choisies, parmi = [], [(i, [DEMANDEE]) for i in voulues[0].split(",")], None
                if any(i not in resultats for i, _r in choisies):
                    raise V.Impossible("fiche : version inconnue dans %s" % voulues[0])
            import JOUER_LES_VERSIONS as JV
            for idv, roles in choisies:
                r, v = resultats[idv], versions[idv]
                p = rejouer(JV, racine, lue["combinatoire"], r["cours_joues"], idv, sortie)
                if p["frontiere"] != r["frontiere_70_30"]:   # R-505 : aucun chiffre dans ce message, il en viendrait
                    raise V.Impossible("fiche : la frontière des années d'examen n'est plus celle du tableau des résultats")
                confronter(idv, p["ops"], r)
                periode = (r["periode_debut"], p["derniere"])
                fixe = COMMUN.lire_achat_a_prix_fixe(v.get("entree")) is not None
                un, avec = (None, None) if fixe else en_un_jeton(p["ops"], p["cours"], p["seances"], racine)
                sans_cci = None if fixe else len(p["ops"]) - len(avec)
                mesures = {FOURCHETTE: [dict(l, id_version=idv, empreinte_des_resultats=lue["empreinte"])
                                        for l in (fourchettes_non_mesurees() if fixe else fourchettes(avec, p["seances"], racine))]}
                for compta, ops in ((C.JETONS_ILLIMITES, p["ops"]), (C.UN_JETON, un)):
                    m = dict.fromkeys(C.FICHE_COMPLETE)
                    m.update({"operations": C.NON_MESURE_A_PRIX_FIXE} if ops is None else
                             mesurer(p["MJ"], ops, compta, periode, p["seances"], racine))
                    m.update({c: v.get(c) or "" for c in ("id_version", "strategie", "essai", "tp", "sl", "horizon",
                                                          "quand_jouer")},
                             roles="+".join(roles), comptabilite=compta, periode_debut=periode[0], periode_fin=periode[1],
                             frontiere_70_30=p["frontiere"], versions_essayees=len(versions),
                             retenues_par_le_tri=len(lue["retenues"]), candidates_a_la_preselection=parmi,
                             signaux_sans_cci=sans_cci if compta == C.UN_JETON else 0,
                             empreinte_des_resultats=lue["empreinte"])
                    mesures[compta] = m
                    lignes.append(m)
                fiches.append((v, roles, mesures, sans_cci))
            rangs = list(cinq) if a_prix_fixe(fiches[0][2][C.UN_JETON]) else classer(
                {f[0]["id_version"]: f[2][C.UN_JETON] for f in fiches if f[0]["id_version"] in cinq})
            for l in lignes:
                l["rang_du_choix"] = rangs.index(l["id_version"]) + 1 if l["id_version"] in rangs else None
        base, depart = (os.path.join(sortie, "%s%s%s_%s" % (C.PREFIXE_D_UNE_FICHE_DEMANDEE if voulues else "", debut, lue["sid"], lue["essai"]))
                        for debut in (C.PREFIXE_DE_LA_FICHE, C.PREFIXE_DE_LA_FOURCHETTE))
        tables = [(base, C.FICHE_COMPLETE, lignes)] + (
            [(depart, C.FOURCHETTE_SELON_LE_DEPART, [l for f in fiches for l in f[2][FOURCHETTE]])] if fiches else [])
        for ou, champs, contenu in tables:
            with open(ou + ".csv.en_cours", "w", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, champs, lineterminator="\n")
                w.writeheader()
                w.writerows({c: "" if l.get(c) is None else l[c] for c in champs} for l in contenu)
        detail = base + C.SUFFIXE_DU_DETAIL + ".txt"
        t = texte_court(nom, fiches, rangs, len(lue["versions"]), len(lue.get("retenues", ())), os.path.basename(detail),
                        next(iter(lue["resultats"].values())) if not vide and not voulues and len(lue["versions"]) == 1 else None, lue.get("sortie_du_tri"), lue.get("resultats"))
        textes = {".txt": t}
        if fiches:
            textes[C.SUFFIXE_DU_DETAIL + ".txt"] = texte_detaille(nom, lue["sid"], lue["essai"], fiches, rangs, parmi, lue["resultats"])
        textes = {base + suffixe: contenu for suffixe, contenu in textes.items()}
        if lue.get("sortie_du_tri") and not voulues:
            textes[os.path.join(sortie, "%s%s_%s.txt" % (C.PREFIXE_DE_LA_SORTIE_DU_TRI, lue["sid"], lue["essai"]))] = lue["sortie_du_tri"]
        for f, contenu in textes.items():
            with open(f + ".en_cours", "w", encoding="utf-8") as fh:
                fh.write(contenu)
        ecrits = [ou + ".csv" for ou, _c, _l in tables] + list(textes)
        for f in ecrits:
            os.replace(f + ".en_cours", f)
    except Ecart as e:
        print("FICHE REFUSÉE : %s" % e)
        return 1
    except Exception as e:   # noqa: BLE001  R-734 : un empêchement, prévu ou non, ne passe jamais pour une fiche faite
        print("FICHE IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2
    print(t)
    print("ÉCRIT dans %s : %s" % (sortie, ", ".join(map(os.path.basename, ecrits))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
