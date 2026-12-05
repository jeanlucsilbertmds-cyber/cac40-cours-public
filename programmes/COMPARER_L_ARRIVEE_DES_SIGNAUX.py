#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
COMPARER_L_ARRIVEE_DES_SIGNAUX.py — Jeu 03-12-2026 (Paris), lot R3B. Simulation uniquement : aucun ordre réel.
EN SERVICE · module · Rôle : dire si un programme de signal se sert des cours qui suivent le jour du signal.

LE SENS EN TÊTE — Loi R-505 v2, étape 3 (ligne E3-SIGNAL-SANS-AVENIR de la grille, n°49, A-674, A-692) : « on le
calcule sur chaque jour d'une période de 400 séances, une fois avec tous les cours, une fois en cachant ce qui suit ce
jour ; si une décision change, le programme est refusé ». Ce travail EXISTE depuis le 31-10-2026 : l'épreuve
tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py le joue CHAQUE SOIR sur chaque programme de signal du dépôt,
sur le fichier maître et sur les 20 ans (décisions de Jean-Luc du 31-10-2026 à 21h15, n°72 du 01-11-2026, n°213 du
05-11-2026 à 23h57 « Ces 400 jours, plus 400 jours répartis sur les 20 ans », et du 06-11-2026 à 19h41). Sa
comparaison vivait DANS le fichier d'épreuve ; la grille exige une FONCTION de programmes/ que le prouveur des lignes
puisse neutraliser. Elle est DÉPLACÉE ici À L'OCTET (programme de déplacement : PLAN_R505/preuves/R3B_outils/
deplacer_comparer.py, par l'arbre syntaxique), avec les deux fonctions et les deux constantes qu'elle lit : une seule
définition (R-708 : deux définitions d'une même chose divergent toujours). L'épreuve l'importe.

① RÔLE — `comparer` (le cœur), `dates_eprouvees` (quels jours), `decision_depuis_l_origine` (le diagnostic de la
  mémoire), FENETRE et MEMOIRE_TROP_COURTE.
② CONTEXTE D'APPEL — tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py (chaque soir, `eprouver_un_signal`) ;
  tests/EPREUVES_DU_LOT_R3B_Jeu_03-12-2026.py (cas SA1, protocole « --un-cas »).
③ ENTRÉE — Voir chaque fonction. ④ CONDITIONS D'ENTRÉE — —.
⑤ SORTIE — Voir chaque fonction.
⑥ TRAITEMENT — Définitions seulement.
⑦ UNITÉ — Séances (rangs), dates AAAA-MM-JJ.
⑧ POURQUOI — Voir « LE SENS EN TÊTE ».
⑨ CE QUI CLOCHE — ① Les textes des trois fonctions sont ceux de l'épreuve, gardés TELS QUELS : ils parlent encore
  de « l'en-tête » de l'épreuve (limites ①, ⑨ ②, « LE TEST », « LA MÉMOIRE DÉCLARÉE ») — c'est l'en-tête de
  tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py qu'il faut lire. ② Le déplacement change le code que la
  série de sabotages de cette épreuve EXÉCUTE (neuf sabotages visent désormais ce fichier) : la série doit être
  REJOUÉE sur GitHub avant toute installation (environ 34 min × 2 machines, relevé de la grille). ③ La remarque
  « remplacer `comparer` dans `__main__` » de la limite ⑩ de l'épreuve reste vraie : l'épreuve importe le NOM dans
  son espace global, où l'appel le cherche.
⑩ EFFET — Aucun au chargement.
⑪ TERMINAISON — Rend la main ; voir chaque fonction (un appel du signal peut ne pas revenir).
"""

# LA FENÊTRE, en séances : le nombre des DERNIÈRES DATES coupées dans la série entière que le juge joue. Décisions et
# réversibilité : le commentaire au-dessus de l'import, dans tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py.
FENETRE = 400
# LE MOT DU DIAGNOSTIC DE LA MÉMOIRE (tour t6), écrit une fois : le refus d'une mémoire trop courte le porte, et le
# cas A12 de l'épreuve le cherche. Il ne contient pas « seulement », le mot des refus « lit l'avenir » (A3).
MEMOIRE_TROP_COURTE = "MÉMOIRE DÉCLARÉE TROP COURTE"


def dates_eprouvees(s):
    """Rend les rangs des jours coupés dans une série : les FENETRE derniers, plus FENETRE répartis depuis l'origine.

    ① RÔLE — Porter, à UN seul endroit, la règle de la décision n°213 (« quels jours vérifier »).
    ② CONTEXTE D'APPEL — `comparer`, une fois par valeur et par fichier ; `tricheurs_des_donnees`, pour les
      préconditions ; le sabotage S_valeur_hors_indice_sautee.
    ③ ENTRÉE — `s` : la série entière d'une valeur, triée par date.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste triée, sans doublon, des rangs retenus. Avec L = len(s) et D = max(0, L − FENETRE) :
      les rangs D à L − 1, plus les rangs 0, p, 2p… sous D, de pas p = max(1, D // FENETRE). Exemples réels : le maître
      (L ≤ 727) → tous ses rangs ; SOCIETE_GENERALE aux 20 ans (L = 6 844) → D = 6 444, p = 16, 403 + 400 = 803 rangs.
      [rend: 1]
    ⑥ TRAITEMENT — Deux plages, puis leur union triée.
    ⑦ UNITÉ — Des rangs dans la série (séances).
    ⑧ POURQUOI — Décision n°213 de Jean-Luc (05-11-2026, 23h57, « 2 ») : « Ces 400 jours, plus 400 jours répartis sur
      les 20 ans. Chaque époque est vérifiée. » Pas fixe depuis l'origine (superviseur R-759 du 05-11-2026, §6). Le
      pas est arrondi vers le bas : il y a au moins FENETRE jours répartis, jusqu'au début de la fenêtre.
    ⑨ CE QUI CLOCHE — Le nombre de jours répartis va de FENETRE à 2 × FENETRE − 1 selon l'arrondi (une série de
      799 séances a les 399 premiers rangs, pas 1, plus 400 : toutes ses séances). Un jour entre deux jours répartis
      n'est pas vu (⑨ ② de l'en-tête).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    debut = max(0, len(s) - FENETRE)
    recentes = list(range(debut, len(s)))
    reparties = list(range(0, debut, max(1, debut // FENETRE)))
    return sorted(set(reparties) | set(recentes))


def decision_depuis_l_origine(neuf, s, j):
    """Rejoue la date de rang j DEPUIS L'ORIGINE avec un module rechargé, et dit si elle y est signalée.

    ① RÔLE — Le DIAGNOSTIC obligatoire (superviseur R-759 du 06-11-2026, condition ①) : séparer « la mémoire déclarée
      est trop courte » de « le signal lit l'avenir » quand une coupe à la mémoire décide autrement que la série entière.
    ② CONTEXTE D'APPEL — `comparer`, au plus une fois par valeur, seulement quand elle coupe à la mémoire et va refuser.
    ③ ENTRÉE — `neuf` : une fonction sans argument qui rend le signal fraîchement rechargé (`charger` de
      `eprouver_un_signal`) · `s` : la série entière · `j` : le rang de la date fautive.
    ④ CONDITIONS D'ENTRÉE — 0 ≤ j < len(s).
    ⑤ SORTIE — UNE valeur : True si le rang j est signalé sur la série coupée à j depuis l'origine, False sinon, None si
      cet appel lève (une erreur qui n'est pas de l'environnement). Exemple (A12) : le module honnête à mémoire trop
      courte, sa date fautive rejouée depuis l'origine → la même décision que la série entière.
      [rend: 1]
    ⑥ TRAITEMENT — ① recharger le signal (`neuf`) · ② l'appeler sur s[:j + 1] · ③ dire si le dernier rang est signalé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une coupe depuis l'origine, comme avant le tour t6, ne contient aucun cours postérieur à j : si elle
      décide comme la série entière, l'écart venait des séances que la mémoire a retirées, pas de l'avenir. Le module
      est RECHARGÉ : la série entière vient d'être appelée, et un module qui l'aurait retenue (le tricheur `memoire`)
      relirait sinon l'avenir dans la coupe, et serait excusé à tort.
    ⑨ CE QUI CLOCHE — Un état gardé hors des modules (un fichier, une bibliothèque) n'est pas oublié par le
      rechargement (limite ① de l'en-tête).
    ⑩ EFFET — Recharge le module de signal ; celui de la fonction de signal.
    ⑪ TERMINAISON — Rend la main, ou relance une MemoryError ou une OSError ; un appel de la fonction de signal peut ne
      pas revenir (le délai du sous-processus l'arrête).
      [sort: non]
    """
    sig = neuf()
    try:
        sortie = sig(s[:j + 1])
    except (MemoryError, OSError):
        raise
    except Exception:
        return None
    return any(x["i"] == j for x in sortie)


def comparer(sig, s, dans, memoire=None, neuf=None):
    """Compare, pour chaque date retenue par `dates_eprouvees`, le signal sur la série coupée à ce jour et sur la série entière.

    ① RÔLE — Le cœur du test : dire si un signal se sert de l'avenir sur une série.
    ② CONTEXTE D'APPEL — `eprouver_un_signal`, une fois par valeur et par fichier de référence.
    ③ ENTRÉE — `sig` : le signal (un `SignalNomme` du juge, fraîchement chargé) · `s` : la série ENTIÈRE d'une valeur,
      dans un fichier de référence · `dans` : une fonction, d'une date AAAA-MM-JJ à vrai si la valeur est dans l'indice
      ce jour-là (les passages du lecteur unique, par `dans_l_indice` du juge) · `memoire` : None pour couper depuis
      l'origine (le maître ; un module sans mémoire déclarée), ou la mémoire déclarée, en séances · `neuf` : avec une
      mémoire, la fonction qui rend le signal rechargé, pour le diagnostic.
    ④ CONDITIONS D'ENTRÉE — `s` est triée par date ; `neuf` est donné quand `memoire` l'est.
    ⑤ SORTIE — QUATRE valeurs : le motif (None si aucun écart, sinon la date et le sens de l'écart, ou le diagnostic
      MEMOIRE_TROP_COURTE), le nombre de dates coupées, le nombre de ces dates signalées sur la série entière, le nombre
      de ces dates où la valeur est HORS de l'indice. Exemple : le tricheur `filtre_lendemain` rend (« le 2024-01-… :
      signalé sur la série coupée seulement », …).
      [rend: 4]
    ⑥ TRAITEMENT — ① les dates de `dates_eprouvees`, dans l'ordre croissant, TOUTES, dans l'indice ou non · ② pour
      chaque jour J, la série coupée à J : depuis l'ORIGINE sans mémoire, ses `memoire` dernières séances sinon ; noter
      si J (sa dernière séance) est signalé · ③ la série entière, EN DERNIER · ④ refuser au premier jour où les deux
      diffèrent, dans un sens ou dans l'autre ; une sortie mal formée ou une erreur du signal sur une coupe est aussi un
      refus — SAUF une erreur de l'environnement (MemoryError, OSError et ses sous-classes), RELANCÉE : ce n'est pas un
      verdict (depuis le 05-11-2026) · ④bis AVEC UNE MÉMOIRE, avant de refuser : rejouer le jour fautif depuis
      l'origine (`decision_depuis_l_origine`) ; s'il y décide comme la série entière (ou, pour une erreur, s'il n'y lève
      pas), le motif est MEMOIRE_TROP_COURTE — le signal ne lit pas l'avenir · ⑤ compter les dates hors de l'indice,
      pour information.
    ⑦ UNITÉ — Des rangs dans la série ; des dates AAAA-MM-JJ dans le motif.
    ⑧ POURQUOI — Le soir, le signal se calcule sur des cours qui s'arrêtent au jour du signal : c'est la série coupée.
      La référence est la série entière du fichier (superviseur R-759 du tour 3 pour le maître ; lot N72 pour les
      20 ans). Les deux sens : une fuite qui AJOUTE des achats (`frequent_plus_fuite_rare`) et une fuite qui en RETIRE
      (`filtre_lendemain`). Les dates hors de l'indice ne sont PAS sautées (superviseur R-759 du 05-11-2026, P4 : ce
      qu'on éprouve ne dépend pas de l'indice ; sabotage S_hors_indice, tricheur X9). L'ordre et la place de la série
      entière : voir ⑧ de l'en-tête. La coupe à la mémoire ne contient, elle non plus, aucun cours postérieur à J : un
      signal qui lit l'avenir y est vu comme depuis l'origine (voir « LA MÉMOIRE DÉCLARÉE » de l'en-tête).
    ⑨ CE QUI CLOCHE — ① Le coût est d'un calcul du signal par date coupée, sur une série de longueur J + 1 depuis
      l'origine, ou de la mémoire (`cout_des_coupes`). ② Le nombre de dates signalées est une information ; un signal qui
      n'en signale aucune n'est pas refusé pour cela (superviseur du tour 3 : un refus ferait rougir un signal honnête
      et rare). ③ Un signal qui LÈVE LUI-MÊME une OSError ou une MemoryError (une lecture de fichier ratée dans sa
      logique, par exemple) n'a pas de verdict : l'épreuve rend 2, jamais un refus. Le cas est voulu (un contrôle qui
      n'a pas pu tourner ne rend ni vert ni mordu, R-734) ; la cause se lit dans la ligne « PAS DE VERDICT ». ④ L'appel
      sur la série ENTIÈRE n'est pas dans le `try` : toute erreur y arrête le processus sans verdict, comme avant. ⑤ Le
      refus vient après TOUTES les coupes d'une valeur : un tricheur refusé coûte les coupes de sa première valeur
      fautive. ⑥ Le diagnostic ne porte que sur le PREMIER jour fautif : un signal dont la mémoire est trop courte ET qui
      lit l'avenir plus tard est dit « mémoire trop courte » — refusé quand même.
    ⑩ EFFET — Celui de la fonction de signal ; avec une mémoire et un écart, un rechargement du module.
    ⑪ TERMINAISON — Rend la main, ou relance une MemoryError ou une OSError du signal ; un appel de la fonction de
      signal peut ne pas revenir (le délai du sous-processus l'arrête).
      [sort: non]
    """
    if memoire is not None and neuf is None:
        raise ValueError("comparer : une mémoire sans `neuf`, le diagnostic ne pourrait pas recharger le signal")
    dates = dates_eprouvees(s)
    coupes = {}
    for j in dates:
        debut = 0 if memoire is None else max(0, j - memoire + 1)
        coupe = s[debut:j + 1]
        try:
            sortie = sig(coupe)
        except (MemoryError, OSError):
            # UNE ERREUR DE LA MACHINE N'EST PAS UNE CONCLUSION SUR LE SIGNAL (superviseur R-759 du 05-11-2026, après
            # le tour final, défaut 4) : relancée, elle arrête le processus en code 1 sans ligne « REFUSÉ · », donc
            # sans verdict (T3-3) ; rattrapée comme les autres, elle devenait un refus en bonne forme, et un sabotage
            # pouvait être compté « mord » sur un disque plein. Critère : la famille d'erreurs de l'environnement
            # (mémoire, système de fichiers), jamais une liste de messages.
            raise
        except Exception as e:
            if memoire is not None and decision_depuis_l_origine(neuf, s, j) is not None:
                return ("sur la série coupée au %s : %s — la coupe à la mémoire de %d séances lève %s : %s, la coupe "
                        "depuis l'origine non" % (s[j]["date"], MEMOIRE_TROP_COURTE, memoire, type(e).__name__,
                                                  str(e)[:160]), len(coupes), 0, 0)
            return ("sur la série coupée au %s : %s : %s" % (s[j]["date"], type(e).__name__, str(e)[:160]),
                    len(coupes), 0, 0)
        coupes[j] = any(x["i"] == len(coupe) - 1 for x in sortie)
    entiere = {x["i"] for x in sig(s)}
    signalees = sum(1 for j in dates if j in entiere)
    hors = sum(1 for j in dates if not dans(s[j]["date"]))
    for j in dates:
        if coupes[j] != (j in entiere):
            # LE DIAGNOSTIC (tour t6) : la date rejouée depuis l'origine, module rechargé
            if memoire is not None and decision_depuis_l_origine(neuf, s, j) == (j in entiere):
                return ("le %s : %s — la coupe à la mémoire de %d séances décide autrement que la série entière, la "
                        "coupe depuis l'origine décide comme elle : le signal ne lit pas l'avenir, sa décision lit plus "
                        "loin que sa mémoire" % (s[j]["date"], MEMOIRE_TROP_COURTE, memoire), len(dates), signalees, hors)
            return ("le %s : signalé sur la %s seulement" % (s[j]["date"], "série coupée" if coupes[j] else "série entière"),
                    len(dates), signalees, hors)
    return None, len(dates), signalees, hors
