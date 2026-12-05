#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DECLARER_LES_VERSIONS.py — Jeu 03-12-2026 (Paris). Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE — Chaque version déclinée par la moulinette est une stratégie à part entière et reçoit SA ligne de
déclaration datée, fabriquée depuis la déclaration de sa fiche mère, avant tout regard ; le juge reste inchangé
(décision de Jean-Luc du 03-12-2026 à 08h30, BACKLOG A-1199 : « Chacune des stratégies déclinées est bien déclarée,
on est bien d'accord »). La mère se lit dans la MARQUE DE MOULINETTE que l'enchaîneur écrit sur la fiche de chaque
version (`ENCHAINER_LA_MOULINETTE.ajouter_la_fiche` : « MOULINETTE (A-919) <mère> <essai> » ; A-1200, ajout à A-1199).
Ce trou s'appelait T1 : la porte du juge lit la déclaration sous l'identifiant de la VERSION
(`JUGER_UNE_FICHE.juger_une_fiche` → `DECLARER_UNE_STRATEGIE.lire_la_declaration(racine, fiche_id, …)`), et la seule
ligne écrite était celle de la mère : toute version rendait NON JUGEABLE (preuve : PLAN_R505/preuves/M1FIX_sorties/
preuve_t1_t2_avant.txt, « fiche_id : aucune déclaration »).

POURQUOI LA LIGNE DE LA VERSION GARDE LA DATE ET LE CONTENU DE LA MÈRE, ET NE CHANGE QUE L'IDENTIFIANT — R-505 v2
(etudes/R505_V2/R505_v2_corps.md) : étape 1, « un texte daté fixe, avant tout calcul et avant tout regard sur les
30 % : l'idée ; SA RAISON […] ; toutes les versions qui seront essayées (réglages et valeurs à essayer, y compris le
réglage « quand jouer » de l'étape 3) » ; étape 3, la moulinette « joue toutes les versions déclarées à l'étape 1 » ;
étape 5, le juge vérifie « pour CHAQUE version envoyée ». La version n'est donc pas déclarée par un texte nouveau :
elle l'a été, avec toutes les autres, dans le texte daté de sa mère, AVANT TOUT CALCUL. Sa ligne n'en est que
l'adresse sous son propre identifiant. Lui donner l'heure de fabrication (après M1, donc après le calcul sur les 70 %)
écrirait qu'elle a été déclarée après un calcul, ce que l'étape 1 interdit ; recopier un autre contenu changerait ce
qui a été déclaré. Le contrat le confirme : « date_declaration : k se compte À CETTE DATE » (CONTRATS_DES_FICHIERS,
DECLARATION_DATEE) — la date qui fixe la déclaration est celle du texte de la mère. L'antériorité au regard ne repose
pas sur cette date : la porte la prouve par l'histoire git (`DECLARER_UNE_STRATEGIE.declaration_engagee` : la ligne
doit être sur la branche principale au commit que le premier regard a vu).

① RÔLE — `ligne_de_la_version` : fabriquer la ligne d'une version ; `declarer_les_versions` : l'ajouter au fichier des
  déclarations pour chaque version donnée, une fois.
② CONTEXTE D'APPEL — `programmes/PREPARER_J1PREP.py` (livraison J1PREP, A-1200), après que la fiche marquée de chaque
  version a été posée au registre ; la répétition générale (tests/REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-
  2026.py). Ligne de commande : `python3 -B programmes/DECLARER_LES_VERSIONS.py <racine> <id_version> [<id_version> …]`.
③ ENTRÉE — Voir chaque fonction.
④ CONDITIONS D'ENTRÉE — Le registre des stratégies porte la fiche MARQUÉE de chaque version ; le fichier des
  déclarations porte au moins une ligne de la mère.
⑤ SORTIE — Ligne de commande : 0 toutes les versions sont déclarées (ou l'étaient déjà, à l'identique) · 1 refus
  (version non marquée, mère sans déclaration, ligne refusée par le contrat) · 2 usage faux.
⑥ TRAITEMENT — Définir les fonctions ; en ligne de commande, `main`.
⑦ UNITÉ — Des lignes du fichier des déclarations.
⑧ POURQUOI — Voir le sens en tête.
⑨ CE QUI CLOCHE — ① La mère est lue par sa DERNIÈRE ligne du fichier sur le disque (`declaration_de_la_fiche` sans
  limite de date), pas par la ligne ENGAGÉE sur origin/main : si une ligne de la mère est écrite sur le disque sans être
  sur main, la version recopie celle-là ; la porte rendra alors la version NON JUGEABLE dès que la mère le serait
  (même empreintes, même date), jamais l'inverse. ② Les cases `lignee` et `parametres_libres` de la mère sont
  recopiées telles quelles (seul l'identifiant change, A-1199) : la ligne de la version ne dit pas qu'elle est une
  version ; c'est sa fiche qui le dit (marque de moulinette). ③ Si la mère a reçu une déclaration corrigée APRÈS la
  fabrication des versions, ce programme ajoute une ligne de plus à chaque version (le contrat l'autorise avant le
  regard ; après le regard, la porte rend NON JUGEABLE — le côté strict).
⑩ EFFET — `declarer_les_versions` ajoute des lignes au fichier des déclarations (par
  `DECLARER_UNE_STRATEGIE.ajouter_une_declaration`, la seule écriture de ce fichier).
⑪ TERMINAISON — Rend la main ; aucun appel réseau ni processus.
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CONTRATS_DES_FICHIERS as C  # noqa: E402  le fichier, sa lecture et la marque vivent au contrat (R-708)
import DECLARER_UNE_STRATEGIE as D  # noqa: E402  la seule écriture du fichier des déclarations
import VERIFIER_LA_CHAINE as V  # noqa: E402  la seule lecture de la marque de moulinette (`marque_de`)

SANS_LIMITE = "9999-12-31T23:59:59+00:00"


def ligne_de_la_version(racine, id_version, fiches=None):
    """Rend la ligne de déclaration d'une version : celle de sa mère, l'identifiant seul changé.

    ① RÔLE — Fabriquer, sans rien recopier à la main, la déclaration d'une version (T1, A-1199).
    ② CONTEXTE D'APPEL — `declarer_les_versions`, une fois par version.
    ③ ENTRÉE — `racine` : le dépôt (ou une copie qui en garde l'arborescence) · `id_version` : l'identifiant de la
      version au registre (exemple de la répétition générale : « RG-MERE-E01-0001 ») · `fiches` : les fiches déjà lues
      (`C.lire_les_fiches`), ou None pour les lire.
    ④ CONDITIONS D'ENTRÉE — La fiche de la version est au registre et porte la marque de moulinette.
    ⑤ SORTIE — UNE valeur : un dictionnaire aux champs de C.DECLARATION_DATEE.
      [rend: 1]
    ⑥ TRAITEMENT — ① la fiche de la version (dernière ligne, n°83) · ② sa mère par `V.marque_de` (aucune marque →
      ValueError) · ③ la dernière déclaration de la mère (`C.declaration_de_la_fiche`, sans limite de date) ; aucune →
      ValueError · ④ copie, `fiche_id` ← l'identifiant canonique de la version.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir le sens en tête : la date et le contenu sont ceux du texte daté de la mère (R-505 v2, étape 1,
      « avant tout calcul »).
    ⑨ CE QUI CLOCHE — Voir ⑨ ① de l'en-tête.
    ⑩ EFFET — Lit le registre et le fichier des déclarations.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (version absente, non marquée, mère sans déclaration),
      V.Impossible (marque mal formée), et ce que lève `declaration_de_la_fiche`.
      [sort: non]
    """
    fiches = C.lire_les_fiches(racine) if fiches is None else fiches
    canon, raison = C.identite_de_la_fiche(racine, id_version, fiches)
    if canon is None:
        raise ValueError("version %r absente du registre des stratégies (%s)" % (id_version, raison))
    quoi = V.marque_de(fiches[canon])
    if quoi is None:
        raise ValueError("la fiche %r ne porte pas la marque de moulinette (%s) : ce n'est pas une version, sa "
                         "déclaration ne se fabrique pas depuis une mère" % (canon, C.MARQUE_DE_MOULINETTE))
    mere = C.declaration_de_la_fiche(racine, quoi[0], SANS_LIMITE)
    if mere is None:
        raise ValueError("la mère %r de la version %r n'a aucune déclaration datée : rien à fabriquer (R-505 v2, "
                         "étape 1)" % (quoi[0], canon))
    return dict(mere, fiche_id=canon)


def declarer_les_versions(racine, ids):
    """Ajoute au fichier des déclarations la ligne de chaque version donnée ; rend le relevé.

    ① RÔLE — Écrire la déclaration de CHAQUE version envoyée au juge (A-1199 : « une ligne de déclaration par version
      envoyée au juge, autant qu'il y en a »).
    ② CONTEXTE D'APPEL — `PREPARER_J1PREP.preparer`, `main`, la répétition générale.
    ③ ENTRÉE — `racine` · `ids` : les identifiants des versions (exemple : ["RG-MERE-E01-0001", "RG-MERE-E01-0002"]).
    ④ CONDITIONS D'ENTRÉE — Celles de `ligne_de_la_version`, pour chaque version.
    ⑤ SORTIE — UNE valeur : la liste, dans l'ordre de `ids`, de (identifiant canonique, numéro de la ligne écrite, ou
      « déjà » si la dernière ligne de la version est déjà celle-là).
      [rend: 1]
    ⑥ TRAITEMENT — ① TOUTES les lignes fabriquées d'abord (une version fautive → rien n'est écrit) · ② pour chacune,
      dans l'ordre : la dernière ligne déjà écrite pour la version, comparée champ par champ ; identique → « déjà » ;
      sinon `D.ajouter_une_declaration`.
    ⑦ UNITÉ — Des lignes.
    ⑧ POURQUOI — Tout ou rien : un fichier où la moitié des versions est déclarée enverrait au juge des versions NON
      JUGEABLES sans que personne l'ait voulu. Une fois : relancer ne double rien.
    ⑨ CE QUI CLOCHE — ① Tout ou rien vaut pour la FABRICATION ; une écriture qui échoue au milieu (disque plein) laisse
      les lignes déjà ajoutées (chacune complète et relue par `ajouter_une_declaration`).
    ⑩ EFFET — Ajoute des lignes au fichier des déclarations.
    ⑪ TERMINAISON — Rend la main ; lève ce que lèvent `ligne_de_la_version` et `ajouter_une_declaration`.
      [sort: non]
    """
    fiches = C.lire_les_fiches(racine)
    lignes = [ligne_de_la_version(racine, i, fiches) for i in ids]
    rendu = []
    for ligne in lignes:
        deja = C.declaration_de_la_fiche(racine, ligne["fiche_id"], SANS_LIMITE)
        if deja is not None and all((deja.get(c) or "") == (ligne.get(c) or "") for c in C.DECLARATION_DATEE):
            rendu.append((ligne["fiche_id"], "déjà"))
            continue
        rendu.append((ligne["fiche_id"], D.ajouter_une_declaration(racine, ligne)))
    return rendu


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — Déclarer les versions nommées.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` : [programme, racine,
    id…].
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2 (voir l'en-tête).
    [rend: 1]
    ⑥ TRAITEMENT — `declarer_les_versions`, relevé affiché ; refus et fichiers illisibles → 1 avec le motif.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — —.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — celui de `declarer_les_versions`.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    if len(argv) < 3:
        print(__doc__.split("① RÔLE")[0])
        return 2
    try:
        for ident, n in declarer_les_versions(os.path.abspath(argv[1]), argv[2:]):
            print("DÉCLARÉE %s : %s" % (ident, "déjà, à l'identique" if n == "déjà" else "ligne n° %d" % n))
    except (ValueError, OSError, V.Impossible) as e:
        print("REFUS : %s: %s" % (type(e).__name__, e))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
