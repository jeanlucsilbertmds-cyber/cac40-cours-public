#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""JOUER_UNE_LISTE_DE_REGLES — jouer plusieurs règles l'une après l'autre, puis montrer leurs résultats dans UN tableau. Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Les règles d'un même livre se ressemblent : on les joue à la suite et on les lit ensemble. Une panne sur l'une
n'arrête pas les autres. Ce n'est PAS un second séquenceur : ni file, ni reprise automatique, ni GitHub. Une boucle autour du
lanceur, puis une lecture du carnet des résultats.

USAGE
    python3 -B programmes/JOUER_UNE_LISTE_DE_REGLES.py <racine> <clone du carnet> --sortie=<tableau.md>
        [--essai=E01] [--deja-jouees=S1,S2] <STRATÉGIE> <STRATÉGIE> …
    <racine> : la COPIE sans .git où le lanceur joue ; <clone du carnet> : passé au lanceur (--carnet=).
    --deja-jouees : des règles voisines déjà au carnet, montrées dans le tableau et comptées dans les essais ; elles ne sont pas rejouées.
    N'y mettre que des règles comparables : une stratégie à mille réglages y montre son MEILLEUR, choisi après coup (« meilleur de N »).
    --sortie : un fichier qui n'existe pas encore, dans un dossier qui existe ; vérifié avant de lancer quoi que ce soit.

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main, après l'accord de Jean-Luc sur les réglages de chaque règle. Aucune tâche automatique.
③ ENTRÉE — Voir l'usage.
④ CONDITIONS D'ENTRÉE — Celles de LANCER_UNE_STRATEGIE.py, qui les contrôle toutes (fiche, réglages validés, famille). Hors de
  GitHub, il faut un accord écrit au BACKLOG officiel pour cette stratégie et cet essai (A-1696, ENCHAINER_LA_MOULINETTE.accord_hors_github).
⑤ SORTIE — UNE valeur, le code : 0 chaque règle a son résultat et sa fiche au carnet · 1 au moins une manque, le tableau le dit ·
  2 rien n'a pu être fait (R-734).
⑥ TRAITEMENT — ① pour chaque règle, dans l'ordre : `lancer` · ② une lecture du carnet, puis `constater` pour chacune · ③ `tableau`.
⑦ UNITÉ — des règles ; dans le tableau, celles de la fiche complète.
⑧ POURQUOI — BACKLOG A-1666 (Jean-Luc, 26-12-2026 : les stratégies du livre à la suite). LE CODE DE SORTIE DU LANCEUR NE DIT PAS LA
  RÉUSSITE : il rend 1 pour « aucune opération », qui est un vrai résultat, et 2 quand le verdict est rendu mais la fiche
  absente. On lit donc son fichier d'état et le carnet.
⑨ CE QUI CLOCHE — Relancer la même commande rejoue ce qui manque : une règle déjà finie est reconnue par le lanceur. Une règle
  retenue par le tri ajoute une ligne au registre de la copie : sans effet sur les suivantes, dont seule la fiche est lue.
⑩ EFFET — Ceux du lanceur ; écrit <racine>/LISTE_<STRATÉGIE>.txt et le tableau.
⑪ TERMINAISON — Chaque lancement est borné par DELAI_D_UNE_REGLE. [sort: oui — code]
"""
import json
import os
import signal
import subprocess
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import FAIRE_LA_FICHE_COMPLETE as F  # noqa: E402  la raison du tri, lue une seule fois (R-708)
import LANCER_UNE_STRATEGIE as L  # noqa: E402
import TENIR_LE_CARNET_DES_RESULTATS as K  # noqa: E402

DELAI_D_UNE_REGLE = 6 * 3600      # secondes ; choix du Chat, non décidé par Jean-Luc : une règle à un réglage prend quelques minutes
FAITE, A_REGARDER, PANNE = "résultat au carnet", "résultat au carnet, à regarder", "PANNE"
# (titre de la colonne, case de la fiche complète)
COLONNES = (("Achats", "operations"), ("Par mois", "operations_par_mois"), ("Réussite %", "taux_reussite_pct"),
            ("Il faudrait %", "point_mort_constate_pct"), ("Gain moyen €", "gain_moyen_eur"), ("Gain par an €", "gain_net_par_an_eur"),
            ("Au pire, par an €", "gain_net_par_an_borne_basse_eur"), ("Pire creux €", "pire_creux_eur"), ("Jours gardés", "jours_de_garde"))
DUREE_DU_DEPART = "5"             # années ; la durée du creux (A-796), l'une de MODULE_PARCOURS_A_UN_JETON.DUREES_DE_LA_FOURCHETTE
# (titre de la colonne, case de la fourchette selon le jour de départ, A-1669) : une position à la fois seulement
COLONNES_DU_DEPART = tuple(("%s ans, %s" % (DUREE_DU_DEPART, t), c) for t, c in (
    ("mauvais cas, € par an", "mauvais_eur"), ("cas normal, € par an", "normal_eur"), ("bon cas, € par an", "bon_eur"),
    ("départs perdants %", "departs_perdants_pct")))


def lancer(racine, carnet, sid, essai):
    """Lance UNE règle par le lanceur, et rend la main quoi qu'il arrive.

    ① RÔLE — Qu'une panne n'arrête pas les suivantes.
    ② CONTEXTE D'APPEL — `main`, une fois par règle.
    ③ ENTRÉE — `racine`, `carnet`, `sid`, `essai`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : « », ou ce qui a empêché de le lancer ou de l'attendre.
      [rend: 1]
    ⑥ TRAITEMENT — ① un processus à part, en une tranche, sa sortie dans un fichier · ② au bout du délai, tuer lui et ses enfants ·
      ③ son fichier d'état n'a pas bougé : il est mort avant d'écrire, on le dit.
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — ③ sans lui, l'état d'un appel précédent passerait pour celui-ci. Cet état n'est PAS effacé : il porte les empreintes
      du code avec lequel les tranches ont été jouées. Une seule tranche : une règle du livre n'a qu'un réglage.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ceux du lanceur ; écrit un fichier de sortie.
    ⑪ TERMINAISON — Bornée.
      [sort: non]
    """
    etat = os.path.join(L.V.dossier(racine, sid, essai), L.ETAT)
    ecrit_le = lambda: os.stat(etat).st_mtime_ns if os.path.exists(etat) else None
    try:
        avant = ecrit_le()
        with open(os.path.join(racine, "LISTE_%s.txt" % sid), "w", encoding="utf-8") as fh:
            p = subprocess.Popen([sys.executable, "-B", os.path.join(ICI, "LANCER_UNE_STRATEGIE.py"), racine, sid, essai, "--tranches=1",
                                  L.OPTION_DU_CARNET + carnet], stdin=subprocess.DEVNULL, stdout=fh, stderr=subprocess.STDOUT,
                                 start_new_session=True)
            try:
                p.wait(DELAI_D_UNE_REGLE)
            except subprocess.TimeoutExpired:
                os.killpg(p.pid, signal.SIGKILL)
                p.wait()
                return "pas finie en %d minutes, arrêtée" % (DELAI_D_UNE_REGLE // 60)
        return "" if ecrit_le() != avant else "le lanceur s'est arrêté sans écrire son état (code %s) ; voir LISTE_%s.txt" % (p.returncode, sid)
    except Exception as e:  # noqa: BLE001 — la règle suivante doit partir quand même
        return "%s : %s" % (type(e).__name__, e)


def constater(racine, sid, essai, index, fiches, empechement=""):
    """Dit ce qui est PROUVÉ d'une règle qu'on vient de lancer.

    ① RÔLE — Lire la réussite là où elle est écrite.
    ② CONTEXTE D'APPEL — `main`, après tous les lancements.
    ③ ENTRÉE — `racine` : le dépôt · `sid` : l'identifiant de la règle · `essai` : le nom de l'essai, « E01 » ·
      `index` : les lignes du carnet · `fiches` : {identifiant : lignes de sa fiche} · `empechement` : rendu par `lancer`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : FAITE, A_REGARDER ou PANNE ; la ligne du carnet, ou None ; ce qu'il faut savoir, ou « ».
      [rend: 3]
    ⑥ TRAITEMENT — ① l'état du lanceur donne l'identifiant du lancement · ② le carnet porte cette ligne, pour CETTE règle, avec un
      vrai résultat ; sinon PANNE · ③ rien d'empêché, fiche rangée, et état TERMINÉ ou « aucune opération » : FAITE ; sinon A_REGARDER.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir ⑧ de l'en-tête.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit l'état.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        with open(os.path.join(L.V.dossier(racine, sid, essai), L.ETAT), encoding="utf-8") as fh:
            etat = json.load(fh)
    except (OSError, ValueError) as e:
        return PANNE, None, empechement or "le lanceur n'a pas écrit son état (%s) ; voir LISTE_%s.txt" % (type(e).__name__, sid)
    dit = empechement or etat.get("message", "")
    ident = etat.get("carnet", {}).get("id_lancement")
    ligne = next((l for l in index if l["id_lancement"] == ident and l["strategie"] == sid and
                  l["resultat"] in (C.CARNET_VERSIONS_JOUEES, C.RESULTAT_AUCUNE_OPERATION)), None)
    if ligne is None:
        return PANNE, None, "%s : %s" % (etat.get("statut"), dit)
    vide = ligne["resultat"] == C.RESULTAT_AUCUNE_OPERATION
    if not empechement and ident in fiches and (vide or etat.get("statut") == "TERMINÉ"):
        return FAITE, ligne, ""
    return A_REGARDER, ligne, ("" if ident in fiches else "fiche complète absente ; ") + "%s : %s" % (etat.get("statut"), dit)


def lire_le_carnet(clone):
    """Rend l'index du carnet et les fiches complètes qu'il porte, avec leur fourchette selon le jour de départ.

    ① RÔLE — Une seule lecture, pour toutes les règles.
    ② CONTEXTE D'APPEL — `main`, après les lancements.
    ③ ENTRÉE — `clone`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : les lignes de l'index ; {identifiant : lignes de la fiche}, complétées par `avec_le_depart`,
      et par la case `sortie_du_tri` : ce que le tri a écrit, ou None (ancienne fiche).
      [rend: 2]
    ⑥ TRAITEMENT — `K.sommet`, `K.index_au_commit` ; les fiches par `ENCHAINER_LES_STRATEGIES.tableaux_de_fiche` et `K.lire_table` ;
      la fourchette est à côté, sous le même nom au préfixe près ; absente : une fiche d'avant le 27-12-2026.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : le carnet se lit par son programme.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Rapporte la branche du carnet (réseau).
    ⑪ TERMINAISON — Rend la main, ou lève ce que lève le carnet.
      [sort: non]
    """
    import ENCHAINER_LES_STRATEGIES as S
    haut = K.sommet(clone)
    presents = set(K.git(clone, "ls-tree", "-r", "--name-only", haut).decode().splitlines())
    montrer = lambda n: K.git(clone, "show", "%s:%s" % (haut, n))
    lire = lambda n, champs: K.lire_table(montrer(n), champs, n)
    fiches = {}
    for n in S.tableaux_de_fiche(clone, haut):
        depart = n.replace("/" + C.PREFIXE_DE_LA_FICHE, "/" + C.PREFIXE_DE_LA_FOURCHETTE, 1)
        tri = n.replace("/" + C.PREFIXE_DE_LA_FICHE, "/" + C.PREFIXE_DE_LA_SORTIE_DU_TRI, 1)[:-len(".csv")] + ".txt"
        dit = montrer(tri).decode("utf-8") if tri in presents else None
        fiches[n.split("/")[0]] = [dict(l, sortie_du_tri=dit) for l in avec_le_depart(lire(n, C.FICHE_COMPLETE), lire(depart, C.FOURCHETTE_SELON_LE_DEPART) if depart in presents else None)]
    return K.index_au_commit(clone, haut), fiches


def avec_le_depart(fiche, fourchette):
    """Rend les lignes d'une fiche, complétées par la fourchette de leur version selon le jour de départ.

    ① RÔLE — Mettre les trois cas et la part de départs perdants là où `tableau` lit le reste.
    ② CONTEXTE D'APPEL — `lire_le_carnet`.
    ③ ENTRÉE — `fiche` : lignes C.FICHE_COMPLETE ; `fourchette` : lignes C.FOURCHETTE_SELON_LE_DEPART, None pour une
      ancienne fiche.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : des lignes neuves, avec les cases de COLONNES_DU_DEPART : un nombre, ou la raison de son absence.
      [rend: 1]
    ⑥ TRAITEMENT — la ligne de la même version, à la durée DUREE_DU_DEPART ; les euros à la centaine. Sans fichier :
      « ancienne fiche » ; cases vides : « période trop courte », ou « aucun achat » quand la
      position unique n'a rien pris ; achat à prix fixé : « non mesuré », la raison est dans la case « Achats » de la même ligne ; version ou durée absente du fichier : « FOURCHETTE ABSENTE ».
    ⑦ UNITÉ — euros par an ; pourcents.
    ⑧ POURQUOI — Un « — » ne disait pas pourquoi (superviseur du 27-12-2026, L3).
    ⑨ CE QUI CLOCHE — La fourchette n'existe qu'en une position : `tableau` ne la montre pas à côté de « tous les signaux ».
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    ecrire = lambda c, x: "période trop courte" if x == "" else "non mesuré" if x == C.NON_MESURE_A_PRIX_FIXE else str(round(int(x), -2 if c.endswith("_eur") else 0))
    par_version = {l["id_version"]: {c: ecrire(c, l[c]) for _t, c in COLONNES_DU_DEPART}
                   for l in fourchette or () if l["duree_ans"] == DUREE_DU_DEPART}
    sans = dict.fromkeys((c for _t, c in COLONNES_DU_DEPART), "ancienne fiche" if fourchette is None else "FOURCHETTE ABSENTE")
    rien = dict.fromkeys(sans, "aucun achat")
    return [dict(l, **(rien if l.get("operations") == "0" and fourchette is not None else par_version.get(l["id_version"], sans))) for l in fiche]


def essais_voisins(index, regles):
    """Compte les réglages différents déjà essayés par ces règles, tous lancements compris.

    ① RÔLE — Dire combien de chances on s'est données de gagner par hasard (A-1649).
    ② CONTEXTE D'APPEL — `tableau`.
    ③ ENTRÉE — `index` ; `regles` : les stratégies du tableau.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un nombre de réglages.
      [rend: 1]
    ⑥ TRAITEMENT — Somme des versions, une fois par empreinte de réglages : un rejeu n'est pas un essai de plus.
    ⑦ UNITÉ — des réglages.
    ⑧ POURQUOI — Dix règles presque pareilles jugées une par une finissent par en faire gagner une.
    ⑨ CE QUI CLOCHE — Deux lancements dont les grilles se recouvrent comptent leurs réglages communs deux fois : le compte est
      prudent. Il ne voit que le carnet.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    vus = {(l["strategie"], l["empreinte_des_reglages"]): int(l["versions"] or 0) for l in index
           if l["strategie"] in regles and l["resultat"] == C.CARNET_VERSIONS_JOUEES}
    return sum(vus.values())


def tableau(faits, index, fiches):
    """Rend le tableau, en texte.

    ① RÔLE — UN seul tableau, lu au carnet, avec les pannes et le nombre d'essais.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `faits` : une liste de (stratégie, état, ligne du carnet ou None, à savoir) · `index`, `fiches`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte.
      [rend: 1]
    ⑥ TRAITEMENT — Deux blocs : tous les signaux joués, avec la décision du tri et sa raison (`F.raison_du_tri`) ; puis une position à la
      fois, avec les trois cas selon le jour de départ ; par règle, la ligne de la fiche au rang 1, ou la
      première si aucun rang n'est donné ; « Réglages essayés » : 1, ou « meilleur de N » ; puis les pannes, puis le compte des essais.
    ⑦ UNITÉ — celles de la fiche.
    ⑧ POURQUOI — Tous les signaux d'abord : eux seuls jugent (R-505 ; Jean-Luc, 27-12-2026 à 12h50). Une règle sans résultat reste dans le tableau : absente, on la croirait oubliée. « Meilleur de N » : le meilleur de 3 150
      réglages à côté d'un réglage unique tromperait (relecteur, 26-12-2026).
    ⑨ CE QUI CLOCHE — Années de réglage seulement : aucun de ces chiffres n'est un examen final.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    lignes = ["# RÈGLES JOUÉES À LA SUITE — UN SEUL TABLEAU", "",
              "Simulation uniquement : aucun ordre réel, jamais. Années de réglage seulement ; aucun examen final n'est ouvert ici.", "",
              "Le premier tableau, TOUS LES SIGNAUX, sert à juger. Le second, UNE POSITION, est une information : il n'écarte aucune stratégie. "
              "Rien n'est encore validé : l'examen final n'est pas ouvert."]
    for nom, compta, colonnes, fin in (("Tous les signaux joués", C.JETONS_ILLIMITES, COLONNES, " | Retenue par le tri | Raison du tri"),
                                       ("Une position à la fois", C.UN_JETON, COLONNES + COLONNES_DU_DEPART, "")):
        lignes += ["", "## " + nom, "", "| Règle | %s | Réglages essayés%s |" % (" | ".join(t for t, _c in colonnes), fin), "|---" * (len(colonnes) + 2 + fin.count("|")) + "|"]
        for sid, etat, ligne, _dit in faits:
            f = [x for x in fiches.get(ligne["id_lancement"], []) if x["comptabilite"] == compta] if ligne else []
            f = next((x for x in f if x["rang_du_choix"] == "1"), f[0] if f else None)
            vide = ligne is not None and ligne["resultat"] == C.RESULTAT_AUCUNE_OPERATION
            cases = [f.get(c) or "—" for _t, c in colonnes] if f else ["aucun achat" if vide else etat] + ["—"] * (len(colonnes) - 1)
            n = int((f or {}).get("versions_essayees") or (ligne or {}).get("versions") or 0)
            cases.append("meilleur de %d" % n if n > 1 else str(n or "—"))
            if fin:
                gardees = None if ligne is None or vide else int(ligne["retenues_par_le_tri"] or 0)
                cases += ["—"] * 2 if gardees is None else ["oui" if gardees else "non", "—" if gardees == n else F.raison_du_tri((f or {}).get("sortie_du_tri"), n, gardees)]
            lignes.append("| %s | %s |" % (sid, " | ".join(cases)))
    lignes += ["", "## À savoir", "", "- **%s ans, mauvais cas, cas normal, bon cas** : ce qu'on aurait gagné par an selon le jour où l'on commence, tous les jours possibles essayés, à la centaine d'euros. 1 départ sur 20 fait "
               "pire que le mauvais cas, 1 sur 20 fait mieux que le bon. Ces départs se recouvrent : cela ne prouve aucun gain. "
               "« Ancienne fiche » : faite avant le 27-12-2026, sans cette mesure." % DUREE_DU_DEPART,
               "- **%s** : fiche faite avant le 27-12-2026 ; elle n'est pas recalculée ici." % F.RAISON_ABSENTE.capitalize()] + (["- **%s** — %s — %s" % (s, e, d) for s, e, _l, d in faits if e != FAITE] or ["- Aucune panne."])
    return "\n".join(lignes + ["- **Essais voisins : %d réglages** essayés par ces %d règles, déjà jouées comprises. Plus il y en a, plus il est facile "
                               "que l'un gagne par hasard : ils se jugent ensemble (A-1649)." % (essais_voisins(index, {x[0] for x in faits}), len(faits)), ""])


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — Lire les arguments, enchaîner, écrire le tableau.
    ② CONTEXTE D'APPEL — `__main__` ; les épreuves.
    ③ ENTRÉE — `argv` : voir l'usage.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
      [rend: 1]
    ⑥ TRAITEMENT — ⑥ de l'en-tête. Une règle « déjà jouée » : son dernier lancement au carnet ; absente du carnet : une panne.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un tableau impossible à lire ne passe pas pour un tableau vide.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Voir l'en-tête.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    pos = [a for a in argv[1:] if not a.startswith("--")]
    options = dict(a[2:].split("=", 1) for a in argv[1:] if a.startswith("--") and "=" in a)
    regles, deja = pos[2:], [s for s in options.get("deja-jouees", "").split(",") if s]
    if not regles or not options.get("sortie") or set(options) - {"sortie", "essai", "deja-jouees"} or len(set(regles + deja)) != len(regles + deja) or \
            len(pos) + len(options) != len(argv) - 1:
        print(__doc__.split("① RÔLE")[0])
        return 2
    racine, clone, essai = os.path.abspath(pos[0]), os.path.abspath(pos[1]), options.get("essai", "E01")
    if os.path.lexists(options["sortie"]) or not os.path.isdir(os.path.dirname(os.path.abspath(options["sortie"]))):
        print("REFUS, rien n'est lancé : %s existe déjà, ou son dossier n'existe pas ; donner un autre nom" % options["sortie"])
        return 2
    empechements = {}
    for n, sid in enumerate(regles, 1):
        print("RÈGLE %d SUR %d : %s, lancée à %s" % (n, len(regles), sid, L.maintenant()), flush=True)
        empechements[sid] = lancer(racine, clone, sid, essai)
    try:
        index, fiches = lire_le_carnet(clone)
        faits = [(s,) + constater(racine, s, essai, index, fiches, empechements[s]) for s in regles]
        for s in deja:
            l = [x for x in index if x["strategie"] == s and x["resultat"] in (C.CARNET_VERSIONS_JOUEES, C.RESULTAT_AUCUNE_OPERATION)]
            l = max(l, key=lambda x: x["joue_le"]) if l else None
            faits.append((s, PANNE, None, "annoncée déjà jouée, absente du carnet") if l is None else
                         (s, FAITE, l, "") if l["id_lancement"] in fiches else (s, A_REGARDER, l, "fiche complète absente"))
        texte = tableau(faits, index, fiches)
        with open(options["sortie"], "x", encoding="utf-8") as fh:
            fh.write(texte)
    except Exception as e:  # noqa: BLE001 — R-734 : dit, jamais tu
        print("TABLEAU IMPOSSIBLE (R-734), les résultats joués restent au carnet : %s" % K.masquer("%s: %s" % (type(e).__name__, e)))
        return 2
    print("\n" + texte)
    return 0 if all(e == FAITE for _s, e, _l, _d in faits) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
