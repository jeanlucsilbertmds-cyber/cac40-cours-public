#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""JOUER_LES_SABOTAGES_DE_LA_PBO — versé au dépôt le Sam 19-12-2026 (relecture de Cowork du 18-12-2026 à 23h32,
défaut RD-2) depuis /tmp/outil_sab/jouer_sab_pbo.py, écrit par le Chat le 18-12-2026. Le calcul est inchangé ; seul
ce texte a été ajouté. Simulation uniquement.

① RÔLE — Jouer chaque sabotage de tests/EPREUVES_DU_SHARPE_DEGONFLE_ET_DE_LA_PBO_Ven_27-11-2026.py (dont S25 à S28,
  la PBO « sans objet » des réglages identiques au centime, décision de Jean-Luc du 18-12-2026 à 20h21) et dire s'il
  MORD, alors que le cas E8i y est rouge en Z0 (défaut préexistant, A-1546).
② CONTEXTE D'APPEL — À la main : `python3 -B tests/outils/JOUER_LES_SABOTAGES_DE_LA_PBO_Ven_18-12-2026.py <racine>`,
  la racine étant un clone du dépôt. Le jeu d'épreuves lui-même ne sait pas dire « mord » quand Z0 est rouge.
③ ENTRÉE — La racine (argument obligatoire, sinon IndexError).
④ CONDITIONS D'ENTRÉE — Le jeu d'épreuves existe sous la racine et expose `SABOTAGES` et `lancer(racine, nom)` →
  (code, sortie).
⑤ SORTIE — Aucune valeur rendue ; une ligne par sabotage (« MORD », « MUET » ou « INTROUVABLE ») puis une ligne
  « == N sabotage(s), M muet(s) ou introuvable(s) hors E8i ».
⑥ TRAITEMENT — Charger le jeu d'épreuves ; pour chaque sabotage, le lancer ; il MORD si un cas AUTRE qu'E8i est
  rouge ou a levé ; « CIBLE INTROUVABLE » (code 2) et aucune ligne rouge comptent comme muets.
⑦ UNITÉ — Des sabotages.
⑧ POURQUOI — La note de la livraison travail-recul-commun cite ses sorties pour S25 à S28 ; une sortie citée doit
  pouvoir être rejouée depuis le dépôt (RD-2, R-732).
⑨ CE QUI CLOCHE — ① Un sabotage qui ne ferait rougir qu'E8i serait compté MUET, même s'il mord vraiment sur E8i.
  ② « mord » ne vérifie pas que le cas rougi est celui que vise le sabotage. ③ Le code de sortie est toujours 0 :
  le résultat se lit à l'écran, pas au code (contraire à R-734, consigné ici et non corrigé).
⑩ EFFET — Celui du jeu d'épreuves (copies dans /tmp, effacées par lui).
⑪ TERMINAISON — Rend la main quand chaque sabotage a été joué ; chaque lancement est borné par le jeu d'épreuves.
"""
import sys, importlib.util
racine = sys.argv[1]
spec = importlib.util.spec_from_file_location("ep", racine + "/tests/EPREUVES_DU_SHARPE_DEGONFLE_ET_DE_LA_PBO_Ven_27-11-2026.py")
ep = importlib.util.module_from_spec(spec); spec.loader.exec_module(ep)
muets = 0
for nom in ep.SABOTAGES:
    c, s = ep.lancer(racine, nom)
    rouges = [l.strip() for l in s.splitlines() if (l.strip().startswith("ROUGE") or "a levé" in l) and " E8i " not in l]
    if c == 2 and "CIBLE INTROUVABLE" in s:
        print("INTROUVABLE %s" % nom); muets += 1
    elif rouges:
        print("MORD   %s : %s" % (nom, rouges[0][:110]))
    else:
        print("MUET   %s (code %d)" % (nom, c)); muets += 1
print("== %d sabotage(s), %d muet(s) ou introuvable(s) hors E8i" % (len(ep.SABOTAGES), muets))
