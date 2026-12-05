#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""REFAIRE_LE_TEMOIN_DES_RESULTATS.py — Jeu 03-12-2026 (Paris), lot M du plan R505. Simulation uniquement : aucun ordre
réel, jamais.

LE SENS EN TÊTE — Le témoin de résultats d'une combinatoire (donnees/combinatoires/TEMOIN_RESULTATS_<S>_<E>.csv) est la
copie figée des résultats d'un lancement jugé bon : JOUER_LES_VERSIONS compare chaque nouveau jeu à lui, et c'est le
seul filet contre des frais doublés (⑨ ① de JOUER). Le lot D (A-1221, 03-12-2026 14h30) fait entrer les DIVIDENDES dans
le gain de chaque opération : « À REFAIRE PAR LE LOT M : le témoin des résultats de la moulinette, à cause des
dividendes ». Avec le témoin présent, JOUER refuse d'écrire (« les résultats ne retrouvent pas le témoin ») ; il faut
donc rejouer la combinatoire SANS témoin à côté, et rapporter le fichier. Ce programme le fait sur une copie jetable,
en un passage du circuit des épreuves longues (environ 3 à 4 minutes pour les 2 695 versions de C5E10-OBS-V1 sur le
fichier maître, mesure locale du 03-12-2026 : 20 s fixes + 0,06 s par version), et IMPRIME le fichier refait entre
deux marques pour qu'il revienne dans la sortie capturée. IL NE REMPLACE RIEN : figer le nouveau témoin appartient à
Jean-Luc (⑨ de `comparer_au_temoin` : « un témoin se fige sur décision de Jean-Luc ») ; l'ancien et le nouveau
s'affichent côte à côte en COMPTES (combien de versions changent), jamais en chiffres des années 2000-2023 (le témoin
porte 2024-2025).

① RÔLE — Rejouer une combinatoire sans son témoin, sur la copie, et imprimer les résultats refaits avec le compte des
  versions dont le chiffre change.
② CONTEXTE D'APPEL — Le circuit des épreuves longues (une entrée à ajouter à tests/LANCEMENT_DES_EPREUVES.json, voir la
  note du lot M) ; l'épreuve tests/EPREUVES_DU_LOT_M_Jeu_03-12-2026.py (M8, sur trois versions). Ligne de commande :
  `python3 -B programmes/REFAIRE_LE_TEMOIN_DES_RESULTATS.py <copie> <combinatoire relative à la copie> [--tranche=k/N]`.
③ ENTRÉE — la copie (racine SANS .git), la combinatoire ; `--tranche=` passé tel quel à JOUER (épreuve courte) ;
  `--dater` (réunion 3) : le témoin refait est AUSSI écrit dans la copie sous
  « TEMOIN_RESULTATS_<S>_<E>_AVEC_DIVIDENDES_ET_GLISSEMENT_<AAAA-MM-JJ_HHhMM>.csv » (création exclusive), son nom
  imprimé avant les marques : c'est le fichier neuf à rapporter au dépôt, à côté de l'ancien (R-713).
④ CONDITIONS D'ENTRÉE — la copie n'a pas de .git (on y déplace le témoin) ; le témoin existe (sinon rien à refaire) ;
  il porte une seule valeur de `cours_joues` (le fichier de cours sur lequel il a été fait, relu, jamais recopié : R-708).
⑤ SORTIE — le code : 0 refait et imprimé · 1 JOUER refuse ou un fichier manque · 2 usage faux ou copie avec .git (R-734).
⑥ TRAITEMENT — ① contrôler · ② lire `cours_joues` du témoin · ③ copier la combinatoire seule dans un dossier neuf de
  la copie (aucun témoin à côté : JOUER annonce « AUCUN TÉMOIN ») · ④ JOUER, avec `--cours=` du témoin · ⑤ compter les
  versions communes dont opérations, réussite exacte ou gain net changent · ⑥ imprimer le compte puis le fichier entre
  MARQUES.
⑦ UNITÉ — —
⑧ POURQUOI — A-1221 ; le témoin ne se refait jamais à la main (R-728 : ce qui se calcule ne s'écrit pas à la main).
⑨ CE QUI CLOCHE — ① Le témoin refait vaut pour le code de la copie jouée : il doit être joué sur la branche qui porte le
  lot D (dividendes) ET le lot M ; joué ailleurs, il témoigne d'autre chose. ② Les séries quotidiennes ne sont pas
  imprimées (le témoin n'en a pas besoin).
⑩ EFFET — écrit dans la copie (dossier `temoin_refait/`) ; lance JOUER.
⑪ TERMINAISON — rend la main ; JOUER est borné à 1 800 s.
"""
import csv
import os
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
MARQUES = ("=== DÉBUT DU TÉMOIN REFAIT ===", "=== FIN DU TÉMOIN REFAIT ===")
CHIFFRES = ("operations", "reussite_pourcents_exacte", "gain_net_euros")


def main(argv):
    """La ligne de commande.
    ① RÔLE — voir l'en-tête.
    ② CONTEXTE D'APPEL — `__main__`, l'épreuve M8.
    ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — voir l'en-tête.
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
    [rend: 1]
    ⑥ TRAITEMENT — voir l'en-tête.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — A-1221.
    ⑨ CE QUI CLOCHE — voir l'en-tête.
    ⑩ EFFET — voir l'en-tête.
    ⑪ TERMINAISON — rend la main ; un sous-processus borné.
    [sort: non]"""
    pos = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    # RÉUNION 3 (03-12-2026 ; A-1235 dividendes, A-1239 ; R-713 : un fichier neuf DATÉ, l'ancien jamais remplacé ;
    # DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) : « --dater » écrit AUSSI le témoin refait sous un nom daté, à côté de l'ancien
    dater = "--dater" in opts
    opts = [o for o in opts if o != "--dater"]
    if len(pos) != 2 or any(not o.startswith("--tranche=") for o in opts) or len(opts) > 1:
        print(__doc__.split("① RÔLE")[0])
        return 2
    copie, comb_rel = os.path.abspath(pos[0]), pos[1]
    # 03-12-2026 23h45 (A-1245) : un nom SANS dossier désigne donnees/combinatoires/<nom> — la table des épreuves
    # longues n'admet que des mots de 40 caractères sans « / » (ARGUMENT_FIGE du fabricant du circuit public).
    if "/" not in comb_rel:
        comb_rel = os.path.join("donnees", "combinatoires", comb_rel)
    if os.path.lexists(os.path.join(copie, ".git")):
        print("ARRÊT : %s porte .git — le témoin se refait sur une copie jetable" % copie)
        return 2
    comb = os.path.join(copie, comb_rel)
    nom = os.path.basename(comb)
    if not nom.startswith("COMBINATOIRE_") or not os.path.isfile(comb):
        print("ARRÊT : combinatoire absente ou mal nommée : %s" % comb_rel)
        return 1
    temoin = os.path.join(os.path.dirname(comb), "TEMOIN_RESULTATS_" + nom[len("COMBINATOIRE_"):])
    if not os.path.isfile(temoin):
        print("ARRÊT : aucun témoin à refaire à côté de %s" % comb_rel)
        return 1
    ancien = {r["id_version"]: r for r in csv.DictReader(open(temoin, encoding="utf-8-sig"))}
    cours = {r.get("cours_joues") for r in ancien.values()}
    if len(cours) != 1 or not next(iter(cours)):
        print("ARRÊT : le témoin porte %d fichiers de cours (%s) : un seul attendu" % (len(cours), sorted(map(str, cours))))
        return 1
    dossier = os.path.join(copie, "temoin_refait")
    os.makedirs(dossier, exist_ok=False)
    shutil.copyfile(comb, os.path.join(dossier, nom))
    sortie = os.path.join(dossier, "RESULTATS_REFAITS.csv")
    p = subprocess.run([sys.executable, "-B", os.path.join(copie, "programmes", "JOUER_LES_VERSIONS.py"), copie,
                        os.path.join(dossier, nom), sortie, "--cours=" + next(iter(cours))] + opts,
                       cwd=copie, capture_output=True, text=True, timeout=1800)
    print(p.stdout[-3000:])
    if p.returncode or not os.path.isfile(sortie):
        print("ARRÊT : JOUER rend %d : %s" % (p.returncode, p.stderr[-1500:]))
        return 1
    neuf = list(csv.DictReader(open(sortie, encoding="utf-8")))
    communes = [r for r in neuf if r["id_version"] in ancien]
    changees = [r["id_version"] for r in communes if any(r[c] != ancien[r["id_version"]].get(c) for c in CHIFFRES)]
    print("TÉMOIN REFAIT : %d versions jouées, %d dans l'ancien témoin (%d versions), %d dont un chiffre change "
          "(opérations, réussite exacte ou gain net) ; à figer par Jean-Luc, rien n'est remplacé"
          % (len(neuf), len(communes), len(ancien), len(changees)))
    if dater:
        from datetime import datetime
        from zoneinfo import ZoneInfo
        quand = datetime.now(ZoneInfo("Europe/Paris")).strftime("%Y-%m-%d_%Hh%M")
        date_nom = "%s_AVEC_DIVIDENDES_ET_GLISSEMENT_%s.csv" % (os.path.basename(temoin)[:-4], quand)
        with open(os.path.join(os.path.dirname(temoin), date_nom), "x", encoding="utf-8") as f:   # « x » : jamais écrasé
            f.write(open(sortie, encoding="utf-8").read())
        print("FICHIER DATÉ (R-713, l'ancien témoin gardé) : %s" % date_nom)
    print(MARQUES[0])
    print(open(sortie, encoding="utf-8").read(), end="")
    print(MARQUES[1])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
