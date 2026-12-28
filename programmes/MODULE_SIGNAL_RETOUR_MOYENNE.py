#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_RETOUR_MOYENNE.py — Jeu 24-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat de l'idée C-288 du catalogue, « le cours qui repasse au-dessus de sa moyenne de 200 jours » : acheter une action de l'indice le lendemain du soir où sa clôture repasse au-dessus de la moyenne de ses 200 dernières séances.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542, 30-10-2026) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_RETOUR_MOYENNE.py
    fonction_signal   = signaux_retour_moyenne
    reglages_signal   = {"periode": 200, "minimum": 190, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
    donnees_demandees = cours + cours de toutes les valeurs

① RÔLE — Signaler la séance t d'une action de l'indice si clôture(t) > moyenne(t) ET clôture(t−1) ≤ moyenne(t−1), où
  moyenne = moyenne simple des clôtures des `periode` dernières séances de la bourse, jour compris ; on achète à
  l'ouverture du lendemain (c'est le juge qui le fait, R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; appelé par `jouer` du
  juge, une fois par morceau de série de chaque valeur, avec `marche`, la vue des cours des autres valeurs bornée au
  jour demandé (`VueDuMarche`). `programmes/MODULE_SIGNAL_PEU_LIQUIDES.py` lui emprunte `seances_du_marche`,
  `controler_exclues` et `dates_controlees`.
③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : un `MarcheVuParUneValeur` du juge · trois réglages lus dans
  la fiche, sans valeur par défaut : `periode`, `minimum`, `exclues`.
④ CONDITIONS D'ENTRÉE — `periode` entier ≥ 1 ; `minimum` entier de 1 à `periode` ; `exclues` liste de clés de valeurs ;
  dates AAAA-MM-JJ strictement croissantes ; clôtures finies et positives. Tout manquement LÈVE ValueError : le juge met
  alors la fiche « EN ÉCHEC » (R-734).
⑤ SORTIE — Le module expose `signaux_retour_moyenne`, `memoire_signaux_retour_moyenne`, `seances_du_marche`,
  `controler_exclues` et `dates_controlees`. [rend: 5]
⑥ TRAITEMENT — Voir `signaux_retour_moyenne`.
⑦ UNITÉ — `periode` et `minimum` en SÉANCES de la bourse ; clôtures et moyennes en euros.
⑧ POURQUOI — Règle écrite et figée le 24-12-2026 à 17h02 AVANT tout comptage (BACKLOG A-1659). L'idée : repasser
  au-dessus de la moyenne longue dirait que la longue baisse est finie. 200 : le catalogue, et Brock, Lakonishok et
  LeBaron (1992), règle 1-200 ; aucune marge autour de la moyenne : l'une de leurs deux versions (0 % ou 1 %), la plus
  simple. CHOIX DU CHAT, À VALIDER PAR JEAN-LUC : « restée dessous » veut dire la veille au moins ; 190 cours sur 200
  suffisent (95 %), les séances absentes étant sautées, jamais remplacées.
  POURQUOI LES COURS DES AUTRES VALEURS : le juge coupe la série d'une valeur à chaque séance manquante ; dans le morceau
  qui suit, 190 cours sur 200 ne se comptent plus. La vue du marché rend les cours d'avant le trou, et les dates des
  autres valeurs disent quelles séances la bourse a tenues.
  LES BANQUES : R-204 les exclut des signaux ; le juge ne le fait pas, donc la fiche nomme leurs clés dans `exclues`.
⑨ CE QUI CLOCHE — ① L'étude de 1992 porte sur l'indice Dow Jones, pas sur une action. ② Un cours qui oscille autour de
  sa moyenne signale plusieurs fois en quelques jours. ③ Une clé mal écrite dans `exclues` n'exclut rien et rien ne le
  dit ici : l'épreuve du module confronte les clés de la fiche au référentiel des valeurs. ④ Les clôtures ne comptent pas
  les dividendes : le jour du détachement, le cours baisse un peu face à sa moyenne. ⑤ Les séances de la bourse sont
  celles où au moins un membre de l'indice a un cours : une séance sans aucun cours pour tous n'existerait pas.
⑩ EFFET — Aucun : bibliothèque standard seule ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main. [sort: non]
"""
import bisect
import math
import operator
import re

# LA MARGE DU TRI RAPIDE : il ne doit jamais écarter un vrai signal pour une erreur d'arrondi ; la décision se fait après,
# sans elle.
MARGE = 1e-9


def controler_exclues(qui, exclues):
    """Refuse une liste d'exclusions mal formée.

    ① RÔLE — La seule écriture du contrôle de `exclues`.
    ② CONTEXTE D'APPEL — `_controler_reglages` de ce module, de `programmes/MODULE_SIGNAL_PEU_LIQUIDES.py` et de
      `programmes/MODULE_SIGNAL_ECART_ATTENDU.py`.
    ③ ENTRÉE — `qui` : le nom de la fonction de signal, pour le message · `exclues` : le réglage lu dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — une liste, vide ou non, de textes non vides, sans doublon.
    ⑦ UNITÉ — Des clés de valeurs, comme `BNP_PARIBAS`.
    ⑧ POURQUOI — Un texte seul au lieu d'une liste serait lu lettre par lettre, et n'exclurait personne.
    ⑨ CE QUI CLOCHE — Ne sait pas si la clé existe : voir ⑨ ③ de l'en-tête.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    if (not isinstance(exclues, list) or not all(isinstance(v, str) and v.strip() for v in exclues)
            or len(set(exclues)) != len(exclues)):
        raise ValueError("%s : exclues doit être une liste de clés de valeurs, sans doublon (lu %r)" % (qui, exclues))


def dates_controlees(qui, ohlcv):
    """Rend les dates d'une série, ou la refuse.

    ① RÔLE — La seule lecture des dates d'une série.
    ② CONTEXTE D'APPEL — `signaux_retour_moyenne` ; `signaux_peu_liquides` ; `signaux_ecart_attendu`.
    ③ ENTRÉE — `qui` : le nom de la fonction de signal, pour le message · `ohlcv` : les séances d'une valeur.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : la liste des dates AAAA-MM-JJ, dans l'ordre reçu.
      [rend: 1]
    ⑥ TRAITEMENT — chaque date a la forme AAAA-MM-JJ et vient strictement après la précédente.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une série en désordre ferait lire l'avenir sans erreur.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    dates = []
    for k, b in enumerate(ohlcv):
        d = b.get("date")
        if not isinstance(d, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
            raise ValueError("%s : la séance de rang %d n'a pas de date AAAA-MM-JJ (lu %r)" % (qui, k, d))
        if dates and not d > dates[-1]:
            raise ValueError("%s : dates non strictement croissantes au rang %d (%s après %s)" % (qui, k, d, dates[-1]))
        dates.append(d)
    return dates


def seances_du_marche(marche, jour, nombre):
    """Rend les dates des `nombre` dernières séances de la bourse, `jour` compris, jamais après.

    ① RÔLE — Dire quelles séances ont eu lieu, pour compter celles où une valeur n'a pas de cours.
    ② CONTEXTE D'APPEL — `signaux_retour_moyenne`, au soir d'un signal possible ; `signaux_peu_liquides`, aux changements
      de mois.
    ③ ENTRÉE — `marche` : la vue du juge · `jour` : AAAA-MM-JJ, la séance décidée · `nombre` : combien de séances.
    ④ CONDITIONS D'ENTRÉE — `nombre` entier ≥ 1.
    ⑤ SORTIE — UNE valeur : la liste triée des dates, plus courte au début des données.
      [rend: 1]
    ⑥ TRAITEMENT — réunir les dates des cours des membres de l'indice ce jour-là, garder les `nombre` dernières.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — Aucun calendrier de la bourse n'arrive au signal ; `donnees/CALENDRIER_EURONEXT.csv` ne couvre que 2026.
      Mesuré le 24-12-2026 sur le témoin des 20 ans, jusqu'au 12-10-2018 : les dates réunies sont les 4 804 séances du
      calendrier du lecteur.
    ⑨ CE QUI CLOCHE — Voir ⑨ ⑤ de l'en-tête.
    ⑩ EFFET — Garde le résultat dans la vue, le temps d'une fiche.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return marche.une_fois(("seances_du_marche", jour, nombre), lambda: sorted(set().union(
        *(map(operator.itemgetter("date"), s) for s in marche.membres(jour, nombre).values())))[-nombre:])


def _controler_reglages(periode, minimum, exclues):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture du contrôle des réglages.
    ② CONTEXTE D'APPEL — `signaux_retour_moyenne` et `memoire_signaux_retour_moyenne`, à leur entrée.
    ③ ENTRÉE — `periode`, `minimum`, `exclues` : les réglages lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — `periode` entier ≥ 1 ; `minimum` entier de 1 à `periode` ; pas de booléen ; puis `controler_exclues`.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Une valeur mal tapée dans la fiche doit arrêter le jeu, pas être devinée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    for nom, lu in (("periode", periode), ("minimum", minimum)):
        if isinstance(lu, bool) or not isinstance(lu, int) or lu < 1:
            raise ValueError("signaux_retour_moyenne : %s doit être un entier d'au moins 1 (lu %r)" % (nom, lu))
    if minimum > periode:
        raise ValueError("signaux_retour_moyenne : minimum (%d) dépasse periode (%d)" % (minimum, periode))
    controler_exclues("signaux_retour_moyenne", exclues)


def _cloture(b):
    """Rend la clôture d'une séance, ou refuse une clôture inutilisable.

    ① RÔLE — Lire un cours sans jamais laisser passer un nombre faux dans une moyenne.
    ② CONTEXTE D'APPEL — `signaux_retour_moyenne`.
    ③ ENTRÉE — `b` : une séance.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : un nombre fini et strictement positif, en euros.
      [rend: 1]
    ⑥ TRAITEMENT — convertir, puis exiger fini et > 0.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — Un cours vide ou nul tirerait la moyenne vers le bas et fabriquerait un signal.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    try:
        c = float(b["close"])
    except (KeyError, TypeError, ValueError) as e:
        raise ValueError("signaux_retour_moyenne : clôture illisible le %s (%s: %s)" % (b.get("date"), type(e).__name__, e))
    if not math.isfinite(c) or c <= 0:
        raise ValueError("signaux_retour_moyenne : clôture inutilisable le %s (lu %r)" % (b.get("date"), c))
    return c


def _peut_repasser(cumul, k, periode, minimum):
    """Dit si la séance k PEUT être un retour au-dessus de la moyenne, sans regarder le calendrier.

    ① RÔLE — Un tri rapide, qui ne décide rien : il écarte seulement les séances où le signal est impossible.
    ② CONTEXTE D'APPEL — `signaux_retour_moyenne`, une fois par séance.
    ③ ENTRÉE — `cumul` : les sommes cumulées des clôtures connues de la valeur, une case de plus que de clôtures · `k` : le
      rang de la séance dans ces clôtures · `periode`, `minimum`.
    ④ CONDITIONS D'ENTRÉE — Clôtures positives.
    ⑤ SORTIE — UNE valeur : faux si le signal est impossible, vrai sinon.
      [rend: 1]
    ⑥ TRAITEMENT — la fenêtre d'un soir porte n cours, de `minimum` à `periode`, et ce sont les n derniers de la valeur :
      il faut qu'un n mette la clôture de la veille au plus à sa moyenne, et qu'un n mette celle du jour au-dessus. Deux
      bornes d'abord, chacune en une opération : la moyenne ne dépasse pas la somme des `periode` derniers ÷ `minimum`,
      et n'est pas sous la somme des `minimum` derniers ÷ `periode`.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — Lire la vue du marché chaque soir pour chaque valeur coûterait des heures dans la moulinette, qui joue
      des milliers de versions.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if k < minimum:
        return False
    hier, soir = cumul[k] - cumul[k - 1], cumul[k + 1] - cumul[k]
    if (hier * minimum > (cumul[k] - cumul[max(0, k - periode)]) * (1 + MARGE)
            or soir * periode < (cumul[k + 1] - cumul[k + 1 - minimum]) * (1 - MARGE)):
        return False
    return (any(hier * n <= (cumul[k] - cumul[k - n]) * (1 + MARGE) for n in range(minimum, min(periode, k) + 1))
            and any(soir * n >= (cumul[k + 1] - cumul[k + 1 - n]) * (1 - MARGE)
                    for n in range(minimum, min(periode, k + 1) + 1)))


def signaux_retour_moyenne(ohlcv, marche, periode, minimum, exclues):
    """Rend les séances où la clôture repasse au-dessus de sa moyenne longue, pour une valeur de l'indice.

    ① RÔLE — Décider les achats de l'idée C-288.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par morceau
      de série de chaque valeur ; l'épreuve du module ; l'épreuve d'arrivée des signaux.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : `MarcheVuParUneValeur` (attribut `valeur`, fonctions
      `membres(jour, seances)` et `une_fois(cle, calcul)`) · `periode`, `minimum`, `exclues` : lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête ; `marche` n'est pas None.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang, "cloture": euros, "moyenne": euros}, vide si aucune. Exemple calculé à
      la main, période 3, minimum 3 : clôtures 12, 9, 9, 12 → veille 9 ≤ (12 + 9 + 9) ÷ 3 = 10, jour
      12 > (9 + 9 + 12) ÷ 3 = 10 → signal au rang 3.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler réglages, dates et clôtures ; valeur exclue → aucun signal · ② tant que le morceau est plus
      court que la période, demander une fois à `marche` les cours de la valeur d'avant le morceau · ③ écarter les séances
      où le signal est impossible (`_peut_repasser`) · ④ pour les autres : valeur dans l'indice ce jour-là, un cours à la
      séance de bourse d'avant, `periode` + 1 séances connues ; la moyenne du jour sur les `periode` dernières séances,
      celle de la veille sur les `periode` d'avant, chacune avec au moins `minimum` cours ; puis les deux comparaisons.
    ⑦ UNITÉ — `i` : rang dans la série reçue.
    ⑧ POURQUOI — Voir l'en-tête. Le jour demandé est toujours la séance décidée, jamais une autre : c'est ce que vérifie
      l'épreuve du module, en coupant toutes les séries à ce jour.
    ⑨ CE QUI CLOCHE — Que la valeur soit encore dans l'indice à la séance d'achat n'est pas vérifié ici : le soir du
      signal, on ne le sait pas ; `achat_admis` du juge le fait.
    ⑩ EFFET — Les séances de la bourse et les membres d'un soir sont gardés dans la vue, le temps d'une fiche.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(periode, minimum, exclues)
    if marche is None:
        raise ValueError("signaux_retour_moyenne : les cours des autres valeurs manquent (marche vaut None) ; la fiche "
                         "doit demander « cours de toutes les valeurs »")
    dates = dates_controlees("signaux_retour_moyenne", ohlcv)
    if marche.valeur in exclues:
        return []
    membres_le = lambda jour: marche.une_fois(("membres_du_soir", jour), lambda: frozenset(marche.membres(jour, 1)))
    clotures, decalage, cumul = [_cloture(b) for b in ohlcv], None, [0.0]
    for c in clotures:
        cumul.append(cumul[-1] + c)
    out = []
    for i, jour in enumerate(dates):
        if decalage is None and i < periode:
            if marche.valeur not in membres_le(jour):
                continue                      # hors de l'indice ce soir-là : pas de signal
            avant = marche.membres(jour, periode + 1)[marche.valeur]
            avant = avant[:max(0, len(avant) - i - 1)]
            decalage, dates = len(avant), [b["date"] for b in avant] + dates
            clotures, cumul = [_cloture(b) for b in avant] + clotures, [0.0]
            for c in clotures:
                cumul.append(cumul[-1] + c)
        k = i + (decalage or 0)               # le rang de la séance dans les cours connus de la valeur
        if not _peut_repasser(cumul, k, periode, minimum) or marche.valeur not in membres_le(jour):
            continue
        seances = seances_du_marche(marche, jour, periode + 1)
        if len(seances) < periode + 1 or dates[k - 1] != seances[-2]:
            continue
        du_jour = clotures[bisect.bisect_left(dates, seances[1]):k + 1]
        d_hier = clotures[bisect.bisect_left(dates, seances[0]):k]
        if min(len(du_jour), len(d_hier)) < minimum:
            continue
        moyenne, moyenne_hier = math.fsum(du_jour) / len(du_jour), math.fsum(d_hier) / len(d_hier)
        if du_jour[-1] > moyenne and d_hier[-1] <= moyenne_hier:
            out.append({"i": i, "cloture": du_jour[-1], "moyenne": moyenne})
    return out


def memoire_signaux_retour_moyenne(periode, minimum, exclues):
    """Rend la mémoire de `signaux_retour_moyenne` sur la série de SA valeur : une séance.

    ① RÔLE — Déclarer combien de séances de `ohlcv` la décision lit, pour l'épreuve d'arrivée des signaux (décision de
      Jean-Luc du 06-11-2026 à 19h41).
    ② CONTEXTE D'APPEL — `memoire_declaree` de cette épreuve, qui la trouve par son nom.
    ③ ENTRÉE — `periode`, `minimum`, `exclues` : les réglages de la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : 1.
      [rend: 1]
    ⑥ TRAITEMENT — contrôler, puis rendre 1.
    ⑦ UNITÉ — Des séances, le jour décidé compris.
    ⑧ POURQUOI — La décision se prend sur les `periode` + 1 séances rendues par `marche`, que cette épreuve donne entières
      jusqu'au jour décidé ; la série reçue ne donne que la date.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(periode, minimum, exclues)
    return 1
