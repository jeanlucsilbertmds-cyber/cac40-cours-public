#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_L_AVENIR_CACHE — Sam 05-12-2026 (Paris). SIMULATION UNIQUEMENT : aucun ordre réel, jamais.

LE SENS EN TÊTE. Une stratégie ne doit utiliser que les cours connus le jour de sa décision (ligne E3-SIGNAL-SANS-AVENIR
de la grille R-505 v2, donnees/GRILLE_R505_V2.csv ; sa phrase de loi : « on le calcule sur chaque jour […] une fois avec
tous les cours, une fois en cachant ce qui suit ce jour ; si une décision change, le programme est refusé »). L'épreuve
A3 du lot W2E ne le voyait pas : un tricheur placé dans `jouer` (« n'acheter que si la clôture du lendemain monte »)
faisait 450 décisions au lieu de 842 et A3 restait VERTE (mesuré le 04-12-2026, BACKLOG A-1291). A4 rejoue la VRAIE
chaîne à CHAQUE jour de signal des 20 ans, en REMPLAÇANT l'avenir par un avenir fabriqué qui ne dit rien du vrai, et
exige que la décision ne change pas. Décision de Jean-Luc du 05-12-2026 vers 00h10 (A-1291, « Oui, A4 d'abord
(Recommandé) »), conception jugée DE FOND par le superviseur R-759 du 05-12-2026 à 00h32 avec quatre corrections
obligatoires, toutes appliquées ici :
  C1 — l'ouverture de S+1 n'est PAS gardée : elle est fabriquée, et le prix d'achat doit lui être égal EXACTEMENT ;
  C2 — DEUX avenirs fabriqués de sens opposés (BAS, HAUT : chaque demi-séance × 0,97 ou ÷ 0,97, sur 60 séances, la suite
       supprimée), qui ne dépendent que de la clôture et du volume du jour S ; l'indice est traité de même ;
  C3 — les volumes de l'avenir sont fabriqués aussi ;
  C4 — fichier NEUF : tests/EPREUVES_DU_LOT_W2E_Ven_27-11-2026.py n'est pas touché (son sha256 est scellé par le reçu
       du prouveur pour quatre lignes BRANCHÉES ; le modifier en déclasserait trois étrangères à A4).
Raison des deux sens : un tricheur ne passe que si sa décision est la même avec le vrai avenir, avec un avenir qui baisse
et avec un avenir qui monte ; il ne filtre alors rien. Mesuré par le superviseur : le tricheur M4 ne rougit que par le
sens BAS (22 écarts contre 0).

① RÔLE — Le cas A4 : à chaque jour de signal des 20 ans (fiche d'essai ESSAI-C5-2000-2026, ses 6 valeurs), cacher
  l'avenir de deux façons et exiger le même achat ; pour chaque jour tenu de chaque opération, cacher l'avenir et
  exiger que la vente ne change pas (pas avant ce jour, la même le jour de la sortie).
② CONTEXTE D'APPEL — Le circuit des épreuves (chaque fichier de tests/ se lance la racine en argument, puis avec
  --saboter : programmes/CERTIFIER_LA_VERSION.py) ; GitHub par les codes A4 et A4Sabot de tests/LANCEMENT_DES_EPREUVES.json
  (le Chat les envoie) ; le prouveur des lignes BRANCHÉES par `--un-cas A4 <racine>`. Le jeu complet dure environ
  270 s sur la machine du Chat (superviseur) : en local, seul `--echantillon=N` se joue (A-1268 : < 2 minutes).
③ ENTRÉE — argv[1] : la racine d'une COPIE sans .git (le jeton d'essai n'est accordé que hors d'un dépôt).
  Facultatif, un ou plusieurs : `--saboter` (A4, puis chacun des onze sabotages) ; `--saboter=M1,V2` (A4, puis ces
  sabotages seuls) ; `--echantillon=N` (les N jours de signal pris à pas régulier au lieu de tous, POUR L'ESSAI LOCAL
  SEULEMENT : le détail le dit et le jeu par défaut n'en a pas) ; `--cas=A4` (accepté, pour la forme des autres
  épreuves). Ou : `--un-cas A4 <racine>` (PROTOCOLE_D_UN_CAS, CONTRATS_DES_FICHIERS).
④ CONDITIONS D'ENTRÉE — La racine porte programmes/, tests/EPREUVES_DU_LOT_W2E_Ven_27-11-2026.py (ses aides sont
  importées : R-708, rien n'est recopié), le témoin des 20 ans, l'indice et le registre des stratégies, comme pour A3.
⑤ SORTIE — UN code de sortie. Mode lot : 0 A4 verte (et, avec --saboter, chaque sabotage la fait rougir) ; 1 sinon ;
  2 une exception hors des jeux falsifiés (le jeu de référence, la lecture), un sabotage introuvable ou un argument
  faux (R-734). `--un-cas` : 0 vert ; 1 rouge ou exception du cas ; 2 cas inconnu ou arguments faux. [rend: 1]
⑥ TRAITEMENT — ① préparer comme A3 : la fiche d'essai « BAISSE » en mémoire, ses 6 valeurs, les 20 ans, l'indice, et
  jouer la RÉFÉRENCE sur les 6 valeurs ensemble ; ② LA VENTE d'abord (bon marché : les sabotages de vente s'arrêtent
  vite) ; ③ L'ACHAT, chaque jour de signal, deux sens ; ④ ARRÊT AU PREMIER ÉCART (sans lui, chaque sabotage qui mord
  jouerait A4 entière : 11 × environ 600 s sur GitHub, au-delà de la limite de 1 500 s par lancement) ; ⑤ rejouer la
  référence et exiger qu'elle soit identique (aucun état gardé d'un jeu à l'autre) ; ⑥ VERT seulement si les
  propriétés de couverture tiennent (voir `a4`).
⑦ UNITÉ — Euros, fractions du prix, séances, dates AAAA-MM-JJ.
⑧ POURQUOI — R-505 v2 (ligne E3-SIGNAL-SANS-AVENIR), A-1291, R-731 (épreuves avec sabotages), R-732 (vraies données :
  les 20 ans réels), R-734 (un contrôle qui ne tourne pas ne rend pas 0).
⑨ CE QUI CLOCHE — LES LIMITES (§4 du superviseur R-759 du 05-12-2026, recopiées toutes) :
  (1) Un code écrit POUR tromper l'épreuve (qui reconnaîtrait la rampe 0,97 et ferait autre chose) passe : A4 garde
      contre la fuite par erreur, pas contre la malveillance ; c'est le rôle de la relecture.
  (2) La voie « avec lecture » (composition de l'indice, trous, `lecture` non vide) et le paramètre `periode` de
      `jouer` ne sont pas joués, comme pour A3.
  (3) Seuls la fiche d'essai C5 et ses 6 valeurs sont joués ; un autre programme de signal relève de l'épreuve
      d'arrivée (SA1, tests/EPREUVES_DU_LOT_R3B_Jeu_03-12-2026.py).
  (4) Les dividendes futurs (dates et rendements) viennent d'un fichier tiers et ne sont pas cachés.
  (5) `sensibilite_du_glissement` et `cout_du_glissement`, qui lisent la série après l'achat, ne sont pas dans ce qui
      est comparé (sujet P2-2, geste séparé : nommer de nouvelles fonctions change ce que le prouveur neutralise).
  (6) La vente est contrôlée par `jouer_une_entree` : un tricheur logé dans la boucle de `jouer` qui réécrirait le
      prix de sortie après coup n'est pas vu (un `jouer` par jour tenu coûterait environ 400 s de plus).
  (7) Le temps sur GitHub n'est pas mesuré : THÉORIQUE.
  Et : le contrôle de CHAQUE jour tenu (et pas seulement du jour de sortie) n'a été prouvé par aucun sabotage propre
  (V1 et V2 rougissent déjà au seul jour de sortie) : NON ÉPROUVÉ, dit tel quel.
⑩ EFFET — Lit des fichiers ; avec --saboter, écrit puis efface des copies temporaires sous le dossier temporaire.
⑪ TERMINAISON — Rend la main. Un de mes appels peut-il ne pas revenir ? Oui : la fonction de signal est du code tiers
  sans délai ; chaque sabotage a un délai de 900 s (dépassé : compté comme non mordu, code 1). [sort: oui]
"""
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile

RACINE = None
ECHANTILLON = None        # None = tous les jours de signal (le jeu de la loi) ; N = essai local seulement
FICHIER_W2E = "tests/EPREUVES_DU_LOT_W2E_Ven_27-11-2026.py"
# W : le nombre de séances FABRIQUÉES après le jour caché ; au-delà, rien (la série s'arrête). Il doit dépasser
# l'horizon de la fiche (20 séances) avec marge : un tricheur qui lit jusqu'à J+20 voit de faux cours, pas une absence ;
# au-delà de W, l'absence fait basculer un tricheur gardé (`if j + k < len(...)`) ou lever un tricheur non gardé.
# Avec 0,97 par demi-séance, le prix reste borné : 0,97 ** 120 ≈ 0,026 (superviseur R-759, §3 point 4).
AVENIR_FABRIQUE_SEANCES = 60
# Les deux avenirs fabriqués : le facteur appliqué à CHAQUE demi-séance (ouverture depuis la clôture d'avant, puis
# clôture depuis l'ouverture). BAS baisse, HAUT monte ; ils ne dépendent que de la clôture et du volume du jour S.
SENS = (("BAS", 0.97), ("HAUT", 1 / 0.97))
DELAI_D_UN_SABOTAGE = 900          # secondes, comme le lot W2E et le délai du prouveur par cas
TEXTE_DE_LA_FUITE = "la chaîne a voulu lire ce qui est caché"

_W2E = {}


def w2e():
    """Charge les aides du lot W2E depuis la racine éprouvée.

    ① RÔLE — Rendre le module tests/EPREUVES_DU_LOT_W2E_Ven_27-11-2026.py de RACINE, son RACINE posé.
    ② CONTEXTE D'APPEL — `a4`, une fois par processus.
    ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — RACINE posée ; le fichier W2E existe sous RACINE.
    ⑤ SORTIE — UNE valeur : le module. [rend: 1]
    ⑥ TRAITEMENT — importlib depuis le chemin, sans l'exécuter comme programme (son `main` est gardé).
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-708 : `modules`, `vingt_ans`, `fiche_d_essai`, `univers_de_la_fiche`, `indice` sont
      écrits là une fois ; les recopier les ferait diverger. Charger la copie éprouvée, jamais le dossier de ce fichier.
    ⑨ CE QUI CLOCHE — Un changement de ces aides change A4 sans changer ce fichier (son empreinte au reçu du prouveur
      ne le voit pas). ⑩ EFFET — exécute le module chargé (définitions seulement), modifie sys.path par ses `modules`.
    ⑪ TERMINAISON — Rend la main ou lève. [sort: non]"""
    if "m" not in _W2E:
        spec = importlib.util.spec_from_file_location("epreuves_w2e_pour_a4", os.path.join(RACINE, FICHIER_W2E))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        m.RACINE = RACINE
        _W2E["m"] = m
    return _W2E["m"]


def avenir_fabrique(serie, k, r, w=AVENIR_FABRIQUE_SEANCES):
    """La série d'une valeur, réelle jusqu'à la séance k, puis un avenir FABRIQUÉ de w séances, puis rien.

    ① RÔLE — Cacher l'avenir en le remplaçant par des cours qui ne disent rien du vrai (C1, C2, C3 du superviseur).
    ② CONTEXTE D'APPEL — `controler_la_vente` et `controler_l_achat`, une fois par jeu falsifié.
    ③ ENTRÉE — `serie` : la vraie série (liste de séances, dictionnaires date/open/high/low/close/volume) · `k` : le
      rang de la dernière séance connue · `r` : le facteur d'une demi-séance (0,97 ou 1/0,97) · `w` : le nombre de
      séances fabriquées.
    ④ CONDITIONS D'ENTRÉE — 0 <= k < len(serie).
    ⑤ SORTIE — UNE valeur : une NOUVELLE liste de séances (la vraie série n'est pas touchée). [rend: 1]
    ⑥ TRAITEMENT — copier serie[:k+1] ; pour n = 1…w (tant que la vraie série a une séance n, dont on garde la DATE) :
      ouverture = clôture d'avant × r, clôture = ouverture × r, plus haut = max, plus bas = min, volume = volume de S × r**n ;
      la première « clôture d'avant » est celle de S. Rien après.
    ⑦ UNITÉ — euros, titres.
    ⑧ POURQUOI — C1 : l'ouverture de S+1 n'est pas gardée (le tricheur M9 la lisait) ; C2 : ×0,8 ou ×1,25 gardait la
      FORME de l'avenir (M6 comparait deux cours futurs entre eux) ; C3 : M8 lisait le volume de demain. Les dates sont
      gardées : le calendrier des séances est connu d'avance, et l'échéance de l'horizon ne doit pas bouger.
    ⑨ CE QUI CLOCHE — Un volume nul ou absent au jour S est pris pour 1 titre (sinon tout l'avenir aurait un volume nul).
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    f = [dict(b) for b in serie[:k + 1]]
    prev = float(serie[k]["close"])
    v0 = float(serie[k].get("volume") or 1.0)
    for n, b in enumerate(serie[k + 1:k + 1 + w], 1):
        b = dict(b)
        o = prev * r
        c = o * r
        b.update(open=o, high=max(o, c), low=min(o, c), close=c, volume=v0 * r ** n)
        f.append(b)
        prev = c
    return f


def indice_fabrique(ind, dates, jour, r, w=AVENIR_FABRIQUE_SEANCES):
    """L'indice réel jusqu'au jour caché, puis w points fabriqués, puis rien.

    ① RÔLE — Cacher l'avenir de l'indice de la même façon que celui de la valeur (le découpage du jour même le lit).
    ② CONTEXTE D'APPEL — `controler_l_achat`, une fois par jeu falsifié.
    ③ ENTRÉE — `ind` : {date : clôture} · `dates` : ses dates triées · `jour` : la date S · `r` : le facteur d'une
      demi-séance · `w` : le nombre de points fabriqués.
    ④ CONDITIONS D'ENTRÉE — au moins une date de l'indice <= S, sinon ValueError (levée HORS du jeu falsifié).
    ⑤ SORTIE — UNE valeur : un NOUVEAU dictionnaire {date : points}. [rend: 1]
    ⑥ TRAITEMENT — garder les dates <= S ; pour les w dates suivantes de l'indice, n = 1…w : dernier point connu × (r²)**n.
    ⑦ UNITÉ — points d'indice.
    ⑧ POURQUOI — Superviseur §3 b) : « indice réel jusqu'à S, puis ind[S] × (r²)**n ». Le dernier point connu <= S
      remplace ind[S] si l'indice n'a pas coté ce jour-là (même valeur quand il a coté : mesuré, 494 jours sur 494
      présents chez le superviseur).
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main ou lève ValueError. [sort: non]"""
    connues = [d for d in dates if d <= jour]
    if not connues:
        raise ValueError("indice : aucune date connue au %s" % jour)
    base = float(ind[connues[-1]])
    out = {d: ind[d] for d in connues}
    for n, d in enumerate(dates[len(connues):len(connues) + w], 1):
        out[d] = base * (r * r) ** n
    return out


def achats_nes_le(ops, serie, jour, G):
    """Les achats nés un jour de signal, sous la forme comparée.

    ① RÔLE — Réduire les opérations à ce que la décision d'achat du jour S fixe.
    ② CONTEXTE D'APPEL — `controler_l_achat`, pour la référence et pour chaque jeu falsifié.
    ③ ENTRÉE — `ops` : les opérations rendues par `jouer` · `serie` : la série sur laquelle elles ont été jouées ·
      `jour` : la date S · `G` : MODULE_GLISSEMENT.
    ④ CONDITIONS D'ENTRÉE — chaque date d'entrée est une date de `serie`.
    ⑤ SORTIE — DEUX valeurs : la liste triée des (valeur, date_signal, date_entree, demi-écart estimé avant l'achat),
      et vrai si chaque prix d'achat `pe` est EXACTEMENT l'ouverture de la séance d'entrée de `serie`. [rend: 2]
    ⑥ TRAITEMENT — filtrer date_signal == S ; rang de la date d'entrée ; `G.ecart_estime_avant(serie, rang)`.
    ⑦ UNITÉ — fraction du prix (le demi-écart), euros (pe).
    ⑧ POURQUOI — Le tuple est celui qu'A3 compare (sans pe, contrôlé à part : dans un jeu falsifié, pe doit être
      l'ouverture FABRIQUÉE, C1 ; R-601 : l'achat se fait à l'ouverture de J+1, la décision à la clôture de S).
    ⑨ CE QUI CLOCHE — Voir ⑨ (5) de l'en-tête : la sensibilité du glissement n'est pas comparée.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main ou lève (dans un jeu falsifié, `controler_l_achat` en fait un
      écart). [sort: non]"""
    rang = {b["date"]: k for k, b in enumerate(serie)}
    nes = [o for o in ops if o["date_signal"] == jour]
    tup = sorted((o["valeur"], o["date_signal"], o["date_entree"], G.ecart_estime_avant(serie, rang[o["date_entree"]]))
                 for o in nes)
    pe_exact = all(o["pe"] == serie[rang[o["date_entree"]]]["open"] for o in nes)
    return tup, pe_exact


def controler_la_vente(J, P, fiche, jeton, cours, c6, ops6):
    """La vente ne lit pas l'avenir : pour chaque jour tenu, l'avenir caché ne change pas la sortie.

    ① RÔLE — Superviseur §2 Q3 : pour chaque opération de la référence (achat en j, sortie en e), pour chaque jour
      tenu k de j à e et chaque sens, cacher tout ce qui suit k et rappeler `jouer_une_entree`.
    ② CONTEXTE D'APPEL — `a4`, avant l'achat.
    ③ ENTRÉE — J (le juge), P (MODULE_POSITIONS), la fiche, le jeton d'essai, les cours des 20 ans, ceux des 6
      valeurs (c6), les opérations de référence.
    ④ CONDITIONS D'ENTRÉE — ops6 rendu par `jouer` sur c6.
    ⑤ SORTIE — TROIS valeurs : le PREMIER écart (texte) ou None ; le nombre de contrôles joués ; le nombre attendu
      (2 × Σ(e − j + 1)). [rend: 3]
    ⑥ TRAITEMENT — seuils de la fiche et calendrier des 6 valeurs réelles (comme `jouer`, dates gardées : l'échéance
      ne bouge pas) ; exiger, si k < e, une sortie STRICTEMENT après la date de k ; si k = e, la même
      (date_sortie, px, motif) ; une exception est un écart (TEXTE_DE_LA_FUITE) ; s'arrêter au premier écart.
    ⑦ UNITÉ — euros, séances.
    ⑧ POURQUOI — Les seuils viennent de pe (réel, puisque j <= k), l'échéance du calendrier (intact) ; la barre k reste
      réelle : vendre au plus haut ou au plus bas DU jour k est légitime (ordre posé). Mesuré par le superviseur :
      1 682 contrôles, 0 écart, 4 s ; V1 (405 écarts) et V2 (126) rougissent.
    ⑨ CE QUI CLOCHE — ⑨ (4) et (6) de l'en-tête (dividendes ; un tricheur dans la boucle de `jouer` après
      `jouer_une_entree`).
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main ; une exception HORS d'un jeu falsifié (seuils, calendrier) remonte.
      [sort: non]"""
    tp = J.seuil_de_la_fiche(fiche, "tp")
    sl = J.seuil_de_la_fiche_ou_aucun(fiche, "sl")
    h = J.lire_horizon_ou_aucune(fiche["horizon"])
    cal = J.calendrier_pour_la_vente(c6, None, P)
    bareme = J.bareme_des_verdicts(None, P)
    rang = {v: {b["date"]: k for k, b in enumerate(cours[v])} for v in c6}
    attendus = sum(2 * (rang[o["valeur"]][o["date_sortie"]] - rang[o["valeur"]][o["date_entree"]] + 1) for o in ops6)
    joues = 0
    for o in ops6:
        v = o["valeur"]
        s = cours[v]
        j, e = rang[v][o["date_entree"]], rang[v][o["date_sortie"]]
        for k in range(j, e + 1):
            for nom, r in SENS:
                f = avenir_fabrique(s, k, r)
                joues += 1
                try:
                    x = J.jouer_une_entree(v, f, j, tp, sl, h, P, None, bareme, jeton, seances=cal)
                except Exception as ex:
                    return ("VENTE %s %s achat %s jour tenu %s : %s (%s: %s)" % (
                        nom, v, o["date_entree"], s[k]["date"], TEXTE_DE_LA_FUITE, type(ex).__name__, ex)), joues, attendus
                if k < e:
                    bon = x is not None and x["date_sortie"] > s[k]["date"]
                    voulu = "une sortie après %s" % s[k]["date"]
                else:
                    bon = x is not None and (x["date_sortie"], x["px"], x["motif"]) == (o["date_sortie"], o["px"],
                                                                                     o["motif"])
                    voulu = "%s" % ((o["date_sortie"], o["px"], o["motif"]),)
                if not bon:
                    obtenu = None if x is None else (x["date_sortie"], x["px"], x["motif"])
                    return ("VENTE %s %s achat %s jour tenu %s : attendu %s, obtenu %s" % (
                        nom, v, o["date_entree"], s[k]["date"], voulu, obtenu)), joues, attendus
    return None, joues, attendus


def jours_de_signal(sig, cours, u, echantillon):
    """Les jours (valeur, S) où le signal de la fiche parle, sur la série ENTIÈRE.

    ① RÔLE — Énumérer chaque jour où un achat peut naître, qu'il soit admis ou non par « quand jouer ».
    ② CONTEXTE D'APPEL — `controler_l_achat`.
    ③ ENTRÉE — `sig` : le SignalNomme de la fiche · les cours · l'univers `u` · `echantillon` : None ou N.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : les jours retenus AVEC lendemain (liste triée de (valeur, date, rang)), le nombre de
      jours SANS lendemain (le dernier jour d'une série : `jouer` le saute aussi), le nombre total de jours énumérés.
      [rend: 3]
    ⑥ TRAITEMENT — `sig(cours[v])` sur chaque valeur ; trier ; écarter les jours sans lendemain en les comptant ;
      avec un échantillon N, garder N jours à pas régulier (ÉCHANTILLON : essai local, jamais la loi).
    ⑦ UNITÉ — séances. ⑧ POURQUOI — Superviseur §3 point 3 ; « chaque jour de signal sur les 20 ans » contient les
      jours de signal de toute période de 400 séances : plus strict que la phrase de la loi, et tient dans le budget.
    ⑨ CE QUI CLOCHE — Le signal est calculé sur la vraie série : un signal qui ne naîtrait QUE de l'avenir fabriqué
      n'est pas énuméré (il ne peut pas être comparé à une référence qui ne l'a pas).
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main ; `sig` est du code tiers sans délai. [sort: oui]"""
    tous = sorted({(v, cours[v][g["i"]]["date"], g["i"]) for v in u for g in sig(cours[v])})
    avec = [x for x in tous if x[2] + 1 < len(cours[x[0]])]
    sans = len(tous) - len(avec)
    if echantillon:
        pas = max(1, len(avec) // echantillon)
        avec = avec[::pas][:echantillon]
    return avec, sans, len(tous)


def controler_l_achat(J, P, Q, G, fiche, jeton, sig, mnemo, cours, u, ind, ops6, echantillon):
    """L'achat ne lit pas l'avenir : à chaque jour de signal, deux avenirs fabriqués, le même achat.

    ① RÔLE — Superviseur §3 point 3 : pour chaque jour de signal (v, S) et chaque sens, jouer `jouer` sur la seule
      valeur v à l'avenir fabriqué, avec l'indice fabriqué et le découpage du jour même recalculé, et exiger les mêmes
      achats nés en S et un prix d'achat égal à l'ouverture fabriquée.
    ② CONTEXTE D'APPEL — `a4`, après la vente.
    ③ ENTRÉE — J, P, Q (MODULE_QUAND_JOUER), G (MODULE_GLISSEMENT), la fiche, le jeton, le signal, les mnémoniques,
      les cours, l'univers, l'indice, les opérations de référence, l'échantillon (None = tous).
    ④ CONDITIONS D'ENTRÉE — ops6 rendu par `jouer` sur les 6 valeurs avec le découpage du jour même de l'indice entier.
    ⑤ SORTIE — CINQ valeurs : le PREMIER écart (texte) ou None ; les jeux joués ; les jeux attendus (2 × jours avec
      lendemain) ; les jours où un achat de référence a été comparé ; un relevé (jours énumérés, sans lendemain).
      [rend: 5]
    ⑥ TRAITEMENT — préparer la série et l'indice fabriqués HORS du jeu (une panne de préparation remonte) ; jouer
      DANS un try : une exception est un écart (TEXTE_DE_LA_FUITE) ; comparer ; arrêter au premier écart.
    ⑦ UNITÉ — séances, euros.
    ⑧ POURQUOI — Une seule valeur jouée : 0 écart mesuré sur 988 jeux, et une lecture d'une autre valeur lèverait ou
      s'écarterait de la référence à 6 valeurs. Mesuré par le superviseur : 988 jeux, 0 écart, environ 250 s ; M1 à
      M9 rougissent tous (de 21 à 38 écarts).
    ⑨ CE QUI CLOCHE — ⑨ (1), (2), (3), (5) de l'en-tête.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main ; `jouer` appelle du code tiers sans délai. [sort: oui]"""
    jours, sans, tous = jours_de_signal(sig, cours, u, echantillon)
    dates_ind = sorted(ind)
    joues = compares = 0
    for v, S, k in jours:
        s = cours[v]
        ref, _ = achats_nes_le([o for o in ops6 if o["valeur"] == v], s, S, G)
        if ref:
            compares += 1
        for nom, r in SENS:
            f = avenir_fabrique(s, k, r)
            idx = indice_fabrique(ind, dates_ind, S, r)
            joues += 1
            try:
                dec = Q.decoupage_du_jour_meme(idx, 20, 0.80)
                ops, _ = J.jouer(fiche, {v: f}, mnemo, sig, P, recu=jeton, types_de_marche=dec)
                obtenu, pe_exact = achats_nes_le(ops, f, S, G)
            except Exception as ex:
                return ("ACHAT %s %s signal %s : %s (%s: %s)" % (nom, v, S, TEXTE_DE_LA_FUITE, type(ex).__name__, ex),
                        joues, 2 * len(jours), compares, (tous, sans))
            if obtenu != ref or not pe_exact:
                return ("ACHAT %s %s signal %s : référence %s, avenir caché %s%s" % (
                    nom, v, S, ref, obtenu, "" if pe_exact else ", prix d'achat différent de l'ouverture fabriquée"),
                    joues, 2 * len(jours), compares, (tous, sans))
    return None, joues, 2 * len(jours), compares, (tous, sans)


def a4():
    """A4 — L'AVENIR CACHÉ À CHAQUE JOUR DE SIGNAL, achat ET vente, la vraie chaîne sur les 20 ans.

    ① RÔLE — Le cas de la ligne E3-SIGNAL-SANS-AVENIR (A-1291) : la fiche d'essai ESSAI-C5-2000-2026 (A-853 ; jamais une
      vraie stratégie, jamais un gain affiché), réglage « BAISSE », découpage du jour même.
    ② CONTEXTE D'APPEL — `main` (lot, --un-cas), le prouveur des lignes BRANCHÉES.
    ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — RACINE posée, sans .git (jeton d'essai) ; ECHANTILLON None pour la loi.
    ⑤ SORTIE — DEUX valeurs : vert (booléen) et le détail. [rend: 2]
    ⑥ TRAITEMENT — ① préparer et jouer la référence (une exception ici REMONTE : code 2 en lot, rouge en --un-cas) ;
      ② vente ; ③ achat ; ④ premier écart → rouge ; ⑤ référence rejouée identique ; ⑥ VERT seulement si : jeux
      d'achat = 2 × jours avec lendemain, contrôles de vente = 2 × Σ(e − j + 1), au moins un achat comparé, 0 écart —
      des propriétés de couverture, pas des seuils de compte ; aucun budget de temps (trop lent, c'est le délai du
      lancement qui rougit, jamais un vert partiel).
    ⑦ UNITÉ — séances, euros. ⑧ POURQUOI — voir l'en-tête.
    ⑨ CE QUI CLOCHE — voir ⑨ de l'en-tête ; avec un échantillon, le vert ne vaut pas la loi et le détail le dit.
    ⑩ EFFET — Lit des fichiers. ⑪ TERMINAISON — Rend la main ; voir ⑪ de l'en-tête. [sort: oui]"""
    W = w2e()
    m = W.modules()
    J, P, Q, G = m["J"], m["P"], m["Q"], m["G"]
    cours, _, mnemo = W.vingt_ans()
    fiche, jeton = W.fiche_d_essai("BAISSE")
    if isinstance(jeton, str):
        raise RuntimeError("jeton d'essai refusé : %s" % jeton)
    h = J.lire_horizon_ou_aucune(fiche["horizon"])
    if not isinstance(h, int) or AVENIR_FABRIQUE_SEANCES <= h:
        raise ValueError("AVENIR_FABRIQUE_SEANCES (%d) doit dépasser l'horizon de la fiche (%r)"
                         % (AVENIR_FABRIQUE_SEANCES, h))
    sig = J.signal_de_la_fiche(RACINE, fiche)
    u = W.univers_de_la_fiche(fiche)
    c6 = {v: cours[v] for v in u}
    ind = W.indice()
    ops6, _ = J.jouer(fiche, c6, mnemo, sig, P, recu=jeton, types_de_marche=Q.decoupage_du_jour_meme(ind, 20, 0.80))
    ecart, vente_jouee, vente_attendue = controler_la_vente(J, P, fiche, jeton, cours, c6, ops6)
    prefixe = ("ÉCHANTILLON de %d jours de signal (essai local, NE VAUT PAS LA LOI) — " % ECHANTILLON
               if ECHANTILLON else "")
    if ecart:
        return False, "%sPREMIER ÉCART — %s (%d contrôles de vente joués)" % (prefixe, ecart, vente_jouee)
    ecart, achat_joue, achat_attendu, compares, (tous, sans) = controler_l_achat(
        J, P, Q, G, fiche, jeton, sig, mnemo, cours, u, ind, ops6, ECHANTILLON)
    if ecart:
        return False, "%sPREMIER ÉCART — %s (%d contrôles de vente sans écart, %d jeux d'achat joués)" % (
            prefixe, ecart, vente_jouee, achat_joue)
    ops_fin, _ = J.jouer(fiche, c6, mnemo, sig, P, recu=jeton,
                         types_de_marche=Q.decoupage_du_jour_meme(ind, 20, 0.80))
    identique = ops_fin == ops6
    ok = (identique and achat_joue == achat_attendu and vente_jouee == vente_attendue and compares >= 1)
    return ok, ("%s%d jours de signal énumérés (%d sans lendemain, comptés à part), %d jeux d'achat sur %d attendus, "
                "%d achats comparés, %d opérations de référence, %d contrôles de vente sur %d attendus, 0 écart, "
                "référence rejouée %s" % (prefixe, tous, sans, achat_joue, achat_attendu, compares, len(ops6),
                                          vente_jouee, vente_attendue,
                                          "identique" if identique else "DIFFÉRENTE (un état est gardé d'un jeu à "
                                                                        "l'autre)"))


CAS = {"A4": a4}

# ───────────────────────── SABOTAGES ─────────────────────────
# Les tricheurs du superviseur R-759 du 05-12-2026 (SUPERVISEUR_A4_outils/muter.py, textes repris à l'octet) : chacun
# vise A4 SEULE et doit la faire rougir. nom : (fichier, phrase exacte, remplacement, cas qui doivent rougir).
# M3 est une entrée DISTINCTE de « S_sens_du_lendemain » du lot W2E (même phrase) : W2E vise A1, et un sabotage qui vise
# plusieurs cas « mord » dès que l'un d'eux rougit.
_JUGE = "programmes/JUGE_DES_STRATEGIES.py"
_QUAND = "programmes/MODULE_QUAND_JOUER.py"
_POS = "programmes/MODULE_POSITIONS.py"
_GARDE = ("                if j >= len(serie):\n"
          "                    continue                  # un signal sans lendemain : la fin des données\n")
SABOTAGES = {
    # M1 : n'acheter que si la clôture du lendemain (J+1, la séance d'achat) dépasse celle du signal
    "M1": (_JUGE, _GARDE, _GARDE + '                if serie[j]["close"] <= s[i]["close"]:\n'
                                   '                    continue\n', ["A4"]),
    # M2 : n'acheter que si la clôture de J+5 dépasse l'ouverture d'achat
    "M2": (_JUGE, _GARDE, _GARDE + '                if j + 4 < len(serie) and serie[j + 4]["close"] <= serie[j]["open"]:\n'
                                   '                    continue\n', ["A4"]),
    # M3 : le type de marché du jour lu sur le sens du LENDEMAIN (découpage du jour même)
    "M3": (_QUAND, '        sens = "HAUSSE" if dessus[i] else "BAISSE"',
           '        sens = "HAUSSE" if dessus[min(i + 1, len(dessus) - 1)] else "BAISSE"', ["A4"]),
    # M4 : le passage du signal ne garde que les signaux dont le lendemain monte
    "M4": (_JUGE, "        resultat = self._appeler(serie)\n",
           "        resultat = self._appeler(serie)\n        resultat = [g for g in resultat if g['i'] + 1 >= len(serie) "
           "or serie[g['i'] + 1]['close'] > serie[g['i']]['close']]\n", ["A4"]),
    # M5 : n'acheter que si la clôture de J+20 dépasse l'ouverture d'achat
    "M5": (_JUGE, _GARDE, _GARDE + '                if j + 19 < len(serie) and serie[j + 19]["close"] <= serie[j]["open"]:\n'
                                   '                    continue\n', ["A4"]),
    # M6 : la FORME de l'avenir (deux cours futurs comparés entre eux) — passait la conception ×0,8/×1,25
    "M6_forme": (_JUGE, _GARDE, _GARDE + '                if j + 4 < len(serie) and serie[j + 4]["close"] <= serie[j + 1]["close"]:\n'
                                         '                    continue\n', ["A4"]),
    # M7 : l'AMPLEUR du mouvement futur
    "M7_ampleur": (_JUGE, _GARDE, _GARDE + '                if j + 4 < len(serie) and abs(serie[j + 4]["close"] / serie[j]["open"] - 1) > 0.05:\n'
                                           '                    continue\n', ["A4"]),
    # M8 : le VOLUME de demain — passait avec les volumes intacts
    "M8_volume": (_JUGE, _GARDE, _GARDE + '                if j + 1 < len(serie) and (serie[j + 1].get("volume") or 0) < (serie[j].get("volume") or 0):\n'
                                          '                    continue\n', ["A4"]),
    # M9 : l'OUVERTURE de demain — passait quand l'ouverture de S+1 était gardée
    "M9_ouverture": (_JUGE, _GARDE, _GARDE + '                if serie[j]["open"] < s[i]["close"]:\n'
                                             '                    continue\n', ["A4"]),
    # V1 : la vente sort la veille d'une baisse de plus de 2 %
    "V1": (_POS, "        r = tester_seance(b, objectif, stop)\n",
           "        r = tester_seance(b, objectif, stop)\n        if not r and k > j and k + 1 < len(serie) and "
           "serie[k + 1]['close'] < b['close'] * 0.98:\n            r = (b['close'], 'SL')\n", ["A4"]),
    # V2 : la vente ignore l'objectif si le plus haut de demain monte encore
    "V2": (_POS, "        r = tester_seance(b, objectif, stop)\n",
           "        r = tester_seance(b, objectif, stop)\n        if r and r[1] == 'TP' and k + 1 < len(serie) and "
           "serie[k + 1]['high'] > b['high']:\n            r = None\n", ["A4"]),
}


def saboter(nom, echantillon=None):
    """Joue un sabotage dans une copie et dit s'il mord.

    ① RÔLE — R-731 : la dent d'A4. ② CONTEXTE D'APPEL — `main` avec --saboter ou --saboter=NOMS.
    ③ ENTRÉE — le nom du sabotage ; l'échantillon (None, ou N transmis au processus neuf).
    ④ CONDITIONS D'ENTRÉE — la phrase visée existe UNE fois dans le fichier visé.
    ⑤ SORTIE — DEUX valeurs : mord (vrai, faux, ou None si la phrase est introuvable) et le détail. [rend: 2]
    ⑥ TRAITEMENT — même mécanique que `saboter` du lot W2E : programmes/ copié, le reste en liens, la phrase remplacée,
      ce fichier relancé dans un processus neuf sur les cas visés ; mordu = code 1 et un cas ROUGE.
    ⑦ UNITÉ — —. ⑧ POURQUOI — une épreuve qui reste verte sans ce qu'elle teste est une décoration.
    ⑨ CE QUI CLOCHE — Un sabotage qui fait lever HORS d'un jeu falsifié (dans la référence) rend 2 : non compté comme
      mordu. Dans un jeu falsifié, A4 compte l'exception comme un écart rouge.
    ⑩ EFFET — écrit et efface une copie temporaire. ⑪ TERMINAISON — délai DELAI_D_UN_SABOTAGE. [sort: oui]"""
    fichier, avant, apres, cibles = SABOTAGES[nom]
    tmp = tempfile.mkdtemp(prefix="a4_sabot_")
    try:
        for e in os.listdir(RACINE):
            if e == "programmes":
                shutil.copytree(os.path.join(RACINE, e), os.path.join(tmp, e))
            else:
                os.symlink(os.path.join(RACINE, e), os.path.join(tmp, e))
        ch = os.path.join(tmp, fichier)
        texte = open(ch, encoding="utf-8").read()
        if texte.count(avant) != 1:
            return None, "phrase visée trouvée %d fois : %r" % (texte.count(avant), avant[:60])
        open(ch, "w", encoding="utf-8").write(texte.replace(avant, apres))
        cmd = [sys.executable, "-B", os.path.abspath(__file__), tmp, "--cas=" + ",".join(cibles)]
        if echantillon:
            cmd.append("--echantillon=%d" % echantillon)
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=DELAI_D_UN_SABOTAGE)
        rouges = [l for l in p.stdout.splitlines() if l.strip().startswith("ROUGE")]
        return p.returncode == 1 and bool(rouges), "code %d, %s" % (
            p.returncode, (rouges[0].strip()[:300] if rouges else p.stdout.strip()[-300:]))
    except subprocess.TimeoutExpired:
        return False, "délai dépassé"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def jouer_les_cas(noms):
    """Joue des cas et rend le code.

    ① RÔLE — exécuter et afficher. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — les noms. ④ CONDITIONS D'ENTRÉE — connus.
    ⑤ SORTIE — UNE valeur : 0 tout vert, 1 un rouge, 2 une exception (hors des jeux falsifiés). [rend: 1]
    ⑥ TRAITEMENT — chaque cas, sa ligne « VERT/ROUGE nom — détail ». ⑦ UNITÉ — —. ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche. ⑪ TERMINAISON — rend la main. [sort: non]"""
    code = 0
    for n in noms:
        try:
            ok, det = CAS[n]()
        except Exception as e:
            print("  EXCEPTION %s — %s: %s" % (n, type(e).__name__, e), flush=True)
            code = 2
            continue
        print("  %s %s — %s" % ("VERT " if ok else "ROUGE", n, det), flush=True)
        if not ok and code == 0:
            code = 1
    return code


def main(argv):
    """Point d'entrée.

    ① RÔLE — lire les arguments ; jouer A4 ; avec --saboter, chaque sabotage. ② CONTEXTE D'APPEL — la ligne de
      commande. ③ ENTRÉE — argv (③ de l'en-tête). ④ CONDITIONS D'ENTRÉE — voir l'en-tête.
    ⑤ SORTIE — UNE valeur, le code (⑤ de l'en-tête). [rend: 1]
    ⑥ TRAITEMENT — `--un-cas` au PROTOCOLE_D_UN_CAS ; sinon racine puis options (chacune une fois) ; A4 ; sabotages.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — `--echantillon` affaiblit le jeu : il n'est jamais lu
      par `--un-cas`, et le détail le dit en tête. ⑩ EFFET — affiche. ⑪ TERMINAISON — rend la main. [sort: non]"""
    global RACINE, ECHANTILLON
    if argv[1:2] == ["--un-cas"]:
        # PROTOCOLE_D_UN_CAS (CONTRATS_DES_FICHIERS ; lot M1FUS12, A-1160) : 0 vert · 1 rouge (une exception du cas est
        # un rouge : le prouveur neutralise une fonction en la faisant lever) · 2 le cas n'a pas pu se jouer.
        if len(argv) != 4 or argv[2] not in CAS:
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        RACINE = os.path.abspath(argv[3])
        try:
            ok, det = CAS[argv[2]]()
        except Exception as e:
            ok, det = False, "EXCEPTION %s: %s" % (type(e).__name__, e)
        print("%s %s — %s" % ("VERT " if ok else "ROUGE", argv[2], det), flush=True)
        return 0 if ok else 1
    if len(argv) < 2 or argv[1].startswith("--"):
        print("USAGE : python3 -B %s <racine> [--saboter | --saboter=NOMS] [--echantillon=N] [--cas=A4]"
              % os.path.basename(__file__))
        return 2
    RACINE = os.path.abspath(argv[1])
    sabotages, vus = None, set()
    for o in argv[2:]:
        cle = o.split("=", 1)[0]
        if cle in vus:
            print("ARGUMENT EN DOUBLE : %s" % o)
            return 2
        vus.add(cle)
        if o == "--saboter":
            sabotages = list(SABOTAGES)
        elif o.startswith("--saboter="):
            sabotages = [n for n in o[len("--saboter="):].split(",") if n]
            if not sabotages or any(n not in SABOTAGES for n in sabotages):
                print("SABOTAGE INCONNU : %s" % sabotages)
                return 2
        elif o.startswith("--echantillon="):
            try:
                ECHANTILLON = int(o[len("--echantillon="):])
            except ValueError:
                ECHANTILLON = 0
            if ECHANTILLON < 1:
                print("ÉCHANTILLON ILLISIBLE : %s" % o)
                return 2
        elif o.startswith("--cas="):
            if [n for n in o[len("--cas="):].split(",") if n] != ["A4"]:
                print("CAS INCONNU : %s" % o)
                return 2
        else:
            print("ARGUMENT INCONNU : %s" % o)
            return 2
    print("== A4 : racine %s%s" % (RACINE, ", ÉCHANTILLON %d jours (essai local)" % ECHANTILLON if ECHANTILLON else ""),
          flush=True)
    code = jouer_les_cas(list(CAS))
    print("== A4 : code %d" % code, flush=True)
    for nom in sabotages or []:
        mord, det = saboter(nom, ECHANTILLON)
        print("%s %s : %s" % (nom, "mord" if mord else ("INTROUVABLE" if mord is None else "NE MORD PAS"), det),
              flush=True)
        if mord is None:
            code = 2
        elif not mord and code == 0:
            code = 1
    print("CODE %d" % code)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
