#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_CONTRAT_DE_STRATEGIE_Jeu_19-11-2026.py — Jeu 19-11-2026 (Paris). EN ESSAI · épreuve. Simulation uniquement.

LE SENS EN TÊTE. Éprouve le CONTRAT DE STRATÉGIE (BACKLOG A-923 ; A-925, décision de Jean-Luc du 19-11-2026 à 19h23 :
« écrire le contrat », étape 1 de l'étude du 19-11-2026) : `CONTRAT_DE_STRATEGIE`, `manques_du_contrat` et
`avis_du_contrat` de programmes/CONTRATS_DES_FICHIERS.py, et leurs deux branchements à l'entrée de la chaîne —
PREPARER ⓪ (programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py) et la porte du juge
(`porte_du_juge` de programmes/VERIFIER_LA_CHAINE.py). Les fiches éprouvées sont de VRAIES lignes du registre
(R-732) ; tout se joue sur des COPIES sous <travail>, jamais sur le dépôt. Puis deux SABOTAGES du contrat, qui
doivent rougir, et redevenir verts une fois retirés (R-731 : une épreuve qui reste verte quand on retire ce qu'elle
teste est une décoration).

USAGE
    python3 -B tests/EPREUVES_DU_CONTRAT_DE_STRATEGIE_Jeu_19-11-2026.py <source> [<travail>] [--sabotages=S1,S9b,...]
    --sabotages= (20-11-2026) : ne poser que les sabotages nommés (premier mot de leur nom) ; la sonde intacte est
    toujours jouée. Raison : la série entière approche les dix minutes (mesure dans echanges/A_RELIRE.md) ; deux
    moitiés se jouent chacune sous ce plafond.
    <source> : la racine d'un worktree du dépôt ; <travail> : un dossier qui n'existe pas encore, absolu ou relatif
    au dossier courant (sur GitHub, tests/LANCEMENT_DES_EPREUVES.json le donne relatif à la copie jouée).
    <travail> omis (21-11-2026) : l'épreuve fabrique elle-même un dossier jetable (sous /dev/shm s'il existe, sinon
    dans le dossier temporaire du système) et l'efface en sortant. Raison : la certification de nuit
    (programmes/CERTIFIER_LA_VERSION.py, `lister_les_epreuves`) lance chaque tests/*.py avec la seule copie en
    argument ; sans ce mode, l'épreuve rendait 2 chaque nuit (passage 44852703801).

① RÔLE — Prouver que le contrat laisse passer les fiches complètes, refuse les autres en NOMMANT chaque case, donne un
  avis sans refuser sur ce que Jean-Luc n'a pas tranché, et qu'il est branché à ⓪ et à la porte du juge.
② CONTEXTE D'APPEL — À la main (le Chat, le relecteur). Aucune tâche automatique.
③ ENTRÉE — La ligne de commande (USAGE). Avec « --sonde <programmes> <A> <B> <C> <D> <E> <F> <G> » : appel interne, en
  sous-processus.
④ CONDITIONS D'ENTRÉE — <travail> n'existe pas ; <source> porte programmes/, donnees/ et donnees/combinatoires/.
⑤ SORTIE — UNE valeur, le code : 0 tout tient (épreuves vertes, sabotages rouges puis verts) · 1 une épreuve ou un
  sabotage ne se comporte pas comme attendu · 2 une épreuve n'a pas pu tourner (R-734).
⑥ TRAITEMENT — ① copies : A (programmes/ et les fichiers de donnees/ du premier niveau, plus combinatoires/), B (= A,
  la ligne AIR 2025 retirée de VALEURS_TTF.csv), C (= A sans référentiel), D (= A sans MODULE_POSITIONS.py), E (= A,
  C5E10-OBS-V1 réécrite au registre avec l'univers « TTE,ZZZ », et C5E10-QA-V1 avec sl « sans stop »), F (= A sans VALEURS_TTF.csv, C5E10-QA-V1 réécrite au
  registre MARQUÉE de moulinette, journal de sa chaîne vide), G (= A, pour E22, E25, E26 et E27) · ② la sonde (E1 à E27) sur les
  copies intactes : tout vert · ③ sabotage S1 (`manques_du_contrat` rend toujours []) : rouge attendu, puis retiré : vert ·
  ④ sabotage S2 (le contrôle de l'univers retiré) : rouge attendu, puis retiré : vert · ④bis sabotage S3 (la case
  d'un refus cherchée parmi TOUTES les cases, défaut trouvé par l'auteur le 19-11-2026) : E8b rouge, puis vert ·
  ④ter sabotages S4 à S8 (relecteur neuf du 19-11-2026 : I2, M1, M3, M2 ③), chacun EXACTEMENT ses épreuves rouges
  (S4 → E6b, S5 → E13, S6 → E14 et E17, S7 → E15 et E24, S8 → E5b), puis tout vert retiré · ④quater sabotages S9 à S15
  (RELU e77edfacf du 20-11-2026 : SB, M4, M5 ; S9 → E16, S9b → E16, E20 et E24, S10 → E17, S11 → E18, S12 → E19, S13 → E20,
  S14 → E20, E21 et E23 (E20 depuis le 20-11-2026 : elle exige UNE seule version refusée), S15 → E22,
  S16 → E23), posés dans CHAQUE copie qui porte le fichier saboté · ④quinquies S17 et S18 (RELU 33ee384ae du
  20-11-2026 : M3, M1 ; S17 → E20, S18 → E24) · ④sexies S19 (même RELU, M2 : le chemin gardé du référentiel
  non résolu ; S19 → E25) · ④septies S20 et S21 (relecteur neuf du tour 5, 20-11-2026 : MS1, la clé de la
  mémoire non résolue, S20 → E26 ; MS2, la table du référentiel gardée au lieu d'être relue, S21 → E27) · ⑤ bilan.
⑦ UNITÉ — —
⑧ POURQUOI — R-731 ; consigne du Chat du 19-11-2026 (A-925) : « les fiches complètes du registre passent (dis
  lesquelles) ; C5-EI-RETEST refusée avec ses cases ; MA200-S1 (univers « A TRANCHER ») refusée sur l'univers ; un
  « +150% » donne un avis ; sabotages : manques_du_contrat rendant toujours une liste vide → rouge ; contrôle de
  l'univers retiré → rouge ; chacun redevient vert retiré ».
⑨ CE QUI CLOCHE — ① La liste des fiches complètes (E1) est celle du registre du 19-11-2026 : un registre qui change
  la fait rougir — c'est voulu, la liste est une mesure à relire, pas une règle. ② E12 (porte du juge) neutralise
  `VERIFIER_LA_CHAINE.motifs` dans la sonde pour isoler le contrat : la chaîne elle-même est éprouvée par
  tests/EPREUVES_ENCHAINER_LA_MOULINETTE_Jeu_19-11-2026.py. ③ Les clauses du module de signal (étude A.3) ne sont pas
  éprouvées : elles ne sont pas au contrat d'entrée.
⑩ EFFET — Écrit sous <travail> seulement (copies, sorties de PREPARER).
⑪ TERMINAISON — Chaque programme lancé par la sonde est borné à 300 s, chaque sonde à 600 s. Durée mesurée le
  20-11-2026 : voir echanges/A_RELIRE.md. [sort: oui — code]
"""
import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
# LE CHEMIN DU REGISTRE DES STRATÉGIES SE LIT AU CONTRAT, jamais recopié ici (R-708 : deux écritures d'une même chose
# divergent toujours ; garde-fou G1 de tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py, réparé le
# 21-12-2026). Le contrat du dépôt de cette épreuve est chargé sous un nom propre, sans toucher sys.path ni
# sys.modules : un `import CONTRATS_DES_FICHIERS` fait plus loin depuis une copie reste celui de la copie.
import importlib.util as _iu_du_registre  # noqa: E402
_spec_du_registre = _iu_du_registre.spec_from_file_location("_contrat_du_registre", os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "programmes", "CONTRATS_DES_FICHIERS.py"))
_contrat_du_registre = _iu_du_registre.module_from_spec(_spec_du_registre)
_spec_du_registre.loader.exec_module(_contrat_du_registre)
REGISTRE_DES_STRATEGIES = _contrat_du_registre.REGISTRE_DES_STRATEGIES     # « donnees/<nom du registre> »
PREP = "programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py"
CONTRATS = "programmes/CONTRATS_DES_FICHIERS.py"
COMPLETES = ["IND-001-RETEST", "C5E10-QA-V1", "C5E10-OBS-V1", "C5-EI-PARAMS",   # mesurées le 19-11-2026
             "IND-003-RETEST",   # ajoutée le 21-12-2026 : fiche C-53 (Stochastique) entrée au registre par
# l'installation cf2e57695 ; E1 rougissait depuis sur main (passages 50859815452, ContratNuit et ContratSabot :
# « passent : [..., 'IND-003-RETEST'] »). Une fiche complète de plus est attendue : elle passe le contrat. LIMITE : la
# liste reste une énumération ; chaque fiche complète ajoutée au registre la fera rougir (A-1610).
             "FORCE-REL-252",    # ajoutée le 22-12-2026 : fiche C-35 (force relative), même cas que la précédente
             "CONNORS-RSI2-SOUS5",   # ajoutée le 24-12-2026 : fiche C-103 (RSI 2 jours de Connors), même cas
             "RETOUR-MOYENNE-200",   # ajoutée le 24-12-2026 : fiche C-288 (retour au-dessus de la moyenne 200 jours), même cas
             "PEU-LIQUIDES-60",   # ajoutée le 24-12-2026 : fiche C-282 (les moins faciles à revendre), même cas
             "CONNORS-RSI2-LIVRE",   # ajoutée le 25-12-2026 : fiche C-308 (achat et vente du livre de Connors), même cas
             # ajoutées le 26-12-2026 : le lot 1 du livre de Connors (C-104, C-107, C-110, C-327, C-328), même cas
             "CONNORS-RSI-CUMULE-LIVRE", "CONNORS-DOUBLE-7-LIVRE", "CONNORS-PLUS-BAS-10-LIVRE",
             "CONNORS-PLUS-BAS-10-MM200-LIVRE", "CONNORS-RSI3-CUMULE-LIVRE",
             "CONNORS-TROIS-BAISSES-LIVRE", "CONNORS-FIN-DE-MOIS-LIVRE",   # à date fixe, jouables depuis le 27-12-2026 (A-1666)
             "CONNORS-BAISSE-DE-PLUS-LIVRE",   # achat à prix fixé, même jour
             # ajoutées le 01-01-2027 : réserve préparée (C-128, C-256, C-209, C-288, C-282, C-114, C-35, C-298, C-86), même cas
             "AVIS-RELEVE-540", "NOUVELLE-VENDUE-252", "ABSORPTION-5", "RETOUR-MOYENNE-200-VENTE-MM200",
             "PEU-LIQUIDES-60-VENTE-20", "RETOUR-MOYENNE-20", "FORCE-REL-60", "FORCE-REL-21", "RSI14-SOUS-25",
             "ECART-ATTENDU-60",   # fiche C-203, du 28-12-2026 ; en dernier depuis le 01-01-2027 : sa note a reçu une ligne nouvelle
             # ajoutées le 01-01-2027 : les dix-huit anciennes stratégies de MODULE_SIGNAL_INDICATEURS.py, même cas
             "FLUX20-BANDE-BASSE", "FLUX14-CCI-SOUS-75", "FLUX14-MFI-BAS", "FLUX20-CCI-SOUS-50",
             "FLUX20-DEMARKER-BAS", "BOLLINGER-TRES-BAS", "BANDE-BASSE-TOUCHEE", "FLUX14-SEUL",
             "CCI20-REMONTE-100", "DOUBLE-SURVENTE-14", "FLUX14-BANDE-BASSE", "OBV-MONTE-COURS-BAISSE",
             "MFI14-REMONTE-20", "VARIATION10-POSITIVE", "FLUX20-SEUL", "FLUX20-MACD-NEGATIF",
             "FLUX20-RSI-SOUS-35", "FLUX20-STOCHASTIQUE-BAS",
             # ajoutées le 01-01-2027 : les treize idées différentes, même cas
             "PLUS-HAUT-20", "PLUS-HAUT-252", "VOLUME-FORT-50", "BOND-GROS-VOLUME",
             "CROISEMENT-50-200", "CROISEMENT-60-260", "ACTIONS-CALMES-252", "TENDANCE-PROPRE-252",
             "TSI-ACHATS-MM200", "MACD-FLUX-MM200", "ADX-HAUSSE-5", "MACD-REDEVIENT-POSITIF",
             "DRAPEAU-10-5"]
CASES_C5_EI_RETEST = {"univers", "tp", "sl", "horizon", "periode", "module_signal", "fonction_signal", "entree",
                      "donnees_demandees"}   # cas connu du 14-11-2026 : neuf cases
JOUER = "programmes/JOUER_LES_VERSIONS.py"
JUGE = "programmes/JUGE_DES_STRATEGIES.py"
COMBI_OBS = "donnees/combinatoires/COMBINATOIRE_C5E10-OBS-V1_E01.csv"
# Le bloc de `manques_du_contrat` qui lit puis écrit la mémoire du référentiel, à l'octet : S20 y remplace la clé
# résolue par la racine brute. Un bloc qui change dans le contrat fait lever « pas unique (0) » : l'épreuve le dit.
AVANT_MS1 = (
    '        f_ref = _REFERENTIELS_DU_CONTRAT.get(_os.path.realpath(racine))\n'
    '        if not f_ref or not _os.path.isfile(f_ref):\n'
    '            f_ref = J.trouver(racine, "REFERENTIEL_VALEURS")\n'
    '            if not f_ref:\n'
    '                raise ContratImpossible("référentiel des valeurs introuvable sous %s" % racine)\n'
    '            # LE CHEMIN GARDÉ EST RÉSOLU (M2 du RELU 33ee384ae, 20-11-2026) : la clé l\'est déjà ; un chemin non résolu\n'
    '            # passant par un lien lirait, une fois le lien re-pointé, le référentiel d\'une AUTRE racine (E25, S19).\n'
    '            f_ref = _os.path.realpath(f_ref)\n'
    '            _REFERENTIELS_DU_CONTRAT[_os.path.realpath(racine)] = f_ref\n')
# (nom, fichier saboté, texte d'avant, texte d'après, épreuves qui DOIVENT rougir — None : au moins une). Un sabotage
# nouveau (relecteur neuf du 19-11-2026, I2, M1, M3, M2 ③) nomme EXACTEMENT les épreuves qu'il fait rougir : il rougit
# pour SA raison, et pour elle seule.
SABOTAGES = (
    ("S1 manques_du_contrat rend toujours []", CONTRATS,
     '    import os as _os\n    if J is None:\n        import JUGE_DES_STRATEGIES as J\n    refus = []\n',
     '    return []\n    import os as _os\n    if J is None:\n        import JUGE_DES_STRATEGIES as J\n    refus = []\n', None),
    ("S2 contrôle de l'univers retiré", CONTRATS,
     '    if "univers" not in deja:\n        f_ref = _REFERENTIELS_DU_CONTRAT.get(_os.path.realpath(racine))',
     '    if False:\n        f_ref = _REFERENTIELS_DU_CONTRAT.get(_os.path.realpath(racine))', None),
    ("S3 attribution non bornée aux cases du contrôle", CONTRATS,
     '    for c in cases_du_controle:\n        m = _re.search',
     '    for c in CASES_DU_CONTRAT:\n        m = _re.search', None),
    # S4 (lot E1FIX, 02-12-2026) : le trou T2 est comblé dans `porte_0` (trois valeurs, tous les manques) et non plus
    # par un second appel du contrat ; le sabotage vise donc la porte : période mal formée → le seul motif de période.
    ("S4 porte_0 tait les autres manques d'une période mal formée (T2)", JUGE,
     '    manq = [] if _motif_periode is None else [_motif_periode]\n',
     '    if _motif_periode is not None:\n        return False, [_motif_periode], None\n    manq = []\n', {"E6b"}),
    ("S5 id vide accepté", CONTRATS,
     '        refus.append(("id", "aucun identifiant"))\n', '        pass\n', {"E13"}),
    ("S6 MODULE_POSITIONS absent : pas d'arrêt", CONTRATS,
     '                    raise ContratImpossible("MODULE_POSITIONS.py introuvable sous %s" % racine)\n',
     '                    return ["%s : %s" % r for r in refus]\n', {"E14", "E17"}),
    ("S7 JOUER ne passe plus la fiche relue au contrat (M3)", JOUER,
     '        refus_du_contrat = contrat.manques_du_contrat(fiche, base, J=J, mod_pos=mod_pos)\n',
     '        refus_du_contrat = []\n', {"E15", "E24"}),
    # (02-12-2026, lot UNIVERS2) la boucle des frais vit dans `frais_non_chiffrables` (même texte, moins indenté)
    ("S8 années sans liste dans VALEURS_TTF sautées (ancien choix des années, M2 ③)", CONTRATS,
     '            if d[:4] in manquent:\n',
     '            if d[:4] in manquent or d[:4] > "2026":\n', {"E5b"}),
    # (20-11-2026, RELU e77edfacf : SB, M4, M5) — chacun EXACTEMENT ses épreuves rouges.
    ("S9 JOUER avale ContratImpossible (SB)", JOUER,
     '        print("ARRÊT : le contrat de stratégie n\'a pas pu être contrôlé (R-734) : %s. Rien n\'est joué." % e)\n'
     '        return 2\n',
     '        refus_des_v = []\n', {"E16"}),
    ("S9b JOUER calibre AVANT le contrat (l'ordre d'avant le 20-11-2026, M4)", JOUER,
     '    try:\n        refus_du_contrat = contrat.manques_du_contrat(fiche, base, J=J, mod_pos=mod_pos)\n',
     '    if not calibrer_par_le_juge(base, sid, autre_cours)[0]:\n'
     '        return arreter("le juge des stratégies ne se calibre pas, ou n\'a pas joué la fiche")\n'
     '    try:\n        refus_du_contrat = contrat.manques_du_contrat(fiche, base, J=J, mod_pos=mod_pos)\n', {"E16", "E20", "E24"}),
    ("S10 PREPARER avale ContratImpossible (M4)", PREP,
     '        print("CONTRÔLE IMPOSSIBLE (R-734) — rien n\'est écrit : le contrat de stratégie n\'a pas pu être contrôlé : %s" % e)\n'
     '        return 2\n',
     '        refus_du_contrat, avis_du_contrat = [], []\n', {"E17"}),
    # (02-12-2026, lot UNIVERS2) même texte, dans `frais_non_chiffrables` (moins indenté)
    ("S11 le contrat laisse sortir OSError (VALEURS_TTF absent)", CONTRATS,
     '                except (ValueError, OSError) as e:  # barème',
     '                except ValueError as e:  # barème', {"E18"}),
    ("S12 le juge rend 1 quand la porte n'a pas pu tourner (M4)", JUGE,
     '            print("ARRET (A-919) : la chaîne de %s n\'a pas pu être vérifiée : %s. Rien n\'est juge." % (cible, _e))\n'
     '            return 2\n',
     '            print("ARRET (A-919) : la chaîne de %s n\'a pas pu être vérifiée : %s. Rien n\'est juge." % (cible, _e))\n'
     '            return 1\n', {"E19"}),
    ("S13 JOUER ne passe plus les versions au contrat (M5)", JOUER,
     '        refus_des_v = refus_des_versions(contrat, J, mod_pos, base, fiche, versions)\n',
     '        refus_des_v = []\n', {"E20"}),
    ("S14 les versions passées au contrat sans être fusionnées (faux refus)", JOUER,
     '        version_au_labo = dict(fusionner(fiche, v), etat_vie=contrat.ETAT_D_UNE_VERSION_DE_MOULINETTE)\n',
     '        version_au_labo = dict(v, etat_vie=contrat.ETAT_D_UNE_VERSION_DE_MOULINETTE)\n', {"E20", "E21", "E23"}),
    ("S15 le chemin gardé du référentiel n'est plus revérifié", CONTRATS,
     '        if not f_ref or not _os.path.isfile(f_ref):\n',
     '        if not f_ref:\n', {"E22"}),
    ("S16 les versions contrôlées sous l'état de la fiche (contrôles du soir sur une version)", JOUER,
     '        version_au_labo = dict(fusionner(fiche, v), etat_vie=contrat.ETAT_D_UNE_VERSION_DE_MOULINETTE)\n',
     '        version_au_labo = dict(fusionner(fiche, v))\n', {"E23"}),
    # RELU 33ee384ae du 20-11-2026 (M3, M1) : chacun rougit pour SA raison
    ("S17 seule la première version passe le contrat (M3)", JOUER,
     '    for v in versions:\n        version_au_labo = dict(fusionner(fiche, v),',
     '    for v in versions[:1]:\n        version_au_labo = dict(fusionner(fiche, v),', {"E20"}),
    ("S18 la fiche contrôlée sous l'état LABO dans JOUER (M1)", JOUER,
     '        refus_du_contrat = contrat.manques_du_contrat(fiche, base, J=J, mod_pos=mod_pos)\n',
     '        refus_du_contrat = contrat.manques_du_contrat(dict(fiche, etat_vie=contrat.ETAT_D_UNE_VERSION_DE_MOULINETTE),'
     ' base, J=J, mod_pos=mod_pos)\n', {"E24"}),
    # RELU 33ee384ae du 20-11-2026 (M2), réparation jugée par le superviseur R-759 : le chemin gardé redevient non résolu
    ("S19 le chemin gardé du référentiel n'est plus résolu (M2)", CONTRATS,
     '            f_ref = _os.path.realpath(f_ref)\n', '', {"E25"}),
    # Relecteur neuf du tour 5 (30b6b14b9, 20-11-2026), MS1 (moyen n° 2) : la CLÉ de la mémoire redevient la racine
    # brute, aux deux endroits (lecture et écriture) ; posé seul sur la lecture, la mémoire ne servirait plus jamais et
    # rien ne mordrait. MS2 (mineur n° 4) : la table du référentiel gardée par chemin au lieu d'être relue.
    ("S20 la clé de la mémoire du référentiel n'est plus résolue (MS1)", CONTRATS, AVANT_MS1,
     AVANT_MS1.replace("_os.path.realpath(racine)", "racine"), {"E26"}),
    ("S21 la table du référentiel n'est plus relue à chaque appel (MS2)", CONTRATS,
     '            table = J.table_mnemoniques(f_ref)\n',
     '            table = _REFERENTIELS_DU_CONTRAT.setdefault(("table", f_ref), J.table_mnemoniques(f_ref))\n',
     {"E27"}),
)


def cases_de(refus):
    """Rend l'ensemble des cases nommées par une liste de refus « <case> : <motif> ».

    ① RÔLE — Lire la case de chaque refus rendu par `manques_du_contrat`.
    ② CONTEXTE D'APPEL — `sonde`, pour E2, E3, E5, E6, E7, E8.
    ③ ENTRÉE — `refus` : une liste de textes.
    ④ CONDITIONS D'ENTRÉE — Chaque texte porte « : ».
    ⑤ SORTIE — UNE valeur : un ensemble de noms de cases (un groupe « a/b/c » donne a, b et c). [rend: 1]
    ⑥ TRAITEMENT — couper au premier « : », puis aux « / ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une épreuve qui exige qu'un refus NOMME sa case doit lire le nom, pas le motif.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main. [sort: non]
    """
    return {c.strip() for r in refus for c in r.split(" : ", 1)[0].split("/")}


def sonde(programmes, A, B, C, D, E, F, G):
    """Joue E1 à E27 dans CE processus, modules chargés depuis `programmes` ; affiche un JSON {épreuve: [vert, détail]}.

    ① RÔLE — Mesurer le contrat tel qu'il est écrit dans la copie (intacte ou sabotée), en un processus neuf.
    ② CONTEXTE D'APPEL — `__main__` avec « --sonde », lancé par `lancer_la_sonde`.
    ③ ENTRÉE — `programmes` : le dossier programmes/ de la copie A ; `A` à `G` : les sept racines copiées.
    ④ CONDITIONS D'ENTRÉE — Les copies faites par `copier`.
    ⑤ SORTIE — Aucune valeur rendue ; un JSON affiché sur la sortie standard. [rend: 0]
    ⑥ TRAITEMENT — E1 fiches complètes · E2 C5-EI-RETEST · E3 MA200-S1 · E4 « +150% » (aucun refus ni avis, A-1150) · E5 AIR sans ligne 2025 (B) ·
      E6 période « banane » et univers « TTE,ZZZ » ensemble · E7 « sans stop » au soir / au labo · E8 module absent ·
      E8b un réglage de signal nommé « periode » (vraie fiche IND-001-RETEST, réglage « inconnu » ajouté) ·
      E9 référentiel absent (C) · E10 forme du contrat · E11 PREPARER ⓪ · E12 porte du juge · ajoutées le 19-11-2026
      (relecteur neuf, I2, M1, M2 ③, M3) : E5b période qui déborde sur la première année sans liste (taxée ; lue au fichier, A-635 ①) · E6b T2 sur une
      fiche du LABO (période « banane », tp « x », entree vide : les trois cases nommées) · E13 id vide · E14
      MODULE_POSITIONS absent (D) : ContratImpossible · E15 JOUER_LES_VERSIONS (copie E, registre réécrit après ⓪) :
      arrêt nommé sur le contrat, la case univers nommée (depuis le 20-11-2026), avant tout jeu · ajoutées le
      20-11-2026 (RELU e77edfacf : SB, M4, M5) : E16 JOUER sur C (sans référentiel), SANS calibrage remplacé : code 2,
      avant le calibrage · E17 PREPARER ⓪ sur D (sans MODULE_POSITIONS) : code 2 · E18 contrat sur F (sans
      VALEURS_TTF) : ContratImpossible · E19 le juge sur F, fiche visée marquée de moulinette : code 2 à sa porte ·
      E20 JOUER sur A, la DERNIÈRE de trois vraies versions réécrite « TTE,ZZZ » (ni la première ni la seule, M3 du
      RELU 33ee384ae) : code 1, la version et la case univers nommées, avant le calibrage · E21 les 2 695 vraies versions de C5E10-OBS-V1 E01 : aucun refus ·
      E22 un référentiel effacé après un premier contrôle est vu absent (le chemin gardé est revérifié) · E23 une
      version « sans stop » de C5E10-QA-V1 passe (contrôlée sous l'état LABO), la fiche « sans stop » reste refusée ·
      ajoutée le 20-11-2026 (RELU 33ee384ae, M1) : E24 JOUER sur E, la fiche C5E10-QA-V1 relue à « sans stop » : code
      1, refusée sous SON état (lecture du soir), case sl nommée, avant le calibrage · ajoutée le 20-11-2026 (RELU
      33ee384ae, M2) : E25 un lien L -> G, re-pointé vers X (référentiel de même nom privé d'une valeur de l'univers
      de C5E10-QA-V1) : le contrôle de G passe ; témoin : la table du référentiel de X n'a pas cette valeur ·
      ajoutées le 20-11-2026 (relecteur neuf du tour 5, MS1 et MS2) : E26 la racine contrôlée est un lien L, d'abord
      vers G (passe), puis re-pointé vers X, racine entière dont le référentiel n'a pas cette valeur : refus, case
      univers seule · E27 une racine Y dont le référentiel est réécrit SUR PLACE sans cette valeur entre deux
      contrôles : le premier passe, le second refuse (case univers seule).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un processus neuf par mesure : un module saboté ne reste pas en mémoire d'une mesure à l'autre.
    ⑨ CE QUI CLOCHE — voir ⑨ ② de l'en-tête (E12).
    ⑩ EFFET — Charge les modules de la copie ; E11 et E17 écrivent sous un dossier neuf A/../sortie_prep_* ; E12 crée
      un journal vide sous A ; E15, E16, E20, E24 sous <copie>/../sortie_jouer_* (rien, si JOUER refuse), E24 une
      combinatoire sous E/../combi_qa_* ; E22 renomme le référentiel
      de G le temps de l'épreuve, puis le remet (à l'octet : un renommage) ; E25 crée un lien et une racine X sous
      G/../e25_*, et retire la clé de G de la mémoire `_REFERENTIELS_DU_CONTRAT` ; E26 et E27 fabriquent sous
      G/../e26_* et G/../e27_* des racines dont programmes/ est recopié et les fichiers de G liés (référentiel
      recopié) ; E26 retire aussi la clé de G de la mémoire.
    ⑪ TERMINAISON — Rend la main ; E11, E15, E16, E17, E19, E20, E24 lancent un programme borné à 300 s. [sort: non]
    """
    sys.path.insert(0, programmes)
    import CONTRATS_DES_FICHIERS as CT
    import JUGE_DES_STRATEGIES as J
    res = {}

    def e(nom, fn):
        try:
            ok, det = fn()
        except Exception as x:          # noqa: BLE001 — une épreuve qui lève est rouge, avec sa raison
            ok, det = False, "LÈVE %s: %s" % (type(x).__name__, x)
        res[nom] = [bool(ok), str(det)[:400]]

    fiches = CT.fiches_du_registre(os.path.join(A, CT.REGISTRE_DES_STRATEGIES))
    m = lambda f, r=A: CT.manques_du_contrat(f, r, J=J)

    def e1():
        passent = [i for i, f in fiches.items() if not m(f)]
        return passent == COMPLETES, "passent : %s" % passent
    e("E1 fiches complètes du registre : passent, et elles seules", e1)

    def e2():
        r = m(fiches["C5-EI-RETEST"])
        return cases_de(r) == CASES_C5_EI_RETEST, "cases : %s" % sorted(cases_de(r))
    e("E2 C5-EI-RETEST refusée, ses neuf cases nommées", e2)

    def e3():
        r = [x for x in m(fiches["MA200-S1"]) if x.startswith("univers : ")]
        return any("A TRANCHER" in x for x in r), r
    e("E3 MA200-S1 refusée sur l'univers « A TRANCHER »", e3)

    def e4():
        # DEPUIS LE 02-12-2026 (A-1150, décision de Jean-Luc à 13h29 : « Aucune borne haute pour l'objectif ») : ni refus
        # ni avis. Avant : un avis (borne de la grille, 50 %, jamais décidée pour la fiche).
        f = dict(fiches["C5E10-QA-V1"], tp="+150%")
        r, a = m(f), CT.avis_du_contrat(f, J=J)
        return r == [] and not any(x.startswith("tp") for x in a), "refus %s · avis %s" % (r, a)
    e("E4 tp « +150% » : aucun refus, aucun avis (A-1150)", e4)

    def e5():
        r = m(fiches["C5-EI-PARAMS"], B)
        temoin = m(fiches["C5E10-QA-V1"], B)          # sans AIR : doit passer (le motif ne sur-détecte pas)
        return any(x.startswith("univers : AIR") and "2025" in x for x in r) and temoin == [], \
            "C5-EI-PARAMS %s · C5E10-QA-V1 %s" % (r, temoin)
    e("E5 valeur sans ligne VALEURS_TTF 2025 : refus univers nommé ; une fiche sans elle passe", e5)

    def e5b():
        with open(os.path.join(B, "donnees", "VALEURS_TTF.csv"), encoding="utf-8", newline="") as f:
            sans = str(max(int(l["annee"]) for l in csv.DictReader(x for x in f if not x.startswith("#"))) + 1)
        r = m(dict(fiches["C5-EI-PARAMS"], periode="2024-04-29 -> %s-03-11" % sans))
        return any(x.startswith("univers : AIR") and sans in x for x in r), r
    e("E5b période qui déborde sur la première année sans liste (taxée) : refus univers nommé, l'année dite", e5b)

    def e6():
        r = m(dict(fiches["C5E10-QA-V1"], periode="banane", univers="TTE,ZZZ"))
        return {"periode", "univers"} <= cases_de(r), r
    e("E6 période mal formée ne cache plus l'univers (T2)", e6)

    def e6b():
        # LA CASE QUE SEULE `porte_0` VOIT (entree), sur une fiche du LABO pour que la lecture du soir ne rattrape rien
        # (relecteur neuf du 19-11-2026, I2 : E6 restait verte sans le rappel, l'univers venant de l'étape ④).
        r = m(dict(fiches["C5-EI-PARAMS"], periode="banane", tp="x", entree=""))
        return {"periode", "tp", "entree"} <= cases_de(r), r
    e("E6b T2 : période « banane », tp « x », entree vide (LABO) : les trois cases nommées", e6b)

    def e7():
        qa = m(dict(fiches["C5E10-QA-V1"], sl="sans stop"))
        labo = m(dict(fiches["C5-EI-PARAMS"], sl="sans stop"))
        return "sl" in cases_de(qa) and labo == [], "QA %s · LABO %s" % (qa, labo)
    e("E7 « sans stop » : refusé au soir (QA), admis au labo", e7)

    def e8():
        r = m(dict(fiches["C5-EI-PARAMS"], module_signal="programmes/N_EXISTE_PAS.py"))
        return "module_signal" in cases_de(r), r
    e("E8 module de signal introuvable : refus nommé", e8)

    def e8b():
        f = dict(fiches["IND-001-RETEST"], reglages_signal='{"periode": 14, "seuil": 30, "chauffe": 100, "inconnu": 1}')
        r = m(f)
        return r != [] and "periode" not in cases_de(r) and all(
            set(x.split(" : ", 1)[0].split("/")) <= {"module_signal", "fonction_signal", "reglages_signal"} for x in r), r
    e("E8b réglage de signal nommé « periode », refusé par la signature : attribué au signal, jamais à la période", e8b)

    def e9():
        try:
            CT.manques_du_contrat(fiches["C5E10-QA-V1"], C, J=J)
        except CT.ContratImpossible as x:
            return True, str(x)
        return False, "aucune exception : un contrôle sans référentiel a rendu un verdict"
    e("E9 référentiel absent : ContratImpossible (R-734), jamais une liste", e9)

    def e10():
        cles = {"case", "type", "admis", "source", "controle"}
        ok = len(CT.CONTRAT_DE_STRATEGIE) == 13 and all(set(c) == cles and all(c.values())
                                                         for c in CT.CONTRAT_DE_STRATEGIE) \
            and set(CT.CASES_DU_CONTRAT) <= set(CT.STRATEGIE) and len(set(CT.CASES_DU_CONTRAT)) == 13
        return ok, "%d cases ; hors des colonnes du registre : %s" % (
            len(CT.CONTRAT_DE_STRATEGIE), sorted(set(CT.CASES_DU_CONTRAT) - set(CT.STRATEGIE)))
    e("E10 treize cases, chacune avec type, valeurs admises, source et contrôle, toutes colonnes du registre", e10)

    def e11():
        import tempfile
        sortie = tempfile.mkdtemp(prefix="sortie_prep_", dir=os.path.dirname(A))   # un dossier neuf par sonde
        args = [sys.executable, "-B", os.path.join(A, PREP), os.path.join(A, CT.REGISTRE_DES_STRATEGIES)]
        vois = os.path.join(A, "donnees/combinatoires/VOISINAGE.csv")
        p1 = subprocess.run(args + ["C5E10-TP5-SL5", vois, "E01", sortie], capture_output=True, text=True, timeout=300)
        p2 = subprocess.run(args + ["C5E10-OBS-V1", vois, "E77", sortie], capture_output=True, text=True, timeout=300)
        o1 = p1.stdout + p1.stderr
        ok = p1.returncode == 1 and "contrat de stratégie (A-923) — module_signal" in o1 and \
            "contrat de stratégie (A-923) — periode" in o1 and p2.returncode == 0
        return ok, "TP5-SL5 code %d : %s ‖ OBS-V1 code %d" % (p1.returncode, " | ".join(
            l.strip() for l in o1.splitlines() if "contrat" in l), p2.returncode)
    e("E11 PREPARER ⓪ refuse C5E10-TP5-SL5 en nommant les cases, laisse passer C5E10-OBS-V1", e11)

    def e12():
        import VERIFIER_LA_CHAINE as V
        V.motifs = lambda *a, **k: []          # isoler le contrat (⑨ ② de l'en-tête)
        sid, essai = "C5-EI-PARAMS", "E99"
        d = V.dossier(A, sid, essai)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, V.JOURNAL), "a").close()
        marquee = dict(fiches["C5-EI-PARAMS"], univers="TTE,ZZZ")
        marquee[CT.COLONNE_DE_LA_MARQUE_DE_MOULINETTE] = "%s %s %s" % (CT.MARQUE_DE_MOULINETTE, sid, essai)
        r = V.porte_du_juge(A, marquee, J=J)
        bonne = V.porte_du_juge(A, dict(marquee, univers="TTE,ENGI"), J=J)
        return any(x.startswith("contrat de stratégie (A-923) — univers : ") and "ZZZ" in x for x in (r or [])) \
            and bonne == [], "ZZZ %s · TTE,ENGI %s" % (r, bonne)
    e("E12 porte du juge : une version marquée hors contrat est refusée, la case nommée", e12)

    def e13():
        r = m(dict(fiches["C5-EI-PARAMS"], id=""))
        return "id" in cases_de(r), r
    e("E13 id vide : refus, la case id nommée", e13)

    def e14():
        try:
            r = CT.manques_du_contrat(fiches["C5E10-QA-V1"], D, J=J)
        except CT.ContratImpossible as x:
            return "MODULE_POSITIONS" in str(x), str(x)
        return False, "aucune exception : un contrôle sans MODULE_POSITIONS a rendu %s" % r
    e("E14 MODULE_POSITIONS absent : ContratImpossible (R-734), jamais une liste", e14)

    def e15():
        # JOUER, LANCÉ DANS UN PROCESSUS NEUF SUR LA COPIE E, dont le registre porte en DERNIÈRE ligne C5E10-OBS-V1
        # réécrite avec l'univers « TTE,ZZZ » (passe `porte_0`, hors contrat). Le calibrage par le juge seul est
        # remplacé par un succès : l'épreuve mesure ce que JOUER fait de la fiche RELUE, pas le juge.
        import tempfile
        sortie = os.path.join(tempfile.mkdtemp(prefix="sortie_jouer_", dir=os.path.dirname(E)), "R.csv")
        pilote = ("import sys; sys.path.insert(0, %r); import JOUER_LES_VERSIONS as JV; "
                  "JV.calibrer_par_le_juge = lambda *a, **k: (True, 'calibrage remplacé par l épreuve'); "
                  "sys.argv = ['JOUER', %r, %r, %r]; sys.exit(JV.main())"
                  % (os.path.join(E, "programmes"), E,
                     os.path.join(E, "donnees/combinatoires/COMBINATOIRE_C5E10-OBS-V1_E01.csv"), sortie))
        p = subprocess.run([sys.executable, "-B", "-c", pilote], capture_output=True, text=True, timeout=300, cwd=E)
        o = p.stdout + p.stderr
        ok = p.returncode == 1 and "ne suit pas le contrat de stratégie" in o \
            and "univers : mnémonique(s) absent(s) du référentiel : ZZZ" in o and not os.path.exists(sortie)
        return ok, "code %d : %s" % (p.returncode, " | ".join(l for l in o.splitlines() if "ARR" in l or "Error" in l)
                                     or o[-300:])
    e("E15 JOUER refuse la fiche relue hors contrat (registre réécrit après ⓪), case univers nommée, avant tout jeu", e15)

    import tempfile

    def jouer_seul(racine, combinatoire):
        """Lance JOUER_LES_VERSIONS de `racine` tel quel, sans rien substituer, et rend ce qu'il a fait.

        ① RÔLE — Mesurer JOUER de bout en bout, calibrage compris (E15 le remplace ; E16, E20 et E24 non).
        ② CONTEXTE D'APPEL — E16, E20, E24.
        ③ ENTRÉE — `racine` : une copie (C, A ou E) · `combinatoire` : le chemin d'une combinatoire.
        ④ CONDITIONS D'ENTRÉE — La copie porte programmes/JOUER_LES_VERSIONS.py.
        ⑤ SORTIE — TROIS valeurs : le code de sortie, la sortie affichée (standard et erreurs), vrai si un fichier de
          résultats (ou son provisoire) existe. [rend: 3]
        ⑥ TRAITEMENT — un dossier neuf sous le parent de `racine`, JOUER lancé en sous-processus `-B`, le résultat lu.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — M4 du RELU e77edfacf : le code 2 de JOUER n'était jamais éprouvé par JOUER lui-même.
        ⑨ CE QUI CLOCHE — Dans les copies, le juge ne se calibre pas (le témoin du golden n'y est pas copié) : un JOUER
          qui atteint le calibrage s'y arrête en 1 — c'est ce qui fait rougir E16 et E20 sous S9, S9b, S13 et S17, et
          E24 sous S18.
        ⑩ EFFET — Crée un dossier sous le parent de `racine` ; JOUER y écrirait ses résultats.
        ⑪ TERMINAISON — Rend la main ; lève subprocess.TimeoutExpired au-delà de 300 s. [sort: non]
        """
        sortie = os.path.join(tempfile.mkdtemp(prefix="sortie_jouer_", dir=os.path.dirname(racine)), "R.csv")
        p = subprocess.run([sys.executable, "-B", os.path.join(racine, JOUER), racine, combinatoire, sortie],
                           capture_output=True, text=True, timeout=300, cwd=racine)
        return p.returncode, p.stdout + p.stderr, os.path.exists(sortie) or os.path.exists(sortie + ".en_cours")

    def e16():
        # M4 : SANS référentiel, le contrôle du contrat ne peut pas tourner → 2 (R-734), et AVANT le calibrage : le juge
        # n'est pas lancé (avant le 20-11-2026 : code 1, « le juge ne se calibre pas »).
        code, o, reste = jouer_seul(C, os.path.join(C, COMBI_OBS))
        ok = code == 2 and "n'a pas pu être contrôlé (R-734)" in o and "référentiel" in o \
            and "CALIBRAGE PAR LE JUGE" not in o and not reste
        return ok, "code %d : %s" % (code, " | ".join(l for l in o.splitlines() if "ARR" in l or "CALIBRAGE" in l)
                                     or o[-300:])
    e("E16 JOUER sans référentiel : code 2 (R-734), avant le calibrage, rien d'écrit", e16)

    def e17():
        sortie = tempfile.mkdtemp(prefix="sortie_prep_", dir=os.path.dirname(D))
        p = subprocess.run([sys.executable, "-B", os.path.join(D, PREP), os.path.join(D, CT.REGISTRE_DES_STRATEGIES),
                            "C5E10-OBS-V1", os.path.join(D, "donnees/combinatoires/VOISINAGE.csv"), "E77", sortie],
                           capture_output=True, text=True, timeout=300, cwd=D)
        o = p.stdout + p.stderr
        ok = p.returncode == 2 and "CONTRÔLE IMPOSSIBLE (R-734)" in o and "MODULE_POSITIONS" in o \
            and os.listdir(sortie) == []
        return ok, "code %d, écrit %s : %s" % (p.returncode, os.listdir(sortie),
                                              " | ".join(l for l in o.splitlines() if "R-734" in l) or o[-300:])
    e("E17 PREPARER ⓪ sans MODULE_POSITIONS : code 2 (R-734), rien d'écrit", e17)

    def e18():
        try:
            r = CT.manques_du_contrat(fiches["C5E10-QA-V1"], F, J=J)
        except CT.ContratImpossible as x:
            return "VALEURS_TTF" in str(x), str(x)
        return False, "aucune exception ContratImpossible : %s" % r
    e("E18 VALEURS_TTF absent : ContratImpossible (R-734), jamais une trace Python ni une liste", e18)

    def e19():
        # LA PORTE DU JUGE (A-919) sur la fiche visée, MARQUÉE de moulinette (dernière ligne du registre de F) : le contrat
        # ne peut pas tourner (VALEURS_TTF absent) → le juge rend 2 avant tout calcul.
        p = subprocess.run([sys.executable, "-B", os.path.join(F, JUGE), F, "C5E10-QA-V1"],
                           capture_output=True, text=True, timeout=300, cwd=F)
        o = p.stdout + p.stderr
        ok = p.returncode == 2 and "n'a pas pu être vérifiée" in o and "VALEURS_TTF" in o
        return ok, "code %d : %s" % (p.returncode, " | ".join(l for l in o.splitlines() if "ARRET" in l) or o[-300:])
    e("E19 le juge, fiche marquée, contrat impossible à sa porte : code 2 (R-734)", e19)

    def e20():
        # M5 : une version (pas la fiche) hors contrat ; trois VRAIES versions (R-732). LA DERNIÈRE est réécrite
        # « TTE,ZZZ », NI la première NI la seule (M3 du RELU 33ee384ae, 20-11-2026 : la 0001, la première, laissait
        # passer un contrôle réduit à la première version — sabotage S17).
        import csv
        lignes = [l for l in csv.DictReader(open(os.path.join(A, COMBI_OBS), encoding="utf-8-sig"))
                  if l["id_version"][-4:] in ("0914", "0001", "0500")]
        for l in lignes:
            l["versions_dans_l_essai"] = str(len(lignes))
        visee = lignes[-1]["id_version"]
        lignes[-1]["univers"] = "TTE,ZZZ"
        d = tempfile.mkdtemp(prefix="combi_", dir=os.path.dirname(A))
        f = os.path.join(d, os.path.basename(COMBI_OBS))
        with open(f, "w", encoding="utf-8", newline="") as s:
            w = csv.DictWriter(s, fieldnames=list(lignes[0]))
            w.writeheader()
            w.writerows(lignes)
        code, o, reste = jouer_seul(A, f)
        ok = len(lignes) == 3 and visee != lignes[0]["id_version"] \
            and "1 version(s) ne suivent pas" in o \
            and "%s — univers : mnémonique(s) absent(s) du référentiel : ZZZ" % visee in o \
            and "Rien n'est joué" in o and "CALIBRAGE PAR LE JUGE" not in o and not reste
        return ok, "version visée %s · code %d : %s" % (visee, code, " | ".join(l for l in o.splitlines() if "ARR" in l)
                                                        or o[-300:])
    e("E20 JOUER : la DERNIÈRE de trois versions « TTE,ZZZ » refusée, la version et la case univers nommées, avant tout "
      "calibrage", e20)

    def e21():
        import csv
        sys.path.insert(0, os.path.join(A, "programmes"))
        import JOUER_LES_VERSIONS as JV
        versions = list(csv.DictReader(open(os.path.join(A, COMBI_OBS), encoding="utf-8-sig")))
        mod_pos = J.charger_module(J.trouver(A, "MODULE_POSITIONS.py"), "pos_e21")
        r = JV.refus_des_versions(CT, J, mod_pos, A, fiches["C5E10-OBS-V1"], versions)
        return r == [] and len(versions) > 1000, "%d versions, %d refus : %s" % (len(versions), len(r), r[:3])
    e("E21 les vraies versions de C5E10-OBS-V1 E01 passent toutes le contrat (aucun faux refus)", e21)

    def e22():
        # Le référentiel (tous les fichiers dont le nom commence par REFERENTIEL_VALEURS, ce que `J.trouver` cherche) est
        # écarté SOUS UN AUTRE NOM à la racine de G, puis remis : un nom qui garderait ce début serait encore trouvé.
        refs = [os.path.join(G, "donnees", n) for n in os.listdir(os.path.join(G, "donnees"))
                if n.upper().startswith("REFERENTIEL_VALEURS")]
        premier = CT.manques_du_contrat(fiches["C5E10-QA-V1"], G, J=J)
        for f in refs:
            os.rename(f, os.path.join(G, "ECARTE_" + os.path.basename(f)))
        try:
            CT.manques_du_contrat(fiches["C5E10-QA-V1"], G, J=J)
            second = "aucune exception"
        except CT.ContratImpossible as x:
            second = str(x)
        finally:
            for f in refs:
                os.rename(os.path.join(G, "ECARTE_" + os.path.basename(f)), f)
        return premier == [] and "introuvable" in second, "premier %s · après effacement : %s" % (premier, second)
    e("E22 référentiel effacé après un premier contrôle : vu absent, ContratImpossible « introuvable »", e22)

    def e23():
        # UNE VERSION « SANS STOP » D'UNE FICHE SUIVIE PAR LE SOIR (C5E10-QA-V1, état QA) : PREPARER ⓪ propose ce réglage,
        # JOUER le joue au laboratoire ; le contrat ne doit pas lui appliquer les contrôles du soir (mesuré le 20-11-2026 :
        # 245 refus faux sur 3 675 versions). Témoin : la FICHE à « sans stop » reste refusée (E7).
        sys.path.insert(0, os.path.join(A, "programmes"))
        import JOUER_LES_VERSIONS as JV
        qa = fiches["C5E10-QA-V1"]
        v = {"id_version": "C5E10-QA-V1-E98-SANS-STOP", "tp": "0.04", "sl": "sans stop", "horizon": "20",
             "univers": qa["univers"]}
        mod_pos = J.charger_module(J.trouver(A, "MODULE_POSITIONS.py"), "pos_e23")
        r = JV.refus_des_versions(CT, J, mod_pos, A, qa, [v])
        fiche_refusee = "sl" in cases_de(m(dict(qa, sl="sans stop")))
        return r == [] and fiche_refusee, "version %s · fiche « sans stop » refusée : %s" % (r, fiche_refusee)
    e("E23 une version « sans stop » d'une fiche QA passe (jouée au labo) ; la fiche « sans stop » reste refusée", e23)

    def e24():
        # M1 du RELU 33ee384ae (20-11-2026) : « la fiche reste contrôlée sous SON état » (⑨ ③ de `refus_des_versions`)
        # n'était prouvé que par un appel DIRECT au contrat (E23). Ici JOUER LUI-MÊME, sur la copie E dont le registre
        # porte en DERNIÈRE ligne la vraie fiche C5E10-QA-V1 (état QA) à « sans stop » : la fiche est refusée par la
        # lecture du soir, la case sl nommée, avant le calibrage. Combinatoire : trois VRAIES versions de C5E10-OBS-V1
        # (R-732), rattachées à C5E10-QA-V1 (colonne « strategie », d'où JOUER tire la fiche).
        import csv
        lignes = [l for l in csv.DictReader(open(os.path.join(A, COMBI_OBS), encoding="utf-8-sig"))
                  if l["id_version"][-4:] in ("0914", "0001", "0500")]
        for l in lignes:
            l["versions_dans_l_essai"] = str(len(lignes))
            l["strategie"] = "C5E10-QA-V1"
            l["id_version"] = l["id_version"].replace("C5E10-OBS-V1", "C5E10-QA-V1")
        d = tempfile.mkdtemp(prefix="combi_qa_", dir=os.path.dirname(E))
        f = os.path.join(d, "COMBINATOIRE_C5E10-QA-V1_E01.csv")
        with open(f, "w", encoding="utf-8", newline="") as s:
            w = csv.DictWriter(s, fieldnames=list(lignes[0]))
            w.writeheader()
            w.writerows(lignes)
        relue = CT.fiches_du_registre(os.path.join(E, CT.REGISTRE_DES_STRATEGIES))["C5E10-QA-V1"]
        code, o, reste = jouer_seul(E, f)
        arret = next((l for l in o.splitlines() if "ne suit pas le contrat de stratégie" in l), "")
        # la case du PREMIER refus (un motif du soir peut lui-même porter « ; ») : « tp/sl/horizon : lecture du soir … »
        cases = cases_de([arret.split("(A-923) : ", 1)[1]]) if "(A-923) : " in arret else set()
        ok = relue.get("sl") == "sans stop" and code == 1 and "la fiche C5E10-QA-V1 ne suit pas" in arret \
            and "sl" in cases and "sans stop" in arret and "CALIBRAGE PAR LE JUGE" not in o and not reste
        return ok, "sl relu %r · code %d · cases %s : %s" % (relue.get("sl"), code, sorted(cases),
                                                           arret or " | ".join(l for l in o.splitlines() if "ARR" in l)
                                                           or o[-300:])
    e("E24 JOUER : la fiche QA « sans stop » relue au registre est refusée sous SON état, case sl nommée, avant le "
      "calibrage", e24)

    def e25():
        # M2 du RELU 33ee384ae (20-11-2026) : la clé de la mémoire est `realpath(racine)`, la valeur gardée doit l'être
        # aussi. Un lien L -> G : un contrôle PAR L garde le chemin du référentiel ; L est re-pointé vers X, une racine
        # dont le référentiel (même nom) n'a plus la PREMIÈRE valeur de l'univers de C5E10-QA-V1 ; le contrôle de G
        # ne doit jamais lire celui de X. La clé de G est retirée de la mémoire au départ : E22 l'a déjà remplie par G
        # lui-même, et le premier contrôle doit passer par le lien.
        import csv
        import tempfile
        qa = fiches["C5E10-QA-V1"]
        code = J.mnemoniques_de_l_univers(qa["univers"])[0]
        d = tempfile.mkdtemp(prefix="e25_", dir=os.path.dirname(G))
        L, X = os.path.join(d, "lien"), os.path.join(d, "X")
        os.makedirs(os.path.join(X, "donnees"))
        refs = [n for n in os.listdir(os.path.join(G, "donnees")) if n.upper().startswith("REFERENTIEL_VALEURS")]
        for n in refs:      # même nom, sans la ligne de `code`
            lignes = list(csv.reader(open(os.path.join(G, "donnees", n), encoding="utf-8-sig")))
            i = lignes[0].index("mnemonique")
            with open(os.path.join(X, "donnees", n), "w", encoding="utf-8", newline="") as s:
                csv.writer(s).writerows([l for l in lignes if len(l) <= i or l[i] != code])
        CT._REFERENTIELS_DU_CONTRAT.pop(os.path.realpath(G), None)
        os.symlink(G, L)
        par_le_lien = CT.manques_du_contrat(qa, L, J=J)
        os.remove(L)
        os.symlink(X, L)
        temoin_x = all(code not in J.table_mnemoniques(os.path.join(X, "donnees", n)) for n in refs)
        de_g = CT.manques_du_contrat(qa, G, J=J)
        ok = refs and par_le_lien == [] and de_g == [] and temoin_x
        return ok, "code retiré de X : %s · par le lien %s · absent de la table de X (témoin) : %s · G après re-pointage %s" % (
            code, par_le_lien, temoin_x, de_g)
    e("E25 un lien re-pointé vers une autre racine : le contrôle de la racine d'origine ne lit jamais l'autre "
      "référentiel", e25)

    def racine_en_liens(dest, sans=None):
        # Une racine ENTIÈRE à bon compte : programmes/ RECOPIÉ (le juge refuse un module de signal dont le chemin
        # résolu sort de la racine : mesuré le 20-11-2026, « module_signal … sort de la racine ») ; chaque fichier de la
        # racine et du premier niveau de donnees/ de G y est un LIEN, sauf le référentiel, RECOPIÉ (privé de la ligne
        # `sans` s'il est donné). `J.trouver` ne descend pas les dossiers-liens (combinatoires/, sources_indice/).
        import csv
        shutil.copytree(os.path.join(G, "programmes"), os.path.join(dest, "programmes"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        for sous in ("", "donnees"):
            os.makedirs(os.path.join(dest, sous), exist_ok=True)
            for n in os.listdir(os.path.join(G, sous)):
                p = os.path.join(G, sous, n)
                if sous == "" and n in ("programmes", "donnees"):
                    continue
                if sous == "donnees" and n.upper().startswith("REFERENTIEL_VALEURS"):
                    lignes = list(csv.reader(open(p, encoding="utf-8-sig")))
                    i = lignes[0].index("mnemonique")
                    with open(os.path.join(dest, sous, n), "w", encoding="utf-8", newline="") as s:
                        csv.writer(s).writerows([l for l in lignes if sans is None or len(l) <= i or l[i] != sans])
                else:
                    os.symlink(p, os.path.join(dest, sous, n))
        return [os.path.join(dest, "donnees", n) for n in os.listdir(os.path.join(dest, "donnees"))
                if n.upper().startswith("REFERENTIEL_VALEURS")]

    def e26():
        # MS1 du relecteur neuf du tour 5 (moyen n° 2, 20-11-2026), l'inverse d'E25 : la RACINE contrôlée est elle-même
        # un lien L. L -> G : premier contrôle, il passe. L re-pointé vers X, une racine entière dont le référentiel
        # n'a plus la première valeur de l'univers : le contrôle de L doit la REFUSER (sa clé résolue est X, neuve).
        # Avec une clé non résolue (S20), la clé « L » ramène le référentiel de G : [] au lieu du refus.
        import tempfile
        qa = fiches["C5E10-QA-V1"]
        code = J.mnemoniques_de_l_univers(qa["univers"])[0]
        d = tempfile.mkdtemp(prefix="e26_", dir=os.path.dirname(G))
        L, X = os.path.join(d, "lien"), os.path.join(d, "X")
        refs_x = racine_en_liens(X, sans=code)
        # la clé de G retirée de la mémoire : remplie par E22 et E25, elle porterait sous S19 un chemin d'E25 (non
        # résolu) qui ferait rougir E26 pour la raison d'E25
        CT._REFERENTIELS_DU_CONTRAT.pop(os.path.realpath(G), None)
        os.symlink(G, L)
        premier = CT.manques_du_contrat(qa, L, J=J)
        os.remove(L)
        os.symlink(X, L)
        temoin_x = bool(refs_x) and all(code not in J.table_mnemoniques(f) for f in refs_x)
        second = CT.manques_du_contrat(qa, L, J=J)
        ok = premier == [] and temoin_x and cases_de(second) == {"univers"} and any(code in x for x in second)
        return ok, "code retiré de X : %s · L -> G %s · absent de la table de X (témoin) : %s · L -> X %s" % (
            code, premier, temoin_x, second)
    e("E26 une racine qui est un lien, re-pointée vers une racine sans la valeur : refusée (clé résolue)", e26)

    def e27():
        # MS2 du relecteur neuf du tour 5 (mineur n° 4, 20-11-2026) : la TABLE du référentiel est relue à chaque
        # appel. Une racine Y (liens vers G, référentiel recopié) : premier contrôle, il passe ; le référentiel de Y est
        # réécrit SUR PLACE sans la première valeur de l'univers : le second contrôle doit la refuser.
        import tempfile
        qa = fiches["C5E10-QA-V1"]
        code = J.mnemoniques_de_l_univers(qa["univers"])[0]
        Y = os.path.join(tempfile.mkdtemp(prefix="e27_", dir=os.path.dirname(G)), "Y")
        refs_y = racine_en_liens(Y)
        premier = CT.manques_du_contrat(qa, Y, J=J)
        import csv
        for f in refs_y:
            lignes = list(csv.reader(open(f, encoding="utf-8-sig")))
            i = lignes[0].index("mnemonique")
            with open(f, "w", encoding="utf-8", newline="") as s:
                csv.writer(s).writerows([l for l in lignes if len(l) <= i or l[i] != code])
        second = CT.manques_du_contrat(qa, Y, J=J)
        ok = bool(refs_y) and premier == [] and cases_de(second) == {"univers"} and any(code in x for x in second)
        return ok, "code retiré sur place : %s · avant %s · après %s" % (code, premier, second)
    e("E27 le référentiel réécrit sur place entre deux contrôles : la table est relue, la valeur retirée refusée", e27)
    print(json.dumps(res, ensure_ascii=False))


def copier(source, travail):
    """Fabrique les sept copies A à G sous `travail`, et rend leurs chemins.

    ① RÔLE — Ne jamais éprouver sur le dépôt : programmes/ et les fichiers de donnees/ utiles, copiés.
    ② CONTEXTE D'APPEL — `main`, une fois.
    ③ ENTRÉE — `source` : la racine du worktree ; `travail` : le dossier de travail (créé ici).
    ④ CONDITIONS D'ENTRÉE — `travail` n'existe pas.
    ⑤ SORTIE — SEPT valeurs : les racines A, B, C, D, E, F, G. [rend: 7]
    ⑥ TRAITEMENT — A : programmes/ (sans __pycache__), les fichiers .py de la racine (emp.py, importé par la chaîne),
      les fichiers du premier niveau de donnees/, donnees/combinatoires/ et donnees/sources_indice/ · B : A, puis la ligne « 2025,AIR, » retirée de donnees/VALEURS_TTF.csv (exactement une) ·
      C : A sans donnees/REFERENTIEL_VALEURS*.csv · D : A sans programmes/MODULE_POSITIONS.py · E : A, plus deux
      DERNIÈRES lignes au registre : la vraie fiche C5E10-OBS-V1, univers « TTE,ZZZ », et la vraie fiche C5E10-QA-V1,
      sl « sans stop » (E24, 20-11-2026) (la dernière ligne d'un identifiant fait foi, n°83) ·
      F (20-11-2026) : A sans donnees/VALEURS_TTF.csv, plus une DERNIÈRE ligne au registre : la vraie fiche C5E10-QA-V1
      MARQUÉE de moulinette (« MOULINETTE (A-919) C5E10-QA-V1 E99 ») et le journal de sa chaîne, vide · G : A, intacte
      (E22 y renomme le référentiel le temps de l'épreuve ; E25 et E26 y pointent un lien ; E26 et E27 y lient
      leurs racines).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — E5 a besoin d'une valeur connue du référentiel et absente de la liste d'une année ; E9 d'une racine
      sans référentiel. Les fabriquer à partir des VRAIS fichiers (R-732).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `travail`.
    ⑪ TERMINAISON — Rend la main ; lève FileExistsError si `travail` existe, AssertionError si la ligne AIR 2025 n'est
      pas unique. [sort: non]
    """
    os.makedirs(travail)
    A, B, C, D, E, F, G = (os.path.join(travail, x) for x in ("A", "B", "C", "D", "E", "F", "G"))
    shutil.copytree(os.path.join(source, "programmes"), os.path.join(A, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    for n in os.listdir(source):
        if n.endswith(".py") and os.path.isfile(os.path.join(source, n)):
            shutil.copy2(os.path.join(source, n), os.path.join(A, n))
    os.makedirs(os.path.join(A, "donnees"))
    for n in os.listdir(os.path.join(source, "donnees")):
        p = os.path.join(source, "donnees", n)
        if os.path.isfile(p):
            shutil.copy2(p, os.path.join(A, "donnees", n))
    shutil.copytree(os.path.join(source, "donnees", "combinatoires"), os.path.join(A, "donnees", "combinatoires"))
    # le lecteur unique des cours lit l'identité des sociétés (E15 : JOUER lit les cours avant la fiche)
    shutil.copytree(os.path.join(source, "donnees", "sources_indice"), os.path.join(A, "donnees", "sources_indice"))
    shutil.copytree(A, B)
    shutil.copytree(A, C)
    shutil.copytree(A, D)
    shutil.copytree(A, E)
    shutil.copytree(A, F)
    shutil.copytree(A, G)
    os.remove(os.path.join(D, "programmes", "MODULE_POSITIONS.py"))
    os.remove(os.path.join(F, "donnees", "VALEURS_TTF.csv"))
    import csv
    import io

    def ajouter_au_registre(racine, ident, **cases):
        """Ajoute au registre de `racine` une DERNIÈRE ligne : la vraie dernière ligne de `ident`, `cases` changées.

        ① RÔLE — Fabriquer une fiche réécrite à partir d'une VRAIE ligne (R-732) ; la dernière ligne fait foi (n°83).
        ② CONTEXTE D'APPEL — `copier`, pour E (univers « TTE,ZZZ » ; sl « sans stop » de C5E10-QA-V1) et F (marque de
          moulinette).
        ③ ENTRÉE — `racine` : une copie · `ident` : l'identifiant, exemple C5E10-QA-V1 · `cases` : colonnes à changer.
        ④ CONDITIONS D'ENTRÉE — Le registre de la copie porte `ident` ; chaque clé de `cases` est une de ses colonnes.
        ⑤ SORTIE — Aucune valeur. [rend: 0]
        ⑥ TRAITEMENT — lire l'en-tête et les lignes de `ident`, recopier la dernière avec `cases`, l'ajouter en fin.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Deux copies en ont besoin (E, F), trois lignes : un seul geste.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Ajoute une ligne au registre de la copie.
        ⑪ TERMINAISON — Rend la main ; lève AssertionError si `ident` est absent. [sort: non]
        """
        reg = os.path.join(racine, *REGISTRE_DES_STRATEGIES.split("/"))
        texte = open(reg, encoding="utf-8").read()
        entete = next(l for l in texte.split("\n") if l.startswith("id,") or ",univers," in l)
        trouvees = [r for r in csv.DictReader(texte.split("\n")[texte.split("\n").index(entete):])
                    if r.get("id") == ident]
        assert trouvees, "%s absente du registre" % ident
        tampon = io.StringIO()
        w = csv.DictWriter(tampon, fieldnames=next(csv.reader([entete])), lineterminator="\n")
        w.writerow(dict(trouvees[-1], **cases))
        open(reg, "a", encoding="utf-8").write(("" if texte.endswith("\n") else "\n") + tampon.getvalue())

    ajouter_au_registre(E, "C5E10-OBS-V1", univers="TTE,ZZZ")
    ajouter_au_registre(E, "C5E10-QA-V1", sl="sans stop")          # E24 (M1 du RELU 33ee384ae)
    sys.path.insert(0, os.path.join(F, "programmes"))
    import CONTRATS_DES_FICHIERS as CT
    import VERIFIER_LA_CHAINE as V
    ajouter_au_registre(F, "C5E10-QA-V1", **{CT.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: "%s %s %s" % (
        CT.MARQUE_DE_MOULINETTE, "C5E10-QA-V1", "E99")})
    os.makedirs(V.dossier(F, "C5E10-QA-V1", "E99"))
    open(os.path.join(V.dossier(F, "C5E10-QA-V1", "E99"), V.JOURNAL), "x").close()
    ttf = os.path.join(B, "donnees", "VALEURS_TTF.csv")
    lignes = open(ttf, encoding="utf-8").read().split("\n")
    air = [l for l in lignes if l.startswith("2025,AIR,")]
    assert len(air) == 1, air
    open(ttf, "w", encoding="utf-8").write("\n".join(l for l in lignes if l not in air))
    for n in os.listdir(os.path.join(C, "donnees")):
        if n.upper().startswith("REFERENTIEL_VALEURS"):
            os.remove(os.path.join(C, "donnees", n))
    return A, B, C, D, E, F, G


def lancer_la_sonde(A, B, C, D, E, F, G):
    """Lance la sonde dans un processus neuf ; rend le dictionnaire des épreuves.

    ① RÔLE — Mesurer le contrat tel qu'il est écrit À CET INSTANT dans la copie A.
    ② CONTEXTE D'APPEL — `main`, une fois sans sabotage, puis deux fois par sabotage.
    ③ ENTRÉE — Les sept racines.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {épreuve: [vert, détail]}. [rend: 1]
    ⑥ TRAITEMENT — `python3 -B <ce fichier> --sonde`, dernière ligne de la sortie lue en JSON.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un processus neuf : aucun module chargé ne survit au sabotage suivant.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de la sonde.
    ⑪ TERMINAISON — Rend la main ; lève RuntimeError si la sonde ne rend pas de JSON (épreuve impossible), et
      subprocess.TimeoutExpired au-delà de 600 s. [sort: non]
    """
    p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--sonde", os.path.join(A, "programmes"),
                        A, B, C, D, E, F, G], capture_output=True, text=True, timeout=600, cwd=A)
    try:
        return json.loads(p.stdout.strip().splitlines()[-1])
    except (IndexError, ValueError):
        raise RuntimeError("la sonde n'a pas rendu de JSON (code %d) : %s" % (p.returncode, (p.stdout + p.stderr)[-800:]))


def main(argv):
    """Rend le code de sortie : copies, épreuves, sabotages, bilan.

    ① RÔLE — Le déroulé de l'épreuve (⑥ de l'en-tête).
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` : [programme, source], puis facultativement travail, puis facultativement « --sabotages=<noms
      séparés par « , »> ». Sans travail : un dossier jetable, effacé en sortant (lancement de la nuit, 21-11-2026).
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête.
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1]
    ⑥ TRAITEMENT — ① copies · ② sonde intacte, tout vert · ③ pour chaque sabotage (les seuls nommés par --sabotages=, s'il est donné) : poser, sonder (au moins une
      épreuve rouge attendue, nommées), retirer à l'octet, sonder (tout vert) · ④ afficher chaque ligne et le bilan ·
      ⑤ « SABOTAGES JOUÉS : n sur N » ; sans --sabotages=, n différent de N est un défaut (m1 de Cowork, 21-11-2026 :
      rien ne garantissait que le lancement sans option joue la série entière).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous <travail> ; affiche.
    ⑪ TERMINAISON — Rend la main ; `__main__` passe le code à `sys.exit`. [sort: non]
    """
    choix = [a.split("=", 1)[1].split(",") for a in argv[2:] if a.startswith("--sabotages=")]   # après la source
    inconnus = sorted(set(sum(choix, [])) - {n.split(" ")[0] for n, *_ in SABOTAGES})
    places = len(argv) - 1 - len(choix)          # les arguments de position : source, puis travail s'il est donné
    if places not in (1, 2) or len(choix) > 1 or inconnus or any(a.startswith("--") for a in argv[1:1 + places]):
        if inconnus:
            print("sabotages inconnus : %s" % inconnus)
        print(__doc__.split("① RÔLE")[0])
        return 2
    source = os.path.abspath(argv[1])
    jetable = None   # le dossier que l'épreuve fabrique elle-même quand <travail> manque (lancement de la nuit)
    if places == 2:
        travail = os.path.abspath(argv[2])
    else:
        jetable = tempfile.mkdtemp(prefix="contrat_nuit_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
        travail = os.path.join(jetable, "travail")   # n'existe pas encore : `copier` l'exige
        print("DOSSIER DE TRAVAIL FABRIQUÉ : %s (effacé en sortant)" % travail)
    try:
        racines = copier(source, travail)
        rouge = 0
        base = lancer_la_sonde(*racines)
        print("— CONTRAT INTACT —")
        for k, (ok, det) in base.items():
            print("  %s %s\n      %s" % ("✅" if ok else "❌", k, det))
            rouge += not ok
        joues = 0
        for nom, fichier, avant, apres, attendues in SABOTAGES:
            if choix and nom.split(" ")[0] not in choix[0]:
                continue
            joues += 1
            # le fichier saboté l'est dans CHAQUE copie qui le porte (depuis le 20-11-2026 : les sept ; E16, E17 et E19
            # lancent JOUER, PREPARER et le juge de C, D et F) — restitué à l'octet
            cibles = [os.path.join(r, fichier) for r in racines if os.path.isfile(os.path.join(r, fichier))]
            originaux = {f: open(f, "rb").read() for f in cibles}
            for f in cibles:
                texte = originaux[f].decode("utf-8")
                if texte.count(avant) != 1:
                    raise RuntimeError("%s : le texte à saboter n'est pas unique (%d)" % (nom, texte.count(avant)))
                open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
            sab = lancer_la_sonde(*racines)
            rouges = [k for k, (ok, _) in sab.items() if not ok]
            for f in cibles:
                open(f, "wb").write(originaux[f])
            retire = lancer_la_sonde(*racines)
            verts = all(ok for ok, _ in retire.values()) and all(open(f, "rb").read() == originaux[f] for f in cibles)
            noms = {r.split(" ")[0] for r in rouges}
            pour_sa_raison = bool(rouges) if attendues is None else noms == attendues
            print("— %s — posé : %s ; retiré : %s" % (nom, ("ROUGE %s (%d) : %s%s" % (
                "✅" if pour_sa_raison else "❌", len(rouges), ", ".join(r.split(" ")[0] for r in rouges),
                "" if attendues is None else " (attendu : %s)" % ", ".join(sorted(attendues))))
                if rouges else "VERT ❌ (le sabotage ne se voit pas)", "VERT ✅" if verts else "ROUGE ❌"))
            if attendues is not None:   # la raison du rouge, lisible : le détail de chaque épreuve tombée
                for k in rouges:
                    print("      %s sous sabotage : %s" % (k.split(" ")[0], sab[k][1][:220]))
            rouge += (not pour_sa_raison) + (not verts)
        attendus = len(set(choix[0])) if choix else len(SABOTAGES)
        print("SABOTAGES JOUÉS : %d sur %d%s" % (joues, attendus, "" if choix else " (la série entière)"))
        if joues != attendus:
            print("  ❌ la série n'a pas été jouée entière")
            rouge += 1
        print("BILAN : %s" % ("TOUT TIENT" if not rouge else "%d défaut(s)" % rouge))
        return 0 if not rouge else 1
    except (OSError, RuntimeError, AssertionError, subprocess.TimeoutExpired) as x:
        print("ÉPREUVE IMPOSSIBLE (R-734) : %s: %s" % (type(x).__name__, x))
        return 2
    finally:
        if jetable:
            shutil.rmtree(jetable, ignore_errors=True)


if __name__ == "__main__":
    if len(sys.argv) == 10 and sys.argv[1] == "--sonde":
        sonde(*sys.argv[2:])
        sys.exit(0)
    sys.exit(main(sys.argv))
