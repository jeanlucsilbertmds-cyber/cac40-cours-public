#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONTROLER_LES_SOURCES — dire chaque soir si une source ou une idée est en train de se perdre (règle R-779, A-1664).

① RÔLE — Contrôler la liste des sources, echanges/REFERENTIEL_DES_SOURCES.csv : bien formée, tenue à jour, et chaque idée
  notée finit au catalogue ; depuis le 26-12-2026, aussi les fiches des idées (huit rubriques, aucune vide). C'est le « filet 3 » de R-779 : la consigne donnée à Claude (filet 1) et le rattrapage du jour
  (filet 2) reposent sur son attention ; un programme, lui, n'oublie pas.
② CONTEXTE D'APPEL — `programmes/audit_ecosysteme.py` (le radar du soir), maillon 10octies ; à la main :
  `python3 programmes/CONTROLER_LES_SOURCES.py <racine>`.
③ ENTRÉE — La racine du dépôt. Lit la liste des sources, le catalogue des idées et leurs fiches ; leurs noms, leurs colonnes et les
  états permis viennent de `CONTRATS_DES_FICHIERS` (R-708 : une chose écrite deux fois diverge toujours).
④ CONDITIONS D'ENTRÉE — Les deux fichiers existent et portent la ligne de colonnes de leur contrat.
⑤ SORTIE — UNE valeur, le code de sortie : 0 rien à dire · 1 au moins un défaut ou un oubli · 2 contrôle impossible (R-734).
⑥ TRAITEMENT — voir `controler`.
⑦ UNITÉ — Des lignes de la liste, des idées, des jours.
⑧ POURQUOI — Jean-Luc, 25-12-2026 à 15h13 et 15h18 : les pistes ouvertes dans ses conversations se perdaient. X, demandé le
  24-12-2026, manquait au BACKLOG le lendemain. Accord pour écrire ce contrôle : 15h59, « 1 ».
⑨ CE QUI CLOCHE — Il ne lit pas les conversations : une source dont Claude n'a rien écrit nulle part lui échappe ; seul le
  rattrapage du jour peut la retrouver. Il ne juge pas si une source est bonne. Les trois délais sont des choix du Chat.
⑩ EFFET — N'écrit aucun fichier ; écrit à l'écran quand il est lancé à la main.
⑪ TERMINAISON — Rend la main ; aucun appel réseau.
  [sort: oui]
"""
import collections
import csv
import datetime
import os
import re
import sys
import unicodedata
from zoneinfo import ZoneInfo

import CONTRATS_DES_FICHIERS as C
import TENIR_LES_FICHES_DES_IDEES as FICHES

# LES DÉLAIS, en jours. Choix du Chat du 25-12-2026, non décidés par Jean-Luc ; à revoir au rendez-vous du 25-01-2027.
RATTRAPAGE_MAX = 3      # le rattrapage se fait à la première conversation du jour ; 3 laisse passer un week-end sans conversation
IDEE_MAX = 14           # une idée notée attend la livraison suivante ; deux semaines sans livraison ne sont pas normales
REVUE_MAX = 20          # un passage tous les 15 jours (Jean-Luc, 25-12-2026 à 16h18), plus quelques jours de battement
# Les idées entrées au catalogue jusqu'à ce jour compris nomment leur source en toutes lettres (R-779 ③).
DERNIER_JOUR_SANS_NUMERO = datetime.date(2026, 12, 25)
NUMERO = re.compile(r"\bS-\d{3,}\b")
IDEE_A_VERSER = re.compile(r"IDEES? A VERSER\b(?:\s*\(([^)]*)\))?")      # se cherche dans un texte passé par `sans_accents`


def sans_accents(texte):
    """Rend `texte` en majuscules, sans accents.

    ① RÔLE — Retrouver une mention quelle que soit la façon de l'écrire : « IDÉE À VERSER », « Idée à verser », « IDEE A VERSER ».
    ② CONTEXTE D'APPEL — `controler`.
    ③ ENTRÉE — `texte`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte transformé.
      [rend: 1]
    ⑥ TRAITEMENT — ① séparer chaque lettre de son accent · ② retirer les accents · ③ mettre en majuscules.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une idée notée sans accent serait restée hors du catalogue sans que personne le dise (relecteur, 25-12-2026).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return "".join(c for c in unicodedata.normalize("NFD", texte) if not unicodedata.combining(c)).upper()


def lire_une_date(texte):
    """Rend la date écrite en tête de `texte`, ou None.

    ① RÔLE — La seule lecture d'une date de la liste : JJ-MM-AAAA (forme des en-têtes) ou AAAA-MM-JJ (forme du catalogue).
    ② CONTEXTE D'APPEL — `date_de_l_en_tete`, `controler`.
    ③ ENTRÉE — `texte` : une case ou un morceau de ligne.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une date, ou None si le texte ne commence pas par une date qui existe.
      [rend: 1]
    ⑥ TRAITEMENT — ① essayer chaque forme sur les dix premiers caractères · ② une date impossible (31-02) rend None.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « 2 mars » ou « choix de Jean-Luc » sont des rappels permis, pas des dates : ils rendent None sans erreur.
    ⑨ CE QUI CLOCHE — Une date écrite au milieu d'une phrase n'est pas vue.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    for forme in ("%d-%m-%Y", "%Y-%m-%d"):
        try:
            return datetime.datetime.strptime((texte or "").strip()[:10], forme).date()
        except ValueError:
            pass
    return None


def lire_un_tableau(chemin, colonnes):
    """Rend les lignes d'en-tête et les lignes du tableau `chemin`, colonnes vérifiées.

    ① RÔLE — Lire un tableau à commentaires « # » et refuser celui dont les colonnes ne sont pas celles du contrat.
    ② CONTEXTE D'APPEL — `controler`, pour la liste des sources puis pour le catalogue.
    ③ ENTRÉE — `chemin` · `colonnes` : la liste du contrat, dans l'ordre.
    ④ CONDITIONS D'ENTRÉE — Séparateur « ; », UTF-8 avec ou sans marque de début.
    ⑤ SORTIE — DEUX valeurs : les lignes « # » du haut du fichier · les lignes du tableau, en listes de cases.
      [rend: 2]
    ⑥ TRAITEMENT — ① mettre à part les lignes « # » qui précèdent les colonnes · ② lire le reste · ③ comparer la première
      ligne au contrat, lever ValueError si elle diffère.
    ⑦ UNITÉ — Des lignes.
    ⑧ POURQUOI — Des listes et non des dictionnaires : une case en trop ou manquante reste visible.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main, ou lève OSError (fichier absent) ou ValueError (colonnes).
      [sort: non]
    """
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        tout = f.read().splitlines(keepends=True)
    n = 0
    while n < len(tout) and tout[n].startswith("#"):
        n += 1
    lignes = [x for x in csv.reader(tout[n:], delimiter=";") if x]
    if not lignes or lignes[0] != colonnes:
        raise ValueError("%s : les colonnes ne sont pas celles du contrat" % os.path.basename(chemin))
    return tout[:n], lignes[1:]


def date_de_l_en_tete(en_tete, titre):
    """Rend la date de la ligne « # <titre> : JJ-MM-AAAA … », ou None.

    ① RÔLE — Lire quand le rattrapage, ou la revue, a eu lieu pour la dernière fois.
    ② CONTEXTE D'APPEL — `controler`.
    ③ ENTRÉE — `en_tete` : les lignes « # » du haut de la liste · `titre` : « Dernier rattrapage » ou « Dernière revue ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la date, ou None (ligne absente, ou date illisible).
      [rend: 1]
    ⑥ TRAITEMENT — Prendre la première ligne qui commence par « # <titre> : », lire la date qui suit.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    debut = "# %s :" % titre
    for ligne in en_tete:
        if ligne.startswith(debut):
            return lire_une_date(ligne[len(debut):])
    return None


def controler(racine, aujourd_hui=None):
    """Rend les défauts de forme de la liste des sources, et ce qui est en train de s'oublier.

    ① RÔLE — Le contrôle entier, dans une fonction que le radar appelle (R-708).
    ② CONTEXTE D'APPEL — `main` ; le maillon 10octies du radar ; les épreuves.
    ③ ENTRÉE — `racine` : le dépôt · `aujourd_hui` : la date du jour ; None → celle de Paris.
    ④ CONDITIONS D'ENTRÉE — Celles de `lire_un_tableau`.
    ⑤ SORTIE — DEUX valeurs, des listes de phrases : les défauts (la liste est abîmée) · les oublis (elle n'est pas suivie).
      [rend: 2]
    ⑥ TRAITEMENT — DÉFAUTS : ① nombre de cases, case vide · ② numéro mal formé ou en double, nom en double, trou dans la
      suite des numéros (une ligne ne se supprime jamais, R-779) · ③ état hors des
      six, famille hors des dix · ④ fichier de la case « contenu » absent. OUBLIS : ⑤ date de rappel (`a_revoir`) passée · ⑥ idée notée « IDÉE À
      VERSER », dans n'importe quelle case, avec ou sans accents, depuis plus de IDEE_MAX jours, ou sans date lisible · ⑦ idée entrée au catalogue après
      DERNIER_JOUR_SANS_NUMERO sans numéro de source connu · ⑧ rattrapage trop ancien, absent ou daté du futur · ⑨ de même
      pour la revue · ⑩ fiche d'idée mal nommée ou incomplète, par TENIR_LES_FICHES_DES_IDEES.controler.
    ⑦ UNITÉ — Des phrases, une par constat.
    ⑧ POURQUOI — Deux listes : une liste abîmée se répare au clavier, un oubli demande un travail. ⑨ existe parce que, le
      25-12-2026, une seule des 83 sources portait une date de rappel : sans revue, les autres dormiraient sans bruit.
    ⑨ CE QUI CLOCHE — Une source écartée n'est plus rappelée (⑤). Une case « contenu » qui commence par « branche » n'est pas
      vérifiée : le radar n'a pas les autres branches. La dernière ligne supprimée ne se voit pas : aucun trou. Un rappel
      écrit « 01/10/2026 » ou au milieu d'une phrase, et une idée datée du futur, ne se voient pas non plus (BACKLOG A-1665 ⑦). Un rappel sans date (« choix de Jean-Luc ») n'est vu que par la revue.
    ⑩ EFFET — Lit deux fichiers, et les fiches des idées.
    ⑪ TERMINAISON — Rend la main, ou lève l'erreur de `lire_un_tableau`.
      [sort: non]
    """
    jour = aujourd_hui or datetime.datetime.now(ZoneInfo("Europe/Paris")).date()
    col = C.SOURCES_COLONNES
    en_tete, lignes = lire_un_tableau(os.path.join(racine, C.LISTE_DES_SOURCES), col)
    _, idees = lire_un_tableau(os.path.join(racine, C.CATALOGUE_DES_IDEES), C.CATALOGUE_DES_IDEES_COLONNES)
    defauts, oublis, bonnes = [], [], []
    for x in lignes:
        if len(x) != len(col) or not all(case.strip() for case in x):
            defauts.append("%s : case vide, en trop ou manquante" % x[0][:40])
        if len(x) == len(col):
            bonnes.append(dict(zip(col, x)))
    for cle in ("numero", "nom"):
        for valeur, n in collections.Counter(s[cle].strip().lower() for s in bonnes).items():
            if n > 1:
                defauts.append("%s en double : %s" % (cle, valeur[:60]))
    rangs = {int(x[0][2:]) for x in lignes if NUMERO.fullmatch(x[0])}
    for n in sorted(set(range(1, max(rangs, default=0) + 1)) - rangs):
        defauts.append("S-%03d manque : une ligne a disparu ou son numéro est abîmé" % n)
    for s in bonnes:
        num = s["numero"]
        if not NUMERO.fullmatch(num):
            defauts.append("numéro mal formé : %s" % num[:40])
        if s["etat"] not in C.ETATS_DES_SOURCES:
            defauts.append("%s : état inconnu « %s »" % (num, s["etat"][:30]))
        if s["type"] not in C.FAMILLES_DES_SOURCES:
            defauts.append("%s : famille inconnue « %s »" % (num, s["type"][:30]))
        contenu = s["contenu"].split(" (")[0].strip()
        if contenu not in ("", "—") and not contenu.startswith("branche ") and not os.path.exists(os.path.join(racine, contenu)):
            defauts.append("%s : fichier absent, %s" % (num, contenu[:90]))
        rappel = lire_une_date(s["a_revoir"])
        if rappel and rappel < jour and s["etat"] != C.SOURCE_ECARTEE:
            oublis.append("%s (%s) devait être revue le %s" % (num, s["nom"][:50], rappel.strftime("%d-%m-%Y")))
        for trouve in IDEE_A_VERSER.finditer(sans_accents(" ; ".join(s.values()))):
            notee = lire_une_date(trouve.group(1))
            if notee is None:
                oublis.append("%s : une idée à verser n'a pas de date lisible" % num)
            elif (jour - notee).days > IDEE_MAX:
                oublis.append("%s : une idée attend le catalogue depuis le %s" % (num, notee.strftime("%d-%m-%Y")))
    connus = {s["numero"] for s in bonnes}
    rang = {nom: i for i, nom in enumerate(C.CATALOGUE_DES_IDEES_COLONNES)}
    for x in idees:
        if len(x) != len(rang):
            continue            # la forme du catalogue appartient à TENIR_LE_CATALOGUE_DES_IDEES (maillon et épreuves à lui)
        entree = lire_une_date(x[rang["date"]])
        if entree and entree > DERNIER_JOUR_SANS_NUMERO and not connus.intersection(NUMERO.findall(x[rang["source"]])):
            oublis.append("idée %s : aucune source connue (numéro S-…)" % x[rang["numero"]])
    for titre, limite in (("Dernier rattrapage", RATTRAPAGE_MAX), ("Dernière revue", REVUE_MAX)):
        fait = date_de_l_en_tete(en_tete, titre)
        if fait is None:
            oublis.append("« %s » : ligne absente ou date illisible en tête de la liste" % titre)
        elif fait > jour:
            oublis.append("« %s » est daté du futur : %s" % (titre, fait.strftime("%d-%m-%Y")))
        elif (jour - fait).days > limite:
            oublis.append("« %s » date du %s, plus de %d jours" % (titre, fait.strftime("%d-%m-%Y"), limite))
    oublis += FICHES.controler(racine, {x[rang["numero"]] for x in idees if len(x) == len(rang)})
    return defauts, oublis


def main(argv):
    """Lance le contrôle à la main et rend le code de sortie.

    ① RÔLE — Donner le contrôle en ligne de commande.
    ② CONTEXTE D'APPEL — La fin du fichier.
    ③ ENTRÉE — `argv` : le nom du programme, puis la racine.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2, voir l'en-tête.
      [rend: 1]
    ⑥ TRAITEMENT — Appeler `controler`, imprimer une ligne par constat, puis le bilan.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit à l'écran.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if len(argv) != 2:
        print("usage : python3 programmes/CONTROLER_LES_SOURCES.py <racine>")
        return 2
    try:
        defauts, oublis = controler(argv[1])
    except Exception as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s : %s" % (type(e).__name__, e))
        return 2
    for x in defauts:
        print("DÉFAUT  " + x)
    for x in oublis:
        print("OUBLI   " + x)
    print("%d défaut(s), %d oubli(s)" % (len(defauts), len(oublis)))
    return 1 if defauts or oublis else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
