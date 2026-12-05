#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ORDONNER_LES_PASSAGES — l'ordre de passage des fiches en attente : celles qui ont une raison passent d'abord.
Écrit le Jeu 03-12-2026 (Paris), lot R3A du plan R505. Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. La loi R-505 v2 (étape 1) dit de la raison d'une stratégie (« pourquoi elle devrait gagner : qui perd
en face ») qu'« elle SERT À L'ORDRE DE PASSAGE des idées : celles qui ont une raison passent d'abord » (A-1090, Jean-Luc,
27-11-2026 à 18h06, « 1 » ; A-605 : choisir dans quel ordre les idées consomment des essais). Ce programme rend cet
ordre, et rien d'autre : il ne lance rien, n'écrit rien.
DEUX LECTURES DÉLÉGUÉES (A-1160 ③, tri des questions du 03-12-2026, Q-P1 et Q-P2 ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) :
① les fiches « en attente de passage » sont les fiches du registre des stratégies à l'état LABO qui n'ont AUCUN essai
préenregistré au registre des essais (le seul point où des essais se consomment ; A-541 : dans la moulinette « entre une
stratégie, jamais une idée ») ; ② une raison « inconnue » (ou « aucune ») ne COMPTE PAS comme une raison pour l'ordre —
elle reste acceptée et affichée (A-1090 ; CONTRATS, raison « inconnue » déclarée) : sens ordinaire, une case qui dit
qu'il n'y a pas d'hypothèse n'en donne pas une.

① RÔLE — Rendre la liste ordonnée des fiches en attente de passage.
② CONTEXTE D'APPEL — À la main : `python3 -B programmes/ORDONNER_LES_PASSAGES.py [racine]` ; l'épreuve
  tests/EPREUVES_DU_LOT_R3A_Jeu_03-12-2026.py (cas R6). Aucun circuit ne l'appelle (aucun lanceur automatique ne
  consomme cet ordre au 03-12-2026).
③ ENTRÉE — la racine du dépôt (défaut : le dossier parent de programmes/).
④ CONDITIONS D'ENTRÉE — Le registre des stratégies, le fichier des déclarations datées et le registre des essais se lisent.
⑤ SORTIE — L'ordre affiché, et UN code : 0 = rendu ; 3 = le programme n'a pas pu tourner (R-734).
⑥ TRAITEMENT — `fiches_en_attente` puis `ordre_de_passage`, la raison de chaque fiche lue dans sa DERNIÈRE déclaration
  datée (par `CONTRATS.declarations_du_fichier`, la lecture du fichier, R-708).
⑦ UNITÉ — Des fiches.
⑧ POURQUOI — Voir le sens en tête.
⑨ CE QUI CLOCHE — ① Une fiche sans déclaration n'a pas de raison : elle passe après (sens strict). ② Les mots qui ne
  comptent pas (MOTS_SANS_RAISON) sont une liste : une autre façon d'écrire « je ne sais pas » compterait comme une
  raison — la relecture de Cowork le dira. ③ À l'intérieur de chaque groupe, l'ordre est celui du registre.
⑩ EFFET — Lit trois fichiers ; affiche.
⑪ TERMINAISON — Sort du programme. Un de mes appels peut-il ne pas revenir ? Non : lectures de fichiers, et git en
  lecture pour le registre des essais.
"""
import os
import sys
import unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
# L'état d'une fiche en attente au laboratoire (CONTRATS.ETAT_D_UNE_VERSION_DE_MOULINETTE vaut aussi « LABO » : le mot
# est lu là, R-708, par `main`).
# Les écritures d'une raison qui disent qu'il n'y en a pas (lecture DÉLÉGUÉE de Q-P2), comparées sans accents ni casse.
MOTS_SANS_RAISON = ("inconnue", "inconnu", "aucune", "aucun")


def _sans_accents(texte):
    """Le texte en minuscules, sans accents ni blancs de bord.
    ① RÔLE — comparer « Inconnue » et « inconnue ».
    ② CONTEXTE D'APPEL — `a_une_raison`.
    ③ ENTRÉE — `texte` : un texte ou None.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur, un texte.
    [rend: 1]
    ⑥ TRAITEMENT — NFKD, sans marques, minuscules.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — la dictée écrit les accents de façon variable.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    t = unicodedata.normalize("NFKD", (texte or "").strip().lower())
    return "".join(c for c in t if not unicodedata.combining(c)).strip(" .")


def a_une_raison(texte):
    """Dit si la case `raison` d'une déclaration donne une raison qui compte pour l'ordre de passage.
    ① RÔLE — Q-P2 (DÉLÉGUÉ).
    ② CONTEXTE D'APPEL — `ordre_de_passage` ; l'épreuve R6.
    ③ ENTRÉE — `texte` : le texte de la case, ou None.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : vrai ou faux.
    [rend: 1]
    ⑥ TRAITEMENT — vide → faux ; un mot de MOTS_SANS_RAISON (sans accents ni casse) → faux ; sinon vrai.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — A-1090 : « les idées qui ont une raison passent d'abord » ; « inconnue » dit qu'il n'y en a pas.
    ⑨ CE QUI CLOCHE — ⑨ ② du programme.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    t = _sans_accents(texte)
    return bool(t) and t not in MOTS_SANS_RAISON


def fiches_en_attente(fiches, essais_par_fiche, etat_labo):
    """Rend les identifiants des fiches LABO sans aucun essai, dans l'ordre du registre.
    ① RÔLE — Q-P1 (DÉLÉGUÉ).
    ② CONTEXTE D'APPEL — `main` ; l'épreuve R6.
    ③ ENTRÉE — `fiches` : {id : ligne} dans l'ordre du registre · `essais_par_fiche` : {id : nombre de
      préenregistrements} · `etat_labo` : le mot « LABO ».
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : la liste.
    [rend: 1]
    ⑥ TRAITEMENT — garder `etat_vie` égal au mot (sans blancs de bord, en majuscules) et un compte d'essais nul ou
      absent.
    ⑦ UNITÉ — fiches.
    ⑧ POURQUOI — seul point où des essais se consomment (A-605, A-541).
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    return [i for i, f in fiches.items()
            if (f.get("etat_vie") or "").strip().upper() == etat_labo.upper() and not essais_par_fiche.get(i)]


def ordre_de_passage(en_attente, raisons):
    """Rend l'ordre de passage : d'abord les fiches qui ont une raison, puis les autres, chaque groupe dans l'ordre reçu.
    ① RÔLE — E1-ORDRE-PAR-RAISON (A-1090).
    ② CONTEXTE D'APPEL — `main` ; l'épreuve R6.
    ③ ENTRÉE — `en_attente` : la liste de `fiches_en_attente` · `raisons` : {id : texte de la case raison de sa
      dernière déclaration}.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : la liste ordonnée de (id, a_une_raison).
    [rend: 1]
    ⑥ TRAITEMENT — tri STABLE sur « n'a pas de raison » (`a_une_raison`).
    ⑦ UNITÉ — fiches.
    ⑧ POURQUOI — A-1090.
    ⑨ CE QUI CLOCHE — ⑨ ① et ③ du programme.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    marques = [(i, a_une_raison(raisons.get(i))) for i in en_attente]
    return sorted(marques, key=lambda x: not x[1])


def main():
    """La ligne de commande.
    ① RÔLE — ② du programme.
    ② CONTEXTE D'APPEL — la ligne de commande.
    ③ ENTRÉE — argv.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — le code (⑤ du programme).
    [rend: rien]
    ⑥ TRAITEMENT — lire, ordonner, afficher.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — affiche.
    ⑪ TERMINAISON — sort.
    [sort: oui]"""
    racine = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(ICI))
    sys.path.insert(0, os.path.join(racine, "programmes"))
    try:
        import CONTRATS_DES_FICHIERS as C
        import TENIR_LE_REGISTRE_DES_ESSAIS as T
        fiches = C.lire_les_fiches(racine)
        entrees, defauts = T.lire_le_registre(racine)
        if defauts:
            raise ValueError("registre des essais abîmé : " + defauts[0])
        essais = {}
        for e in entrees.values():
            if e.get("nature") == "PREENREGISTREMENT":
                essais[e.get("fiche_id")] = essais.get(e.get("fiche_id"), 0) + 1
        raisons = {}
        for ligne in C.declarations_du_fichier(racine):     # la dernière ligne de chaque fiche fait foi
            raisons[ligne["fiche_id"]] = ligne.get("raison")
        ordre = ordre_de_passage(fiches_en_attente(fiches, essais, C.ETAT_D_UNE_VERSION_DE_MOULINETTE), raisons)
    except Exception as ex:
        print("ORDONNER_LES_PASSAGES : N'A PAS PU TOURNER (%s) : %s" % (type(ex).__name__, ex))
        sys.exit(3)
    print("ORDRE DE PASSAGE (fiches LABO sans essai ; raison d'abord, A-1090 ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) :")
    for rang, (i, r) in enumerate(ordre, 1):
        print("  %3d. %-28s %s" % (rang, i, "raison déclarée" if r else "sans raison qui compte"))
    sys.exit(0)


if __name__ == "__main__":
    main()
