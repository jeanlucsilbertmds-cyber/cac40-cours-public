#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_ECART_ATTENDU.py — Lun 28-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat de l'idée C-203 du catalogue, « l'écart au prix attendu » : acheter une action qui a pris un retard inhabituel sur les autres actions de l'indice.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

ÉTAT AU 28-12-2026 : PRÉPARÉ, NON JOUÉ. Aucun gain n'a été calculé ni regardé pour cette idée.

COMMENT UNE FICHE LE NOMME (A-542, 30-10-2026) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_ECART_ATTENDU.py
    fonction_signal   = signaux_ecart_attendu
    reglages_signal   = {"periode": 60, "minimum": 57, "passe": 252, "passe_minimum": 240, "part": 0.9, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
    donnees_demandees = cours + cours de toutes les valeurs

① RÔLE — Dire quels soirs une action est en retard sur les autres, et l'est plus qu'à `part` des soirs passés. Chaque soir :
    1. sur les `periode` dernières séances, tracer la droite qui relie au mieux (moindres carrés) la variation de l'action à
       la variation moyenne des AUTRES actions de l'indice, celles du soir décidé ;
    2. le reste d'un jour est ce que la droite n'explique pas ; cumuler les restes jour après jour ; le dernier cumul vaut
       zéro ; l'ÉCART du soir = − la moyenne de ces cumuls. Négatif : l'action est en retard ;
    3. SIGNAL si l'écart est négatif, si sa taille dépasse celle de plus de `part` des écarts des `passe` séances d'avant,
       et si ces deux conditions n'étaient pas réunies la veille.
  L'achat est à l'ouverture du lendemain ; c'est le juge qui le fait (R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; appelé par `jouer` du
  juge, une fois par morceau de série de chaque valeur, avec `marche`, la vue des cours des autres valeurs bornée au
  jour demandé (`VueDuMarche`). Épreuves : tests/EPREUVES_DU_SIGNAL_ECART_ATTENDU_Lun_28-12-2026.py.
③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : un `MarcheVuParUneValeur` du juge · six réglages lus dans la
  fiche, sans valeur par défaut : `periode`, `minimum`, `passe`, `passe_minimum`, `part`, `exclues`.
④ CONDITIONS D'ENTRÉE — `periode` entier ≥ 3, `minimum` de 3 à `periode` ; `passe` entier ≥ 1, `passe_minimum` de 1 à
  `passe` ; `part` nombre de 0 compris à 1 non compris ; `exclues` liste de clés de valeurs ; dates AAAA-MM-JJ strictement
  croissantes ; clôtures finies et positives. Tout manquement LÈVE ValueError : le juge met alors la fiche « EN ÉCHEC »
  (R-734).
⑤ SORTIE — Le module expose `signaux_ecart_attendu` et `memoire_signaux_ecart_attendu`. [rend: 2]
⑥ TRAITEMENT — La même règle que le premier calcul, qui refaisait tout le marché chaque soir
  (etudes/FILE_DES_STRATEGIES_2026-12-24/compter1.py), avec trois économies qui ne changent aucun signal :
    · ne calculer que l'écart de SON action, pas celui des quarante ;
    · garder des sommes et les allonger d'une séance, au lieu de refaire les `periode` ; elles repartent de zéro dès que la
      composition de l'indice change, ou qu'une action revient d'un long trou ;
    · garder les écarts passés rangés par taille. Pour un soir isolé, s'arrêter dès que « non » est certain.
⑦ UNITÉ — SÉANCES de la bourse ; variations et écarts en fractions (−0,03 : 3 % de retard).
⑧ POURQUOI — Règle écrite et figée le 24-12-2026 à 17h02 AVANT tout comptage : etudes/FILE_DES_STRATEGIES_2026-12-24/
  REGLES_V1.md, partie 8 (BACKLOG A-1659). L'idée : un vendeur pressé fait décrocher une action des autres sans nouvelle
  propre ; elle les rattrape. PRIS DANS UNE ÉTUDE : 60 séances et la forme du calcul (Avellaneda et Lee, 2010, résumé lu).
  CHOIX DU CHAT, À VALIDER PAR JEAN-LUC : le seuil de 90 % (la vidéo V164 constate 93 % sur son exemple et ne donne pas de
  seuil) ; 252 séances de passé ; le premier soir seulement, sinon le même retard achète chaque soir ; le marché entier au
  lieu du secteur, que nos fichiers ne donnent pas ; 57 variations sur 60 et 240 écarts sur 252 suffisent.
  LES BANQUES : R-204 les exclut des signaux ; le juge ne le fait pas, donc la fiche nomme leurs clés dans `exclues`. Elles
  restent dans la moyenne des autres : c'est le marché.
  POURQUOI ALLER VITE : l'épreuve d'arrivée des signaux rejoue des milliers de soirs isolés ; le premier calcul aurait
  demandé des heures.
⑨ CE QUI CLOCHE — ① Un retard peut venir d'une vraie mauvaise nouvelle. ② Le juge ne montre pas une action de l'indice sans
  cours ce soir-là ; le compte du 24-12-2026 la gardait dans la moyenne. D'où 2 117 signaux ici et 2 113 dans ce compte :
  15 de plus, 11 de moins. ③ L'écart n'existe que les soirs où l'action est dans l'indice : une nouvelle entrée attend
  environ `passe_minimum` séances avant de pouvoir signaler. ④ Si l'écart de la veille n'est pas calculable, pas de signal :
  on ne sait pas si c'est le premier soir. ⑤ Une clé mal écrite dans `exclues` n'exclut rien et rien ne le dit ici :
  l'épreuve du module confronte les clés de la fiche au référentiel. ⑥ UN TROU DE PLUS DE 20 SÉANCES : les cours d'avant ne
  comptent plus, ni pour l'action ni dans la moyenne des autres, parce que le juge ne les montre pas. REGLES_V1.md ne parle pas
  de ce cas (« les séances absentes sont sautées ») : CHOIX DU CHAT, À VALIDER. Aucun soir concerné avant le 12-10-2018.
⑩ EFFET — LIT et exécute `programmes/MODULE_SIGNAL_RETOUR_MOYENNE.py` au chargement (il ne fait que définir des
  fonctions) ; garde des résultats dans la vue du juge, le temps d'une fiche ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si l'autre module manque. [sort: non]
"""
import bisect
import importlib.util
import math
import os

# LES CONTRÔLES COMMUNS (dates, exclusions), ÉCRITS UNE FOIS (R-708), chargés par leur chemin comme le fait
# programmes/MODULE_SIGNAL_PEU_LIQUIDES.py : le juge charge un module de signal hors du chemin d'import.
_spec = importlib.util.spec_from_file_location("module_signal_retour_moyenne_pour_ecart_attendu", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "MODULE_SIGNAL_RETOUR_MOYENNE.py"))
_COMMUN = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_COMMUN)


def _controler_reglages(periode, minimum, passe, passe_minimum, part, exclues):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture du contrôle des réglages.
    ② CONTEXTE D'APPEL — `signaux_ecart_attendu` et `memoire_signaux_ecart_attendu`, à leur entrée.
    ③ ENTRÉE — `periode`, `minimum`, `passe`, `passe_minimum`, `part`, `exclues` : les réglages lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — voir ④ de l'en-tête ; un booléen est refusé partout ; puis `controler_exclues`.
    ⑦ UNITÉ — Séances ; `part` est une fraction.
    ⑧ POURQUOI — Une valeur mal tapée doit arrêter le jeu, pas être devinée. Trois variations au moins : par deux points
      passe toujours une droite exacte, et il ne reste rien à mesurer. `part` à 1 ne signalerait jamais.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    for nom, lu, bas in (("periode", periode, 3), ("minimum", minimum, 3), ("passe", passe, 1), ("passe_minimum", passe_minimum, 1)):
        if isinstance(lu, bool) or not isinstance(lu, int) or lu < bas:
            raise ValueError("signaux_ecart_attendu : %s doit être un entier d'au moins %d (lu %r)" % (nom, bas, lu))
    if minimum > periode or passe_minimum > passe:
        raise ValueError("signaux_ecart_attendu : il faut minimum ≤ periode et passe_minimum ≤ passe (lu %d, %d, %d, %d)"
                         % (minimum, periode, passe_minimum, passe))
    if isinstance(part, bool) or not isinstance(part, (int, float)) or not 0 <= part < 1:
        raise ValueError("signaux_ecart_attendu : part doit être un nombre de 0 compris à 1 non compris (lu %r)" % (part,))
    _COMMUN.controler_exclues("signaux_ecart_attendu", exclues)


def _variation(avant, soir, valeur):
    """Rend la variation d'une clôture à la suivante, ou refuse une clôture inutilisable.

    ① RÔLE — Lire des cours sans jamais laisser passer un nombre faux dans une moyenne.
    ② CONTEXTE D'APPEL — `_Ecarts`, une fois par séance et par valeur.
    ③ ENTRÉE — `avant`, `soir` : deux séances qui se suivent · `valeur` : la clé de la valeur, pour le message.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : une fraction. Clôtures 100 puis 110 → 0,10.
      [rend: 1]
    ⑥ TRAITEMENT — convertir, exiger fini et strictement positif, puis soir ÷ avant − 1.
    ⑦ UNITÉ — Fraction.
    ⑧ POURQUOI — Un cours nul ou vide fabriquerait un retard énorme, donc un achat.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    try:
        a, b = float(avant["close"]), float(soir["close"])
    except (KeyError, TypeError, ValueError) as e:
        raise ValueError("signaux_ecart_attendu : clôture illisible de %s le %s ou le %s (%s: %s)"
                         % (valeur, avant.get("date"), soir.get("date"), type(e).__name__, e))
    if not (0 < a < math.inf and 0 < b < math.inf):
        raise ValueError("signaux_ecart_attendu : clôture inutilisable de %s le %s ou le %s (lu %r, %r)"
                         % (valeur, avant.get("date"), soir.get("date"), a, b))
    return b / a - 1


class _Ecarts:
    """Les écarts d'UNE valeur, soir par soir, avec les résultats déjà connus.

    ① RÔLE — Le seul calcul de l'écart au prix attendu.
    ② CONTEXTE D'APPEL — `signaux_ecart_attendu`, un objet par appel.
    ③ ENTRÉE — `marche` : la vue du juge · `periode`, `minimum`, `passe` : les réglages · `premier` : la première date de la
      série reçue.
    ④ CONDITIONS D'ENTRÉE — Réglages contrôlés.
    ⑤ SORTIE — L'objet. `cal` : les dates des séances de la bourse connues, dans l'ordre ; `rang` : leur numéro.
      [rend: 0]
    ⑥ TRAITEMENT — Voir les fonctions.
    ⑦ UNITÉ — Séances ; fractions.
    ⑧ POURQUOI — Les résultats communs à toutes les valeurs (variations, compositions, sommes du marché) vivent dans la vue
      (`une_fois`) : refaits pour chacune, ils coûteraient quarante fois plus.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Remplit les dictionnaires gardés dans la vue.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """

    def __init__(self, marche, periode, minimum, passe, premier):
        """Prépare le calendrier d'avant la première séance.

        ① RÔLE — Donner aux premiers soirs leur passé.
        ② CONTEXTE D'APPEL — `signaux_ecart_attendu`.
        ③ ENTRÉE — `self` ; `marche`, `periode`, `minimum`, `passe`, `premier` : voir la classe.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — `long` séances jusqu'à `premier` : assez pour l'écart du soir, celui de la veille, et les `passe`
          d'avant la veille.
        ⑦ UNITÉ — séances.
        ⑧ POURQUOI — la clé porte les trois réglages : deux versions qui diffèrent par l'un d'eux ne partagent rien.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — ceux de la classe.
        ⑪ TERMINAISON — rend la main.
          [sort: non]
        """
        self.marche, self.v, self.periode, self.minimum = marche, marche.valeur, periode, minimum
        self.long = periode + passe + 2
        # variations : {valeur: {jour: variation ou None, "": (de quand, à quand) elles sont complètes}} · sommes : {(composition,
        # jour): (somme des variations, nombre)} · soirs : {jour: composition} · noms : {membres: composition} ·
        # connus : {(valeur, jour): écart} · suites : {(valeur, composition): sommes cumulées}
        self.variations, self.sommes, self.soirs, self.noms, self.connus, self.suites = marche.une_fois(
            ("ecart_attendu", periode, minimum, passe), lambda: ({}, {}, {}, {}, {}, {}))
        self.cal = sorted({b["date"] for s in marche.membres(premier, self.long).values() for b in s})[-self.long:]
        self.rang = {d: k for k, d in enumerate(self.cal)}

    def avancer(self, jour):
        """Ajoute une séance au calendrier et rend son numéro.

        ① RÔLE — Suivre la bourse soir après soir.
        ② CONTEXTE D'APPEL — `signaux_ecart_attendu`, à chaque séance.
        ③ ENTRÉE — `self` ; `jour` : la séance décidée.
        ④ CONDITIONS D'ENTRÉE — jours croissants d'un appel à l'autre.
        ⑤ SORTIE — DEUX valeurs : le numéro du jour ; vrai si des séances où la valeur n'a pas de cours ont été ajoutées.
          [rend: 2]
        ⑥ TRAITEMENT — jour connu : rien ; sinon, si la bourse a coté entre le dernier jour connu et celui-ci, ajouter
          d'abord ces séances, puis le jour, et sa composition.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — une séance sautée fausserait « les `periode` dernières ».
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — allonge `cal` et `rang`.
        ⑪ TERMINAISON — rend la main.
          [sort: non]
        """
        if jour in self.rang:
            return self.rang[jour], False
        m, dernier, saut = self.marche.membres(jour, self.periode + 1), self.cal[-1] if self.cal else "", False
        if max((s[-2]["date"] for s in m.values() if len(s) > 1), default="") > dernier:
            saut = True
            for d in sorted({b["date"] for s in self.marche.membres(jour, self.long).values() for b in s
                             if dernier < b["date"] < jour}):
                self.rang[d] = len(self.cal)
                self.cal.append(d)
        self.rang[jour] = len(self.cal)
        self.cal.append(jour)
        self.composition(self.rang[jour], m)
        return self.rang[jour], saut

    def composition(self, k, m=None):
        """Rend la composition de l'indice un soir, et retient au passage les variations de ses membres.

        ① RÔLE — Dire qui sont « les autres » ce soir-là.
        ② CONTEXTE D'APPEL — `avancer`, `ecart`.
        ③ ENTRÉE — `self` ; `k` : le numéro du soir ; `m` : `marche.membres(ce jour, periode + 1)` si l'appelant l'a déjà,
          sinon None.
        ④ CONDITIONS D'ENTRÉE — 0 ≤ k < len(cal).
        ⑤ SORTIE — UNE valeur : le couple (numéro de composition, {membre : la date
          de son retour, si la vue ne montre rien de lui avant et que cette date est dans la fenêtre, sinon ""}).
          [rend: 1]
        ⑥ TRAITEMENT — jour déjà vu : rendu ; sinon ajouter la dernière variation de chaque membre ; si le passé d'un membre
          manque, relire d'un coup ses `long` dernières séances.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — la vue est demandée au jour k et jamais après : aucun avenir n'entre. LE RETOUR FAIT PARTIE DE LA
          COMPOSITION : la vue du soir cache les cours d'avant un trou de plus de 20 séances, mais `variations` peut les avoir
          gardés d'un soir plus ancien ; sans cette date, la moyenne des autres changeait selon les soirs déjà calculés
          (relecture du 28-12-2026, C1).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — remplit `soirs`, `noms`, `variations`.
        ⑪ TERMINAISON — rend la main.
          [sort: non]
        """
        jour = self.cal[k]
        if jour in self.soirs:
            return self.soirs[jour]
        m = self.marche.membres(jour, self.periode + 1) if m is None else m
        veille, debut = self.cal[k - 1] if k else "", self.cal[max(0, k - self.periode + 1)]
        for w, s in m.items():
            r = self.variations.get(w)
            if r is None or r[""][0] > max(debut, s[0]["date"]) or r[""][1] < veille:
                self.relire(jour, k)
                break
            r[""] = (r[""][0], max(r[""][1], jour))
            if jour not in r:
                r[jour] = _variation(s[-2], s[-1], w) if len(s) > 1 and s[-2]["date"] == veille else None
        bas = self.cal[max(0, k - self.periode)]
        retours = {w: s[0]["date"] if s[0]["date"] > bas else "" for w, s in m.items()}
        self.soirs[jour] = self.noms.setdefault(frozenset(retours.items()), (len(self.noms), retours))
        return self.soirs[jour]

    def relire(self, jour, k):
        """Retient toutes les variations des membres du jour, sur les `long` dernières séances.

        ① RÔLE — Remplir le passé d'une valeur qui arrive.
        ② CONTEXTE D'APPEL — `composition`.
        ③ ENTRÉE — `self` ; `jour`, `k` : le soir et son numéro.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — pour deux cours qui se suivent : la variation s'ils sont à deux séances de bourse qui se suivent,
          None sinon ; noter de quand à quand c'est complet : réuni à l'intervalle d'avant s'ils se touchent, sinon il le remplace.
        ⑦ UNITÉ — fractions.
        ⑧ POURQUOI — la variation à travers une séance absente n'est pas celle d'un jour. UN INTERVALLE, PAS UN
          DÉBUT : d'une action sortie de l'indice puis revenue, il peut manquer le milieu ; ne noter que le début le cachait, et
          le signal changeait selon l'ordre des appels (trouvé le 28-12-2026).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — remplit `variations`.
        ⑪ TERMINAISON — rend la main.
          [sort: non]
        """
        # la première séance du calendrier n'a pas de variation connue ici : l'intervalle commence après elle
        debut = self.cal[min(k, max(1, k - self.long + 1))]
        for w, s in self.marche.membres(jour, self.long).items():
            r = self.variations.setdefault(w, {})
            for a, b in zip(s, s[1:]):
                d = b["date"]
                if d not in r and self.rang.get(d):
                    r[d] = _variation(a, b, w) if a["date"] == self.cal[self.rang[d] - 1] else None
            de = max(debut, s[0]["date"])     # la vue ne montre rien d'avant un long trou : ne pas dire qu'on le connaît
            a, b = r.get("", (de, jour))
            r[""] = (min(a, de), max(b, jour)) if a <= jour and de <= b else (de, jour)

    def ecart(self, k):
        """Rend l'écart de la valeur au prix attendu, un soir.

        ① RÔLE — Les points 1 et 2 de la règle (① de l'en-tête).
        ② CONTEXTE D'APPEL — `signaux_ecart_attendu`.
        ③ ENTRÉE — `self` ; `k` : le numéro du soir.
        ④ CONDITIONS D'ENTRÉE — 0 ≤ k < len(cal).
        ⑤ SORTIE — UNE valeur : une fraction, négative en cas de retard, ou None : hors de l'indice, sans cours, moins de
          `periode` séances, moins de `minimum` variations communes, ou un marché immobile (aucune droite). Exemple à la
          main, trois séances : l'action fait 0, 0, −3 %, les autres 1, −1, 0 % → droite plate, restes +1, +1, −2 %, cumuls 1, 2,
          0 %, écart = −1 %.
          [rend: 1]
        ⑥ TRAITEMENT — sommes cumulées de x (les autres), y (l'action), x², xy, et de x et y multipliés par leur rang ; la
          fenêtre est une différence de deux cumuls. La somme des restes cumulés = la somme de chaque reste × le nombre de
          séances qui restent à courir, lui compris.
        ⑦ UNITÉ — Fraction.
        ⑧ POURQUOI — voir ⑥ de l'en-tête : `periode` fois moins de calculs.
        ⑨ CE QUI CLOCHE — les différences de cumuls perdent quelques chiffres : l'épreuve compare les signaux au calcul lent.
        ⑩ EFFET — remplit `connus`, `suites`, `sommes`.
        ⑪ TERMINAISON — rend la main.
          [sort: non]
        """
        jour = self.cal[k]
        if k < self.periode:
            return None
        if (self.v, jour) in self.connus:
            return self.connus[self.v, jour]
        e, (qui, m) = None, self.composition(k)
        if self.v in m and jour in self.variations[self.v]:
            bas = self.cal[k - self.periode]
            suite = self.suites.get((self.v, qui))
            if suite is None or suite[0][0] > bas or suite[-1][0] > jour or self.rang.get(suite[-1][0], -1) < k - self.periode:
                suite = self.suites[self.v, qui] = [(bas, 0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)]
            self.allonger(suite, qui, m, k)
            fin = suite[-1]
            debut = suite[-1 - self.periode]
            n, x, y, xx, xy, px, py = (f - d for f, d in zip(fin[1:], debut[1:]))
            if n >= self.minimum and xx - x * x / n > 1e-12 * xx:
                pente = (xy - x * y / n) / (xx - x * x / n)
                origine = y / n - pente * x / n
                e = -((fin[1] + 1) * (y - pente * x) - (py - pente * px) - origine * n * (n + 1) / 2) / n
        self.connus[self.v, jour] = e
        return e

    def allonger(self, suite, qui, m, k):
        """Allonge les sommes cumulées d'une valeur jusqu'au soir k, à composition fixe.

        ① RÔLE — Ne faire chaque séance qu'une fois.
        ② CONTEXTE D'APPEL — `ecart`.
        ③ ENTRÉE — `self` ; `suite` : une liste de (jour, n, Σx, Σy, Σx², Σxy, Σ rang·x, Σ rang·y) ; `qui`, `m` : la
          composition ; `k` : le soir.
        ④ CONDITIONS D'ENTRÉE — le dernier jour de `suite` est dans `cal`, au plus au soir k.
        ⑤ SORTIE — aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — par séance : y, la variation de l'action ; x, la moyenne des autres ; une séance où l'un des deux
          manque est comptée dans le calendrier, pas dans n ; rien n'est compté d'un membre avant son retour (`composition`).
        ⑦ UNITÉ — fractions.
        ⑧ POURQUOI — l'action est retirée de la somme du marché : elle ne s'explique pas elle-même.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — allonge `suite`, remplit `sommes`.
        ⑪ TERMINAISON — rend la main.
          [sort: non]
        """
        siennes = self.variations[self.v]
        _, n, sx, sy, sxx, sxy, spx, spy = suite[-1]
        for d in self.cal[self.rang[suite[-1][0]] + 1:k + 1]:
            y = siennes.get(d) if d > m[self.v] else None
            if y is not None:
                t = self.sommes.get((qui, d))
                if t is None:
                    z = [u for u in (self.variations[w].get(d) for w, retour in m.items() if d > retour) if u is not None]
                    t = self.sommes[qui, d] = (sum(z), len(z))
                if t[1] > 1:
                    x, n = (t[0] - y) / (t[1] - 1), n + 1
                    sx, sy, sxx, sxy, spx, spy = sx + x, sy + y, sxx + x * x, sxy + x * y, spx + n * x, spy + n * y
            suite.append((d, n, sx, sy, sxx, sxy, spx, spy))


def _en_retard(ranges, ecart, passe_minimum, part):
    """Dit si un écart est un retard inhabituel.

    ① RÔLE — Le point 3 de la règle, sans la veille.
    ② CONTEXTE D'APPEL — `signaux_ecart_attendu`, pour le soir et pour la veille.
    ③ ENTRÉE — `ranges` : les tailles des écarts d'avant, triées · `ecart` : celui du soir, ou None · `passe_minimum` · `part`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai, faux, ou None si on ne peut pas le dire. Tailles 1 à 10, écart −9,5, part 0,9 : 9 sur 10 sont
      plus petites, ce n'est pas PLUS de 90 % → faux ; écart −11 → vrai ; écart +11 → faux.
      [rend: 1]
    ⑥ TRAITEMENT — compter les tailles strictement plus petites ; il en faut une part STRICTEMENT au-dessus de `part`.
    ⑦ UNITÉ — Fractions.
    ⑧ POURQUOI — « Dépasse 90 % des |E| » (REGLES_V1.md, partie 8).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if ecart is None or len(ranges) < passe_minimum:
        return None
    return ecart < 0 and bisect.bisect_left(ranges, abs(ecart)) / len(ranges) > part


def signaux_ecart_attendu(ohlcv, marche, periode, minimum, passe, passe_minimum, part, exclues):
    """Rend les soirs où la valeur vient de prendre un retard inhabituel sur les autres actions de l'indice.

    ① RÔLE — Décider les achats de l'idée C-203.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par morceau
      de série de chaque valeur ; l'épreuve du module ; l'épreuve d'arrivée des signaux.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : `MarcheVuParUneValeur` (attribut `valeur`, fonctions
      `membres(jour, seances)` et `une_fois(cle, calcul)`) · `periode`, `minimum`, `passe`, `passe_minimum`, `part`,
      `exclues` : lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête ; `marche` n'est pas None.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang, "ecart": fraction négative}, vide si aucune.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler les réglages et les dates ; valeur exclue → aucun signal · ② soir par soir : son écart, et les
      `passe` écarts d'avant, tenus rangés · ③ signaler si le soir est en retard et si la veille ne l'était pas, chacun
      comparé à SES `passe` soirs d'avant.
    ⑦ UNITÉ — `i` : rang dans la série reçue.
    ⑧ POURQUOI — Voir l'en-tête. UN SOIR ISOLÉ (série d'une séance) : la plupart ne signalent pas ; dès que trop d'écarts
      passés sont aussi grands, « non » est certain et le reste n'est pas calculé.
    ⑨ CE QUI CLOCHE — Que la valeur soit encore dans l'indice à la séance d'achat n'est pas vérifié ici : le soir du
      signal, on ne le sait pas ; `achat_admis` du juge le fait.
    ⑩ EFFET — Celui de `_Ecarts`.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(periode, minimum, passe, passe_minimum, part, exclues)
    if marche is None:
        raise ValueError("signaux_ecart_attendu : les cours des autres valeurs manquent (marche vaut None) ; la fiche doit "
                         "demander « cours de toutes les valeurs »")
    dates = _COMMUN.dates_controlees("signaux_ecart_attendu", ohlcv)
    if marche.valeur in exclues or not dates:
        return []
    E = _Ecarts(marche, periode, minimum, passe, dates[0])
    out, ranges, avant = [], None, None
    for i, jour in enumerate(dates):
        k, saut = E.avancer(jour)
        if saut:
            ranges = None
        if k < periode + passe:
            continue
        if ranges is None and len(dates) == 1:
            e, aussi_grands = E.ecart(k), 0
            if e is None or e >= 0:
                return []
            for haut in range(k, k - passe, -32):
                aussi_grands += sum(x is not None and abs(x) >= abs(e)
                                    for x in (E.ecart(j) for j in range(max(haut - 32, k - passe), haut)))
                if aussi_grands > (1 - part) * passe + 1:
                    return []
        if ranges is None:                    # les écarts des `passe` soirs d'avant la veille
            debut = k - 1 - passe
            ranges = sorted(abs(x) for x in (E.ecart(j) for j in range(max(debut, 0), k - 1)) if x is not None)
            avant = _en_retard(ranges, E.ecart(k - 1), passe_minimum, part) if debut >= periode else None
        vieux, neuf = E.ecart(k - 1 - passe) if k - 1 - passe >= 0 else None, E.ecart(k - 1)
        if vieux is not None:
            del ranges[bisect.bisect_left(ranges, abs(vieux))]
        if neuf is not None:
            bisect.insort(ranges, abs(neuf))
        ce_soir = _en_retard(ranges, E.ecart(k), passe_minimum, part)
        if ce_soir and avant is False:
            out.append({"i": i, "ecart": E.ecart(k)})
        avant = ce_soir
    return out


def memoire_signaux_ecart_attendu(periode, minimum, passe, passe_minimum, part, exclues):
    """Rend la mémoire de `signaux_ecart_attendu` sur la série de SA valeur : une séance.

    ① RÔLE — Déclarer combien de séances de `ohlcv` la décision lit, pour l'épreuve d'arrivée des signaux (décision de
      Jean-Luc du 06-11-2026 à 19h41).
    ② CONTEXTE D'APPEL — `memoire_declaree` de cette épreuve, qui la trouve par son nom.
    ③ ENTRÉE — `periode`, `minimum`, `passe`, `passe_minimum`, `part`, `exclues` : les réglages de la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : 1.
      [rend: 1]
    ⑥ TRAITEMENT — contrôler, puis rendre 1.
    ⑦ UNITÉ — Des séances, le jour décidé compris.
    ⑧ POURQUOI — Tout le passé se lit sur les séances rendues par `marche`, que cette épreuve donne entières jusqu'au jour
      décidé ; la série reçue ne donne que la date. Le vrai passé lu : `periode` + `passe` + 2 séances de la bourse.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(periode, minimum, passe, passe_minimum, part, exclues)
    return 1
