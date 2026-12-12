#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fabrique le fichier FIGÉ du manque de la composition du jour, société par société, sur un témoin des 20 ans.

Simulation uniquement, jamais d'ordre réel.

① RÔLE — Mesurer, par la fonction même de la garde M (`JUGE_DES_STRATEGIES.manques_de_la_composition`), les séances
  où une société était dans le CAC 40 sans barre jouable dans le témoin, sur toute la durée du témoin, et l'écrire
  dans un fichier JSON horodaté, avec l'empreinte du témoin : la tolérance unique d'A-1382, que la garde lit.
② CONTEXTE D'APPEL — À la main, ou par le Chat, après chaque nouveau témoin figé (comblement, A-1377 ①) :
  `python3 -I -B programmes/FIGER_LE_MANQUE_DE_LA_COMPOSITION.py <racine> <témoin relatif> [--sortie <relatif>]
  [--decision A-NNNN]`.
  Exemple : `… . temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv`.
③ ENTRÉE — `<racine>` : la racine du dépôt · `<témoin>` : le fichier de cours, relatif à la racine · `--sortie` : le
  chemin du figé, relatif à la racine (par défaut temoins/MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR_<jour>_<JJ-MM-AAAA>_
  <HHhMM>.json, à l'heure de Paris) · `--decision` : le numéro d'une décision ÉCRITE de Jean-Luc au BACKLOG
  (BACKLOG_DECISIONS.md de la racine) qui permet un figé PLUS GRAND que l'ancien ; sans lui, un tel figé est refusé.
④ CONDITIONS D'ENTRÉE — Le témoin est déclaré figé (CONTRATS.FICHIERS_DE_COURS_FIGES) et porte les sociétés sorties
  (CONTRATS.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES) ; le fichier de sortie n'existe pas encore.
⑤ SORTIE — Un code de sortie : 0 si le figé est écrit et relu à l'identique ; 1 si le nouveau figé est REFUSÉ parce
  qu'il n'est pas inclus dans l'ancien, sans décision écrite (rien n'est écrit ; le programme dit les séances ×
  sociétés en plus) ; 2 si la fabrication n'a pas pu se faire (témoin non figé ou ne portant pas les sorties, sortie
  existante, ancien figé déclaré illisible ou modifié, décision nommée absente du BACKLOG, relecture différente) — R-734. Imprime le
  chemin, l'empreinte sha256 du figé (à déclarer dans CONTRATS.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR), le total et
  les sociétés, de la plus grande à la plus petite.
  [rend: rien]
⑥ TRAITEMENT — ① refuser un témoin non figé ou qui ne porte pas les sorties · ② lire par le lecteur unique
  (`lire_par_le_lecteur`, qui vérifie l'empreinte du témoin figé) · ③ mesurer de la première à la dernière séance lue
  (`manques_de_la_composition`) · ④ garder les sociétés à qui il manque au moins une séance · ⑤ écrire le JSON (champs
  de CONTRATS.CHAMPS_DU_MANQUE_FIGE), sans écraser · ⑥ le relire et le confronter à la mesure · ⑦ imprimer.
  AVANT ⑤ : confronter le nouveau figé à l'ANCIEN, celui que déclare CONTRATS.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR
  (`ajouts_hors_de_l_ancien`) : toute paire (société, séance) du nouveau absente de l'ancien est un AGRANDISSEMENT ;
  s'il y en a, le figé est refusé (code 1), sauf `--decision A-NNNN` présent au BACKLOG, auquel cas il est écrit et
  l'agrandissement est dit, avec la décision.
⑦ UNITÉ — Des séances × sociétés.
⑧ POURQUOI — A-1382 ① (décision de Jean-Luc du 10-12-2026 à 19h07) : « le manque est mesuré SOCIÉTÉ PAR SOCIÉTÉ sur
  le fichier des 20 ans par la fonction de la garde (R-708), FIGÉ dans un fichier fabriqué par programme (R-728) ».
  Mesure sur TOUTE la durée du témoin, pas sur la seule partie de réglage : la garde confronte la fenêtre qu'elle
  juge (réglage, examen ou 2000-2023), qui doit toujours être incluse. LE REFUS DE L'AGRANDISSEMENT : A-1382 ②
  (même décision) dit que le manque « ne fait que diminuer à chaque comblement (envois ABC de Jean-Luc, A-1377 ①) et
  le figé se refait alors par programme » ; la garde refuse un manque qui grandit, mais un figé refait plus grand
  aurait élargi la tolérance sans que personne ne le voie, dès que son empreinte était déclarée au contrat. Le
  programme qui refait le figé est donc le point où l'agrandissement se refuse (superviseur R-759 du 11-12-2026,
  non bloquant n°1). Exemple : un nouveau témoin qui perdrait la barre de Suez du 2005-09-28 ferait entrer cette
  séance dans le nouveau figé ; elle n'est pas dans l'ancien : refus, « 1 séance(s) × société(s) en plus ».
⑨ CE QUI CLOCHE — L'empreinte du figé se déclare À LA MAIN au contrat (comme celle d'un témoin) : le programme
  l'imprime, il n'écrit pas le contrat. · Une société renumérotée dans la table des identités sortirait du figé, et
  sa nouvelle clé serait vue comme un agrandissement (refus : à trancher par décision). · Un témoin PROLONGÉ (des
  séances après la fin de l'ancien) dont une société manque une séance nouvelle est refusé de même : la règle ne
  distingue pas « plus long » de « plus troué » (choix de l'agent, le plus strict ; à confirmer par Jean-Luc). · La
  décision n'est vérifiée que par la présence de sa ligne au BACKLOG, pas par son contenu.
⑩ EFFET — Écrit UN fichier sous la racine (jamais d'écrasement), sauf refus. Lit le témoin, les tables de l'indice,
  le référentiel, l'ancien figé déclaré, le BACKLOG (s'il faut y chercher la décision).
⑪ TERMINAISON — Sort par sys.exit (0 ou 2). Aucun de mes appels ne peut ne pas revenir.
  [sort: oui]
"""
import datetime
import hashlib
import json
import os
import sys

SERT = ("A-1382 ① — décision de Jean-Luc du 10-12-2026 à 19h07 (« 1 » à « Que faire pour les suivantes ? ») : "
        "manque de la composition du jour mesuré société par société, figé, accepté pour toutes les stratégies ; "
        "s'il grandit, refus. Simulation uniquement.")


def fabriquer(racine, temoin):
    """Rend le contenu du figé pour un témoin, mesuré par la fonction de la garde.

    ① RÔLE — Le calcul du figé, sans écriture (pour `main` et pour les épreuves).
    ② CONTEXTE D'APPEL — `main` ; les épreuves tests/EPREUVES_DU_MANQUE_FIGE_Jeu_10-12-2026.py.
    ③ ENTRÉE — `racine` : la racine · `temoin` : le témoin, relatif à la racine.
    ④ CONDITIONS D'ENTRÉE — Celles du programme (④).
    ⑤ SORTIE — UNE valeur : le dictionnaire du figé, sans « horodatage » (le contenu, que l'heure ne change pas).
      [rend: 1]
    ⑥ TRAITEMENT — ⑥ ① à ④ du programme.
    ⑦ UNITÉ — Des séances × sociétés.
    ⑧ POURQUOI — R-708 : la mesure est celle de la garde, `manques_de_la_composition`, jamais une recopie.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit des fichiers ; ajoute racine/programmes au chemin des modules.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (témoin non figé, ne portant pas les sorties, ou lecture refusée).
      [sort: non]
    """
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    import JUGE_DES_STRATEGIES as J
    temoin = temoin.replace(os.sep, "/")
    if temoin not in C.FICHIERS_DE_COURS_FIGES:
        raise ValueError("%s n'est pas déclaré figé (CONTRATS.FICHIERS_DE_COURS_FIGES) : un manque ne se fige que sur "
                         "un témoin figé" % temoin)
    if temoin not in C.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES:
        raise ValueError("%s ne porte pas les sociétés sorties (CONTRATS.FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_"
                         "SORTIES) : son manque ne dirait pas la composition" % temoin)
    mnemo = J.table_mnemoniques(J.trouver(racine, "REFERENTIEL_VALEURS"))
    cours, lecture = J.lire_par_le_lecteur(racine, temoin, mnemo)
    debut, fin = lecture["seances"][0], lecture["seances"][-1]
    manques = J.manques_de_la_composition(racine, cours, lecture, mnemo, debut, fin)
    societes = [{"cle": k, "societe": s["societe"], "motif": s["motif"], "seances": s["manque"]}
                for k, s in manques.items() if s["manque"]]
    societes.sort(key=lambda s: (-len(s["seances"]), s["societe"], s["cle"]))
    return {"sert": SERT, "fabrique_par": "programmes/FIGER_LE_MANQUE_DE_LA_COMPOSITION.py", "temoin": temoin,
            "sha256_du_temoin": lecture["sha256"], "periode": [debut, fin],
            "total": sum(len(s["seances"]) for s in societes), "societes": societes}


def ajouts_hors_de_l_ancien(racine, fige):
    """Rend les paires (société, séance) du nouveau figé qui ne sont pas dans l'ancien figé déclaré.

    ① RÔLE — Dire si un figé refait AGRANDIT la tolérance d'A-1382 (il ne doit que diminuer).
    ② CONTEXTE D'APPEL — `main`, avant toute écriture ; les épreuves tests/EPREUVES_DU_MANQUE_FIGE_Jeu_10-12-2026.py.
    ③ ENTRÉE — `racine` : la racine · `fige` : le dictionnaire rendu par `fabriquer`.
    ④ CONDITIONS D'ENTRÉE — CONTRATS.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR déclare l'ancien (chemin, sha256).
    ⑤ SORTIE — DEUX valeurs : le chemin de l'ancien figé ; la liste triée des ajouts (clé, société, séance), vide si
      le nouveau est inclus dans l'ancien.
      [rend: 2]
    ⑥ TRAITEMENT — ① lire l'ancien par son chemin déclaré · ② confronter son empreinte à la déclaration (un ancien
      modifié ne peut pas servir de borne) · ③ ensemble des paires (clé, séance) de l'ancien · ④ chaque paire du
      nouveau absente de cet ensemble est un ajout.
    ⑦ UNITÉ — Des séances × sociétés.
    ⑧ POURQUOI — A-1382 ② (Jean-Luc, 10-12-2026 à 19h07) : le manque « ne fait que diminuer ». La comparaison se fait
      par la CLÉ de la société (numéro de la table des identités), celle que la garde M emploie : le nom peut changer.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit l'ancien figé ; ajoute racine/programmes au chemin des modules.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (ancien non déclaré, illisible, modifié, ou mal formé). Aucun de
      mes appels ne peut ne pas revenir.
      [sort: non]
    """
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    decl = getattr(C, "MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR", None)
    if not (isinstance(decl, dict) and decl.get("chemin") and decl.get("sha256")):
        raise ValueError("aucun ancien figé déclaré (CONTRATS.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR) : rien ne borne "
                         "le nouveau")
    try:
        with open(os.path.join(racine, decl["chemin"]), "rb") as f:
            octets = f.read()
    except OSError as e:
        raise ValueError("ancien figé %s illisible (%s)" % (decl["chemin"], e.__class__.__name__))
    if hashlib.sha256(octets).hexdigest() != decl["sha256"]:
        raise ValueError("ancien figé %s modifié : son empreinte n'est plus %s ; il ne peut pas servir de borne"
                         % (decl["chemin"], decl["sha256"][:16]))
    try:
        ancien = {(s["cle"], d) for s in json.loads(octets.decode("utf-8"))["societes"] for d in s["seances"]}
    except (ValueError, KeyError, TypeError) as e:
        raise ValueError("ancien figé %s mal formé (%s)" % (decl["chemin"], e.__class__.__name__))
    ajouts = sorted((s["cle"], s["societe"], d) for s in fige["societes"] for d in s["seances"]
                    if (s["cle"], d) not in ancien)
    return decl["chemin"], ajouts


# P5-2 du relu préparatoire 5 de Cowork (12-12-2026) : LA SEULE FORME d'une décision d'agrandir le figé, écrite UNE fois
# (R-708). Elle doit OUVRIR la deuxième case de la ligne du BACKLOG ; « R-519 » ou « Jean-Luc « … » » cherchés n'importe
# où dans une ligne de plusieurs milliers de caractères acceptaient A-1394, A-1396 et A-1400 (qui ne décident rien sur
# le figé) et refusaient A-1382.
FORME_DE_LA_DECISION_D_AGRANDIR = (r"\*\*AGRANDIR LE MANQUE FIGÉ — DÉCISION DE JEAN-LUC DU [0-9]{2}-[0-9]{2}-[0-9]{4} À "
                                   r"[0-9]{2}h[0-9]{2}\*\* : «[^»]+»")


def decision_ecrite(racine, numero):
    """Dit si la décision `numero` (A-NNNN) est, au BACKLOG de la racine, une décision écrite d'agrandir le figé.

    ① RÔLE — Vérifier qu'un agrandissement du figé s'appuie sur une décision ÉCRITE de Jean-Luc qui porte sur LUI, pas
      sur un mot passé en option ni sur une ligne qui parle d'autre chose.
    ② CONTEXTE D'APPEL — `main`, quand `--decision` est donné.
    ③ ENTRÉE — `racine` · `numero` : texte, « A-1234 ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai si BACKLOG_DECISIONS.md porte une ligne qui commence par « | A-1234 | » (le numéro
      entier, ancré) et dont la case suivante COMMENCE par la forme FORME_DE_LA_DECISION_D_AGRANDIR, exemple :
      « **AGRANDIR LE MANQUE FIGÉ — DÉCISION DE JEAN-LUC DU 12-12-2026 À 09h15** : « oui, agrandis » ».
      [rend: 1]
    ⑥ TRAITEMENT — Lire le BACKLOG ; chercher la ligne du numéro exact ; confronter le début de sa deuxième case à la
      forme.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1382 ② (Jean-Luc, 10-12-2026 à 19h07) : le manque « ne fait que diminuer » ; l'agrandir demande sa
      décision écrite. P-3 du relu préparatoire 4 (la seule présence de la ligne suffisait : A-1, A-1393) puis P5-2 du
      relu préparatoire 5 de Cowork (12-12-2026 : sur le vrai BACKLOG, A-1394, A-1396 et A-1400 acceptées, aucune ne
      décidant d'agrandir) : la forme est explicite, unique, et en tête de la case. Au 12-12-2026, AUCUNE ligne du vrai
      BACKLOG ne la porte : aucun agrandissement n'a été décidé (A-1382 fonde la règle, elle ne décide pas d'agrandir).
    ⑨ CE QUI CLOCHE — La forme reste une forme : une ligne qui la contrefait passerait ; le fond reste au relecteur.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ; faux si le BACKLOG est illisible.
      [sort: non]
    """
    import re
    if not re.fullmatch(r"A-[0-9]+", numero or ""):
        return False
    debut = "| %s | " % numero
    try:
        with open(os.path.join(racine, "BACKLOG_DECISIONS.md"), encoding="utf-8") as f:
            return any(ligne.startswith(debut)
                       and re.match(FORME_DE_LA_DECISION_D_AGRANDIR, ligne[len(debut):]) is not None   # P5-2
                       for ligne in f)
    except OSError:
        return False


def main():
    """Lit la ligne de commande, fabrique, écrit sans écraser, relit, imprime.

    ① RÔLE — Le programme.
    ② CONTEXTE D'APPEL — La ligne de commande (② du programme).
    ③ ENTRÉE — sys.argv.
    ④ CONDITIONS D'ENTRÉE — Celles du programme.
    ⑤ SORTIE — Rien ; le code de sortie (⑤ du programme).
      [rend: rien]
    ⑥ TRAITEMENT — ⑥ du programme, ⑤ à ⑦.
    ⑦ UNITÉ — Des séances × sociétés.
    ⑧ POURQUOI — R-734 : ce qui n'a pas pu se faire sort en code non nul.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit le figé.
    ⑪ TERMINAISON — sys.exit(0) ou sys.exit(2).
      [sort: oui]
    """
    args = sys.argv[1:]
    sortie, decision = None, None
    if "--sortie" in args:
        i = args.index("--sortie")
        sortie = args[i + 1]
        del args[i:i + 2]
    if "--decision" in args:
        i = args.index("--decision")
        decision = args[i + 1] if i + 1 < len(args) else ""
        del args[i:i + 2]
    if len(args) != 2:
        print("usage : FIGER_LE_MANQUE_DE_LA_COMPOSITION.py <racine> <témoin relatif> [--sortie <relatif>]")
        sys.exit(2)
    racine, temoin = os.path.abspath(args[0]), args[1]
    from zoneinfo import ZoneInfo
    maintenant = datetime.datetime.now(ZoneInfo("Europe/Paris"))
    jours = ("Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim")
    if sortie is None:
        sortie = "temoins/MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR_%s_%s.json" % (
            jours[maintenant.weekday()], maintenant.strftime("%d-%m-%Y_%Hh%M"))
    chemin = os.path.join(racine, sortie)
    if os.path.exists(chemin):
        print("ÉCHEC : %s existe déjà ; un figé ne s'écrase jamais" % sortie)
        sys.exit(2)
    try:
        fige = fabriquer(racine, temoin)
    except ValueError as e:
        print("ÉCHEC : %s" % e)
        sys.exit(2)
    # LE FIGÉ NE FAIT QUE DIMINUER (A-1382 ②) : un nouveau figé qui n'est pas inclus dans l'ancien est refusé, sauf
    # décision écrite de Jean-Luc nommée par --decision.
    try:
        ancien, ajouts = ajouts_hors_de_l_ancien(racine, fige)
    except ValueError as e:
        print("ÉCHEC : %s" % e)
        sys.exit(2)
    if ajouts:
        dit = " · ".join("%s %s %s" % a for a in ajouts[:5]) + (" · …" if len(ajouts) > 5 else "")
        if decision is None:
            print("REFUS : le nouveau figé n'est pas inclus dans l'ancien (%s) — %d séance(s) × société(s) en plus : %s. "
                  "A-1382 ② : le manque ne fait que diminuer. Rien n'est écrit ; un agrandissement demande une "
                  "décision écrite de Jean-Luc, nommée par --decision A-NNNN." % (ancien, len(ajouts), dit))
            sys.exit(1)
        if not decision_ecrite(racine, decision):
            print("ÉCHEC : la décision « %s » n'a pas de ligne au BACKLOG (BACKLOG_DECISIONS.md)" % decision)
            sys.exit(2)
        print("AGRANDISSEMENT SUR DÉCISION ÉCRITE %s : %d séance(s) × société(s) en plus de l'ancien (%s) : %s"
              % (decision, len(ajouts), ancien, dit))
    fige["horodatage"] = maintenant.strftime("%Y-%m-%d_%Hh%M")
    texte = json.dumps(fige, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    with open(chemin, "w", encoding="utf-8", newline="\n") as f:
        f.write(texte)
    with open(chemin, "rb") as f:
        octets = f.read()
    if json.loads(octets.decode("utf-8")) != fige:
        print("ÉCHEC : le figé relu diffère de la mesure")
        sys.exit(2)
    print("FIGÉ ÉCRIT : %s" % sortie)
    print("  sha256 du figé : %s (à déclarer dans CONTRATS.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR)"
          % hashlib.sha256(octets).hexdigest())
    print("  témoin : %s (sha256 %s)" % (fige["temoin"], fige["sha256_du_temoin"]))
    print("  période : %s..%s · total : %d séances × sociétés · %d sociétés"
          % (fige["periode"][0], fige["periode"][1], fige["total"], len(fige["societes"])))
    for s in fige["societes"]:
        print("   %6d  %-42s %-14s %s  %s..%s" % (len(s["seances"]), s["societe"][:42], s["cle"], s["motif"],
                                                 s["seances"][0], s["seances"][-1]))
    sys.exit(0)


if __name__ == "__main__":
    main()
