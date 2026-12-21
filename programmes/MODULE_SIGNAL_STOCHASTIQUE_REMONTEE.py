#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_STOCHASTIQUE_REMONTEE.py — Lun 21-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat de la fiche IND-003-RETEST — « Stochastique(14) K croise 20↑ » : acheter quand la note Stochastique %K(14) remonte au-dessus de 20.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

ÉCRIT PAR UN AGENT LE 21-12-2026 (branche locale travail-signal-stochastique), À LA DEMANDE DU CHAT, sur le modèle
exact de `programmes/MODULE_SIGNAL_RSI_REBOND.py` (signal d'IND-001-RETEST). La stratégie C-53 du catalogue
(= IND-003-RETEST) a été choisie par Jean-Luc le 20-12-2026 à 23h40 (rapporté par le Chat). NON RELU, NON VALIDÉ,
NON FUSIONNÉ.

COMMENT UNE FICHE LE NOMME (A-542, 30-10-2026) — trois colonnes de `donnees/cac40_strategies.csv` :
    module_signal   = programmes/MODULE_SIGNAL_STOCHASTIQUE_REMONTEE.py
    fonction_signal = signaux_stochastique_remontee
    reglages_signal = {"periode": 14, "seuil": 20, "chauffe": 100}

① RÔLE — Décider l'achat de l'idée IND-003-RETEST : la note Stochastique %K à 14 séances était STRICTEMENT SOUS 20
  la veille et est STRICTEMENT AU-DESSUS de 20 le jour même (un %K à 20 pile, la veille ou le jour, ne déclenche
  pas — règle appliquée PAR ANALOGIE avec la décision de Jean-Luc du 11-11-2026 à 17h55 pour le RSI d'IND-001-RETEST,
  À CONFIRMER PAR JEAN-LUC) ; aucun signal pendant les 100 premières séances de la série ; on achète à l'ouverture du
  lendemain (c'est le juge qui le fait, R-601 : entrée à l'ouverture qui suit le signal).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` pour une fiche qui le
  nomme ; `signaux_stochastique_remontee` est appelée par `jouer` du juge, une fois par morceau de série de chaque
  valeur ; `memoire_signaux_stochastique_remontee` est lue par l'épreuve d'arrivée des signaux
  (`tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py`, qui la trouve par son nom : « memoire_ » + nom de la
  fonction de signal). Épreuve propre du module : `tests/EPREUVES_DU_SIGNAL_STOCHASTIQUE_REMONTEE_Lun_21-12-2026.py`.
③ ENTRÉE — Pour `signaux_stochastique_remontee` : `ohlcv`, la liste des séances d'UNE valeur, chacune un
  dictionnaire portant au moins `date` (texte AAAA-MM-JJ), `high` (plus haut), `low` (plus bas) et `close`
  (clôture), en euros — les clés que donne le lecteur unique du juge (`lire_par_le_lecteur`) ; et trois réglages lus
  dans `reglages_signal` de la fiche, sans valeur par défaut : `periode` (séances de la fenêtre, 14), `seuil` (niveau
  de %K, 20), `chauffe` (séances sans signal au début de la série, 100). Pour
  `memoire_signaux_stochastique_remontee` : les mêmes trois réglages.
④ CONDITIONS D'ENTRÉE — `periode` entier ≥ 1 ; `seuil` nombre de ]0, 100[ ; `chauffe` entier ≥ 0 (les booléens sont
  refusés). Chaque séance porte une `date` AAAA-MM-JJ et un plus haut, un plus bas et une clôture finis (ni NaN ni
  infini) ; les dates sont STRICTEMENT croissantes (triées, sans doublon). Tout manquement LÈVE ValueError, avec le
  rang de la séance en cause et sa date quand elle existe : le juge met alors la fiche « EN ÉCHEC » au lieu de rendre
  une liste vide en silence (R-734 : ce qui n'a pas pu se mesurer ne se fait pas passer pour un résultat).
⑤ SORTIE — Le module expose `signaux_stochastique_remontee`, `memoire_signaux_stochastique_remontee` et
  `stochastique_k` (et, privée, `_cote_du_seuil`). [rend: 3]
⑥ TRAITEMENT — Voir les fonctions. %K(n) le jour t = 100 × (clôture(t) − plus bas des n dernières séances) ÷ (plus
  haut des n dernières séances − plus bas des n dernières séances), les n séances allant de t − n + 1 à t, jour t
  compris.
⑦ UNITÉ — %K va de 0 à 100 sur des cours cohérents (plus bas ≤ clôture ≤ plus haut). `periode` et `chauffe` se
  comptent en SÉANCES de la série reçue.
⑧ POURQUOI —
  L'IDÉE. George Lane (années 1950) : l'oscillateur stochastique situe la clôture dans la fourchette des n dernières
  séances ; sous 20, la valeur est dite « survendue », et sa remontée au-dessus de 20 est la lecture classique d'une
  sortie de survente. L'idée vient de IND-003 (archivée : elle achetait à la CLÔTURE du jour du signal, prix inconnu
  avant la fermeture du marché, donc irréalisable). Méfiance d'usage : une règle publiée perd en moyenne une part de
  sa performance après publication (McLean & Pontiff, 2016) ; elle se TESTE sur nos données avant toute conclusion.
  %K BRUT, SANS LISSAGE : la fiche dit « Stochastique(14) K », sans %D ni lissage ; c'est le %K « rapide » de Lane.
  STRICTEMENT DES DEUX CÔTÉS : signal si %K(veille) < seuil ET %K(jour) > seuil. Règle appliquée PAR ANALOGIE avec
  la décision de Jean-Luc du 11-11-2026 à 17h55 pour le RSI d'IND-001-RETEST (`programmes/MODULE_SIGNAL_RSI_REBOND.py`,
  ⑧ : « RSI(veille) < 30 ET RSI(jour) > 30 ; un RSI à 30,00 pile, la veille ou le jour, ne déclenche pas »), sur
  consigne du Chat coordinateur du 21-12-2026 ; JEAN-LUC NE L'A PAS DÉCIDÉE POUR LE STOCHASTIQUE : À CONFIRMER PAR
  LUI. La première écriture du même jour disait « %K(jour) ≥ seuil » (commit 8b33250ede, branche locale) : un jour à
  20 pile déclenchait. Effet : un %K à 20,00 pile, la veille ou le jour, ne déclenche pas.
  LE SEUIL SE JUGE EXACTEMENT. Sur des cours à deux décimales, %K tombe souvent PILE sur 20 ; le calcul en virgule
  flottante rend alors 19,9999999999999 ou 20,0000000000001, et le signal changerait de jour selon l'arrondi.
  EXEMPLE RÉEL, BOUYGUES, fichier maître `donnees/cours_maitre.csv`, mesuré le 21-12-2026 : le 2025-06-11, %K(14)
  vaut exactement 20 (calcul en décimales exactes) mais 19,99999999999986 en flottant ; veille 13,17. Jugé en
  flottant, un signal tombait le 2025-06-12 (veille « 19,9999… » < 20, jour 25,37) ; jugé exactement, ni le
  2025-06-11 (jour 20 pile, pas strictement au-dessus) ni le 2025-06-12 (veille 20 pile, pas strictement sous) ne
  sont des signaux : le signal suivant de BOUYGUES est le 2025-06-16 (veille 11,44, jour 27,06). Le même jour pile sur 20
  au rôle de « jour » d'un franchissement : 13 cas sur le fichier maître à cette date de mesure (AXA, BOUYGUES, CRÉDIT
  AGRICOLE, EIFFAGE, ENGIE, ESSILORLUXOTTICA, EURONEXT, HERMÈS, ORANGE, SAFRAN, SCHNEIDER, STELLANTIS, UNIBAIL). D'où
  `_cote_du_seuil` : près du seuil, le côté se recalcule en fractions exactes sur l'écriture décimale de chaque cours.
  LA CHAUFFE. %K n'a PAS de mémoire sans fin (contrairement au RSI de Wilder) : il ne lit que les n dernières séances,
  et le même jour donne la même valeur quel que soit le début de la série dès que n séances précèdent. La chauffe de
  100 séances n'est donc pas nécessaire à la justesse du calcul ; elle est gardée, comme demandé par le Chat, pour la
  même convention que le signal RSI d'IND-001-RETEST : aucune des deux familles ne signale pendant les 100 premières
  séances d'une série, ce qui rend leurs résultats comparables séance pour séance. Elle se lit dans les réglages de la
  fiche, jamais en dur.
⑨ CE QUI CLOCHE — ① PLAGE NULLE : si le plus haut des n séances égale leur plus bas (cours figé n séances de suite),
  %K est indéfini (division par zéro) : `stochastique_k` rend None ce jour-là, et ni ce jour ni le lendemain (veille
  indéfinie) ne peuvent être signalés — sans erreur. ② La chauffe compte les séances de la SÉRIE REÇUE : le juge
  coupe les séries aux trous et appelle la fonction morceau par morceau, donc chaque morceau a sa propre chauffe.
  ③ Les cours ne sont PAS contrôlés en cohérence (plus bas ≤ clôture ≤ plus haut) : une ligne incohérente donnerait un
  %K hors de [0, 100] sans erreur — choix de ne pas mettre une fiche « EN ÉCHEC » pour une ligne de cours, laissé au
  contrôle des cours (R-109). ④ Un trou de cours DANS un morceau (séance absente) n'est pas vu ici : la fenêtre compte
  les séances reçues.
⑩ EFFET — Aucun : n'importe que des modules de la bibliothèque standard ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main. [sort: non]
"""
import math
import re
from fractions import Fraction

# En deçà de cet écart (en points de %K) entre le %K calculé en virgule flottante et le seuil, le côté du seuil est
# recalculé EXACTEMENT (`_cote_du_seuil`). Les erreurs d'arrondi du calcul flottant sont de l'ordre de 1e-13 point
# (mesuré le 21-12-2026 sur le fichier maître : 19,99999999999986 pour un 20 exact, BOUYGUES 2025-06-11) ; 1e-6 les
# couvre de très loin, et au-delà le signe du calcul flottant est sûr.
ECART_DU_CALCUL_EXACT = 1e-6


def _controler_reglages(periode, seuil, chauffe):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture du contrôle des réglages, partagée par les deux fonctions publiques.
    ② CONTEXTE D'APPEL — `signaux_stochastique_remontee` et `memoire_signaux_stochastique_remontee`, à leur entrée.
    ③ ENTRÉE — `periode`, `seuil`, `chauffe` : les réglages lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — ① `periode` entier ≥ 1 · ② `seuil` nombre de ]0, 100[ · ③ `chauffe` entier ≥ 0 ; un booléen est refusé
      partout (en Python, vrai vaut 1).
    ⑦ UNITÉ — Séances pour `periode` et `chauffe` ; points de %K pour `seuil`.
    ⑧ POURQUOI — Une valeur mal tapée dans la fiche (« 14 » en texte) doit arrêter le jeu, pas être devinée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    if isinstance(periode, bool) or not isinstance(periode, int) or periode < 1:
        raise ValueError("signaux_stochastique_remontee : la periode doit etre un entier >= 1 (lu %r)" % (periode,))
    if isinstance(seuil, bool) or not isinstance(seuil, (int, float)) or not 0 < seuil < 100:
        raise ValueError("signaux_stochastique_remontee : le seuil doit etre un nombre de ]0, 100[ (lu %r)" % (seuil,))
    if isinstance(chauffe, bool) or not isinstance(chauffe, int) or chauffe < 0:
        raise ValueError("signaux_stochastique_remontee : la chauffe doit etre un entier >= 0 (lu %r)" % (chauffe,))


def stochastique_k(hauts, bas, clotures, periode):
    """Rend la note Stochastique %K de chaque séance, ou None quand elle n'est pas définie.

    ① RÔLE — La seule écriture du calcul de %K dans ce module.
    ② CONTEXTE D'APPEL — `signaux_stochastique_remontee`, une fois par appel ; l'épreuve du module.
    ③ ENTRÉE — `hauts`, `bas`, `clotures` : trois listes de même longueur, dans l'ordre des séances · `periode` : n.
    ④ CONDITIONS D'ENTRÉE — Les trois listes ont la même longueur et portent des nombres finis ; `periode` entier ≥ 1
      (contrôlés par l'appelant).
    ⑤ SORTIE — UNE valeur : une liste de même longueur que `clotures` ; None aux rangs 0 à n − 2 (moins de n séances)
      et aux rangs où le plus haut des n séances égale leur plus bas. Exemple calculé à la main, n = 3 : hauts 10, 11,
      12, 12 · bas 8, 9, 10, 9 · clôtures 9, 10, 11, 9,5 → None, None, 100 × (11 − 8) ÷ (12 − 8) = 75, 100 × (9,5 − 9)
      ÷ (12 − 9) = 16,67.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque rang t ≥ n − 1 : plus haut et plus bas des rangs t − n + 1 à t, puis 100 × (clôture −
      plus bas) ÷ (plus haut − plus bas), ou None si la plage est nulle.
    ⑦ UNITÉ — %K de 0 à 100 sur des cours cohérents.
    ⑧ POURQUOI — Calcul direct par fenêtre, sans état porté d'un jour à l'autre : la valeur du jour t ne dépend que des
      n séances qui finissent à t, ce que l'épreuve d'arrivée des signaux vérifie.
    ⑨ CE QUI CLOCHE — Coût en n × séances (14 × 6 000 ≈ 84 000 comparaisons par série de 20 ans) : négligeable, pas
      optimisé.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; boucles bornées par le nombre de séances et la période.
      [sort: non]
    """
    out = [None] * len(clotures)
    for t in range(periode - 1, len(clotures)):
        h = max(hauts[t - periode + 1:t + 1])
        b = min(bas[t - periode + 1:t + 1])
        if h == b:
            continue
        out[t] = 100.0 * (clotures[t] - b) / (h - b)
    return out


def signaux_stochastique_remontee(ohlcv, periode, seuil, chauffe):
    """Rend les séances où %K passe de strictement sous le seuil à strictement au-dessus, pour UNE valeur.

    ① RÔLE — Décider les achats de l'idée IND-003-RETEST.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par
      morceau de série de chaque valeur de l'univers de la fiche ; l'épreuve du module ; l'épreuve d'arrivée des
      signaux.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur, dictionnaires portant `date` (AAAA-MM-JJ), `high`, `low` et
      `close` · `periode`, `seuil`, `chauffe` : lus dans `reglages_signal` ; aucun n'a de valeur par défaut, la fiche
      les nomme (A-542).
    ④ CONDITIONS D'ENTRÉE — Réglages : `periode` entier ≥ 1, `seuil` nombre de ]0, 100[, `chauffe` entier ≥ 0, aucun
      booléen (contrôlés par `_controler_reglages`). Séances : chacune porte une `date` AAAA-MM-JJ et un plus haut, un
      plus bas et une clôture convertibles en nombres finis ; dates strictement croissantes. La fonction NE TRIE PAS :
      elle refuse, par ValueError, avec le rang et la date de la séance en cause (date absente ou illisible ; cours
      absent, vide, illisible, None, NaN ou infini ; date pas strictement après la précédente).
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang, "k": %K du jour, "k_veille": %K de la veille} des séances
      signalées, vide si aucune. Exemple calculé à la main (période 2, seuil 20, chauffe 0) : plus hauts tous à 100,
      plus bas tous à 0, clôtures 50, 10, 5, 25 → %K None, 10, 5, 25 (la fourchette vaut 0-100, %K = la clôture) →
      [{"i": 3, "k": 25.0, "k_veille": 5.0}] ; clôtures 50, 10, 5, 20 → [] (20 pile le jour ne déclenche pas).
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler les réglages · ② contrôler chaque séance : date présente et lisible, trois cours finis,
      date strictement après la précédente · ③ calculer %K (`stochastique_k`) · ④ retenir chaque séance de rang
      ≥ max(1, `chauffe`) dont la veille a un %K défini strictement sous le seuil et le jour un %K défini
      strictement au-dessus, le côté du seuil jugé par `_cote_du_seuil` (exact près du seuil).
    ⑦ UNITÉ — %K de 0 à 100 ; `periode`, `chauffe` et `i` en SÉANCES de la série reçue.
    ⑧ POURQUOI — Le franchissement et non l'état : un seul achat par sortie de survente. « Strictement » des deux
      côtés : PAR ANALOGIE avec la décision de Jean-Luc du 11-11-2026 à 17h55 pour le RSI d'IND-001-RETEST, À
      CONFIRMER PAR JEAN-LUC (voir l'en-tête, ⑧). La chauffe : même convention que le signal RSI d'IND-001-RETEST (voir l'en-tête, ⑧).
    ⑨ CE QUI CLOCHE — Plage nulle → %K indéfini → aucun signal ce jour ni le lendemain (en-tête, ⑨ ①). La chauffe
      compte les séances de la SÉRIE REÇUE (en-tête, ⑨ ②).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (réglage mal formé, séance sans date lisible AAAA-MM-JJ, cours
      absent, illisible, None, NaN ou infini, dates non croissantes). Aucun de ses appels ne peut ne pas revenir : ses
      boucles et celles de `stochastique_k` sont bornées par le nombre de séances.
      [sort: non]
    """
    _controler_reglages(periode, seuil, chauffe)
    hauts, bas, clotures = [], [], []
    precedente = None
    for k, b in enumerate(ohlcv):
        d = b.get("date")
        if not isinstance(d, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
            raise ValueError("signaux_stochastique_remontee : la seance de rang %d n'a pas de date lisible AAAA-MM-JJ "
                             "(lu %r)" % (k, d))
        lus = []
        for cle in ("high", "low", "close"):
            try:
                v = float(b[cle])
            except (KeyError, TypeError, ValueError) as e:
                raise ValueError("signaux_stochastique_remontee : %s illisible au rang %d, date %s (%s: %s)"
                                 % (cle, k, d, type(e).__name__, e))
            if not math.isfinite(v):
                raise ValueError("signaux_stochastique_remontee : %s non fini (%r) au rang %d, date %s" % (cle, v, k, d))
            lus.append(v)
        if precedente is not None and not d > precedente:
            raise ValueError("signaux_stochastique_remontee : dates non strictement croissantes au rang %d (%s apres %s)"
                             % (k, d, precedente))
        precedente = d
        hauts.append(lus[0])
        bas.append(lus[1])
        clotures.append(lus[2])
    pk = stochastique_k(hauts, bas, clotures, periode)
    out = []
    for i in range(max(1, chauffe), len(clotures)):
        kj, kv = pk[i], pk[i - 1]
        if kj is None or kv is None:
            continue
        cv = _cote_du_seuil(hauts, bas, clotures, periode, i - 1, kv, seuil)
        cj = _cote_du_seuil(hauts, bas, clotures, periode, i, kj, seuil)
        if cv < 0 and cj > 0:
            out.append({"i": i, "k": kj, "k_veille": kv})
    return out


def _cote_du_seuil(hauts, bas, clotures, periode, t, k, seuil):
    """Dit de quel côté du seuil est %K au rang t : −1 dessous, 0 pile dessus, +1 au-dessus — exactement près du seuil.

    ① RÔLE — Juger le franchissement sans dépendre des arrondis du calcul en virgule flottante.
    ② CONTEXTE D'APPEL — `signaux_stochastique_remontee`, deux fois par séance hors chauffe (la veille et le jour).
    ③ ENTRÉE — `hauts`, `bas`, `clotures` : les listes contrôlées de la série · `periode` : n · `t` : le rang jugé ·
      `k` : %K flottant à ce rang (défini, donc plage non nulle) · `seuil` : le réglage.
    ④ CONDITIONS D'ENTRÉE — `t` ≥ n − 1 et %K défini au rang t ; cours et seuil finis (contrôlés par l'appelant).
    ⑤ SORTIE — UNE valeur : −1, 0 ou +1. Exemple réel : BOUYGUES 2025-06-11, k = 19,99999999999986, seuil 20 → 0
      (20 exact) ; k = 25,37 → +1 sans calcul exact.
      [rend: 1]
    ⑥ TRAITEMENT — ① si |k − seuil| > ECART_DU_CALCUL_EXACT : le signe de k − seuil · ② sinon : plus haut h, plus bas
      b et clôture c de la fenêtre pris en fractions EXACTES de leur écriture décimale la plus courte (`repr`, « 34.68 »
      → 3468/100), seuil de même, puis le signe de 100 × (c − b) − seuil × (h − b) (h − b > 0).
    ⑦ UNITÉ — Points de %K.
    ⑧ POURQUOI — Voir l'en-tête, ⑧ « LE SEUIL SE JUGE EXACTEMENT » (exemple BOUYGUES). L'écriture décimale la plus
      courte d'un nombre flottant lu dans le CSV est celle du fichier (« 34.68 » relu 34.68) : c'est le cours tel
      qu'écrit, et le calcul exact juge ce que dit le fichier.
    ⑨ CE QUI CLOCHE — Un cours qui n'aurait pas d'écriture décimale courte (calculé, pas lu) serait pris à sa valeur
      flottante exacte, sans erreur mais sans « pile » possible.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; boucles bornées par la période.
      [sort: non]
    """
    if abs(k - seuil) > ECART_DU_CALCUL_EXACT:
        return 1 if k > seuil else -1
    h = max(Fraction(repr(x)) for x in hauts[t - periode + 1:t + 1])
    b = min(Fraction(repr(x)) for x in bas[t - periode + 1:t + 1])
    ecart = 100 * (Fraction(repr(clotures[t])) - b) - Fraction(repr(seuil)) * (h - b)
    return (ecart > 0) - (ecart < 0)


def memoire_signaux_stochastique_remontee(periode, seuil, chauffe):
    """Rend la mémoire de `signaux_stochastique_remontee` à ces réglages : le nombre de séances, jour décidé compris, dont elle a besoin.

    ① RÔLE — Déclarer, à côté de la fonction de signal, combien de séances passées elle lit, pour l'épreuve d'arrivée
      des signaux (`tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py`, décision de Jean-Luc du 06-11-2026 à
      19h41 : « chaque stratégie dira de combien de jours passés elle a besoin, et un programme vérifiera ce chiffre »).
    ② CONTEXTE D'APPEL — `memoire_declaree` de l'épreuve d'arrivée des signaux, qui la trouve par son nom.
    ③ ENTRÉE — `periode`, `seuil`, `chauffe` : les réglages de `signaux_stochastique_remontee`, tels que la fiche les
      nomme.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : un entier. Exemples : (14, 20, 100) → 101 ; (14, 20, 0) → 15.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler les réglages · ② rendre le plus grand de `periode + 1` et de `chauffe + 1`.
    ⑦ UNITÉ — Des séances de bourse, le jour décidé compris.
    ⑧ POURQUOI — La décision du jour i lit %K du jour (séances i − n + 1 à i) et %K de la veille (séances i − n à
      i − 1) : n + 1 séances, jour compris. %K n'a pas de lissage, donc pas d'oubli à ajouter (contrairement au RSI de
      Wilder). LA CHAUFFE EN DÉPEND : une coupe plus courte que `chauffe + 1` séances mettrait le jour décidé dans la
      chauffe et lui retirerait un signal que la série entière donne. Aux réglages de la fiche, la chauffe (101)
      domine la fenêtre (15).
    ⑨ CE QUI CLOCHE — Si la fonction de signal se met à lire plus loin, ce chiffre ne suit pas de lui-même ; l'épreuve
      d'arrivée des signaux le refuserait (« MÉMOIRE DÉCLARÉE TROP COURTE »).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError sur un réglage mal formé.
      [sort: non]
    """
    _controler_reglages(periode, seuil, chauffe)
    return max(periode + 1, chauffe + 1)
