#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le SHARPE DÉGONFLÉ, calcul du contrôle 1 du juge. Simulation uniquement : on mesure des rendements passés, aucun
ordre réel n'est jamais passé.

LE SENS EN TÊTE — R-505 version 2, étape 5 (texte accepté par Jean-Luc le 27-11-2026 à 18h38) : le contrôle 1 du juge
(« la stratégie gagne ») se CALCULE PAR LE SHARPE DÉGONFLÉ, un seul calcul (décision de Jean-Luc du 27-11-2026 à
19h00, « OK pour le 1 », BACKLOG A-1095), au seuil 0,05 SANS division par k : le Sharpe dégonflé compte déjà les
essais (A-1095, correction du 27-11-2026 à 21h19 ; le contrôle 2, jour au hasard, garde 0,05 ÷ k). DEPUIS LE
02-12-2026 À 13h43 (A-1152, « Oui, prends la façon publiée ») : N = le NOMBRE DE GROUPES de versions semblables, comme
chez les auteurs (`sharpe_degonfle_par_groupes`) ; « N = k » (A-1095, A-1137) est remplacé. DEPUIS LE 10-12-2026 À
20h32 (A-1385, « 1 et documente absolument en autoportant ») : V, la variance des Sharpe essayés, n'est plus mesurée
sur les groupes envoyés au juge ; elle vaut 1/(T − 1), la variance du Sharpe sous le pur hasard (Lo 2002), T = nombre
de séances jugées (`variance_des_sharpe_du_hasard`).
Ce module porte la formule, lue dans les articles et calibrée au chiffre près sur leurs résultats publiés ; il ne
décide rien : la grille de `MODULE_JUGEMENT` compare.
Sa sœur, la probabilité de surapprentissage (contrôle 5), vit dans `MODULE_SURAPPRENTISSAGE.py`, à part parce qu'elle
exige numpy et que ce module-ci est atteint par le circuit du soir, qui n'installe pas numpy (épreuve
`tests/EPREUVES_DE_LA_VERSION_DE_PYTHON_Mar_17-11-2026.py`, constat M2 du 27-11-2026).

① RÔLE — Porter, à UN seul endroit (R-708 : deux implémentations d'une même chose divergent toujours), la formule de
  Bailey et López de Prado, « The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and
  Non-Normality », Journal of Portfolio Management 40(5), 2014, p. 94-107.
② CONTEXTE D'APPEL — Au 27-11-2026 : les épreuves `tests/EPREUVES_DU_SHARPE_DEGONFLE_ET_DE_LA_PBO_Ven_27-11-2026.py`
  et le mesureur `MODULE_JUGEMENT.mesurer_le_sharpe_degonfle`. Destiné au juge (étape 5) et au banc des stratégies
  simulées (A-1094), qui compare le Sharpe dégonflé au calcul « gain > 0 à 0,05 ÷ k »
  (`MODULE_JUGEMENT.probabilite_que_le_gain_soit_du_hasard`, gardé appelable). Aucune ligne de commande.
③ ENTRÉE — Voir chaque fonction.
④ CONDITIONS D'ENTRÉE — Python 3.9 et plus, la bibliothèque livrée d'origine seule (`math`, `statistics`).
⑤ SORTIE — Ne rend rien : pose huit fonctions et une constante.
⑥ TRAITEMENT — Définir `moments_des_rendements`, `sharpe_attendu_du_meilleur_hasard`, `sharpe_degonfle`,
  `sharpe_degonfle_d_une_serie`, `sharpe_d_un_groupe`, `variance_des_sharpe_du_hasard` (A-1385, 10-12-2026),
  `raison_contre_les_longueurs_des_series` (A-1385, point du superviseur R-759 : T, qui fait V, est la longueur de
  chaque série) et `sharpe_degonfle_par_groupes` (lot SHARPE, 02-12-2026 : le calcul du contrôle 1 à la façon des auteurs, A-1152).
⑦ UNITÉ — UN RENDEMENT est une FRACTION par séance (0,004 pour +0,4 % du compte sur une séance), la série demandée par
  A-1071 (« la courbe du compte au jour le jour », lot W2b, pas encore fabriquée au 27-11-2026). LE SHARPE de ce module
  est NON ANNUALISÉ : moyenne ÷ écart-type des rendements PAR SÉANCE ; c'est l'unité de la formule (les chiffres
  annualisés de l'article se ramènent à la séance en divisant le Sharpe par √q et sa variance par q, q séances par an).
  Les probabilités sont des fractions entre 0 et 1.
⑧ POURQUOI — L'ancienne fonction `calculer_deflated_sharpe` de `programmes/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.py`
  n'est PAS réutilisée comme instrument de décision, et voici pourquoi (lu dans son code le 27-11-2026) : ① elle ARRONDIT
  sa probabilité au millième (`round(dsr, 3)`), or un arrondi au millième déplace la frontière du seuil 0,05, et les
  seuils 0,05 ÷ k du contrôle 2 descendent sous le millième (0,0005 pour k = 100) ; ② elle rend 0 quand elle refuse
  (moins de deux essais), la même valeur qu'une très mauvaise stratégie (son ⑨ ③) ; ③ elle refuse N = 1, alors que k
  peut valoir 1 (A-1082 : premier vrai passage) ; ④ elle annonce un Sharpe « annualisé » et le
  multiplie par √(nombre d'opérations − 1), deux unités qui ne vont pas ensemble. Elle reste en
  place, inchangée (R-751 ⑩ : rien ne se supprime sans accord) ; l'épreuve E3 confronte l'ancienne à la nouvelle pour
  que leur divergence se voie.
⑨ CE QUI CLOCHE — ① La série d'entrée (A-1071) n'existe pas encore : le mesureur du juge n'a pas d'appelant réel et la
  grille rend le contrôle INCONNU ; c'est voulu (R-505 : un contrôle non calculable empêche la validation). ② LE SHARPE
  DÉGONFLÉ EST CONÇU POUR « LA MEILLEURE PARMI N » ; le juge l'applique à CHAQUE version envoyée (réserve écrite dans la
  loi, étape 5) ; lequel des deux calculs (Sharpe dégonflé ou « gain > 0 ») rejette le moins de bonnes stratégies se
  mesure au banc (A-1094). La barre ne monte qu'UNE fois avec k, par le Sharpe du meilleur hasard SR0 : le seuil est
  0,05, comme l'article compare la probabilité à 0,95 (A-1095, correction du 27-11-2026 à 21h19 ; jusqu'au lot L3-FIX,
  le juge divisait encore 0,05 par k et comptait les essais deux fois).
  ③ Dans `sharpe_degonfle_d_une_serie`, la variance des Sharpe des essais est celle de la liste reçue, choisie par
  l'appelant ; le contrôle 1 du juge (`sharpe_degonfle_par_groupes`) ne l'emploie plus depuis A-1385 : il prend la
  variance théorique du hasard, 1/(T − 1).
⑩ EFFET — Aucun : ne lit ni n'écrit de fichier.
⑪ TERMINAISON — Le chargement rend la main ; aucune fonction ne lit le réseau ni n'attend.
⑫ DÉFINITIONS
  le Sharpe : la moyenne des rendements divisée par leur écart-type, ici par séance
  le Sharpe dégonflé : la probabilité que le vrai Sharpe dépasse le meilleur Sharpe que N essais SANS talent auraient
    produit par chance, compte tenu de la longueur de la série, de son asymétrie et de son aplatissement
  k : les versions réellement envoyées au juge, regroupées par ressemblance, plus les stratégies déjà réellement
    jugées (A-774, A-772, A-1082)
"""

import math
from statistics import NormalDist

# LA CONSTANTE D'EULER-MASCHERONI, γ ≈ 0,5772 : elle vient de la formule du maximum attendu de N tirages normaux (Bailey
# et López de Prado 2014, équation du seuil SR0 ; Bailey et al. 2015, « Online Tools… », équation 3). Une constante
# mathématique, pas un réglage : elle s'écrit ici, comme π.
EULER_MASCHERONI = 0.5772156649015329

_NORMALE = NormalDist()


def moments_des_rendements(rendements):
    """Rend le Sharpe par séance d'une série de rendements, sa longueur, son asymétrie et son aplatissement.

    ① RÔLE — Donner au Sharpe dégonflé les quatre grandeurs qu'il prend de la série jugée : SR, T, γ3, γ4.
    ② CONTEXTE D'APPEL — `sharpe_degonfle_d_une_serie` ; les épreuves.
    ③ ENTRÉE — `rendements` : une suite de nombres, un par séance, dans l'ordre du temps (l'ordre n'entre pas dans le
      calcul).
    ④ CONDITIONS D'ENTRÉE — Au moins deux nombres finis, pas tous égaux.
    ⑤ SORTIE — UNE valeur : un dictionnaire de six clés : `n_observations` (T), `moyenne`, `ecart_type`, `sharpe`,
      `asymetrie` (γ3), `aplatissement` (γ4, BRUT : 3 pour la loi normale).
      [rend: 1]
    ⑥ TRAITEMENT — ① refuser moins de deux nombres, un nombre non fini, un booléen · ② moyenne · ③ moments centrés
      d'ordre 2, 3, 4 (division par T) · ④ écart-type = racine du moment d'ordre 2 ; nul → refuser · ⑤ SR = moyenne ÷
      écart-type ; γ3 = m3 ÷ m2^1,5 ; γ4 = m4 ÷ m2².
    ⑦ UNITÉ — Moyenne et écart-type : FRACTION par séance ; Sharpe, γ3, γ4 : sans unité ; T : nombre de séances.
    ⑧ POURQUOI — L'aplatissement est BRUT parce que la formule de l'article porte (γ4 − 1) ÷ 4 : sous la loi normale
      (γ4 = 3, γ3 = 0) le dénominateur vaut 1 + SR² ÷ 2, la variance connue du Sharpe estimé (Lo, 2002) ; un aplatissement
      « en excès » (0 pour la loi normale) fausserait la correction. Tous les moments divisent par T (et non T − 1),
      pour que les quatre grandeurs soient du même estimateur ; l'écart sur des séries de milliers de séances est
      négligeable (un facteur √(T ÷ (T − 1))).
    ⑨ CE QUI CLOCHE — Le choix « division par T » est un CHOIX TECHNIQUE, non tranché par l'article lu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    x = []
    for v in rendements:
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
            raise ValueError("rendement non numérique ou non fini : %r" % (v,))
        x.append(float(v))
    t = len(x)
    if t < 2:
        raise ValueError("moins de deux rendements (%d) : pas de Sharpe" % t)
    moy = math.fsum(x) / t
    m2 = math.fsum((v - moy) ** 2 for v in x) / t
    if not m2 > 0.0:
        raise ValueError("rendements tous égaux : écart-type nul, Sharpe indéfini")
    m3 = math.fsum((v - moy) ** 3 for v in x) / t
    m4 = math.fsum((v - moy) ** 4 for v in x) / t
    et = math.sqrt(m2)
    return {"n_observations": t, "moyenne": moy, "ecart_type": et, "sharpe": moy / et,
            "asymetrie": m3 / m2 ** 1.5, "aplatissement": m4 / (m2 * m2)}


def sharpe_attendu_du_meilleur_hasard(n_essais, variance_des_sharpe):
    """Rend SR0, le meilleur Sharpe que N essais sans talent produiraient par chance, en moyenne.

    ① RÔLE — La barre du Sharpe dégonflé : plus on essaie de versions, plus le meilleur Sharpe dû à la seule chance
      est haut (A-1095 : « ses entrées : le nombre d'essais et la dispersion des Sharpe des essais »).
    ② CONTEXTE D'APPEL — `sharpe_degonfle` ; les épreuves.
    ③ ENTRÉE — `n_essais` : N, un entier ≥ 1 (k du juge) · `variance_des_sharpe` : V[SR_n], la variance des Sharpe
      NON ANNUALISÉS des essais.
    ④ CONDITIONS D'ENTRÉE — N entier ≥ 1, non booléen ; pour N ≥ 2, V finie et STRICTEMENT positive.
    ⑤ SORTIE — UNE valeur : SR0, un nombre ≥ 0.
      [rend: 1]
    ⑥ TRAITEMENT — ① N = 1 → 0 · ② sinon SR0 = √V × ((1 − γ) × Z⁻¹(1 − 1/N) + γ × Z⁻¹(1 − 1/(N e))), Z⁻¹ la loi
      normale inverse, γ la constante d'Euler-Mascheroni, e le nombre d'Euler.
    ⑦ UNITÉ — SR0 est un Sharpe PAR SÉANCE si V est la variance de Sharpe par séance.
    ⑧ POURQUOI — FORMULE LUE le 27-11-2026 dans Bailey, Borwein, Salehipour, López de Prado et Zhu, « Online Tools for
      Demonstration of Backtest Overfitting » (2015, escholarship.org/content/qt2329p290/qt2329p290.pdf), équation 3,
      qui reprend celle de l'article de 2014 ; et dans le code de l'article de 2014 (« Snippet 1 » :
      `maxZ=(1-emc)*ss.norm.ppf(1-1./numTrials)+emc*ss.norm.ppf(1-1./(numTrials*np.e))`, puis `mu+sigma*maxZ`, mu = 0
      sous l'hypothèse nulle d'un Sharpe nul). N = 1 rend 0 parce qu'avec un seul essai il n'y a pas de sélection :
      le Sharpe dégonflé devient le Sharpe probabiliste de seuil zéro, ce que dit l'article (« a PSR where the rejection
      threshold is adjusted to reflect the multiplicity of trials ») ; la formule elle-même n'existe pas en N = 1
      (Z⁻¹(0) = −∞). Une variance NULLE est refusée : elle ferait disparaître le dégonflage sans un mot (défaut ⑨ ① de
      l'ancienne fonction, mesuré le 19-09-2026).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    if isinstance(n_essais, bool) or not isinstance(n_essais, int) or n_essais < 1:
        raise ValueError("nombre d'essais N = %r : il faut un entier ≥ 1" % (n_essais,))
    if n_essais == 1:
        return 0.0
    v = variance_des_sharpe
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or not v > 0.0:
        raise ValueError("variance des Sharpe des essais = %r : il faut un nombre fini strictement positif" % (v,))
    g = EULER_MASCHERONI
    return math.sqrt(v) * ((1.0 - g) * _NORMALE.inv_cdf(1.0 - 1.0 / n_essais)
                           + g * _NORMALE.inv_cdf(1.0 - 1.0 / (n_essais * math.e)))


def sharpe_degonfle(sharpe, n_essais, variance_des_sharpe, n_observations, asymetrie, aplatissement):
    """Rend le Sharpe dégonflé : la probabilité que le vrai Sharpe dépasse celui du meilleur de N essais sans talent.

    ① RÔLE — Le calcul du contrôle 1 de l'étape 5 de R-505 v2 (A-1095) : il tient compte du nombre d'essais, de la
      longueur des données et de la forme des gains (asymétrie, aplatissement) — les nôtres, coupés par l'objectif et
      le stop, ne suivent pas la loi normale.
    ② CONTEXTE D'APPEL — `sharpe_degonfle_d_une_serie` ; les épreuves (calibrage sur les chiffres publiés).
    ③ ENTRÉE — `sharpe` : SR observé de la version, PAR SÉANCE · `n_essais` : N (= k) · `variance_des_sharpe` : V
      des Sharpe par séance des essais · `n_observations` : T, le nombre de rendements de la série · `asymetrie` : γ3 ·
      `aplatissement` : γ4 BRUT (3 = loi normale).
    ④ CONDITIONS D'ENTRÉE — Nombres finis ; T entier ≥ 2 ; celles de `sharpe_attendu_du_meilleur_hasard`.
    ⑤ SORTIE — UNE valeur : un dictionnaire de quatre clés : `probabilite` (le Sharpe dégonflé, entre 0 et 1, NON
      ARRONDI), `sharpe_du_meilleur_hasard` (SR0), `z` et `nombre_d_essais` (N).
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler les entrées · ② SR0 · ③ D = 1 − γ3 × SR + (γ4 − 1) ÷ 4 × SR² ; D ≤ 0 → refuser ·
      ④ z = (SR − SR0) × √(T − 1) ÷ √D · ⑤ probabilité = Z(z), la loi normale.
    ⑦ UNITÉ — SR, SR0 : Sharpe par séance ; z sans unité ; probabilité : fraction.
    ⑧ POURQUOI — FORMULE LUE le 27-11-2026 (Bailey et al. 2015, équation 2, reprise de l'article de 2014) :
      DSR = Z[(SR − SR0) √(T − 1) ÷ √(1 − γ3 SR + (γ4 − 1)/4 SR²)]. CALIBRÉE au chiffre près sur deux résultats publiés
      (épreuve E1) : l'exemple de l'article (SR annualisé 2,5, N = 100, V annualisée 0,5, T = 1 250, γ3 = −3, γ4 = 10,
      250 séances par an) rend 0,9004 — l'article : « 90 % » ; avec N = 46, 0,9505 — l'article : « 0.9505 » ; et la même
      série supposée normale passe 0,95 jusqu'à N = 88 et non à 89 — l'article : « N = 88 » ; à 252 séances par an, le
      même exemple rend 0,8996723484977763, le chiffre publié par la reproduction de G. Marti (gmarti.gitlab.io,
      30-05-2018). Rien n'est arrondi : un arrondi déplacerait la frontière du seuil du contrôle 1 (0,05).
    ⑨ CE QUI CLOCHE — La probabilité vaut exactement 1,0 en virgule flottante quand z dépasse environ 8,3 : 1 − 1,0 = 0
      passe alors toute barre, ce qui est juste (la vraie valeur est sous 1e-16).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    for nom, v in (("sharpe", sharpe), ("asymetrie", asymetrie), ("aplatissement", aplatissement)):
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
            raise ValueError("%s = %r : il faut un nombre fini" % (nom, v))
    if isinstance(n_observations, bool) or not isinstance(n_observations, int) or n_observations < 2:
        raise ValueError("nombre d'observations T = %r : il faut un entier ≥ 2" % (n_observations,))
    sr0 = sharpe_attendu_du_meilleur_hasard(n_essais, variance_des_sharpe)
    d = 1.0 - asymetrie * sharpe + (aplatissement - 1.0) / 4.0 * sharpe * sharpe
    if not d > 0.0:
        raise ValueError("dénominateur 1 − γ3·SR + (γ4 − 1)/4·SR² = %r ≤ 0 : Sharpe dégonflé indéfini" % (d,))
    z = (sharpe - sr0) * math.sqrt(n_observations - 1) / math.sqrt(d)
    return {"probabilite": _NORMALE.cdf(z), "sharpe_du_meilleur_hasard": sr0, "z": z, "nombre_d_essais": n_essais}


def sharpe_degonfle_d_une_serie(rendements, n_essais, sharpes_des_essais):
    """Rend le Sharpe dégonflé d'une série de rendements quotidiens, avec ses moments et la variance des essais.

    ① RÔLE — L'interface du contrôle 1 : une série (A-1071 : le rendement quotidien du compte de la version, sur les
      30 %), le nombre d'essais k et les Sharpe des essais — et rien d'autre à fournir.
    ② CONTEXTE D'APPEL — `MODULE_JUGEMENT.mesurer_le_sharpe_degonfle` ; le banc (A-1094) ; les épreuves.
    ③ ENTRÉE — `rendements` : la série de la version jugée, une FRACTION par séance · `n_essais` : N = k ·
      `sharpes_des_essais` : les Sharpe PAR SÉANCE des essais comptés dans k, dans la même unité, mesurés sur la même
      période que la série (au moins deux si N ≥ 2 ; ignorés si N = 1).
    ④ CONDITIONS D'ENTRÉE — Celles de `moments_des_rendements` et de `sharpe_degonfle`.
    ⑤ SORTIE — UNE valeur : le dictionnaire de `sharpe_degonfle`, plus les six clés de `moments_des_rendements` et
      `variance_des_sharpe` (None si N = 1).
      [rend: 1]
    ⑥ TRAITEMENT — ① moments · ② V = variance (division par n − 1) des Sharpe des essais si N ≥ 2 · ③ `sharpe_degonfle`.
    ⑦ UNITÉ — Celles de `sharpe_degonfle`.
    ⑧ POURQUOI — La variance des essais se prend AVEC n − 1 : c'est un échantillon de la dispersion des Sharpe, et
      l'estimateur sans biais est le plus prudent des deux (une variance plus grande relève SR0).
    ⑨ CE QUI CLOCHE — Le module ne vérifie pas que les Sharpe des essais ont été mesurés sur la même période ni à la
      même fréquence : c'est la responsabilité de l'appelant, écrite ici.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    m = moments_des_rendements(rendements)
    v = None
    if not (isinstance(n_essais, int) and not isinstance(n_essais, bool) and n_essais == 1):
        s = []
        for x in sharpes_des_essais or ():
            if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x):
                raise ValueError("Sharpe d'un essai non numérique ou non fini : %r" % (x,))
            s.append(float(x))
        if len(s) < 2:
            raise ValueError("%d Sharpe d'essais reçus : il en faut au moins deux pour leur variance" % len(s))
        moy = math.fsum(s) / len(s)
        v = math.fsum((x - moy) ** 2 for x in s) / (len(s) - 1)
    r = sharpe_degonfle(m["sharpe"], n_essais, v, m["n_observations"], m["asymetrie"], m["aplatissement"])
    r.update(m)
    r["variance_des_sharpe"] = v
    return r


def sharpe_d_un_groupe(series_du_groupe):
    """Rend le Sharpe d'ENSEMBLE d'un groupe de versions semblables : le Sharpe de leur rendement agrégé en INVERSE DES VARIANCES.

    ① RÔLE — Donner UN Sharpe par groupe de versions semblables, À TITRE D'INFORMATION et de CONTRÔLE DES SÉRIES
      REÇUES (longueurs égales dans le groupe, nombres finis). Il N'ENTRE PLUS dans V, la variance des Sharpe essayés
      du Sharpe dégonflé : depuis la décision de Jean-Luc du 10-12-2026 à 20h32 (A-1385, voir ⑧), V = 1/(T − 1), la
      valeur théorique du pur hasard, T = nombre de séances jugées (`variance_des_sharpe_du_hasard`). Avant A-1385, ce
      Sharpe était l'entrée de V (R-505 v2, ligne `sharpe_degonfle_ecart_des_essais` : « un Sharpe d'ensemble par
      groupe, puis la variance de ces Sharpe de groupe », décision de Jean-Luc du 29-11-2026 à 12h43, A-1137 ; « comme
      chez les auteurs », A-1152 et A-1156) ; le corps de R-505 v2, figé par son empreinte, le dit encore et sera
      recalé à son installation (R-518, RÈGLES TOUCHÉES).
    ② CONTEXTE D'APPEL — `sharpe_degonfle_par_groupes` (une fois par groupe qui a au moins une série, son rendu va à la
      clé `sharpes_des_groupes`) ; le banc des stratégies simulées (A-1094) ; les épreuves.
    ③ ENTRÉE — `series_du_groupe` : une liste de séries de rendements (une par version du groupe), toutes de même
      longueur, alignées sur les MÊMES séances, une FRACTION par séance.
    ④ CONDITIONS D'ENTRÉE — Au moins une série ; toutes de même longueur ; des nombres finis.
    ⑤ SORTIE — UNE valeur : le Sharpe par séance (moyenne ÷ écart-type avec n − 1) de la série agrégée, ou None si
      les séries ont moins de deux séances, si AUCUNE version n'a d'écart-type non nul, ou si la série agrégée a un
      écart-type nul.
      [rend: 1]
    ⑥ TRAITEMENT — ① pour chaque version, sa variance (n − 1), nulle si toutes ses valeurs sont égales (un arrondi
      de la moyenne ne doit pas fabriquer une variance de 1e-35 et un poids géant) ; poids = 1 ÷ variance, 0 si nulle ·
      ② poids divisés par leur somme (somme 1) · ③ série agrégée : à chaque séance t, somme des poids × rendements, dans
      l'ordre reçu · ④ moyenne m = somme ÷ n · ⑤ variance = somme des (x − m)² ÷ (n − 1) · ⑥ m ÷ √variance.
    ⑦ UNITÉ — Sharpe NON ANNUALISÉ, par séance (⑦ de ce module) ; poids sans unité.
    ⑧ POURQUOI — LES AUTEURS AGRÈGENT CHAQUE GROUPE PAR L'ALLOCATION DE VARIANCE MINIMALE : López de Prado et Lewis,
      « Detection of false investment strategies using unsupervised learning methods », Quantitative Finance 19(9),
      2019, p. 1555-1565 (SSRN 3167017), section 8.2 : « We choose the minimum variance allocation » ; leur annexe A.4
      dit que la matrice de covariance d'un groupe peut être « ill-conditioned and difficult to invert », et en
      approche alors les poids « as is typically done in inverse variance allocations ». Ici, les versions d'un même
      groupe sont presque colinéaires par construction (une demi-position est EXACTEMENT colinéaire à la pleine) : la
      covariance n'est pas inversible, d'où l'inverse des variances. CHOIX DE MÉTHODE tranché par le Chat par
      délégation (A-1160) au lot SHFIX, 02-12-2026, défaut SH-3 de Cowork (RELU de travail-r505-SHARPE, d6de22555) :
      remplace la moyenne SIMPLE des bancs B1 et B2. Pour une version seule, le poids vaut 1 exactement : la série
      agrégée est la série reçue, au bit près (reproduction de B1, où N = 1 n'emploie pas V).
      POURQUOI CE SHARPE NE FAIT PLUS V — DÉCISION DE JEAN-LUC du 10-12-2026 à 20h32, BACKLOG A-1385, ses mots : « 1 et
      documente absolument en autoportant », après la question « Que ferait un expert ? » (20h29). Mesurée sur les 1 à
      3 groupes envoyés au juge, la variance de ces Sharpe de groupe n'existait pas avec moins de deux groupes définis
      (contrôle 1 INCONNU, stratégie NON TRANCHÉE quelle que soit sa qualité ; 12 des 26 versions sans talent jugées
      au banc B2) et s'écrasait quand les versions envoyées se ressemblent (N = 30, corrélation 0,8 : 1,7 % de
      fausses validations). V prend donc la valeur théorique du pur hasard, 1/(T − 1) (Lo, 2002 ; chiffres et limites
      au ⑧ et au ⑨ de `variance_des_sharpe_du_hasard`). Ce Sharpe reste calculé : il refuse des séries mal formées
      avant tout calcul, et il est rendu à l'appelant pour qu'un relecteur voie les groupes.
    ⑨ CE QUI CLOCHE — ① Un écart-type nul rend None, pas une erreur : l'appelant décide (ici, le groupe compte dans N ;
      depuis A-1385, V ne dépend d'aucun Sharpe de groupe, un None ne change donc rien au calcul — voir ⑨ de
      `sharpe_degonfle_par_groupes`). ② Une version d'écart-type
      nul (aucune opération) reçoit le poids 0 : elle n'entre pas dans la série agrégée ; l'allocation de variance
      minimale exacte lui donnerait TOUT le poids (risque nul) et rendrait le Sharpe indéfini — choix technique, dit
      ici. ③ L'inverse des variances est l'APPROCHE des auteurs, pas l'allocation exacte : elle ignore les
      corrélations entre versions du groupe. ④ Les tableaux des bancs B1 et B2 ont été mesurés avec la moyenne simple :
      le tableau B2 est à rejouer (B1 n'a qu'un groupe par idée, N = 1, V non employé : inchangé).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    series = [list(s) for s in series_du_groupe or ()]
    if not series:
        raise ValueError("groupe vide : aucune série")
    t = len(series[0])
    if any(len(s) != t for s in series):
        raise ValueError("séries de longueurs différentes dans un groupe : %s" % sorted({len(s) for s in series}))
    for s in series:
        for x in s:
            if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x):
                raise ValueError("rendement non numérique ou non fini dans un groupe : %r" % (x,))
    if t < 2:
        return None
    poids = []
    for s in series:
        ms = sum(s) / t
        vs = sum((x - ms) ** 2 for x in s) / (t - 1) if max(s) != min(s) else 0.0
        poids.append(1.0 / vs if vs > 0 else 0.0)
    total = sum(poids)
    if not total > 0:
        return None
    poids = [w / total for w in poids]
    moy = [sum(w * s[j] for w, s in zip(poids, series)) for j in range(t)]
    n = len(moy)
    m = sum(moy) / n
    v = sum((x - m) ** 2 for x in moy) / (n - 1)
    return m / math.sqrt(v) if v > 0 else None


def variance_des_sharpe_du_hasard(n_observations):
    """Rend V = 1 ÷ (T − 1) : la variance du Sharpe par séance qu'une série de T séances SANS talent aurait par chance.

    ① RÔLE — Donner au contrôle 1 du juge (`sharpe_degonfle_par_groupes`) la variance V des Sharpe essayés, « le niveau
      de la chance », sans la mesurer sur les quelques groupes de versions envoyés (A-1385).
    ② CONTEXTE D'APPEL — `sharpe_degonfle_par_groupes`, une fois par version jugée, quand il y a au moins deux groupes ;
      les épreuves.
    ③ ENTRÉE — `n_observations` : T, le nombre de séances jugées de la série (ses rendements quotidiens sur les 30 %).
    ④ CONDITIONS D'ENTRÉE — T entier ≥ 2, non booléen.
    ⑤ SORTIE — UNE valeur : V = 1 ÷ (T − 1), un flottant fini strictement positif.
      [rend: 1]
    ⑥ TRAITEMENT — ① refuser un T qui n'est pas un entier ≥ 2 · ② rendre 1.0 ÷ (T − 1).
    ⑦ UNITÉ — Variance d'un Sharpe PAR SÉANCE (l'unité de ce module, ⑦ en tête) ; T : nombre de séances.
    ⑧ POURQUOI — DÉCISION DE JEAN-LUC du 10-12-2026 à 20h32, BACKLOG A-1385, ses mots : « 1 et documente absolument en
      autoportant », après la question « Que ferait un expert ? » (20h29). CE QU'ELLE DIT : dans le contrôle 1 du juge
      (le Sharpe dégonflé publié de Bailey et López de Prado, 2014, A-1156), la variance V des Sharpe essayés —
      l'éparpillement dû à la seule chance — N'EST PLUS MESURÉE sur les 1 à 3 groupes de versions envoyées au juge :
      elle prend la valeur théorique du pur hasard, V = 1/(T − 1), T = nombre de séances jugées (Lo, 2002, « The
      Statistics of Sharpe Ratios », Financial Analysts Journal 58(4) : la variance du Sharpe estimé vaut
      (1 + SR²/2)/(T − 1), qui se réduit à 1/(T − 1) sous l'hypothèse d'un Sharpe nul, celle du « sans talent »). La
      formule, N (le nombre de groupes de versions semblables, compté sur toutes les versions jouées, A-1152 et A-1239)
      et la barre 0,05 NE CHANGENT PAS. EN CLAIR (version donnée à Jean-Luc à 20h23) : pour savoir si une stratégie est
      vraiment bonne, le juge doit savoir combien la chance seule peut faire gagner ; il calculait ce niveau sur 2 ou 3
      essais seulement — trop peu : parfois il n'y arrivait pas et répondait « je ne sais pas » ; les mathématiciens
      l'ont calculé une fois pour toutes ; on prend leur valeur. LE DÉFAUT CORRIGÉ (relevé par 3 des 4 experts neufs de
      la revue A-1094 du 10-12-2026, reproduit par /tmp/c1_repro/repro.py) : ① avec moins de deux groupes ayant une
      série des 30 %, le calcul levait « moins de deux Sharpe de groupe définis… V n'existe pas » → contrôle INCONNU →
      stratégie NON TRANCHÉE quelle que soit sa qualité (cas fabriqué : Sharpe d'environ 2,3 par an, 3 groupes, une
      famille envoyée → INCONNU ; au banc B2, 12 des 26 versions sans talent jugées étaient INCONNU pour cette raison) ;
      ② quand les versions envoyées se ressemblent, la V mesurée s'écrase et la correction disparaît (N = 30,
      corrélation 0,8 : 1,7 % de fausses validations avec la V mesurée, 0,0 % avec la V théorique). LES CHIFFRES DE
      L'OPTION RETENUE (O2, simulation de 1 000 idées par cas, T = 1 336 séances des 30 %, rendements normaux, sans
      frais) : 0 à 0,9 % de fausses validations dans tous les cas mesurés, jamais INCONNU ; un vrai talent (Sharpe 1,0
      par an, une famille envoyée) est reconnu 42 % des fois à N = 3, 18 % à N = 10, 7 % à N = 30. POURQUOI O2 : on ne
      mesure pas le hasard sur 2 ou 3 essais ; la valeur est publiée et d'usage courant ; elle penche vers la prudence.
      LE PRIX : le juge est plus difficile à convaincre quand une stratégie a beaucoup de groupes de versions.
    ⑨ CE QUI CLOCHE — ① L'article de 2014 n'a pas été lu dans son texte (payant) ; ses auteurs prennent V « sur tous les
      essais, dans l'échantillon » : aucune source ne traite le cas du juge (choisir sur 70 %, juger sur 30 %), donc
      aucune option n'est « l'article à la lettre » (limite écrite en A-1385). ② La valeur ignore la forme des gains
      (asymétrie, aplatissement) et le talent réel des essais : c'est la variance SOUS L'HYPOTHÈSE NULLE, voulue.
      ③ Les chiffres de la simulation supposent des rendements normaux, sans frais.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. Aucun appel qui puisse ne pas revenir.
      [sort: non]
    """
    if isinstance(n_observations, bool) or not isinstance(n_observations, int) or n_observations < 2:
        raise ValueError("nombre d'observations T = %r : il faut un entier ≥ 2" % (n_observations,))
    return 1.0 / (n_observations - 1)


def raison_contre_les_longueurs_des_series(rendements, series_par_groupe):
    """Rend la raison de refuser un calcul du contrôle 1 dont les séries de groupe n'ont pas la longueur de la série jugée, ou "".

    ① RÔLE — Vérifier, AVANT le calcul de V, que T — le nombre de séances jugées, compté sur la série de la version
      jugée — est aussi la longueur de CHAQUE série des groupes de versions semblables. Si une longueur diffère, le
      calcul est refusé avec cette raison, qui nomme les longueurs ; jamais un contrôle « INCONNU » sans motif.
    ② CONTEXTE D'APPEL — `sharpe_degonfle_par_groupes`, une fois par calcul, après le refus des groupes partiels et
      avant tout Sharpe de groupe ; les épreuves (E11 de tests/EPREUVES_DU_SHARPE_DEGONFLE_PAR_GROUPES_Mer_02-12-2026.py).
    ③ ENTRÉE — `rendements` : la série de la version jugée, une liste de nombres, un par séance des 30 % ·
      `series_par_groupe` : la liste des groupes, chaque groupe étant la liste des séries de ses versions envoyées
      (un groupe peut être vide : ses versions jouées n'ont pas de série, `membres_sans_serie`).
    ④ CONDITIONS D'ENTRÉE — `rendements` et chaque série ont une longueur (`len`) ; sinon la raison le dit.
    ⑤ SORTIE — UNE valeur : un texte, vide si toutes les longueurs sont égales à celle de la série jugée (ou s'il n'y a
      aucune série de groupe), sinon la raison du refus, qui donne T, les longueurs trouvées et les numéros de groupe
      (à partir de 1).
      [rend: 1]
    ⑥ TRAITEMENT — ① T = len(rendements) ; une série sans longueur → raison · ② pour chaque groupe, numéroté à partir de
      1, et chaque série du groupe : relever sa longueur si elle diffère de T · ③ rien de relevé → "" ; sinon la
      raison.
    ⑦ UNITÉ — Longueurs : nombres de séances.
    ⑧ POURQUOI — DÉCISION DE JEAN-LUC du 10-12-2026 à 20h32, BACKLOG A-1385, ses mots : « 1 et documente absolument en
      autoportant » : au contrôle 1 du juge, V = 1/(T − 1), T = nombre de séances jugées (Lo 2002 ; ⑧ de
      `variance_des_sharpe_du_hasard`). T n'est donc plus une donnée parmi d'autres : il FAIT la barre. Le superviseur
      R-759 qui a jugé A-1385 « DE FOND » (10-12-2026 au soir, rapporté par le Chat) a relevé que rien ne vérifiait
      que la série jugée a la même longueur que les séries des groupes : si elles différaient, V serait calculée sur
      un T, et N et les Sharpe de groupe porteraient sur d'autres séances — le Sharpe dégonflé suppose les mêmes
      séances pour tous les essais (Bailey et López de Prado 2014). Exemple fabriqué (E11a) : série jugée de 12
      séances, un groupe dont une série en a 11 → refus « la série jugée a T = 12 séance(s) ; groupe 2 : 11 ».
      Une fonction NOMMÉE et séparée, pour qu'un sabotage qui la retire se voie (S27) et qu'un sabotage qui prend T
      sur une série de groupe se voie aussi (S28, E11c).
    ⑨ CE QUI CLOCHE — ① Seules les LONGUEURS sont comparées, pas les DATES : deux séries de même longueur sur des
      séances décalées passent (aucune date ne voyage avec les séries ; l'appelant les aligne). ② Un groupe sans aucune
      série (versions jouées non envoyées) n'est pas vérifiable : il passe, ce qui est voulu (V ne dépend d'aucune
      série de groupe).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. Aucun appel qui puisse ne pas revenir.
      [sort: non]
    """
    try:
        t = len(rendements)
    except TypeError:
        return "la série jugée n'a pas de longueur (%s) : T, le nombre de séances jugées, ne se compte pas" % (
            type(rendements).__name__,)
    ecarts = []
    for i, groupe in enumerate(series_par_groupe, 1):
        for s in groupe:
            try:
                n = len(s)
            except TypeError:
                return "groupe %d : une série sans longueur (%s)" % (i, type(s).__name__)
            if n != t:
                ecarts.append("groupe %d : %d" % (i, n))
    if not ecarts:
        return ""
    return ("longueurs des séries différentes : la série jugée a T = %d séance(s) ; %s — V = 1/(T − 1) (A-1385), N et "
            "les Sharpe de groupe doivent porter sur les MÊMES séances" % (t, " ; ".join(ecarts)))


def sharpe_degonfle_par_groupes(rendements, series_par_groupe, *, versions_envoyees, membres_sans_serie=None):
    """Rend le Sharpe dégonflé d'une version : N = nombre de groupes de versions semblables, V = 1/(T − 1) (A-1385).

    ① RÔLE — LE calcul du contrôle 1 de l'étape 5 de R-505 v2, à UN SEUL endroit (R-708), pour le juge
      (`MODULE_JUGEMENT.mesurer_le_sharpe_degonfle_par_groupes`) ET pour le banc des stratégies simulées. Décision de
      Jean-Luc du 02-12-2026 à 13h43 (A-1152, « Oui, prends la façon publiée ») : « le nombre d'essais N est le NOMBRE
      DE GROUPES » de versions semblables ; remplace « N = k » d'A-1137. DEPUIS A-1385 (Jean-Luc, 10-12-2026 à 20h32,
      « 1 et documente absolument en autoportant ») : V, l'éparpillement des Sharpe dû à la seule chance, n'est plus
      mesurée sur les groupes envoyés ; elle vaut 1/(T − 1), T = nombre de séances jugées (Lo 2002 ; voir ⑧ de
      `variance_des_sharpe_du_hasard`). La moitié « V sur les groupes » d'A-1152 est remplacée ; sa moitié « N » reste.
    ② CONTEXTE D'APPEL — Le mesureur du juge ; le banc B2 (son calcul « à la façon des auteurs », qui donne « n_auteurs » ; la colonne « dsr_auteurs », une copie d'A-1239, est retirée depuis A-1395) ; les épreuves.
    ③ ENTRÉE — `rendements` : la série de la version jugée, une FRACTION par séance, sur les séances d'examen ·
      `series_par_groupe` : la liste des groupes de versions semblables envoyées au juge, chaque groupe étant la liste
      des séries de ses versions, alignées sur les MÊMES séances que `rendements` (les groupes viennent de
      `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.grouper_les_versions_semblables`) · `versions_envoyees` (nommé, obligatoire) :
      le NOMBRE de versions envoyées au juge, le même nombre de séries que celui sur lequel k est mesuré
      (`COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.compter_les_essais`, clé `mesure` → `n_versions`) ; au banc, `len(env)`.
      · `membres_sans_serie` (nommé, facultatif ; lot R3B, A-1239) : une liste d'entiers ≥ 0, un par groupe, le nombre
      de ses versions JOUÉES sans série sur les séances jugées (non envoyées) ; None = aucune. Elles comptent dans
      `versions_couvertes` ; `versions_envoyees` est alors le nombre de versions JOUÉES (le nom du paramètre est gardé
      pour les appelants existants).
    ④ CONDITIONS D'ENTRÉE — Au moins un groupe ; les groupes couvrent EXACTEMENT `versions_envoyees` versions ; chaque
      série de groupe a la longueur de `rendements` (T) ; celles de `sharpe_d_un_groupe` et de
      `sharpe_degonfle_d_une_serie`.
    ⑤ SORTIE — UNE valeur : le dictionnaire de `sharpe_degonfle` (dont `probabilite` et `nombre_d_essais` = N = nombre
      de groupes), plus les six clés de `moments_des_rendements`, `variance_des_sharpe` (V = 1/(T − 1), None si N = 1),
      `nombre_de_groupes`, `sharpes_des_groupes` (un par groupe, None possible ; À TITRE D'INFORMATION, ils n'entrent
      plus dans V depuis A-1385), `versions_couvertes` (le nombre total de versions dans les groupes),
      `versions_envoyees` (reçu, égal à `versions_couvertes`) et `methode`.
      [rend: 1]
    ⑥ TRAITEMENT — ⓪ refuser si `versions_envoyees` n'est pas un entier ≥ 1, ou si le total des versions des groupes
      en diffère (groupes partiels ou version comptée deux fois) · ⓪bis refuser, avec la raison de
      `raison_contre_les_longueurs_des_series`, si une série de groupe n'a pas la longueur de la série jugée (A-1385 :
      T fait V ; point du superviseur R-759 du 10-12-2026) · ① un Sharpe d'ensemble par groupe
      (`sharpe_d_un_groupe`), qui contrôle les séries reçues · ② un seul groupe → N = 1, sans V (le calcul devient le
      Sharpe probabiliste de seuil zéro, ⑧ de `sharpe_attendu_du_meilleur_hasard`) · ③ sinon N = nombre de groupes,
      V = `variance_des_sharpe_du_hasard(T)` = 1/(T − 1), T = le nombre de rendements de la série jugée ; AUCUNE
      condition sur le nombre de Sharpe de groupe définis (le refus « moins de deux Sharpe de groupe définis… V n'existe
      pas » a disparu PAR CONSTRUCTION, A-1385) ; `sharpe_degonfle` avec les moments de la série.
    ⑦ UNITÉ — Celles de `sharpe_degonfle`.
    ⑧ POURQUOI — Bailey et López de Prado (2014) prennent N essais supposés indépendants ; López de Prado (2018)
      obtient N d'un découpage en groupes (A-1152). Le banc B1 (02-12-2026) a mesuré que le mélange « V par groupes,
      N = k » rendait le contrôle INCONNU pour 1 433 versions sur 1 439 (A-1152). V = 1/(T − 1) : DÉCISION DE JEAN-LUC
      du 10-12-2026 à 20h32 (A-1385, « 1 et documente absolument en autoportant ») — la variance des Sharpe mesurée sur
      les 1 à 3 groupes envoyés n'existait pas avec moins de deux groupes définis (contrôle INCONNU, stratégie NON
      TRANCHÉE quelle que soit sa qualité ; 12 des 26 versions sans talent jugées au banc B2) et s'écrasait quand les
      versions envoyées se ressemblent (1,7 % de fausses validations à N = 30, corrélation 0,8) ; la valeur théorique
      du pur hasard (Lo 2002) rend 0 à 0,9 % de fausses validations dans tous les cas simulés, jamais INCONNU, au prix
      d'une reconnaissance plus difficile d'un vrai talent quand N est grand (Sharpe 1,0 par an : 42 % à N = 3, 18 % à
      N = 10, 7 % à N = 30). Détail et limites : ⑧ et ⑨ de `variance_des_sharpe_du_hasard`.
      LE REFUS ⓪ (lot SHFIX, défaut SH-2 de Cowork, RELU de travail-r505-SHARPE du 02-12-2026 à 15h01) : la garde D2
      de la grille (« une correction qui couvre moins d'essais que de stratégies jugées corrige moins que promis »)
      confronte à k les `versions_couvertes` ; une liste PARTIELLE de groupes la passait dès qu'elle comptait au moins
      k versions — Cowork : « k=168, N=1 groupe(s), versions couvertes=170 -> PASSE » alors que 2 695 versions étaient
      envoyées. Le calcul exige donc que les groupes couvrent TOUTES les versions envoyées, ni plus ni moins : N et V
      se mesurent alors sur tout ce qui a été essayé, ce que suppose la formule (Bailey et López de Prado 2014 : N est
      le nombre d'essais de la recherche entière). Ce refus ne change ni N ni V d'un calcul complet.
    ⑨ CE QUI CLOCHE — ① Un groupe dont le Sharpe d'ensemble est indéfini (écart-type nul) compte dans N ; depuis
      A-1385 V ne dépend d'aucun groupe, et ce cas ne rend plus le contrôle INCONNU. ② MESURÉ
      LE 02-12-2026 SUR LES RÉSULTATS DU BANC B1, AVEC L'ANCIEN REGROUPEMENT (composantes connexes) : chaque idée y
      forme UN SEUL groupe (toutes les largeurs du filtre, toutes les idées) ; la façon des auteurs y a donc toujours joué N = 1, c'est-à-dire SANS dégonflage — le
      Sharpe probabiliste de seuil zéro. Les comptes d'A-1152 (15 à 21 vraies idées sur 32) ne mesurent donc pas le
      dégonflage par groupes : signalé à Jean-Luc dans la note. ③ Les stratégies DÉJÀ jugées (A-1082) n'entrent dans
      N que si l'appelant les met dans `series_par_groupe` : la loi ne dit pas comment (note de livraison).
      ④ LES GROUPES SONT FORMÉS PAR L'ALGORITHME ONC DES AUTEURS depuis le lot SHFIX (défaut SH-1 de Cowork : l'ancien
      regroupement par composantes connexes réunissait deux familles de proche en proche ; B2 : moins de groupes que
      de familles dans 98 idées sur 236, RELU de travail-r505-B2) — choix de méthode tranché par délégation (A-1160),
      détail au ⑧ de `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.grouper_les_versions_semblables`. ⑤ Le refus ⓪ ne compare que
      des NOMBRES de séries : il ne voit pas une version remplacée par une autre, ni une version comptée deux fois si
      une autre manque ; c'est à l'appelant de passer les groupes de `grouper_les_versions_semblables` sur les MÊMES
      versions que k. ⑥ « N très inférieur à k » passe la garde D2 : c'est ce qu'A-1152 décide (N = nombre de
      groupes) ; un plancher N ≥ k (option (c) de Cowork) contredirait A-1152 et n'est pas retenu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    groupes = [list(g) for g in series_par_groupe or ()]
    # LES MEMBRES SANS SÉRIE SUR LES SÉANCES JUGÉES (lot R3B, 03-12-2026 ; A-1239, Jean-Luc 21h15 : les groupes et N se
    # calculent sur TOUTES les versions jouées par la moulinette, sur les 70 %) : une version jouée mais non envoyée n'a
    # JAMAIS de série des 30 % (on ne regarde pas les 30 % d'une version qu'on ne juge pas) ; elle compte dans son
    # groupe, donc dans N et dans les versions couvertes, sans entrer dans le Sharpe du groupe (rendu pour information).
    # Un groupe qui n'a AUCUN membre avec une série est un groupe sans Sharpe : il compte dans N. V n'en dépend pas :
    # depuis A-1385 (Jean-Luc, 10-12-2026 à 20h32), V = 1/(T − 1), T = séances de la série jugée (⑨ ①).
    sans = [0] * len(groupes) if membres_sans_serie is None else list(membres_sans_serie)
    if len(sans) != len(groupes) or any(isinstance(x, bool) or not isinstance(x, int) or x < 0 for x in sans):
        raise ValueError("membres sans série %r : un entier ≥ 0 par groupe" % (membres_sans_serie,))
    if not groupes or any(not g and not x for g, x in zip(groupes, sans)):
        raise ValueError("il faut au moins un groupe, et aucun groupe vide")
    if isinstance(versions_envoyees, bool) or not isinstance(versions_envoyees, int) or versions_envoyees < 1:
        raise ValueError("versions envoyées = %r : il faut un entier ≥ 1" % (versions_envoyees,))
    couvertes = sum(len(g) for g in groupes) + sum(sans)
    if couvertes != versions_envoyees:
        raise ValueError("les groupes couvrent %d version(s), %d ont été envoyées au juge : groupes partiels ou version "
                         "comptée deux fois, N et V ne porteraient pas sur tous les essais" % (couvertes, versions_envoyees))
    # A-1385, point du superviseur R-759 : T fait V = 1/(T − 1) ; la série jugée et chaque série de groupe ont la même
    # longueur, sinon refus nommé (`raison_contre_les_longueurs_des_series`)
    raison_longueurs = raison_contre_les_longueurs_des_series(rendements, groupes)
    if raison_longueurs:
        raise ValueError(raison_longueurs)
    # Les Sharpe de groupe restent calculés : ils contrôlent les séries reçues (longueurs, nombres finis) et sont rendus
    # à titre d'information ; depuis A-1385 ils N'ENTRENT PLUS dans V.
    sharpes = [sharpe_d_un_groupe(g) if g else None for g in groupes]
    ng = len(groupes)
    if ng == 1:
        r = sharpe_degonfle_d_une_serie(rendements, 1, [])
    else:
        # A-1385 (Jean-Luc, 10-12-2026 à 20h32) : V = 1/(T − 1), la variance du Sharpe sous le pur hasard (Lo, 2002),
        # T = le nombre de séances jugées ; aucune condition sur le nombre de Sharpe de groupe définis.
        m = moments_des_rendements(rendements)
        v = variance_des_sharpe_du_hasard(m["n_observations"])
        r = sharpe_degonfle(m["sharpe"], ng, v, m["n_observations"], m["asymetrie"], m["aplatissement"])
        r.update(m)
        r["variance_des_sharpe"] = v
    r["nombre_de_groupes"] = ng
    r["sharpes_des_groupes"] = sharpes
    r["versions_couvertes"] = couvertes
    r["versions_envoyees"] = versions_envoyees
    r["methode"] = ("groupes : N = nombre de groupes (A-1152), V = 1/(T − 1), la variance du Sharpe sous le pur hasard "
                    "(Lo 2002, A-1385)")
    return r
