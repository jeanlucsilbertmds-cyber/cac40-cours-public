#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DECOUPER_EN_TRANCHES — Mer 09-12-2026 (Paris), lot TRANCHES-GÉNÉRIQUES. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. Une épreuve à sabotages longue (chaque sabotage rejoue tous les cas) se joue sur GitHub en FAMILLE de
N tranches, une par machine, en même temps : la tranche K ne joue que sa part des sabotages, et les N parts réunies
font tous les sabotages, chacun une fois. Ce module est la SEULE découpe de ces épreuves : la lecture de l'option
« --tranche K N », le choix des éléments de la tranche, et le refus d'une tranche invalide. Les épreuves l'importent
au lieu d'écrire leur propre découpe.
Qui l'a demandé : Jean-Luc, le 09-12-2026 à 16h59, à propos de l'épreuve LivrerSabots (environ 1 h 30 d'un tenant sur
GitHub) : « tu vas le découper pour passer de 1h30 à 20 minutes… est-ce que tout est carré ? ». Pourquoi un module :
le jour même, la découpe existait déjà DEUX fois, écrite à la main — `tranche_des_sabotages` dans
tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py (lot TRANCHES, A-1147, 02-12-2026) et
`sabotages_de_la_tranche` dans tests/EPREUVES_DE_LA_GRILLE_R505_Ven_27-11-2026.py (lot TRANCHES-GRILLE, 09-12-2026) —
et elles avaient déjà divergé : l'épreuve de la grille refusait une tranche vide (code 2), celle de LIVRER jouait
alors TOUS les sabotages sans le dire (sa liste vide valait « pas de choix » ; lu dans son code, non rejoué). Deux
implémentations d'une même chose divergent toujours (R-708).

① RÔLE — Lire « --tranche K N » dans une ligne de commande, rendre les éléments de la tranche K sur N, et refuser
  (exception TrancheRefusee) une tranche illisible, hors bornes ou vide.
② CONTEXTE D'APPEL — Importé par une épreuve qui se joue en famille de tranches (aujourd'hui : l'épreuve de la grille
  R-505, famille « GrilleR505Sabot », et celle de LIVRER et INSTALLER, famille « LivrerSabots », de
  tests/LANCEMENT_DES_EPREUVES.json). L'épreuve est lancée sur GitHub par le circuit des épreuves longues, qui
  remplace « {k} » et « {n} » de la table par K et N (FABRIQUER_LE_CIRCUIT_PUBLIC.FORME_D_UNE_TRANCHE nomme la
  tranche, par exemple « LivrerSabotsT3 »). Aucun programme ne le lance seul.
③ ENTRÉE — Voir chaque fonction.
④ CONDITIONS D'ENTRÉE — Voir chaque fonction.
⑤ SORTIE — — (un module ; chaque fonction dit la sienne).
⑥ TRAITEMENT — Voir chaque fonction. La règle de découpe : l'élément de rang i (0, 1, 2… dans l'ordre de la liste)
  va à la tranche i mod N. Exemple réel : les 29 sabotages de la grille en 6 tranches → 5, 5, 5, 5, 5, 4.
⑦ UNITÉ — K, N : des tranches ; i : un rang dans la liste.
⑧ POURQUOI — Voir le sens en tête. Le rang modulo N, plutôt que des blocs contigus : un élément ajouté en fin de liste
  entre d'office dans une tranche (propriété, pas énumération), et les tranches s'équilibrent à un élément près.
⑨ CE QUI CLOCHE — L'équilibre est en NOMBRE d'éléments, pas en secondes : un sabotage qui fait attendre un délai
  coûte plus qu'un autre, et la tranche la plus lente fixe la durée de la famille. · D'autres découpes du même genre
  vivent encore ailleurs et ne passent PAS par ce module : tests/EPREUVES_DE_LA_PUBLICATION_AUTOMATIQUE_Mer_25-11-2026.py
  (« --tranche=K/N », K compté à partir de 1), tests/outils/jouer_une_part.py (`lots_de_la_part`, lots comptés à partir
  de 1), programmes/BANC_DES_STRATEGIES_SIMULEES.py (`tranche_des_idees`, idées E4-2 réparties autrement),
  tests/EPREUVES_PAR_PROPRIETES_DE_LA_CHAINE_Ven_20-11-2026.py (`famille_des_centaines`) ; et
  programmes/JOUER_LES_VERSIONS.py (`lire_la_tranche`, « --tranche=K/N ») découpe en blocs CONTIGUS, exprès (son
  assemblage suit l'ordre de la combinatoire). Consigné pour le BACKLOG, non corrigé ici (lot réduit).
⑩ EFFET — — (aucune écriture, aucun affichage).
⑪ TERMINAISON — — (un module ; chaque fonction rend la main ou lève). Aucun de ses appels ne peut ne pas revenir.
"""
import re

OPTION = "--tranche"          # l'option, en trois mots : « --tranche K N » (la table remplace des mots ENTIERS)
PREFIXE_DE_LIGNE = "TRANCHE"  # la ligne « TRANCHE K/N : a,b,c » que l'épreuve imprime (`ligne_de_la_tranche`)
PREFIXE_DE_FIN = "FIN DE LA TRANCHE"   # la ligne d'une tranche allée au bout (`ligne_de_fin`)


class TrancheRefusee(ValueError):
    """Une tranche qu'on ne peut pas jouer : illisible, hors bornes, ou vide. Le message dit laquelle et pourquoi.

    ① RÔLE — Porter le refus d'une tranche jusqu'à l'épreuve, qui l'imprime et sort en code 2 (R-734 : un contrôle
      qui n'a pas pu tourner ne rend jamais 0).
    ② CONTEXTE D'APPEL — Levée par `elements_de_la_tranche`, `lire_la_tranche`, `choisir_la_tranche`.
    ③ ENTRÉE — Le message, qui commence par « TRANCHE ILLISIBLE », « TRANCHE HORS BORNES » ou « TRANCHE VIDE ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Sous-classe de ValueError : un appelant qui attrapait déjà ValueError (l'épreuve de la grille) reste
      juste sans changement.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """


def _entier(x):
    """Dit si `x` est un entier Python véritable (un booléen n'en est pas un ici).

    ① RÔLE — Un seul test de type pour K et N.
    ② CONTEXTE D'APPEL — `elements_de_la_tranche`.
    ③ ENTRÉE — `x` : une valeur quelconque.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — isinstance int, et pas bool.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — True vaut 1 en Python : « tranche True sur 2 » serait acceptée en silence.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return isinstance(x, int) and not isinstance(x, bool)


def elements_de_la_tranche(elements, k, n):
    """Rend les éléments de la tranche k sur n : ceux de rang i tel que i mod n = k, dans l'ordre de `elements`.

    ① RÔLE — Répartir une liste (des sabotages, ou leurs noms) entre n tranches jouées sur n machines, de façon
      DÉTERMINISTE (même liste, même k, même n → même tranche, sur toute machine) et COMPLÈTE (les n tranches
      réunies redonnent la liste, chaque élément une fois).
    ② CONTEXTE D'APPEL — `choisir_la_tranche` ; les épreuves de la découpe
      (tests/EPREUVES_DE_DECOUPER_EN_TRANCHES_Mer_09-12-2026.py) ; l'épreuve de LIVRER (cas T3), l'épreuve des tranches
      de la grille (cas T3, T4, par l'alias `sabotages_de_la_tranche` de la grille).
    ③ ENTRÉE — `elements` : une liste (exemple réel : les 78 noms courts des sabotages de LivrerSabots, « S1 », « S2 »…)
      · `k` : le rang de la tranche · `n` : le nombre de tranches.
    ④ CONDITIONS D'ENTRÉE — k et n entiers (pas booléens), n ≥ 1, 0 ≤ k < n ; sinon TrancheRefusee « TRANCHE HORS
      BORNES ». Une tranche vide (n plus grand que la liste) N'EST PAS refusée ici : la découpe d'une liste courte
      est juste ; c'est `choisir_la_tranche` qui refuse de JOUER une tranche vide.
    ⑤ SORTIE — UNE valeur : une liste neuve (la liste reçue n'est pas modifiée).
      [rend: 1]
    ⑥ TRAITEMENT — Un filtre sur le rang.
    ⑦ UNITÉ — k, n : des tranches ; i : un rang.
    ⑧ POURQUOI — Le reste de la division par n prend chaque valeur de 0 à n-1 : chaque rang tombe dans UNE tranche,
      et les tailles diffèrent d'un élément au plus (77 en 7 → onze chacune ; 29 en 6 → 5,5,5,5,5,4). Avant ce
      module, ce filtre était écrit deux fois (voir l'en-tête).
    ⑨ CE QUI CLOCHE — Équilibre en nombre, pas en durée (⑨ du module). Un élément ajouté AU MILIEU de la liste fait
      changer de tranche ceux qui le suivent (jamais leur couverture) : deux passages d'une même famille ne sont
      comparables tranche à tranche que sur la même liste.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève TrancheRefusee.
      [sort: non]
    """
    if not (_entier(k) and _entier(n)) or n < 1 or not 0 <= k < n:
        raise TrancheRefusee("TRANCHE HORS BORNES : %r sur %r (il faut deux entiers, N ≥ 1 et 0 ≤ K < N)" % (k, n))
    return [x for i, x in enumerate(elements) if i % n == k]


def lire_la_tranche(arguments):
    """Rend ((k, n) ou None, arguments sans l'option) : lit « --tranche K N » dans une ligne de commande.

    ① RÔLE — Une seule lecture de l'option de tranche pour toutes les épreuves découpées.
    ② CONTEXTE D'APPEL — `choisir_la_tranche` ; une épreuve qui veut seulement savoir si une tranche est demandée.
    ③ ENTRÉE — `arguments` : la liste des mots de la ligne de commande sans le nom du programme (sys.argv[1:]).
      Exemple réel (commande de la tranche 3 de LivrerSabots, faite par le circuit depuis la table) :
      ["/copie", "--saboter", "--tranche", "3", "8"].
    ④ CONDITIONS D'ENTRÉE — L'option figure au plus UNE fois, suivie de deux mots qui s'écrivent comme des entiers
      décimaux ; sinon TrancheRefusee « TRANCHE ILLISIBLE ». Les bornes de K et N sont jugées ici aussi (même
      contrôle que `elements_de_la_tranche`), pour qu'une tranche hors bornes soit refusée avant tout travail.
    ⑤ SORTIE — DEUX valeurs : (k, n), ou None si l'option est absente ; puis une liste NEUVE des arguments sans les
      trois mots de l'option (sans l'option : une copie de `arguments`).
      [rend: 2]
    ⑥ TRAITEMENT — ① compter l'option · ② absente → (None, copie) · ③ lire les deux mots suivants en entiers ·
      ④ juger les bornes par `elements_de_la_tranche` sur une liste vide (un seul endroit pour la règle, R-708) ·
      ⑤ retirer les trois mots.
    ⑦ UNITÉ — Des tranches.
    ⑧ POURQUOI — « K N » en deux mots, et non « K/N » : une famille de la table des épreuves longues ne remplace que
      des mots ENTIERS « {k} » et « {n} » (FABRIQUER_LE_CIRCUIT_PUBLIC, ARGUMENT_DE_TRANCHE). L'option en double est
      refusée : avec deux « --tranche », une lecture prendrait la première et laisserait la seconde passer pour un
      argument.
    ⑨ CE QUI CLOCHE — « --tranche=3/7 » (un seul mot) n'est pas reconnu ici : c'est à l'épreuve de le refuser comme
      option inconnue (l'épreuve de LIVRER le fait, défaut N-34 ; celle de la grille ne contrôle pas ses options
      inconnues).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève TrancheRefusee.
      [sort: non]
    """
    arguments = list(arguments)
    if arguments.count(OPTION) > 1:
        raise TrancheRefusee("TRANCHE ILLISIBLE : « %s » donnée %d fois" % (OPTION, arguments.count(OPTION)))
    if OPTION not in arguments:
        return None, arguments
    i = arguments.index(OPTION)
    valeurs = arguments[i + 1:i + 3]
    if len(valeurs) != 2 or not all(re.fullmatch(r"-?[0-9]+", v) for v in valeurs):
        raise TrancheRefusee("TRANCHE ILLISIBLE : « %s K N » attend deux entiers, reçu : %s"
                             % (OPTION, " ".join(valeurs) or "rien"))
    k, n = int(valeurs[0]), int(valeurs[1])
    elements_de_la_tranche([], k, n)   # lève « TRANCHE HORS BORNES » si k, n ne vont pas
    return (k, n), arguments[:i] + arguments[i + 3:]


def choisir_la_tranche(arguments, elements):
    """Rend ((k, n) ou None, éléments à jouer ou None, arguments sans l'option) ; refuse une tranche vide.

    ① RÔLE — Le geste complet d'une épreuve découpée : lire l'option, choisir les éléments de la tranche, et refuser
      de jouer une tranche qui ne contient rien.
    ② CONTEXTE D'APPEL — `main` de l'épreuve, avant tout travail long : tests/EPREUVES_DE_LA_GRILLE_R505_Ven_27-11-2026.py
      (famille GrilleR505Sabot) et tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py (famille LivrerSabots).
      L'épreuve attrape TrancheRefusee, imprime son message et sort en code 2.
    ③ ENTRÉE — `arguments` : sys.argv[1:] · `elements` : la liste complète à découper (exemple réel : SABOTAGES de la
      grille, 29 tuples ; les 78 noms courts des sabotages de LIVRER).
    ④ CONDITIONS D'ENTRÉE — Celles de `lire_la_tranche`. Une tranche demandée qui ne contient rien (N plus grand que
      la liste) → TrancheRefusee « TRANCHE VIDE ».
    ⑤ SORTIE — TROIS valeurs : (k, n) ou None ; la liste des éléments de la tranche (jamais vide) ou None sans
      option ; les arguments sans les trois mots de l'option.
      [rend: 3]
    ⑥ TRAITEMENT — `lire_la_tranche`, puis `elements_de_la_tranche`, puis le refus du vide.
    ⑦ UNITÉ — Des tranches ; des éléments.
    ⑧ POURQUOI — R-734 : une tranche vide rendrait « tout passe » sans avoir rien saboté. Lu dans le code de la
      pointe 77dfad0e (09-12-2026, non rejoué) : l'épreuve de LIVRER, sur une tranche vide, recevait une liste vide qui voulait dire
      « pas de choix » et jouait alors TOUS les sabotages — une tranche de la famille aurait refait le travail de
      toute la famille sans le dire. Le refus vit ici pour que toutes les épreuves découpées le fassent.
    ⑨ CE QUI CLOCHE — Ce qui interdit de mêler la tranche à d'autres options (par exemple « --saboter=Z4 ») reste
      dans chaque épreuve : leurs options diffèrent.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève TrancheRefusee.
      [sort: non]
    """
    tranche, reste = lire_la_tranche(arguments)
    if tranche is None:
        return None, None, reste
    choisis = elements_de_la_tranche(elements, *tranche)
    if not choisis:
        raise TrancheRefusee("TRANCHE VIDE : tranche %d sur %d d'une liste de %d élément(s)"
                             % (tranche[0], tranche[1], len(elements)))
    return tranche, choisis, reste


def ligne_de_la_tranche(k, n, noms):
    """Rend la ligne « TRANCHE k/n : a,b,c » qui dit, à l'écran de l'épreuve, ce que la tranche JOUERA.

    ① RÔLE — Une seule forme de la ligne qu'une épreuve découpée imprime, et que l'épreuve de la découpe relit (avec
      « --montrer-la-tranche ») pour prouver que les tranches réunies font tout, sans doublon.
    ② CONTEXTE D'APPEL — `main` des épreuves découpées ; l'épreuve de la découpe en tire son motif.
    ③ ENTRÉE — `k`, `n` : la tranche · `noms` : les noms courts des éléments (exemple réel : ["Z1", "Z5", "Z8", "Z14",
      "Z20"] pour la tranche 0 sur 6 de la grille).
    ④ CONDITIONS D'ENTRÉE — Aucun nom ne contient de virgule ni d'espace (les noms courts sont le premier mot d'un
      nom de sabotage).
    ⑤ SORTIE — UNE valeur : la ligne, sans fin de ligne.
      [rend: 1]
    ⑥ TRAITEMENT — Mise en forme.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une forme écrite deux fois (épreuve et lecteur) divergerait (R-708) ; c'est celle que l'épreuve de la
      grille imprimait depuis le lot TRANCHES-GRILLE, gardée à l'octet.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return "%s %d/%d : %s" % (PREFIXE_DE_LIGNE, k, n, ",".join(noms))


def ligne_de_fin(k, n, joues):
    """Rend la ligne qui dit qu'une tranche est allée au bout, quel que soit son verdict.

    ① RÔLE — Distinguer une tranche ROUGE, finie, d'une tranche COUPÉE. ② CONTEXTE D'APPEL — tests/EPREUVES_DE_L_ARRIVEE_DES_
      SIGNAUX_Sam_31-10-2026.py l'imprime ; `allee_au_bout` la relit. ③ ENTRÉE — `k`, `n` : la tranche · `joues` : combien d'éléments.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la ligne. [rend: 1] ⑥ TRAITEMENT — Mise en forme. ⑦ UNITÉ — —
    ⑧ POURQUOI — Une seule forme pour celui qui écrit et celui qui lit (R-708). ⑨ CE QUI CLOCHE — — ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    return "%s %d/%d : %d joué(s)" % (PREFIXE_DE_FIN, k, n, joues)


def allee_au_bout(lignes, k):
    """Dit si la sortie d'une tranche porte, une fois et une seule, la ligne de fin de la tranche k.

    ① RÔLE — Ne pas croire une tranche coupée. ② CONTEXTE D'APPEL — LANCER_UNE_STRATEGIE.arrivee_non_prouvee.
    ③ ENTRÉE — `lignes` : la sortie, ligne par ligne · `k` : la tranche. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux. [rend: 1] ⑥ TRAITEMENT — Le motif de `ligne_de_fin`, ligne entière. ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir `ligne_de_fin`. ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    fins = [m.group(1) for m in (re.fullmatch(re.escape(PREFIXE_DE_FIN) + r" ([0-9]+)/[0-9]+ : [0-9]+ joué\(s\)", l.strip()) for l in lignes) if m]
    return fins == [str(k)]
