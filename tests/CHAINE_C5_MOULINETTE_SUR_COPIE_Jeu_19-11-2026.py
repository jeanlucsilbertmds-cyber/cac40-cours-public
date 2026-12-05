#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CHAINE_C5_MOULINETTE_SUR_COPIE_Jeu_19-11-2026.py — Jeu 19-11-2026 (Paris). Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. A-916 (C5 sert à éprouver TOUTE la chaîne, verdict « déjà vu, ne prouve rien ») et A-917 (sur une COPIE,
rien au vrai registre). L'épreuve tests/EPREUVE_DE_LA_CHAINE_C5_SUR_COPIE_Jeu_19-11-2026.py lançait le juge sur UNE
version de C5 sans passer par la moulinette. Ce programme rejoue la chaîne OFFICIELLE d'A-541 (en-tête de
programmes/JOUER_LES_VERSIONS.py), dans l'ordre, sans en sauter : ⓪ PREPARER_LES_VARIABLES… · ① DECLINER_LES_STRATEGIES ·
② JOUER_LES_VERSIONS · ③ TRIER_LES_VARIANTES · ④ le juge — puis la fiche marquée, puis le circuit du soir.

① RÔLE — Une étape par appel (chaque appel tient sous 10 minutes, consigne du 19-11-2026 : lots au premier plan) :
  copie · preparer · decliner · jouer <k> <N> (k = 0 … N-1) · assembler · trier · juger · fiche · soir · bilan.
  ⓪ à ④ PASSENT PAR programmes/ENCHAINER_LA_MOULINETTE.py (relecteur du 19-11-2026, M2 ; superviseur R-759 du
  19-11-2026, ⑥) : la porte du juge exige le journal de la chaîne et la fiche MARQUÉE que l'enchaîneur écrit.
② CONTEXTE D'APPEL — À la main : `python3 -B tests/CHAINE_C5_MOULINETTE_SUR_COPIE_Jeu_19-11-2026.py <racine> <travail>
  <étape> [argument]`, les étapes dans l'ordre ci-dessus.
  D'UN TENANT (21-11-2026) : `python3 -B tests/CHAINE_C5_MOULINETTE_SUR_COPIE_Jeu_19-11-2026.py <racine>` — le
  programme fabrique son dossier de travail (sous /dev/shm s'il existe), joue toutes les étapes dans l'ordre, la
  moulinette en TRANCHES_D_UN_TENANT tranches, s'arrête à la première étape qui ne rend pas 0 et rend son code, puis
  efface le dossier. Raison : la certification de nuit (programmes/CERTIFIER_LA_VERSION.py, `lister_les_epreuves`)
  lance chaque tests/*.py avec la seule copie en argument ; sans ce mode, l'épreuve rendait 2 chaque nuit (passage
  44852703801).
③ ENTRÉE — `<racine>` : un clone ou worktree (jamais modifié) ; `<travail>` : un dossier hors de la racine, qui reçoit la
  copie (<travail>/depot) et tout ce que les étapes écrivent.
④ CONDITIONS D'ENTRÉE — La racine est un dépôt git et porte la combinatoire validée de C5E10-OBS-V1 E01 et son témoin.
⑤ SORTIE — UNE valeur, le code de sortie : 0 si l'étape a tenu, 1 sinon, 2 si l'étape n'a pas pu tourner, 3 si le
  tri ne retient aucune version (ligne « ÉCARTÉES PAR BARRE » citée ; d'un tenant, le bilan est joué, puis 0 si le rejet
  est expliqué par les barres et que le bilan tient : le rejet du vrai C5 est le résultat attendu — décision de Jean-Luc
  du 05-12-2026 à 12h57). « --saboter-la-correction » : voir `verdict_du_sabotage`. [rend: 1]
⑥ TRAITEMENT — voir chaque fonction `etape_*`.
⑦ UNITÉ — Euros pour 100 000 € par opération ; tp et sl en fractions dans les versions ; horizon en séances.
⑧ POURQUOI — R-708 : chaque calcul vit dans le programme du circuit ; ce fichier ne fait que les lancer et relever.
⑨ CE QUI CLOCHE — ① LA MOULINETTE EST JOUÉE PAR TRANCHES (consigne : moins de 10 minutes par appel), par l'option
  --tranche=k/N de JOUER_LES_VERSIONS, puis assemblée par --assembler (témoin entier comparé) : les lots fabriqués ici
  jusqu'au 19-11-2026 sont retirés (le découpage vit dans JOUER, une fois — R-708). ② ⓪ propose aujourd'hui une autre grille que la grille validée (le stop s'étend à 15 % et « sans
  stop ») : la chaîne joue la table VALIDÉE (« Jean-Luc le 08-10-2026 »), et ⓪ n'est que rejoué et comparé.
  ③ LA PÉRIODE JOUÉE EST CELLE DE LA FICHE (2024-01-02 → 2026-07-10, cours maître), PAS 2000-2026 : l'essai sans regard
  (A-863) refuse plus d'une version (mesuré : code 2, « un essai sans regard n'en joue qu'une ») et sans lui la fenêtre
  2000-2023 consommerait un regard. ④ LE CHOIX DE LA VERSION JUGÉE : A-774 (Jean-Luc, 14-11-2026 14h31) — seule la
  version choisie sur les 70 % est jugée ; le classement n'existe pas encore (bloc 5m ④). Ce programme prend le plus grand
  `gain_net_euros_70` parmi les retenues : CRITÈRE NON DÉCIDÉ PAR JEAN-LUC. ⑤ La boucle du soir (`etape_soir`) reprend
  celle de l'épreuve du 19-11 (M5), qui n'est pas une fonction importable : ~20 lignes en double (R-708 à reprendre).
  ⑥ Le juge est lancé par l'enchaîneur sur la version mise en fiche MARQUÉE dans le registre de la COPIE,
  identifiant = id_version.
⑩ EFFET — Écrit sous <travail> seulement ; ne touche jamais la racine (empreintes avant/après, étape `bilan`).
⑪ TERMINAISON — Chaque programme lancé est borné (580 s la moulinette et le juge, 300 s les autres). [sort: oui — code]
"""

# LA GARDE DE « JOUER » (lot P, ligne E3-SUR-GITHUB ; posée à la réunion 2 du 03-12-2026) : l'enchaîneur refuse l'étape
# « jouer » hors de GitHub sans exception DITE AVEC SA RAISON (A-835 : « chaque exception se dit avec sa raison »). Cette
# épreuve la pose pour tout son processus et ses enfants, ici ET sur GitHub (elle retire, ou peut retirer, GITHUB_* de
# l'environnement de l'enchaîneur). Le NOM de la variable est lu dans l'enchaîneur, jamais recopié (R-708) ; introuvable,
# l'épreuve s'arrête au chargement (R-734).
import os as _os_garde, re as _re_garde  # noqa: E402
_os_garde.environ[_re_garde.search(r'^VARIABLE_D_EXCEPTION = "([A-Z_]+)"', open(_os_garde.path.join(
    _os_garde.path.dirname(_os_garde.path.abspath(__file__)), "..", "programmes", "ENCHAINER_LA_MOULINETTE.py"),
    encoding="utf-8").read(), _re_garde.M).group(1)] = "chaîne C5 sur copie jetable : épreuve, jamais une vraie moulinette (lot P, réunion 2)"
import csv
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import time

sys.dont_write_bytecode = True

ICI = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("EPREUVE_C5", os.path.join(ICI, "EPREUVE_DE_LA_CHAINE_C5_SUR_COPIE_Jeu_19-11-2026.py"))
E = importlib.util.module_from_spec(_spec)
_argv = sys.argv
sys.argv = [_argv[0]]
_spec.loader.exec_module(E)          # helpers réutilisés (R-708) : ignorer, empreintes, lancer, ecrire_dans_la_fiche…
sys.argv = _argv
sys.path.insert(0, os.path.join(ICI, "outils"))
import PREPARER_UNE_CHAINE_D_EPREUVE as OUTIL  # noqa: E402 — réunion 3, l'outil commun de l'enchaîneur

SID, ESSAI = "C5E10-OBS-V1", "E01"
# LA DÉCLARATION DE FAMILLE (garde d'A-777 et C12 à la porte de ④, VERIFIER_LA_CHAINE.garde_de_famille, ajoutée le
# 25-11-2026) : C5 est une famille déjà jouée sur 2000-2023 ; cette épreuve la fait juger EXPRÈS, sur une copie jetable,
# par décision de Jean-Luc (A-916 : « C5 sert à éprouver toute la chaîne », verdict « déjà vu, ne prouve rien » ; A-917 :
# sur une copie). Écrite au journal de la chaîne par l'enchaîneur (étape « declarer »), avant ⓪.
DECLARATION_DE_FAMILLE = ("épreuve CHAINE_C5_MOULINETTE_SUR_COPIE sur copie jetable — A-916 (Jean-Luc : C5 sert à "
                          "éprouver toute la chaîne, « déjà vu, ne prouve rien ») et A-917 (sur une copie)")
COMB = "donnees/combinatoires/COMBINATOIRE_%s_%s.csv" % (SID, ESSAI)
VARIABLES = "donnees/combinatoires/VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI)
TEMOIN = "donnees/combinatoires/TEMOIN_RESULTATS_%s_%s.csv" % (SID, ESSAI)
VOISINAGE = "donnees/combinatoires/VOISINAGE.csv"
sys.path.insert(0, os.path.join(os.path.dirname(ICI), "programmes"))
import CONTRATS_DES_FICHIERS as _C  # noqa: E402  le registre est nommé au contrat (R-708)
REG = _C.REGISTRE_DES_STRATEGIES


def lire(chemin):
    with open(chemin, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def ecrire(chemin, champs, lignes):
    with open(chemin, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=champs, lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)


def lancer(copie, travail, *args, delai=300):
    t0 = time.time()
    code, sortie, _ = E.lancer(copie, os.path.join(travail, "sortie_du_pas"), *args, delai=delai)
    return code, sortie, time.time() - t0


def empreintes(racine):
    git = subprocess.run(["git", "-C", racine, "rev-parse", "HEAD"], capture_output=True, text=True).stdout
    st = subprocess.run(["git", "-C", racine, "status", "--porcelain"], capture_output=True, text=True).stdout
    arbre = E.empreinte_du_depot(racine)
    return {"git_head_status": hashlib.sha256((git + st).encode()).hexdigest()[:16], "arbre": arbre[0],
            "fichiers": arbre[1], "regards": E.regards_du_depot(racine), "registre_essais": E.registres_d_essais(racine)}


def etape_copie(racine, travail):
    """Empreinte avant, puis copie sans .git ni ce que `ignorer` écarte."""
    copie = os.path.join(travail, "depot")
    if os.path.exists(copie):
        print("ARRÊT : %s existe déjà" % copie)
        return 2
    av = empreintes(racine)
    json.dump(av, open(os.path.join(travail, "avant.json"), "w"))
    shutil.copytree(racine, copie, ignore=E.ignorer, symlinks=False)
    # RÉUNION 3 (03-12-2026, DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) : la table validée de C5E10-OBS-V1 (08-10-2026) n'a pas la
    # durée « aucune » que DECLINER exige depuis le lot M (A-1099) — ajoutée DANS LA COPIE par l'outil commun ; son
    # témoin de résultats, périmé (dividendes A-1235, identifiants décalés), mis à part dans la copie en le disant
    OUTIL.tableau_avec_les_soeurs(os.path.join(copie, VARIABLES), copie, parametres=("horizon",))
    OUTIL.temoin_perime_a_part(copie, SID, ESSAI)
    print("EMPREINTE AVANT : %s" % av)
    print("COPIE : %s · .git : %s" % (copie, os.path.lexists(os.path.join(copie, ".git"))))
    return 0


ENCH = "programmes/ENCHAINER_LA_MOULINETTE.py"


def chaine(copie):
    """Le dossier de la chaîne, tel que l'enchaîneur le nomme (VERIFIER_LA_CHAINE.dossier, la seule définition)."""
    return os.path.join(copie, "CHAINE_%s_%s" % (SID, ESSAI))


def enchainer(copie, travail, *args, delai=600):
    """Une étape PAR L'ENCHAÎNEUR (relecteur du 19-11-2026, M2 ; superviseur R-759 du 19-11-2026, ⑥) : le journal de la
    chaîne et ses témoins sont tenus par lui, et la porte du juge les exige. Rend (code, sortie, durée). [rend: 3]"""
    return lancer(copie, travail, ENCH, copie, SID, ESSAI, *args, delai=delai)


def etape_preparer(copie, travail):
    """⓪ par l'enchaîneur (PREPARER rejoué, table validée recopiée et témoignée) ; comparé à la table validée."""
    c, o, t = enchainer(copie, travail, "declarer", DECLARATION_DE_FAMILLE)
    if c:
        print("DÉCLARATION DE FAMILLE refusée : code %d\n%s" % (c, o))
        return c
    # « --cours-du-maitre » (A-1076, 27-11-2026) : fiche dès 2024, la chaîne joue le maître comme avant le lot L1.
    c, o, t = enchainer(copie, travail, "preparer", "--cours-du-maitre")
    print("⓪ PREPARER (enchaîneur) code %d en %.1f s · %s" % (c, t, [l for l in o.splitlines() if "VERSIONS QUE" in l]))
    if c:
        print(o)
        return c
    val = {r["parametre"]: r for r in lire(os.path.join(chaine(copie), "valide", os.path.basename(VARIABLES)))}
    pre = {r["parametre"]: r for r in lire(os.path.join(chaine(copie), "e0", os.path.basename(VARIABLES)))}
    for p in val:
        if val[p]["jouable"] == "OUI":
            print("  %s · validé (%s) : %s · proposé aujourd'hui : %s%s" % (
                p, val[p]["valide_par"], val[p]["valeurs_a_essayer"], pre.get(p, {}).get("valeurs_a_essayer"),
                "" if val[p]["valeurs_a_essayer"] == pre.get(p, {}).get("valeurs_a_essayer") else "  ← DIFFÉRENT"))
    return c


def etape_decliner(copie, travail):
    """① par l'enchaîneur ; la combinatoire comparée à l'octet à celle du dépôt."""
    c, o, t = enchainer(copie, travail, "decliner")
    neuve = os.path.join(chaine(copie), "e1", os.path.basename(COMB))
    n = len(lire(neuve)) if os.path.isfile(neuve) else -1
    # RÉUNION 3 : avec la sœur « aucune », les identifiants et le compte des versions changent ; la preuve devient :
    # les versions SANS la sœur portent EXACTEMENT les réglages de la combinatoire du dépôt (identifiants et compte ôtés),
    # et chaque combinaison a sa sœur « aucune »
    def reglages(chemin, garder_aucune):
        cles = ("strategie", "essai", "tp", "sl", "horizon", "univers", "version_de_la_fiche")
        return sorted(tuple(r.get(k) for k in cles) for r in lire(chemin)
                      if garder_aucune or r.get("horizon") != OUTIL.mots_des_soeurs(copie)["horizon"])
    if os.path.isfile(neuve):
        anc, nv = reglages(os.path.join(copie, COMB), True), reglages(neuve, False)
        soeurs = {(r[0], r[1], r[2], r[3], r[5]) for r in reglages(neuve, True) if r[4] == OUTIL.mots_des_soeurs(copie)["horizon"]}
        same = anc == nv and soeurs == {(r[0], r[1], r[2], r[3], r[5]) for r in anc}
    else:
        same = False
    print("① DECLINER (enchaîneur) code %d en %.2f s · %d versions déclinées · réglages de %s retrouvés, chacun avec sa "
          "sœur « aucune » : %s" % (c, t, n, COMB, same))
    print("  " + " | ".join(l for l in o.splitlines() if l.strip()))
    return 0 if c == 0 and same else 1


def etape_jouer(copie, travail, k, n):
    """② une tranche k sur n, par l'enchaîneur (JOUER_LES_VERSIONS --tranche=k/n, témoin comparé sur la tranche)."""
    c, o, t = enchainer(copie, travail, "jouer", str(k), str(n))
    print("② JOUER tranche %d/%d (enchaîneur) code %d en %.1f s" % (k, n, c, t))
    print("\n".join("  " + l for l in o.splitlines()[-8:]))
    return c


def etape_assembler(copie, travail):
    """② les tranches assemblées par l'enchaîneur (JOUER_LES_VERSIONS --assembler, témoin ENTIER comparé)."""
    c, o, t = enchainer(copie, travail, "assembler")
    print("② ASSEMBLER (enchaîneur) code %d en %.1f s" % (c, t))
    print("\n".join("  " + l for l in o.splitlines()[-8:]))
    return c


def etape_trier(copie, travail):
    """③ par l'enchaîneur ; choix de la version jugée (⑨ ④)."""
    c, o, t = enchainer(copie, travail, "trier")
    print("③ TRIER (enchaîneur) code %d en %.1f s" % (c, t))
    print("\n".join("  " + l for l in o.splitlines()[-8:]))
    if c != 0:
        return c
    rs = lire(os.path.join(chaine(copie), "e3", "TRI_%s_%s.csv" % (SID, ESSAI)))
    if not rs:
        ETAT_DU_TRI["vide"] = True
        if SABOTER_LA_CORRECTION:         # la correction M1 retirée : l'ancien geste, « 0 » sur un tri vide
            print("③ AUCUNE VERSION RETENUE")
            return 0
        # TRI VIDE = ARRÊT MOTIVÉ, JAMAIS VERT (M1, 05-12-2026 ; superviseur R-759 du 05-12-2026) : depuis E4-2
        # (dda81d236, A-781, barre p70 < 1/N) une stratégie sans talent n'a plus aucune version retenue. Avant, l'étape
        # rendait 0 et ④ tombait sur e3/choisie.json absent (trace d'erreur). Le code CODE_ARRET_MOTIVE, distinct, cite la
        # ligne « ÉCARTÉES PAR BARRE » de TRIER ; sans elle l'arrêt n'est pas motivé : 1 (R-734).
        ligne = next((l.strip() for l in o.splitlines() if "ÉCARTÉES PAR BARRE" in l), "")
        if not ligne:
            print("③ AUCUNE VERSION RETENUE, et la ligne « ÉCARTÉES PAR BARRE » est absente de la sortie du tri : "
                  "arrêt NON motivé, code 1")
            return 1
        # LE REJET DU VRAI C5 EST LE RÉSULTAT ATTENDU (décision de Jean-Luc du 05-12-2026 à 12h57, réponse « 1 ») : C5 n'a
        # pas d'avantage prouvé, la loi du tri doit le rejeter ; la suite de la chaîne (juge, fiche, soir) est prouvée par
        # ProprietesBout sur la fiche fabriquée PROP-BEB à talent planté, et le juge sur données réelles par JugeLecteur et
        # VeriteJuge. Le rejet n'est attendu que s'il est EXPLIQUÉ : chaque version écartée l'est par une barre nommée
        # (« somme » = « écartées » > 0 sur la ligne ÉCARTÉES PAR BARRE) ; sinon : 1 (R-734).
        import re as _re
        m = _re.search(r"somme (\d+) · écartées (\d+)", ligne)
        if not m or m.group(1) != m.group(2) or int(m.group(1)) == 0:
            print("③ AUCUNE VERSION RETENUE, mais le rejet n'est pas expliqué par les barres (somme ≠ écartées) : code 1 — %s"
                  % ligne[:400])
            return 1
        print("③ REJET ATTENDU DU VRAI C5 (code %d, le bilan suit) : aucune version retenue, chaque version écartée par "
              "une barre nommée — %s" % (CODE_ARRET_MOTIVE, ligne[:400]))
        return CODE_ARRET_MOTIVE
    meilleure = max(rs, key=lambda r: float(r["gain_net_euros_70"]))
    os.makedirs(os.path.join(travail, "e3"), exist_ok=True)
    json.dump(meilleure, open(os.path.join(travail, "e3", "choisie.json"), "w"))
    print("③ RETENUES : %d · CHOISIE (plus grand gain_net_euros_70, critère NON DÉCIDÉ) : %s tp %s sl %s h %s univers %s"
          " · 70 %% : %s op · %s €" % (len(rs), meilleure["id_version"], meilleure["tp"], meilleure["sl"],
                                       meilleure["horizon"], meilleure["univers"], meilleure["operations_70"],
                                       meilleure["gain_net_euros_70"]))
    return 0


def etape_juger(copie, travail):
    """④ par l'enchaîneur : la version choisie mise en fiche MARQUÉE au registre de la COPIE, puis le juge, qui passe
    sa porte de la chaîne (A-919, A-921)."""
    v = json.load(open(os.path.join(travail, "e3", "choisie.json")))
    c, o, d = enchainer(copie, travail, "juger", v["id_version"])
    f = os.path.join(chaine(copie), "e4", "juge_%s.txt" % v["id_version"])
    o = open(f, encoding="utf-8").read() if os.path.isfile(f) else o
    open(os.path.join(travail, "e3", "juge.txt"), "w", encoding="utf-8").write(o)
    bloc = o.split("=== %s" % v["id_version"], 1)[1] if ("=== %s" % v["id_version"]) in o else ""
    m = re.search(r"(\d+) operations \. ([\d.]+) % de reussite \. ([+-][\d,]+\.\d\d) EUR", bloc)
    print("④ JUGE (enchaîneur) code %d en %.1f s · %s · %s" % (c, d, v["id_version"],
                                                              m.groups() if m else "chiffres introuvables"))
    print("\n".join("  " + l for l in (bloc or o).splitlines()[:40]))
    json.dump({"code": c, "chiffres": m.groups() if m else None}, open(os.path.join(travail, "e3", "juge.json"), "w"))
    return c


def etape_fiche(copie, travail):
    """Le verdict marqué MARQUE_D_ESSAI écrit dans la fiche de la copie, puis état QA (suivi par le soir)."""
    v = json.load(open(os.path.join(travail, "e3", "choisie.json")))
    j = json.load(open(os.path.join(travail, "e3", "juge.json")))
    ch = j["chiffres"]
    texte = "%s · juge code %d sur la période de la fiche : %s (A-916, A-917)" % (
        E.MARQUE_D_ESSAI, j["code"], "%s opérations · %s %% · %s EUR" % tuple(ch) if ch else "sans chiffres")
    E.ecrire_dans_la_fiche(copie, REG, v["id_version"], {"statut": texte})
    E.ecrire_dans_la_fiche(copie, REG, v["id_version"], {"etat_vie": "QA"})
    sys.path.insert(0, os.path.join(copie, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    f = C.fiches_du_registre(os.path.join(copie, REG)).get(v["id_version"]) or {}
    print("FICHE %s · statut %r · etat_vie %r · suivie par le soir : %s" % (
        v["id_version"], f.get("statut"), f.get("etat_vie"), C.suivie_par_le_soir(f)))
    return 0 if E.MARQUE_D_ESSAI in f.get("statut", "") and C.suivie_par_le_soir(f) else 1


def etape_soir(copie, travail):
    """Le circuit du soir rejoué séance par séance (⑨ ⑤ : boucle reprise de l'épreuve du 19-11, M5)."""
    v = json.load(open(os.path.join(travail, "e3", "choisie.json")))
    ident = v["id_version"]
    cm = os.path.join(copie, E.COURS_MAITRE)
    with open(cm, encoding="utf-8") as fh:
        cours = fh.read().splitlines(True)
    seances = sorted({l.split(",")[1] for l in cours[1:] if E.PREMIERE_SEANCE <= l.split(",")[1] <= E.DERNIERE_SEANCE})
    for f in (E.POSITIONS, E.JOURNAL):
        with open(os.path.join(copie, f), encoding="utf-8") as fh:
            ent = fh.readline()
        with open(os.path.join(copie, f), "w", encoding="utf-8") as fh:
            fh.write(ent)
    positions, codes, suivie = {}, [], 0
    for s in seances:
        with open(cm, "w", encoding="utf-8") as fh:
            fh.writelines([cours[0]] + [l for l in cours[1:] if l.split(",")[1] <= s])
        cd, od, _ = lancer(copie, travail, "programmes/DETECTER_LES_SIGNAUX_GITHUB.py", ".")
        ct, ot, _ = lancer(copie, travail, "programmes/TENIR_LES_POSITIONS.py", ".")
        cr, orad, _ = lancer(copie, travail, "programmes/audit_ecosysteme.py", ".")
        suivies = od.split("fiches suivies : ", 1)[1].splitlines()[0] if "fiches suivies : " in od else ""
        suivie += ident in suivies
        codes.append((s, cd, ct, cr))
        for p in E.lire_csv(os.path.join(copie, E.POSITIONS)):
            if p["strategie"] == ident and p["statut"] == "OUVERTE":
                positions[(p["valeur"], p["date_entree"], p["comptabilite"])] = p
    with open(cm, "w", encoding="utf-8") as fh:
        fh.writelines(cours)
    trades = [t for t in E.lire_csv(os.path.join(copie, E.JOURNAL)) if t["strategie"] == ident]
    print("SOIR : %d séances %s → %s · fiche suivie par le détecteur %d soir(s) · codes non nuls : %s"
          % (len(seances), seances[0], seances[-1], suivie, [x for x in codes if any(x[1:])] or "aucun"))
    print("  positions %s ouvertes vues : %d · %s" % (ident, len(positions), sorted(positions)))
    print("  trades %s au journal : %d · net %+.2f EUR · %s" % (
        ident, len(trades), sum(float(t["pnl_net_eur"]) for t in trades),
        ["%s %s→%s %s %s %s" % (t["valeur"], t["date_entree"], t["date_sortie"], t["motif_sortie"], t["comptabilite"],
                                t["pnl_net_eur"]) for t in trades]))
    return 0 if all(not any(x[1:]) for x in codes) else 1


def etape_bilan(racine, travail):
    av = json.load(open(os.path.join(travail, "avant.json")))
    ap = empreintes(racine)
    ap["arbre"], ap["fichiers"] = ap["arbre"], ap["fichiers"]
    egal = all(av[k] == ap[k] for k in av)
    print("EMPREINTE AVANT : %s" % av)
    print("EMPREINTE APRÈS : %s" % ap)
    print("IDENTIQUES : %s · registre_essais dans la copie : %d" % (
        egal, len(E.registres_d_essais(os.path.join(travail, "depot")))))
    return 0 if egal and not ap["regards"] else 1


# LE CODE DU REJET EXPLIQUÉ (M1, 05-12-2026) : tri vide sous E4-2, chaque version écartée par une barre nommée ; signal
# interne entre `etape_trier` et `d_un_tenant`, qui joue alors le bilan et rend 0 s'il tient (décision du 05-12-2026 12h57)
CODE_ARRET_MOTIVE = 3
ETAT_DU_TRI = {"vide": False}
# « --saboter-la-correction » (décision de Jean-Luc du 05-12-2026 à 12h34, réponse « 1 ») : d'un tenant, l'ancien geste
# (tri vide → 0, puis ④ sans version choisie) ; il MORD si le tri est vide et que ni le code 3 ni le bilan n'arrivent
OPTION_DU_SABOTAGE_DE_LA_CORRECTION = "--saboter-la-correction"
SABOTER_LA_CORRECTION = OPTION_DU_SABOTAGE_DE_LA_CORRECTION in sys.argv
if SABOTER_LA_CORRECTION:
    sys.argv = [a for a in sys.argv if a != OPTION_DU_SABOTAGE_DE_LA_CORRECTION]


def verdict_du_sabotage(code, bilan_joue):
    """Rend le code d'un passage d'un tenant ; sous le sabotage de la correction, son verdict.
    ① RÔLE — dire si le sabotage de la correction M1 mord. ② CONTEXTE D'APPEL — `d_un_tenant`, à sa sortie hors de
    l'arrêt motivé. ③ ENTRÉE — le code du passage, vrai si le bilan a été joué. ④ —. ⑤ UNE valeur : le code. [rend: 1]
    ⑥ hors sabotage : le code reçu ; sous le sabotage : NON PROBANT (1) si le tri n'était pas vide (retirer la correction
    ne retire rien), MORD (0) si le passage ne rend ni CODE_ARRET_MOTIVE ni ne joue le bilan, NE MORD PAS (1) sinon.
    ⑦ —. ⑧ décision de Jean-Luc du 05-12-2026 à 12h34. ⑨ —. ⑩ affiche. ⑪ rend la main. [sort: non]"""
    if not SABOTER_LA_CORRECTION:
        return code
    if not ETAT_DU_TRI["vide"]:
        print("SABOTAGE DE LA CORRECTION : NON PROBANT (le tri a retenu au moins une version : rien à retirer)")
        return 1
    mord = code != CODE_ARRET_MOTIVE and not bilan_joue
    print("SABOTAGE DE LA CORRECTION : %s (tri vide ; code du passage %d, attendu ≠ %d ; bilan joué : %s)" % (
        "MORD" if mord else "NE MORD PAS", code, CODE_ARRET_MOTIVE, bilan_joue))
    return 0 if mord else 1


TRANCHES_D_UN_TENANT = 5   # le découpage de la livraison du 19-11-2026 (1d0bf4905 : « ② JOUER par 5 lots »)


def d_un_tenant(racine):
    """Joue toutes les étapes dans l'ordre sur un dossier jetable ; rend le code de la première qui échoue, sinon 0.
    ① RÔLE — Le lancement de la nuit (seule la racine en argument). ② CONTEXTE D'APPEL — `main`, quand la ligne de
    commande ne porte que la racine. ③ ENTRÉE — `racine` : la racine copiée, jamais modifiée (l'étape « bilan » le
    prouve par empreintes). ④ CONDITIONS D'ENTRÉE — celles de l'en-tête. ⑤ SORTIE — UNE valeur, le code : 0, 1 ou 2.
    [rend: 1] ⑥ TRAITEMENT — un dossier sous /dev/shm (sinon le dossier temporaire du système) ; chaque étape par
    `main`, la ligne de commande posée comme à la main ; arrêt à la première étape non nulle (les suivantes reposent
    sur elle) ; le dossier effacé en sortant. ⑦ UNITÉ — —. ⑧ POURQUOI — la nuit ne passe que la copie
    (`lister_les_epreuves`). ⑨ CE QUI CLOCHE — la durée est la somme des étapes, non mesurée d'un tenant. ⑩ EFFET —
    écrit sous le dossier jetable, puis l'efface. ⑪ TERMINAISON — rend la main ; chaque programme lancé est borné
    (en-tête ⑪). [sort: non]"""
    import tempfile
    jetable = tempfile.mkdtemp(prefix="chaine_c5_nuit_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    travail = os.path.join(jetable, "travail")
    print("DOSSIER DE TRAVAIL FABRIQUÉ : %s (effacé en sortant)" % travail)
    n = TRANCHES_D_UN_TENANT
    etapes = [["copie"], ["preparer"], ["decliner"]] + [["jouer", str(k), str(n)] for k in range(n)] + \
        [["assembler"], ["trier"], ["juger"], ["fiche"], ["soir"], ["bilan"]]
    argv = sys.argv
    bilan_joue = False
    try:
        for e in etapes:
            t = time.time()
            sys.argv = [argv[0], racine, travail] + e
            try:
                c = main()
            except Exception as x:          # sous le sabotage seulement : la trace devient un code, pour le verdict
                if not SABOTER_LA_CORRECTION:
                    raise
                print("ÉTAPE %s LÈVE : %s: %s" % (" ".join(e), type(x).__name__, x))
                c = 2
            print("=== ÉTAPE %s : code %d en %.0f s" % (" ".join(e), c, time.time() - t), flush=True)
            if e == ["trier"] and c == CODE_ARRET_MOTIVE:
                # L'ARRÊT MOTIVÉ JOUE QUAND MÊME LE BILAN (M1) : la racine jamais modifiée reste prouvée ; un bilan en
                # défaut l'emporte sur l'arrêt motivé
                t = time.time()
                sys.argv = [argv[0], racine, travail, "bilan"]
                cb = main()
                bilan_joue = True
                print("=== ÉTAPE bilan (après l'arrêt motivé) : code %d en %.0f s" % (cb, time.time() - t), flush=True)
                # le rejet attendu du vrai C5 suivi d'un bilan qui tient est VERT (décision de Jean-Luc du 05-12-2026
                # à 12h57) ; un bilan en défaut l'emporte
                return cb if cb else 0
            if c:
                return verdict_du_sabotage(c, bilan_joue)
        return verdict_du_sabotage(0, bilan_joue)
    finally:
        sys.argv = argv
        shutil.rmtree(jetable, ignore_errors=True)


def main():
    if len(sys.argv) == 2 and not sys.argv[1].startswith("--"):
        return d_un_tenant(os.path.abspath(sys.argv[1]))
    if len(sys.argv) < 4:
        print(__doc__.split("①")[0])
        return 2
    racine, travail, etape = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3]
    if os.path.commonpath([racine, travail]) == racine:
        print("ARRÊT : le travail doit être hors de la racine")
        return 2
    E.RACINE = racine
    os.makedirs(travail, exist_ok=True)
    copie = os.path.join(travail, "depot")
    if etape == "copie":
        return etape_copie(racine, travail)
    if etape == "bilan":
        return etape_bilan(racine, travail)
    if os.path.lexists(os.path.join(copie, ".git")):
        print("ARRÊT : la copie porte .git")
        return 2
    table = {"preparer": etape_preparer, "decliner": etape_decliner, "assembler": etape_assembler,
             "trier": etape_trier, "juger": etape_juger, "fiche": etape_fiche, "soir": etape_soir}
    if etape == "jouer":
        return etape_jouer(copie, travail, int(sys.argv[4]), int(sys.argv[5]))
    if etape in table:
        return table[etape](copie, travail)
    print("ARRÊT : étape inconnue %s" % etape)
    return 2


if __name__ == "__main__":
    sys.exit(main())
