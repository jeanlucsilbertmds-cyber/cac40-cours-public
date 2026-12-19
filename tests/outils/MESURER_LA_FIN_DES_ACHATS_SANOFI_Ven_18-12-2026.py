#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MESURER_LA_FIN_DES_ACHATS_SANOFI — versé au dépôt le Sam 19-12-2026 (relecture de Cowork du 18-12-2026 à 23h32,
défaut RD-2 : « les scripts de mesure restent hors dépôt ») depuis /tmp/exp3_mesure_apres.py, écrit par le Chat le
18-12-2026 vers 22h10. Le calcul est inchangé ; seuls la racine en argument et ce texte ont été ajoutés.
Simulation uniquement.

① RÔLE — Mesurer, sur les cours du témoin des 20 ans, que le recul de la fin des achats de la porte (décision de
  Jean-Luc du 18-12-2026 à 16h30, « 1 » : les achats s'arrêtent « délai le plus long des versions jugées ensemble
  + 1 » séances avant la fin des années d'examen) ne laisse plus aucun achat revendu après la fin de l'examen —
  le cas SANOFI cité au §10.4 de gouvernance/COMMENT_UNE_STRATEGIE_EST_REGLEE_PUIS_JUGEE.md.
② CONTEXTE D'APPEL — À la main : `python3 -B tests/outils/MESURER_LA_FIN_DES_ACHATS_SANOFI_Ven_18-12-2026.py
  [<racine>]` ; la racine est un clone du dépôt (par défaut, le dossier courant).
③ ENTRÉE — La racine ; y sont lus programmes/ (COMMUN, JOUER_LES_VERSIONS, JUGER_UNE_FICHE) et
  temoins/TEMOIN_VINGT_ANS_*.csv (le premier trouvé, colonnes valeur, date, open, high, low).
④ CONDITIONS D'ENTRÉE — Le témoin des 20 ans est présent (sinon IndexError) ; ses dates sont en AAAA-MM-JJ.
⑤ SORTIE — Aucune valeur rendue ; DEUX lignes écrites, une par version de l'envoi {20, « aucune »} : la fin des
  achats et le nombre d'achats revendus après le 2023-12-29, avec les quatre premiers. Sortie relevée le
  19-12-2026 à la pointe de main d64dca64e : « version h=20, délai de l'envoi 20 : fin des achats 2023-11-28 ;
  revendus après 2023-12-29 : 0 [] » et la même ligne pour h=aucune.
⑥ TRAITEMENT — ① lire le témoin, trier chaque valeur par date · ② univers = les valeurs cotées au 2023-12-29 ·
  ③ pour chaque version, le délai de l'envoi par `JOUER_LES_VERSIONS.delai_le_plus_long` (comme
  `_preparer_le_jeu`), puis la fin des achats par la vraie fonction `JUGER_UNE_FICHE.fin_des_achats_reculee` sur
  l'examen 2018-10-15 → 2023-12-29 · ④ un oracle simple (achète si le cours touche +8 % avant −1 % en 10 séances
  après l'Open du lendemain), sur les signaux du 2023-11-01 à la fin des achats ; revente au premier +4 % · ⑤ compter
  les reventes après le 2023-12-29.
⑦ UNITÉ — Des dates AAAA-MM-JJ ; des achats.
⑧ POURQUOI — Le §10.4 cite cette mesure (« avant : 1 achat SANOFI le 29-12-2023, revendu le 04-01-2024 ; après :
  0 ») ; une mesure citée doit pouvoir être rejouée depuis le dépôt (RD-2, R-732).
⑨ CE QUI CLOCHE — ① L'oracle n'est pas `jouer` : ni stop, ni horizon, ni frais, une seule position non imposée ;
  il mesure le recul, pas le jeu de la porte. ② La fenêtre des signaux commence au 2023-11-01 : un achat plus ancien
  encore ouvert le 29-12-2023 n'est pas vu. ③ Le cas « avant » (sans recul) n'est plus rejouable : la fonction
  d'avant n'existe plus ; il vient du rapport echanges/AVIS_EXPERT_VERDICTS_TEMOIN_2026-12-18.md.
⑩ EFFET — Écrit à l'écran seulement.
⑪ TERMINAISON — Rend la main ; aucun appel qui puisse ne pas revenir.
"""
import sys, os, csv, collections
RACINE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
os.chdir(RACINE)
sys.path.insert(0, "programmes")
import COMMUN, JOUER_LES_VERSIONS as JV, JUGER_UNE_FICHE as JF
f = [l for l in os.listdir("temoins") if l.startswith("TEMOIN_VINGT_ANS") and l.endswith(".csv")][0]
cours = collections.defaultdict(list)
for r in csv.DictReader(open("temoins/" + f, encoding="utf-8")):
    cours[r["valeur"]].append(r)
for v in cours: cours[v].sort(key=lambda b: b["date"])
univ = [v for v in cours if cours[v][-1]["date"] >= "2023-12-29"]
periode = ("2018-10-15", "2023-12-29")
envoi = [20, COMMUN.HORIZON_AUCUNE]
d_envoi = JV.delai_le_plus_long(envoi)                       # _juger_un_envoi_dans_la_fenetre


def oracle(o, i, hausse=0.08, baisse=0.01, hz=10):
    """Dit si l'oracle achète au signal du jour i.

    ① RÔLE — Le signal de la mesure : vrai si, après l'Open du lendemain, le cours touche +8 % avant −1 % en 10 séances.
    ② CONTEXTE D'APPEL — La boucle principale, une fois par séance et par valeur.
    ③ ENTRÉE — `o` : les barres d'une valeur (open, high, low, date) · `i` : l'indice du jour du signal · `hausse`,
      `baisse`, `hz` : seuils et fenêtre.
    ④ CONDITIONS D'ENTRÉE — `i + 1 < len(o)`.
    ⑤ SORTIE — UNE valeur : un booléen.
    ⑥ TRAITEMENT — parcourir les `hz` séances après l'Open du lendemain ; la baisse est testée avant la hausse.
    ⑦ UNITÉ — Fractions de prix.
    ⑧ POURQUOI — Un signal qui connaît l'avenir donne beaucoup d'achats : le recul se voit clairement.
    ⑨ CE QUI CLOCHE — La baisse testée avant la hausse dans la même séance : convention pessimiste, non mesurée.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
    """
    op = float(o[i+1]["open"])
    for j in range(i+1, min(len(o), i+1+hz)):
        if float(o[j]["low"]) <= op*(1-baisse): return False
        if float(o[j]["high"]) >= op*(1+hausse): return True
    return False


for h in envoi:
    delai = JV.delai_le_plus_long([h, d_envoi])               # _preparer_le_jeu
    per, r = JF.fin_des_achats_reculee(cours, univ, periode, delai)
    fin = per[1]
    hors = []
    for v in univ:
        o = cours[v]
        for i in range(len(o)-1):
            d = o[i]["date"]
            if not ("2023-11-01" <= d <= fin) or not oracle(o, i): continue
            op = float(o[i+1]["open"])
            for j in range(i+1, len(o)):
                if float(o[j]["high"]) >= op*1.04:
                    if o[j]["date"] > "2023-12-29": hors.append((v, d, o[i+1]["date"], o[j]["date"]))
                    break
    print("version h=%s, délai de l'envoi %s : fin des achats %s ; revendus après 2023-12-29 : %d %s" % (h, delai, fin, len(hors), hors[:4]))
