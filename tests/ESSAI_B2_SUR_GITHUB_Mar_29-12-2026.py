#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TRANSPORT SUR GITHUB DE L'ESSAI B2 (A-1668) : fausses stratégies sur vrais cours. SIMULATION UNIQUEMENT.

① RÔLE — Jouer une tranche de etudes/METEO_EGALE_2026-12-28/ESSAI_SUR_VRAIS_COURS.py et écrire ses lettres brutes, sans aucune part.
② CONTEXTE D'APPEL — Famille « EssaiB2 » du circuit des épreuves longues, sur une branche de calcul seulement ; jamais installé.
③ ENTRÉE — <copie du dépôt> <k> <n>. ④ CONDITIONS — celles de l'essai. ⑤ SORTIE — le code de l'essai ; 0 finie. [rend: 1]
⑥ TRAITEMENT — l'essai écrit son fichier dans un dossier temporaire ; ce fichier est recopié à l'écran entre deux repères.
⑦ UNITÉ — —. ⑧ POURQUOI — 12 heures estimées sur la machine du Chat à 2 cœurs (12 histoires en 12 minutes). ⑨ CE QUI CLOCHE — —.
⑩ EFFET — un dossier temporaire, effacé. ⑪ TERMINAISON — bornée par le circuit (330 minutes).
"""
import os
import subprocess
import sys
import tempfile

if __name__ == "__main__":
    racine, k, n = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3]
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run([sys.executable, "-B", "tests/ESSAI_SUR_VRAIS_COURS_TRANSPORTE_Mar_29-12-2026.py", ".", "--dossier=" + d,
                            "--forme=B2", "--vrais-cours", "--tranche", k, n], cwd=racine)
        for f in sorted(os.listdir(d)):
            print("DEBUT_FICHIER", f)
            print(open(os.path.join(d, f), encoding="utf-8").read())
            print("FIN_FICHIER", f)
    sys.exit(r.returncode)
