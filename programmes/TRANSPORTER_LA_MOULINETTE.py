#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TRANSPORTER_LA_MOULINETTE.py — Ven 27-11-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. A-965 (Jean-Luc, 21-11-2026 à 14h43, réponse « 1 » : « Construire ce lanceur unique » ; le lanceur
« répartit l'étape "jouer" sur la file des 18 places ») : les tranches de la moulinette se jouent sur les machines de
GitHub. Le lot W2f a écrit les deux bouts (programmes/DECOUPER_LA_MOULINETTE.py : « tranche » sur la machine,
« rassembler » au centre) ; ce programme est le CENTRE du TRANSPORT entre les deux. Le circuit est celui des épreuves
longues (epreuves_longues.yml du dépôt public, fabriqué par programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py), qui joue
désormais des FAMILLES DE TRANCHES : une entrée de tests/LANCEMENT_DES_EPREUVES.json qui porte « tranches » = N se
déplie en N codes « <famille>T<k> », chacun une machine, sa commande figée dans la table (k et N compris). Exemple
réel : la famille « MoulEssai » (fiche d'essai ESSAI-C5-2000-2026, 3 tranches).
  ① ENVOYER : publier la version en attente et déposer, en UNE demande tant qu'elle tient sous la borne du relais
    (paquets d'au plus CODES_D_UN_PAQUET codes, A-1619), les tranches voulues (toutes, ou celles
    « À REJOUER ») — par programmes/ENVOYER_LES_EPREUVES_SUR_GITHUB.py ; les paquets sont répartis sur les branches
    données (le lanceur en pose plusieurs au même commit quand il faut plusieurs paquets, A-1584), pour que plusieurs
    passages tournent ensemble.
  ② RECEVOIR : rapatrier les sorties des passages (tests/outils/rapatrier_les_epreuves_longues.py), garder celles des
    tranches de la famille dont le code de sortie est 0, et les confier à DECOUPER_LA_MOULINETTE.rassembler, qui
    refuse tout bloc d'une autre chaîne et dit « À REJOUER » ; ce programme écrit alors la ligne qui les renvoie.

USAGE
    python3 -B programmes/TRANSPORTER_LA_MOULINETTE.py envoyer <branche travail-…> <FAMILLE> <k,k,…|toutes>
    python3 -B programmes/TRANSPORTER_LA_MOULINETTE.py recevoir <copie du centre> <FAMILLE> <passage> [<passage> …]
    (depuis la racine d'un clone COMPLET du dépôt privé, ou avec PRIVE=<ce clone>)

① RÔLE — Envoyer les tranches d'une famille sur GitHub et recevoir leurs blocs au centre, avec la reprise de celles qui
  sont tombées ou qui manquent.
② CONTEXTE D'APPEL — À la main, par le Chat (ou le pilote), une commande par geste. Aucune tâche automatique.
③ ENTRÉE — La ligne de commande (USAGE) ; la variable PRIVE (le clone privé ; par défaut le dossier courant).
  `<copie du centre>` : une COPIE du dépôt sans .git, à la version des tranches, où la chaîne de la famille est
  commencée (⓪ ① par l'enchaîneur ; pour la chaîne d'essai, ce programme la fait).
④ CONDITIONS D'ENTRÉE — Celles de ENVOYER_LES_EPREUVES_SUR_GITHUB (branche travail-… déjà poussée, clone complet) pour
  « envoyer » ; un clone git du privé pour « recevoir » (le rapatrieur y range les sorties).
⑤ SORTIE — UNE valeur, le code : « envoyer » : 0 tous les paquets envoyés · 1 un paquet refusé · 2 usage faux, famille
  ou tranche inconnue (R-734) · 5 un plantage d'ENVOYER. « recevoir » : celui de `rassembler` — 0 toutes les tranches
  sont là · 1 refus (bloc d'une autre chaîne, conflit ; rien n'est écrit) · 3 il en manque (« À REJOUER », avec la
  ligne d'envoi) — ou 2 si un contrôle n'a pas pu tourner (aucun passage lisible, famille inconnue, copie avec .git).
⑥ TRAITEMENT — Voir `envoyer`, `recevoir`, `resultats_de_la_pointe`, `passages_de_la_pointe`, `attendre`,
  `passages_vivants`, `attendre_les_vivants`, `main`.
⑦ UNITÉ — Tranches ; places (machines de GitHub en même temps).
⑧ POURQUOI — Voir le sens en tête. Aucun geste n'est réécrit ici (R-708) : la publication et le dépôt de la demande
  sont ceux d'ENVOYER (qui importe LIVRER), le rapatriement celui du rapatrieur, l'accueil et la reprise ceux de
  `rassembler`, le dépliage des familles celui du fabricant (`tranches_du_circuit`).
⑨ CE QUI CLOCHE — ① Le passage lancé par une demande n'est pas suivi (gh n'est pas exigé) : « recevoir » prend les
  numéros de passage en argument (page Actions du dépôt public, ou « gh run list »). Depuis le 19-12-2026 (A-1559),
  `attendre` (par `passages_de_la_pointe`, « git ls-remote », sans gh) suit les tranches envoyées et rend ces
  numéros, pour un programme qui l'importe (le lanceur) ; la ligne de commande ne l'offre pas. Depuis le
  20-12-2026 (A-1583), `passages_vivants` et `attendre_les_vivants` lisent gh (ou le faux gh de LIVRER_GH) : seul le
  lanceur, en reprise, les appelle ; sans gh, sa reprise s'arrête (code 2) sans rien envoyer. ② Les paquets d'une même branche
  se suivent (groupe de passage « epreuves-longues-<branche> », « queue: max ») : au plus PLACES_DE_LA_MOULINETTE
  machines de cette branche à la fois, vague après vague ; depuis le 20-12-2026 (A-1584), `envoyer` répartit les
  paquets sur PLUSIEURS branches au même commit quand on lui en donne plusieurs (le lanceur), et ces passages
  tournent ensemble ; le réservoir (PLACES_DE_LA_MOULINETTE places, A-888) les borne tous ensemble. Les branches
  supplémentaires restent au dépôt : leur ménage revient à Jean-Luc (A-1585). ③ Une tranche qui rend 0 sans bloc lisible (sortie tronquée) est refusée par `rassembler` (bloc tronqué) :
  tout le paquet reçu est alors refusé, rien n'est écrit — la tranche fautive est nommée. ④ Le délai de JOUER dans
  l'enchaîneur (ENCHAINER_LA_MOULINETTE.DELAI_DE_JOUER, relevé de 580 s à 1 440 s le 04-12-2026 au soir sur mesure :
  13 tranches sur 17 d'IND-001-RETEST tombaient à 580 s ; puis à 6 000 s le 16-12-2026, A-1478, et à 15 000 s le
  21-12-2026, A-1609 — son calcul est écrit à côté de lui) n'est pas porté à la borne du job : une vraie tranche plus
  longue que lui tombe (code 2 de l'enchaîneur, « délai … dépassé ») ; la tranche d'essai n'y passe pas (DECOUPER,
  délai de 30 min). ⑤ Les sorties rapatriées restent sous
  tests/resultats/epreuves_longues/<passage>/ du clone privé (fichiers non suivis) : elles portent les résultats de
  la fiche jouée ; ce programme ne les affiche jamais.
⑩ EFFET — « envoyer » : celui d'ENVOYER (poussées au dépôt public : code de la branche, demandes). « recevoir » : des
  références refs/epreuves_lues/… et des fichiers sous tests/resultats/ du clone privé (le rapatrieur) ; dans la
  copie du centre, la chaîne (d'essai) et ses tranches reçues (DECOUPER).
⑪ TERMINAISON — Sort par sys.exit ; chaque commande lancée est bornée (git : 600 s par le rapatrieur ; ENVOYER : ses
  bornes). Un de mes appels peut-il ne pas revenir ? Non.
[sort: oui]
"""
import importlib.util
import json
import os
import sys
import time

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import DECOUPER_LA_MOULINETTE as D  # noqa: E402  les deux bouts du trajet vivent là (R-708)
import ENVOYER_LES_EPREUVES_SUR_GITHUB as ENV  # noqa: E402  publication et demande (par LIVRER), une fois (R-708)
import LIVRER  # noqa: E402  le chargement d'un programme par son chemin, une fois (R-708)
import RESULTATS_DES_EPREUVES_LONGUES as RES  # noqa: E402  LA lecture d'un RESULTAT.json au dépôt, une fois (R-708)

FABRICANT = os.path.join("programmes", "FABRIQUER_LE_CIRCUIT_PUBLIC.py")
RAPATRIEUR = os.path.join("tests", "outils", "rapatrier_les_epreuves_longues.py")
# LES PLACES D'UN PAQUET : LA LARGEUR DU RÉSERVOIR DES PLACES LONGUES, LUE DANS LE FABRICANT DE CE DOSSIER
# (FABRIQUER_LE_CIRCUIT_PUBLIC.PLACES_LONGUES, R-708 : jamais recopiée). A-1584 (BACKLOG, 20-12-2026) et règle 16 du
# §13.1quater de MODE_EMPLOI_DEPOT.md (décision de Jean-Luc du 20-12-2026 à 20h57 : « en total autoportant, partout où
# nécessaire et surtout dans l'explication du programme […] de planification ») : jusqu'au 20-12-2026, ce nombre était
# ÉCRIT ici, 8 (plan du lot W2f, 27-11-2026), et le premier lancement réel d'IND-001-RETEST (63 tranches) n'a occupé
# que 8 machines alors que le réservoir en offrait davantage. Le fabricant compte ainsi (son commentaire de
# LARGEUR_DES_CIRCUITS_LONGS et de TRANCHES_DE_LA_NUIT) : le compte gratuit fait tourner au plus
# TACHES_EN_MEME_TEMPS_DU_COMPTE = 20 tâches ; A-888 (17-11-2026 à 22h30, « 18 calculs en parallèle au plus, et 2
# places toujours libres pour le circuit du soir et le relais ») en retire 2, hors du réservoir ; le réservoir,
# PLACES_LONGUES, en garde donc 18, et chaque job long y porte un groupe « place-longue-1 » … « place-longue-18 » : même
# une demande de toutes les tranches ne prend jamais une place du soir. Ce nombre compte les VAGUES (délai d'attente du
# lanceur) ; il ne coupe plus les demandes depuis le 22-12-2026 (CODES_D_UN_PAQUET, plus bas).
_FABRICANT_DES_PLACES = LIVRER.charger(os.path.join(ICI, "FABRIQUER_LE_CIRCUIT_PUBLIC.py"), "FABRICANT_DES_PLACES")
PLACES_DE_LA_MOULINETTE = _FABRICANT_DES_PLACES.PLACES_LONGUES
# LES CODES D'UNE DEMANDE : LA TAILLE D'UNE MATRICE, PAS LE NOMBRE DE PLACES (A-1619, 22-12-2026). D'OÙ ÇA VIENT : le
# lancement de C-53 (IND-003-RETEST, 63 tranches), question de Jean-Luc à 11h16, « Optimisable ? », puis sa décision de
# 17h10, « 1 » (la livraison de réparations d'abord, dont « la répartition automatique des morceaux »). LE DÉFAUT : des
# paquets de 18 faisaient quatre demandes, donc quatre tâches « preparer » ; les trois dernières attendaient, sur la
# place 1, la fin d'un ou deux calculs, et 5 places se sont vidées (12h05) ; il a fallu annuler et renvoyer à la main,
# deux fois. LE REMÈDE : une seule demande de toutes les tranches (63 codes : 756 octets, sous les 1 000 du relais), une
# seule préparation, tous les jobs créés aussitôt et mis en file chacun sur sa place (« max-parallel » du gabarit
# EPREUVES). Jamais plus de PLACES_DE_LA_MOULINETTE machines : ce sont les places qui bornent. Et une seule branche de
# jeu au lieu de quatre (A-1585 : les branches en trop restaient au dépôt). Une demande trop longue est toujours coupée
# (`paquets`, `_tient`), et ses paquets répartis sur plusieurs branches (A-1584). CE QUI RESTE : la place d'une tranche
# est fixée d'avance ; des tranches de durées inégales laissent des places vides à la fin (A-1619 ①).
CODES_D_UN_PAQUET = _FABRICANT_DES_PLACES.TRANCHES_AU_PLUS
CODES = (0, 1, 2, 3, 5)
# LA COMMANDE GÉNÉRIQUE (A-1559) : écrite une fois dans DECOUPER_LA_MOULINETTE.COMMANDE_GENERIQUE (R-708, superviseur
# R-759 du 20-12-2026, N4), lue ici sous ce nom.
COMMANDE_GENERIQUE = D.COMMANDE_GENERIQUE
# Les branches de résultat telles que le dépôt DISTANT les nomme (« git ls-remote ») : le préfixe vu depuis un clone,
# écrit une fois dans RESULTATS_DES_EPREUVES_LONGUES (refs/remotes/origin/epreuves-longues/), privé de
# « refs/remotes/origin/ » et remis sous « refs/heads/ » — jamais réécrit à la main (R-708).
SUIVIES = "refs/remotes/origin/"
BRANCHES_DISTANTES = "refs/heads/" + RES.BRANCHES_DES_RESULTATS[len(SUIVIES):]


class ReleveImpossible(RuntimeError):
    """Un relevé des branches de résultat n'a pas pu se faire (git ls-remote ou fetch en échec).

    ① RÔLE — Dire « je n'ai pas pu regarder », distinct de « rien n'est fini » (R-734).
    ② CONTEXTE D'APPEL — Levée par `passages_de_la_pointe` ; attrapée par `attendre`, qui relève à nouveau au pas
      suivant, dans son délai.
    ③ ENTRÉE — Celle de RuntimeError : le message.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une liste vide rendue sur un ls-remote en échec se lirait « aucune tranche finie » : un silence.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """


class AttenteDepassee(RuntimeError):
    """L'attente des tranches a dépassé son délai : un ÉCHEC, jamais un vert. Porte `finies` et `manquent`.

    ① RÔLE — Remonter « ÉCHEC — attente dépassée » à l'appelant de `attendre`, avec ce qui est fini et ce qui manque.
    ② CONTEXTE D'APPEL — Levée par `attendre` ; attrapée par l'appelant (le lanceur, LANCER_UNE_STRATEGIE, à écrire).
    ③ ENTRÉE — Le message ; `finies` : la liste des (passage, code) finis au dernier relevé ; `manquent` : les codes
      sans résultat sur la pointe.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Conception du 19-12-2026, §3.2 : au-delà de la borne, « ÉCHEC — attente dépassée », jamais un vert.
      Une exception ne peut pas être prise pour une liste de passages par un appelant distrait.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """

    def __init__(self, message, finies, manquent):
        """Range le message, `finies` et `manquent`.

        ① RÔLE — Construire l'échec.
        ② CONTEXTE D'APPEL — `attendre`, au-delà de son délai.
        ③ ENTRÉE — `self` : l'exception en construction ; `message` : la phrase « ÉCHEC — attente dépassée … » ;
          `finies` : les (passage, code) finis au dernier relevé ; `manquent` : les codes sans résultat sur la pointe.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien.
          [rend: rien]
        ⑥ TRAITEMENT — le message passé à RuntimeError ; deux attributs, `finies` et `manquent`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — L'appelant nomme les tranches manquantes.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        RuntimeError.__init__(self, message)
        self.finies, self.manquent = finies, manquent


def fabricant(racine):
    """Rend le fabricant du circuit public de la racine, chargé comme module.

    ① RÔLE — Lire les familles et le dépliage des tranches là où ils sont écrits (R-708).
    ② CONTEXTE D'APPEL — `famille`.
    ③ ENTRÉE — `racine` : un clone ou une copie du dépôt.
    ④ CONDITIONS D'ENTRÉE — `racine`/programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py existe.
    ⑤ SORTIE — UNE valeur : le module.
    [rend: 1]
    ⑥ TRAITEMENT — LIVRER.charger.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le fabricant de LA VERSION traitée, jamais celui de ce dossier.
    ⑨ CE QUI CLOCHE — Le code de tête du fabricant s'exécute (il lit sa table).
    ⑩ EFFET — Exécute le code de tête du fabricant.
    ⑪ TERMINAISON — Rend la main, ou lève.
    [sort: non]
    """
    return LIVRER.charger(os.path.join(racine, FABRICANT), "FABRICANT_DU_TRANSPORT")


def forme_d_une_tranche():
    """Rend la forme d'un code de tranche (« %sT%d »), celle du fabricant du circuit.

    ① RÔLE — La donner à qui lit des résultats de tranches, sans la recopier (R-708). ② CONTEXTE D'APPEL —
    LANCER_UNE_STRATEGIE.arrivee_non_prouvee. ③ ENTRÉE — — ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le texte. [rend: 1]
    ⑥ TRAITEMENT — Lire. ⑦ UNITÉ — — ⑧ POURQUOI — Le fabricant est déjà chargé ici. ⑨ CE QUI CLOCHE — — ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    return _FABRICANT_DES_PLACES.FORME_D_UNE_TRANCHE


def famille(racine, nom):
    """Rend la famille de tranches `nom` de la table de la racine : (n, arguments, [codes de tranche]) ; lève ValueError.

    ① RÔLE — Savoir combien de tranches porte une famille, quelle commande elles jouent, et leurs codes.
    ② CONTEXTE D'APPEL — `envoyer`, `recevoir`.
    ③ ENTRÉE — `racine` ; `nom` : le code de la famille (exemple réel : MoulEssai).
    ④ CONDITIONS D'ENTRÉE — Le fabricant de la racine porte `tranches_du_circuit` (depuis le 27-11-2026).
    ⑤ SORTIE — TROIS valeurs : n ; les arguments de la tranche 0 (« {k} » et « {n} » remplacés) ; les codes, k croissant.
    [rend: 3]
    ⑥ TRAITEMENT — `tranches_du_circuit` du fabricant de la racine, gardées celles de la famille ; aucune → ValueError.
    ⑦ UNITÉ — Tranches.
    ⑧ POURQUOI — R-708 : le dépliage vit dans le fabricant, qui le fabrique aussi pour le relais.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de `fabricant`.
    ⑪ TERMINAISON — Rend la main, ou lève.
    [sort: non]
    """
    F = fabricant(racine)
    if not hasattr(F, "tranches_du_circuit"):
        raise ValueError("le fabricant de %s ne connaît pas les familles de tranches (d'avant le 27-11-2026)" % racine)
    tranches = [t for t in F.tranches_du_circuit(racine) if t[3] == nom]
    if not tranches:
        raise ValueError("famille de tranches inconnue de la table de %s : %r" % (racine, nom))
    return tranches[0][5], tranches[0][2], [t[0] for t in tranches]


def lire_les_k(texte, n):
    """Rend la liste des k demandés (« toutes », ou « 0,2,5 ») ; lève ValueError.

    ① RÔLE — Lire la liste des tranches à envoyer, sans en deviner aucune (R-734).
    ② CONTEXTE D'APPEL — `main`, mode envoyer.
    ③ ENTRÉE — `texte` ; `n` : le nombre de tranches de la famille.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des k, dans l'ordre donné, chacun une fois.
    [rend: 1]
    ⑥ TRAITEMENT — « toutes » → 0 … n-1 ; sinon des entiers séparés par des virgules, lus par D.entier (chiffres ASCII
      sans zéro de tête), chacun < n, sans doublon.
    ⑦ UNITÉ — Tranches.
    ⑧ POURQUOI — La ligne « À REJOUER » de `recevoir` s'écrit dans cette forme.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève.
    [sort: non]
    """
    if texte == "toutes":
        return list(range(n))
    ks = [D.entier(x, "k", 0) for x in texte.split(",")]
    if any(k >= n for k in ks) or len(set(ks)) != len(ks):
        raise ValueError("tranches %r : chacune une fois, de 0 à %d" % (texte, n - 1))
    return ks


def paquets(codes, taille=None, tient=None):
    """Rend les codes coupés en paquets d'au plus `taille` dont chacun `tient` dans une demande, dans l'ordre.

    ① RÔLE — Une demande par paquet : au plus CODES_D_UN_PAQUET jobs par passage, et une demande que le relais accepte.
    ② CONTEXTE D'APPEL — `envoyer` (avec `tient`) ; LANCER_UNE_STRATEGIE (sans `tient`, pour savoir combien de
      branches de jeu poser) ; les épreuves (G9).
    ③ ENTRÉE — `codes` : une liste ; `taille` : None (CODES_D_UN_PAQUET, lue à l'APPEL : une épreuve peut la
      changer) ou un entier ≥ 1 ; `tient` : None, ou une fonction (liste de codes) → vrai si la demande de ces codes
      reste sous la borne du relais.
    ④ CONDITIONS D'ENTRÉE — Un code seul tient toujours (sinon ValueError : aucune découpe ne le ferait tenir).
    ⑤ SORTIE — UNE valeur : la liste des paquets (listes non vides), dont la mise bout à bout redonne `codes`.
    [rend: 1]
    ⑥ TRAITEMENT — Glouton, dans l'ordre : un code est ajouté au paquet en cours tant que le paquet garde au plus
      `taille` codes et que `tient` (s'il est donné) dit vrai ; sinon un paquet neuf commence.
    ⑦ UNITÉ — Codes.
    ⑧ POURQUOI — Commentaire de CODES_D_UN_PAQUET (A-1619) ; la borne de taille est celle du fabricant
      (TAILLE_DE_DEMANDE, que `texte_de_la_demande` refuse au-delà) : un paquet plus large que les 8 d'avant ne doit
      jamais produire une demande que le relais refuse.
    ⑨ CE QUI CLOCHE — `tient` est essayé à chaque ajout : n appels pour n codes (quelques microsecondes chacun).
    ⑩ EFFET — Ceux de `tient`.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
    [sort: non]
    """
    taille = taille or CODES_D_UN_PAQUET
    rendu = []
    for code in codes:
        if rendu and len(rendu[-1]) < taille and (tient is None or tient(rendu[-1] + [code])):
            rendu[-1].append(code)
            continue
        if tient is not None and not tient([code]):
            raise ValueError("le code %r seul ne tient pas dans une demande" % code)
        rendu.append([code])
    return rendu


def repartir(paquets_, branches):
    """Rend les couples (branche, paquet) : le paquet i part sur la branche i modulo le nombre de branches.

    ① RÔLE — Faire tourner ENSEMBLE des paquets d'une même version : deux passages d'une même branche se suivent
      (groupe « epreuves-longues-<branche> », « queue: max »), deux branches différentes tournent en même temps.
    ② CONTEXTE D'APPEL — `envoyer` ; les épreuves (G9).
    ③ ENTRÉE — `paquets_` : la liste de `paquets` ; `branches` : une liste non vide de branches qui portent EXACTEMENT
      le même commit (posées par LANCER_UNE_STRATEGIE).
    ④ CONDITIONS D'ENTRÉE — `branches` non vide (sinon ValueError).
    ⑤ SORTIE — UNE valeur : la liste des couples, dans l'ordre des paquets.
    [rend: 1]
    ⑥ TRAITEMENT — paquet i → branches[i % len(branches)].
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1584 et règle 16 du §13.1quater de MODE_EMPLOI_DEPOT.md, ③ : « répartir sur plusieurs branches qui
      portent EXACTEMENT le même code, quand les résultats sont rattachés au code et non à la branche » — ils le sont
      (`resultats_de_la_pointe` compte par la pointe jouée). Exemple réel, 20-12-2026 à 20h46 : le paquet de 16 parti
      sur une seconde branche de jeu au même commit (58d602902) a démarré aussitôt à côté du paquet en cours. Le
      modulo : s'il y a plus de paquets que de branches (une demande trop longue coupée en deux, `paquets`), les
      paquets en trop se suivent sur une branche déjà prise, jamais perdus.
    ⑨ CE QUI CLOCHE — Le nombre de machines reste borné par le réservoir (groupes « place-longue-k ») : plusieurs
      branches remplissent les places, elles n'en créent pas.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
    [sort: non]
    """
    if not branches:
        raise ValueError("repartir : aucune branche")
    return [(branches[i % len(branches)], p) for i, p in enumerate(paquets_)]


def _tient(k_fab, codes):
    """Rend vrai si la demande de ces codes reste sous la borne du relais, d'après la fabrique du fabricant.

    ① RÔLE — Le test de taille que `paquets` essaie à chaque ajout.
    ② CONTEXTE D'APPEL — `envoyer`.
    ③ ENTRÉE — `k_fab` : LIVRER.constantes_du_fabricant (sa clé « texte_de_demande ») ; `codes` : une liste.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
    [rend: 1]
    ⑥ TRAITEMENT — k_fab["texte_de_demande"](codes, « 0 » × 40) ; ValueError → faux.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La borne et le format vivent dans le fabricant (FABRIQUER.texte_de_la_demande, TAILLE_DE_DEMANDE) :
      jamais recopiés (R-708). La pointe réelle a toujours 40 caractères : la taille essayée est la taille envoyée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    try:
        k_fab["texte_de_demande"](codes, "0" * 40)
        return True
    except ValueError:
        return False


def envoyer(racine, branche, nom, texte_des_k):
    """Envoie les tranches demandées d'une famille, paquet par paquet, réparties sur une ou plusieurs branches ; rend le code de sortie.

    ① RÔLE — Le geste ① du sens en tête.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` : le clone privé ; `branche` : la version en attente (travail-…), ou une LISTE de branches
      qui portent le même commit (A-1584 : la branche de jeu et ses branches « -b2- », « -b3- »… posées par
      LANCER_UNE_STRATEGIE) ; `nom` : la famille ; `texte_des_k` : « toutes » ou « 0,2 ».
    ④ CONDITIONS D'ENTRÉE — Celles d'ENVOYER.
    ⑤ SORTIE — UNE valeur : 0, 1, 2 ou 5 (en-tête ⑤).
    [rend: 1]
    ⑥ TRAITEMENT — La famille lue dans la table du CLONE (`famille` sur la racine) ; les k ; les codes ; LIVRER.constantes_du_fabricant et « git fetch » (comme
      ENVOYER.main) ; les paquets (`paquets`, au plus CODES_D_UN_PAQUET codes, chaque demande essayée par la fabrique
      du fabricant de la racine, « texte_de_demande », sur une pointe de 40 caractères) ; `repartir` sur les branches ;
      pour chaque paquet, ENV.envoyer_une_branche(racine, « branche|codes », …) — ENVOYER y revérifie
      chaque code contre le fabricant de la branche — puis une ligne ENVOYÉ / REFUSÉ / PLANTAGE par ENV.ligne
      (masquée). Un paquet qui tombe n'arrête pas les suivants.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : chaque geste est celui d'ENVOYER.
    ⑨ CE QUI CLOCHE — La famille est lue dans le clone, pas dans la branche : si les deux diffèrent, ENVOYER refuse
      les codes inconnus de la branche (« code(s) absent(s) »), jamais en silence. Chaque paquet republie la branche (ENVOYER publie puis dépose) : la seconde publication ne pousse
      rien si le code n'a pas changé (LIVRER.publier_au_public). Deux paquets dans la même minute : ENVOYER attend la
      minute suivante (nom de demande).
    ⑩ EFFET — Celui d'ENVOYER.
    ⑪ TERMINAISON — Rend la main ; ENVOYER est borné.
    [sort: non]
    """
    branches = [branche] if isinstance(branche, str) else list(branche)
    branche = branches[0] if branches else "(aucune branche)"
    try:
        if not branches:
            raise ValueError("aucune branche donnée")
        n, _, codes = famille(racine, nom)
        ks = lire_les_k(texte_des_k, n)
    except (ValueError, OSError) as e:
        ENV.ligne("REFUSÉ", branche, ": %s — rien n'est envoyé" % e)
        return 2
    voulus = [codes[k] for k in ks]
    try:
        k_fab = LIVRER.constantes_du_fabricant(racine)
        if LIVRER.git(racine, "fetch", "-q", "origin").returncode != 0:
            raise LIVRER.Arret(ENV.REFUSE, "fetch du dépôt privé refusé dans %s" % racine)
    except LIVRER.Arret as e:
        ENV.ligne("REFUSÉ", branche, ": %s — rien n'est envoyé" % e.args[1])
        return 1
    try:
        envois = repartir(paquets(voulus, tient=lambda p: _tient(k_fab, p)), branches)
    except ValueError as e:
        ENV.ligne("REFUSÉ", branche, ": %s — rien n'est envoyé" % e)
        return 2
    code = 0
    for branche, paquet in envois:
        item = "%s|%s" % (branche, ",".join(paquet))
        try:
            b, pointe, cs = ENV.envoyer_une_branche(racine, item, k_fab)
            ENV.ligne("ENVOYÉ", b, "%s : %s" % (pointe[:9], ",".join(cs)))
        except LIVRER.Arret as e:
            ENV.ligne("REFUSÉ", branche, ": %s" % e.args[1])
            code = max(code, 1)
        except Exception as e:   # noqa: BLE001 — un plantage n'est jamais lu comme un envoi ni comme un refus
            ENV.ligne("PLANTAGE", branche, ": %s : %s" % (type(e).__name__, e))
            code = 5
    return code


def sorties_des_passages(racine, passages, codes, depuis="origin"):
    """Rapatrie les passages et rend ({k : chemin de SORTIE.txt}, lignes à dire, passages lus).

    ① RÔLE — Trouver, pour chaque tranche de la famille, une sortie de code 0 parmi les passages donnés.
    ② CONTEXTE D'APPEL — `recevoir`.
    ③ ENTRÉE — `racine` : le clone privé ; `passages` : des numéros ; `codes` : les codes de tranche, k croissant ;
      `depuis` : le dépôt d'où lire les branches (« origin » ; les épreuves donnent un dépôt local).
    ④ CONDITIONS D'ENTRÉE — Le rapatrieur existe dans la racine.
    ⑤ SORTIE — TROIS valeurs : {k : [chemins de SORTIE.txt de code 0]} (plusieurs si plusieurs passages l'ont jouée :
      `rassembler` les compare) ; les lignes (bilans masqués, tranches tombées) ; le nombre de passages lisibles.
    [rend: 3]
    ⑥ TRAITEMENT — Pour chaque passage : `rapatrier` du rapatrieur de la racine (code 2 d'une tranche ABSENTE : normal,
      elle est À REJOUER) ; un bilan qui commence par « ARRET » = passage illisible. Puis, pour chaque code de la
      famille, le dossier tests/resultats/epreuves_longues/<passage>/<code>/ : RESULTAT.json lisible et code 0 → la
      sortie est gardée ; sinon « TOMBÉE ». Les branches d'autres codes du passage sont ignorées. Depuis le lot I1FIX3
      (29-11-2026, défaut N-T1 de Cowork) : la `pointe_jouee` de chaque RESULTAT.json gardé est relevée ; si les
      sorties gardées viennent de plus d'une pointe, ou si une pointe manque, ValueError (le centre rend 2, rien
      n'est rassemblé).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le code de sortie est LU dans RESULTAT.json (comme le rapatrieur), jamais déduit de la couleur du job ;
      une tranche tombée n'est pas offerte à `rassembler` (une sortie coupée au délai peut porter un bloc incomplet).
    ⑨ CE QUI CLOCHE — Les lignes du bilan reprennent des messages de git : passées par ENV.masquer. La pointe des
      tranches n'est pas comparée au code de la COPIE du centre (sans .git, elle ne dit pas sa pointe) : seul le
      mélange de deux pointes entre tranches est refusé.
    ⑩ EFFET — Celui du rapatrieur (références et fichiers dans la racine).
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (pointes mêlées) ; le rapatrieur borne git.
    [sort: non]
    """
    spec = importlib.util.spec_from_file_location("RAPATRIEUR_DU_TRANSPORT", os.path.join(racine, RAPATRIEUR))
    R = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(R)
    recues, lignes, lus = {}, [], 0
    pointes = {}      # N-T1 (lot I1FIX3) : chemin de SORTIE.txt gardée → pointe jouée
    for passage in passages:
        _code, bilan = R.rapatrier(racine, passage, depuis)
        lignes += [ENV.masquer(b) for b in bilan]
        if bilan and bilan[0].startswith("ARRET"):
            continue
        lus += 1
        for k, c in enumerate(codes):
            dossier = os.path.join(racine, R.RANGEMENT, passage, c)
            if not os.path.isdir(dossier):
                continue
            try:
                with open(os.path.join(dossier, "RESULTAT.json"), encoding="utf-8") as fh:
                    resultat = json.load(fh)
                cs = resultat["code_de_sortie"]
            except (OSError, ValueError, KeyError, TypeError):
                cs, resultat = None, {}
            if cs == 0 and os.path.isfile(os.path.join(dossier, "SORTIE.txt")):
                recues.setdefault(k, []).append(os.path.join(dossier, "SORTIE.txt"))
                pointes[os.path.join(dossier, "SORTIE.txt")] = (resultat.get("pointe_jouee")
                                                                if isinstance(resultat, dict) else None)
            else:
                lignes.append("TOMBÉE : %s du passage %s (code de sortie %r) — sa sortie n'est pas reçue" % (c, passage,
                                                                                                          cs))
    # N-T1 (Cowork, lot TRANSPORT ; lot I1FIX3) : des tranches jouées par DEUX VERSIONS DU CODE ne s'assemblent jamais
    differentes = sorted({str(p) for p in pointes.values()})
    if len(differentes) > 1 or any(not isinstance(p, str) or not p for p in pointes.values()):
        raise ValueError("tranches jouées par des pointes différentes ou sans pointe (%s) : un verdict ne mélange "
                         "jamais deux versions du code (N-T1) ; rejouer toutes les tranches sur une même pointe"
                         % ", ".join(p[:9] for p in differentes))
    return recues, lignes, lus


def recevoir(racine, copie, nom, passages, branche=None, depuis="origin"):
    """Reçoit au centre les tranches d'une famille jouées par des passages ; rend le code de sortie.

    ① RÔLE — Le geste ② du sens en tête.
    ② CONTEXTE D'APPEL — `main` ; les épreuves.
    ③ ENTRÉE — `racine` : le clone privé ; `copie` : la copie du centre (sans .git) ; `nom` : la famille ;
      `passages` : des numéros ; `branche` : la version, pour la ligne « À REJOUER » (None : « <branche> ») ;
      `depuis` : comme `sorties_des_passages`.
    ④ CONDITIONS D'ENTRÉE — La chaîne de la famille est commencée dans la copie (⓪ ①), sauf la chaîne d'essai, que ce
      programme fait (D.chaine_d_essai).
    ⑤ SORTIE — UNE valeur : 0, 1, 2 ou 3 (en-tête ⑤).
    [rend: 1]
    ⑥ TRAITEMENT — .git dans la copie → 2 ; la famille lue dans la table de la COPIE (la version reçue) ; commande
      COMMANDE_GENERIQUE (« tranche-generique », depuis le 19-12-2026, A-1559) : n = le champ « tranches » de
      D.lire_la_strategie_a_jouer(copie), entier de 1 au n de la table (sinon ValueError → 2), les codes coupés aux n
      premiers, la chaîne par D.chaine_de_la_commande(arguments, racine=copie) ; autre commande : la chaîne par
      D.chaine_de_la_commande(arguments), inchangé ; commande « tranche-essai » → D.chaine_d_essai(copie, n) ;
      `sorties_des_passages` ; aucun passage lisible → 2 ; D.rassembler(copie, S, E, n, sorties) ; code 3 → la ligne
      d'envoi des k manquants.
    ⑦ UNITÉ — Tranches.
    ⑧ POURQUOI — L'accueil, le refus d'une tranche d'une autre chaîne et la reprise sont ceux de `rassembler` (R-708).
      Pour la générique, le n de la table est une CAPACITÉ (64) et le découpage réel celui du fichier (conception du
      19-12-2026, §2.3) : `rassembler` exige le n des blocs (« même n ») ; avec le n de la table, il refuserait chaque
      tranche jouée en « jouer k N_fichier ».
    ⑨ CE QUI CLOCHE — En-tête ⑨ ③. Le fichier STRATEGIE_A_JOUER.json lu est celui de la COPIE du centre : si la
      branche jouée en portait un autre, les blocs reçus portent une autre chaîne ou un autre n, et `rassembler` les
      refuse — visible, jamais en silence.
    ⑩ EFFET — En-tête ⑩.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    if os.path.lexists(os.path.join(copie, ".git")):
        print("ARRÊT : %s porte .git — le centre reçoit dans une copie (A-861)" % copie)
        return 2
    try:
        n, arguments, codes = famille(copie, nom)
        if arguments[0] == COMMANDE_GENERIQUE:
            n_fichier = D.lire_la_strategie_a_jouer(copie)["tranches"]
            if type(n_fichier) is not int or not 1 <= n_fichier <= n:
                raise ValueError("STRATEGIE_A_JOUER.json : %r tranches, attendu un entier de 1 à %d (la capacité de la "
                                 "famille %s dans la table)" % (n_fichier, n, nom))
            n, codes = n_fichier, codes[:n_fichier]
            sid, essai = D.chaine_de_la_commande(arguments, racine=copie)
        else:
            sid, essai = D.chaine_de_la_commande(arguments)
        if arguments[0] == "tranche-essai":
            D.chaine_d_essai(copie, n)
        recues, lignes, lus = sorties_des_passages(racine, passages, codes, depuis)
    except (ValueError, OSError, D.V.Impossible) as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2
    for ligne in lignes:
        print(ligne)
    if not lus:
        print("CONTRÔLE IMPOSSIBLE (R-734) : aucun des passages %s n'a pu être lu" % " ".join(passages))
        return 2
    chemins = [c for k in sorted(recues) for c in recues[k]]
    try:
        code, manquent = D.rassembler(copie, sid, essai, n, chemins)
    except (ValueError, OSError, D.V.Impossible) as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2
    if code == 3:
        print("POUR LES REJOUER : python3 -B programmes/TRANSPORTER_LA_MOULINETTE.py envoyer %s %s %s"
              % (branche or "<branche>", nom, ",".join(str(k) for k in manquent)))
    return code


def meme_pointe(clone, jouee, envoyee):
    """Rend vrai si la pointe jouée lue dans un RESULTAT.json est la pointe envoyée, au même code près.

    ① RÔLE — Dire si une tranche finie l'a été sur LE code envoyé.
    ② CONTEXTE D'APPEL — `passages_de_la_pointe`, pour chaque résultat lu.
    ③ ENTRÉE — `clone` : le clone privé ; `jouee` : le champ « pointe_jouee » lu (n'importe quel type) ; `envoyee` : la
      pointe rendue par ENVOYER (40 caractères hexadécimaux).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — `jouee` pas une chaîne non vide → faux ; égalité exacte → vrai ; sinon INSTALLER.meme_code(clone,
      jouee, envoyee), chargé seulement dans ce cas (égalité, ou `jouee` ancêtre d'`envoyee` sans aucun exécutable
      changé entre les deux).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : « au même code près » est jugé UNE fois, par INSTALLER.meme_code ; ce programme ne réécrit pas
      cette propriété. N-T1 (Cowork, lot I1FIX3) : un verdict ne mélange jamais deux versions du code.
    ⑨ CE QUI CLOCHE — Une pointe jouée que le clone ne connaît pas rend faux (meme_code, ⑨) : la tranche reste « non
      finie » jusqu'au délai de `attendre` — échec visible, pas un vert. Le chargement d'INSTALLER tire LIVRER et
      ETAT_DES_TRAVAUX (code de tête).
    ⑩ EFFET — Lance git en lecture (par INSTALLER.meme_code), seulement si les pointes diffèrent.
    ⑪ TERMINAISON — Rend la main ; git borné par LIVRER (600 s). Un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    if not isinstance(jouee, str) or not jouee:
        return False
    if jouee == envoyee:
        return True
    import INSTALLER   # noqa: E402  chargé à la demande : seulement quand les pointes diffèrent
    return INSTALLER.meme_code(clone, jouee, envoyee)


def resultats_de_la_pointe(clone, famille, codes, pointe, deja=None):
    """Rend les (passage, code, code de sortie) des tranches de `codes` dont le résultat est au dépôt et a été joué sur `pointe`.

    ① RÔLE — Savoir, sans gh, quelles tranches envoyées sont finies sur GitHub, par quels passages, et avec quel code
      de sortie (0 : la tranche a rendu sa sortie ; autre : TOMBÉE).
    ② CONTEXTE D'APPEL — `passages_de_la_pointe` (qui ne garde que le passage et le code) ; LANCER_UNE_STRATEGIE
      (`recevoir_ce_qui_est_deja_joue`, A-1583 : la reprise reçoit les tranches déjà VERTES sur la pointe au lieu de
      les renvoyer) ; les épreuves (G5, G7).
    ③ ENTRÉE — `clone` : un clone git du dépôt privé (« origin » = le dépôt où le circuit pousse les résultats) ;
      `famille` : le nom de la famille (exemple : « MoulGen ») ; `codes` : les codes de tranche envoyés (exemple :
      ["MoulGenT0", …, "MoulGenT46"]) ; `pointe` : la pointe privée envoyée (40 caractères, rendue par ENVOYER) ;
      `deja` : None, ou les passages (textes de chiffres) déjà présents AVANT l'envoi — ils sont écartés, quel que soit
      leur numéro (un envoi n'attend que des passages nouveaux : N1, N2 du superviseur R-759 du 20-12-2026). Exemple :
      deja = {"9001"} écarte 9001 seul.
    ④ CONDITIONS D'ENTRÉE — git installé ; « origin » joignable.
    ⑤ SORTIE — UNE valeur : la liste des triplets (passage en texte de chiffres, code, code de sortie), triée par code
      puis passage. Le code de sortie est le champ « code_de_sortie » de RESULTAT.json tel quel (un entier, ou None
      s'il manque — jamais 0 par défaut). Une tranche jouée par plusieurs passages sur la même pointe y figure
      plusieurs fois (`rassembler` les compare).
      [rend: 1]
    ⑥ TRAITEMENT — ① `git ls-remote origin '<BRANCHES_DISTANTES>*/<famille>T*'` ; échec → ReleveImpossible ; gardées
      les branches …/<passage>/<code> dont le passage est fait de chiffres et le code est dans `codes` (le motif « T* »
      prend aussi « MoulGenT0x » et les tranches d'autres lancements : le filtre les écarte) ; ② fetch CIBLÉ de ces
      seules branches vers refs/remotes/origin/… , et seulement de celles dont la référence suivie diffère de la
      distante ; échec → ReleveImpossible ; ③ pour chaque code : RES.resultats_d_une_epreuve(clone, code,
      LIVRER.git) (la lecture unique d'un RESULTAT.json, « git show », R-708) ; gardé un passage présent au ls-remote
      dont le résultat est un dictionnaire et dont « pointe_jouee » passe `meme_pointe`, avec son « code_de_sortie ».
      Le code de sortie n'est PAS exigé : une tranche tombée est finie ; `recevoir` la dit TOMBÉE et « À REJOUER ».
    ⑦ UNITÉ — Numéros de passage GitHub.
    ⑧ POURQUOI — Conception du 19-12-2026, §3.2 : TRANSPORTER n'exige pas gh (en-tête ⑨ ①) ; les résultats arrivent au
      dépôt privé sur epreuves-longues/<passage>/<code> ; une tranche n'est finie que sur son RESULTAT.json, joué sur la
      pointe envoyée — une tranche d'un lancement précédent (autre pointe) n'est jamais comptée. `deja` : au renvoi,
      et au premier tour d'une reprise, les tranches manquantes ont DÉJÀ un résultat (tombé) sur la même pointe ; sans
      ce filtre, l'attente rendait aussitôt ces passages anciens (superviseur R-759 du 20-12-2026, B2 puis N1, N2).
      Un ENSEMBLE relevé avant l'envoi, et non un numéro « plus grand que » : rien n'est supposé de l'ordre des
      numéros de GitHub.
    ⑨ CE QUI CLOCHE — `deja` n'écarte que ce que l'appelant a relevé : un passage arrivé entre ce relevé et l'envoi
      (un ancien passage en retard) serait compté comme nouveau. Les branches de résultat s'accumulent au privé (le rapatrieur ne les supprime pas, ⑨) : le
      ls-remote grandit à chaque lancement d'une même famille. Les références suivies écrites restent dans le clone.
      Une branche disparue du dépôt mais encore suivie localement n'est pas comptée (filtre par le ls-remote).
    ⑩ EFFET — Écrit des références refs/remotes/origin/epreuves-longues/… dans le clone (fetch) ; lance git.
    ⑪ TERMINAISON — Rend la main, ou lève ReleveImpossible ; chaque git borné à 600 s par LIVRER. Un de mes appels
      peut-il ne pas revenir ? Non.
      [sort: non]
    """
    voulus = set(codes)
    r = LIVRER.git(clone, "ls-remote", "origin", "%s*/%sT*" % (BRANCHES_DISTANTES, famille))
    if r.returncode != 0:
        raise ReleveImpossible("git ls-remote des branches de résultat en échec (code %d) : %s"
                               % (r.returncode, ENV.masquer(r.stderr.strip()[:200])))
    distantes = {}
    for ligne in r.stdout.splitlines():
        sha, _, ref = ligne.partition("\t")
        morceaux = ref[len(BRANCHES_DISTANTES):].split("/") if ref.startswith(BRANCHES_DISTANTES) else []
        if len(morceaux) == 2 and morceaux[0].isascii() and morceaux[0].isdigit() and morceaux[1] in voulus and \
                (not deja or morceaux[0] not in deja):
            distantes[ref] = sha.strip()
    suivies = LIVRER.git(clone, "for-each-ref", "--format=%(objectname) %(refname)", RES.BRANCHES_DES_RESULTATS)
    locales = dict(reversed(x.split(" ", 1)) for x in suivies.stdout.splitlines() if " " in x)
    a_lire = ["+%s:%s%s" % (ref, SUIVIES, ref[len("refs/heads/"):]) for ref, sha in sorted(distantes.items())
              if locales.get(SUIVIES + ref[len("refs/heads/"):]) != sha]
    for i in range(0, len(a_lire), 100):   # une ligne de commande bornée
        f = LIVRER.git(clone, "fetch", "-q", "--no-tags", "origin", *a_lire[i:i + 100])
        if f.returncode != 0:
            raise ReleveImpossible("fetch ciblé des branches de résultat en échec (code %d) : %s"
                                   % (f.returncode, ENV.masquer(f.stderr.strip()[:200])))
    finies = []
    for code in sorted(voulus):
        for passage, resultat in RES.resultats_d_une_epreuve(clone, code, LIVRER.git):
            if "%s%d/%s" % (BRANCHES_DISTANTES, passage, code) not in distantes or not isinstance(resultat, dict):
                continue
            if meme_pointe(clone, resultat.get("pointe_jouee"), pointe):
                finies.append((str(passage), code, resultat.get("code_de_sortie")))
    return finies


def passages_de_la_pointe(clone, famille, codes, pointe, deja=None):
    """Rend les (passage, code) des tranches de `codes` dont le résultat est au dépôt et a été joué sur `pointe`.

    ① RÔLE — Savoir, sans gh, quelles tranches envoyées sont finies sur GitHub, et par quels passages.
    ② CONTEXTE D'APPEL — `attendre`, à chaque relevé ; LANCER_UNE_STRATEGIE (relevé `deja` avant l'envoi) ; les
      épreuves (G5).
    ③ ENTRÉE — `clone`, `famille`, `codes`, `pointe`, `deja` : ceux de `resultats_de_la_pointe`, mêmes sens et mêmes
      exemples.
    ④ CONDITIONS D'ENTRÉE — Celles de `resultats_de_la_pointe`.
    ⑤ SORTIE — UNE valeur : la liste des couples (passage en texte de chiffres, code), triée par code puis passage.
      [rend: 1]
    ⑥ TRAITEMENT — `resultats_de_la_pointe`, dont on garde les deux premiers champs.
    ⑦ UNITÉ — Numéros de passage GitHub.
    ⑧ POURQUOI — Le relevé est écrit UNE fois, dans `resultats_de_la_pointe` (R-708 : deux implémentations d'une même
      chose divergent toujours) ; cette forme reste pour `attendre` et ses appelants, qui n'ont pas besoin du code de
      sortie (une tranche tombée est finie).
    ⑨ CE QUI CLOCHE — Ceux de `resultats_de_la_pointe`.
    ⑩ EFFET — Celui de `resultats_de_la_pointe`.
    ⑪ TERMINAISON — Rend la main, ou lève ReleveImpossible. Un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    return [(p, c) for p, c, _cs in resultats_de_la_pointe(clone, famille, codes, pointe, deja=deja)]


def attendre(clone, famille, codes, pointe, delai_s, pas_s, horloge=time, au_releve=None, deja=None):
    """Attend que toutes les tranches envoyées soient finies sur la pointe ; rend leurs passages, ou lève l'ÉCHEC.

    ① RÔLE — Le geste 7 du lanceur (conception du 19-12-2026, §4.1) : attendre la fin des tranches sur GitHub, borné.
    ② CONTEXTE D'APPEL — Le lanceur (LANCER_UNE_STRATEGIE, « jouer sur GitHub », à écrire), entre `envoyer` et
      `recevoir` ; les épreuves (G6).
    ③ ENTRÉE — `clone`, `famille`, `codes`, `pointe` : comme `passages_de_la_pointe` ; `delai_s` : la borne totale, en
      secondes (> 0 ; la conception propose vagues × (DELAI_D_UNE_ETAPE + 600 s) + marge, calculée par l'appelant) ;
      `pas_s` : l'intervalle entre deux relevés, en secondes (> 0) ; `horloge` : un objet qui porte time() et
      sleep(s) (le module time ; l'épreuve donne une horloge simulée) ; `au_releve` : None, ou une fonction appelée
      à chaque relevé avec (finies, total, erreur ou None) — pour écrire l'état du lanceur ; `deja` : None, ou les
      passages présents avant l'envoi — passé à `passages_de_la_pointe`, pour que seuls des passages NOUVEAUX
      comptent.
    ④ CONDITIONS D'ENTRÉE — `codes` non vide ; delai_s > 0 ; pas_s > 0 (sinon ValueError).
    ⑤ SORTIE — UNE valeur : la liste des passages (textes de chiffres, sans doublon, croissants) qui portent les
      tranches finies — à donner à `recevoir`. Ou lève AttenteDepassee (au-delà de `delai_s`).
      [rend: 1]
    ⑥ TRAITEMENT — Boucle : relevé par `passages_de_la_pointe` (ReleveImpossible → relevé compté comme raté, l'erreur
      passée à `au_releve`) ; tous les codes finis sur un relevé réussi → rend les passages ; sinon, temps écoulé
      depuis le premier relevé ≥ `delai_s` → AttenteDepassee (« ÉCHEC — attente dépassée », les codes manquants
      nommés) ; sinon horloge.sleep(min(pas_s, reste)).
    ⑦ UNITÉ — Secondes (delai_s, pas_s, horloge).
    ⑧ POURQUOI — Conception §3.1-3.2 : personne n'attend la fin des passages aujourd'hui ; au-delà de la borne,
      « ÉCHEC — attente dépassée », jamais un vert — le relais refuse silencieusement côté envoi (ENVOYER ⑨), et cette
      attente bornée est le seul filet.
    ⑨ CE QUI CLOCHE — Un relevé raté n'arrête pas l'attente (un incident de réseau au milieu de quatre heures) : seul
      le délai la borne ; un ls-remote qui échoue toujours finit donc en AttenteDepassee, dont le message porte la
      dernière erreur. Le relevé lui-même (git, 600 s au plus par appel) peut faire dépasser `delai_s` d'autant.
    ⑩ EFFET — Celui de `passages_de_la_pointe`, à chaque relevé ; `au_releve`.
    ⑪ TERMINAISON — Rend la main ou lève, au plus tard au premier relevé après `delai_s` écoulées. Un de mes appels
      peut-il ne pas revenir ? Non : chaque relevé est borné (git 600 s) et le sommeil est borné par le reste du délai.
      [sort: non]
    """
    if not codes or not delai_s > 0 or not pas_s > 0:
        raise ValueError("attendre : codes non vides, délai et pas > 0 (%r, %r, %r)" % (codes, delai_s, pas_s))
    debut = horloge.time()
    finies, erreur = [], None
    while True:
        try:
            finies, erreur = passages_de_la_pointe(clone, famille, codes, pointe, deja=deja), None
        except ReleveImpossible as e:
            erreur = str(e)
        faites = {c for _, c in finies}
        manquent = [c for c in codes if c not in faites]
        if au_releve is not None:
            au_releve(len(codes) - len(manquent), len(codes), erreur)
        if not manquent and erreur is None:
            return sorted({p for p, _ in finies}, key=int)
        ecoule = horloge.time() - debut
        if ecoule >= delai_s:
            raise AttenteDepassee("ÉCHEC — attente dépassée : %d s, %d tranche(s) sur %d sans résultat sur la pointe "
                                  "%s : %s%s" % (ecoule, len(manquent), len(codes), pointe[:12], ",".join(manquent),
                                                 (" ; dernier relevé raté : " + erreur) if erreur else ""),
                                  finies, manquent)
        horloge.sleep(min(pas_s, delai_s - ecoule))


def passages_vivants(racine, branches):
    """Rend les passages du relais et du circuit des épreuves longues EN FILE ou EN COURS sur des branches du dépôt public ; lève ReleveImpossible.

    ① RÔLE — Savoir si une tranche peut encore être en vol sur GitHub avant de la renvoyer (A-1583).
    ② CONTEXTE D'APPEL — `attendre_les_vivants` ; les épreuves (G8).
    ③ ENTRÉE — `racine` : un clone (ou une copie) du dépôt privé qui porte programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py,
      d'où les NOMS du relais et du circuit des épreuves sont lus ; `branches` : les branches de jeu, noms courts (exemple réel :
      ["travail-jouer-IND-001-RETEST-E01-tranches"]).
    ④ CONDITIONS D'ENTRÉE — gh autorisé, ou LIVRER_GH qui désigne l'exécutable à lancer à sa place (les épreuves
      donnent un faux gh) ; LIVRER_REPO_PUBLIC peut remplacer le dépôt public (LIVRER.repo_public).
    ⑤ SORTIE — UNE valeur : la liste des triplets (branche, numéro de passage, état), un par passage dont l'état n'est
      pas « completed » (« queued », « in_progress », « waiting », « pending », « requested »…), dans l'ordre des
      branches puis de la réponse de gh. Vide : aucun passage vivant.
      [rend: 1]
    ⑥ TRAITEMENT — Les noms des circuits : LIVRER.constantes_du_fabricant(racine)["relais"] (le relais « Demande de
      serie », lancé par la poussée d'une demande sur la branche) et ["epreuves"] (fabricant illisible →
      ReleveImpossible). Pour chaque branche et chacun des deux : « gh run list --repo <public> --workflow <circuit> --branch <branche>
      --limit 100 --json databaseId,status » par LIVRER.gh ; code non nul, réponse qui n'est pas du JSON, ou qui n'est
      pas une liste de dictionnaires → ReleveImpossible ; gardés les passages dont « status » n'est pas « completed ».
    ⑦ UNITÉ — Numéros de passage GitHub.
    ⑧ POURQUOI — A-1583 (BACKLOG, 20-12-2026) : relancé en reprise à 19h54, le lanceur d'IND-001-RETEST a renvoyé les
      63 tranches, dont 56 déjà en file ou jouées — 7 passages en double, annulés à la main à 20h05. Une tranche en vol
      n'a pas encore de résultat sur la pointe : seul gh la voit. Le passage qui vit en file ne dit pas ses tranches
      (gh run list ne rend pas les entrées du passage) : l'appelant attend qu'il finisse. Un relevé raté n'est jamais
      lu comme « rien ne vit » (R-734). Le faux gh par LIVRER_GH : la même porte que LIVRER (R-708). LE RELAIS AUSSI
      (D1 du superviseur R-759 du 20-12-2026 sur ces corrections) : une demande poussée fait d'abord vivre un passage du
      relais, qui fait la queue dans le groupe « demande-de-serie » (queue: max) avant de créer le passage des
      épreuves ; pendant ce temps, aucun passage d'épreuves n'existe, et ses tranches seraient renvoyées. Un relais
      vivant sur la branche compte donc comme vivant.
    ⑨ CE QUI CLOCHE — 100 derniers passages par branche seulement (un passage plus ancien encore en file serait
      ignoré). Un relais vivant sur une branche est compté sans savoir s'il lancera un passage (il peut refuser la
      demande) : l'attente est alors plus longue, jamais un double. Une demande poussée dont le relais n'est pas
      encore créé par GitHub (quelques secondes) n'est pas vue. De même, un relais qui vient de finir juste après son
      `gh workflow run`, avant que GitHub n'affiche le passage d'épreuves lancé (quelques secondes), n'est pas vu
      (superviseur R-759 du 20-12-2026, résidu R1) : une reprise relancée par un humain n'atteint pas ces fenêtres.
    ⑩ EFFET — Lit GitHub (ou lance le faux gh) ; exécute le code de tête du fabricant de `racine`.
    ⑪ TERMINAISON — Rend la main, ou lève ReleveImpossible ; chaque gh borné à 300 s (LIVRER.gh). Un de mes appels
      peut-il ne pas revenir ? Non.
      [sort: non]
    """
    try:
        k_fab = LIVRER.constantes_du_fabricant(racine)
        circuits = (k_fab["relais"], k_fab["epreuves"])   # D1 : le relais d'abord, puis le passage qu'il lance
    except LIVRER.Arret as e:
        raise ReleveImpossible("passages vivants : %s" % e.args[1])
    vivants = []
    for branche, circuit in [(b, c) for b in branches for c in circuits]:
        r = LIVRER.gh("run", "list", "--repo", LIVRER.repo_public(), "--workflow", circuit, "--branch", branche,
                      "--limit", "100", "--json", "databaseId,status")
        if r.returncode != 0:
            raise ReleveImpossible("gh run list de %s (%s) en échec (code %d) : %s"
                                   % (branche, circuit, r.returncode, ENV.masquer((r.stderr or r.stdout).strip()[:200])))
        try:
            lus = json.loads(r.stdout or "null")
        except ValueError:
            raise ReleveImpossible("gh run list de %s : réponse illisible" % branche)
        if not isinstance(lus, list) or not all(isinstance(x, dict) for x in lus):
            raise ReleveImpossible("gh run list de %s : réponse qui n'est pas une liste de passages" % branche)
        vivants += [(branche, x.get("databaseId"), x.get("status")) for x in lus if x.get("status") != "completed"]
    return vivants


def attendre_les_vivants(racine, branches, delai_s, pas_s, horloge=time):
    """Attend qu'aucun passage ne vive plus sur les branches ; rend la main, ou lève ReleveImpossible ou AttenteDepassee.

    ① RÔLE — Ne jamais renvoyer une tranche qui est peut-être encore en vol (A-1583).
    ② CONTEXTE D'APPEL — LANCER_UNE_STRATEGIE (`recevoir_ce_qui_est_deja_joue`), en reprise, AVANT de relever les
      résultats déjà présents et d'envoyer ; les épreuves (G8).
    ③ ENTRÉE — `racine`, `branches` : comme `passages_vivants` ; `delai_s` : la borne totale, en secondes (> 0) ;
      `pas_s` : l'intervalle entre deux relevés, en secondes (> 0) ; `horloge` : un objet qui porte time() et sleep(s)
      (le module time ; le lanceur passe son Releveur, les épreuves une horloge simulée).
    ④ CONDITIONS D'ENTRÉE — `branches` non vide ; delai_s > 0 ; pas_s > 0 (sinon ValueError).
    ⑤ SORTIE — Rien : rend la main dès qu'un relevé ne trouve aucun passage vivant.
      [rend: rien]
    ⑥ TRAITEMENT — Boucle : `passages_vivants` (ReleveImpossible → remonte AUSSITÔT : rien ne doit être envoyé sur un
      relevé raté) ; aucun → rend la main ; sinon, temps écoulé depuis le premier relevé ≥ `delai_s` →
      AttenteDepassee (« ÉCHEC — attente dépassée », finies = [], manquent = les numéros encore vivants) ; sinon
      horloge.sleep(min(pas_s, reste)).
    ⑦ UNITÉ — Secondes (delai_s, pas_s, horloge).
    ⑧ POURQUOI — A-1583 : les passages en file ne disent pas leurs tranches (⑧ de `passages_vivants`) ; attendre leur
      fin, puis relever les résultats sur la pointe, ne renvoie que ce qui manque vraiment. Le relevé raté remonte
      tout de suite, à la différence de `attendre` (qui le compte comme raté et continue) : ici, il décide d'un ENVOI,
      et la consigne est « relevé impossible → rien n'est envoyé ».
    ⑨ CE QUI CLOCHE — Pendant l'attente, une tranche jamais envoyée (lanceur arrêté entre deux paquets) attend avec les
      autres : une perte de parallélisme, jamais un double. Un incident passager de gh arrête la reprise (code 2 chez
      le lanceur) : la relancer suffit.
    ⑩ EFFET — Celui de `passages_vivants`, à chaque relevé ; horloge.sleep (le Releveur du lanceur écrit son état).
    ⑪ TERMINAISON — Rend la main ou lève, au plus tard au premier relevé après `delai_s` écoulées. Un de mes appels
      peut-il ne pas revenir ? Non : chaque gh est borné, le sommeil aussi.
      [sort: non]
    """
    if not branches or not delai_s > 0 or not pas_s > 0:
        raise ValueError("attendre_les_vivants : branches non vides, délai et pas > 0 (%r, %r, %r)"
                         % (branches, delai_s, pas_s))
    debut = horloge.time()
    while True:
        vivants = passages_vivants(racine, branches)
        if not vivants:
            return
        ecoule = horloge.time() - debut
        if ecoule >= delai_s:
            raise AttenteDepassee("ÉCHEC — attente dépassée : %d s, %d passage(s) encore vivant(s) sur %s : %s"
                                  % (ecoule, len(vivants), ", ".join(branches),
                                     " ".join("%s (%s)" % (p, s) for _b, p, s in vivants)),
                                  [], [str(p) for _b, p, _s in vivants])
        horloge.sleep(min(pas_s, delai_s - ecoule))


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — Aiguiller vers le mode.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` (USAGE) ; PRIVE.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : en-tête ⑤.
    [rend: 1]
    ⑥ TRAITEMENT — « envoyer » : 3 arguments ; « recevoir » : au moins 3 ; « --depuis=<dépôt> » facultatif pour
      recevoir (les épreuves) ; « --branche=<nom> » facultatif pour la ligne « À REJOUER » ; sinon l'usage, code 2.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui du mode.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    racine = os.path.abspath(os.environ.get("PRIVE") or os.getcwd())
    options = [a for a in argv[1:] if a.startswith("--")]
    a = [x for x in argv[1:] if not x.startswith("--")]
    depuis, branche = "origin", None
    for o in options:
        if o.startswith("--depuis=") and a[:1] == ["recevoir"]:
            depuis = o[len("--depuis="):]
        elif o.startswith("--branche=") and a[:1] == ["recevoir"]:
            branche = o[len("--branche="):]
        else:
            a = []
    if len(a) == 4 and a[0] == "envoyer":
        return envoyer(racine, a[1], a[2], a[3])
    if len(a) >= 4 and a[0] == "recevoir" and all(p.isascii() and p.isdigit() for p in a[3:]):
        return recevoir(racine, os.path.abspath(a[1]), a[2], a[3:], branche, depuis)
    print(__doc__.split("① RÔLE")[0])
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
