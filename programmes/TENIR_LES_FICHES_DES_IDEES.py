#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TENIR_LES_FICHES_DES_IDEES — donner le modèle d'une fiche d'idée, contrôler les fiches, et dire si une stratégie nouvelle a la sienne.

LE SENS EN TÊTE. NOTER une idée = une ligne au catalogue, avec sa source, rien de plus. La TESTER exige sa fiche : un fichier
par idée, huit rubriques, aucune vide, compris seul dans six mois. Simulation uniquement : aucun ordre réel, jamais.

USAGE
    python3 programmes/TENIR_LES_FICHES_DES_IDEES.py <racine> modele C-104      crée la fiche à remplir
    python3 programmes/TENIR_LES_FICHES_DES_IDEES.py <racine> controler         contrôle toutes les fiches

① RÔLE — Voir le sens en tête. Les titres, le dossier et la liste des stratégies d'avant la fiche vivent dans
  `CONTRATS_DES_FICHIERS` ; le lien d'une stratégie à son idée est la référence « FICHE:<identifiant> » du catalogue (R-708).
② CONTEXTE D'APPEL — À la main, avant de tester une idée ; `controler` par CONTROLER_LES_SOURCES (le soir) ;
  `motif_sans_fiche` par LANCER_UNE_STRATEGIE et ENCHAINER_LES_STRATEGIES, avant tout calcul.
③ ENTRÉE — La racine du dépôt, une commande, et pour `modele` un numéro du catalogue.
④ CONDITIONS D'ENTRÉE — Le catalogue se lit.
⑤ SORTIE — UNE valeur, le code : 0 fait, ou rien à redire · 1 au moins une fiche à reprendre · 2 refus, ou contrôle impossible (R-734).
⑥ TRAITEMENT — voir `modele`, `controler`, `motif_sans_fiche`.
⑦ UNITÉ — Des fiches, une par numéro du catalogue.
⑧ POURQUOI — Jean-Luc, 26-12-2026 à 16h11 : « chaque conversation propose son propre format […] Peut-être qu'il faudrait le
  normaliser » ; format accordé à 18h02 et 18h05.
⑨ CE QUI CLOCHE — Il voit qu'une rubrique est remplie, pas qu'elle est juste. La porte est au lancement : l'enchaîneur ou le
  juge appelés à la main, sans le lanceur, ne la passent pas.
⑩ EFFET — `modele` crée un fichier ; le reste n'écrit rien.
⑪ TERMINAISON — Rend la main ; aucun appel réseau.
  [sort: oui]
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import CONTRATS_DES_FICHIERS as C  # noqa: E402

# Ce que le modèle demande sous chaque titre, dans l'ordre de C.RUBRIQUES_D_UNE_FICHE.
QUESTIONS = (
    "en une ou deux phrases simples, ce qu'on achète et pourquoi le cours monterait ensuite.",
    "la règle d'achat exacte de la source, puis la nôtre ; ce que la source ne dit pas.",
    "la règle de vente exacte de la source, puis la nôtre ; ce que la source ne dit pas.",
    "auteur, titre, page ou adresse ; lu en entier, en partie, ou seulement un résumé ?",
    "marché, période, nombre d'opérations, part de gagnants, gain moyen, frais comptés ou non.",
    "les raisons de douter, frais compris.",
    "données présentes ou absentes ; occasions par an, ou « pas encore compté » ; numéros des idées voisines.",
    "« en attente », ou la décision, de qui, quand et pourquoi ; ce qui la ferait changer.",
)


def chemin_de_la_fiche(racine, numero):
    """Rend le chemin de la fiche d'une idée.

    ① RÔLE — Nommer le fichier une fois.
    ② CONTEXTE D'APPEL — `modele`, `fautes_d_une_fiche`.
    ③ ENTRÉE — `racine` ; `numero` : « C-nn ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le chemin.
      [rend: 1]
    ⑥ TRAITEMENT — Le dossier du contrat, puis « <numéro>.md ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un seul numéro, celui du catalogue.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return os.path.join(racine, C.DOSSIER_DES_FICHES_DES_IDEES, numero + ".md")


def titre_de_rubrique(rang):
    """Rend la ligne de titre de la rubrique `rang`, telle qu'elle s'écrit dans une fiche.

    ① RÔLE — La seule écriture de cette ligne, pour le modèle et pour le contrôle.
    ② CONTEXTE D'APPEL — `modele`, `fautes_d_une_fiche`.
    ③ ENTRÉE — `rang` : 1 pour la première.
    ④ CONDITIONS D'ENTRÉE — Le rang existe au contrat.
    ⑤ SORTIE — UNE valeur. Exemple : « ## 2 · Quand acheter ».
      [rend: 1]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return "## %d · %s" % (rang, C.RUBRIQUES_D_UNE_FICHE[rang - 1])


def lire_les_idees(racine):
    """Rend les lignes du catalogue des idées, ou lève.

    ① RÔLE — Lire le catalogue par son propre programme (R-708).
    ② CONTEXTE D'APPEL — `modele`, `motif_sans_fiche`, `main`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes, en dictionnaires.
      [rend: 1]
    ⑥ TRAITEMENT — TENIR_LE_CATALOGUE_DES_IDEES.lire_le_catalogue.
    ⑦ UNITÉ — Des idées.
    ⑧ POURQUOI — Un catalogue illisible n'est pas un catalogue vide : on lève (R-734). Importé ici et non en tête : il charge le
      juge, dont le contrôle du soir n'a pas besoin.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    import TENIR_LE_CATALOGUE_DES_IDEES as T
    lignes, defauts = T.lire_le_catalogue(T.chemin_du_catalogue(racine))
    if defauts:
        raise ValueError(" ; ".join(defauts))
    return lignes


def modele(racine, numero):
    """Crée la fiche à remplir d'une idée du catalogue.

    ① RÔLE — Que personne n'ait à recopier les titres.
    ② CONTEXTE D'APPEL — `main` ; les épreuves.
    ③ ENTRÉE — `racine` ; `numero` : « C-nn ».
    ④ CONDITIONS D'ENTRÉE — L'idée est au catalogue ; sa fiche n'existe pas.
    ⑤ SORTIE — UNE valeur : le chemin du fichier créé.
      [rend: 1]
    ⑥ TRAITEMENT — ① refuser un numéro inconnu ou une fiche déjà là · ② écrire le titre, puis les huit rubriques, chacune avec
      ce qu'on y attend ; la phrase simple (rubrique 1) et la source (rubrique 4) viennent du catalogue.
    ⑦ UNITÉ — Une fiche.
    ⑧ POURQUOI — Une fiche déjà là ne s'écrase jamais : elle peut porter un travail long.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Crée un fichier, et son dossier s'il manque.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (numéro inconnu, catalogue illisible) ou FileExistsError.
      [sort: non]
    """
    idee = next((l for l in lire_les_idees(racine) if l["numero"] == numero), None)
    if idee is None:
        raise ValueError("%s n'est pas au catalogue des idées ; l'y inscrire d'abord" % (numero or "numéro manquant"))
    connu = {1: idee["phrase_simple"], 4: "Au catalogue le %s : %s." % (idee["date"], idee["source"].rstrip("."))}
    morceaux = ["# %s · %s\n\n*Simulation uniquement : aucun ordre réel, jamais.*\n" % (numero, idee["idee"])]
    for rang, question in enumerate(QUESTIONS, 1):
        morceaux.append("%s\n\n%s%s : %s\n" % (titre_de_rubrique(rang), connu[rang] + "\n\n" if rang in connu else "",
                                               C.A_REMPLIR, question))
    chemin = chemin_de_la_fiche(racine, numero)
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "x", encoding="utf-8") as f:
        f.write("\n".join(morceaux))
    return chemin


def fautes_d_une_fiche(racine, numero):
    """Rend ce qui manque à la fiche d'une idée ; liste vide si elle est complète.

    ① RÔLE — La seule définition d'une fiche complète, pour le contrôle du soir et pour la porte des tests.
    ② CONTEXTE D'APPEL — `controler`, `motif_sans_fiche`.
    ③ ENTRÉE — `racine` ; `numero`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des fautes. Exemple : « rubrique 5 vide (Ce que l'auteur a mesuré) ».
      [rend: 1]
    ⑥ TRAITEMENT — ① le fichier existe · ② sa première ligne est « # <numéro> · <nom> » · ③ ses titres « ## » sont ceux du
      contrat, tous et dans l'ordre ; sinon on s'arrête là · ④ aucune rubrique vide : au moins un mot, et plus de C.A_REMPLIR.
    ⑦ UNITÉ — Des fautes.
    ⑧ POURQUOI — « non dit » remplit une rubrique : c'est une réponse. Un tiret, non.
    ⑨ CE QUI CLOCHE — Ne juge pas le fond.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    chemin = chemin_de_la_fiche(racine, numero)
    if not os.path.isfile(chemin):
        return ["fiche absente"]
    with open(chemin, encoding="utf-8-sig") as f:
        texte = f.read()
    fautes = []
    if not re.match(r"# %s · \S" % re.escape(numero), texte):
        fautes.append("la première ligne n'est pas « # %s · <nom de l'idée> »" % numero)
    morceaux = re.split(r"^(## .*)$", texte, flags=re.M)
    titres, corps = [t.strip() for t in morceaux[1::2]], morceaux[2::2]
    voulus = [titre_de_rubrique(r) for r in range(1, len(C.RUBRIQUES_D_UNE_FICHE) + 1)]
    if titres != voulus:
        manque = [v for v in voulus if v not in titres] or [t for t in titres if t not in voulus]
        return fautes + ["les titres ne sont pas les %d du modèle, dans l'ordre%s" % (
            len(voulus), " ; à revoir : " + " | ".join(manque) if manque else "")]
    for rang, dedans in enumerate(corps, 1):
        if not re.search(r"\w\w", dedans) or C.A_REMPLIR in dedans:
            fautes.append("rubrique %d vide (%s)" % (rang, C.RUBRIQUES_D_UNE_FICHE[rang - 1]))
    return fautes


def controler(racine, numeros):
    """Rend ce qui cloche dans toutes les fiches du dossier.

    ① RÔLE — Le contrôle entier des fiches.
    ② CONTEXTE D'APPEL — `main` ; `controler` de CONTROLER_LES_SOURCES, chaque soir ; les épreuves.
    ③ ENTRÉE — `racine` ; `numeros` : les numéros du catalogue.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une phrase par fiche à reprendre.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque fichier du dossier : son nom est un numéro du catalogue suivi de « .md » ; puis
      `fautes_d_une_fiche`.
    ⑦ UNITÉ — Des fiches.
    ⑧ POURQUOI — Une idée sans fiche n'est PAS une faute : noter n'est jamais bloqué. Pas de dossier : rien à dire.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit le dossier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    dossier = os.path.join(racine, C.DOSSIER_DES_FICHES_DES_IDEES)
    constats = []
    for nom in sorted(os.listdir(dossier)) if os.path.isdir(dossier) else []:
        numero, fin = os.path.splitext(nom)
        if fin != ".md" or numero not in numeros:
            constats.append("fiche %s : son nom n'est pas un numéro du catalogue suivi de « .md »" % nom)
            continue
        fautes = fautes_d_une_fiche(racine, numero)
        if fautes:
            constats.append("fiche %s à reprendre : %s" % (numero, " ; ".join(fautes)))
    return constats


def motif_sans_fiche(racine, strategie):
    """Dit pourquoi une stratégie ne peut pas être testée faute de fiche, et quoi faire ; « » si elle peut l'être.

    ① RÔLE — LA PORTE : une stratégie nouvelle ne se teste pas sans la fiche complète de son idée.
    ② CONTEXTE D'APPEL — `executer` de LANCER_UNE_STRATEGIE ; `autoriser` de ENCHAINER_LES_STRATEGIES ; les épreuves.
    ③ ENTRÉE — `racine` ; `strategie` : l'identifiant au registre des stratégies.
    ④ CONDITIONS D'ENTRÉE — Pour une stratégie nouvelle, le catalogue se lit.
    ⑤ SORTIE — UNE valeur : le motif, avec les commandes à lancer, ou « ».
      [rend: 1]
    ⑥ TRAITEMENT — ① au registre le 26-12-2026 (C.STRATEGIES_D_AVANT_LA_FICHE) : elle passe, rien n'est lu · ② chercher les
      idées qui portent « FICHE:<strategie> » ; aucune : dire comment relier · ③ une fiche complète suffit ; sinon, dire ce qui
      manque à chacune.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Jean-Luc, 26-12-2026 à 18h05. Une seule fiche suffit parce que deux idées reliées à une même stratégie sont une
      idée et sa répétition.
    ⑨ CE QUI CLOCHE — Une stratégie d'avant, reprise avec de nouveaux réglages, passe sans fiche.
    ⑩ EFFET — Lit le catalogue et la fiche.
    ⑪ TERMINAISON — Rend la main, ou lève l'erreur de `lire_les_idees`.
      [sort: non]
    """
    if strategie in C.STRATEGIES_D_AVANT_LA_FICHE:
        return ""
    lignes = lire_les_idees(racine)
    import TENIR_LE_CATALOGUE_DES_IDEES as T
    idees = [l["numero"] for l in lignes if strategie in T.fiches_de_l_idee(l)]
    if not idees:
        return ("%s est une stratégie nouvelle, et aucune idée du catalogue ne la nomme. À FAIRE : python3 programmes/"
                "TENIR_LE_CATALOGUE_DES_IDEES.py <racine> relier C-<numéro de l'idée> %s, puis recommencer" % (strategie, strategie))
    fautes = {n: fautes_d_une_fiche(racine, n) for n in idees}
    if not all(fautes.values()):
        return ""
    dit = " ; ".join("%s : %s" % (n, ", ".join(f)) for n, f in fautes.items())
    return ("%s est une stratégie nouvelle, et la fiche de son idée n'est pas complète (%s). À FAIRE : %sremplir les %d rubriques "
            "de %s/%s.md (« non dit » quand la source ne le dit pas), vérifier par python3 programmes/"
            "TENIR_LES_FICHES_DES_IDEES.py <racine> controler, mettre la fiche sur la version officielle, puis recommencer" % (
                strategie, dit, "" if os.path.isfile(chemin_de_la_fiche(racine, idees[0])) else
                "python3 programmes/TENIR_LES_FICHES_DES_IDEES.py <racine> modele %s, " % idees[0],
                len(C.RUBRIQUES_D_UNE_FICHE), C.DOSSIER_DES_FICHES_DES_IDEES, idees[0]))


def main(argv):
    """Lance la commande demandée et rend le code de sortie.

    ① RÔLE — La ligne de commande.
    ② CONTEXTE D'APPEL — La fin du fichier ; les épreuves.
    ③ ENTRÉE — `argv` : le nom du programme, la racine, la commande, le numéro.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2, voir l'en-tête.
      [rend: 1]
    ⑥ TRAITEMENT — Appeler `modele` ou `controler` ; une erreur se dit et rend 2.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit à l'écran ; `modele` crée la fiche.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        if len(argv) == 4 and argv[2] == "modele":
            print("À REMPLIR : %s" % modele(argv[1], argv[3]))
            return 0
        if len(argv) == 3 and argv[2] == "controler":
            constats = controler(argv[1], {l["numero"] for l in lire_les_idees(argv[1])})
            print("\n".join(constats + ["%d fiche(s) à reprendre" % len(constats)]))
            return 1 if constats else 0
    except FileExistsError as e:
        print("REFUS : la fiche existe déjà, elle n'est pas écrasée : %s" % e.filename)
        return 2
    except (OSError, ValueError) as e:
        print("REFUS OU CONTRÔLE IMPOSSIBLE (R-734) : %s" % e)
        return 2
    print(__doc__.split("USAGE\n")[1].split("\n\n")[0])
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
