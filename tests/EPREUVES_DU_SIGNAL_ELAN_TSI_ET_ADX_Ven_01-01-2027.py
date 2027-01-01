#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_ELAN_TSI_ET_ADX_Ven_01-01-2027.py — Ven 01-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. La seconde moitié de tests/EPREUVES_DU_SIGNAL_ELAN_Ven_01-01-2027.py : les fiches TSI-ACHATS-MM200 (C-42) et
ADX-HAUSSE-5 (C-48). Tout est écrit là-bas ; ce fichier choisit seulement les règles à jouer.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_ELAN_TSI_ET_ADX_Ven_01-01-2027.py <racine> [--saboter]

① RÔLE — Voir le sens. ② CONTEXTE D'APPEL — À la main, ou par la certification. ③ ENTRÉE — `<racine>`. ④ CONDITIONS D'ENTRÉE —
Le témoin des 20 ans est dans la copie. ⑤ SORTIE — UNE valeur, le code : 0, 1 ou 2. ⑥ TRAITEMENT — Le banc. ⑦ UNITÉ — —
⑧ POURQUOI — R-731, R-732. ⑨ CE QUI CLOCHE — Voir le banc. ⑩ EFFET — Lit seulement. ⑪ TERMINAISON — Bornée. [sort: oui — code]
"""
import importlib.util
import os
import sys

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("elan", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                                    "EPREUVES_DU_SIGNAL_ELAN_Ven_01-01-2027.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

if __name__ == "__main__":
    sys.exit(E.jouer(E.CAS[2:]))
