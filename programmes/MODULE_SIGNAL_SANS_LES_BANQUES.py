#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_SANS_LES_BANQUES.py — Ven 01-01-2027 (Paris)
EN ESSAI · module de signal · Rôle : deux signaux d'achat déjà écrits, la force relative et le RSI, joués sans les actions que la fiche exclut (les quatre banques et assurances de la règle R-204).
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542, 30-10-2026) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_SANS_LES_BANQUES.py
    fonction_signal   = signaux_force_relative_sans_exclues      (idées C-35 et C-298)
                     ou signaux_rsi_sans_exclues                 (idée C-86)
    reglages_signal   = {"periode": 60, "saut": 0, "nombre": 8, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
                     ou {"periode": 14, "seuil": 25, "tendance": 0, "achat": "passage", "chauffe": 100, "exclues": [les mêmes]}
    donnees_demandees = cours + cours de toutes les valeurs

① RÔLE — Retirer des actions de deux signaux existants, sans recopier ni changer leur calcul.
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; appelé par `jouer` du juge,
  une fois par morceau de série de chaque valeur, avec `marche`, la vue des cours bornée au jour demandé (`VueDuMarche`).
③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : un `MarcheVuParUneValeur` du juge · les réglages du signal
  d'origine, lus dans la fiche ; `exclues`, la liste des clés à écarter ; pour le RSI, `chauffe`, le nombre de séances sans
  signal au début de chaque série.
④ CONDITIONS D'ENTRÉE — Celles du signal d'origine ; `exclues` liste de clés sans doublon ; `chauffe` entier ≥ 0 ; `marche`
  présent. Tout manquement LÈVE ValueError : le juge met alors la fiche « EN ÉCHEC » (R-734).
⑤ SORTIE — Le module expose les deux fonctions de signal et leur mémoire (`memoire_` suivi du nom). [rend: 4]
⑥ TRAITEMENT — Force relative : les exclues sortent de la liste des membres AVANT le classement, par `MarcheSansExclues`.
  RSI : une valeur exclue ne rend aucun signal ; les autres passent telles quelles au module d'origine, puis les signaux des
  `chauffe` premières séances sont retirés.
⑦ UNITÉ — Celle du signal d'origine.
⑧ POURQUOI — R-204 (REGISTRE) : « Banques exclues en permanence des signaux techniques : BNP PARIBAS, SOCIETE GENERALE,
  CREDIT AGRICOLE SA, AXA ». Le juge ne l'applique pas ; chaque signal écrit depuis le 24-12-2026 nomme donc ces clés dans
  `exclues`. Les modules de la force relative et du RSI sont d'avant et n'ont pas ce réglage. LES MODIFIER aurait changé
  l'empreinte de stratégies déjà jouées (FORCE-REL-252, CONNORS-RSI2-LIVRE) ; les RECOPIER aurait fait deux écritures
  d'un même calcul (R-708). D'où ce module, qui les appelle. CHOIX DU CHAT.
  L'ATTENTE DU RSI (`chauffe`, 100 séances, 01-01-2027) : le RSI de Wilder garde longtemps la trace de son point de départ ;
  au début d'une série il dépend surtout du jour où nos cours commencent. IND-001-RETEST, même indicateur, attend 100 séances
  (décision de Jean-Luc du 11-11-2026 à 17h55, écrite dans MODULE_SIGNAL_RSI_REBOND.py) ; C-86 attend autant, pour lui être
  comparable. Sans elle, 755 achats au lieu de 693 (compté le 01-01-2027, aucun gain). CHOIX DU CHAT.
  AVANT LE CLASSEMENT : une banque parmi les 8 premières ne prend pas la place d'une autre action, comme pour C-282.
⑨ CE QUI CLOCHE — ① Une clé mal écrite dans `exclues` n'exclut rien et rien ne le dit ici : l'épreuve du module confronte
  les clés des fiches au référentiel. ② FORCE-REL-252, jouée avec les banques, n'est donc pas exactement comparable.
  ③ Tout ce que disent les ⑨ des deux modules d'origine. ④ LE PREMIER SOIR DU MOIS EST MAL REPÉRÉ AUTOUR D'UN TROU DE COURS
  (force relative ; relevé le 01-01-2027). Le module d'origine compare deux séances de l'ACTION, pas du marché. Deux effets,
  comptés jusqu'au 12-10-2018. DES ACHATS MANQUÉS : si les cours de l'action s'arrêtent en fin de mois et reprennent le
  premier soir du mois, sa série est coupée là, et un début de série ne signale jamais : 6 pour 60 séances (SORTIE52 et LG
  le 01-06-2006 ; EDF, UG et SORTIE65 le 02-05-2007 ; UG le 01-04-2015), 1 pour 21 séances (UG le 02-05-2007). UN ACHAT EN
  TROP : Atos (ATO) n'a aucun cours du 01-03 au 17-03-2017, avant son entrée dans l'indice ; sa première séance de mars, le
  20, est prise pour le premier soir du mois, aux deux réglages. Soit 7 cas pour 1 776 achats, et 2 pour 898. NON CORRIGÉ :
  MODULE_SIGNAL_FORCE_RELATIVE.py a déjà été joué (FORCE-REL-252), et le corriger ici ferait deux façons de repérer le mois.
  MODULE_SIGNAL_PEU_LIQUIDES.py (C-282) n'a pas ce défaut.
⑩ EFFET — LIT et exécute au chargement trois modules de signal voisins (ils ne font que définir des fonctions) ; sinon
  aucun : n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si un module voisin manque. [sort: non]
"""
import importlib.util
import os


def _voisin(nom):
    """Charge un module de signal voisin par son chemin.

    ① RÔLE — La seule écriture du chargement.
    ② CONTEXTE D'APPEL — Ce module, trois fois, à son chargement.
    ③ ENTRÉE — `nom` : le nom du fichier, sans « .py ».
    ④ CONDITIONS D'ENTRÉE — Le fichier est dans le dossier de ce module.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — importlib, sous un nom propre à ce module.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le juge charge un module de signal hors du chemin d'import (comme MODULE_SIGNAL_PEU_LIQUIDES.py).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le module voisin.
    ⑪ TERMINAISON — Rend la main, ou lève si le fichier manque.
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location(nom.lower() + "_pour_sans_les_banques", os.path.join(
        os.path.dirname(os.path.abspath(__file__)), nom + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_COMMUN = _voisin("MODULE_SIGNAL_RETOUR_MOYENNE")      # `controler_exclues`, `dates_controlees`
_FORCE = _voisin("MODULE_SIGNAL_FORCE_RELATIVE")
_RSI = _voisin("MODULE_SIGNAL_RSI2_CONNORS")


class MarcheSansExclues:
    """La vue du juge, privée des valeurs exclues.

    ① RÔLE — Donner au signal de la force relative une liste de membres sans les exclues, sans toucher à son calcul.
    ② CONTEXTE D'APPEL — `signaux_force_relative_sans_exclues`, une par appel.
    ③ ENTRÉE — `marche` : un `MarcheVuParUneValeur` · `exclues` : liste de clés contrôlée.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Un objet qui a les trois accès que lit le signal : `valeur`, `membres`, `une_fois`. [rend: 0]
    ⑥ TRAITEMENT — filtrer ce que rend `membres` ; ajouter les exclues à la clé de `une_fois`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La clé porte les exclues : sans elles, deux fiches partageant une vue se donneraient leur classement.
    ⑨ CE QUI CLOCHE — Si le signal d'origine se met à lire un autre accès de la vue, il lèvera AttributeError : voulu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — — [sort: non]
    """

    def __init__(self, marche, exclues):
        """Garde la vue et les exclues. ① RÔLE — ranger. ② CONTEXTE D'APPEL — voir la classe. ③ ENTRÉE — voir la classe.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — aucune. [rend: rien] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]
        """
        self._marche, self._exclues, self.valeur = marche, frozenset(exclues), marche.valeur

    def membres(self, jour, seances):
        """Rend les membres de l'indice ce jour-là, sans les exclues. ① RÔLE — filtrer. ② CONTEXTE D'APPEL — le signal.
        ③ ENTRÉE — `jour` : AAAA-MM-JJ · `seances` : combien. ④ CONDITIONS D'ENTRÉE — celles de la vue. ⑤ SORTIE — UNE
        valeur : {valeur : séances}. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — séances. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main, ou lève comme la vue. [sort: non]
        """
        return {v: s for v, s in self._marche.membres(jour, seances).items() if v not in self._exclues}

    def une_fois(self, cle, calcul):
        """Garde un calcul du jour. ① RÔLE — passer à la vue une clé qui dit les exclues. ② CONTEXTE D'APPEL — le signal.
        ③ ENTRÉE — `cle` : un n-uplet · `calcul` : une fonction sans argument. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE
        valeur : le résultat du calcul. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — voir la classe.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — la vue le garde. ⑪ TERMINAISON — rend la main. [sort: non]
        """
        return self._marche.une_fois(("sans_exclues", tuple(sorted(self._exclues))) + cle, calcul)


def _controler(qui, marche, exclues):
    """Refuse une liste d'exclusions mal formée ou un marché absent.

    ① RÔLE — La seule écriture de ces deux refus.
    ② CONTEXTE D'APPEL — Les deux fonctions de signal, à leur entrée.
    ③ ENTRÉE — `qui` : le nom de la fonction, pour le message · `marche` · `exclues`.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — `controler_exclues` du module commun, puis `marche` non None.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Sans `marche`, on ne sait pas quelle valeur est jouée, donc pas si elle est exclue.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _COMMUN.controler_exclues(qui, exclues)
    if marche is None:
        raise ValueError("%s : les cours des autres valeurs manquent (marche vaut None) ; la fiche doit demander « cours "
                         "de toutes les valeurs »" % qui)


def signaux_force_relative_sans_exclues(ohlcv, marche, periode, saut, nombre, exclues):
    """Rend les premières séances de mois où la valeur est parmi les plus fortes hausses de l'indice, exclues retirées.

    ① RÔLE — Décider les achats des idées C-35 (60 séances) et C-298 (21 séances).
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` ; l'épreuve du module.
    ③ ENTRÉE — Voir l'en-tête ; `periode`, `saut`, `nombre` : ceux de `signaux_force_relative`.
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — UNE valeur : ce que rend `signaux_force_relative`, la place étant comptée sans les exclues.
      [rend: 1]
    ⑥ TRAITEMENT — contrôler, puis appeler le signal d'origine sur la vue filtrée ; une exclue n'y est jamais classée.
    ⑦ UNITÉ — `i` : rang dans la série reçue.
    ⑧ POURQUOI — Voir l'en-tête.
    ⑨ CE QUI CLOCHE — Voir l'en-tête.
    ⑩ EFFET — Le classement du jour est gardé dans la vue, le temps d'une fiche.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler("signaux_force_relative_sans_exclues", marche, exclues)
    return _FORCE.signaux_force_relative(ohlcv, MarcheSansExclues(marche, exclues), periode, saut, nombre)


def memoire_signaux_force_relative_sans_exclues(periode, saut, nombre, exclues):
    """Rend la mémoire du signal sur la série de SA valeur : celle du signal d'origine.

    ① RÔLE — Déclarer combien de séances de `ohlcv` la décision lit (épreuve d'arrivée des signaux, 06-11-2026).
    ② CONTEXTE D'APPEL — `memoire_declaree` de cette épreuve, qui la trouve par son nom.
    ③ ENTRÉE — Les réglages de la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles du signal.
    ⑤ SORTIE — UNE valeur : un entier.
      [rend: 1]
    ⑥ TRAITEMENT — contrôler `exclues`, puis appeler la mémoire d'origine.
    ⑦ UNITÉ — Des séances, le jour décidé compris.
    ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _COMMUN.controler_exclues("memoire_signaux_force_relative_sans_exclues", exclues)
    return _FORCE.memoire_signaux_force_relative(periode, saut, nombre)


def _controler_chauffe(qui, chauffe):
    """Refuse une attente mal formée.

    ① RÔLE — La seule écriture de ce refus dans ce module.
    ② CONTEXTE D'APPEL — `signaux_rsi_sans_exclues` et sa mémoire, à leur entrée.
    ③ ENTRÉE — `qui` : le nom de la fonction, pour le message · `chauffe`.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — entier ≥ 0 ; un booléen est refusé (en Python, vrai vaut 1).
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Une valeur mal tapée doit arrêter le jeu, pas être devinée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    if isinstance(chauffe, bool) or not isinstance(chauffe, int) or chauffe < 0:
        raise ValueError("%s : chauffe doit être un entier d'au moins 0 (lu %r)" % (qui, chauffe))


def signaux_rsi_sans_exclues(ohlcv, marche, periode, seuil, tendance, achat, chauffe, exclues):
    """Rend les séances où le RSI passe (ou est) sous le seuil, après l'attente ; rien pour une valeur exclue.

    ① RÔLE — Décider les achats de l'idée C-86 (RSI sur 14 séances, seuil 25).
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` ; l'épreuve du module.
    ③ ENTRÉE — Voir l'en-tête ; `periode`, `seuil`, `tendance`, `achat` : ceux de `signaux_rsi2`, tous nommés par la fiche ·
      `chauffe` : aucun signal aux rangs 0 à `chauffe` − 1 de la série reçue.
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête ; dates AAAA-MM-JJ strictement croissantes.
    ⑤ SORTIE — UNE valeur : ce que rend `signaux_rsi2`, ou une liste vide pour une valeur exclue.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler `exclues`, `marche`, `chauffe` et les dates · ② appeler le signal d'origine, qui contrôle ses
      réglages · ③ retirer les signaux de rang < `chauffe` · ④ vider le résultat d'une exclue.
    ⑦ UNITÉ — RSI de 0 à 100 ; `i` : rang dans la série reçue.
    ⑧ POURQUOI — Le signal d'origine est appelé même pour une exclue : un réglage mal tapé est refusé partout, pas
      seulement sur les valeurs jouées. L'attente : voir l'en-tête.
    ⑨ CE QUI CLOCHE — Le signal n'exige pas que la valeur soit dans l'indice le soir du signal : le juge le vérifie au jour
      de l'achat. L'attente recommence à chaque morceau de série, comme dans MODULE_SIGNAL_RSI_REBOND.py.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler("signaux_rsi_sans_exclues", marche, exclues)
    _controler_chauffe("signaux_rsi_sans_exclues", chauffe)
    _COMMUN.dates_controlees("signaux_rsi_sans_exclues", ohlcv)
    signaux = [x for x in _RSI.signaux_rsi2(ohlcv, periode, seuil, tendance, achat) if x["i"] >= chauffe]
    return [] if marche.valeur in exclues else signaux


def memoire_signaux_rsi_sans_exclues(periode, seuil, tendance, achat, chauffe, exclues):
    """Rend la mémoire du signal : celle de `signaux_rsi2`, ou l'attente si elle est plus longue.

    ① RÔLE — Déclarer combien de séances de `ohlcv` la décision lit (épreuve d'arrivée des signaux, 06-11-2026).
    ② CONTEXTE D'APPEL — `memoire_declaree` de cette épreuve, qui la trouve par son nom.
    ③ ENTRÉE — Les réglages de la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles du signal.
    ⑤ SORTIE — UNE valeur : un entier ; 615 séances pour une période de 14 et une attente de 100.
      [rend: 1]
    ⑥ TRAITEMENT — contrôler `exclues` et `chauffe` ; rendre la plus grande de la mémoire d'origine et de `chauffe` + 1.
    ⑦ UNITÉ — Des séances, le jour décidé compris.
    ⑧ POURQUOI — R-708. Une série coupée à `chauffe` séances ou moins mettrait le jour décidé dans l'attente et lui
      retirerait un signal que la série entière donne.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _COMMUN.controler_exclues("memoire_signaux_rsi_sans_exclues", exclues)
    _controler_chauffe("memoire_signaux_rsi_sans_exclues", chauffe)
    return max(_RSI.memoire_signaux_rsi2(periode, seuil, tendance, achat), chauffe + 1)
