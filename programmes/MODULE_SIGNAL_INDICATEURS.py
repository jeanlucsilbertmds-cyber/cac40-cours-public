#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_INDICATEURS.py — Ven 01-01-2027 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat des anciennes stratégies fondées sur des indicateurs de cours et de volume ; la fiche dit quels indicateurs, et acheter quand ils repassent un seuil ou se trouvent d'un côté d'un seuil.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542, 30-10-2026) — quatre colonnes de `donnees/cac40_strategies.csv` ; exemple, l'idée C-39,
« l'argent revient (CMF sur 14 séances repasse au-dessus de 0) et le MFI sur 10 séances est sous 35 » :
    module_signal     = programmes/MODULE_SIGNAL_INDICATEURS.py
    fonction_signal   = signaux_indicateurs
    reglages_signal   = {"passages": [["cmf", [14], 0]], "etats": [["mfi", [10], "<", 35]], "premier_soir": false, "chauffe": 100, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
    donnees_demandees = cours + cours de toutes les valeurs

① RÔLE — Signaler la séance t d'une action si, à la clôture de t, CHAQUE passage vient d'avoir lieu (indicateur strictement
  sous son seuil à t−1, strictement au-dessus à t) ET CHAQUE état est vrai (indicateur du bon côté de son seuil à t). On
  achète à l'ouverture du lendemain (c'est le juge qui le fait, R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; appelé par `jouer` du juge,
  une fois par morceau de série sans trou de chaque valeur. Épreuve : `tests/EPREUVES_DU_SIGNAL_INDICATEURS_Ven_01-01-2027.py`.
③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : un `MarcheVuParUneValeur` du juge, dont seul le nom de la valeur
  est lu · cinq réglages lus dans la fiche, sans valeur par défaut : `passages`, `etats`, `premier_soir`, `chauffe`, `exclues`.
④ CONDITIONS D'ENTRÉE — Voir `_controler_reglages` et `_colonnes`. Tout manquement LÈVE ValueError : le juge met alors la
  fiche « EN ÉCHEC » (R-734).
⑤ SORTIE — Le module expose `signaux_indicateurs`, `memoire_signaux_indicateurs` et la table `INDICATEURS`. [rend: 3]
⑥ TRAITEMENT — Voir `signaux_indicateurs`.
⑦ UNITÉ — Les durées en SÉANCES de la série reçue ; chaque indicateur dans son unité, dite par sa fonction.
⑧ POURQUOI —
  UN SEUL MODULE POUR DIX-HUIT IDÉES du catalogue (C-37 à C-40, C-45, C-47, C-49, C-50, C-52, C-55, C-60, C-181 à C-187) :
  elles ne diffèrent que par l'indicateur, sa durée et son seuil, donc par la fiche, pas par le code. Jean-Luc a demandé de
  faire repasser toutes ses anciennes stratégies ; elles achetaient à la clôture du soir du signal, ce qui est impossible.
  LES CALCULS QUI EXISTENT SONT IMPORTÉS (R-708, deux écritures d'une même chose divergent) : CMF et CCI du module C5, RSI de
  Wilder du module RSI(2), %K du module stochastique, MACD du module élan (sa seule écriture dans programmes/ depuis le 01-01-2027), contrôle des dates et des exclusions du module C-288.
  STRICTEMENT DES DEUX CÔTÉS, pour tout passage : règle décidée par Jean-Luc pour le RSI le 11-11-2026 à 17h55 et confirmée pour
  le stochastique le 21-12-2026 à 09h01 (A-1601) ; l'étendre aux autres indicateurs est un CHOIX DU CHAT. Elle règle aussi un
  défaut connu du CMF du module C5 : sans aucun volume il vaut 0, et 0 n'est pas un retour de l'argent.
  LE SEUIL SE JUGE SUR NEUF DÉCIMALES : un stochastique qui vaut 20 exactement sort du calcul à 19,99999999999986 (Bouygues,
  11-06-2025) ; arrondi, il redevient 20 et ne déclenche pas.
  LA CHAUFFE : 100 séances sans signal au début de chaque série, comme les deux fiches déjà validées par Jean-Luc (RSI et
  stochastique). Le RSI et le MACD en ont besoin, les autres non ; la même pour tous, les résultats se comparent.
  LES BANQUES : R-204 exclut quatre valeurs des signaux techniques ; le juge ne le fait pas, donc la fiche les nomme, et il
  faut `marche` pour savoir quelle valeur on décide.
⑨ CE QUI CLOCHE — ① Un « état » peut durer : sans `premier_soir`, chaque soir où il tient est un signal, donc des achats répétés
  de la même action. C'est la règle des sources ; `premier_soir` ne garde que le premier. ② Si un module importé change,
  l'empreinte de CELUI-CI ne bouge pas (N7 du BACKLOG). ③ La chauffe recommence après chaque séance manquante, puisque le
  juge coupe la série. ④ Une clé mal écrite dans `exclues` n'exclut rien ; l'épreuve confronte celles des fiches au
  référentiel. ⑤ Toutes les fiches partagent ce code : le changer change l'empreinte de toutes.
⑩ EFFET — LIT et exécute cinq modules voisins au chargement (ils ne font que définir des fonctions) ; n'écrit rien.
⑪ TERMINAISON — Rend la main ; lève l'erreur de chargement si un voisin manque. [sort: non]
"""
import importlib.util
import math
import operator
import os


def _voisin(fichier):
    """Charge un module de signal rangé à côté de celui-ci.

    ① RÔLE — Importer un calcul qui existe au lieu de le recopier.
    ② CONTEXTE D'APPEL — Ce module, à son chargement, cinq fois.
    ③ ENTRÉE — `fichier` : le nom du fichier voisin.
    ④ CONDITIONS D'ENTRÉE — Il existe dans le même dossier.
    ⑤ SORTIE — UNE valeur : le module chargé.
      [rend: 1]
    ⑥ TRAITEMENT — charger par le chemin.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Par le chemin et non par `import` : le nom du module C5 porte une date, et le juge charge les modules ainsi.
    ⑨ CE QUI CLOCHE — Renommer un voisin empêche ce module de se charger ; le juge le refuse alors en le disant.
    ⑩ EFFET — Exécute le fichier voisin.
    ⑪ TERMINAISON — Rend la main, ou lève l'erreur de chargement.
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location("voisin_des_indicateurs_" + fichier[:-3].replace("-", "_"), os.path.join(
        os.path.dirname(os.path.abspath(__file__)), fichier))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_C5 = _voisin("MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py")
_RSI2 = _voisin("MODULE_SIGNAL_RSI2_CONNORS.py")
_STOCHASTIQUE = _voisin("MODULE_SIGNAL_STOCHASTIQUE_REMONTEE.py")
_COMMUN = _voisin("MODULE_SIGNAL_RETOUR_MOYENNE.py")
_ELAN = _voisin("MODULE_SIGNAL_ELAN.py")

QUI = "signaux_indicateurs"
DECIMALES = 9          # le seuil se juge sur la valeur arrondie : voir ⑧ de l'en-tête
COMPARAISONS = {"<": operator.lt, "<=": operator.le, ">": operator.gt, ">=": operator.ge}


def _fenetres(valeurs, n, calcul):
    """Applique un calcul à chaque fenêtre de n valeurs qui finit au jour décidé.

    ① RÔLE — La seule écriture du découpage en fenêtres ; aucune ne dépasse le jour décidé.
    ② CONTEXTE D'APPEL — Les indicateurs de ce module.
    ③ ENTRÉE — `valeurs` : une liste, avec des None où la valeur n'existe pas · `n` · `calcul` : fonction d'une fenêtre.
    ④ CONDITIONS D'ENTRÉE — `n` entier ≥ 1.
    ⑤ SORTIE — UNE valeur : une liste de même longueur, None sans n valeurs connues.
      [rend: 1]
    ⑥ TRAITEMENT — au rang t, la fenêtre va de t − n + 1 à t.
    ⑦ UNITÉ — Celle du calcul.
    ⑧ POURQUOI — Une fenêtre recalculée chaque jour ne garde rien du passé lointain : la mémoire de l'indicateur est exacte.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    out = [None] * len(valeurs)
    for t in range(n - 1, len(valeurs)):
        fenetre = valeurs[t - n + 1:t + 1]
        if None not in fenetre:
            out[t] = calcul(fenetre)
    return out


def _part(plus, moins):
    """Rend 100 × plus ÷ (plus + moins), ou None si les deux sont nuls.

    ① RÔLE — La part, commune au MFI et au DeMarker.
    ② CONTEXTE D'APPEL — `mfi`, `demarker`.
    ③ ENTRÉE — `plus`, `moins` : deux sommes positives ou nulles.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : de 0 à 100, ou None.
      [rend: 1]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — Pour cent.
    ⑧ POURQUOI — Sans hausse ni baisse, l'indicateur n'existe pas : None ne signale rien, 0 déclencherait un « trop baissé ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return 100.0 * plus / (plus + moins) if plus + moins > 0 else None


def mfi(s, n):
    """Rend le MFI, la force des hausses comptée avec les volumes.

    ① RÔLE — L'indicateur de C-39 et C-182.
    ② CONTEXTE D'APPEL — `_valeurs`.
    ③ ENTRÉE — `s` : les colonnes de la série · `n` : la durée.
    ④ CONDITIONS D'ENTRÉE — `n` ≥ 1.
    ⑤ SORTIE — UNE valeur : une liste de même longueur que la série, None les n premières séances.
      [rend: 1]
    ⑥ TRAITEMENT — prix typique = (haut + bas + clôture) ÷ 3 ; argent du jour = prix typique × volume, compté en hausse si le
      prix typique dépasse celui de la veille, en baisse s'il est dessous, nulle part s'il est égal ; part des hausses sur n jours.
    ⑦ UNITÉ — De 0 à 100.
    ⑧ POURQUOI — Formule usuelle du Money Flow Index (Quong et Soudack, 1989).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    typique = [(h + b + c) / 3 for h, b, c in zip(s["high"], s["low"], s["close"])]
    argent = [None] + [(x * v, 0.0) if x > y else (0.0, x * v) if x < y else (0.0, 0.0)
                       for y, x, v in zip(typique, typique[1:], s["volume"][1:])]
    return _fenetres(argent, n, lambda f: _part(math.fsum(a[0] for a in f), math.fsum(a[1] for a in f)))


def demarker(s, n):
    """Rend le DeMarker : la part des nouveaux hauts face aux nouveaux bas.

    ① RÔLE — L'indicateur de C-45.
    ② CONTEXTE D'APPEL — `_valeurs`.
    ③ ENTRÉE — `s` · `n` : comme `mfi`.
    ④ CONDITIONS D'ENTRÉE — `n` ≥ 1.
    ⑤ SORTIE — UNE valeur : une liste de même longueur, None les n premières séances.
      [rend: 1]
    ⑥ TRAITEMENT — chaque jour, de combien le plus haut dépasse celui de la veille (0 sinon), et de combien le plus bas passe
      sous celui de la veille (0 sinon) ; part des premiers sur n jours.
    ⑦ UNITÉ — De 0 à 100 : le seuil « 0,30 » de la source s'écrit 30.
    ⑧ POURQUOI — Formule usuelle, à moyennes simples (les n se simplifient). La même échelle que les autres notes.
    ⑨ CE QUI CLOCHE — La source ne dit pas la durée : 14, proposée au tri des idées, est un choix du Chat.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    h, b = s["high"], s["low"]
    ecarts = [None] + [(max(h[t] - h[t - 1], 0.0), max(b[t - 1] - b[t], 0.0)) for t in range(1, len(h))]
    return _fenetres(ecarts, n, lambda f: _part(math.fsum(a[0] for a in f), math.fsum(a[1] for a in f)))


def stochastique_d(s, n, lissage):
    """Rend le stochastique %D : la moyenne des derniers %K.

    ① RÔLE — Le second indicateur de C-55.
    ② CONTEXTE D'APPEL — `_valeurs`.
    ③ ENTRÉE — `s` · `n` : la durée de %K · `lissage` : combien de %K on moyenne.
    ④ CONDITIONS D'ENTRÉE — Entiers ≥ 1.
    ⑤ SORTIE — UNE valeur : une liste de même longueur, None sans assez de %K.
      [rend: 1]
    ⑥ TRAITEMENT — moyenne simple.
    ⑦ UNITÉ — De 0 à 100.
    ⑧ POURQUOI — « Stochastique(14,3) » de la source (étude C6-DS).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return _fenetres(_valeurs(s, "stochastique_k", (n,)), lissage, lambda f: math.fsum(f) / lissage)


def roc(s, n):
    """Rend la variation de la clôture sur n séances.

    ① RÔLE — L'indicateur de C-183, et la baisse du cours de C-181.
    ② CONTEXTE D'APPEL — `_valeurs`.
    ③ ENTRÉE — `s` · `n`.
    ④ CONDITIONS D'ENTRÉE — Clôtures positives.
    ⑤ SORTIE — UNE valeur : une liste de même longueur, None les n premières séances.
      [rend: 1]
    ⑥ TRAITEMENT — 100 × (clôture(t) − clôture(t − n)) ÷ clôture(t − n).
    ⑦ UNITÉ — Pour cent.
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return _fenetres(s["close"], n + 1, lambda f: 100.0 * (f[-1] - f[0]) / f[0])


def obv_variation(s, n):
    """Rend de combien le volume cumulé (OBV) a changé en n séances.

    ① RÔLE — L'indicateur de C-181.
    ② CONTEXTE D'APPEL — `_valeurs`.
    ③ ENTRÉE — `s` · `n`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste de même longueur, None les n premières séances.
      [rend: 1]
    ⑥ TRAITEMENT — additionner sur n séances le volume du jour, en plus si la clôture monte, en moins si elle baisse, 0 si elle
      est égale à celle de la veille.
    ⑦ UNITÉ — Titres.
    ⑧ POURQUOI — OBV(t) − OBV(t − n) est exactement cette somme : inutile de cumuler depuis l'origine, et le départ de la série
      ne compte pas.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    c = s["close"]
    signes = [None] + [v * ((x > y) - (x < y)) for y, x, v in zip(c, c[1:], s["volume"][1:])]
    return _fenetres(signes, n, math.fsum)


def _bandes(s, n, largeur):
    """Rend les bandes de Bollinger de chaque séance.

    ① RÔLE — Le calcul commun aux trois indicateurs de bande.
    ② CONTEXTE D'APPEL — `bollinger_position`, `_sur_la_bande_basse`.
    ③ ENTRÉE — `s` · `n` : la durée · `largeur` : combien d'écarts-types.
    ④ CONDITIONS D'ENTRÉE — `n` ≥ 1, `largeur` > 0.
    ⑤ SORTIE — UNE valeur : une liste de couples (bande basse, bande haute), None les n − 1 premières séances.
      [rend: 1]
    ⑥ TRAITEMENT — moyenne simple des n clôtures, moins ou plus `largeur` fois leur écart-type, divisé par n ; gardé dans `s`.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — Division par n, pas par n − 1 : c'est la définition de Bollinger.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Range le résultat dans `s`, le temps d'un appel du signal.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    def deux(f):
        """Rend les deux bandes d'une fenêtre.

        ① RÔLE — une fenêtre.
        ② CONTEXTE D'APPEL — `_fenetres`.
        ③ ENTRÉE — `f` : n clôtures.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : un couple.
          [rend: 1]
        ⑥ TRAITEMENT — —
        ⑦ UNITÉ — Euros.
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        moyenne = math.fsum(f) / n
        ecart = largeur * math.sqrt(math.fsum((c - moyenne) ** 2 for c in f) / n)
        return moyenne - ecart, moyenne + ecart
    cle = ("bandes", n, largeur)
    if cle not in s:
        s[cle] = _fenetres(s["close"], n, deux)
    return s[cle]


def bollinger_position(s, n, largeur):
    """Rend la place de la clôture entre les bandes de Bollinger : 0 sur la bande basse, 1 sur la haute.

    ① RÔLE — L'indicateur de C-47.
    ② CONTEXTE D'APPEL — `_valeurs`.
    ③ ENTRÉE — `s` · `n` · `largeur` : comme `_bandes`.
    ④ CONDITIONS D'ENTRÉE — Celles de `_bandes`.
    ⑤ SORTIE — UNE valeur : une liste de même longueur, None sans bande ou si les deux bandes se touchent.
      [rend: 1]
    ⑥ TRAITEMENT — (clôture − basse) ÷ (haute − basse).
    ⑦ UNITÉ — Un rapport ; négatif sous la bande basse.
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return [None if b is None or b[1] <= b[0] else (c - b[0]) / (b[1] - b[0])
            for c, b in zip(s["close"], _bandes(s, n, largeur))]


def _sur_la_bande_basse(colonne):
    """Fabrique l'indicateur « cours ÷ bande basse de Bollinger » pour la clôture ou pour le plus bas du jour.

    ① RÔLE — Les indicateurs de C-37, C-60 (clôture) et C-49 (plus bas et clôture).
    ② CONTEXTE D'APPEL — La table `INDICATEURS`.
    ③ ENTRÉE — `colonne` : « close » ou « low ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une fonction (s, n, largeur) → liste ; None sans bande, ou si la bande basse n'est pas positive.
      [rend: 1]
    ⑥ TRAITEMENT — cours ÷ bande basse.
    ⑦ UNITÉ — Un rapport : 1,02 veut dire 2 % au-dessus de la bande, le « × 1,02 » de la source.
    ⑧ POURQUOI — Un rapport à une bande négative changerait le sens de la comparaison : il ne signale rien.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return lambda s, n, largeur: [None if b is None or b[0] <= 0 else x / b[0]
                                  for x, b in zip(s[colonne], _bandes(s, n, largeur))]


def _oubli(n):
    """Rend après combien de séances une moyenne exponentielle a oublié son départ.

    ① RÔLE — La mémoire pratique du MACD.
    ② CONTEXTE D'APPEL — La table `INDICATEURS`.
    ③ ENTRÉE — `n` : la durée de la moyenne.
    ④ CONDITIONS D'ENTRÉE — Entier ≥ 1.
    ⑤ SORTIE — UNE valeur : des séances.
      [rend: 1]
    ⑥ TRAITEMENT — chaque jour garde (n − 1) ÷ (n + 1) du passé ; on compte les jours jusqu'à 2^−OUBLI_EN_BITS.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — La même limite que le module RSI(2), lue chez lui.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return 1 if n == 1 else math.ceil(_RSI2.OUBLI_EN_BITS * math.log(2) / math.log((n + 1) / (n - 1)))


# nom écrit dans la fiche : (calcul sur les colonnes, nombre de durées, séances lues pour décider UN jour)
INDICATEURS = {
    "cmf": (lambda s, n: _C5._c5e10_cmf(s["seances"], n), 1, lambda n: n),
    "cci": (lambda s, n: _C5._c5e10_cci(s["seances"], n), 1, lambda n: n),
    "mfi": (mfi, 1, lambda n: n + 1),
    "demarker": (demarker, 1, lambda n: n + 1),
    "rsi": (lambda s, n: _RSI2.rsi_wilder(s["close"], n), 1, lambda n: _RSI2.memoire_signaux_rsi2(n, 50, 0)),
    "stochastique_k": (lambda s, n: _STOCHASTIQUE.stochastique_k(s["high"], s["low"], s["close"], n), 1, lambda n: n),
    "stochastique_d": (stochastique_d, 2, lambda n, lissage: n + lissage - 1),
    "macd_histogramme": (lambda s, rapide, lente, signal: _ELAN.macd(s["close"], rapide, lente, signal), 3, lambda rapide, lente, signal: max(_oubli(rapide), _oubli(lente)) + _oubli(signal)),
    "roc": (roc, 1, lambda n: n + 1),
    "obv_variation": (obv_variation, 1, lambda n: n + 1),
    "bollinger_position": (bollinger_position, 2, lambda n, largeur: n),
    "cloture_sur_bande_basse": (_sur_la_bande_basse("close"), 2, lambda n, largeur: n),
    "plus_bas_sur_bande_basse": (_sur_la_bande_basse("low"), 2, lambda n, largeur: n),
}


def _arrondir(x):
    """Arrondit une valeur d'indicateur. ① RÔLE — l'arrondi, écrit une fois. ② CONTEXTE D'APPEL — `_valeurs`, `_ALaDemande`.
    ③ ENTRÉE — `x` : un nombre, ou None. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le nombre à `DECIMALES`, ou None. [rend: 1]
    ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — voir ⑧ de l'en-tête. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    return None if x is None else round(x, DECIMALES)


PAR_FENETRE = ("cci", "cmf")   # les calculs qui refont chaque séance depuis ses `durée` dernières séances


def _valeurs(s, nom, durees):
    """Rend les valeurs d'un indicateur, arrondies, calculées une fois par appel du signal.

    ① RÔLE — La seule lecture de la table `INDICATEURS`.
    ② CONTEXTE D'APPEL — `signaux_indicateurs`, `stochastique_d`.
    ③ ENTRÉE — `s` : les colonnes · `nom` · `durees`.
    ④ CONDITIONS D'ENTRÉE — Contrôlées par `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : une liste de même longueur que la série.
      [rend: 1]
    ⑥ TRAITEMENT — calculer, arrondir à `DECIMALES`, garder dans `s`.
    ⑦ UNITÉ — Celle de l'indicateur.
    ⑧ POURQUOI — L'arrondi : voir ⑧ de l'en-tête.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Range le résultat dans `s`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    cle = (nom,) + tuple(durees)
    if cle not in s:
        s[cle] = [_arrondir(x) for x in INDICATEURS[nom][0](s, *durees)]
    return s[cle]


class _ALaDemande:
    """Les valeurs d'un indicateur de C5-ETENDU-10 (CCI, CMF), calculées seulement aux séances demandées.

    ① RÔLE — Ne pas calculer le CCI de toutes les séances quand un passage en a déjà écarté presque toutes (DR-2, 02-01-2027 : il
      prenait les neuf dixièmes du temps de FLUX14-CCI-SOUS-75). ② CONTEXTE D'APPEL — `signaux_indicateurs`, pour un état.
    ③ ENTRÉE — `s` : les colonnes · `nom` : un indicateur de `PAR_FENETRE` · `durees` : sa durée. ④ CONDITIONS D'ENTRÉE — La valeur
      à t ne dépend que des `durees[0]` dernières séances. ⑤ SORTIE — L'objet ; `objet[t]` rend UNE valeur, arrondie, ou None. [rend: 0]
    ⑥ TRAITEMENT — la fonction même de la table, sur ces séances seulement ; sa dernière valeur. ⑦ UNITÉ — Celle de l'indicateur.
    ⑧ POURQUOI — Le même calcul sur les mêmes nombres : le même résultat, au bit près. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Garde chaque valeur dans `s`. ⑪ TERMINAISON — Rend la main. [sort: non]
    """

    def __init__(self, s, nom, durees):
        """Garde les trois. ① RÔLE — construire. ② CONTEXTE D'APPEL — `signaux_indicateurs`. ③ ENTRÉE — voir la classe.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — aucune. [rend: rien] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        self.s, self.nom, self.n = s, nom, durees[0]
        self.faites = s.setdefault(("à la demande", nom, self.n), {})

    def __getitem__(self, t):
        """La valeur à la séance t. ① RÔLE — voir la classe. ② CONTEXTE D'APPEL — `vrai`. ③ ENTRÉE — `t` ≥ 0. ④ CONDITIONS
        D'ENTRÉE — — ⑤ SORTIE — UNE valeur, ou None avant la `n`-ième séance. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — garde. ⑪ TERMINAISON — rend. [sort: non]
        """
        if t not in self.faites:
            x = INDICATEURS[self.nom][0]({"seances": self.s["seances"][t - self.n + 1:t + 1]}, self.n)[-1] if t >= self.n - 1 else None
            self.faites[t] = _arrondir(x)
        return self.faites[t]


def _controler_reglages(passages, etats, premier_soir, chauffe, exclues):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture du contrôle des réglages.
    ② CONTEXTE D'APPEL — `signaux_indicateurs` et `memoire_signaux_indicateurs`, à leur entrée.
    ③ ENTRÉE — Les cinq réglages lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — `passages` : liste de [nom, durées, seuil] ; `etats` : liste de [nom, durées, comparaison, seuil] ; au moins une
      condition en tout ; nom connu ; le bon nombre de durées, entières ≥ 1 (la largeur des bandes : un nombre > 0) ; seuil : un
      nombre fini ; `premier_soir` vrai ou faux ; `chauffe` entier ≥ 0 ; `exclues` : `controler_exclues`. Aucun booléen pour un
      nombre.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une valeur mal tapée dans la fiche doit arrêter le jeu, pas être devinée. Sans aucune condition, chaque soir
      serait un achat.
    ⑨ CE QUI CLOCHE — Un seuil impossible (MFI sous −5) passe : il ne signale jamais, et le compte des achats le montre.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    nombre = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    entier = lambda x, mini: isinstance(x, int) and not isinstance(x, bool) and x >= mini
    if not isinstance(passages, list) or not isinstance(etats, list) or not passages + etats:
        raise ValueError("%s : passages et etats sont deux listes, pas toutes deux vides (lu %r, %r)" % (QUI, passages, etats))
    for condition, taille in [(p, 3) for p in passages] + [(e, 4) for e in etats]:
        if not isinstance(condition, list) or len(condition) != taille:
            raise ValueError("%s : condition mal formée, attendu %d cases (lu %r)" % (QUI, taille, condition))
        nom, durees = condition[:2]
        if not isinstance(nom, str) or nom not in INDICATEURS:
            raise ValueError("%s : indicateur inconnu (lu %r)" % (QUI, nom))
        bandes = "bollinger" in nom or "bande" in nom
        if (not isinstance(durees, list) or len(durees) != INDICATEURS[nom][1]
                or not all(entier(d, 1) for d in (durees[:1] if bandes else durees))
                or bandes and not (nombre(durees[1]) and durees[1] > 0)):
            raise ValueError("%s : durées mal formées pour %s (lu %r)" % (QUI, nom, durees))
        if not nombre(condition[-1]):
            raise ValueError("%s : seuil mal formé pour %s (lu %r)" % (QUI, nom, condition[-1]))
        if taille == 4 and (not isinstance(condition[2], str) or condition[2] not in COMPARAISONS):
            raise ValueError("%s : comparaison inconnue pour %s (lu %r)" % (QUI, nom, condition[2]))
    if not isinstance(premier_soir, bool):
        raise ValueError("%s : premier_soir doit être vrai ou faux (lu %r)" % (QUI, premier_soir))
    if not entier(chauffe, 0):
        raise ValueError("%s : chauffe doit être un entier d'au moins 0 (lu %r)" % (QUI, chauffe))
    _COMMUN.controler_exclues(QUI, exclues)


def _colonnes(ohlcv):
    """Range une série en colonnes contrôlées.

    ① RÔLE — La seule lecture des cours et des volumes.
    ② CONTEXTE D'APPEL — `signaux_indicateurs`.
    ③ ENTRÉE — `ohlcv` : les séances d'une valeur.
    ④ CONDITIONS D'ENTRÉE — Dates AAAA-MM-JJ strictement croissantes ; plus haut, plus bas et clôture finis et > 0 ; volume fini
      et ≥ 0.
    ⑤ SORTIE — UNE valeur : {colonne : liste}, plus « seances », les mêmes nombres séance par séance.
      [rend: 1]
    ⑥ TRAITEMENT — contrôler les dates (`dates_controlees`), convertir, refuser.
    ⑦ UNITÉ — Euros et titres.
    ⑧ POURQUOI — Un cours vide ou nul fabriquerait un signal.
    ⑨ CE QUI CLOCHE — Une clôture hors de la fourchette du jour passe (171 séances sur 278 383 dans les 20 ans, mesuré le
      01-01-2027) : le contrôle des cours est ailleurs (R-109).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    dates = _COMMUN.dates_controlees(QUI, ohlcv)
    s = {c: [] for c in ("high", "low", "close", "volume")}
    for jour, b in zip(dates, ohlcv):
        for c, liste in s.items():
            try:
                x = float(b[c])
            except (KeyError, TypeError, ValueError) as e:
                raise ValueError("%s : %s illisible le %s (%s: %s)" % (QUI, c, jour, type(e).__name__, e))
            if not math.isfinite(x) or x < 0 or x == 0 and c != "volume":
                raise ValueError("%s : %s inutilisable le %s (lu %r)" % (QUI, c, jour, x))
            liste.append(x)
    s["seances"] = [dict(zip(("high", "low", "close", "volume"), x)) for x in zip(*s.values())]
    return s


def signaux_indicateurs(ohlcv, marche, passages, etats, premier_soir, chauffe, exclues):
    """Rend les séances où tous les passages ont lieu et où tous les états sont vrais, pour UNE valeur.

    ① RÔLE — Décider les achats des anciennes stratégies à indicateurs.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par morceau de
      série de chaque valeur ; l'épreuve du module ; l'épreuve d'arrivée des signaux.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : seul `marche.valeur` est lu · les cinq réglages de la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages` et `_colonnes` ; `marche` n'est pas None.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang}, vide si aucune. Exemple à la main : clôtures 10, 9, 8, 11, passage
      ["roc", [1], 0], chauffe 0 → variations −10 %, −11,1 %, +37,5 % → signal au rang 3.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler ; valeur exclue → aucun signal · ② calculer chaque indicateur · ③ pour chaque séance de rang ≥ 1 et
      ≥ `chauffe` : chaque passage strictement sous son seuil la veille et strictement au-dessus le jour, chaque état vrai le
      jour ; un indicateur sans valeur ne déclenche rien · ④ avec `premier_soir`, écarter la séance si la veille signalait déjà.
    ⑦ UNITÉ — `i` : rang dans la série reçue.
    ⑧ POURQUOI — Voir l'en-tête.
    ⑨ CE QUI CLOCHE — La présence de l'action dans l'indice n'est pas vérifiée ici : `achat_admis` du juge le fait, le jour de
      l'achat.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(passages, etats, premier_soir, chauffe, exclues)
    if marche is None:
        raise ValueError("%s : marche vaut None ; la fiche doit demander « cours de toutes les valeurs »" % QUI)
    s = _colonnes(ohlcv)
    if marche.valeur in exclues:
        return []
    franchis = [(_valeurs(s, nom, durees), seuil) for nom, durees, seuil in passages]
    tenus = [(_ALaDemande(s, nom, durees) if nom in PAR_FENETRE else _valeurs(s, nom, durees), COMPARAISONS[signe], seuil)
             for nom, durees, signe, seuil in etats]

    def vrai(t):
        """Dit si toutes les conditions sont vraies à la séance t.

        ① RÔLE — la décision d'un soir.
        ② CONTEXTE D'APPEL — la boucle des séances, pour le jour et pour la veille.
        ③ ENTRÉE — `t` : le rang.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : vrai ou faux.
          [rend: 1]
        ⑥ TRAITEMENT — —
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        return (t >= 1 and all(v[t - 1] is not None and v[t] is not None and v[t - 1] < x < v[t] for v, x in franchis)
                and all(v[t] is not None and compare(v[t], x) for v, compare, x in tenus))

    return [{"i": t} for t in range(max(1, chauffe), len(s["close"])) if vrai(t) and not (premier_soir and vrai(t - 1))]


def memoire_signaux_indicateurs(passages, etats, premier_soir, chauffe, exclues):
    """Rend la mémoire de `signaux_indicateurs` à ces réglages.

    ① RÔLE — Déclarer combien de séances, jour décidé compris, la décision lit, pour l'épreuve d'arrivée des signaux (décision de
      Jean-Luc du 06-11-2026 à 19h41).
    ② CONTEXTE D'APPEL — `memoire_declaree` de cette épreuve, qui la trouve par son nom.
    ③ ENTRÉE — Les cinq réglages de la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : un entier. Exemple : C-39, chauffe 100 → 101.
      [rend: 1]
    ⑥ TRAITEMENT — la plus longue lecture d'un indicateur (table `INDICATEURS`), plus 1 pour la veille ; au moins
      `chauffe` + 1, sinon le jour décidé tomberait dans la chauffe.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — Un passage lit la veille, `premier_soir` aussi ; un même passage ne peut pas avoir lieu deux soirs de suite, donc
      jamais l'avant-veille.
    ⑨ CE QUI CLOCHE — RSI et MACD n'oublient jamais tout à fait : leur mémoire est pratique, l'écart au-delà est sous la précision
      des nombres.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(passages, etats, premier_soir, chauffe, exclues)
    return max([chauffe + 1] + [INDICATEURS[c[0]][2](*c[1]) + 1 for c in passages + etats])
