#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""BANC_DES_TRICHEURS.py — Jeu 10-12-2026 (Paris), A-1379 ③. SIMULATION UNIQUEMENT : des stratégies FICTIVES SANS
talent jouées dans un marché FICTIF ; aucun cours réel n'est lu, aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — Le banc B2 (programmes/BANC_DES_STRATEGIES_SIMULEES.py) a mesuré le 10-12-2026 « 0 idée sans talent
validée sur 96 », mais 8 idées sans talent sur 96 seulement avaient au moins une version envoyée au juge : les filtres
des 70 % arrêtent presque tout AVANT le contrôle 1. Le banc ne prouvait donc pas que le contrôle 1 (Sharpe dégonflé
publié, ou « calcul A » : gain > 0 à 0,05 ÷ k) arrête les mauvaises stratégies — image donnée à Jean-Luc : un contrôle
antidopage où presque aucun tricheur n'arrive au contrôleur. A-1379 ③ (Jean-Luc, 10-12-2026, 17h50, « 1 ») : un banc
« TRICHEURS » de centaines d'idées SANS talent qui ARRIVENT au juge ; on compte, au RÉGLAGE EN SERVICE (filtre large
et PBO maximale lus dans donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv, `reglage_en_service`), combien chaque
calcul en valide ; et, pour comparer au banc B2 du 10-12-2026, à la largeur 0,1 de son tableau. Règle de lecture fixée AVANT la mesure (A-1379) : si le calcul A n'en valide pas plus que le
calcul publié (fourchettes comparées), le calcul A est proposé à Jean-Luc pour remplacer le publié ; sinon le publié
reste. CE PROGRAMME NE TRANCHE RIEN : il rend les comptes et leurs fourchettes.

LE LEVIER : UNE SÉLECTION SUR LES SEULS 70 %. Mesure du 10-12-2026 sur les sorties du banc B2 (passage GitHub
48552888854) : le filtre qui arrête les idées sans talent est « p70 < 1/N » (gain net trop faible devant les frais) ;
toute idée sans talent qui a au moins une version qui le passe arrive au juge dans 8 cas sur 9 (dérive 0 : 1 sur 1 ;
dérive 0,06 : 7 sur 8). Le tricheur est donc l'idée sans talent (θ = 0, signaux tirés au hasard) QUI A EU DE LA CHANCE
sur les 70 % : on en tire beaucoup, on crible chacune par `p70_des_versions_b2` (cheap : ni jour au hasard ni 30 %), on
ne joue en entier, par `BANC_DES_STRATEGIES_SIMULEES.jouer_une_idee` (banc B2, non modifié), que celles qui passent le
crible, et l'assemblage ne garde que celles qui ont au moins une version ENVOYÉE au juge, à chaque largeur comptée. C'est le « data snooping » que
le Sharpe dégonflé est censé corriger. Le crible ne lit QUE les 70 % : le tricheur ne lit pas l'avenir (épreuve E2).

① RÔLE — Jouer, tranche par tranche sur GitHub, les candidats tricheurs ; puis, en mode `--assembler`, compter combien
  de tricheurs arrivés au juge chaque calcul du contrôle 1 valide.
② CONTEXTE D'APPEL — GitHub, famille d'épreuves longues `Tricheurs` de tests/LANCEMENT_DES_EPREUVES.json (tranches
  `TricheursT0` …) : `python3 -B programmes/BANC_DES_TRICHEURS.py <racine> --tranche <i> <n> --candidats=<m>` ; puis à
  la main : `python3 -B programmes/BANC_DES_TRICHEURS.py --assembler SORTIE1.txt …` (les 24 SORTIE.txt d'UN passage,
  lancé depuis un clone dont l'arbre de travail est la pointe jugée). Les épreuves
  tests/EPREUVES_DU_BANC_DES_TRICHEURS_Jeu_10-12-2026.py l'importent.
③ ENTRÉE — La racine d'un dépôt (celle que lit le banc B2) ; la tranche ; le nombre de candidats.
④ CONDITIONS D'ENTRÉE — Celles de programmes/BANC_DES_STRATEGIES_SIMULEES.py (Python 3.9+, numpy, fichiers lus).
⑤ SORTIE — Code 0 : tous les candidats de la tranche criblés, et chaque idée jouée a passé le contrat du crible · 1 :
  un candidat n'a pas pu être criblé ou joué, ou le crible contredit le jeu entier (R-734) · 2 : ligne de commande
  fausse. Sur la sortie standard : l'en-tête, une ligne « CODE JOUÉ <commit> », une ligne « CRIBLE {json} » par candidat, une ligne « IDEE {json} » (format du banc
  B2, plus le champ « tricheur ») par candidat retenu, puis « FIN DE TRANCHE ».
⑥ TRAITEMENT — Voir `candidats_de_la_tranche`, `p70_des_versions_b2`, `jouer_la_tranche`, `assembler`. Avant
  d'assembler (11-12-2026, défauts PC-1 et PC-2 du RELU PRÉPARATOIRE de Cowork) : `controler_les_tranches` refuse une
  tranche coupée (sans « FIN DE TRANCHE »), mal comptée ou en double, et une famille incomplète ;
  `controler_le_code_joue` refuse une sortie jouée sur un code dont les fichiers du jeu diffèrent de la pointe.
⑦ UNITÉ — Celles du banc B2 (euros pour 100 000 €, fractions, séances) ; durées en secondes.
⑧ POURQUOI — A-1379 ③ ; R-708 (le jeu, le juge et `decider` sont IMPORTÉS du banc B2, rien n'est recopié).
⑨ CE QUI CLOCHE — ① Le crible `p70_des_versions_b2` refait la boucle « jouer la version → partager 70/30 → p70 » de
  `_jouer_une_idee` (comme `p70_des_versions_sans_talent` le fait déjà pour B1) : deux écritures d'une même chose
  divergent toujours (R-708) ; c'est pourquoi chaque idée jouée CONFRONTE le crible au jeu entier (écart = ÉCHEC, code 1).
  ② La sélection est CACHÉE au juge : il ne voit que les versions de l'idée retenue, pas les candidats écartés. C'est le
  cas réel visé (le nombre d'essais ne compte pas les autres stratégies jugées, ⑨ ④ du banc B2, A-1082) ; le Sharpe
  dégonflé n'est donc éprouvé que sur ce qu'on lui dit. ③ Le marché fictif et le monde B2 sont ceux du banc (⑨ ② du
  banc B2). ④ Le réglage en service n'est jugeable que s'il est l'une des largeurs jouées par le banc B2
  (LARGEURS_DU_FILTRE_LARGE) ; sinon la tranche s'arrête (code 1). ⑤ Le nombre de versions par idée est celui du banc
  B2 (32 à 96), très loin des ≈ 2 450 d'IND-001 : le Sharpe dégonflé est éprouvé sur des N petits.
⑩ EFFET — Lit les fichiers de la racine ; écrit sur la sortie standard. Aucune écriture de fichier.
⑪ TERMINAISON — Bornée : chaque candidat est borné comme une idée du banc B2 ; aucun appel réseau.
"""

import json
import os
import re
import subprocess
import sys
import time

ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import BANC_DES_STRATEGIES_SIMULEES as B   # noqa: E402  (R-708 : le banc B2 est importé, jamais recopié)

# CHOIX TECHNIQUES du banc des tricheurs (pas des seuils de la loi : la PBO maximale est LUE au REGISTRE par le banc B2)
GRAINE_TRICHEURS = 20261210       # autre graine que B1 (20261202), B2 (20261203) et E4-2 (20261205) : d'autres mondes
TALENT_DU_TRICHEUR = 0.0          # sans talent : signaux tirés parmi TOUS les achats possibles, sans regarder l'avenir
MARQUE = "A-1379"                 # écrite dans chaque idée jouée ; l'assemblage refuse une idée qui ne la porte pas


def candidats_de_la_tranche(n_candidats, i, n):
    """Rend la liste (graine, dérive) des candidats tricheurs de la tranche i sur n.

    ① RÔLE — Répartir les candidats entre les places GitHub, sans doublon ni trou.
    ② CONTEXTE D'APPEL — `jouer_la_tranche`, les épreuves (E4).
    ③ ENTRÉE — `n_candidats` : nombre total de candidats (entier ≥ 1) · `i` : rang de la tranche · `n` : nombre de
      tranches.
    ④ CONDITIONS D'ENTRÉE — 0 ≤ i < n ; sinon ValueError.
    ⑤ SORTIE — UNE valeur : une liste de couples (graine : entier, dérive : fraction par an).
      [rend: 1]
    ⑥ TRAITEMENT — candidat m → graine GRAINE_TRICHEURS + 1000 m, dérive DERIVES_ANNUELLES[(m // n) mod 2] du banc
      (les deux marchés du banc B2, en alternance DANS chaque tranche : avec « m mod 2 », un n pair donnerait à toute
      une tranche le même marché) ; la tranche i prend les m ≡ i (mod n).
    ⑦ UNITÉ — Dérive en fraction par an.
    ⑧ POURQUOI — Chaque tranche a le même mélange de marchés ; les graines sont espacées de 1000 comme au banc B2
      (le monde lit `graine`, les familles `graine + 1`).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ou lève ValueError.
      [sort: non]
    """
    if not 0 <= i < n:
        raise ValueError("tranche %d/%d" % (i, n))
    d = B.DERIVES_ANNUELLES
    return [(GRAINE_TRICHEURS + 1000 * m, d[(m // n) % len(d)]) for m in range(n_candidats) if m % n == i]


def p70_des_versions_b2(racine, M, graine, derive, talent=TALENT_DU_TRICHEUR):
    """Rend, pour une idée du banc B2, l'état de « p70 < 1/N » de chacune de ses versions : le CRIBLE du tricheur.

    ① RÔLE — Dire, sans jouer l'idée entière (jour au hasard, 30 %, groupes : ≈ 85 % du temps d'une idée, profil local
      du 10-12-2026), si au moins une version passe le filtre qui arrête les idées sans talent.
    ② CONTEXTE D'APPEL — `jouer_la_tranche` (un appel par candidat) ; les épreuves (E1, E2, E3).
    ③ ENTRÉE — `racine` · `M` (modules de `B._charger`) · `graine` · `derive` (fraction par an) · `talent` (θ = 0 par
      défaut ; une autre valeur ne sert qu'aux épreuves).
    ④ CONDITIONS D'ENTRÉE — Celles de `B._jouer_une_idee` au banc B2.
    ⑤ SORTIE — UNE valeur : la liste, par version et dans l'ordre de `B.familles_de_l_idee`, de l'état de
      `C2.juger_la_barre(p70, None, 1/N)` (« PASSE », « BLOQUE » ou « INCONNU »).
      [rend: 1]
    ⑥ TRAITEMENT — Les MÊMES appels que `B._jouer_une_idee` au banc B2 : monde `B.fabriquer_le_monde(graine, derive,
      n_valeurs=B.N_VALEURS_B2)`, familles `B.familles_de_l_idee(monde, graine + 1, talent)`, frontière
      `J.frontiere_de_la_fiche`, chaque version jouée par `C2.mecanique_du_tirage` (une mémoire par idée), achats admis,
      partage par `B.partager_70_30`, p70 par `J.probabilite_que_le_gain_soit_du_hasard(o70, 1/N)`.
    ⑦ UNITÉ — Probabilités.
    ⑧ POURQUOI — Le levier d'A-1379 ③ : cribler beaucoup de candidats pour un coût faible, ne jouer en entier que ceux
      qui ont une chance d'arriver au juge.
    ⑨ CE QUI CLOCHE — Refait la boucle de `_jouer_une_idee` (⑨ ① de l'en-tête) : la confrontation au jeu entier est
      faite à CHAQUE idée jouée (`jouer_la_tranche`).
    ⑩ EFFET — Exécute le module des positions (en mémoire).
    ⑪ TERMINAISON — Bornée.
      [sort: non]
    """
    JS, J, C2, MP = M["JS"], M["J"], M["C2"], M["MP"]
    monde = B.fabriquer_le_monde(graine, derive, n_valeurs=B.N_VALEURS_B2)
    descr = B.familles_de_l_idee(monde, graine + 1, talent)
    dates, cours = monde["dates"], monde["cours"]
    rang = {d: i for i, d in enumerate(dates)}
    fr = J.frontiere_de_la_fiche({}, dates, None)
    N = len(descr)
    memoire = {}
    admis = C2.mecanique_du_tirage(JS, cours, None, None, None, MP, None, None, None, None, seances=dates)[1]
    out = []
    for de in descr:
        tp, sl, h = de["v"][-3:]
        e = C2.mecanique_du_tirage(JS, cours, tp, sl, h, MP, None, None, None, memoire, seances=dates)[0]
        ops = []
        for (v, j) in de["signaux"]:
            if admis(v, j):
                o = e(v, j)
                if o is not None:
                    ops.append(dict(o, valeur=v, date_signal=dates[j - 1]))
        o70 = B.partager_70_30(J, ops, dates, rang, fr, h)[0]
        try:
            p = J.probabilite_que_le_gain_soit_du_hasard(o70, 1.0 / N)
        except ValueError:
            p = None
        out.append(C2.juger_la_barre(p, None, 1.0 / N)[0])
    return out


def contrat_du_crible(crible, idee):
    """Confronte le crible à l'idée jouée en entier ; rend la liste des écarts.

    ① RÔLE — Garder le crible honnête (⑨ ① de l'en-tête) : s'il diverge du jeu entier, la tranche le dit.
    ② CONTEXTE D'APPEL — `jouer_la_tranche` ; les épreuves (E3, avec un sabotage qui doit mordre).
    ③ ENTRÉE — `crible` : rendu de `p70_des_versions_b2` · `idee` : rendu de `B.jouer_une_idee(..., banc="B2")`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste de textes (vide = accord).
      [rend: 1]
    ⑥ TRAITEMENT — même nombre de versions ; pour chaque version, l'état du crible = « p70_etat » de son étape 4.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : deux écritures d'une même chose divergent toujours ; la divergence doit se VOIR.
    ⑨ CE QUI CLOCHE — Ne confronte que les idées jouées (celles qui passent le crible) : un crible qui ferait BLOQUER à
      tort une idée qui aurait passé ne se voit pas ici ; l'épreuve E3 le confronte aussi sur une idée qui ne passe pas.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    vs = idee.get("versions", [])
    if len(vs) != len(crible):
        return ["versions : crible %d, jeu entier %d" % (len(crible), len(vs))]
    return ["version %d : crible %s, jeu entier %s" % (k, c, v["e4"].get("p70_etat"))
            for k, (c, v) in enumerate(zip(crible, vs)) if c != v["e4"].get("p70_etat")]


def reglage_en_service(racine, M, S):
    """Rend le réglage EN SERVICE que le banc des tricheurs juge : la colonne du filtre large et la PBO maximale.

    ① RÔLE — Juger les tricheurs au réglage que le juge emploie vraiment, lu au fichier, jamais recopié (R-708).
    ② CONTEXTE D'APPEL — `jouer_la_tranche` (une fois par tranche) ; les épreuves (E8).
    ③ ENTRÉE — `racine` · `M` (modules de `B._charger`) · `S` (seuils de `B.lire_les_seuils_du_banc`).
    ④ CONDITIONS D'ENTRÉE — La largeur lue par `C2.largeur_du_filtre_large` est l'une des largeurs jouées par le banc
      (LARGEURS_DU_FILTRE_LARGE) ; sinon ValueError : le banc n'a pas de colonne à ce réglage, la mesure ne peut pas
      tourner (R-734).
    ⑤ SORTIE — UNE valeur : {« colonne » : texte de la colonne de « par_largeur » (ex. « 0.5 »), « largeur » : la
      largeur lue, « pbo » : la PBO maximale des seuils en attente}.
      [rend: 1]
    ⑥ TRAITEMENT — largeur par `C2.largeur_du_filtre_large(racine)` (donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv,
      ligne hasard_filtre_large_70) ; colonne = la largeur du banc égale à celle lue ; PBO = S["pbo"]["attente"], lue au
      même fichier par `lire_les_seuils_du_banc`.
    ⑦ UNITÉ — Probabilités.
    ⑧ POURQUOI — Consigne du Chat du 10-12-2026 à 18h22 : les tableaux du banc B2 ont été faits à 0,1 alors que la
      valeur en service est 0,50 ; le banc des tricheurs rend ses chiffres au réglage en service.
    ⑨ CE QUI CLOCHE — Une largeur en service qui ne serait pas parmi celles du banc ne peut pas être jugée sans changer
      le banc B2 : elle arrête la tranche.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ou lève ValueError.
      [sort: non]
    """
    larg, raison = M["C2"].largeur_du_filtre_large(racine)
    if larg is None:
        raise ValueError("largeur du filtre large illisible : %s" % raison)
    col = [str(L) for L in B.LARGEURS_DU_FILTRE_LARGE if abs(L - larg) < 1e-12]
    if len(col) != 1:
        raise ValueError("largeur en service %r absente des colonnes du banc %r" % (larg, B.LARGEURS_DU_FILTRE_LARGE))
    return {"colonne": col[0], "largeur": larg, "pbo": S["pbo"]["attente"]}


def jouer_la_tranche(racine, i, n, n_candidats, ecrire=print):
    """Crible les candidats de la tranche, joue en entier ceux qui passent ; rend le code de sortie.

    ① RÔLE — Le mode « tranche » (GitHub).
    ② CONTEXTE D'APPEL — `main` ; les épreuves (E5, monde réduit).
    ③ ENTRÉE — `racine` · `i`, `n` : la tranche · `n_candidats` · `ecrire` : fonction d'une ligne (print par défaut).
    ④ CONDITIONS D'ENTRÉE — Celles de `B._charger` et `B.lire_les_seuils_du_banc`.
    ⑤ SORTIE — UNE valeur : le code (0 ou 1, voir ⑤ de l'en-tête).
      [rend: 1]
    ⑥ TRAITEMENT — modules et seuils du banc B2 ; en-tête, puis ligne « CODE JOUÉ <commit> » (`code_joue`, PC-2 du
      11-12-2026 : l'assemblage refuse une sortie jouée sur un autre code que la pointe) ; pour chaque candidat :
      crible → ligne « CRIBLE » ; si au moins une
      version PASSE : `B.jouer_une_idee(banc="B2")`, contrat du crible (écart → ligne « ÉCHEC », code 1), champs
      « pbo_seuils », « duree_s », « tricheur » {marque, crible_passe, en_service (de `reglage_en_service`),
      envoyees_au_juge par colonne} → ligne « IDEE ». Réglage en service illisible → « ÉCHEC », code 1. Toute
      exception sur un candidat → ligne « ÉCHEC », code 1, le suivant continue.
    ⑦ UNITÉ — Secondes.
    ⑧ POURQUOI — R-734 : une idée qui tombe ne cache pas les autres, mais la tranche ne rend pas 0.
    ⑨ CE QUI CLOCHE — « envoyees_au_juge » n'est relevé qu'aux deux colonnes lues (en service et
      LARGEUR_DU_TABLEAU_B2) ; les autres restent dans l'idée.
    ⑩ EFFET — Écrit par `ecrire`.
    ⑪ TERMINAISON — Bornée par le nombre de candidats.
      [sort: non]
    """
    M = B._charger(racine)
    S = B.lire_les_seuils_du_banc(racine, M)
    try:
        reg = reglage_en_service(racine, M, S)
    except ValueError as x:   # R-734 : sans réglage en service, la tranche ne tourne pas
        ecrire("ÉCHEC réglage en service : %s" % x)
        return 1
    ecrire("BANC DES TRICHEURS (A-1379 ③) — tranche %d/%d, %d candidats au total ; seuils lus : PBO %r, risque DSR %r ; "
           "EN SERVICE : filtre large %g (colonne %s), PBO %g" % (i, n, n_candidats, S["pbo"], S["dsr_risque"],
                                                                 reg["largeur"], reg["colonne"], reg["pbo"]))
    ecrire("CODE JOUÉ %s" % code_joue())   # PC-2 (11-12-2026) : l'assemblage compare ce commit à la pointe
    code, n_cribles, joues = 0, 0, 0
    L = B.LARGEUR_DU_TABLEAU_B2
    for (g, dr) in candidats_de_la_tranche(n_candidats, i, n):
        t0 = time.time()
        try:
            crible = p70_des_versions_b2(racine, M, g, dr)
        except Exception as x:   # R-734
            ecrire("ÉCHEC crible graine %d dérive %g : %s: %s" % (g, dr, type(x).__name__, str(x)[:300]))
            code = 1
            continue
        passe = sum(1 for c in crible if c == "PASSE")
        n_cribles += 1
        ecrire("CRIBLE " + json.dumps({"graine": g, "derive": dr, "versions": len(crible), "passe": passe,
                                       "duree_s": round(time.time() - t0, 1)}, sort_keys=True))
        if not passe:
            continue
        t1 = time.time()
        try:
            r = B.jouer_une_idee(racine, M, S, g, TALENT_DU_TRICHEUR, dr, banc="B2")
        except Exception as x:   # R-734
            ecrire("ÉCHEC jeu graine %d dérive %g : %s: %s" % (g, dr, type(x).__name__, str(x)[:300]))
            code = 1
            continue
        ecarts = contrat_du_crible(crible, r)
        if ecarts:
            ecrire("ÉCHEC contrat du crible graine %d dérive %g : %s" % (g, dr, " ; ".join(ecarts[:5])))
            code = 1
            continue
        r["pbo_seuils"] = S["pbo"]
        r["duree_s"] = round(time.time() - t1, 1)
        r["tricheur"] = {"marque": MARQUE, "crible_passe": passe, "en_service": reg,
                         "envoyees_au_juge": {c: len(r["par_largeur"][c]["envoyees"]) for c in (reg["colonne"], L)}}
        ecrire("IDEE " + json.dumps(r, ensure_ascii=False, sort_keys=True))
        joues += 1
    ecrire("FIN DE TRANCHE %d/%d : %d candidat(s) criblé(s), %d joué(s) en entier, code %d" % (i, n, n_cribles, joues, code))
    return code


def code_joue(git=subprocess.run):
    """Rend le commit du code qui joue la tranche, tel qu'il s'écrit dans la ligne « CODE JOUÉ » de la sortie.

    ① RÔLE — Marquer chaque sortie du commit qui l'a produite, pour que l'assemblage refuse des sorties jouées sur un
      autre code que la pointe jugée (défaut PC-2 du RELU PRÉPARATOIRE de Cowork, 11-12-2026).
    ② CONTEXTE D'APPEL — `jouer_la_tranche`, une fois, juste après l'en-tête ; les épreuves (E10).
    ③ ENTRÉE — `git` : la fonction qui lance git (subprocess.run ; remplacée par les épreuves).
    ④ CONDITIONS D'ENTRÉE — Aucune : un git absent ou en échec rend « inconnu ».
    ⑤ SORTIE — UNE valeur : un texte — le commit (40 caractères hexadécimaux), suivi de « MODIFIÉ » si des fichiers
      de programmes/ diffèrent de ce commit dans l'arbre de travail ; ou « inconnu ». Exemple réel attendu sur
      GitHub : « 932a19b9297b0124e0b4908a24d8560174270b3b » (commit joué par le passage 48680599922).
      [rend: 1]
    ⑥ TRAITEMENT — `git -C <programmes/> rev-parse HEAD`, puis `git -C <programmes/> status --porcelain -- .`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les 24 tranches jouées le 10-12-2026 (passage 48607574154, commit d1787497e) l'ont été SANS A-1385
      (la variance 1/(T − 1) du contrôle 1), et rien ne le disait : leur assemblage passait. Le circuit écrit bien le
      commit joué dans RESULTAT.json, à côté de SORTIE.txt, mais une sortie recopiée seule le perd ; la sortie le
      porte donc elle-même.
    ⑨ CE QUI CLOCHE — Le commit est celui du dossier de CE programme. SUR GITHUB, LE PROGRAMME TOURNE DEPUIS LA COPIE
      (`{copie}`, sans .git) : la ligne y vaut « CODE JOUÉ inconnu » — MESURÉ au passage 48768383294 (tranche
      TricheursT0, pointe 39b3b6873) ; l'assemblage prend alors le commit dans le RESULTAT.json que le circuit pose à
      côté de SORTIE.txt (`controler_le_code_joue`). La ligne ne sert donc seule qu'aux tranches jouées à la main
      depuis un clone. Une copie différente du commit ne se voit pas ici ; elle se voit à l'assemblage si les fichiers
      du jeu de la pointe diffèrent du commit.
    ⑩ EFFET — Lance git deux fois (lecture seule).
    ⑪ TERMINAISON — Bornée : chaque git à 60 s ; un de mes appels peut-il ne pas revenir ? Non (délai).
      [sort: non]
    """
    try:
        p = git(["git", "-C", ICI, "rev-parse", "HEAD"], capture_output=True, text=True, timeout=60)
        s = git(["git", "-C", ICI, "status", "--porcelain", "--", "."], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return "inconnu"
    sha = (p.stdout or "").strip()
    if p.returncode != 0 or not re.fullmatch(r"[0-9a-f]{40}", sha):
        return "inconnu"
    return sha + (" MODIFIÉ" if s.returncode != 0 or (s.stdout or "").strip() else "")


EN_TETE_D_UNE_TRANCHE = r"BANC DES TRICHEURS \(A-1379 ③\) — tranche (\d+)/(\d+), (\d+) candidats au total"
FIN_D_UNE_TRANCHE = r"FIN DE TRANCHE (\d+)/(\d+) : (\d+) candidat\(s\) criblé\(s\), (\d+) joué\(s\) en entier, code (\d+)"


def attendu_de_la_table(racine):
    """Rend (famille, nombre de tranches, nombre de candidats) du banc des tricheurs, lus à la table des épreuves.

    ① RÔLE — Donner à l'assemblage ce qu'une famille COMPLÈTE doit porter, lu à la table, jamais recopié (R-708).
    ② CONTEXTE D'APPEL — `main --assembler` ; les épreuves (E9).
    ③ ENTRÉE — `racine` : la racine du dépôt (celle de tests/LANCEMENT_DES_EPREUVES.json).
    ④ CONDITIONS D'ENTRÉE — La table porte UNE famille dont le chemin est programmes/BANC_DES_TRICHEURS.py, avec un
      argument « --candidats=<m> » ; sinon ValueError.
    ⑤ SORTIE — TROIS valeurs, rendues ensemble : le code de la famille, n tranches, m candidats. Exemple réel :
      (« Tricheurs », 24, 3600).
      [rend: 3]
    ⑥ TRAITEMENT — `FABRIQUER_LE_CIRCUIT_PUBLIC.lire_la_table_des_epreuves(racine)[1]` (les familles : code, chemin,
      arguments, n) ; garder celles dont le chemin est celui de CE programme (une propriété : un renommage de la
      famille ne change rien) ; m tiré de « --candidats= ».
    ⑦ UNITÉ — Tranches ; candidats.
    ⑧ POURQUOI — PC-1 (RELU PRÉPARATOIRE de Cowork, 11-12-2026) : une seule tranche sur 24 passait l'assemblage avec
      le code 0 ; la famille complète se juge contre la table que GitHub joue.
    ⑨ CE QUI CLOCHE — La table est lue à la pointe de l'assemblage : une table changée entre le jeu et l'assemblage
      (autre n) fait refuser des sorties qui étaient complètes au jeu. C'est voulu (fermé par défaut, R-734).
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ou lève ValueError ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    import FABRIQUER_LE_CIRCUIT_PUBLIC as F   # noqa: E402 — la lecture de la table vit là (R-708)
    moi = "programmes/" + os.path.basename(__file__)
    fam = [f for f in F.lire_la_table_des_epreuves(racine)[1] if f[1] == moi]
    if len(fam) != 1:
        raise ValueError("la table des épreuves porte %d famille(s) qui jouent %s (attendu 1)" % (len(fam), moi))
    code, _chemin, args, n = fam[0]
    m = [a.split("=", 1)[1] for a in args if a.startswith("--candidats=")]
    if len(m) != 1 or not m[0].isdigit():
        raise ValueError("famille %s : argument --candidats illisible dans %r" % (code, args))
    return code, n, int(m[0])


def controler_les_tranches(chemins, famille, n_attendu, m_attendu):
    """Rend la liste des raisons de refuser l'assemblage : tranche coupée, mal comptée, en double, ou famille incomplète.

    ① RÔLE — Garantir que l'assemblage porte sur TOUTE la mesure annoncée : chaque tranche jouée jusqu'au bout et
      toutes les tranches de la famille (défaut PC-1 du RELU PRÉPARATOIRE de Cowork, 11-12-2026).
    ② CONTEXTE D'APPEL — `main --assembler`, avant `assembler` ; les épreuves (E9).
    ③ ENTRÉE — `chemins` : les SORTIE.txt · `famille` : le code de la famille (ex. « Tricheurs ») · `n_attendu` : le
      nombre de tranches (ex. 24) · `m_attendu` : le nombre de candidats au total (ex. 3600).
    ④ CONDITIONS D'ENTRÉE — Fichiers lisibles (sinon OSError, que `main` transforme en refus).
    ⑤ SORTIE — UNE valeur : une liste de textes, vide = la famille est complète et chaque tranche est entière.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque sortie : UN en-tête « BANC DES TRICHEURS (A-1379 ③) — tranche i/n, m candidats au
      total » (EN_TETE_D_UNE_TRANCHE) et UNE ligne « FIN DE TRANCHE i/n : c criblé(s), j joué(s), code k »
      (FIN_D_UNE_TRANCHE) aux mêmes i/n — sans elle, la tranche a été COUPÉE (délai de GitHub, machine arrêtée) ;
      n = n_attendu, m = m_attendu ; lignes « CRIBLE » = c = le nombre de candidats que `candidats_de_la_tranche(m, i,
      n)` donne à cette tranche ; lignes « IDEE » = j. Puis : une tranche en double est refusée ; la complétude de la
      famille se juge par `FABRIQUER_LE_CIRCUIT_PUBLIC.deplier_les_familles` (le refus « FAMILLE INCOMPLÈTE » que
      LIVRER emploie déjà, R-708) sur les codes FORME_D_UNE_TRANCHE % (famille, i) des tranches lues.
    ⑦ UNITÉ — Comptes de lignes, de candidats, de tranches.
    ⑧ POURQUOI — Une tranche coupée ne laisse ni « ÉCHEC » ni « FIN DE TRANCHE » ; l'assemblage comptait ce qu'elle
      portait et rendait 0, et une seule tranche sur 24 passait aussi. Or ce sont les candidats les plus lents qui
      sont coupés : rien ne garantit que la troncature soit sans biais (Cowork, PC-1). R-734 : une mesure qui n'a pas
      tourné en entier ne rend pas 0.
    ⑨ CE QUI CLOCHE — Le nombre de lignes « CRIBLE » est comparé au nombre de candidats, pas leur IDENTITÉ (graine,
      dérive) : une ligne « CRIBLE » remplacée par une autre de même compte passerait ; les doublons de candidat sont
      refusés à part par `lire_les_cribles`. Une tranche jouée avec un échec (code 1) est entière ici ; son échec est
      compté par `assembler` (code 1).
    ⑩ EFFET — Lit les fichiers.
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    import FABRIQUER_LE_CIRCUIT_PUBLIC as F   # noqa: E402 — le refus « FAMILLE INCOMPLÈTE » vit là (R-708)
    refus, vues = [], {}
    for ch in chemins:
        with open(ch, encoding="utf-8") as f:
            lignes = f.read().splitlines()
        tetes = [m for m in (re.match(EN_TETE_D_UNE_TRANCHE, l) for l in lignes) if m]
        fins = [m for m in (re.fullmatch(FIN_D_UNE_TRANCHE, l) for l in lignes) if m]
        if len(tetes) != 1:
            refus.append("%s : %d en-tête(s) de tranche (attendu 1)" % (ch, len(tetes)))
            continue
        i, n, m = (int(x) for x in tetes[0].groups())
        if len(fins) != 1:
            refus.append("%s : tranche %d/%d COUPÉE — %d ligne(s) « FIN DE TRANCHE » (attendu 1) : la tranche n'a pas "
                         "été jouée jusqu'au bout" % (ch, i, n, len(fins)))
            continue
        fi, fn, fc, fj, _fk = (int(x) for x in fins[0].groups())
        n_cr = sum(1 for l in lignes if l.startswith("CRIBLE "))
        n_id = sum(1 for l in lignes if l.startswith("IDEE "))
        if (fi, fn) != (i, n):
            refus.append("%s : en-tête %d/%d, fin %d/%d" % (ch, i, n, fi, fn))
            continue
        if n != n_attendu or m != m_attendu:
            refus.append("%s : tranche %d/%d sur %d candidats, la table des épreuves attend %d tranches et %d "
                         "candidats" % (ch, i, n, m, n_attendu, m_attendu))
            continue
        prevus = len(candidats_de_la_tranche(m, i, n))
        if not n_cr == fc == prevus or n_id != fj:
            refus.append("%s : tranche %d/%d — lignes CRIBLE %d, criblés annoncés %d, candidats prévus %d ; lignes "
                         "IDEE %d, joués annoncés %d" % (ch, i, n, n_cr, fc, prevus, n_id, fj))
        if i in vues:
            refus.append("tranche %d/%d en double : %s et %s" % (i, n, vues[i], ch))
        vues.setdefault(i, ch)
    if vues:
        try:
            F.deplier_les_familles([F.FORME_D_UNE_TRANCHE % (famille, i) for i in sorted(vues)],
                                   {famille: {"tranches": n_attendu}})
        except ValueError as x:
            refus.append(str(x))
    elif not refus:
        refus.append("aucune tranche lue")
    return refus


def fichiers_du_jeu(racine):
    """Rend la liste des fichiers de programmes/ dont le code fait le jeu d'une tranche, chargés dans ce processus.

    ① RÔLE — Dire, par une PROPRIÉTÉ (ce qui est réellement chargé), quels fichiers doivent être identiques entre le
      commit joué et la pointe pour qu'une sortie vaille pour la pointe (PC-2).
    ② CONTEXTE D'APPEL — `main --assembler` ; les épreuves (E10).
    ③ ENTRÉE — `racine` : la racine du dépôt de l'assemblage.
    ④ CONDITIONS D'ENTRÉE — Celles de `B._charger`.
    ⑤ SORTIE — UNE valeur : la liste triée des chemins relatifs « programmes/<nom>.py » de chaque module chargé dont
      le fichier est sous racine/programmes ou à côté de ce programme. Exemple : elle contient
      programmes/MODULE_SHARPE_DEGONFLE.py (où vit A-1385) et programmes/BANC_DES_STRATEGIES_SIMULEES.py.
      [rend: 1]
    ⑥ TRAITEMENT — `B._charger(racine)` (les modules du juge, comme au jeu) ; puis tous les modules de sys.modules dont
      le fichier .py est dans l'un de ces deux dossiers.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « Si je renomme un fichier, mon contrôle change-t-il d'avis ? » Non : la liste n'épelle aucun nom.
      Un module ajouté au jeu entre d'office dans la comparaison.
    ⑨ CE QUI CLOCHE — Les modules chargés PARESSEUSEMENT au milieu d'un jeu (import dans une fonction) n'y sont que
      s'ils ont déjà été importés ; les fichiers de données (REGISTRE, seuils) n'y sont pas — le réglage lu est écrit
      à part dans chaque idée (« en_service ») et comparé entre idées par `assembler`. Le programme lui-même y est
      (il porte aussi l'assemblage) : changer l'assemblage invalide les sorties déjà jouées.
    ⑩ EFFET — Importe des modules (modifie sys.path, comme `B._charger`).
    ⑪ TERMINAISON — Rend la main ou lève ImportError ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    B._charger(racine)
    dossiers = {os.path.realpath(os.path.join(racine, "programmes")), os.path.realpath(ICI)}
    out = set()
    for mod in list(sys.modules.values()):
        f = getattr(mod, "__file__", None)
        if f and f.endswith(".py") and os.path.dirname(os.path.realpath(f)) in dossiers:
            out.add("programmes/" + os.path.basename(f))
    return sorted(out)


def controler_le_code_joue(chemins, racine, fichiers, git=subprocess.run):
    """Rend la liste des raisons de refuser des sorties jouées sur un autre code que la pointe.

    ① RÔLE — Refuser l'assemblage de sorties dont le code de jeu diffère de celui de la pointe jugée (défaut PC-2 du
      RELU PRÉPARATOIRE de Cowork, 11-12-2026).
    ② CONTEXTE D'APPEL — `main --assembler`, avant `assembler` ; les épreuves (E10).
    ③ ENTRÉE — `chemins` : les SORTIE.txt · `racine` : un dépôt git (la pointe : son arbre de travail) · `fichiers` :
      rendu de `fichiers_du_jeu` · `git` : la fonction qui lance git.
    ④ CONDITIONS D'ENTRÉE — Aucune : toute impossibilité devient un refus (R-734).
    ⑤ SORTIE — UNE valeur : une liste de textes, vide = chaque sortie a été jouée sur un code dont les fichiers du jeu
      sont identiques à ceux de la pointe.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque sortie, le commit joué : la ligne « CODE JOUÉ <commit> » de la sortie (`code_joue`) ;
      à défaut — ligne absente (sorties d'avant le 11-12-2026) ou « CODE JOUÉ inconnu » (le cas de GitHub, ⑨ de
      `code_joue`) —, « pointe_jouee » du RESULTAT.json posé à côté par le circuit ; les deux présents et différents
      → refus ; aucun commit, ou « MODIFIÉ » → refus. Puis, par commit joué :
      inconnu du dépôt (`git cat-file -e`) → refus ; `git diff --name-only <commit> -- <fichiers>` (commit contre
      arbre de travail) non vide → refus qui nomme les fichiers qui diffèrent.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les 24 tranches du passage 48607574154 (commit d1787497e) ont été jouées SANS A-1385, et leur
      assemblage passait (Cowork : « 1/(T » 0 fois dans MODULE_SHARPE_DEGONFLE de d1787497e) ; le « calcul publié »
      y rendait INCONNU au lieu de BLOQUE. Comparer les FICHIERS du jeu plutôt que le commit lui-même : une note
      ajoutée après le jeu ne change pas le code et ne doit pas faire rejouer 24 tranches.
    ⑨ CE QUI CLOCHE — Un fichier du jeu NON SUIVI par git à la pointe n'apparaît pas dans `git diff` ; les fichiers de
      données ne sont pas comparés (⑨ de `fichiers_du_jeu`).
    ⑩ EFFET — Lit les fichiers ; lance git (lecture seule).
    ⑪ TERMINAISON — Bornée : chaque git à 60 s ; un de mes appels peut-il ne pas revenir ? Non (délai).
      [sort: non]
    """
    refus, par_commit = [], {}
    for ch in chemins:
        with open(ch, encoding="utf-8") as f:
            marques = [l[len("CODE JOUÉ "):].strip() for l in f.read().splitlines() if l.startswith("CODE JOUÉ ")]
        voisin = os.path.join(os.path.dirname(os.path.abspath(ch)), "RESULTAT.json")
        pointe = None
        if os.path.isfile(voisin):
            try:
                with open(voisin, encoding="utf-8") as f:
                    pointe = json.load(f).get("pointe_jouee")
            except (OSError, ValueError, AttributeError) as x:
                refus.append("%s : RESULTAT.json voisin illisible (%s)" % (ch, x))
                continue
        if len(marques) > 1:
            refus.append("%s : %d lignes « CODE JOUÉ » (attendu 1)" % (ch, len(marques)))
            continue
        ecrite = marques[0] if marques and marques[0] != "inconnu" else None   # « inconnu » : voir ⑨ de `code_joue`
        if ecrite and pointe and ecrite != pointe:
            refus.append("%s : la sortie dit « CODE JOUÉ %s », son RESULTAT.json dit %s" % (ch, ecrite, pointe))
            continue
        marque = ecrite or pointe
        if not marque or not re.fullmatch(r"[0-9a-f]{40}", str(marque)):
            refus.append("%s : code joué inconnu (%r) — ni ligne « CODE JOUÉ » propre, ni RESULTAT.json voisin : la "
                         "sortie ne peut pas être rattachée au code de la pointe" % (ch, marque))
            continue
        par_commit.setdefault(marque, []).append(ch)
    for commit, chs in sorted(par_commit.items()):
        try:
            e = git(["git", "-C", racine, "cat-file", "-e", commit + "^{commit}"], capture_output=True, text=True,
                    timeout=60)
            d = git(["git", "-C", racine, "diff", "--name-only", commit, "--"] + list(fichiers), capture_output=True,
                    text=True, timeout=60) if e.returncode == 0 else None
        except (OSError, subprocess.SubprocessError) as x:
            refus.append("git impossible sur %s : %s" % (racine, x))
            continue
        if d is None:
            refus.append("commit joué %s inconnu du dépôt %s (%d sortie(s)) : impossible de le comparer à la pointe"
                         % (commit[:12], racine, len(chs)))
        elif d.returncode != 0:
            refus.append("git diff en échec sur %s : %s" % (commit[:12], (d.stderr or "")[:200]))
        elif d.stdout.strip():
            refus.append("%d sortie(s) jouée(s) sur %s, AUTRE CODE que la pointe : les fichiers du jeu diffèrent — %s"
                         % (len(chs), commit[:12], ", ".join(d.stdout.split())))
    return refus


def lire_les_cribles(chemins):
    """Relit les lignes « CRIBLE {json} » des sorties.

    ① RÔLE — Compter les candidats criblés (le dénominateur de la sélection).
    ② CONTEXTE D'APPEL — `assembler` ; les épreuves.
    ③ ENTRÉE — `chemins` : chemins de SORTIE.txt.
    ④ CONDITIONS D'ENTRÉE — Fichiers lisibles.
    ⑤ SORTIE — UNE valeur : la liste des dictionnaires « CRIBLE ».
      [rend: 1]
    ⑥ TRAITEMENT — garder les lignes qui commencent par « CRIBLE », décoder ; un doublon (même graine, même dérive) lève.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une tranche rejouée ne doit pas compter deux fois.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend ou lève ValueError.
      [sort: non]
    """
    out, vus = [], set()
    for ch in chemins:
        with open(ch, encoding="utf-8") as f:
            for l in f:
                if l.startswith("CRIBLE "):
                    d = json.loads(l[7:])
                    cle = (d["graine"], d["derive"])
                    if cle in vus:
                        raise ValueError("candidat en double : %r (%s)" % (cle, ch))
                    vus.add(cle)
                    out.append(d)
    return out


# A-1395 (décision de Jean-Luc du 11-12-2026 à 13h00, mot exact « 1 ») : la colonne « dsr_auteurs » du banc B2 et la
# confrontation « dsr_a1239 ≠ dsr_auteurs → code 1 » sont RETIRÉES. La colonne était une copie de « dsr_a1239 » (la
# variable `m` réécrasée par le calcul A-1239 dans `_jouer_une_idee` du banc B2 ; défaut PC-3 du RELU PRÉPARATOIRE de
# Cowork) ; la confrontation valait 0 par construction et ne pouvait jamais rougir. Un faux contrôle est pire qu'aucun.
NOTE_SUR_LA_COLONNE_RETIREE = ("Colonne « dsr_auteurs » RETIRÉE (A-1395, Jean-Luc, 11-12-2026 13h00) : c'était une copie du "
                               "calcul publié A-1239 ; aucune confrontation des deux n'est faite ici. La comparaison au "
                               "Sharpe dégonflé des auteurs attend un seuil d'écart décidé par Jean-Luc.")
CALCULS_COMPARES = (("calcul publié (Sharpe dégonflé, en vigueur A-1239)", "dsr_a1239"),
                    ("calcul A (gain > 0 à 0,05 ÷ k)", "gain_zero"))


def assembler(idees, cribles, echecs=0):
    """Rend le tableau du banc des tricheurs (texte) et le code de sortie ; deux valeurs.

    ① RÔLE — Dire, pour les tricheurs ARRIVÉS au juge, combien chaque calcul du contrôle 1 en valide, AU RÉGLAGE EN
      SERVICE (filtre large et PBO lus au fichier des seuils au moment du jeu), puis, pour comparer au banc B2 du
      10-12-2026, à la largeur LARGEUR_DU_TABLEAU_B2 (0,1) ; avec la fourchette de Wilson ; et le même compte pour le
      contrôle 1 SEUL.
    ② CONTEXTE D'APPEL — `main --assembler` ; les épreuves (E6).
    ③ ENTRÉE — `idees` : lignes « IDEE » relues (`B.lire_les_idees`) · `cribles` : lignes « CRIBLE » · `echecs` : nombre
      de lignes « ÉCHEC » vues.
    ④ CONDITIONS D'ENTRÉE — Chaque idée porte la marque MARQUE, θ = 0, le banc B2 et « tricheur »/« en_service ».
    ⑤ SORTIE — DEUX valeurs : le texte ; le code (0 : mesure complète · 1 : colonne de calcul absente d'une version
      jugée (`B.refus_des_colonnes_absentes`, A-1395 : texte de refus, aucun tableau), échec relevé, aucune idée jouée, idée hors
      banc, réglages en service différents entre idées, ou AUCUN tricheur arrivé au réglage en service — une mesure
      sans tricheur n'a pas tourné, R-734).
      [rend: 2]
    ⑥ TRAITEMENT — pour chaque réglage (en service, puis 0,1 avec la même PBO) : arrivés = idées dont au moins une
      version est envoyée à cette largeur ; validées = `B.decider(idée, None, largeur, calcul, PBO)` non vide (toute la
      grille : PBO, contrôle 1, jour au hasard 30 %, types, Kelly) ; contrôle 1 seul = au moins une version jugée où
      le calcul dit PASSE ; par marché puis réunis ; fourchettes `B._wilson` ; puis NOTE_SUR_LA_COLONNE_RETIREE.
    ⑦ UNITÉ — Comptes d'idées ; pour cent.
    ⑧ POURQUOI — A-1379 ③ ; consigne du Chat du 10-12-2026 à 18h22 (chiffres au réglage en service, et à 0,1 pour
      comparer).
    ⑨ CE QUI CLOCHE — La règle de lecture (fourchettes comparées) appartient à Jean-Luc : le tableau ne la tranche pas.
      La confrontation « dsr_a1239 ≠ dsr_auteurs » (code 1 si écart) a été RETIRÉE le 11-12-2026 (A-1395, décision
      de Jean-Luc à 13h00) : « dsr_auteurs » était une copie de « dsr_a1239 », l'écart valait 0 par construction
      (Cowork, PC-3 : retirer « if ecart: code = 1 » laissait toutes les épreuves vertes). L'épreuve E11 exige que la
      colonne reste absente et que la sortie le dise.
      La sélection (crible) ne dépend pas de la largeur : les arrivés diffèrent d'une largeur à l'autre, les candidats
      non.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    refus = B.refus_des_colonnes_absentes(idees, tuple(c for _n, c in CALCULS_COMPARES) + B.COLONNES_DE_LA_GRILLE
                                          + B.COLONNES_LUES_EN_PLUS)
    if refus:   # R-708 : le test unique du banc B2 ; A-1395 : une colonne absente refuse, jamais « non PASSE »
        return B.texte_du_refus_de_mesure(refus), 1
    code = 1 if echecs else 0
    lignes = ["BANC DES TRICHEURS (A-1379 ③) — simulation uniquement", ""]
    sel1 = "1. LA SÉLECTION — candidats criblés %d · passent le crible %d · joués en entier %d · échecs %d" % (
        len(cribles), sum(1 for c in cribles if c["passe"]), len(idees), echecs)
    if not idees:
        lignes += [sel1, "AUCUN TRICHEUR JOUÉ : la mesure n'a pas tourné (code 1)."]
        return "\n".join(lignes), 1
    hors = [d for d in idees if (d.get("tricheur") or {}).get("marque") != MARQUE or d.get("talent") != 0.0
            or d.get("banc") != "B2"]
    regs = {json.dumps((d.get("tricheur") or {}).get("en_service"), sort_keys=True) for d in idees}
    if hors or len(regs) != 1 or regs == {"null"}:
        lignes.append("REFUS : %d idée(s) hors du banc des tricheurs ; réglages en service lus : %s" % (len(hors),
                                                                                                  sorted(regs)))
        return "\n".join(lignes), 1
    reg = json.loads(regs.pop())
    lignes += [sel1, "   EN SERVICE (lu au jeu) : filtre large %g (colonne %s), PBO maximale %g" % (
        reg["largeur"], reg["colonne"], reg["pbo"]), ""]
    reglages = [("AU RÉGLAGE EN SERVICE", reg["colonne"])]
    if B.LARGEUR_DU_TABLEAU_B2 != reg["colonne"]:
        reglages.append(("POUR COMPARER AU BANC B2 (largeur du tableau B2)", B.LARGEUR_DU_TABLEAU_B2))
    for n_r, (titre, L) in enumerate(reglages, start=2):
        arr = [d for d in idees if d["par_largeur"][L]["envoyees"]]
        lignes.append("%d. %s — filtre large %s, PBO ≤ %g · tricheurs ARRIVÉS AU JUGE : %d" % (n_r, titre, L, reg["pbo"],
                                                                                           len(arr)))
        lignes.append("| marché | arrivés | calcul | grille entière | contrôle 1 seul |")
        lignes.append("|---|---|---|---|---|")
        for nom_m, sel in [("dérive %g" % dr, [d for d in arr if d["derive"] == dr])
                           for dr in sorted({d["derive"] for d in arr})] + [("réunis", arr)]:
            for nom_c, c in CALCULS_COMPARES:
                v = sum(1 for d in sel if B.decider(d, None, L, c, reg["pbo"]))
                c1 = sum(1 for d in sel if any(j.get(c) == "PASSE" for j in d["par_largeur"][L]["juge"].values()))
                lignes.append("| %s | %d | %s | %s | %s |" % (nom_m, len(sel), nom_c, B._wilson(v, len(sel)),
                                                              B._wilson(c1, len(sel))))
        js = [j for d in arr for j in d["par_largeur"][L]["juge"].values()]
        lignes.append("   versions jugées %d · publié PASSE %d · calcul A PASSE %d"
                      % (len(js), sum(1 for j in js if j.get("dsr_a1239") == "PASSE"),
                         sum(1 for j in js if j.get("gain_zero") == "PASSE")))
        lignes.append("")
        if L == reg["colonne"] and not arr:
            lignes.append("AUCUN TRICHEUR ARRIVÉ AU JUGE : la mesure n'a pas tourné (code 1).")
            code = 1
    lignes.append(NOTE_SUR_LA_COLONNE_RETIREE)
    lignes.append("Règle de lecture (A-1379, fixée avant la mesure) : comparer les fourchettes de la colonne « grille "
                  "entière » au réglage en service ; c'est Jean-Luc qui tranche.")
    return "\n".join(lignes), code


# ─────────────────────────────────────────────────────────────────────
# LES TRICHEURS EN GRAPPES — le contrôle 2 éprouvé sur des achats de plusieurs jours de suite (A-1471, 13-12-2026)
# ─────────────────────────────────────────────────────────────────────
# LE SENS : les tricheurs d'A-1379 tirent leurs signaux INDÉPENDAMMENT ; ils ne fabriquent donc jamais des achats de
# plusieurs jours de suite, le cas où le contrôle 2 fuyait (économètre neuf du 13-12-2026 : « 0 sur 176 ne dit rien de
# ce cas »). Cette section, demandée par Jean-Luc le 13-12-2026 à 12h51 (« 1 », épreuve E4 de l'expert), joue des
# stratégies SANS talent qui achètent EN GRAPPES dans un marché FICTIF à deux types (calme, agité), les passe au VRAI
# contrôle 2 (`MODULE_JUGEMENT.etalon_hasard` mode « meme_type » puis `MODULE_CONTROLE_2_DU_HASARD.mesurer_le_hasard`)
# et compte la part rejetée à tort au seuil 0,05. Le monde est celui de l'économètre et du superviseur R-759 du
# 13-12-2026 (/tmp/SUPERVISEUR_C2/sim_superviseur.py, recopié dans ses chiffres : 2 types, 20 valeurs, horizon 10
# séances, frais 0,45 %). SIMULATION UNIQUEMENT : aucun cours réel, aucun ordre.
T_DU_MONDE_EN_GRAPPES = 1336        # séances du monde fictif (celles de l'économètre)
VALEURS_DU_MONDE_EN_GRAPPES = 20
HORIZON_DU_MONDE_EN_GRAPPES = 10    # séances ; la sortie se fait à l'horizon, sauf au stop dans `cas_du_stop`
# Le monde FICTIF en grappes de l'économètre (A-1380 ③) : ses frais, en fraction, ne sont PAS un tarif — ils
# n'entrent dans aucune opération réelle. Rangés dans un dictionnaire déclaré à l'exemption du garde-fou des frais
# (CONTRATS_DES_FICHIERS.EXEMPTIONS_DU_GARDE_FOU_DES_FRAIS) : défaut M-5 de Cowork, RELU 643f7175d du 14-12-2026.
MONDE_EN_GRAPPES = {"frais": 0.0045}
ACHATS_PAR_STRATEGIE = 40
CAS_EN_GRAPPES = ("meme_jour_1", "meme_jour_5", "meme_jour_10", "grappe_indep_5", "grappe_indep_10",
                  "grappe_meme_5", "grappe_meme_10", "chaine_3")


def monde_en_grappes(rng):
    """Fabrique UN marché fictif à deux types de marché (calme, agité), 20 valeurs.

    ① RÔLE — Le monde où le contrôle 2 est calibré (A-1471, épreuves E1, E3, E4).
    ② CONTEXTE D'APPEL — `taux_du_controle_2`.
    ③ ENTRÉE — `rng` : un `numpy.random.Generator`.
    ④ CONDITIONS D'ENTRÉE — numpy présent.
    ⑤ SORTIE — DEUX valeurs : les types (tableau d'entiers 0 calme / 1 agité, un par séance) et les log-cours cumulés
      (T + 1 lignes × 20 valeurs).
      [rend: 2]
    ⑥ TRAITEMENT — chaîne de Markov des types (calme → agité 1 %, agité → calme 4 % par séance) ; rendement du marché
      gaussien par type (calme : +0,03 % ± 0,8 % ; agité : −0,09 % ± 2,0 %) ; plus un bruit propre de ± 1,2 % par valeur.
    ⑦ UNITÉ — Rendements en fractions par séance.
    ⑧ POURQUOI — Le même monde que l'économètre et le superviseur du 13-12-2026 : leurs chiffres restent comparables.
    ⑨ CE QUI CLOCHE — Gaussien, sans queues épaisses (rappel de l'économètre).
    ⑩ EFFET — Avance `rng`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import numpy as np
    T, S = T_DU_MONDE_EN_GRAPPES, VALEURS_DU_MONDE_EN_GRAPPES
    reg = np.zeros(T, int)
    r = 0
    for t in range(T):
        if r == 0 and rng.random() < 0.01:
            r = 1
        elif r == 1 and rng.random() < 0.04:
            r = 0
        reg[t] = r
    mm = np.where(reg == 0, rng.normal(0.0003, 0.008, T), rng.normal(-0.0009, 0.020, T))
    ret = mm[:, None] + rng.normal(0, 0.012, (T, S))
    return reg, np.vstack([np.zeros(S), np.cumsum(np.log1p(ret), axis=0)])


def motif_en_grappes(cas, rng, debut, fin, gain=None, talent=0.0):
    """Rend les achats (séance du signal, valeur) d'UNE stratégie du cas `cas`, signaux dans [debut, fin).

    ① RÔLE — Fabriquer les formes d'achats où le contrôle 2 doit tenir son seuil (A-1471, E1).
    ② CONTEXTE D'APPEL — `taux_du_controle_2`.
    ③ ENTRÉE — `cas` : un nom de CAS_EN_GRAPPES · `rng` · `debut`, `fin` : rangs de séance · `gain` : la matrice
      (séance du signal × valeur) des gains nets d'un achat, lue seulement si `talent` > 0 · `talent` : la part des
      grappes où la stratégie choisit la meilleure valeur (elle LIT l'avenir : c'est la stratégie à talent CONNU d'E3).
    ④ CONDITIONS D'ENTRÉE — `fin − debut` assez grand pour 40 achats.
    ⑤ SORTIE — UNE valeur : la liste de 40 couples (séance du signal, indice de valeur).
      [rend: 1]
    ⑥ TRAITEMENT — meme_jour_m : 40 ÷ m jours tirés sans remise (comme l'économètre : deux jours proches forment
      alors une grappe, ce qui est le cas réel), m valeurs différentes par jour ·
      grappe_indep_L : 40 ÷ L grappes de L jours consécutifs, une valeur tirée chaque jour · grappe_meme_L : la MÊME
      valeur les L jours · chaine_G : 40 achats, un tous les G jours (une seule longue grappe).
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Les cinq cas du superviseur R-759 du 13-12-2026 et les trois de l'économètre (même jour 1, 5, 10).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Avance `rng`.
    ⑪ TERMINAISON — La boucle de tirage des débuts s'arrête dès que les grappes sont séparées ; très probable à
      chaque tour sur 1 336 séances (40 achats) ; bornée à 10 000 tours, puis ValueError.
      [sort: non]
    """
    import numpy as np
    H = HORIZON_DU_MONDE_EN_GRAPPES
    S = VALEURS_DU_MONDE_EN_GRAPPES

    def choisir(j, exclus=()):
        """Choisit UNE valeur pour un achat au signal j : au hasard, ou la meilleure (talent) avec la probabilité `talent`.

        ① RÔLE — Le choix de la valeur d'un achat.
        ② CONTEXTE D'APPEL — `motif_en_grappes`.
        ③ ENTRÉE — `j` : séance du signal · `exclus` : valeurs déjà prises ce jour-là.
        ④ CONDITIONS D'ENTRÉE — au moins une valeur libre.
        ⑤ SORTIE — UNE valeur : l'indice de la valeur.
          [rend: 1]
        ⑥ TRAITEMENT — tirage ; avec talent, tri par gain futur.
        ⑦ UNITÉ — —.
        ⑧ POURQUOI — E3 a besoin d'une stratégie à talent CONNU.
        ⑨ CE QUI CLOCHE — le talent lit l'avenir (voulu).
        ⑩ EFFET — Avance `rng`.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        if talent and rng.random() < talent:
            ordre = [s for s in np.argsort(-gain[j]) if s not in exclus]
            return int(ordre[0])
        libres = [s for s in range(S) if s not in exclus]
        return int(libres[rng.integers(len(libres))])
    if cas.startswith("chaine"):
        G = int(cas.split("_")[1])
        d0 = int(rng.integers(debut, fin - ACHATS_PAR_STRATEGIE * G))
        return [(d0 + i * G, choisir(d0 + i * G)) for i in range(ACHATS_PAR_STRATEGIE)]
    if cas.startswith("meme_jour"):
        m, L = int(cas.split("_")[2]), 1
    else:
        m, L = 1, int(cas.split("_")[2])
    n_g = ACHATS_PAR_STRATEGIE // (m * L)
    for _ in range(10000):
        deb = np.sort(rng.choice(np.arange(debut, fin - L - H), n_g, replace=False))
        if n_g == 1 or cas.startswith("meme_jour") or np.all(np.diff(deb) > L + H):
            break
    else:
        raise ValueError("motif_en_grappes : pas de grappes séparées trouvées (%s)" % cas)
    achats = []
    for d in deb:
        d = int(d)
        s0 = choisir(d)
        for i in range(L):
            pris = []
            for _k in range(m):
                s = s0 if (cas.startswith("grappe_meme") or (i == 0 and _k == 0)) else choisir(d + i, pris)
                pris.append(s)
                achats.append((d + i, s))
    return achats


def taux_du_controle_2(cas, n_strategies, n_tirages, graine, talent=0.0, periode_jugee=None, crible=False):
    """Rend la part des stratégies du cas `cas` que le VRAI contrôle 2 rejette (p < 0,05), et le détail.

    ① RÔLE — LE banc de calibrage du contrôle 2 (A-1471) : E1 (taille du test : sans talent, la part doit rester près
      de 0,05), E3 (puissance : avec talent, elle doit monter), E4 (tricheurs en grappes : criblés sur les 70 %,
      jugés sur les 30 %).
    ② CONTEXTE D'APPEL — l'épreuve TAILLE de tests/EPREUVES_DE_LA_METEO_EGALE_Lun_28-12-2026.py ; à la main.
    ③ ENTRÉE — `cas` (CAS_EN_GRAPPES) · `n_strategies` : entier ≥ 1 · `n_tirages` : tirages du hasard par stratégie ·
      `graine` · `talent` : voir `motif_en_grappes` · `periode_jugee` : None (tout le monde) ou la fraction finale
      jugée (0,3 : les 30 %) · `crible` : vrai → seules les stratégies dont le gain sur la partie NON jugée (les
      70 %) est positif sont jugées, comme les tricheurs d'A-1379 (« l'idée sans talent qui a eu de la chance »).
    ④ CONDITIONS D'ENTRÉE — Les modules du dépôt importables depuis programmes/.
    ⑤ SORTIE — UNE valeur : {cas, n (stratégies jugées avec un p), rejet_05, rejet_01, inconnus (raisons comptées)}.
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque stratégie : un monde neuf ; ses achats (`motif_en_grappes`) ; chaque achat joué par la
      mécanique fictive `entree` (achat à la séance j, sortie à j + horizon, date de sortie RÉELLE, frais) ; le hasard
      à météo égale par `etalon_hasard` en mode « meme_type », avec un découpage du jour même fictif ; p par `mesurer_le_hasard` (le
      VRAI chemin, gardes comprises) ; compter p < 0,05 et p < 0,01.
    ⑦ UNITÉ — Parts (fractions) ; gains en euros pour 100 000 €.
    ⑧ POURQUOI — Décision de Jean-Luc du 13-12-2026 à 12h51 (« 1 ») : le calibrage du contrôle 2 doit être REJOUABLE
      au dépôt et ROUGIR si une part sort de [0,03 ; 0,08] (l'économètre : « n'est rejoué par aucune épreuve du dépôt »).
    ⑨ CE QUI CLOCHE — ① Monde gaussien. ② L'écart-type de Monte-Carlo vaut √(0,05 × 0,95 ÷ n) : 0,011 pour n = 400 ;
      avec peu de stratégies la borne [0,03 ; 0,08] peut rougir par hasard (graine fixe : le résultat est rejouable
      à l'identique). ③ Le seuil réel 0,05 ÷ k (queue) n'est pas mesuré ici.
    ⑩ EFFET — Aucun fichier ; calcul.
    ⑪ TERMINAISON — Bornée par n_strategies × n_tirages × achats ; aucun réseau.
      [sort: non]
    """
    import types as _types
    import numpy as np
    import MODULE_JUGEMENT as J
    import MODULE_CONTROLE_2_DU_HASARD as C2
    rng = np.random.default_rng(graine)
    T, S, H = T_DU_MONDE_EN_GRAPPES, VALEURS_DU_MONDE_EN_GRAPPES, HORIZON_DU_MONDE_EN_GRAPPES
    dates = ["D%05d" % i for i in range(T + 1)]
    noms = ["V%02d" % s for s in range(S)]
    coupe = int(T * (1 - periode_jugee)) if periode_jugee else 0
    periode = (dates[coupe], dates[T]) if periode_jugee else None
    rej05 = rej01 = n = 0
    inconnus = {}
    for k in range(n_strategies):
        reg, cum = monde_en_grappes(rng)
        nb = T - H
        cours = {v: [{"date": dates[i], "open": float(np.exp(cum[i, s])), "close": float(np.exp(cum[i, s]))} for i in range(T + 1)]
                 for s, v in enumerate(noms)}      # un seul cours par séance dans ce monde
        gain = np.expm1(cum[1 + H:1 + H + nb] - cum[1:1 + nb]) - MONDE_EN_GRAPPES["frais"]  # signal d → achat d+1

        def entree(v, j, cum=cum):
            """Joue UN achat fictif : achat à la séance j, sortie à j + horizon, frais du monde.

            ① RÔLE — La mécanique d'achat-sortie du monde fictif.
            ② CONTEXTE D'APPEL — `taux_du_controle_2` (les vrais achats) et `etalon_hasard` (les achats tirés).
            ③ ENTRÉE — `v` : « Vnn » · `j` : séance d'achat · `cum` : les log-cours cumulés du monde (lié à la création).
            ④ CONDITIONS D'ENTRÉE — —.
            ⑤ SORTIE — UNE valeur : {net, date_sortie, motif} ou None si j + horizon dépasse le monde.
              [rend: 1]
            ⑥ TRAITEMENT — rendement log cumulé, frais retranchés.
            ⑦ UNITÉ — euros pour 100 000 €.
            ⑧ POURQUOI — Date de sortie RÉELLE : la grappe se lit sur les détentions (A-1471).
            ⑨ CE QUI CLOCHE — sortie toujours à l'horizon (pas de stop).
            ⑩ EFFET — Aucun.
            ⑪ TERMINAISON — Rend la main.
              [sort: non]
            """
            if j + H > T:
                return None
            s = int(v[1:])
            g = float(np.expm1(cum[j + H, s] - cum[j, s]) - MONDE_EN_GRAPPES["frais"])
            return {"net": 100000 * g, "date_sortie": dates[j + H], "motif": "HORIZON", "px": float(np.exp(cum[j + H, s]))}
        dec = _types.SimpleNamespace(jour_meme=True, nom="fictif",
                                     types={dates[i]: ("CALME" if reg[i] == 0 else "AGITE") for i in range(T)})
        if crible:
            avant = motif_en_grappes(cas, rng, 0, coupe - H - 2, gain, talent)
            if sum(gain[d, s] for d, s in avant) <= 0:
                continue
        achats = motif_en_grappes(cas, rng, coupe, nb - 1, gain, talent)
        ops = []
        for d, s in achats:
            o = entree(noms[s], d + 1)
            o.update({"date_signal": dates[d], "valeur": noms[s]})
            ops.append(o)
        rendu = J.etalon_hasard(ops, cours, noms, None, None, None, None, mode="meme_type", n_tirages=n_tirages,
                                graine=1000 + k, entree=entree, admis=lambda v, j: True, periode=periode,
                                decoupage=dec)
        m = C2.mesurer_le_hasard(ops, rendu)
        if m["valeur"] is None:
            inconnus[m["raison"][:60]] = inconnus.get(m["raison"][:60], 0) + 1
            continue
        n += 1
        rej05 += m["valeur"] < 0.05
        rej01 += m["valeur"] < 0.01
    return {"cas": cas, "n": n, "rejet_05": rej05 / n if n else None, "rejet_01": rej01 / n if n else None,
            "inconnus": inconnus}


def main(argv):
    """Joue une tranche, ou assemble des sorties.

    ① RÔLE — Point d'entrée.
    ② CONTEXTE D'APPEL — Voir ② de l'en-tête.
    ③ ENTRÉE — `argv` : « <racine> --tranche <i> <n> --candidats=<m> » (ou « --tranche=i/n ») ou « --assembler f1 … ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le code de sortie (0, 1, 2).
      [rend: 1]
    ⑥ TRAITEMENT — lire les arguments ; `jouer_la_tranche` ; ou, pour « --assembler » : `controler_les_tranches`
      (famille, n et m lus par `attendu_de_la_table`) et `controler_le_code_joue` (fichiers de `fichiers_du_jeu`) —
      un refus, ou un contrôle qui ne peut pas tourner, affiche « REFUS DE L'ASSEMBLAGE » et rend 1 sans tableau —
      puis `assembler`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La forme « --tranche {k} {n} » est celle qu'impose une famille de tranches de la table des épreuves.
      PC-1 et PC-2 (RELU PRÉPARATOIRE de Cowork, 11-12-2026) : un tableau tiré d'une famille incomplète, d'une tranche
      coupée ou d'un autre code que la pointe n'est pas une mesure de la pointe ; il n'est pas rendu du tout, pour
      qu'aucun chiffre faux ne soit recopié.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sur la sortie standard.
    ⑪ TERMINAISON — Rend le code.
      [sort: non]
    """
    if argv[:1] == ["--assembler"]:
        if len(argv) < 2:
            print("usage : --assembler SORTIE1.txt …")
            return 2
        racine = os.path.dirname(ICI)
        try:
            famille, n, m = attendu_de_la_table(racine)
            refus = controler_les_tranches(argv[1:], famille, n, m)
            refus += controler_le_code_joue(argv[1:], racine, fichiers_du_jeu(racine))
        except (OSError, ValueError, ImportError) as x:   # R-734 : un contrôle qui ne tourne pas refuse
            refus = ["contrôle des sorties impossible : %s: %s" % (type(x).__name__, x)]
        if refus:
            print("REFUS DE L'ASSEMBLAGE (PC-1, PC-2 du 11-12-2026) — aucun tableau n'est rendu :")
            for r in refus:
                print("  · " + r)
            return 1
        idees, echecs = B.lire_les_idees(argv[1:])
        texte, code = assembler(idees, lire_les_cribles(argv[1:]), echecs)
        print(texte)
        return code
    argv = list(argv)
    if "--tranche" in argv:
        r = argv.index("--tranche")
        if len(argv) < r + 3:
            print("usage : --tranche i n")
            return 2
        argv[r:r + 3] = ["--tranche=%s/%s" % (argv[r + 1], argv[r + 2])]
    pos = [a for a in argv if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) for a in argv if a.startswith("--") and "=" in a)
    mal = [a for a in argv if a.startswith("--") and ("=" not in a or a[2:].split("=", 1)[0] not in ("tranche", "candidats"))]
    if len(pos) != 1 or mal or "tranche" not in opts or "candidats" not in opts:
        print("usage : BANC_DES_TRICHEURS.py <racine> --tranche i n --candidats=m · ou --assembler SORTIE…")
        return 2
    try:
        i, n = (int(x) for x in opts["tranche"].split("/"))
        m = int(opts["candidats"])
        candidats_de_la_tranche(m, i, n)
    except ValueError as x:
        print("arguments illisibles : %s" % x)
        return 2
    return jouer_la_tranche(pos[0], i, n, m, ecrire=lambda s: print(s, flush=True))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
