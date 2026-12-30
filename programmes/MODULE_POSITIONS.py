# -*- coding: utf-8 -*-
# ══════════════════════════════════════════════════════════════
# MODULE POSITIONS — CAC 40 · gestion des positions simulées
# Transpose en Python la logique de la procédure de tenue des positions
# qui vivait dans un texte de consigne, remplacée par ce module le 11-08-2026.
# Le prompt devient minimal : il APPELLE ce module, il ne décrit plus.
# VERSION 1.0 — Mar 11-08-2026 23h05 (Paris).
# NOM FIXE : ce fichier ne sera jamais renommé ni horodaté, parce que d'autres
# programmes le chargent par son nom ; un nom qui change casse tous ses lecteurs
# en silence. (R-713)
# Simulations uniquement — aucun ordre réel.
#
# RÈGLES TRANSPOSÉES ICI. Elles venaient de trois endroits : une consigne en
# français appliquée à la main, la décision du 29-07-2026 sur les quatre tests de
# sortie (D-290726-01), et le module de la stratégie C5-étendu-10.
#  · Entrée à l'Open J+1 ; TP = entrée ×1,040 ; SL = entrée ×0,975 ;
#    horizon 20 séances de bourse après l'entrée.
#  · Clôture : 4 tests DANS CET ORDRE par séance (l'ouverture d'abord ;
#    ordre du 30-09-2026, R-607 ③ — avant, 2 et 3 étaient inversés) :
#      1. Open <= SL  → sortie à l'OUVERTURE, motif SL_GAP
#      2. Open >= TP  → sortie à l'OUVERTURE,  motif TP_GAP
#      3. Low  <= SL  → sortie au prix SL,     motif SL
#      4. High >= TP  → sortie au prix TP,     motif TP
#    Aucun déclenchement en 20 séances → sortie au Close, motif HORIZON.
#  · DEUX montants, toujours : le RÉEL (prix de sortie effectif) et la
#    CONVENTION du backtest (prix TP/SL théorique) — colonnes séparées.
#  · Frais : lus dans le barème daté `donnees/BAREME_FRAIS.csv` (A-550,
#    29-10-2026) — courtage Fortuneo Progress, 0,15 % de la VALEUR ÉCHANGÉE
#    (quantité × prix) à l'entrée ET à la sortie (décision de Jean-Luc du
#    11-08-2026, A-50), plus la taxe sur les transactions financières à l'achat
#    des valeurs taxées (0,3 % jusqu'au 31-03-2025, 0,4 % depuis), selon la liste
#    annuelle `donnees/VALEURS_TTF.csv`, et, jusqu'au 31-12-2007, l'impôt sur les
#    opérations de bourse, à l'achat ET à la vente, toutes valeurs (A-1645). Jamais de forfait pour un trade nouveau.
#  · Capital : 100 000 € par stratégie ; quantité fractionnaire.
# ══════════════════════════════════════════════════════════════

"""MODULE_POSITIONS.py — le moteur de calcul des positions simulées.

════════════════════════════════════════════════════════════════════════
LES ONZE ÉLÉMENTS — ce programme est une fonction comme les autres
════════════════════════════════════════════════════════════════════════
① RÔLE — **LE SEUL ENDROIT OÙ SE CALCULE CE QUE RAPPORTE UN TRADE.** Il ne
  décide rien : il applique les règles de sortie et chiffre le résultat.
  **C est l unique endroit où se calcule le coût d un ordre** (`cout_d_un_ordre`) :
  il le LIT dans le barème daté `donnees/BAREME_FRAIS.csv` et la liste des valeurs
  taxées `donnees/VALEURS_TTF.csv` ; tout autre programme l APPELLE, jamais ne
  recopie un taux (A-550).
② CONTEXTE D APPEL — Chargé par `programmes/TENIR_LES_POSITIONS.py`, qui lui
  demande deux choses : les frais d un ordre, et le verdict d une séance ; par le
  juge des stratégies (`jouer_une_entree`), qui lui demande la vente (`vendre`,
  depuis le 07-11-2026, lot ①a de J1) et les frais ; et, pour les frais, par le module de
  jugement (point mort), la mesure de la performance, le juge à huit critères et
  le module C5-ETENDU-10 (recalcul du radar).
  **Lancé seul, il ne fait que son calibrage.**
③ ENTRÉE — Aucune ligne de commande, sauf pour le calibrage. **Ce sont ses
  fonctions qui reçoivent : des prix, des séances, une valeur, des dates, et le
  nom d un barème quand on rejoue un montant ancien.**
④ CONDITIONS D ENTRÉE — Pour chiffrer des frais : `donnees/BAREME_FRAIS.csv` et
  `donnees/VALEURS_TTF.csv` existent et suivent leur contrat
  (`programmes/CONTRATS_DES_FICHIERS.py`), et `programmes/JUGE_DES_STRATEGIES.py`
  est à côté (sa clé des valeurs). Les fonctions de sortie (`tester_seance`,
  `seuils_de_vente`, `prix_de_convention`, `vendre`) ne lisent rien ; `vendre` importe
  `programmes/COMMUN.py` (la valeur « aucune durée »).
⑤ SORTIE — **Lancé seul : un code de sortie, 0 si le calibrage passe.**
  Utilisé comme module : ce que rendent ses fonctions publiques (quatorze, listées au ⑥).
⑥ TRAITEMENT — Il expose cinq constantes (`CAPITAL`, `TP_PCT`, `SL_PCT`, `HORIZON`,
  `BAREME_PAR_DEFAUT`) et quatorze fonctions publiques
  (`cout_d_un_ordre`, `valeur_taxee`, `frais_ordre`, `frais_aller_retour`, `pnl_net`,
  `seuils_de_vente`, `tester_seance`, `prix_de_convention`, `vendre`, et, depuis le 27-11-2026 (lot L2, A-950),
  `calendrier_des_seances` et `seance_d_echeance`, le calendrier et l'échéance en séances de R-112, et
  `calendrier_couvre_la_serie`, le refus d'un calendrier qui ne couvre pas la série, lot L2-FIX ; `dividendes_de_la_position`,
  omise de cette liste jusqu'au 21-12-2026 ; et, depuis le 21-12-2026 (A-1609), `frais_au_plus_d_un_ordre`, le majorant
  des frais d'un ordre qui borne une perte totale) ; `parametres_entree` et `sortie_position`
  sont retirées le 11-11-2026 (plan V7, bloc 4, accord de Jean-Luc du 08-11-2026 à 17h06, n°351 ; récupérables dans
  l'historique git). **Rien ne s exécute au chargement**, sinon la
  définition des constantes ; le barème est lu au premier calcul de frais.
⑦ UNITÉ — **`CAPITAL` en euros · `TP_PCT`, `SL_PCT` et les taux du barème en
  FRACTIONS, jamais en pourcents — 0,0015 vaut 0,15 %** · `HORIZON` en SÉANCES
  DU CALENDRIER DE LA BOURSE (R-112), jamais en jours calendaires ni en lignes de cours · les prix en euros · les dates en
  texte AAAA-MM-JJ.
⑧ POURQUOI — **Un seul endroit pour le coût d un ordre, et un barème DATÉ**,
  parce qu un chiffre recopié diverge et qu un taux unique ne dit pas la taxe, qui
  dépend de la valeur et de l année (ÉTUDE 18). **Et DEUX montants pour chaque trade** : le RÉEL, au prix de
  sortie effectif, et la CONVENTION, au prix théorique — **c est ce qui permet
  de comparer une opération vécue à un backtest sans confondre les deux.**
⑨ CE QUI CLOCHE — **Trois silences, aucun corrigé** — le ⑨ se consigne et ne se corrige pas (R-752) :
  · **`TP_PCT` et `SL_PCT` sont écrits ici en dur**, alors que les seuils
    viennent du registre `donnees/cac40_strategies.csv` par stratégie. **Deux
    sources pour la même grandeur** — `parametres_entree`, qui les employait, est
    retirée le 11-11-2026 : plus aucune fonction de ce fichier ne les lit, elles
    restent pour les programmes qui pourraient les lire (aucun au 11-11-2026, grep) ;
  · **`HORIZON = 20` est écrit ici ET passé par l appelant.** Le même chiffre
    vit à deux endroits ;
  · **aucun trade n a encore été clos sous le barème réel** : la taxe n est
    calibrée que sur des calculs à la main (400,00 € par achat taxé de 100 000 €),
    pas sur un montant vécu.
⑩ EFFET — **Il n écrit aucun fichier, ne sort pas sur le réseau, ne modifie
  rien.** Il LIT le barème et la liste des valeurs taxées au premier calcul de
  frais, et les garde en mémoire ; il CHARGE alors aussi
  `programmes/CONTRATS_DES_FICHIERS.py` (les colonnes attendues) et
  `programmes/JUGE_DES_STRATEGIES.py` (sa clé des valeurs).
⑪ TERMINAISON — **Chargé comme module : rien ne s exécute.** Lancé seul : il
  termine le programme, code 0 si le calibrage passe, 1 sinon.

⑫ DÉFINITIONS —
  le circuit du soir : la suite de programmes lancés chaque soir à 20 h par GitHub
    Actions — collecte, versement, signaux, positions, mesure, surveillance.
  la convention : le prix de sortie théorique, celui de l'objectif ou du stop, par opposition au prix réellement observé. C'est ce qui permet de comparer une opération vécue à un test sur le passé
  le calibrage : le contrôle qui rejoue une stratégie déjà mesurée et exige de retrouver son résultat connu avant que le juge des stratégies ne juge quoi que ce soit.
  un trade : une opération simulée, de l'achat à la revente
  une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
  une séance : une journée de bourse pour une valeur, avec son ouverture, son plus haut, son plus bas, sa clôture et son volume.
"""

CAPITAL = 100_000.0
TP_PCT  = 0.040
SL_PCT  = 0.025
HORIZON = 20          # séances de bourse après l'entrée

# LES FRAIS NE SONT PLUS UN TAUX ÉCRIT ICI (A-550, 29-10-2026). Ils se lisent dans
# un barème daté, `donnees/BAREME_FRAIS.csv` (courtage, taxe sur les transactions
# financières, régimes historiques nommés), et dans la liste annuelle des valeurs
# taxées, `donnees/VALEURS_TTF.csv`. Jusqu'au 29-10-2026, `FRAIS_TAUX = 0.0015` vivait
# ici : un taux unique, sans la taxe de 0,4 % à l'achat des valeurs françaises de plus
# d'un milliard d'euros (ÉTUDE 18, S1). Il a disparu : un taux recopié diverge (R-708).
# Le nom du barème appliqué quand l'appelant n'en donne aucun : celui des trades
# vécus aujourd'hui. Ce n'est pas un tarif, c'est un nom de ligne du fichier.
BAREME_PAR_DEFAUT = "REEL"
# LE BARÈME DES VERDICTS (superviseur R-759, tour 2, D2, 29-10-2026) : celui sous lequel se chiffrent les chiffres qui
# JUGENT une stratégie — le juge des stratégies (`jouer`, `jouer_une_entree`, `juger` : point mort et étalon de hasard),
# donc le juge à huit critères et la moulinette, et le point mort publié chaque soir par la mesure de la performance.
# DÉCISION DE JEAN-LUC DU 29-10-2026 À 19H16, recueillie par Cowork (`echanges/RELU.md`, commit ace1421) : à la
# question « Faire corriger l'étiquette, puis passer aux vrais frais ? », réponse « 1 ». L'étiquette d'abord (le verdict
# publié nomme le barème de son point mort, épreuve E17), PUIS les verdicts aux vrais frais : « REEL ». Raison donnée :
# les trades vécus paient déjà la taxe ; juger sans elle place la barre à 43,1 % au lieu de 49,2 % (objectif +4 %,
# perte acceptée −2,5 %, valeur taxée : 3 196,25 / (3 294 + 3 196,25)). Jusque-là, c'était « HIST_COURTAGE_SANS_TTF »,
# le régime d'avant la taxe. Le chiffre de la question, 49,2 %, était le « pire cas » de l'univers
# (`MODULE_JUGEMENT.point_mort_pire_cas` : la valeur la plus chère). DEPUIS LA DÉCISION DE JEAN-LUC DU 29-10-2026 (message
# reçu à 21h28, « A ») le point mort est la moyenne des opérations jouées, chacune à sa valeur et à sa date d'achat
# (`MODULE_JUGEMENT.point_mort_des_operations` : 48,70 % pour C5E10-QA-V1 rejouée). Revenir au courtage seul pour
# les verdicts : CETTE SEULE VALEUR ci-dessous.
# Les trades vécus se chiffrent toujours au barème réel (`BAREME_PAR_DEFAUT`) : ce sont de vrais frais, pas un jugement.
BAREME_DES_VERDICTS = "REEL"

_CACHE = {}

# LES DATES DÉJÀ VÉRIFIÉES par `_date_du_calendrier` : seules y entrent des dates acceptées. Une date reste au calendrier ;
# la retenir évite de la relire vingt fois par ordre (mesuré le 30-12-2026 : 20,5 millions de lectures pour C-107).
_DATES_VERIFIEES = set()


def _memoire_liee(nom, source):
    """Rend la mémoire `nom`, vidée dès que la table dont elle vient n'est plus la même.

    ① RÔLE — Retenir une réponse déjà calculée sans jamais la servir pour une autre table.
    ② CONTEXTE D'APPEL — `_lignes_du_jour`, `valeur_taxee`, `dividendes_de_la_position`.
    ③ ENTRÉE — `nom` : le nom de la mémoire dans `_CACHE` · `source` : l'objet rendu par la lecture de la table.
    ④ CONDITIONS D'ENTRÉE — `nom` n'est pas déjà une autre clé de `_CACHE`.
    ⑤ SORTIE — UNE valeur : le dictionnaire à lire et à remplir.
      [rend: 1]
    ⑥ TRAITEMENT — Garder ensemble la table et sa mémoire ; si l'objet reçu n'est pas l'objet gardé, repartir de zéro.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Trois épreuves remplacent la liste de la taxe dans `_CACHE` en cours de route (par exemple
      tests/EPREUVES_DE_LA_MARGE_DES_TIRAGES_Jeu_17-12-2026.py). Une mémoire à part, comme dans l'essai du 30-12-2026,
      aurait gardé les réponses de l'ancienne liste sans rien dire. L'objet gardé ici ne peut pas être libéré : son
      identité ne peut donc pas être reprise par un autre.
    ⑨ CE QUI CLOCHE — Une table modifiée SUR PLACE (même objet) n'est pas vue : l'ancienne réponse sort. Aucun programme connu
      ne le fait ; une épreuve qui veut changer une table la REMPLACE.
    ⑩ EFFET — Écrit dans `_CACHE`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    garde = _CACHE.get(nom)
    if garde is None or garde[0] is not source:
        garde = _CACHE[nom] = (source, {})
    return garde[1]
# LE DOSSIER DES DONNÉES DU CALIBRAGE (décision de Jean-Luc du 13-12-2026 à 13h22, BACKLOG A-1472). None : ce module lit
# ses tableaux (barème des frais, valeurs taxées, dividendes) là où il les a toujours lus (`_chemin_des_donnees`), À
# L'OCTET. Un chemin : il les lit D'ABORD dans ce dossier, quand il y sont. SEUL le juge des stratégies le pose, et
# seulement sur une INSTANCE À PART de ce module, chargée pour son calibrage quand un dossier d'étalonnage est désigné
# (VARIABLE_D_ETALONNAGE, A-952) : l'instance qui juge les fiches ne le porte jamais. Mesuré le 13-12-2026 : sans lui,
# le calibrage lisait ces tableaux dans le monde arrêté de la répétition à blanc et échouait (FraisNonChiffrables 2024).
DOSSIER_DES_DONNEES_DU_CALIBRAGE = None


class FraisNonChiffrables(LookupError):
    """Les frais d'un ordre ne peuvent pas être chiffrés : la liste des valeurs taxées manque pour cette année ou cette valeur.

    ① RÔLE — Nommer UN cas, et un seul : la donnée de référence de la taxe manque
      (`donnees/VALEURS_TTF.csv` sans liste pour l'année, ou sans la valeur). C'est le
      seul cas qu'un appelant a le droit d'attraper pour continuer (une position laissée
      ouverte et dite, une stratégie non mesurée et dite) ; tout le reste continue de lever.
    ② CONTEXTE D'APPEL — Levée par `valeur_taxee` seulement. Attrapée par
      `programmes/TENIR_LES_POSITIONS.py` (`tenir`) et par
      `programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py`.
    ③ ENTRÉE — Le message, qui nomme l'année et la valeur.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le superviseur R-759 du 29-10-2026 (C3, C7) : attraper `LookupError`
      avalerait aussi `KeyError` et `IndexError`, qui en sont des cas particuliers en
      Python, et une vraie faute de programmation passerait pour un « incident ». Le cas
      prévisible est chaque mois de janvier : la liste de l'année paraît au BOFiP dans la
      seconde moitié de décembre (20-12-2023 pour 2024, 23-12-2024 pour 2025, 16-12-2026
      pour 2027).
    ⑨ CE QUI CLOCHE — Hérite de `LookupError`, pour que les appelants qui attrapaient
      déjà `LookupError` restent justes ; un appelant qui attrape `LookupError` continue
      donc d'avaler les autres cas — à ne plus écrire.
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
      [sort: non]
    """


def _date_du_calendrier(date, quoi="date"):
    """Lit une date « AAAA-MM-JJ » et vérifie qu'elle existe au calendrier.

    ① RÔLE — Refuser une date mal écrite AVANT qu'elle ne soit comparée comme du texte.
    ② CONTEXTE D'APPEL — `cout_d_un_ordre` (la date de l'ordre, et les bornes `debut`
      et `fin` de chaque ligne du barème) ; `valeur_taxee`.
    ③ ENTRÉE — `date` : le texte · `quoi` : ce que c'est, pour le message.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la même date, en texte, inchangée.
      [rend: 1]
    ⑥ TRAITEMENT — ⓪ une date déjà acceptée est rendue tout de suite · ① forme exacte à dix caractères · ② lecture par le
      calendrier. Une date refusée n'est jamais retenue.
    ⑦ UNITÉ — Une date au format AAAA-MM-JJ.
    ⑧ POURQUOI — Le superviseur R-759 du 29-10-2026 (C11) : la forme seule acceptait
      « 2025-13-45 », qui, comparée comme du texte, tombe après « 2025-04-01 » et prend la
      taxe à 0,4 % sans rien dire ; une série datée « D030 » tombait hors de toutes les
      périodes et levait « aucune ligne de courtage », sans dire que la date était en cause.
    ⑨ CE QUI CLOCHE — Rien vu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève `ValueError` en nommant la date et ce qu'elle est.
      [sort: non]
    """
    if type(date) is str and date in _DATES_VERIFIEES:
        return date
    import datetime, re
    if not isinstance(date, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise ValueError(f"{quoi} illisible : {date!r} (attendu AAAA-MM-JJ)")
    try:
        datetime.date.fromisoformat(date)
    except ValueError:
        raise ValueError(f"{quoi} absente du calendrier : {date!r}") from None
    if type(date) is str:
        _DATES_VERIFIEES.add(date)
    return date


def _chemin_des_donnees(nom_du_fichier):
    """Rend le chemin d'un fichier du barème, dans le dépôt ou dans une copie à plat.

    ① RÔLE — Dire où lire le barème et la liste des valeurs taxées, sans que l'appelant
      ait à le savoir.
    ② CONTEXTE D'APPEL — `_lire_un_tableau`, à la première lecture de chaque fichier.
    ③ ENTRÉE — `nom_du_fichier` : son nom seul (« BAREME_FRAIS.csv ») ; la variable du module
      `DOSSIER_DES_DONNEES_DU_CALIBRAGE` (None, sauf dans l'instance du calibrage du juge, A-1472).
    ④ CONDITIONS D'ENTRÉE — Le fichier est dans `DOSSIER_DES_DONNEES_DU_CALIBRAGE` quand elle est posée et
      qu'il y est, sinon dans `donnees/` à côté du dossier de ce
      programme (le dépôt, ses copies), ou dans le même dossier que ce programme (la
      copie à plat de `programmes/COPIER_POUR_LES_BOUCLES.py`, où chaque fichier de la
      liste qu'il dérive des racines RACINES_DE_LA_COPIE_DES_BOUCLES est posé sous son seul
      nom).
    ⑤ SORTIE — UNE valeur : le chemin absolu trouvé.
      [rend: 1]
    ⑥ TRAITEMENT — ⓪ si `DOSSIER_DES_DONNEES_DU_CALIBRAGE` est posée, essayer d'abord
      `<ce dossier>/<nom>` · ① essayer `../donnees/<nom>` depuis le dossier de ce fichier, puis
      `<nom>` dans ce dossier ; rendre le premier qui existe.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les copies du dépôt (épreuves, certification, dépôt public) gardent
      l'arborescence ; la copie à plat des boucles Cowork ne la garde pas. Le ⓪ : décision de
      Jean-Luc du 13-12-2026 à 13h22 (« 1 » après « Que ferait un expert ? », A-1472) — un
      DOSSIER D'ÉTALONNAGE non tronqué, réservé au seul calibrage du juge. Cas mesuré le
      13-12-2026 : dans la répétition à blanc (monde arrêté au 2018-05-14), le calibrage lisait
      ici VALEURS_TTF.csv et TABLE_DES_DIVIDENDES.csv tronqués : « FraisNonChiffrables … aucune
      liste pour 2024 », puis 97/100 sorties ; avec ces deux fichiers d'origine : calibré.
    ⑨ CE QUI CLOCHE — Deux emplacements possibles : si les deux existent avec des
      contenus différents, le premier gagne sans rien dire. Le ⓪ retombe sur la racine
      quand le dossier désigné n'a pas le fichier (un étalon A-952 qui ne porte que le
      golden reste valable) : le juge, qui pose la variable, annonce lesquels y sont.
    ⑩ EFFET — Regarde le disque ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève `FileNotFoundError` en nommant les deux
      chemins essayés.
      [sort: non]
    """
    import os
    ici = os.path.dirname(os.path.abspath(__file__))
    essais = [os.path.join(os.path.dirname(ici), "donnees", nom_du_fichier), os.path.join(ici, nom_du_fichier)]
    if DOSSIER_DES_DONNEES_DU_CALIBRAGE is not None:   # A-1472 : l'instance du calibrage du juge seulement
        essais.insert(0, os.path.join(DOSSIER_DES_DONNEES_DU_CALIBRAGE, nom_du_fichier))
    for c in essais:
        if os.path.isfile(c):
            return c
    raise FileNotFoundError(f"{nom_du_fichier} introuvable : essayé " + " puis ".join(essais))


def _lire_un_tableau(nom_du_fichier, nom_du_contrat, commentaire=True):
    """Lit un fichier de `donnees/` dont la première ligne est un commentaire, et le confronte à son contrat.

    ① RÔLE — Lire le barème des frais ou la liste des valeurs taxées, une fois, et
      refuser un fichier dont les colonnes ne sont pas celles que le contrat déclare.
    ② CONTEXTE D'APPEL — `_bareme` et `_valeurs_ttf`, à leur premier appel ; le
      résultat est gardé en mémoire (`_CACHE`) pour la durée du programme.
    ③ ENTRÉE — `nom_du_fichier` : le nom dans `donnees/` · `nom_du_contrat` : le nom
      de la liste de champs dans `programmes/CONTRATS_DES_FICHIERS.py` · `commentaire` (lot D, 03-12-2026) : vrai
      (défaut) si la première ligne est le commentaire « # … » ; faux pour `donnees/TABLE_DES_DIVIDENDES.csv`, que
      son écrivain (FABRIQUER_LA_TABLE_DES_DIVIDENDES) produit sans commentaire.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe, en UTF-8 ; avec `commentaire`, sa première ligne commence
      par « # » (le rôle du fichier) et la deuxième est l'en-tête ; sans, la première est l'en-tête.
    ⑤ SORTIE — UNE valeur : la liste des lignes, chacune un dictionnaire.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire le fichier · ② sauter la ligne de commentaire · ③ confronter
      l'en-tête au contrat, dans les deux sens (une colonne en trop ou en moins lève) ·
      ④ rendre les lignes.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Ce qui se partage se déclare : le barème est écrit à la main et lu
      par ce module ; une colonne renommée ferait lire un taux vide comme un zéro.
    ⑨ CE QUI CLOCHE — Le contenu n'est pas contrôlé ici, seulement les colonnes : un
      taux faux mais lisible passe. Le calibrage (`_calibrage`) est ce qui le verrait.
    ⑩ EFFET — Lit un fichier ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève `FileNotFoundError` si le fichier manque,
      `ValueError` si ses colonnes ne sont pas celles du contrat.
      [sort: non]
    """
    import csv, importlib.util, io, os
    cle = ("tableau", nom_du_fichier)
    if cle in _CACHE:
        return _CACHE[cle]
    chemin = _chemin_des_donnees(nom_du_fichier)
    with open(chemin, encoding="utf-8-sig") as f:
        texte = f.read()
    lignes_texte = texte.splitlines()
    if commentaire and (not lignes_texte or not lignes_texte[0].startswith("#")):
        raise ValueError(f"{chemin} : la première ligne doit être le commentaire « # … » qui dit le rôle du fichier")
    lecteur = csv.DictReader(io.StringIO("\n".join(lignes_texte[1:] if commentaire else lignes_texte)))
    champs = list(lecteur.fieldnames or [])
    sp = importlib.util.spec_from_file_location(
        "_contrats_frais", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CONTRATS_DES_FICHIERS.py"))
    contrats = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(contrats)
    ecarts = contrats.verifier(nom_du_contrat, champs, "ECRIT")
    if ecarts:
        raise ValueError(f"{chemin} ne suit pas son contrat : " + " · ".join(ecarts))
    lignes = list(lecteur)
    _CACHE[cle] = lignes
    return lignes


def _cle_des_valeurs():
    """Rend la fonction `cle_valeur` DU JUGE DES STRATÉGIES, jamais une copie.

    ① RÔLE — Rapprocher les graphies d'une valeur (« UNIBAIL-RODAMCO-WESTFIELD »,
      « UNIBAIL_RODAMCO ») pour la retrouver dans la liste des valeurs taxées.
    ② CONTEXTE D'APPEL — `valeur_taxee`, au premier besoin ; gardée en mémoire.
    ③ ENTRÉE — Aucune.
    ④ CONDITIONS D'ENTRÉE — `programmes/JUGE_DES_STRATEGIES.py` est à côté de ce fichier.
    ⑤ SORTIE — UNE valeur : la fonction `cle_valeur` du juge.
      [rend: 1]
    ⑥ TRAITEMENT — charger le juge depuis le dossier de ce fichier et y prendre la fonction.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Deux implémentations d'une même chose divergent toujours (R-708) : le
      teneur de positions importe déjà cette fonction de la même façon
      (`cle_valeur_du_banc`) ; une copie ici serait une troisième graphie possible.
    ⑨ CE QUI CLOCHE — D'autres programmes portent encore leur propre `cle_valeur`
      (`programmes/TENIR_L_HISTORIQUE.py`), relevé le 29-10-2026 : défaut ancien, hors
      de ce travail.
    ⑩ EFFET — Charge un programme ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève `FileNotFoundError` si le juge est absent.
      [sort: non]
    """
    import importlib.util, os
    if "cle" in _CACHE:
        return _CACHE["cle"]
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "JUGE_DES_STRATEGIES.py")
    if not os.path.isfile(chemin):
        raise FileNotFoundError(f"{chemin} introuvable : la clé des valeurs ne se recopie pas (R-708)")
    sp = importlib.util.spec_from_file_location("_juge_pour_les_frais", chemin)
    juge = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(juge)
    _CACHE["cle"] = juge.cle_valeur
    return juge.cle_valeur


def valeur_taxee(valeur, date):
    """Dit si l'achat d'une valeur, à une date, paie la taxe sur les transactions financières.

    ① RÔLE — Lire la liste annuelle des valeurs taxées (`donnees/VALEURS_TTF.csv`) pour
      une valeur et l'année d'une date.
    ② CONTEXTE D'APPEL — `cout_d_un_ordre`, à chaque achat d'action quand le barème
      porte une ligne de taxe applicable à la date.
    ③ ENTRÉE — `valeur` : son mnémonique (« URW ») ou son nom, sous n'importe quelle
      graphie que la clé du juge rapproche (« UNIBAIL-RODAMCO-WESTFIELD »,
      « UNIBAIL_RODAMCO ») · `date` : « AAAA-MM-JJ ».
    ④ CONDITIONS D'ENTRÉE — L'année de la date a sa liste dans le fichier (2024, 2025 et
      2026 au 29-10-2026), et la valeur y figure. La date existe au calendrier.
    ⑤ SORTIE — UNE valeur : vrai si la valeur est taxée cette année-là, faux sinon.
      [rend: 1]
    ⑥ TRAITEMENT — ① prendre l'année de la date · ② chercher la valeur dans les lignes
      de cette année, par mnémonique puis par nom rapproché · ③ lire la colonne
      `assujettie` (OUI ou NON) · ④ une ligne OUI dont `taxee_jusqu_au` est remplie n'est
      taxée que jusqu'à ce jour inclus (depuis le 27-11-2026, lot L2, n°92) · ⑤ la LIGNE trouvée pour cette valeur et cette
      année est retenue tant que la table est la même (`_memoire_liee`) ; une valeur introuvable ne l'est jamais.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La liste change chaque année (publiée au BOFiP en décembre pour l'année
      suivante) : un drapeau écrit une fois pour toutes serait faux un an plus tard.
      Exemple : Bureau Veritas (BVI) est taxée en 2026, Airbus (AIR) ne l'est pas.
      LA FIN EN COURS D'ANNÉE : décision de Jean-Luc n°92 du 01-11-2026 à 12h44 — Peugeot (UG)
      taxée du 04-01 au 15-01-2021 seulement, Stellantis (STLAP) non taxée en 2021 ; la ligne
      « 2021,UG » porte `taxee_jusqu_au` = 2021-01-15 (rapporté par A-1100 et R-505 v2, étape 3).
    ⑨ CE QUI CLOCHE — Une année sans liste lève au lieu de supposer : un juge qui
      rejoue 2000-2023 avec le barème réel s'arrête donc (la taxe existe depuis 2012, et
      les listes d'avant 2024 ne sont pas relevées). C'est voulu : supposer zéro ferait
      un chiffre faux et plausible.
      04-11-2026 : la liste 2012-2023 est versée (décisions de Jean-Luc n°92 et n°93 du
      01-11-2026) et le barème date la taxe (0,2 % dès le 01-08-2012, 0,3 % dès le
      01-01-2017) : avant le 01-08-2012, aucune ligne de taxe ne s'applique, la liste
      n'est pas lue ; la première année taxée sans liste est celle qui suit la dernière
      année du fichier (la liste 2027 est versée depuis le 24-12-2026).
    ⑩ EFFET — Lit un fichier au premier appel ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève `ValueError` sur une date illisible ou absente
      du calendrier, `FraisNonChiffrables` (un cas de `LookupError`) si l'année n'a pas de
      liste ou si la valeur n'y est pas, `ValueError` si la colonne `assujettie` ne vaut
      ni OUI ni NON, ou si `taxee_jusqu_au` est remplie sur une ligne NON, illisible, ou
      hors de l'année de la ligne.
      [sort: non]
    """
    _date_du_calendrier(date, "date de l'ordre, pour la taxe")
    annee = date[:4]
    table = _lire_un_tableau("VALEURS_TTF.csv", "VALEURS_TTF")
    memoire, question = _memoire_liee("lignes de la taxe", table), (type(valeur), valeur, annee)
    lignes = memoire.get(question) or [l for l in table if l["annee"] == annee]
    if not lignes:
        raise FraisNonChiffrables(f"donnees/VALEURS_TTF.csv ne porte aucune liste pour {annee} : "
                          f"on ne sait pas quelles valeurs sont taxées cette année-là")
    cle = _cle_des_valeurs()
    v = str(valeur).strip()
    trouvees = memoire.get(question) or [l for l in lignes if l["mnemonique"].strip().upper() == v.upper()]
    if not trouvees:
        trouvees = [l for l in lignes if cle(l["nom_usuel"]) == cle(v)]
    if len(trouvees) != 1:
        raise FraisNonChiffrables(f"donnees/VALEURS_TTF.csv : {len(trouvees)} ligne(s) pour {valeur!r} en {annee} "
                          f"(une exactement est attendue)")
    memoire[question] = trouvees
    drapeau = trouvees[0]["assujettie"].strip().upper()
    if drapeau not in ("OUI", "NON"):
        raise ValueError(f"donnees/VALEURS_TTF.csv : assujettie = {drapeau!r} pour {valeur!r} en {annee}")
    # LA FIN PROPRE À UNE VALEUR (n°92, 01-11-2026 : Peugeot taxée du 04-01 au 15-01-2021 seulement) : le dernier jour
    # d'achat taxé de l'année ; vide, toute l'année.
    jusqu_au = (trouvees[0].get("taxee_jusqu_au") or "").strip()
    if jusqu_au:
        _date_du_calendrier(jusqu_au, f"taxee_jusqu_au de {valeur!r} en {annee}")
        if drapeau != "OUI" or jusqu_au[:4] != annee:
            raise ValueError(f"donnees/VALEURS_TTF.csv : taxee_jusqu_au = {jusqu_au!r} pour {valeur!r} en {annee} "
                             f"(admis seulement sur une ligne OUI, dans l'année de la ligne)")
        return date <= jusqu_au
    return drapeau == "OUI"


# LE DIVIDENDE PENDANT UNE POSITION (R-113, décision de Jean-Luc du 10-10-2026, « 1 » puis « Oui, brut (Recommandé) ») :
# « le jour du détachement, le stop et l'objectif baissent du montant du dividende, et le dividende s'ajoute, brut, au
# gain du trade ». Appliqué au juge par le lot D du plan des 57 critères (03-12-2026), sur la décision A-656 (Jean-Luc,
# 31-10-2026 à 18h49, « 1 ») : « les 100 trades de référence (golden du 01-08) sont recalculés une seule fois, avec
# toutes les nouvelles règles de vente ET les dividendes (R-113 : stop et objectif baissés du montant le jour du
# détachement, dividende ajouté brut au gain) ». Un montant est connu quand la case `rendement` est remplie : c'est le
# contrat de la table (CONTRATS_DES_FICHIERS, au-dessus de TABLE_DES_DIVIDENDES : « une valeur inconnue est une case
# VIDE, jamais 0 »), pas le mot du statut, qui vit dans FABRIQUER_LA_TABLE_DES_DIVIDENDES.STATUTS (R-708 : il n'est pas
# recopié ici ; le charger ferait dépendre le circuit du soir des lecteurs de Yahoo).


def dividendes_de_la_position(valeur, date_d_achat):
    """Rend les dividendes qu'une position achetée à une date peut traverser, lus dans la table des dividendes.

    ① RÔLE — Dire, pour une valeur achetée à l'ouverture d'une séance, quels détachements tombent APRÈS cette séance :
      ceux dont le montant se calcule (date et rendement), ceux dont le montant est inconnu, et jusqu'à quel jour la table
      couvre cette valeur. C'est la seule lecture de `donnees/TABLE_DES_DIVIDENDES.csv` par le calcul d'une opération.
    ② CONTEXTE D'APPEL — `programmes/JUGE_DES_STRATEGIES.py`, `jouer_une_entree`, à chaque entrée (donc `jouer`, l'étalon
      de hasard, la moulinette et le calibrage). Le circuit du soir (`TENIR_LES_POSITIONS`) ne l'appelle PAS : il n'a pas
      les dividendes À VENIR (A-555) — voir ⑨.
    ③ ENTRÉE — `valeur` : le mnémonique (« BVI ») ou le nom, sous toute graphie que la clé du juge rapproche
      (« BUREAU_VERITAS ») · `date_d_achat` : AAAA-MM-JJ, la séance d'achat (R-601 : à l'ouverture).
    ④ CONDITIONS D'ENTRÉE — `donnees/TABLE_DES_DIVIDENDES.csv` existe et suit son contrat (TABLE_DES_DIVIDENDES de
      `programmes/CONTRATS_DES_FICHIERS.py`) ; chaque `date_detachement` existe au calendrier.
    ⑤ SORTIE — UNE valeur : un dictionnaire de trois clés — `detachements` (liste triée de dictionnaires {« date » :
      AAAA-MM-JJ, « rendement » : fraction}, les détachements STRICTEMENT après `date_d_achat` dont le montant est connu),
      `inconnus` (liste triée des dates de détachement après `date_d_achat` au montant inconnu), `couverte_jusqu_au`
      (AAAA-MM-JJ, le plus tard des `couverte_jusqu_au` des lignes de la valeur ; « » si la table n'a aucune ligne pour
      elle).
    [rend: 1]
    ⑥ TRAITEMENT — ① lire la table une fois (gardée en mémoire), la ranger par valeur (mnémonique, puis nom rapproché)
      · ② garder les détachements après `date_d_achat` : acheter à l'ouverture du jour du détachement, c'est acheter
      sans le dividende · ③ un rendement vide va dans `inconnus` (propriété du contrat, pas le mot du statut).
    ⑦ UNITÉ — `rendement` : une FRACTION de la clôture de la veille du détachement (0.031 = 3,1 %) ; le montant en euros
      par titre se calcule dans `vendre`, sur la courbe qu'elle parcourt (règle du fragment DIV, rapportée dans
      `programmes/CONTRATS_DES_FICHIERS.py` au-dessus du contrat TABLE_DES_DIVIDENDES : « montant = `rendement` × clôture
      de la veille de `date_detachement` dans cette courbe ; une ligne « MONTANT INCONNU » ne se crédite pas, et cela se
      dit »).
    ⑧ POURQUOI — R-113 n'était appliquée par aucune ligne de code (annexe du 31-10-2026, n°16 ; R-505 v2, étape 3 :
      « les dividendes ne sont pas encore dans le gain de chaque opération, R-113 ») ; la loi exige le juge fiable,
      « chiffres de référence refaits avec les dividendes », avant tout jugement sur les 20 ans (n°46). Le rendement, et
      non le montant de Yahoo, parce que Yahoo donne un montant ajusté des divisions : le rendement rapporté à la courbe
      que le juge lit reste juste quelle que soit l'échelle de cette courbe (décision de Jean-Luc du 05-11-2026 à 14h22,
      Q-DIV5 : « date et montant de Yahoo tels quels », écarts signalés, jamais corrigés).
    ⑨ CE QUI CLOCHE — Consigné, non corrigé (R-752) : ① au-delà de `couverte_jusqu_au`, l'absence de ligne veut dire
      « on ne sait pas », jamais « aucun dividende » ; cette fonction ne refuse rien, `jouer_une_entree` le DIT sur
      l'opération (`dividendes_couverts`), sans refuser — refuser ou signaler n'est pas tranché (question du lot D) ;
      ② la date de Yahoo est prise telle quelle (Q-DIV5) : quand Yahoo donne la veille (378 fois sur 1 237, mesure du
      28-10-2026, A-630), le stop baisse un jour trop tôt ; ③ le soir ne l'applique pas (A-555, dividendes à venir) : une
      position vécue et la même jouée par le juge peuvent diverger le jour d'un détachement (A-644) ; ④ une valeur sans
      aucune ligne (« » de couverture) est rendue sans détachement : `jouer_une_entree` la dit non couverte ; ⑤ un
      statut « MONTANT INCONNU » porté par une ligne au rendement rempli serait crédité : la contradiction n'est pas
      contrôlée ici (le contrat de l'écrivain l'exclut ; épreuve de la table, tests/EPREUVES_DE_LA_TABLE_DES_DIVIDENDES_Jeu_05-11-2026.py).
    ⑩ EFFET — Lit un fichier au premier appel ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève `FileNotFoundError` si la table manque, `ValueError` si ses colonnes ne sont pas
      celles du contrat ou si une date est illisible. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    import bisect
    if "dividendes" not in _CACHE:
        par_mnemo, par_nom = {}, {}
        cle = _cle_des_valeurs()
        for l in _lire_un_tableau("TABLE_DES_DIVIDENDES.csv", "TABLE_DES_DIVIDENDES", commentaire=False):
            _date_du_calendrier(l["date_detachement"], "date de détachement de %s" % l["mnemonique"])
            par_mnemo.setdefault(l["mnemonique"].strip().upper(), []).append(l)
            par_nom.setdefault(cle(l["valeur"]), []).append(l)
        for d in (par_mnemo, par_nom):
            for k in d:
                d[k].sort(key=lambda l: l["date_detachement"])
        _CACHE["dividendes"] = (par_mnemo, par_nom)
    par_mnemo, par_nom = _CACHE["dividendes"]
    v = str(valeur).strip()
    memoire = _memoire_liee("dividendes par valeur", _CACHE["dividendes"])
    if v not in memoire:
        lignes = par_mnemo.get(v.upper()) or par_nom.get(_cle_des_valeurs()(v)) or []
        memoire[v] = (lignes, [l["date_detachement"] for l in lignes],
                      max((l["couverte_jusqu_au"].strip() for l in lignes), default=""))
    lignes, dates, couverte = memoire[v]
    k = bisect.bisect_right(dates, date_d_achat)
    connus, inconnus = [], []
    for l in lignes[k:]:
        if l["rendement"].strip():
            connus.append({"date": l["date_detachement"], "rendement": float(l["rendement"])})
        else:
            inconnus.append(l["date_detachement"])
    return {"detachements": connus, "inconnus": inconnus, "couverte_jusqu_au": couverte}


def _nombre(texte):
    """Lit un nombre du barème ; une case vide rend `None`.

    ① RÔLE — Convertir une case du barème en nombre, sans confondre « vide » et « zéro ».
    ② CONTEXTE D'APPEL — `cout_d_un_ordre`, pour les taux, montants et seuils.
    ③ ENTRÉE — `texte` : le contenu de la case.
    ④ CONDITIONS D'ENTRÉE — Un nombre écrit avec un point décimal, ou rien.
    ⑤ SORTIE — UNE valeur : le nombre, ou `None` si la case est vide.
      [rend: 1]
    ⑥ TRAITEMENT — enlever les espaces ; vide → `None` ; sinon convertir.
    ⑦ UNITÉ — Celle de la colonne : fraction pour un taux, euros pour un montant.
    ⑧ POURQUOI — Une case vide veut dire « sans objet » (pas de seuil, pas de date) ;
      la lire comme zéro ferait un seuil à 0 € ou une taxe nulle.
    ⑨ CE QUI CLOCHE — Une virgule décimale lève : le barème est écrit avec des points.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève `ValueError` sur un texte qui n'est pas un nombre.
      [sort: non]
    """
    t = (texte or "").strip()
    return None if t == "" else float(t)


def _instrument_couvert(colonne, instrument):
    """Dit si une ligne du barème vaut pour un instrument.

    ① RÔLE — Appliquer la colonne `instrument` du barème.
    ② CONTEXTE D'APPEL — `cout_d_un_ordre`, pour chaque ligne.
    ③ ENTRÉE — `colonne` : la case (« action », « etf », « action_et_etf »,
      « etf:<ISIN> ») · `instrument` : « action », « etf » ou « etf:<ISIN> ».
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — « action_et_etf » couvre tout ; « etf » couvre tout fonds coté ;
      « etf:<ISIN> » ne couvre que ce fonds ; « action » ne couvre que les actions.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La taxe vise les actions, pas les fonds cotés (BOFiP, § 25, relevé au
      barème) ; le courtage vaut pour les deux.
    ⑨ CE QUI CLOCHE — Une case inconnue ne couvre rien, et le coût lève alors faute de
      courtage : c'est l'alerte voulue.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    c = (colonne or "").strip()
    i = (instrument or "").strip()
    if c == "action_et_etf":
        return i == "action" or i == "etf" or i.startswith("etf:")
    if c == "etf":
        return i == "etf" or i.startswith("etf:")
    return c == i


def _impot_de_bourse(ligne, montant):
    """L'impôt sur les opérations de bourse d'un ordre, dans la tranche d'une ligne du barème.

    ① RÔLE — Le seul endroit où se calcule cet impôt (R-708 : deux calculs d'une même chose divergent toujours).
    ② CONTEXTE D'APPEL — `cout_d_un_ordre` (un ordre) et `frais_au_plus_d_un_ordre` (le majorant).
    ③ ENTRÉE — `ligne` : une ligne « impot_de_bourse » de `donnees/BAREME_FRAIS.csv` · `montant` : la valeur échangée.
    ④ CONDITIONS D'ENTRÉE — `montant` est dans la tranche de la ligne ; `taux_fraction` et `montant_eur` remplis.
    ⑤ SORTIE — UNE valeur : l'impôt, en euros.
      [rend: 1]
    ⑥ TRAITEMENT — `taux_fraction` × `montant` + `montant_eur`.
    ⑦ UNITÉ — Euros ; le taux en fraction.
    ⑧ POURQUOI — L'article 978 donne deux taux (0,3 % puis 0,15 %), un abattement (23 €) et un plafond (610 €) : par
      tranche de valeur d'ordre, cela fait une droite, que deux colonnes déjà présentes suffisent à écrire. Exemple :
      100 000 € en 2005 → 0,003 × 100 000 − 23 = 277,00 €.
    ⑨ CE QUI CLOCHE — Aucun arrondi ici. La règle légale de 2000 à 2007 n'est pas établie : en 1992, au franc inférieur
      (Defrénois) ; un tarif d'époque colle avec l'euro le plus proche. Écart : moins de 1 € par ordre.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève `ValueError` si une des deux cases est vide.
      [sort: non]
    """
    taux, fixe = _nombre(ligne["taux_fraction"]), _nombre(ligne["montant_eur"])
    if taux is None or fixe is None:
        raise ValueError("ligne d'impôt de bourse incomplète : `taux_fraction` et `montant_eur` sont tous deux exigés")
    return taux * montant + fixe


def tables_du_gain():
    """Rend les trois tables dont dépend le gain d'une opération, telles qu'elles sont lues en ce moment.

    ① RÔLE — Dire à qui retient un gain de quoi ce gain dépend, sans qu'il recopie la liste des fichiers.
    ② CONTEXTE D'APPEL — `MODULE_CONTROLE_2_DU_HASARD.mecanique_de_la_revente`, une fois par version, avec une mémoire.
    ③ ENTRÉE — Aucune.
    ④ CONDITIONS D'ENTRÉE — Les trois fichiers existent et suivent leur contrat.
    ⑤ SORTIE — TROIS valeurs : (barème des frais, liste de la taxe, dividendes), les objets mêmes de la lecture.
      [rend: 3]
    ⑥ TRAITEMENT — `_lire_un_tableau` pour chacune : une table pas encore lue l'est ici, le contexte est donc complet.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur du 30-12-2026 : un barème remplacé entre deux versions rendait l'ancien gain.
    ⑨ CE QUI CLOCHE — Une table de plus dans le gain devra être ajoutée ici, à la main.
    ⑩ EFFET — Lit les fichiers au premier appel.
    ⑪ TERMINAISON — Rend la main ; lève ce que lève `_lire_un_tableau`.
      [sort: non]
    """
    return (_lire_un_tableau("BAREME_FRAIS.csv", "BAREME_FRAIS"), _lire_un_tableau("VALEURS_TTF.csv", "VALEURS_TTF"),
            _lire_un_tableau("TABLE_DES_DIVIDENDES.csv", "TABLE_DES_DIVIDENDES", commentaire=False))


def _lignes_du_jour(nom, instrument, sens, date):
    """Rend les lignes d'un barème qui valent pour un instrument, un sens et un jour, seuils de montant lus.

    ① RÔLE — Trier le barème une fois par (barème, instrument, sens, jour), et non à chaque ordre.
    ② CONTEXTE D'APPEL — `cout_d_un_ordre`, à chaque ordre.
    ③ ENTRÉE — `nom` : le barème ; `instrument`, `sens`, `date` : ceux de `cout_d_un_ordre`.
    ④ CONDITIONS D'ENTRÉE — `date` est déjà vérifiée ; `sens` vaut « achat » ou « vente ».
    ⑤ SORTIE — UNE valeur : la liste, dans l'ordre du fichier, des quadruplets (ligne, sens de la ligne, montant minimal ou
      None, montant maximal ou None).
      [rend: 1]
    ⑥ TRAITEMENT — Le tri d'avant, déplacé tel quel de `cout_d_un_ordre` : instrument, sens, dates ; puis la mémoire.
    ⑦ UNITÉ — Seuils en euros.
    ⑧ POURQUOI — Mesuré le 30-12-2026 sur C-107 : quatre dixièmes du temps d'une version passaient dans `cout_d_un_ordre`.
    ⑨ CE QUI CLOCHE — Sur un barème qui porte DEUX erreurs, celle qui est nommée peut changer ; il est refusé comme avant.
    ⑩ EFFET — Remplit la mémoire « lignes du jour ».
    ⑪ TERMINAISON — Rend la main ; lève `ValueError` (barème inconnu, date ou seuil illisible), sans rien retenir.
      [sort: non]
    """
    toutes = _lire_un_tableau("BAREME_FRAIS.csv", "BAREME_FRAIS")
    memoire, cle = _memoire_liee("lignes du jour", toutes), (nom, instrument, sens, date)
    if cle in memoire:
        return memoire[cle]
    lignes = [l for l in toutes if l["nom_bareme"] == nom]
    if not lignes:
        raise ValueError(f"barème inconnu : {nom!r} (donnees/BAREME_FRAIS.csv)")
    gardees = []
    for l in lignes:
        if not _instrument_couvert(l["instrument"], instrument):
            continue
        cote = l["sens"].strip()
        if cote not in ("achat_et_vente", "aller_retour", "detention", sens):
            continue
        debut, fin = l["debut"].strip(), l["fin"].strip()
        if debut:
            _date_du_calendrier(debut, f"début d'une ligne du barème {nom!r}")
        if fin:
            _date_du_calendrier(fin, f"fin d'une ligne du barème {nom!r}")
        if (debut and date < debut) or (fin and date > fin):
            continue
        gardees.append((l, cote, _nombre(l["valeur_ordre_min_eur"]), _nombre(l["valeur_ordre_max_eur"])))
    memoire[cle] = gardees
    return gardees


def cout_d_un_ordre(valeur, date, sens, montant, bareme=None, instrument="action"):
    """Ce que coûte UN ordre : le courtage et la taxe, séparément, lus dans le barème daté.

    ① RÔLE — **LE SEUL ENDROIT OÙ SE CALCULE LE COÛT D'UN ORDRE** (A-550, ÉTUDE 18, A2).
      Tout programme qui chiffre des frais passe par ici, directement ou par
      `frais_ordre`.
    ② CONTEXTE D'APPEL — `frais_ordre` (le teneur de positions, le juge des stratégies,
      le point mort) ; le calibrage de ce module.
    ③ ENTRÉE — `valeur` : mnémonique ou nom · `date` : « AAAA-MM-JJ », le jour de
      l'ordre · `sens` : « achat » ou « vente » · `montant` : la valeur échangée,
      quantité × prix · `bareme` : le nom d'une ligne de `donnees/BAREME_FRAIS.csv`,
      `None` pour le barème des trades vécus (« REEL ») ; un autre nom sert à rejouer un
      montant ancien sous le régime qui l'a produit (« HIST_COURTAGE_SANS_TTF »,
      « HIST_FORFAIT_300 ») · `instrument` : « action » par défaut, « etf » ou
      « etf:<ISIN> » pour un fonds coté.
    ④ CONDITIONS D'ENTRÉE — Le barème nommé existe ; pour la date, l'instrument, le
      sens et le montant, EXACTEMENT une ligne de courtage (ou de forfait) s'applique,
      et au plus une ligne de taxe.
    ⑤ SORTIE — UNE valeur : un dictionnaire de QUATRE clés — `courtage`, `taxe` (la
      taxe sur les transactions financières, depuis 2012), `impot_de_bourse` (l'impôt sur
      les opérations de bourse, jusqu'au 31-12-2007), en euros, et `bareme` (le nom
      appliqué). Le coût de l'ordre est la somme des trois premières.
      [rend: 1]
    ⑥ TRAITEMENT — ① garder les lignes du barème nommé qui couvrent l'instrument, le
      sens et la date, et dont les seuils encadrent le montant arrondi au centime ·
      ② courtage : la ligne de courtage (taux × montant, ou montant fixe) ; un forfait
      « aller_retour » se partage par moitié entre l'achat et la vente · ③ taxe : la
      ligne de taxe, appliquée à une action seulement si `valeur_taxee` le dit pour
      l'année de la date ; un fonds coté prend le taux de sa ligne (zéro) sans liste ·
      ④ les frais de gestion annuels d'un fonds ne sont pas un coût d'ordre : ignorés ·
      ⑤ impôt de bourse (A-1645, 24-12-2026) : la ligne « impot_de_bourse » dont la
      tranche contient le montant vaut `taux_fraction` × montant + `montant_eur`, pour
      toute action, sans liste de valeurs, à l'achat comme à la vente.
    ⑦ UNITÉ — **`montant` et le résultat en EUROS ; les taux du barème en FRACTIONS**
      (0,0015 vaut 0,15 %) ; les dates en texte AAAA-MM-JJ, vérifiées au calendrier
      (`_date_du_calendrier`) puis comparées comme du texte, ce qui est exact pour des
      dates valides de cette forme.
    ⑧ POURQUOI — Le coût dépend de la valeur et de la date, un taux unique ne peut pas
      le dire (ÉTUDE 18, § 5). Exemple : achat de 100 000 € de Bureau Veritas le
      27-07-2026 — 150,00 € de courtage et 400,00 € de taxe ; même achat d'Airbus —
      150,00 € et 0,00 €.
      L'IMPÔT DE BOURSE A SA PROPRE CLÉ parce qu'il ne se comporte pas comme la taxe de
      2012 : dû aussi à la vente, sur toutes les valeurs, et sans la remise du jour même.
      Le mêler à `taxe` ferait appliquer cette remise à tort (`frais_aller_retour`).
      L'abattement (23 €) et le plafond (610 €) de l'article 978 du code général des
      impôts tiennent dans les colonnes existantes, parce que l'impôt est une droite par
      tranche : ordre de 100 000 € en 2005 → 0,003 × 100 000 − 23 = 277,00 €.
    ⑨ CE QUI CLOCHE — ① (RÉGLÉ LE 29-10-2026, C11 : la date de l'ordre et les bornes
      du barème sont vérifiées au calendrier avant d'être comparées.) ② Le courtage minimal de 4,90 € et le taux de 0,15 %
      se départagent au centime (3 000,00 € contre 3 000,01 €) : un montant non arrondi
      entre les deux est arrondi d'abord. ③ La promotion sur les fonds Amundi
      (PROMO_ETF_AMUNDI) n'a qu'une ligne d'achat : la nommer pour une vente lève.
      ④ `instrument` n'est transmis par AUCUN appelant du circuit : tous chiffrent une
      action. Une stratégie sur un fonds coté serait taxée comme une action, ou lèverait
      faute de la valeur dans la liste — défaut latent et bruyant (C13 du relecteur T1,
      29-10-2026), au BACKLOG. ⑤ L'IMPÔT DE BOURSE D'UN FONDS COTÉ, AVANT 2008, ATTEND
      UNE DÉCISION DE JEAN-LUC (A-1645). Suite du ④ : le juge ne transmettant pas
      `instrument`, un fonds y est chiffré comme une action, donc paie l'impôt (854 € de
      frais pour un achat-vente de 100 000 € en 2005). Seul un appelant qui dit « etf »
      obtient `impot_de_bourse` = 0, sans avertissement (300 €). ⑥ Les exonérations de
      l'impôt de bourse (non-résident ; société de 150 M€ au plus depuis la loi de
      finances pour 2005 ; avant, compartiments de province et nouveau marché) ne sont pas
      appliquées : le coût est alors trop haut, jamais trop bas.
    ⑩ EFFET — Lit deux fichiers au premier appel ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève `ValueError` (date illisible ou absente du
      calendrier, barème inconnu, sens inconnu, montant négatif, nature inconnue, zéro ou
      plusieurs courtages, plusieurs taxes, plusieurs impôts de bourse ou une de leurs
      lignes incomplète) et `FraisNonChiffrables` (valeur ou année
      absente de la liste des valeurs taxées).
      [sort: non]
    """
    nom = BAREME_PAR_DEFAUT if bareme is None else bareme
    _date_du_calendrier(date, "date de l'ordre")
    if sens not in ("achat", "vente"):
        raise ValueError(f"sens d'un ordre : « achat » ou « vente », pas {sens!r}")
    m = round(float(montant), 2)
    if m < 0:
        raise ValueError(f"valeur échangée négative : {montant!r}")
    courtages, taxes, impots = [], [], []
    for l, cote, bas, haut in _lignes_du_jour(nom, instrument, sens, date):
        if (bas is not None and m < bas) or (haut is not None and m > haut):
            continue
        nature = l["nature"].strip()
        taux, fixe = _nombre(l["taux_fraction"]), _nombre(l["montant_eur"])
        if nature == "frais_gestion_annuels":
            continue
        if cote == "detention":
            raise ValueError(f"ligne « {nature} » au sens « detention » : ce n'est pas un coût d'ordre")
        if nature in ("courtage", "forfait"):
            part = (taux * m) if taux is not None else fixe
            if part is None:
                raise ValueError(f"ligne de {nature} sans taux ni montant dans le barème {nom!r}")
            courtages.append(part / 2.0 if cote == "aller_retour" else part)
        elif nature == "ttf":
            taxes.append(taux if taux is not None else 0.0)
        elif nature == "impot_de_bourse":
            impots.append(_impot_de_bourse(l, m))
        else:
            raise ValueError(f"nature inconnue dans le barème {nom!r} : {nature!r}")
    if len(courtages) != 1:
        raise ValueError(f"barème {nom!r}, {instrument} {sens} de {m:.2f} € le {date} : "
                         f"{len(courtages)} ligne(s) de courtage s'appliquent, une exactement est attendue")
    if len(taxes) > 1:
        raise ValueError(f"barème {nom!r}, {sens} le {date} : {len(taxes)} lignes de taxe s'appliquent")
    if len(impots) > 1:
        raise ValueError(f"barème {nom!r}, {sens} le {date} : {len(impots)} lignes d'impôt de bourse s'appliquent")
    taxe = 0.0
    if taxes:
        if instrument == "action":
            if valeur_taxee(valeur, date):
                taxe = taxes[0] * m
        else:
            taxe = taxes[0] * m
    return {"courtage": courtages[0], "taxe": taxe, "impot_de_bourse": impots[0] if impots else 0.0, "bareme": nom}


def frais_au_plus_d_un_ordre(montant, sens):
    """Majorant, en euros, de ce que peut coûter UN ordre d'au plus `montant` euros, tous barèmes et toutes dates.

    ① RÔLE — Donner la borne des frais d'un ordre SANS connaître ni la valeur, ni la date, ni le barème qui ont
      chiffré l'opération : de quoi dire jusqu'où un gain net peut descendre sous −mise quand une action tombe à
      presque rien (perte totale, frais compris — décision de Jean-Luc du 21-12-2026 à 17h30, BACKLOG A-1609).
    ② CONTEXTE D'APPEL — `MODULE_COURBE_DU_COMPTE.courbe_du_compte` (borne basse du gain net, deux appels : achat et
      vente) ; les épreuves `tests/EPREUVES_DE_LA_PERTE_TOTALE_ET_DU_DELAI_Lun_21-12-2026.py`.
    ③ ENTRÉE — `montant` : euros, la plus grande valeur échangée envisagée (la mise) · `sens` : « achat » ou « vente ».
    ④ CONDITIONS D'ENTRÉE — `montant` fini et ≥ 0 ; `sens` « achat » ou « vente » ; `donnees/BAREME_FRAIS.csv` lisible
      (contrat BAREME_FRAIS). Sinon ValueError (ou ce que `_lire_un_tableau` lève).
    ⑤ SORTIE — UNE valeur : le majorant, en euros (flottant ≥ 0).
      [rend: 1]
    ⑥ TRAITEMENT — Pour CHAQUE ligne du barème, quels que soient son nom, son instrument et sa période : ① ignorer les
      frais de gestion annuels (pas un coût d'ordre) et les lignes d'un autre sens · ② garder les lignes dont la
      fourchette de valeur d'ordre rencontre [0, montant] · ③ courtage : le plus grand de (taux × la plus grande valeur
      couverte, ou le montant fixe ; un forfait « aller_retour » compte pour moitié, comme `cout_d_un_ordre`) · ④ taxe :
      le plus grand taux × montant, ou le plus grand impôt de bourse d'une tranche (A-1645) · ⑤ rendre courtage
      maximal + taxe maximale. Le PLUS GRAND des deux et non leur somme : l'impôt de bourse finit le 31-12-2007, la
      taxe commence le 01-08-2012, aucun ordre ne paie les deux.
    ⑦ UNITÉ — `montant` et le résultat en EUROS ; les taux du barème en fractions.
    ⑧ POURQUOI — Un ordre réel ne peut pas coûter plus que ce majorant, puisqu'il prend UNE ligne de courtage et AU
      PLUS une ligne de taxe parmi celles-ci (`cout_d_un_ordre`), sur un montant ≤ `montant`. Les frais se lisent à
      leur source, le barème, jamais recopiés (R-708 : deux implémentations d'une même chose divergent toujours).
      Exemple (barème au 21-12-2026) : achat de 100 000 € → 150 € de courtage + 0,4 % de taxe = 550 € ; vente d'au plus
      100 000 € → 150 € + 277,13 € d'impôt de bourse = 427,13 € (ordre de 2001 ; 150 € seulement avant A-1645).
    ⑨ CE QUI CLOCHE — Le majorant prend tous les barèmes, même ceux qui ne s'appliquent plus (HIST_FORFAIT_300) : il
      est large, jamais trop étroit ; c'est voulu, l'appelant ne sait pas quel barème a chiffré le gain.
    ⑩ EFFET — Lit le barème au premier appel (cache du module) ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. Une boucle sur les lignes du barème, aucun appel qui attende.
      [sort: non]
    """
    import math
    if sens not in ("achat", "vente"):
        raise ValueError(f"sens d'un ordre : « achat » ou « vente », pas {sens!r}")
    if isinstance(montant, bool) or not isinstance(montant, (int, float)) or not math.isfinite(montant) or montant < 0:
        raise ValueError(f"montant {montant!r} : il faut un nombre fini ≥ 0")
    courtage, taxe = 0.0, 0.0
    for l in _lire_un_tableau("BAREME_FRAIS.csv", "BAREME_FRAIS"):
        nature, cote = l["nature"].strip(), l["sens"].strip()
        if nature == "frais_gestion_annuels" or cote not in ("achat_et_vente", "aller_retour", sens):
            continue
        bas, haut = _nombre(l["valeur_ordre_min_eur"]), _nombre(l["valeur_ordre_max_eur"])
        if bas is not None and bas > montant:
            continue
        plus_grand = montant if haut is None else min(haut, montant)
        taux, fixe = _nombre(l["taux_fraction"]), _nombre(l["montant_eur"])
        if nature in ("courtage", "forfait"):
            part = (taux * plus_grand) if taux is not None else (fixe or 0.0)
            courtage = max(courtage, part / 2.0 if cote == "aller_retour" else part)
        elif nature == "ttf":
            taxe = max(taxe, (taux or 0.0) * montant)
        elif nature == "impot_de_bourse":
            taxe = max(taxe, _impot_de_bourse(l, plus_grand))
        else:
            raise ValueError(f"nature inconnue dans le barème : {nature!r}")
    return courtage + taxe


def frais_ordre(quantite, prix, valeur, date, sens, bareme=None, instrument="action"):
    """Frais d'UN ordre, en euros : courtage + taxe + impôt de bourse, lus dans le barème daté.

    ① RÔLE — **Chiffrer ce que coûte UN passage d'ordre.** Appelée deux fois par
      trade : à l'achat et à la vente.
    ② CONTEXTE D'APPEL — `pnl_net` ; `programmes/TENIR_LES_POSITIONS.py`, à la clôture
      d'une position ; `programmes/JUGE_DES_STRATEGIES.py` (`jouer_une_entree`) ;
      `programmes/MODULE_JUGEMENT.py` (point mort). **Le teneur de positions l'exige à
      l'import** : sans elle, il refuse de charger ce module.
    ③ ENTRÉE — `quantite` : le nombre de titres · `prix` : le prix unitaire ·
      `valeur`, `date`, `sens`, `bareme`, `instrument` : ceux de `cout_d_un_ordre`.
    ④ CONDITIONS D'ENTRÉE — Celles de `cout_d_un_ordre`.
    ⑤ SORTIE — UNE valeur : le montant des frais.
      [rend: 1]
    ⑥ TRAITEMENT — ① la valeur échangée est quantité × prix · ② `cout_d_un_ordre` en
      donne le courtage, la taxe et l'impôt de bourse · ③ rendre leur somme.
    ⑦ UNITÉ — **`quantite` en titres, `prix` et le résultat en EUROS.**
    ⑧ POURQUOI — **Les frais portent sur la VALEUR ÉCHANGÉE et dépendent de la valeur
      et de la date** (la taxe). Jusqu'au 29-10-2026 elle prenait un taux, 0,0015 ; ce
      paramètre a disparu : choisir un régime se fait par le NOM d'un barème, jamais
      par un chiffre (A-550, garde-fou A4).
    ⑨ CE QUI CLOCHE — Rien vu.
    ⑩ EFFET — Lit deux fichiers au premier appel ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève ce que `cout_d_un_ordre` lève.
      [sort: non]
    """
    c = cout_d_un_ordre(valeur, date, sens, quantite * prix, bareme, instrument)
    return c["courtage"] + c["taxe"] + c["impot_de_bourse"]


def frais_aller_retour(quantite, prix_achat, prix_vente, valeur, date_achat, date_vente, bareme=None,
                       instrument="action"):
    """Frais d'UN aller-retour, en euros : l'achat et la vente, l'exonération du jour même comprise.

    ① RÔLE — **LE SEUL ENDROIT OÙ S'ASSEMBLE LE COÛT D'UN ALLER-RETOUR** (superviseur
      R-759, C10, 29-10-2026). Tout programme qui chiffre un trade passe par ici.
    ② CONTEXTE D'APPEL — `pnl_net` ; `programmes/TENIR_LES_POSITIONS.py` (`cloturer`,
      prix réel et prix de convention) ; `programmes/JUGE_DES_STRATEGIES.py`
      (`jouer_une_entree`) ; `programmes/MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py`
      (`_c5e10_sortie`) ; le calibrage du pont de `programmes/JUGER_SUR_8_CRITERES.py`.
    ③ ENTRÉE — `quantite` : le nombre de titres, le même à l'achat et à la vente ·
      `prix_achat`, `prix_vente` · `valeur` · `date_achat`, `date_vente` : le jour de
      chaque ordre · `bareme`, `instrument` : ceux de `cout_d_un_ordre`.
    ④ CONDITIONS D'ENTRÉE — Celles de `cout_d_un_ordre`, pour chacun des deux ordres.
    ⑤ SORTIE — UNE valeur : un dictionnaire de QUATRE clés, en euros — `achat` (frais
      de l'ordre d'achat), `vente`, `total`, et `taxe_exoneree` (la taxe que l'achat
      aurait payée s'il n'avait pas été revendu le jour même, 0 sinon).
      [rend: 1]
    ⑥ TRAITEMENT — ① chiffrer l'achat et la vente par `cout_d_un_ordre`, chacun à son
      jour · ② si l'achat et la vente tombent le même jour, retirer la taxe de l'achat,
      jamais l'impôt de bourse · ③ additionner.
    ⑦ UNITÉ — **EUROS.** `quantite` en titres.
    ⑧ POURQUOI — La taxe frappe le SOLDE NET des acquisitions en fin de journée : « Seul
      le solde net des acquisitions en fin de journée est dans ce cas soumis à la taxe »
      (BOFiP, BOI-TCA-FIN-10-10-20151221, § 60, lu le 29-10-2026). Un titre acheté puis
      revendu le même jour laisse un solde nul : pas de taxe. Le cas existe ici : les
      seuils sont testés dès la séance d'achat, et un objectif atteint le jour même
      revend le jour même. Exemple : 100 000 € de Bureau Veritas achetés à l'ouverture
      du 27-07-2026 et revendus le même jour — 150,00 € + 156,00 € de courtage, 0 € de
      taxe ; revendus le lendemain — 400,00 € de taxe en plus. L'exonération porte sur
      l'aller-retour, pas sur un ordre : la mettre dans un seul appelant aurait laissé
      les autres taxer (deux implémentations divergent toujours, R-708).
      L'IMPÔT DE BOURSE (jusqu'au 31-12-2007) N'A PAS CETTE REMISE : l'article 978 taxait
      « toute opération de bourse ayant pour objet l'achat ou la vente », donc les deux
      ordres, même le même jour ; aucune remise trouvée dans le texte (A-1645).
    ⑨ CE QUI CLOCHE — L'exonération suppose que TOUT ce qui a été acheté est revendu le
      jour même, ce qui est le cas ici (capital entier, revente entière). Une revente
      partielle n'existe pas dans ce système ; elle demanderait de taxer le solde.
    ⑩ EFFET — Lit deux fichiers au premier appel ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève ce que `cout_d_un_ordre` lève.
      [sort: non]
    """
    a = cout_d_un_ordre(valeur, date_achat, "achat", quantite * prix_achat, bareme, instrument)
    v = cout_d_un_ordre(valeur, date_vente, "vente", quantite * prix_vente, bareme, instrument)
    exoneree = a["taxe"] if date_achat == date_vente else 0.0
    f_achat = a["courtage"] + a["taxe"] - exoneree + a["impot_de_bourse"]
    f_vente = v["courtage"] + v["taxe"] + v["impot_de_bourse"]
    return {"achat": f_achat, "vente": f_vente, "total": f_achat + f_vente, "taxe_exoneree": exoneree}


def pnl_net(prix_entree, prix_sortie, valeur, date_entree, date_sortie, bareme=None, instrument="action"):
    """P&L net d'un aller-retour au capital fixe, frais des deux ordres déduits.

    ① RÔLE — **Chiffrer ce qu'un trade a rapporté ou coûté, frais déduits.**
    ② CONTEXTE D'APPEL — Le calibrage de ce module ; `sortie_position`, qui l'appelait
      deux fois par sortie, est retirée le 11-11-2026 (plan V7, bloc 4).
    ③ ENTRÉE — `prix_entree` · `prix_sortie` · `valeur` · `date_entree` : le jour de
      l'achat · `date_sortie` : le jour de la vente · `bareme` · `instrument` : ceux de
      `cout_d_un_ordre`.
    ④ CONDITIONS D'ENTRÉE — **`prix_entree` ne doit pas être nul** : il est au
      dénominateur.
    ⑤ SORTIE — UNE valeur : le résultat net.
      [rend: 1]
    ⑥ TRAITEMENT — ① la quantité est `CAPITAL` divisé par le prix d'entrée, **et elle
      est fractionnaire** · ② le brut est la variation relative appliquée au capital ·
      ③ retrancher les frais de l'aller-retour, par `frais_aller_retour` (chaque ordre à
      son jour ; pas de taxe sur un achat revendu le jour même).
    ⑦ UNITÉ — **Prix et résultat en EUROS, quantité en titres.**
    ⑧ POURQUOI — **Capital fixe de 100 000 € par trade, quantité fractionnaire.** Cela
      rend deux trades comparables quel que soit le prix de la valeur.
    ⑨ CE QUI CLOCHE — **Une division par `prix_entree` sans garde.** Un prix nul lève.
    ⑩ EFFET — Lit deux fichiers au premier appel ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main. **Lève si `prix_entree` vaut zéro**, et ce que
      `cout_d_un_ordre` lève.
      [sort: non]
    """
    q = CAPITAL / prix_entree
    brut = CAPITAL * (prix_sortie / prix_entree - 1.0)
    return brut - frais_aller_retour(q, prix_entree, prix_sortie, valeur, date_entree, date_sortie,
                                     bareme, instrument)["total"]


def tester_seance(bar, tp, sl):
    """Applique les quatre tests de sortie décidés le 29-07-2026 (D-290726-01), dans l ordre fixé le 30-09-2026 par R-607 ③, sur UNE séance.
    bar = dict open/high/low/close. Retourne (prix_sortie, motif) ou None.

    ① RÔLE — **Dire si une position sort ce jour-là, et à quel prix.** C est le
      grain le plus fin du moteur.
    ② CONTEXTE D APPEL — `vendre` (la vente du juge et du soir depuis le
      11-11-2026 ; le radar garde son recalcul indépendant, A-208 ⑤), une fois par séance de détention.
      **Et `programmes/TENIR_LES_POSITIONS.py` l exige à l import.**
    ③ ENTRÉE — `bar` : une séance, avec ses quatre prix · `tp` : l objectif ·
      `sl` : le stop.
    ④ CONDITIONS D ENTRÉE — **`bar` DOIT porter les quatre clés** `open`, `high`,
      `low`, `close`. Une clé absente lève.
    ⑤ SORTIE — **DEUX formes selon la branche** : **DEUX valeurs** — le prix de
      sortie et le motif — quand un seuil est touché · **1 valeur, `None`**,
      quand la position reste ouverte.
      **Selon la branche, elle rend 1 ou 2 valeur(s).**
      [rend: 1 ou 2]
⑥ TRAITEMENT — **Quatre tests DANS CET ORDRE, et l ordre fait le résultat** :
      ① ouverture sous le stop, sortie à l ouverture · ② ouverture au-dessus de
      l objectif, sortie à l ouverture · ③ plus bas sous le stop, sortie au stop ·
      ④ plus haut au-dessus de l objectif, sortie à l objectif. (Ordre du
      30-09-2026 ; avant, ② et ③ étaient inversés.)
    ⑦ UNITÉ — Tous les prix en euros.
    ⑧ POURQUOI — **Les deux sauts d ouverture sont testés AVANT les extrêmes de
      la séance**, parce qu un saut d ouverture s exécute au prix réel et non au
      seuil, et que l ouverture est le premier prix de la séance : une séance qui
      ouvre au-dessus de l objectif puis descend sous le stop a vendu à
      l ouverture, en gain (R-607 ③, décision de Jean-Luc du 27-09-2026 à 16h14,
      exception à R-602). **Sans saut, le stop est testé avant l objectif : dans
      une séance qui touche les deux, on suppose le pire (R-602).**
    ⑨ CE QUI CLOCHE — **L ordre des quatre tests porte tout le sens.** Depuis le
      30-09-2026, `tests/EPREUVES_DE_L_ORDRE_DES_SORTIES_Mer_30-09-2026.py` joue
      sept cas et rougit si l ordre change ; le calibrage du module, lui, ne
      teste qu un saut à la hausse. **Le prix de convention n est pas rendu ici** :
      le programme du soir le déduit du motif (TP… donne l objectif), si bien que
      dans le cas « ouverture au-dessus de l objectif puis plus bas sous le stop »
      il écrit l objectif, quand le backtest (`_c5e10_sortie`, qui teste le plus
      bas d abord) retient le stop — le contrôle n°10 du radar verrait un écart
      sur un tel trade. Aucun trade du passé n est dans ce cas. Consigné au
      BACKLOG le 30-09-2026 (A-506), non réparé : le prix de convention et le contrôle
      n°10 relèvent de A-501, mis en attente par Jean-Luc.
    ⑩ EFFET — Aucun : elle ne modifie pas la séance reçue.
    ⑪ TERMINAISON — Rend la main. **Lève si une clé de prix manque.**
      [sort: non]
    """
    # LES DEUX SAUTS D'OUVERTURE D'ABORD (R-607 ③, décision de Jean-Luc du
    # 27-09-2026 à 16h14) : l'ouverture est le premier prix de la séance ; une
    # séance qui ouvre au-dessus de l'objectif puis descend sous la vente forcée
    # a vendu à l'ouverture, avant la baisse — c'est un gain. Avant le 30-09-2026,
    # le plus bas sous la vente forcée était testé avant le saut favorable, et ce
    # cas comptait une perte.
    if bar["open"] <= sl:
        return bar["open"], "SL_GAP"
    if bar["open"] >= tp:
        return bar["open"], "TP_GAP"
    # SANS SAUT, LE PIRE D'ABORD (R-602, inchangée) : dans une séance qui touche
    # les deux seuils, on ne sait pas lequel est venu en premier.
    if bar["low"] <= sl:
        return sl, "SL"
    if bar["high"] >= tp:
        return tp, "TP"
    return None


def _horizon_aucune():
    """Rend la valeur HORIZON_AUCUNE de `programmes/COMMUN.py`, chargée une seule fois.

    ① RÔLE — Donner à `vendre` la valeur qui dit « aucune durée maximale », sans la recopier (R-708).
    ② CONTEXTE D'APPEL — `vendre`, à chaque appel.
    ③ ENTRÉE — Aucune.
    ④ CONDITIONS D'ENTRÉE — `programmes/COMMUN.py` est à côté de ce fichier.
    ⑤ SORTIE — UNE valeur : l'objet `COMMUN.HORIZON_AUCUNE`.
      [rend: 1]
    ⑥ TRAITEMENT — ① mettre le dossier de ce fichier dans le chemin d'import s'il n'y est pas · ② importer
      COMMUN par son nom, pour que Python rende le module déjà chargé par l'appelant.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Ce module est chargé par son chemin sous plusieurs noms (`_mp_frais` par le module C5, `positions`
      par l'épreuve à vérité connue) : l'import par le NOM « COMMUN » rend le même objet que celui du juge et du
      programme du soir, et c'est cet objet que `vendre` reconnaît par `is` (contrat du lot 0).
    ⑨ CE QUI CLOCHE — Un programme qui chargerait COMMUN par son chemin sous un autre nom aurait une seconde valeur,
      que `vendre` ne reconnaîtrait pas : elle tomberait sur le refus d'un horizon non entier (ValueError), jamais
      sur un calcul faux. Aucun programme ne le fait au 11-11-2026 (grep « spec_from_file_location » sur COMMUN :
      aucun).
    ⑩ EFFET — Peut ajouter un dossier au chemin d'import de Python.
    ⑪ TERMINAISON — Rend la main ; lève ImportError si COMMUN manque.
      [sort: non]
    """
    import os as _os, sys as _sys
    _ici = _CACHE.get("dossier de ce fichier")
    if _ici is None:
        _ici = _CACHE["dossier de ce fichier"] = _os.path.dirname(_os.path.abspath(__file__))
    if _ici not in _sys.path:
        _sys.path.append(_ici)
    import COMMUN
    return COMMUN.HORIZON_AUCUNE


def _motif_fin_des_donnees():
    """Rend le motif COMMUN.MOTIF_FIN_DES_DONNEES, par le même chemin que `_horizon_aucune`.

    ① RÔLE — Donner à `vendre` le motif d'une position encore ouverte à la fin des données d'une version sans durée
      maximale, sans le recopier (R-708 : deux implémentations d'une même chose divergent toujours).
    ② CONTEXTE D'APPEL — `vendre`, branche de la fin des données « vendre », quand l'horizon est HORIZON_AUCUNE.
    ③ ENTRÉE — Aucune.
    ④ CONDITIONS D'ENTRÉE — `programmes/COMMUN.py` est à côté de ce fichier.
    ⑤ SORTIE — UNE valeur : le texte `COMMUN.MOTIF_FIN_DES_DONNEES` (« FIN_DES_DONNEES » au 13-11-2026).
      [rend: 1]
    ⑥ TRAITEMENT — Appeler `_horizon_aucune`, qui met ce dossier dans le chemin d'import et importe COMMUN par son
      nom, puis rendre `COMMUN.MOTIF_FIN_DES_DONNEES` du module ainsi chargé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décision de Jean-Luc du 12-11-2026 à 09h18 (« 1 ») : les positions encore ouvertes à la fin des
      données d'une version sans durée maximale sont mises à part, hors du total ; un motif distinct de HORIZON le
      porte (option A du superviseur de la vente, 12-11-2026).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Peut ajouter un dossier au chemin d'import de Python (par `_horizon_aucune`).
    ⑪ TERMINAISON — Rend la main ; lève ImportError si COMMUN manque, AttributeError s'il ne porte pas le motif.
      Aucun de ses appels ne peut ne pas revenir.
      [sort: non]
    """
    _horizon_aucune()
    import COMMUN
    return COMMUN.MOTIF_FIN_DES_DONNEES


def _stop_aucun():
    """Rend la valeur STOP_AUCUN de `programmes/COMMUN.py` (« sans stop »), par le même chemin que `_horizon_aucune`.

    ① RÔLE — Donner à `vendre` et `seuils_de_vente` la valeur qui dit « cette version n'a pas de stop », sans la
      recopier (R-708 : deux implémentations d'une même chose divergent toujours).
    ② CONTEXTE D'APPEL — `seuils_de_vente` et `vendre`, à chaque appel.
    ③ ENTRÉE — Aucune.
    ④ CONDITIONS D'ENTRÉE — `programmes/COMMUN.py` est à côté de ce fichier.
    ⑤ SORTIE — UNE valeur : l'objet `COMMUN.STOP_AUCUN`.
      [rend: 1]
    ⑥ TRAITEMENT — Appeler `_horizon_aucune`, qui met ce dossier dans le chemin d'import et importe COMMUN par son
      nom, puis rendre `COMMUN.STOP_AUCUN` du module ainsi chargé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Ce module est chargé sous plusieurs noms ; l'import de COMMUN par son NOM rend le même objet que
      celui du juge, et `vendre` le reconnaît par `is` (voir `_horizon_aucune`, ⑧). Passer par `_horizon_aucune` garde
      UN seul chemin d'import de COMMUN dans ce module.
    ⑨ CE QUI CLOCHE — Même limite que `_horizon_aucune` : un COMMUN chargé par son chemin sous un autre nom aurait un
      second STOP_AUCUN, que `vendre` ne reconnaîtrait pas ; il tomberait alors sur le refus de tout calcul (TypeError
      de la sentinelle), jamais sur un calcul faux.
    ⑩ EFFET — Celui de `_horizon_aucune` : peut ajouter un dossier au chemin d'import.
    ⑪ TERMINAISON — Rend la main ; lève ImportError si COMMUN manque.
      [sort: non]
    """
    _horizon_aucune()
    import COMMUN
    return COMMUN.STOP_AUCUN


def _objectif_aucun():
    """Rend la valeur OBJECTIF_AUCUN de `programmes/COMMUN.py` (« sans objectif »), par le même chemin que `_stop_aucun`.

    ① RÔLE — Donner à `vendre` et `seuils_de_vente` la valeur qui dit « cette règle n'a pas d'objectif », sans la recopier (R-708).
    ② CONTEXTE D'APPEL — `seuils_de_vente` et `vendre`, à chaque appel.
    ③ ENTRÉE — Aucune.
    ④ CONDITIONS D'ENTRÉE — `programmes/COMMUN.py` est à côté de ce fichier.
    ⑤ SORTIE — UNE valeur : l'objet `COMMUN.OBJECTIF_AUCUN`.
      [rend: 1]
    ⑥ TRAITEMENT — importer COMMUN par le chemin unique (`_horizon_aucune`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir ⑧ de `_horizon_aucune`.
    ⑨ CE QUI CLOCHE — Celui de `_stop_aucun` : une seconde valeur tomberait sur le refus de tout calcul, jamais sur un calcul faux.
    ⑩ EFFET — Celui de `_horizon_aucune`.
    ⑪ TERMINAISON — Rend la main ; lève ImportError si COMMUN manque.
      [sort: non]
    """
    _horizon_aucune()
    import COMMUN
    return COMMUN.OBJECTIF_AUCUN


def _vente_sur_signal(objectif):
    """Rend la vente sur signal que porte `objectif`, ou None pour un objectif ordinaire.

    ① RÔLE — Dire à `vendre` et `seuils_de_vente` laquelle des deux ventes ils tiennent (A-645).
    ② CONTEXTE D'APPEL — `seuils_de_vente` et `vendre`, à chaque appel.
    ③ ENTRÉE — `objectif` : un nombre, ou une `COMMUN.VenteSurSignal`.
    ④ CONDITIONS D'ENTRÉE — `programmes/COMMUN.py` est à côté de ce fichier.
    ⑤ SORTIE — UNE valeur : la `VenteSurSignal` reçue, ou None.
      [rend: 1]
    ⑥ TRAITEMENT — importer COMMUN par le chemin unique (`_horizon_aucune`), reconnaître le type.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir ⑧ de `_horizon_aucune`.
    ⑨ CE QUI CLOCHE — Un COMMUN chargé sous un autre nom ne serait pas reconnu : la vente tomberait alors sur le refus de
      tout calcul (TypeError), jamais sur un calcul faux.
    ⑩ EFFET — Celui de `_horizon_aucune`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if isinstance(objectif, (int, float)):
        return None
    _horizon_aucune()
    import COMMUN
    return objectif if isinstance(objectif, COMMUN.VenteSurSignal) else None


def _cloture_au_dessus_de_sa_moyenne(serie, k, periode):
    """Dit si la clôture de la séance `k` est au-dessus de la moyenne simple des `periode` dernières, elle comprise.

    ① RÔLE — LE signal de vente de Connors (A-645, A-1656), à un seul endroit.
    ② CONTEXTE D'APPEL — `_signal_de_vente`, pour chaque séance de détention d'une fiche qui vend sur la moyenne.
    ③ ENTRÉE — `serie` : les séances de la valeur · `k` : le rang de la séance · `periode` : la période.
    ④ CONDITIONS D'ENTRÉE — `0 <= k < len(serie)`.
    ⑤ SORTIE — UNE valeur : vrai ou faux ; faux s'il n'y a pas encore `periode` clôtures. Safran le 10-04-2025 : clôture
      212,00, moyenne 208,70 → vrai ; la veille, 200,50 contre 212,94 → faux.
      [rend: 1]
    ⑥ TRAITEMENT — clôture × période contre la somme des clôtures, STRICTEMENT au-dessus d'un milliardième.
    ⑦ UNITÉ — euros ; séances COTÉES de la valeur.
    ⑧ POURQUOI — Le milliardième : sur un cours immobile, l'arrondi des nombres à virgule ferait croire à un dépassement.
    ⑨ CE QUI CLOCHE — ① Les cours ne sont pas corrigés du dividende : après un détachement, la moyenne garde les cours
      d'avant et le signal peut attendre `periode` − 1 séances de plus. Le signal d'achat lit les mêmes cours bruts.
      ② Un trou de cotation est enjambé : ce sont les dernières clôtures COTÉES. Les deux : choix à valider par Jean-Luc.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if k + 1 < periode:
        return False
    somme = sum(serie[i]["close"] for i in range(k - periode + 1, k + 1))
    return serie[k]["close"] * periode - somme > 1e-9 * somme


def _cloture_sous_sa_moyenne(serie, k, nombre):
    """Dit si la clôture de la séance `k` est sous la moyenne simple des `nombre` dernières, elle comprise.

    ① RÔLE — Le signal de vente de l'idée C-288, « le cours finit de nouveau sous sa moyenne », à un seul endroit.
    ② CONTEXTE D'APPEL — `_signal_de_vente`, pour chaque séance de détention d'une fiche qui porte « clôture < MMn ».
    ③ ENTRÉE — `serie` : les séances de la valeur · `k` : le rang de la séance · `nombre` : le nombre de clôtures.
    ④ CONDITIONS D'ENTRÉE — `0 <= k < len(serie)`.
    ⑤ SORTIE — UNE valeur : vrai ou faux ; faux s'il n'y a pas encore `nombre` clôtures. Clôtures 10, 12, 11, nombre 3 :
      moyenne 11, clôture 11 → faux (pile dessus) ; puis 10 : moyenne 11 → vrai.
      [rend: 1]
    ⑥ TRAITEMENT — somme des clôtures contre clôture × nombre, STRICTEMENT dessous d'un milliardième.
    ⑦ UNITÉ — euros ; séances COTÉES de la valeur.
    ⑧ POURQUOI — Le miroir de `_cloture_au_dessus_de_sa_moyenne` : pile sur la moyenne, aucune des deux ne vend. Écrite à
      part et non déduite de l'autre par « non » : « pas au-dessus » vendrait aussi un cours pile à sa moyenne et, tant que
      les clôtures manquent, dès le premier soir.
    ⑨ CE QUI CLOCHE — ① Cours non corrigés du dividende : le détachement fait baisser le cours, pas la moyenne ; il peut
      donc DÉCLENCHER la vente, alors qu'il la retarde pour « clôture > MMn ». ② Un trou de cotation est enjambé : ce sont
      les dernières clôtures COTÉES, alors que l'achat de C-288 compte 200 séances de la bourse et admet 190 cours : les
      deux moyennes peuvent différer un peu. ③ Une longue moyenne est refaite chaque soir : 200 additions. Les trois :
      choix à valider par Jean-Luc.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if nombre > k + 1:
        return False
    total = sum(serie[i]["close"] for i in range(k + 1 - nombre, k + 1))
    return total - nombre * serie[k]["close"] > 1e-9 * total


def _cloture_au_plus_haut(serie, k, nombre):
    """Dit si la clôture de la séance `k` est la plus haute des `nombre` dernières, elle comprise.

    ① RÔLE — Le signal de vente « nouveau plus haut » du livre de Connors (chapitres 10 et 13, C-107), à un seul endroit.
    ② CONTEXTE D'APPEL — `_signal_de_vente`.
    ③ ENTRÉE — `serie` : les séances de la valeur · `k` : le rang de la séance · `nombre` : le nombre de clôtures.
    ④ CONDITIONS D'ENTRÉE — `0 <= k < len(serie)`.
    ⑤ SORTIE — UNE valeur : vrai ou faux ; faux s'il n'y a pas encore `nombre` clôtures. Clôtures 10, 12, 11, 12, nombre
      3 : vrai au rang 3 (12 égale le plus haut des trois) ; faux au rang 2.
      [rend: 1]
    ⑥ TRAITEMENT — clôture ≥ maximum des clôtures ; des CLÔTURES, jamais les plus hauts de séance.
    ⑦ UNITÉ — euros ; séances COTÉES de la valeur.
    ⑧ POURQUOI — Le livre dit « clôture au plus haut des 7 dernières séances » (fiche du chapitre 10 : en clôture, celle du
      jour comprise).
    ⑨ CE QUI CLOCHE — ① Une clôture ÉGALE au plus haut vend : le livre ne dit rien de l'égalité ; à valider par Jean-Luc. Un
      cours immobile vend donc dès le lendemain. ② Cours non corrigés du dividende, trou enjambé : comme la moyenne.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return k + 1 >= nombre and serie[k]["close"] >= max(serie[i]["close"] for i in range(k - nombre + 1, k + 1))


def _rsi_2_au_dessus(serie, k, seuil):
    """Dit si le RSI de Wilder sur 2 séances, à la clôture de la séance `k`, est au-dessus de `seuil`.

    ① RÔLE — Le signal de vente « RSI(2) au-dessus de 65, 70 ou 75 » du livre (chapitres 9 et 13, C-104, C-106).
    ② CONTEXTE D'APPEL — `_signal_de_vente`.
    ③ ENTRÉE — `serie` : les séances de la valeur · `k` : le rang de la séance · `seuil` : de 1 à 99.
    ④ CONDITIONS D'ENTRÉE — `0 <= k < len(serie)` ; `programmes/MODULE_SIGNAL_RSI2_CONNORS.py` est à côté de ce fichier.
    ⑤ SORTIE — UNE valeur : vrai ou faux ; faux tant que le RSI n'est pas défini (moins de 3 clôtures, cours immobile).
      Clôtures 10, 11, 10, 12 : RSI 50 au rang 2, 83,33 au rang 3 → vrai à 65 au rang 3 seulement.
      [rend: 1]
    ⑥ TRAITEMENT — `rsi_wilder` du module d'achat (R-708 : jamais recopié) sur les dernières clôtures cotées, autant que
      `memoire_signaux_rsi2` en demande (68 pour 2 séances) ; STRICTEMENT au-dessus, d'un milliardième.
    ⑦ UNITÉ — points de RSI, de 0 à 100.
    ⑧ POURQUOI — LA MÉMOIRE DU LISSAGE. Le lissage de Wilder se souvient de tout le passé, de moitié en moitié : après 64
      séances il pèse moins de 2⁻⁶⁴, sous la précision des nombres. En relisant 68 clôtures à chaque fois, le RSI ne
      dépend ni du jour d'achat, ni de l'endroit où la série commence ou s'arrête : la coupure des années de réglage et le
      test du pire, qui raccourcissent la série par la FIN, ne changent rien. À UN TROU DE COTATION : le juge coupe la
      série pour l'ACHAT (le RSI y repart de zéro), jamais pour la VENTE — une position traverse le trou, ses moyennes
      aussi. Les deux RSI diffèrent alors quelques séances (l'écart est divisé par deux chaque jour).
    ⑨ CE QUI CLOCHE — ① Le livre calcule peut-être son RSI autrement (moyennes simples, lexique de la fiche du chapitre 10) ;
      Jean-Luc a validé Wilder pour l'achat (A-1656), la vente prend le même. ② Tout au début d'une série, moins de 68
      clôtures : le RSI dépend de son point de départ, comme celui de l'achat.
    ⑩ EFFET — Charge le module d'achat au premier appel.
    ⑪ TERMINAISON — Rend la main ; ImportError si le module manque.
      [sort: non]
    """
    import MODULE_SIGNAL_RSI2_CONNORS as R
    debut = max(0, k + 1 - R.memoire_signaux_rsi2(2, seuil, 0))
    rsi = _dernier_rsi_2(R.rsi_wilder, tuple([serie[i]["close"] for i in range(debut, k + 1)]))
    return rsi is not None and rsi > seuil + 1e-9


import functools  # noqa: E402  la mémoire de `_dernier_rsi_2`


@functools.lru_cache(maxsize=1 << 16)
def _dernier_rsi_2(calcul, clotures):
    """Rend le dernier RSI sur 2 séances d'une suite de clôtures, calculé une fois par suite.

    ① RÔLE — Ne pas recalculer le RSI d'une même séance pour chaque achat qui la traverse.
    ② CONTEXTE D'APPEL — `_rsi_2_au_dessus`.
    ③ ENTRÉE — `calcul` : `rsi_wilder` du module d'achat · `clotures` : un tuple de clôtures, la dernière étant la séance lue.
    ④ CONDITIONS D'ENTRÉE — Au moins une clôture.
    ⑤ SORTIE — UNE valeur : le RSI, ou None.
      [rend: 1]
    ⑥ TRAITEMENT — `calcul(clotures, 2)`, dernier rang ; `functools.lru_cache` retient les 65 536 dernières suites.
    ⑦ UNITÉ — points de RSI, de 0 à 100.
    ⑧ POURQUOI — La clé est le CONTENU (les cours eux-mêmes et la fonction), pas un nom : d'autres cours ont une autre clé.
    ⑨ CE QUI CLOCHE — 50 Mo quand la mémoire est pleine (mesuré par le superviseur le 30-12-2026).
    ⑩ EFFET — Remplit sa mémoire.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return calcul(list(clotures), 2)[-1]


# LE CALCUL DE CHAQUE RÈGLE DE VENTE : les mêmes noms que COMMUN.FAMILLES_DE_VENTE_SUR_SIGNAL (l'épreuve F01 les confronte)
SIGNAUX_DE_VENTE = {"moyenne": _cloture_au_dessus_de_sa_moyenne, "sous la moyenne": _cloture_sous_sa_moyenne,
                    "plus haut": _cloture_au_plus_haut, "RSI 2": _rsi_2_au_dessus}


def _signal_de_vente(serie, k, signal):
    """Dit si le signal de vente tombe à la clôture de la séance `k`.

    ① RÔLE — L'UNIQUE aiguillage entre les règles de vente sur signal (A-645).
    ② CONTEXTE D'APPEL — `vendre`, pour chaque séance de détention, et une fois au dernier jour des données.
    ③ ENTRÉE — `serie` : les séances de la valeur · `k` : le rang de la séance · `signal` : une `COMMUN.VenteSurSignal`.
    ④ CONDITIONS D'ENTRÉE — `0 <= k < len(serie)`.
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — SIGNAUX_DE_VENTE[règle](série, rang, nombre).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une règle nouvelle s'ajoute dans la table, sans toucher à `vendre`.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de la règle.
    ⑪ TERMINAISON — Rend la main ; KeyError sur une règle sans calcul (jamais une autre à sa place).
      [sort: non]
    """
    return SIGNAUX_DE_VENTE[signal.regle](serie, k, signal.nombre)


def calendrier_des_seances(cours, lecture=None):
    """Rend les séances de la Bourse, triées, AAAA-MM-JJ : celles du calendrier officiel quand une lecture est donnée.

    ① RÔLE — LE calendrier sur lequel se compte l'horizon d'une position (R-112), pour le juge et pour le soir : une
      seule définition (R-708 : deux implémentations d'une même chose divergent toujours).
    ② CONTEXTE D'APPEL — `programmes/JUGE_DES_STRATEGIES.py` (`jouer`, `juger` pour l'étalon de hasard), une fois
      par fiche ; `programmes/TENIR_LES_POSITIONS.py` (`calendrier`, qui lui délègue depuis le 27-11-2026, lot L2).
    ③ ENTRÉE — `cours` : dictionnaire valeur → liste de séances, chacune portant au moins `date` · `lecture` : le
      second rendu de `JUGE_DES_STRATEGIES.lire_par_le_lecteur`, ou None.
    ④ CONDITIONS D'ENTRÉE — Dates au format AAAA-MM-JJ (l'ordre du texte est alors celui du temps). Une lecture porte
      « seances » (depuis le 29-10-2026), sinon KeyError.
    ⑤ SORTIE — UNE valeur : la liste triée des dates, sans doublon.
      [rend: 1]
    ⑥ TRAITEMENT — avec une lecture : une copie de ses « seances » (le calendrier officiel de R-110, l'indice publié
      pour le passé, la liste d'Euronext pour l'avenir, bornées aux dates du fichier) ; sans lecture : la réunion des
      dates de TOUTES les valeurs.
    ⑦ UNITÉ — Des jours de bourse, AAAA-MM-JJ.
    ⑧ POURQUOI — La séance est une date de la BOURSE, pas une date propre à une valeur (R-110) : compter l'horizon dans
      les seules lignes d'une valeur fait glisser sa vente à chaque trou (A-950 ; cas K07 de l'épreuve par
      propriétés : vente due le 12-01, partie le 15-01). Ce corps était celui de `TENIR_LES_POSITIONS.calendrier`.
    ⑨ CE QUI CLOCHE — Sans lecture, une séance où AUCUNE valeur n'a de cours manque au calendrier, et une date fausse
      portée par une seule valeur y entre pour toutes (mesuré le 27-09-2026 sur le maître : chaque séance portée par
      39 ou 40 valeurs). Le juge et le teneur sans lecture (calibrage, épreuves, copie des boucles Cowork) en héritent.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève KeyError pour une lecture sans « seances ». Aucun de ses appels ne peut ne pas
      revenir.
      [sort: non]
    """
    if lecture is not None:
        return list(lecture["seances"])
    return sorted({b["date"] for serie in cours.values() for b in serie})


def seance_d_echeance(seances, date_achat, h):
    """Rend la date de la h-ième séance du calendrier APRÈS la séance d'achat, ou None : LE seul calcul de l'échéance.

    ① RÔLE — Dire quel jour tombe l'échéance d'une position à durée chiffrée, en SÉANCES DU CALENDRIER (R-112), pour
      tout le dépôt.
    ② CONTEXTE D'APPEL — `vendre` (le juge, la moulinette, l'étalon de hasard) ; `programmes/TENIR_LES_POSITIONS.py`,
      `echeance` (le soir : `entrer` et `completer_echeances`), depuis le 27-11-2026 (lot L2, A-950).
    ③ ENTRÉE — `seances` : la liste TRIÉE des séances, AAAA-MM-JJ (celle de `calendrier_des_seances`) · `date_achat` :
      la date de la séance d'achat · `h` : l'horizon, un entier > 0 de séances.
    ④ CONDITIONS D'ENTRÉE — `seances` triée sans doublon ; `h` entier > 0 (l'appelant l'a validé) ; `date_achat` au
      format AAAA-MM-JJ.
    ⑤ SORTIE — UNE valeur : la date de l'échéance, ou None si le calendrier ne porte pas encore h séances après
      l'achat.
      [rend: 1]
    ⑥ TRAITEMENT — ① rang de la première séance STRICTEMENT après l'achat (recherche dichotomique) · ② la séance h − 1
      rangs plus loin, si elle existe.
    ⑦ UNITÉ — Des SÉANCES du calendrier, jamais des lignes de cours d'une valeur.
    ⑧ POURQUOI — R-112 (décision de Jean-Luc du 10-10-2026, « Oui, telle quelle ») : « une séance manquante compte
      comme une séance de l'horizon » ; A-950 (défaut trouvé le 20-11-2026 par l'épreuve par propriétés, cas K07 : le
      cours du 10-01 manque, achat le 09-01, horizon 3 → échéance le 12-01, le code comptait 11, 12, 15-01) ; mise en
      conformité demandée par Jean-Luc le 27-11-2026 à 19h27 (A-1099, « 1 »). Sur les 20 ans, 975 séances manquent pour
      Alstom (A-1099).
    ⑨ CE QUI CLOCHE — Une date d'achat absente du calendrier n'est pas refusée : l'échéance se compte depuis la séance
      qui la suit. Le lecteur unique refuse déjà une barre hors calendrier (R-110) ; sans lecture, le calendrier est
      la réunion des dates des cours, qui contient la date d'achat. `vendre` la refuse avant d'appeler ici
      (`calendrier_couvre_la_serie`, D3 de la relecture V1 du lot L2) ; le soir (`TENIR_LES_POSITIONS.echeance`) non.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main ; aucun de ses appels ne peut ne pas revenir.
      [sort: non]
    """
    import bisect
    k = bisect.bisect_right(seances, date_achat) + h - 1
    return seances[k] if k < len(seances) else None


def calendrier_couvre_la_serie(seances, serie, j):
    """Refuse (ValueError) un calendrier qui ne couvre pas la série d'un achat : jamais un horizon retiré en silence.

    ① RÔLE — Garantir à `vendre` que le calendrier sur lequel il compte l'horizon (R-112) couvre la séance d'achat et
      la série jusqu'à sa dernière séance ; sinon l'arrêter avec un message qui dit ce qui manque.
    ② CONTEXTE D'APPEL — `vendre`, à chaque vente à durée chiffrée qui reçoit `seances` (le juge, l'étalon de hasard,
      la moulinette par le juge), juste avant `seance_d_echeance`. Le soir passe une DATE d'échéance, pas de
      calendrier : il n'y passe pas.
    ③ ENTRÉE — `seances` : le calendrier reçu par `vendre` (liste triée AAAA-MM-JJ) · `serie` : la série entière de
      la valeur, triée par date · `j` : le rang de la séance d'achat dans `serie`.
    ④ CONDITIONS D'ENTRÉE — `seances` triée (celle de `calendrier_des_seances`) ; `0 <= j < len(serie)`.
    ⑤ SORTIE — Aucune valeur : rend None quand le calendrier couvre la série, lève sinon.
      [rend: rien]
    ⑥ TRAITEMENT — ① calendrier vide → refus · ② la date de `serie[j]` absente du calendrier (recherche
      dichotomique) → refus · ③ la dernière séance du calendrier avant la dernière date de `serie` → refus.
    ⑦ UNITÉ — Des jours de bourse, AAAA-MM-JJ.
    ⑧ POURQUOI — Défaut D3 de la relecture neuve du lot L2 (V1, 27-11-2026) : `seance_d_echeance` rend None quand le
      calendrier ne porte pas h séances après l'achat, et `vendre` jouait alors la position SANS échéance jusqu'à la
      fin de la série — l'horizon disparaissait sans un mot. Cas réel mesuré par le relecteur sur le témoin du golden :
      DANONE achetée le 04-03-2024, horizon 20 ; calendrier juste → HORIZON le 03-04-2024 ; calendrier vide → stop le
      20-06-2024, 75 séances tenues ; sur les 39 valeurs du témoin, 605 ventes sur 25 072 changeaient. La propriété
      (le calendrier couvre l'achat et la fin de la série), pas une liste de cas : un calendrier vide, tronqué, ou qui
      s'arrête avant l'achat y tombent tous. Le juge rejoue un passé fini : il n'a pas de « plus tard » pour compléter
      une échéance inconnue, contrairement au soir (`TENIR_LES_POSITIONS.completer_echeances`).
    ⑨ CE QUI CLOCHE — Un calendrier auquel il manque une séance ENTRE l'achat et la fin de la série (un trou
      intérieur) n'est pas vu : l'échéance tomberait une séance trop tard. Le lecteur unique refuse déjà une barre hors
      calendrier (R-110), et sans lecture le calendrier est la réunion des dates des cours, qui contient toute date de
      la série. Vérifier chaque date coûterait la longueur de la série à chaque vente.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ou lève ValueError ; aucun de ses appels ne peut ne pas revenir.
      [sort: non]
    """
    import bisect
    d_achat, d_fin = serie[j]["date"], serie[-1]["date"]
    if not seances:
        raise ValueError("vendre : calendrier des séances VIDE — l'horizon ne peut pas se compter (R-112) ; achat du %s"
                         % d_achat)
    k = bisect.bisect_left(seances, d_achat)
    if k >= len(seances) or seances[k] != d_achat:
        raise ValueError("vendre : la séance d'achat du %s n'est pas au calendrier (%s → %s) — l'horizon ne peut pas "
                         "se compter (R-112)" % (d_achat, seances[0], seances[-1]))
    if seances[-1] < d_fin:
        raise ValueError("vendre : le calendrier s'arrête le %s, avant la fin de la série (%s) — l'échéance d'un achat "
                         "du %s serait retirée en silence (R-112)" % (seances[-1], d_fin, d_achat))


def seuils_de_vente(prix_entree, tp, sl):
    """Rend l'objectif et le stop, en euros, d'un achat fait à `prix_entree` : LE seul calcul des deux seuils.

    ① RÔLE — Poser les deux prix de sortie d'une position à partir de son prix d'achat et des seuils de SA
      stratégie, arrondis à cinq décimales, pour tout le dépôt.
    ② CONTEXTE D'APPEL — `vendre` (le juge, l'étalon de hasard, la moulinette, qui passent des fractions) ;
      `programmes/TENIR_LES_POSITIONS.py`, `entrer`, qui écrit ces deux prix dans la position le soir de l'achat.
    ③ ENTRÉE — `prix_entree` : le prix d'achat en euros · `tp`, `sl` : l'objectif et la perte acceptée en
      FRACTIONS positives du prix d'achat (0.04 et 0.025 pour « +4 % » et « −2,5 % ») ; `sl` peut valoir
      `COMMUN.STOP_AUCUN` (« sans stop », depuis le 11-11-2026, A-541), et `tp` une `COMMUN.VenteSurSignal` (depuis le
      25-12-2026, A-645) ou `COMMUN.OBJECTIF_AUCUN` (« sans objectif », depuis le 27-12-2026, A-1666) : rendus tels quels, à la
      place de l'objectif.
    ④ CONDITIONS D'ENTRÉE — Trois nombres ; les seuils sont lus et validés par l'appelant (le juge par
      `seuil_de_la_fiche`, le soir par `reglages_du_registre`, qui l'emprunte au juge).
    ⑤ SORTIE — DEUX valeurs : l'objectif, puis le stop, en euros, chacun arrondi à cinq décimales ; sans stop, le
      stop rendu est `COMMUN.STOP_AUCUN` lui-même.
      [rend: 2]
    ⑥ TRAITEMENT — ⓪ sans stop : rendre l'objectif que pose la ligne commune (appelée avec un stop nul, dont le prix
      est jeté) et la sentinelle · ① objectif = prix × (1 + tp) · ② stop = prix × (1 − sl) · ③ chacun arrondi à cinq
      décimales par l'écriture « %.5f », celle que le programme du soir emploie pour écrire la position.
    ⑦ UNITÉ — Euros en entrée et en sortie ; seuils en FRACTIONS.
    ⑧ POURQUOI — DÉCISION DE JEAN-LUC DU 07-11-2026 À 15H49 (n°311, « 1 ») : « arrondi à 5 décimales partout pour
      comparer le prix à l'objectif et au stop, comme le circuit du soir le fait déjà. Le juge et le radar s'alignent
      sur le soir. » Exemple réel qui l'a motivée : ENGIE achetée le 17-06-2024 à 13,25, objectif brut
      13,780000000000001 ; le plus haut du 21-06 vaut 13,78 ; sans arrondi le juge ne vendait que le 24-06, le soir
      vendait le 21-06. Deux implémentations d'une même chose divergent toujours (R-708) : le calcul vivait dans
      `vendre` (brut), dans `entrer` du soir (arrondi à l'écriture) et dans le radar (brut ; le radar le garde, son
      recalcul restant INDÉPENDANT par décision de Jean-Luc, BACKLOG A-208 ⑤).
    ⑨ CE QUI CLOCHE — « %.5f » arrondit la valeur binaire exacte au plus proche ; une valeur tombant exactement sur
      la moitié du dernier chiffre est arrondie au pair. Le soir faisait de même : les deux restent identiques.
      Sans stop, le programme du soir (`entrer`) écrirait « %.5f » de la sentinelle et tomberait (TypeError) : il ne
      reçoit jamais « sans stop », sa lecture du registre (`seuil_de_la_fiche`) le refuse (garde-fou d'A-645).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main ; s'appelle elle-même une fois, sans stop, avec un stop nombre : l'appel
      revient.
      [sort: non]
    """
    # SANS STOP (A-541, décision de Jean-Luc du 19-10-2026 à 20h22, « ajoutez le sans stop ») : l'objectif se pose
    # par la ligne ci-dessous, la seule (un stop nul ne sert qu'à la traverser) ; le stop reste la sentinelle.
    if sl is _stop_aucun():
        return seuils_de_vente(prix_entree, tp, 0.0)[0], sl
    # LA VENTE SUR SIGNAL (A-645, 25-12-2026) tient la place de l'objectif : elle passe telle quelle, le stop se pose
    # par la ligne commune (appelée avec un objectif nul, dont le prix est jeté).
    # « SANS OBJECTIF » (A-1666, décision de Jean-Luc du 27-12-2026 à 19h00) passe de la même façon.
    if _vente_sur_signal(tp) is not None or tp is _objectif_aucun():
        return tp, seuils_de_vente(prix_entree, 0.0, sl)[1]
    return float("%.5f" % (prix_entree * (1.0 + tp))), float("%.5f" % (prix_entree * (1.0 - sl)))


def prix_de_convention(motif, prix_sortie, objectif, stop):
    """Rend le prix de sortie « de convention » d'une vente : le seuil touché, jamais le prix d'un saut d'ouverture.

    ① RÔLE — Le seul calcul du prix de convention, celui qu'un test sur le passé suppose (R-602).
    ② CONTEXTE D'APPEL — `programmes/TENIR_LES_POSITIONS.py`, `cloturer` (le montant de convention du journal). Le
      radar ne l'appelle pas : son recalcul reste indépendant (BACKLOG A-208 ⑤, décision de Jean-Luc du 14-08-2026).
    ③ ENTRÉE — `motif` : celui que rend `vendre` (`SL_GAP`, `TP_GAP`, `SL`, `TP`, `HORIZON`, `SIGNAL`) · `prix_sortie` : le
      prix réel que rend `vendre` · `objectif`, `stop` : les deux seuils en euros que rend `vendre`.
    ④ CONDITIONS D'ENTRÉE — Le motif est l'un des six.
    ⑤ SORTIE — UNE valeur : le stop pour un motif qui commence par « SL », l'objectif pour un motif qui commence par
      « TP », le prix réel sinon (l'échéance, le signal).
      [rend: 1]
    ⑥ TRAITEMENT — Lire la première lettre du motif.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — Deux prix sont écrits pour chaque sortie (R-602) : le réel tient compte du saut d'ouverture, la
      convention suppose une exécution au seuil exact. Le calcul vivait dans `cloturer` et dans
      `sortie_position` (retirée le 11-11-2026), et le radar en avait une troisième forme qui ne regardait jamais
      l'ouverture : une séance ouverte au-dessus de l'objectif puis passée sous le stop y comptait le stop (A-506).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main ; lève AttributeError si le motif n'est pas un texte.
      [sort: non]
    """
    if motif.startswith("SL"):
        return stop
    if motif.startswith("TP"):
        return objectif
    return prix_sortie


def _du_dividende(dividendes, appliques):
    """Rend les clés du dividende d'une vente : rien sans dividendes demandés, sinon le total par titre et la liste.

    ① RÔLE — Écrire une fois (R-708) ce que chaque sortie de `vendre` ajoute quand R-113 s'applique.
    ② CONTEXTE D'APPEL — `vendre`, à chacun de ses quatre retours chiffrés.
    ③ ENTRÉE — `dividendes` : ce que `vendre` a reçu ·
    `appliques` : les (date, montant par titre) détachés pendant la position.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE
    valeur : {} si `dividendes` vaut None (la vente d'avant, à l'identique), sinon {« dividende » : somme en euros par
    titre, « detachements » : la liste}.
    [rend: 1]
    ⑥ TRAITEMENT — somme.
    ⑦ UNITÉ — euros par titre.
    ⑧ POURQUOI — un
    appelant qui ne demande rien (le soir) garde exactement la sortie d'avant.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    if dividendes is None:
        return {}
    return {"dividende": sum(m for _, m in appliques), "detachements": list(appliques)}


def prix_d_achat_fixe(serie, j, achat, seances=None):
    """Dit à quel prix un ordre d'achat à prix fixé s'exécute à la séance `j`, ou None s'il ne s'exécute pas : LA décision, pour tout le dépôt.

    ① RÔLE — Le seul endroit où se décide un achat à prix fixé (R-708 ; décision de Jean-Luc du 27-12-2026 à 19h48, A-1666).
    ② CONTEXTE D'APPEL — `JUGE_DES_STRATEGIES.jouer_une_entree` ; l'épreuve qui compte les achats sans regarder un gain.
    ③ ENTRÉE — `serie` : les séances de la valeur · `j` : le rang de la séance d'achat · `achat` : un `COMMUN.AchatAPrixFixe` ·
      `seances` : le calendrier de la Bourse, ou None.
    ④ CONDITIONS D'ENTRÉE — `serie[j - 1]` est la séance du SIGNAL ; ses cours et ceux de `serie[j]` sont dans la même unité : c'est la
      même série, corrigée des divisions d'actions, pas des dividendes (R-108).
    ⑤ SORTIE — UNE valeur : un prix, ou None. Clôture 100, 5 % : plus bas 95,01 → None ; ouverture 98, plus bas 94 → 95 ; ouverture 93 → 93.
      [rend: 1]
    ⑥ TRAITEMENT — ① `j` à 0 : pas de séance avant, None · ② la séance de Bourse qui suit le signal n'est pas `serie[j]` (l'action n'a
      pas de cours ce jour-là) : l'ordre a expiré, None · ③ ouverture au prix fixé ou dessous : l'ouverture · ④ plus bas au prix fixé
      ou dessous : le prix fixé · ⑤ sinon None.
    ⑦ UNITÉ — celle de la série (euros par titre).
    ⑧ POURQUOI — Un ordre d'achat à prix maximum s'exécute au mieux : une ouverture plus basse s'obtient au prix d'ouverture.
    ⑨ CE QUI CLOCHE — ① Un plus bas ÉGAL au prix fixé compte comme acheté ; en vrai, il se peut que l'ordre ne passe pas (même
      question qu'A-953 pour l'objectif). ② Le jour d'un détachement de dividende, le cours baisse du montant versé sans que ce soit
      une vraie baisse : l'ordre peut s'exécuter pour cette seule raison (R-305 le déconseille, sans programme). ③ Sans calendrier,
      un trou n'est pas vu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if j < 1:
        return None
    if seances is not None and seance_d_echeance(seances, serie[j - 1]["date"], 1) != serie[j]["date"]:
        return None
    fixe, b = achat.prix(serie[j - 1]["close"]), serie[j]
    if b["open"] <= fixe:
        return b["open"]
    return fixe if b["low"] <= fixe else None


def vendre(serie, j, vente, fin_des_donnees, seances=None, dividendes=None):
    """Dit quand et à quel prix se revend un achat fait à l'ouverture de la séance `j` : LA décision de vente, pour tout le dépôt.

    ① RÔLE — Le seul endroit où se décide une vente : à partir d'un achat à l'ouverture de la séance `j`, rendre le
      jour, le prix et le motif de la revente — objectif, stop, échéance, ou signal. Elle ne chiffre rien : ni frais, ni gain.
    ② CONTEXTE D'APPEL — `programmes/JUGE_DES_STRATEGIES.py`, `jouer_une_entree` (donc `jouer`, l'étalon de hasard,
      le juge à huit critères et la moulinette), fin des données `"vendre"` ; `programmes/TENIR_LES_POSITIONS.py`,
      `cloturer` (le circuit du soir), fin des données `"garder"`, seuils en euros et échéance (date) lus dans la
      position. Depuis le
      11-11-2026 (plan V7, bloc 4) ; avant, le soir gardait sa propre boucle. Le radar (`_c5e10_sortie`) ne l'appelle
      PAS : son recalcul reste indépendant (BACKLOG A-208 ⑤, décision de Jean-Luc du 14-08-2026).
    ③ ENTRÉE — `serie` : la série ENTIÈRE des séances d'une valeur, triée par date, chaque séance avec `date`,
      `open`, `high`, `low`, `close` · `j` : le rang de la séance d'achat dans `serie` · `vente` : un dictionnaire
      qui porte `horizon` et, AU CHOIX, soit `tp` et `sl` (les seuils en FRACTIONS du prix d'achat, 0.04 et 0.025
      pour « +4 % » et « −2,5 % » ; les prix sont alors posés par `seuils_de_vente`), soit `objectif` et `stop` (les
      prix en euros, déjà posés : ceux qu'une position du soir porte depuis son achat). `sl` ou `stop` peut valoir
      `COMMUN.STOP_AUCUN` (« sans stop », depuis le 11-11-2026 : A-541, compléments du 19-10-2026 ; A-645). `tp` peut être
      une `COMMUN.VenteSurSignal` (depuis le 25-12-2026, A-645 : « clôture > MM5 », « clôture = plus haut de 7 »,
      « RSI2 > 65 » ; « clôture < MM200 » depuis le 28-12-2026, A-1659), ou `COMMUN.OBJECTIF_AUCUN` (« sans objectif », depuis le 27-12-2026, A-1666). La vente
      peut porter « prix_d_achat » (A-1666, 27-12-2026), le prix d'un achat à prix fixé, à la place de l'ouverture : permis seulement
      sans objectif chiffré ni stop. Elle porte, AU CHOIX, soit la clé « horizon », l'échéance en SÉANCES DU CALENDRIER après l'achat, un entier > 0, ou
      `COMMUN.HORIZON_AUCUNE` (aucune durée maximale), soit la clé « echeance », la DATE de l'échéance, AAAA-MM-JJ, déjà
      posée par `seance_d_echeance` (le soir la porte dans la position, depuis le 27-11-2026, lot L2) · `seances` : le
      calendrier des séances, liste triée AAAA-MM-JJ (`calendrier_des_seances`), sur lequel se compte `horizon`
      (R-112) ; None : les dates de `serie` elle-même — l'ancien compte en lignes, gardé pour les appelants sans
      calendrier (voir ⑨) · `dividendes` (lot D, 03-12-2026, R-113) : None — aucun dividende appliqué, la vente
      d'avant (le soir) — ou la liste `detachements` de `dividendes_de_la_position` ({« date », « rendement »}, triée) ;
      un détachement après la séance d'achat baisse l'objectif et le stop du montant, à partir de la première séance de
      la série datée de ce jour ou après · `fin_des_donnees` :
      `"vendre"` (le juge rejoue un passé fini : une série qui s'arrête avant l'échéance vend à la dernière clôture)
      ou `"garder"` (le soir vit un présent qui continue : la position reste ouverte).
    ④ CONDITIONS D'ENTRÉE — `0 <= j < len(serie)` ; `vente` porte exactement l'un de `horizon` et `echeance`, et
      exactement l'une des deux paires de seuils ; une `echeance` tombe le jour de l'achat ou après (correctif 10b ;
      voir ⑨).
    ⑤ SORTIE — UNE valeur : None si la position reste ouverte (`"garder"` : l'échéance n'est pas encore dans la
      série, ou il n'y en a pas) ou si l'achat tombe sur la DERNIÈRE séance sans qu'un seuil y soit touché
      (`"vendre"` : aucune séance après lui) ; sinon un dictionnaire de six clés — `pe` (l'ouverture de `serie[j]`, ou le prix d'achat reçu),
      `px` (le prix de vente), `motif` (`SL_GAP`, `TP_GAP`, `SL`, `TP`, `HORIZON` ou `SIGNAL`), `date_sortie`, `objectif` et
      `stop` (les deux seuils en euros, pour le prix de convention ; `stop` vaut `COMMUN.STOP_AUCUN` sans stop, et
      aucun motif `SL…` n'est alors possible ; sur signal, `objectif` vaut plus l'infini, sans objectif la sentinelle `COMMUN.OBJECTIF_AUCUN`, et aucun motif `TP…` n'est possible). AVEC `dividendes` (lot D), DEUX clés de plus : `dividende` (euros PAR
      TITRE, la somme des montants détachés pendant la position, séance de sortie comprise) et `detachements` (la liste
      des (date, montant en euros par titre) appliqués) ; `objectif` et `stop` sont alors ceux EN VIGUEUR à la sortie,
      baissés. UNE ÉCHÉANCE SANS COURS POUR LA VALEUR (un trou, une suspension) vend
      à l'OUVERTURE de la première séance cotée après elle, motif `HORIZON` (R-112 ②). En `"vendre"`, un achat suivi de
      moins de
      `horizon` séances (aucune séance cotée à l'échéance ni après) est vendu à la dernière clôture connue, motif
      `HORIZON` ; SANS horizon (HORIZON_AUCUNE), il
      l'est au même prix mais sous le motif `COMMUN.MOTIF_FIN_DES_DONNEES` (« FIN_DES_DONNEES ») : ce n'est pas une
      vente, c'est la position encore ouverte, que ses lecteurs mettent à part (décision de Jean-Luc du 12-11-2026
      à 09h18).
      [rend: 1]
    ⑥ TRAITEMENT — ① refuser un `fin_des_donnees` inconnu, une vente qui porte à la fois « horizon » et
      « echeance », une paire de seuils ambiguë, un horizon qui n'est ni un entier > 0 ni HORIZON_AUCUNE, une échéance
      illisible ou pas après l'achat, une règle sans objectif, sans stop et sans durée (elle ne vendrait jamais), un calendrier `seances` qui ne couvre pas l'achat et la fin de la série
      (`calendrier_couvre_la_serie` : vide, tronqué, sans la séance d'achat) · ② prix d'achat = ouverture de `serie[j]` (R-601) ; seuils en euros reçus, ou
      posés par `seuils_de_vente` (arrondis à cinq décimales, n°311) ; sans stop, le stop TESTÉ vaut moins l'infini,
      le stop RENDU la sentinelle · ③ date de l'échéance : reçue (`echeance`), ou la `horizon`-ième séance du
      calendrier après l'achat (`seance_d_echeance`), ou aucune (HORIZON_AUCUNE, ou calendrier trop court) · ④ parcourir
      les séances de la série depuis `serie[j]`, séance d'achat comprise (R-608) : une séance APRÈS l'échéance (celle-ci
      n'avait pas de cours) vend à son ouverture, motif `HORIZON` (R-112 ②) ; vente sur signal : une séance dont la
      VEILLE a donné le signal (`_signal_de_vente`) vend à son ouverture, motif `SIGNAL`, avant tout autre test ; sinon `tester_seance`, et vendre à la
      première qui touche un seuil ; la séance DE l'échéance, non touchée, vend à sa clôture, motif `HORIZON` · ⑤ sinon
      (fin des données) : `"garder"` rend None ; `"vendre"` vend à la dernière clôture connue, motif `HORIZON` (durée
      chiffrée) ou `FIN_DES_DONNEES` (durée « aucune », ou signal de vente tombé ce dernier jour), ou rend None s'il n'y a aucune séance après l'achat.
    ⑦ UNITÉ — Seuils en FRACTIONS du prix d'achat, ou en EUROS ; échéance en SÉANCES DU CALENDRIER (R-112) quand
      `seances` est donné, en lignes de la série sinon (voir ⑨) ; prix en EUROS ; dates en texte AAAA-MM-JJ ; `j` est
      un rang compté depuis zéro.
    ⑧ POURQUOI — Deux implémentations d'une même chose divergent toujours (R-708) : la décision « quand vendre » était
      écrite à quatre endroits, qui divergeaient (conception J1 du 07-11-2026, §1.4 : une séance qui ouvre au-dessus
      de l'objectif puis passe sous le stop donnait l'objectif au juge et le stop au radar ; la séance d'achat n'était
      pas surveillée par `sortie_position`). Le lot ①a (07-11-2026) a fait de cette fonction la vente du juge ; le
      bloc 4 du plan V7 (11-11-2026) y fait passer le soir (pas le radar, A-208 ⑤), et retire `sortie_position` (accord de
      Jean-Luc du 08-11-2026 à 17h06, n°351 : « retirer l'ancienne fonction de vente du module des positions […]
      APRÈS qu'un programme a prouvé qu'aucun programme ne l'appelle plus »). `fin_des_donnees` est la seule
      différence voulue entre le juge, qui rejoue un passé fini, et le soir, qui vit un présent qui continue. Les
      seuils en euros existent parce qu'une position du soir FIXE ses prix le soir de l'achat et les écrit : les
      recalculer chaque soir depuis le registre ferait changer de seuils une position ouverte si la fiche changeait.
      La durée « aucune » : plan V6 et V7, bloc 4 ; contrat du lot 0 (09-11-2026) dans `programmes/COMMUN.py`.
      La vente sur signal : décisions de Jean-Luc du 31-10-2026 à 17h24 et du 25-12-2026 à 14h19 (A-645, A-1656) ; ses
      bords (ouverture du lendemain, séance d'achat, dernier jour, trou) : etudes/CONCEPTION_VENTE_SUR_SIGNAL_2026-12-25.md,
      à valider par lui.
      « Sans objectif » : décision de Jean-Luc du 27-12-2026 à 19h00 (A-1666), « la revendre au bout de cinq jours de Bourse,
      celui de l'achat compris, à la clôture, sans objectif de gain ni limite de perte » : la durée, qui existait, fait tout.
      « Sans stop » : décision de Jean-Luc du 19-10-2026 à 20h22 (« et bien sûr, ajoutez le sans stop », A-541), pour
      que la moulinette mesure ce que le stop rapporte ou coûte ; contrat du stop « sans stop » dans `programmes/COMMUN.py`.
    ⑨ CE QUI CLOCHE — Consigné, non corrigé (R-752) : · SANS `seances`, l'échéance se compte encore en LIGNES de la
      série (l'ancien défaut A-950) ; le juge, la moulinette par le juge et le soir passent le calendrier depuis le
      27-11-2026 (lot L2) ; un appelant qui l'omet garde l'ancien compte, sans le dire · UNE ÉCHÉANCE QUI TOMBE SUR
      UN TROU DE DONNÉES (la Bourse a coté, notre fichier n'a pas le cours) est vendue comme une suspension, à
      l'ouverture de la séance cotée suivante : R-112 ② ne parle que de la suspension, et la nature des trous n'est
      pas établie (R-112, « leur nature n'est pas encore établie ») ; R-114 ①, pour l'achat, attendrait le vrai prix —
      à confirmer par Jean-Luc (lot L2, 27-11-2026) ·
      une vente forcée par la FIN DES DONNÉES porte le motif `HORIZON`, comme une vraie échéance (décision 7 de la
      conception J1, non tranchée), pour une stratégie À DURÉE CHIFFRÉE ; depuis le 13-11-2026, une stratégie SANS
      durée maximale y porte `FIN_DES_DONNEES` (décision de Jean-Luc du 12-11-2026 à 09h18, qui ne porte que sur
      elles) · un horizon passé comme booléen est
      refusé, un flottant aussi : seul un entier Python est un nombre de séances · DEUX RÈGLES D'« ÉCHÉANCE ADMISE »
      COEXISTENT (réunion 3, exigence 6 du superviseur de la réunion 2 ; correctif 10b) : ICI, une `echeance` ÉGALE à
      la séance d'achat est admise (vente le jour même) et seule une échéance AVANT l'achat est refusée (« < ») ; le
      SOIR (`TENIR_LES_POSITIONS`, sa propre barrière « _fin <= date d'achat ») refuse l'échéance égale et laisse la
      position ouverte en incident. Voulu : le jour même ne sert qu'à l'étalon de revente (durée 0, A-1081 ③). Le
      refus de l'horizon ENTIER 0 ne vit plus ici mais chez chaque appelant (`jouer_une_entree` traduit h = 0 en
      échéance datée ; `jouer` le refuse par `lire_horizon_ou_aucune`) : un futur appelant qui passerait h = 0 à
      `jouer_une_entree` vendrait le jour même sans lever.
    ⑩ EFFET — Aucun : ne lit ni n'écrit aucun fichier, ne modifie pas `serie`.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (fin des données inconnue, seuils ambigus, horizon refusé,
      calendrier qui ne couvre pas la série),
      KeyError si `vente` manque de sa durée (ni « horizon » ni « echeance ») ou d'un seuil, ou si une séance manque
      d'une clé, IndexError si `j >= len(serie)`. UN `j` NÉGATIF NE LÈVE
      PAS : Python le compte depuis la fin de `serie` ; le ④ l'interdit, rien ne le vérifie ici ; le juge ne passe
      que des rangs >= 1, le soir des rangs trouvés dans la série. Aucun de ses appels ne peut ne pas
      revenir : `tester_seance` ne fait que comparer.
      [sort: non]
    ⑫ DÉFINITIONS —
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, qui rejoue une stratégie sur le passé et la juge.
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par GitHub Actions — collecte, versement, signaux, positions, mesure, surveillance.
      le radar : le programme programmes/audit_ecosysteme.py, lancé chaque soir, qui contrôle l'ensemble du système.
      une séance : une journée de bourse pour une valeur, avec son ouverture, son plus haut, son plus bas, sa clôture et son volume.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
    """
    # R-113 (lot D, 03-12-2026) : le montant d'un détachement = rendement × clôture de la séance qui le précède dans
    # CETTE série (règle du fragment DIV) ; il baisse l'objectif et le stop dès la première séance datée du détachement
    # ou après, et s'ajoute au gain (`dividende`, par titre). Les seuils baissés restent arrondis à cinq décimales (n°311).
    if fin_des_donnees not in ("vendre", "garder"):
        raise ValueError("vendre : fin_des_donnees %r inconnue ; \"vendre\" (le juge) ou \"garder\" (le soir, le "
                         "radar)" % (fin_des_donnees,))
    if "horizon" in vente and "echeance" in vente:
        raise ValueError("vendre : la vente porte soit `horizon`, soit `echeance` (une date), pas les deux")
    aucune = False
    if "echeance" in vente:
        echeance = _date_du_calendrier(vente["echeance"], "échéance de la vente")
        # UNE ÉCHÉANCE DATÉE ÉGALE À LA SÉANCE D'ACHAT EST ADMISE (lot V, 03-12-2026 ; A-1081 ③ : une durée 0 est
        # réellement observée, elle se rejoue à 0) : la position se vend à la clôture du jour d'achat si aucun seuil
        # n'est touché. L'horizon 0, lui, reste refusé plus bas. DÉLÉGUÉ — À REVOIR PAR JEAN-LUC (A-1160 ③).
        if echeance < serie[j]["date"]:
            raise ValueError("vendre : échéance %s avant la séance d'achat du %s" % (echeance, serie[j]["date"]))
    else:
        h = vente["horizon"]
        aucune = h is _horizon_aucune()
        if not aucune and (type(h) is not int or h <= 0):
            raise ValueError("vendre : horizon %r refusé ; un entier de séances > 0, ou HORIZON_AUCUNE" % (h,))
        # L'HORIZON SE COMPTE EN SÉANCES DU CALENDRIER (R-112, A-950, lot L2 du 27-11-2026) : une séance manquante
        # pour la valeur fait quand même avancer l'échéance. Sans calendrier, la h-ième ligne de la série (l'ancien
        # compte, lu en un pas : recopier les dates de la série à chaque vente coûterait sa longueur).
        if aucune:
            echeance = None
        elif seances is not None:
            calendrier_couvre_la_serie(seances, serie, j)
            echeance = seance_d_echeance(seances, serie[j]["date"], h)
        else:
            echeance = serie[j + h]["date"] if j + h < len(serie) else None
    pe = serie[j]["open"]
    en_euros, en_fractions = ("objectif" in vente or "stop" in vente), ("tp" in vente or "sl" in vente)
    # L'ACHAT À PRIX FIXÉ (A-1666, décision de Jean-Luc du 27-12-2026 à 19h48) : le prix est DÉCIDÉ par `prix_d_achat_fixe`, reçu ici.
    if "prix_d_achat" in vente:
        pe = vente["prix_d_achat"]
        if not 0.0 < pe <= serie[j]["open"]:   # un prix maximum n'est jamais payé plus cher que l'ouverture
            raise ValueError("vendre : prix d'achat %r au-dessus de l'ouverture du %s (%r)" % (pe, serie[j]["date"], serie[j]["open"]))
    if en_euros and en_fractions:
        raise ValueError("vendre : seuils ambigus, la vente porte à la fois tp/sl et objectif/stop")
    if en_euros:
        objectif, stop = vente["objectif"], vente["stop"]
    else:
        objectif, stop = seuils_de_vente(pe, vente["tp"], vente["sl"])
    # SANS STOP (A-541, décision de Jean-Luc du 19-10-2026 à 20h22 ; A-645) : la position ne sort que sur l'objectif,
    # l'échéance ou la fin des données. `tester_seance` reste LE test d'une séance (R-708) : elle reçoit un stop à
    # moins l'infini, qu'aucun prix n'atteint (un prix réel est fini ; NaN n'est jamais <= -inf) ; la vente rendue
    # porte la sentinelle, jamais ce nombre (A-541 ⑤ : « sans stop » s'écrit comme tel, jamais comme un grand stop).
    stop_rendu = stop
    if stop is _stop_aucun():
        stop = float("-inf")
    # LA SEANCE D'ACHAT COMPTE (R-608, decision de Jean-Luc du 27-09-2026 a 19h40 ; defaut 4 de A-491) : les
    # seuils se testent des la seance ou l'on achete a l'ouverture. Exemple reel du tableau de reference : Vinci,
    # achete le 07-06-2024 a 113,60, plus bas du jour 110,75 sous la vente forcee 110,76 -> vendu le jour meme.
    # UN PARCOURS PAR RANG, SANS COPIE DE LA SÉRIE : la boucle s'arrête à l'échéance ; seule une vente sans durée
    # parcourt la série jusqu'au bout, comme avant (mesure du lot L2 : une copie `serie[j:]` à chaque vente ralentissait
    # le juge sur les longues séries).
    # LA VENTE SUR SIGNAL (A-645, décision de Jean-Luc du 25-12-2026 à 14h19) tient la place de l'objectif : celui-ci vaut
    # alors plus l'infini, qu'aucun prix n'atteint, comme pour la revente au hasard.
    signal = _vente_sur_signal(objectif)
    if signal is not None:
        objectif = float("inf")
    # « SANS OBJECTIF » (A-1666, décision de Jean-Luc du 27-12-2026 à 19h00) : même infini pour le TEST d'une séance ; la vente
    # rendue porte le mot, jamais ce nombre (A-541 ⑤). Sans stop ni durée non plus, rien ne vendrait : refusé.
    sans_objectif = objectif if objectif is _objectif_aucun() else None
    if sans_objectif is not None:
        if aucune and stop <= 0.0:
            import COMMUN
            raise ValueError("vendre : " + COMMUN.MOTIF_NE_VENDRAIT_JAMAIS)
        objectif = float("inf")
    if "prix_d_achat" in vente and (objectif != float("inf") or stop != float("-inf")):
        import COMMUN
        raise ValueError("vendre : " + COMMUN.MOTIF_PRIX_FIXE_AVEC_SEUIL)
    _a_detacher = [x for x in (dividendes or []) if x["date"] > serie[j]["date"]]
    _appliques = []
    for k in range(j, len(serie)):
        b = serie[k]
        while _a_detacher and _a_detacher[0]["date"] <= b["date"]:
            _x = _a_detacher.pop(0)
            _montant = _x["rendement"] * serie[k - 1]["close"]   # k > j : le détachement est après la séance d'achat
            if not (_montant >= 0.0 and _montant != float("inf")):
                raise ValueError("vendre : montant de dividende %r le %s (rendement %r)" % (_montant, _x["date"],
                                                                                          _x["rendement"]))
            objectif = round(objectif - _montant, 5)
            if stop != float("-inf"):
                stop = round(stop - _montant, 5)
                stop_rendu = stop
            _appliques.append((_x["date"], _montant))
        if signal is not None and k > j and _signal_de_vente(serie, k - 1, signal):
            # LE SIGNAL DE LA VEILLE SE VEND À L'OUVERTURE : la clôture n'est connue qu'après la fermeture. La séance
            # d'achat compte (R-608) ; après un trou, c'est la première ouverture cotée. Avant le stop : l'ouverture est
            # le premier prix de la séance.
            return {"pe": pe, "px": b["open"], "motif": "SIGNAL", "date_sortie": b["date"],
                    "objectif": sans_objectif or objectif, "stop": stop_rendu, **_du_dividende(dividendes, _appliques)}
        if echeance is not None and b["date"] > echeance:
            # L'ÉCHÉANCE N'A PAS DE COURS POUR LA VALEUR (R-112 ② : « la vente se fait à l'ouverture de la reprise ») :
            # la première séance cotée après elle vend à son ouverture, le premier prix possible.
            return {"pe": pe, "px": b["open"], "motif": "HORIZON", "date_sortie": b["date"],
                    "objectif": sans_objectif or objectif, "stop": stop_rendu, **_du_dividende(dividendes, _appliques)}
        r = tester_seance(b, objectif, stop)
        if r:
            return {"pe": pe, "px": r[0], "motif": r[1], "date_sortie": b["date"],
                    "objectif": sans_objectif or objectif, "stop": stop_rendu, **_du_dividende(dividendes, _appliques)}
        if echeance is not None and b["date"] == echeance:
            return {"pe": pe, "px": b["close"], "motif": "HORIZON", "date_sortie": b["date"],
                    "objectif": sans_objectif or objectif, "stop": stop_rendu, **_du_dividende(dividendes, _appliques)}
    # LA SERIE S'ARRETE AVANT L'ECHEANCE (ou il n'y en a pas) : le soir GARDE la position, le juge,
    # qui rejoue un passe fini, la VEND a la derniere cloture (RealTest : « when the data ends before the test does »).
    if fin_des_donnees == "garder" or j + 1 >= len(serie):
        return None
    dernier = serie[-1]
    # SANS DURÉE MAXIMALE, CE N'EST PAS UNE ÉCHÉANCE (décision de Jean-Luc du 12-11-2026 à 09h18, « 1 » : « On les met
    # à part : exclues du total, affichées séparément avec leur nombre et leur gain ou perte du moment ») : le motif
    # le dit, ici et nulle part ailleurs (R-708) ; `resumer` du juge et la moulinette le lisent pour les mettre à part.
    # C'est la marque « NON TERMINÉE » de R-505 v2 (A-1100) : jamais une vente HORIZON au dernier cours.
    # Un signal tombé le DERNIER jour n'a pas d'ouverture où se vendre : non terminée aussi, même avec une durée chiffrée.
    if signal is not None and _signal_de_vente(serie, len(serie) - 1, signal):
        aucune = True
    motif = _motif_fin_des_donnees() if aucune else "HORIZON"
    return {"pe": pe, "px": dernier["close"], "motif": motif, "date_sortie": dernier["date"],
            "objectif": sans_objectif or objectif, "stop": stop_rendu, **_du_dividende(dividendes, _appliques)}

# ══════════════════════════════════════════════════════════════
# CALIBRAGE — reproduire des résultats connus AVANT tout usage (A-550 ④, ÉTUDE 18 A5).
# Témoins indépendants : les montants inscrits au journal des trades, à l'époque, par
# la boucle du soir — +3 694,00 € (convention de BUREAU_VERITAS) et −2 796,25 €
# (UNIBAIL_RODAMCO), courtage seul ; +6 884,75 € (réel de BUREAU_VERITAS), forfait de
# 300 €. Pour la taxe, le témoin est un calcul à la main : 0,4 % × 100 000 € = 400,00 €
# par achat d'une valeur taxée après le 01-04-2025, 0,3 % = 300,00 € avant, 0,00 € pour
# Airbus (non taxée). Si un chiffre ne tombe pas, le module ne doit pas servir.
# Lancer :  python3 MODULE_POSITIONS.py
# ══════════════════════════════════════════════════════════════
def _calibrage():
    """Reproduit des montants connus au centime, ou refuse de laisser utiliser ce module.

    ① RÔLE — **Prouver que le moteur mesure juste, avant tout usage** : la mécanique de
      sortie, chaque régime de frais nommé, et la taxe.
    ② CONTEXTE D APPEL — Le lancement direct de ce fichier. **Personne d autre ne
      l appelle.**
    ③ ENTRÉE — Aucune : les séances et les montants attendus sont écrits dans la
      fonction ; le barème et la liste des valeurs taxées sont lus dans `donnees/`.
    ④ CONDITIONS D ENTRÉE — `donnees/BAREME_FRAIS.csv`, `donnees/VALEURS_TTF.csv` et
      `programmes/JUGE_DES_STRATEGIES.py` existent.
    ⑤ SORTIE — UNE valeur : vrai si tout est reproduit.
      [rend: 1]
    ⑥ TRAITEMENT — ① rejouer deux séances de BUREAU_VERITAS, entrée à 27,28 le
      27-07-2026, et comparer le motif, le prix réel et le prix de convention ·
      ② retrouver les trois montants du journal sous le barème qui les a produits ·
      ③ retrouver la taxe d'un achat de 100 000 € sur quatre cas (valeur taxée avant et
      après le 01-04-2025, valeur non taxée, vente) et le courtage des deux tranches ·
      ④ dire ce que deviennent les deux trades sous le barème réel.
    ⑦ UNITÉ — Prix et résultats en euros · la tolérance est un demi-centime.
    ⑧ POURQUOI — Un instrument qui ne reproduit pas un résultat connu ne mesure rien
      (règle 9bis des préférences de Jean-Luc ; ÉTUDE 18, A5). Les trois montants du
      journal ont été écrits par la boucle du soir avant ce module : ce sont des
      témoins indépendants. Le montant réel de BUREAU_VERITAS (+6 884,75 €) n'est plus
      une « anomalie figée » : il se recalcule au centime sous le barème qui l'a
      produit, le forfait de 300 €.
    ⑨ CE QUI CLOCHE — **Un seul cas de mécanique, un saut à la hausse.** Les autres
      tests de `tester_seance` sont joués par `tests/EPREUVES_DE_L_ORDRE_DES_SORTIES_Mer_30-09-2026.py`,
      pas ici. Les montants de la taxe sont des calculs à la main, pas des témoins vécus :
      aucun trade n'a encore été clos sous le barème réel.
    ⑩ EFFET — **AFFICHE** le détail de chaque comparaison.
    ⑪ TERMINAISON — Rend la main, vrai ou faux ; une erreur de lecture du barème est
      rattrapée et rend faux. **C est l appel du bas du fichier qui en fait un code de
      sortie.**
      [sort: non]
    """
    ok = True

    def comparer(libelle, obtenu, attendu):
        """Compare un résultat du calibrage à son attendu, l affiche, et éteint `ok` s il ne tombe pas.

        ① RÔLE — Le geste élémentaire du calibrage : une comparaison, une ligne à l écran.
        ② CONTEXTE D APPEL — `_calibrage`, une fois par montant ou motif à reproduire, et `leve`,
          qui s en sert pour dire si une erreur attendue est survenue.
        ③ ENTRÉE — `libelle` : ce qui est comparé, en clair · `obtenu` : ce que le module a
          rendu · `attendu` : le témoin.
        ④ CONDITIONS D ENTRÉE — Si `attendu` est un nombre à virgule, `obtenu` doit être un nombre.
        ⑤ SORTIE — Rien : rend None. Son résultat est la variable `ok` de `_calibrage`,
          remise à faux au premier écart.
          [rend: rien]
        ⑥ TRAITEMENT — si `attendu` est un nombre à virgule, l écart doit être de moins d un
          demi-centime ; sinon les deux doivent être égaux · mettre `ok` à faux sinon ·
          afficher ✅ ou ❌, le libellé, l obtenu et l attendu.
        ⑦ UNITÉ — Celle du témoin : des euros pour les montants, la tolérance est 0,005.
        ⑧ POURQUOI — Un instrument qui ne reproduit pas un résultat connu ne mesure rien (voir
          `_calibrage`, ⑧) ; une seule façon de comparer pour tous les cas.
        ⑨ CE QUI CLOCHE — Un attendu écrit comme un ENTIER (0 et non 0.00) serait comparé à
          l égalité stricte, sans tolérance : tous les attendus numériques d aujourd hui sont
          écrits avec une virgule.
        ⑩ EFFET — AFFICHE une ligne ; ÉCRIT la variable `ok` de la fonction englobante.
        ⑪ TERMINAISON — Rend la main ; aucun appel qui puisse ne pas revenir.
          [sort: non]
        """
        nonlocal ok
        m = (abs(obtenu - attendu) < 0.005) if isinstance(attendu, float) else (obtenu == attendu)
        ok = ok and m
        print(f"  {'✅' if m else '❌'} {libelle} : obtenu {obtenu!r} · attendu {attendu!r}")

    seances = [
        # 28/07/2026 — séance sans déclenchement (source : cours du projet)
        {"date": "2026-07-28", "open": 27.30, "high": 27.86, "low": 27.16, "close": 27.82},
        # 29/07/2026 — ouverture au-dessus du TP (28,3712) : TP_GAP
        {"date": "2026-07-29", "open": 29.24, "high": 30.18, "low": 29.00, "close": 29.60},
    ]
    # LA SÉANCE D'ACHAT, qui compte (R-608) : la vraie ligne du fichier maître, `donnees/cours_maitre.csv` l. 5072,
    # « BUREAU_VERITAS,2026-07-27,27.28,27.36,27.07,27.07,977663,google » ; elle ne touche ni l'objectif (28,3712)
    # ni le stop (26,598). Ajoutée le 11-11-2026 : `sortie_position`, retirée, ne regardait pas la séance d'achat.
    seances = [{"date": "2026-07-27", "open": 27.28, "high": 27.36, "low": 27.07, "close": 27.07}] + seances
    try:
        print("── CALIBRAGE BUREAU_VERITAS (mécanique, par `vendre`, garder) ──")
        r = vendre(seances, 0, {"tp": TP_PCT, "sl": SL_PCT, "horizon": HORIZON}, "garder")
        comparer("motif", r["motif"], "TP_GAP")
        comparer("prix_sortie", r["px"], 29.2400)
        comparer("prix_sortie_convention", prix_de_convention(r["motif"], r["px"], r["objectif"], r["stop"]), 28.3712)
        print("── LES TROIS MONTANTS DU JOURNAL, SOUS LEUR BARÈME ──")
        comparer("BUREAU_VERITAS convention, HIST_COURTAGE_SANS_TTF",
                 round(pnl_net(27.28, 28.3712, "BUREAU_VERITAS", "2026-07-27", "2026-07-29",
                               bareme="HIST_COURTAGE_SANS_TTF"), 2), 3694.00)
        comparer("UNIBAIL_RODAMCO stop, HIST_COURTAGE_SANS_TTF",
                 round(pnl_net(103.15, 100.57125, "UNIBAIL_RODAMCO", "2026-08-21", "2026-08-27",
                               bareme="HIST_COURTAGE_SANS_TTF"), 2), -2796.25)
        comparer("BUREAU_VERITAS réel, HIST_FORFAIT_300",
                 round(pnl_net(27.28, 29.24, "BUREAU_VERITAS", "2026-07-27", "2026-07-29",
                               bareme="HIST_FORFAIT_300"), 2), 6884.75)
        print("── LA TAXE ET LE COURTAGE DU BARÈME RÉEL, ACHAT DE 100 000 € ──")
        comparer("taxe, BUREAU_VERITAS le 2026-07-27",
                 round(cout_d_un_ordre("BUREAU_VERITAS", "2026-07-27", "achat", 100000.0)["taxe"], 2), 400.00)
        comparer("taxe, RENAULT le 2025-03-10 (0,3 %)",
                 round(cout_d_un_ordre("RNO", "2025-03-10", "achat", 100000.0)["taxe"], 2), 300.00)
        comparer("taxe, RENAULT le 2025-04-01 (0,4 %)",
                 round(cout_d_un_ordre("RENAULT", "2025-04-01", "achat", 100000.0)["taxe"], 2), 400.00)
        comparer("taxe, AIRBUS le 2026-07-27 (non taxée)",
                 round(cout_d_un_ordre("AIRBUS", "2026-07-27", "achat", 100000.0)["taxe"], 2), 0.00)
        comparer("taxe, BUREAU_VERITAS à la vente",
                 round(cout_d_un_ordre("BUREAU_VERITAS", "2026-07-29", "vente", 100000.0)["taxe"], 2), 0.00)
        comparer("courtage, ordre de 100 000 €",
                 round(cout_d_un_ordre("AIRBUS", "2026-07-27", "achat", 100000.0)["courtage"], 2), 150.00)
        comparer("courtage, ordre de 3 000 €",
                 round(cout_d_un_ordre("AIRBUS", "2026-07-27", "achat", 3000.0)["courtage"], 2), 4.90)
        print("── L'IMPÔT DE BOURSE D'AVANT 2008 (A-1645), ORDRE DE 100 000 € ──")
        # Attendus à la main : 0,003 × 100 000 − 23 = 277,00 € ; en 2008, plus rien.
        comparer("impôt de bourse, achat du 2005-06-15",
                 round(cout_d_un_ordre("RNO", "2005-06-15", "achat", 100000.0)["impot_de_bourse"], 2), 277.00)
        comparer("impôt de bourse, vente du 2005-06-15",
                 round(cout_d_un_ordre("RNO", "2005-06-15", "vente", 100000.0)["impot_de_bourse"], 2), 277.00)
        comparer("impôt de bourse, achat du 2008-01-02",
                 round(cout_d_un_ordre("RNO", "2008-01-02", "achat", 100000.0)["impot_de_bourse"], 2), 0.00)
        print("── L'ALLER-RETOUR DU MÊME JOUR NE PAIE PAS LA TAXE (BOFiP, BOI-TCA-FIN-10-10, § 60) ──")
        # Attendus faits à la main : vente de 100 000 × 29,24 / 27,28 = 107 184,75 € ;
        # courtage 0,15 % = 160,78 € ; achat 150,00 € ; taxe d'achat 400,00 €.
        _q = 100000.0 / 27.28
        comparer("BUREAU_VERITAS acheté et revendu le 2026-07-29 : frais",
                 round(frais_aller_retour(_q, 27.28, 29.24, "BUREAU_VERITAS", "2026-07-29", "2026-07-29")["total"], 2),
                 310.78)
        comparer("le même, taxe exonérée",
                 round(frais_aller_retour(_q, 27.28, 29.24, "BUREAU_VERITAS", "2026-07-29", "2026-07-29")["taxe_exoneree"], 2),
                 400.00)
        comparer("BUREAU_VERITAS acheté le 2026-07-27, revendu le 2026-07-29 : frais",
                 round(frais_aller_retour(_q, 27.28, 29.24, "BUREAU_VERITAS", "2026-07-27", "2026-07-29")["total"], 2),
                 710.78)
        print("── UNE DATE FAUSSE OU UNE LISTE ABSENTE LÈVE, ET DIT POURQUOI ──")
        def leve(libelle, appel, classe, mot):
            """Vérifie qu un appel lève l erreur attendue, en disant sa cause ; le compare par `comparer`.

            ① RÔLE — Éprouver les refus du module : une date fausse ou une liste absente doit
              lever, et le message doit dire pourquoi.
            ② CONTEXTE D APPEL — `_calibrage`, quatre fois : date « 2025-13-45 », date « D030 »,
              première année sans liste, valeur absente de la liste.
            ③ ENTRÉE — `libelle` : le cas, en clair · `appel` : une fonction sans argument qui
              lance l appel à éprouver · `classe` : la classe d erreur attendue · `mot` : un
              mot que le message de l erreur doit contenir.
            ④ CONDITIONS D ENTRÉE — —
            ⑤ SORTIE — Rien : rend None. Son verdict passe par `comparer`, qui éteint `ok`.
              [rend: rien]
            ⑥ TRAITEMENT — lancer `appel` · s il ne lève rien : comparer « aucune erreur » au nom
              de la classe (échec) · s il lève la classe attendue : comparer « cause dite » ou
              « cause non dite » selon que `mot` est dans le message · s il lève une autre
              erreur : comparer son nom à celui de la classe attendue (échec).
            ⑦ UNITÉ — —
            ⑧ POURQUOI — Un refus qui ne dit pas sa cause laisse Jean-Luc sans geste ; un refus
              qui ne lève pas laisserait chiffrer des frais faux.
            ⑨ CE QUI CLOCHE — La cause est cherchée comme une sous-chaîne du message : un mot
              présent par hasard suffit. Une erreur qui n hérite pas d `Exception` (interruption)
              n est pas rattrapée et remonte.
            ⑩ EFFET — Lance `appel` ; affiche par `comparer`.
            ⑪ TERMINAISON — Rend la main ; `appel` peut ne pas revenir s il boucle — les quatre
              appels d aujourd hui sont des lectures de barème et de liste.
              [sort: non]
            """
            try:
                appel()
                comparer(libelle, "aucune erreur", classe.__name__)
            except classe as e:
                comparer(libelle, classe.__name__ + (" (cause dite)" if mot in str(e) else " (cause non dite)"),
                         classe.__name__ + " (cause dite)")
            except Exception as e:
                comparer(libelle, type(e).__name__, classe.__name__)
        leve("date « 2025-13-45 »", lambda: cout_d_un_ordre("AIRBUS", "2025-13-45", "achat", 1000.0),
             ValueError, "calendrier")
        leve("date « D030 »", lambda: cout_d_un_ordre("AIRBUS", "D030", "achat", 1000.0, "HIST_FORFAIT_300"),
             ValueError, "illisible")
        # LA PREMIÈRE ANNÉE SANS LISTE SE LIT AU FICHIER (24-12-2026, A-635 ①) : écrite en dur (2023, puis 2027), elle
        # faisait échouer ce calibrage le jour où la liste de l'année était versée.
        sans = str(max(int(l["annee"]) for l in _lire_un_tableau("VALEURS_TTF.csv", "VALEURS_TTF")) + 1)
        leve(f"année {sans} sans liste", lambda: cout_d_un_ordre("AIRBUS", f"{sans}-06-01", "achat", 1000.0),
             FraisNonChiffrables, sans)
        leve("valeur absente de la liste", lambda: cout_d_un_ordre("XXX", "2026-06-01", "achat", 1000.0),
             FraisNonChiffrables, "XXX")
        print(f"  ℹ sous le barème réel : BUREAU_VERITAS réel "
              f"{pnl_net(27.28, 29.24, 'BUREAU_VERITAS', '2026-07-27', '2026-07-29'):.2f} € · convention "
              f"{pnl_net(27.28, 28.3712, 'BUREAU_VERITAS', '2026-07-27', '2026-07-29'):.2f} € · UNIBAIL_RODAMCO "
              f"{pnl_net(103.15, 100.57125, 'UNIBAIL_RODAMCO', '2026-08-21', '2026-08-27'):.2f} €")
    except Exception as e:
        ok = False
        print(f"  ❌ le calibrage n'a pas pu tourner : {type(e).__name__} : {e}")
    print("CALIBRAGE :", "OK" if ok else "ÉCHEC — NE PAS UTILISER (règle 9bis)")
    return ok


if __name__ == "__main__":
    import sys
    sys.exit(0 if _calibrage() else 1)
