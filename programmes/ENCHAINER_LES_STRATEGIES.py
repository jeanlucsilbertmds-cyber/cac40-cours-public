#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ENCHAINER_LES_STRATEGIES.py — LE SÉQUENCEUR. Mer 23-12-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. Ce programme fait avancer, à chaque appel, la première stratégie non finie d'une FILE écrite au dépôt :
la vérifier, l'envoyer sur GitHub, attendre ses morceaux, les rassembler, juger, ranger au carnet, écrire le verdict,
puis passer à la suivante. Il sert à ce que l'enchaînement ne repose plus sur la mémoire du Chat (A-1494 ; question de
Jean-Luc du 23-12-2026 à 18h19 : « Comment tu sais que tu vas pas oublier […] ? »).
Il ne joue, ne juge et ne range rien lui-même : il lance programmes/LANCER_UNE_STRATEGIE.py (R-708). Quatre étapes, toujours
dans le même ordre : AUTORISER, ENVOYER, ATTENDRE, JUGER ; une stratégie à la fois, dans l'ordre de la file. ATTENDRE
s'observe sur GitHub et ne s'écrit pas ; UN seul suivi, le journal.

OÙ VIT L'ÉTAT : sur la branche « sequenceur » du dépôt privé, en ajout seul. FILE.csv : les demandes. JOURNAL.csv : ce qui
est arrivé. Une fois une demande AUTORISÉE, seul le journal est lu. Rien d'utile ne vit sur la machine, neuve à chaque appel.

ON NE DEVINE PAS. Trois choses seulement sont PROUVÉES : un verdict (rangé au carnet des tests), « aucune opération » (rangée
au carnet aussi, bien que le lanceur la dise en échec), un refus du verrou (calculé ici). Tout le reste est INCONNU : l'appel
s'arrête, la même étape recommence à l'appel suivant ; au troisième INCONNU de suite, LA FILE s'arrête et le dit.

USAGE
    python3 -B programmes/ENCHAINER_LES_STRATEGIES.py <clone privé> [--travail=<dossier hors dépôt>]     un passage
    … --ajouter="<stratégie>|<essai>[|<accordé par>|<action>[|<famille accordée par>|<action>[|<commentaire>]]]"
          accordé par : exactement « Jean-Luc le JJ-MM-AAAA » ; action : le numéro du BACKLOG où l'accord est écrit
    … --abandonner=<demande>    LA sortie, tant qu'il n'y a pas de verdict : la file passe à la suivante. L'accord reste valable ;
                                --ajouter ensuite une nouvelle demande, qui prendra la version du code du jour
    … --tranchee=<demande>      le refus ou le verdict est vu, ou Jean-Luc a répondu sur l'examen final : ne plus le redire

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — Une tâche planifiée, toutes les heures ; ou à la main. Éprouvé par
  tests/EPREUVES_DU_SEQUENCEUR_Mer_23-12-2026.py.
③ ENTRÉE — un clone ENTIER du dépôt privé, avec le droit de pousser ; ses réglages, donnees/REGLAGES_DU_SEQUENCEUR.csv.
④ CONDITIONS D'ENTRÉE — `controler_la_machine` ; la branche « sequenceur » créée par un premier --ajouter.
⑤ SORTIE — UNE valeur, le code : 0 la file a avancé ou attend GitHub · 2 la machine ou le dépôt ne permettent pas de
  conclure, rien n'est écrit (R-734) · 3 RIEN N'A TOURNÉ : file finie, ou autre appel en cours · 4 INCONNU, file arrêtée,
  refus du verrou, ou quelque chose à regarder. En tête, à chaque appel : `etat_lisible`.
⑥ TRAITEMENT — `passer`.
⑦ UNITÉ — minutes ; heure de Paris.
⑧ POURQUOI CETTE FORME — un choix par ligne ; l'histoire, ce qui a été écarté et quand rouvrir : BACKLOG, A-1494.
  L'état au dépôt : la machine du Chat a redémarré le 23-12-2026 vers 18h05 pendant qu'il enchaînait à la main.
  La version figée au départ : main avance plusieurs fois par jour, et le lanceur rejouerait alors les 63 morceaux.
  Quatre étapes en boucle, sans outil de planning : décision de Jean-Luc, 23-12-2026 à 21h03, « 1 » (« suite simple, avec
  l'état lisible ») ; rien à croiser, et deux suivis se contrediraient.
  Un seul bail par appel : le 20-12-2026, 63 morceaux ont été envoyés deux fois (A-1583).
  L'accord, une date et un numéro d'action : une phrase libre laissait passer « REFUSÉ par Jean-Luc le 45-13-2026 ».
  NOUVELLE ou REJEU constaté, jamais déclaré : une grille ou un signal changés sous le même essai passaient pour un rejeu.
  La fiche complète exigée : sans elle, « aucune retenue » n'apprend rien à Jean-Luc (A-787).
  Aucune cause devinée : le lanceur rend 1 pour une panne comme pour un refus, et un lanceur tué rend -9.
  Aucun report, aucune reprise à la main : ces états se contredisaient, et l'un n'avait pas de sortie.
  L'examen final jamais ouvert (R-505) : `--depot=` n'est jamais passé.
⑨ CE QUI CLOCHE — ① Une stratégie cassée peut immobiliser la file une nuit : c'est le prix de « on ne devine pas ». ② Un
  appel coupé bloque la file jusqu'à la fin de son bail (bail_min) ; un appel coupé n'est pas compté comme un INCONNU. ③ Coupé
  entre le rangement au carnet et l'écriture du journal, le jugement est refait et le carnet porte deux lignes, la seconde avec
  sa raison. ④ Dès qu'une étape a déjà été tentée, une raison de rejeu est passée au lanceur : son refus « déjà jouée » ne
  protège plus ; seuls le verrou et le bail protègent d'un double jeu. ⑤ La place GitHub se choisit dans le relais public
  (A-1616), pas ici. ⑥ La fin prévue est la médiane des attentes déjà finies au journal, vues à l'heure près de l'appel qui
  les constate. ⑦ « A changé sur main » (`version_du_code`) ne regarde que
  les fichiers du calcul de départ, textes explicatifs compris. ⑧ Le verrou
  vérifie qu'un accord daté renvoie à une action qui existe, pas que Jean-Luc l'a prononcé. ⑨ Le lanceur n'a pas de borne ici :
  ses propres bornes valent ; un jugement trop long est dit par l'appel suivant.
⑩ EFFET — Pousse la branche « sequenceur » ; ceux du lanceur ; écrit puis efface <travail>/<demande>.
⑪ TERMINAISON — Un appel finit quand la file attend GitHub, est finie ou arrêtée, ou au premier INCONNU. [sort: oui — code]
"""
import argparse
import contextlib
import csv
import datetime
import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import uuid

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import LANCER_UNE_STRATEGIE as L  # noqa: E402  la validation des réglages, les noms de la branche de jeu (R-708)
import TENIR_LE_CARNET_DES_RESULTATS as K  # noqa: E402  git borné et masqué, tables, index du carnet (R-708)

REGLAGES = os.path.join(os.path.dirname(ICI), "donnees", "REGLAGES_DU_SEQUENCEUR.csv")
BRANCHE = "sequenceur"
REF, SUIVI = "refs/heads/" + BRANCHE, "refs/remotes/origin/" + BRANCHE
MAIN = "refs/remotes/origin/main"
TABLES = {"FILE.csv": ["demande", "strategie", "essai", "accorde_par", "action", "famille_accordee_par", "famille_action",
                       "commentaire"],
          "JOURNAL.csv": ["heure", "demande", "etape", "etat", "detail"]}
ETAPES = {"AUTORISER": "vérification", "ENVOYER": "envoi sur GitHub", "JUGER": "calcul sur GitHub, puis jugement"}
FAIT, REFUS, INCONNU, ABANDON = "LIVRÉ", "REFUSÉE", "INCONNU", "ABANDONNÉE"   # ce que le journal dit d'une étape
ATTEND, TRANCHE, PRIS, RENDU = "ATTEND", "TRANCHÉ", "BAIL PRIS", "BAIL RENDU"   # ATTEND ne s'écrit pas
RENOUVELER_S = 300   # secondes entre deux renouvellements du bail (bail_min aux réglages)
PAS_S = 2   # secondes entre deux lectures de l'état du lanceur
SILENCE_DU_DEPART = 15   # minutes après l'envoi : GitHub n'a peut-être pas encore créé le passage (⑨ de T.passages_vivants)
NOM = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
# Le préfixe des fichiers de la fiche complète (A-787) au carnet. À LIRE AU CONTRAT (C.PREFIXE_DE_LA_FICHE) dès que
# travail-fiche-complete est réunie à cette branche ; d'ici là, recopié.
FICHE = getattr(L.C, "PREFIXE_DE_LA_FICHE", "FICHE_")


class BailTenu(BaseException):
    """Le bail est à un autre appel : celui-ci s'arrête sans rien écrire. ①–⑪ : levée par `tenir` et `noter` ;
    BaseException, pour qu'aucune étape ne la prenne pour son échec. [sort: non]"""


def maintenant():
    """L'heure de Paris. [rend: 1] ①–⑪ : outil ; les épreuves la remplacent. [sort: non]"""
    return datetime.datetime.now(K.PARIS)


def depuis(texte):
    """Les minutes écoulées depuis une heure du journal. [rend: 1] ①–⑪ : outil. [sort: non]"""
    return (maintenant() - datetime.datetime.fromisoformat(texte)).total_seconds() / 60


def insister(faire, *args):
    """Refait une lecture ratée avant de conclure. [rend: 1]

    ① qu'un seul raté du réseau ne tue rien · ② toute lecture de GitHub ou du dépôt distant · ③ `faire` : une fonction qui ne
    fait que LIRE ; ses arguments · ④ — · ⑤ UNE valeur : la sienne · ⑥ trois essais, un peu plus espacés à chaque fois ; le
    dernier échec remonte · ⑦ — · ⑧ relecture du 23-12-2026 : une lecture ratée tuait un jugement de plusieurs minutes · ⑨ — ·
    ⑩ ceux de `faire` · ⑪ trois fois celle de `faire`. [sort: non]"""
    for essai in range(3):
        try:
            return faire(*args)
        except Exception:  # noqa: BLE001 — quelle qu'elle soit, la troisième remonte
            if essai == 2:
                raise
            time.sleep(K.ATTENTE_ENTRE_POUSSEES * (essai + 1))


def lire_la_branche(depot):
    """Rend (sommet, file, journal) lus au dépôt distant. [rend: 3]

    ① l'état réel, le même pour toute machine · ② `ecrire`, `passer`, `main` · ③ `depot` : le clone privé · ④ origin répond ·
    ⑤ TROIS valeurs ; branche absente : « », [], [] · ⑥ ls-remote, fetch SANS forçage (une branche réécrite fait échouer),
    git show · ⑦ — · ⑧ R-734 : dépôt injoignable → V.Impossible, jamais « file vide » · ⑨ — · ⑩ met à jour la référence
    suivie · ⑪ bornée par K.DELAI_DU_RESEAU ; rend ou lève. [sort: non]"""
    def lue():
        """Rapporte la branche ; rend 0, ou 2 si elle n'existe pas ; lève sinon. [rend: 1] ①–⑪ : lit. [sort: non]"""
        code, _s, err = K.REGISTRE.lancer_git(depot, ["ls-remote", "--exit-code", "origin", REF], delai=K.DELAI_DU_RESEAU)
        if code not in (0, 2):
            raise L.V.Impossible("branche %s illisible (code %d) : %s" % (BRANCHE, code, K.masquer(err.strip())[:200]))
        if code == 0:
            K.git(depot, "fetch", "--quiet", "--no-tags", "origin", "%s:%s" % (REF, SUIVI), delai=K.DELAI_DU_RESEAU)
        return code
    if insister(lue) == 2:
        return "", [], []
    haut = K.git(depot, "rev-parse", SUIVI).decode().strip()
    return (haut,) + tuple(K.lire_table(K.git(depot, "show", "%s:%s" % (haut, n)), c, n) for n, c in TABLES.items())


def lire_les_reglages():
    """Rend {clé : valeur} des réglages. [rend: 1] ①–⑪ : REGLAGES, en-tête exact ; lève s'il manque. [sort: non]"""
    with open(REGLAGES, "rb") as fh:
        return {l["cle"]: l["valeur"] for l in K.lire_table(fh.read(), ["cle", "valeur", "statut", "source"], REGLAGES)}


def ecrire(depot, composer):
    """Ajoute des lignes à la file et au journal, d'une poussée sans forçage. [rend: 1]

    ① la SEULE écriture de l'état · ② `tenir`, `noter`, `geste` · ③ `composer(file, journal)` → (lignes de file, lignes de
    journal), rappelée sur l'état RELU à chaque essai ; elle peut lever pour renoncer · ④ — · ⑤ UNE valeur :
    les lignes écrites · ⑥ lire, composer, un commit, pousser ; refusé → recommencer, cinq fois ; une poussée coupée mais
    arrivée est reconnue à ses lignes (chacune porte l'heure et l'appel) · ⑦ — · ⑧ deux appels ne peuvent pas prendre le bail
    ensemble : la seconde poussée est refusée, et la relecture la fait renoncer · ⑨ — · ⑩ pousse la branche · ⑪ rend, ou
    lève V.Impossible. [sort: non]"""
    voulues = None
    for essai in range(5):
        time.sleep(K.ATTENTE_ENTRE_POUSSEES * essai)
        haut, file, journal = lire_la_branche(depot)
        if voulues and all(l in file + journal for l in voulues):
            return voulues
        f, j = composer(file, journal)
        voulues = f + j
        arbre = ""
        for (nom, champs), lignes in zip(TABLES.items(), (file + f, journal + j)):
            objet = K.git(depot, "hash-object", "-w", "--stdin", entree=K.ecrire_table(lignes, champs)).decode().strip()
            arbre += "100644 blob %s\t%s\n" % (objet, nom)
        commit = K.git(depot, "-c", "user.name=séquenceur", "-c", "user.email=sequenceur@simulation", "commit-tree",
                       K.git(depot, "mktree", entree=arbre.encode()).decode().strip(), *(["-p", haut] if haut else []), "-m",
                       "Séquenceur : " + " · ".join("%s %s %s" % (l["demande"], l.get("etape", "ajoutée"), l.get("etat", ""))
                                                    for l in voulues)).decode().strip()
        code, _s, err = K.REGISTRE.lancer_git(depot, ["push", "--quiet", "origin", "%s:%s" % (commit, REF)],
                                              delai=K.DELAI_DU_RESEAU)
        if code == 0:
            return voulues
    raise L.V.Impossible("branche %s : poussée refusée cinq fois : %s" % (BRANCHE, K.masquer(err.strip())[:200]))


def ligne(demande, etape, etat, detail):
    """Rend une ligne du journal. [rend: 1] ①–⑪ : `detail` est un dictionnaire, écrit en JSON ; heure de Paris. [sort: non]"""
    return {"heure": maintenant().isoformat(timespec="seconds"), "demande": demande, "etape": etape, "etat": etat,
            "detail": json.dumps(detail, ensure_ascii=False, sort_keys=True)}


def bail_de(journal):
    """Rend le bail en cours ({appel, jusqu_a, depuis, demande, etape}), ou None s'il est rendu. [rend: 1]
    ①–⑪ : la dernière ligne de bail du journal, périmée ou non. [sort: non]"""
    l = next((l for l in reversed(journal) if l["etat"] in (PRIS, RENDU)), None)
    return dict(json.loads(l["detail"]), demande=l["demande"], etape=l["etape"]) if l and l["etat"] == PRIS else None


def tenir(depot, appel, demande, etape, nouveau=False):
    """Prend le bail, ou le renouvelle ; lève BailTenu s'il est à un autre appel. [rend: rien]

    ① un seul appel agit · ② `passer` (avant toute étape), `avancer` (à chaque étape), `lancer_la_commande` (pendant qu'elle
    tourne) · ③ `appel` : l'identifiant de cet appel ; `demande`, `etape` : ce qu'il fait, écrit dans la ligne ; `nouveau` : vrai
    à la prise · ④ — · ⑤ — · ⑥ à la prise : libre ou périmé → pris ; au renouvellement : il doit être encore le nôtre · ⑦ minutes ·
    ⑧ exigence de reprise : jamais deux lancements, jamais deux bases pour une stratégie · ⑨ ⑨ ① de l'en-tête · ⑩ pousse ·
    ⑪ rend ou lève. [sort: non]"""
    duree = float(lire_les_reglages()["bail_min"])

    def composer(_file, journal):
        """Compose la ligne du bail. [rend: 2] ①–⑪ : voir `ecrire`. [sort: non]"""
        b = bail_de(journal)
        if (b and b["appel"] != appel and depuis(b["jusqu_a"]) < 0) if nouveau else (not b or b["appel"] != appel):
            raise BailTenu
        meme = b and (b["appel"], b["demande"], b["etape"]) == (appel, demande, etape)
        return [], [ligne(demande, etape, PRIS, {
            "appel": appel, "depuis": b["depuis"] if meme else maintenant().isoformat(timespec="seconds"),
            "jusqu_a": (maintenant() + datetime.timedelta(minutes=duree)).isoformat(timespec="seconds")})]
    ecrire(depot, composer)


def noter(depot, appel, l):
    """Écrit une ligne au journal, si le bail est encore le nôtre. [rend: rien] ①–⑪ : sinon BailTenu, rien n'est écrit : un autre
    appel a pu refaire l'étape. [sort: non]"""
    def composer(_file, journal):
        """Compose, ou renonce. [rend: 2] ①–⑪ : voir `ecrire`. [sort: non]"""
        if (bail_de(journal) or {}).get("appel") != appel:
            raise BailTenu
        return [], [l]
    ecrire(depot, composer)


def siennes(demande, journal):
    """Rend les lignes d'une demande, sans les baux ni « TRANCHÉ ». [rend: 1] ①–⑪ : lit. [sort: non]"""
    return [l for l in journal if l["demande"] == demande and l["etat"] not in (PRIS, RENDU, TRANCHE)]


def close(lignes):
    """Vrai si une demande est finie : refusée, abandonnée ou jugée. [rend: 1] ①–⑪ : lit la dernière ligne. [sort: non]"""
    return bool(lignes) and (lignes[-1]["etat"] in (REFUS, ABANDON) or (lignes[-1]["etape"], lignes[-1]["etat"]) == ("JUGER", FAIT))


def inconnus(lignes):
    """Rend le nombre d'INCONNU de suite, à la fin. [rend: 1] ①–⑪ : une étape LIVRÉE le remet à zéro. [sort: non]"""
    n = 0
    while n < len(lignes) and lignes[-1 - n]["etat"] == INCONNU:
        n += 1
    return n


def controler_la_machine(depot, travail, reglages):
    """Lève si cette machine ne peut pas travailler. [rend: rien]

    ① LA MACHINE N'EST PAS LA STRATÉGIE : une panne d'ici ne s'écrit contre aucune · ② `passer`, UNE fois, avant tout · ③ les
    dossiers, les réglages · ④ — · ⑤ — · ⑥ clone entier ; place libre ; gh autorisé et circuits lisibles
    (T.passages_vivants) ; le dépôt répond · ⑦ Go · ⑧ relecture du 23-12-2026 : un clone superficiel arrêtait toute la file ·
    ⑨ le droit de pousser ne se voit qu'à la prise du bail · ⑩ lit GitHub · ⑪ lève V.Impossible, ReleveImpossible ou OSError.
    [sort: non]"""
    if K.git(depot, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise L.V.Impossible("clone superficiel : lancer « git fetch --unshallow » dans %s" % depot)
    os.makedirs(travail, exist_ok=True)
    if shutil.disk_usage(travail).free < float(reglages["place_libre_go"]) * 1e9:
        raise L.V.Impossible("moins de %s Go libres dans %s" % (reglages["place_libre_go"], travail))
    insister(lambda: K.git(depot, "fetch", "--quiet", "--no-tags", "origin", "+refs/heads/main:" + MAIN, delai=L.DELAI_GIT))
    insister(L.T.passages_vivants, depot, [BRANCHE])


# ——— Les étapes : chacune reçoit `p` (la demande, ce que les étapes faites ont écrit) et rend son état et son détail ———

def accord(par, action, backlog):
    """Contrôle un accord ; rend (son texte, le motif de refus). [rend: 2]

    ① un accord est un renvoi vérifié, pas une phrase · ② `autoriser`, pour le rejeu et pour la famille · ③ `par` : « Jean-Luc le
    JJ-MM-AAAA » ; `action` : « A-1624 » ; `backlog` : le texte de main au départ · ④ — · ⑤ DEUX valeurs ; vides si rien n'est
    donné · ⑥ la forme (DECLINER.VALIDATION, R-708), une date qui existe et n'est pas future, une ligne du BACKLOG à ce
    numéro · ⑦ — · ⑧ relecture du 23-12-2026 : « REFUSÉ par Jean-Luc le 45-13-2026 » passait · ⑨ ⑨ ⑦ de l'en-tête · ⑩ — ·
    ⑪ rend la main. [sort: non]"""
    if not par and not action:
        return "", ""
    try:
        jour = datetime.datetime.strptime(par, "Jean-Luc le %d-%m-%Y").date()
    except ValueError:
        jour = None
    if not jour or jour > maintenant().date() or not L.DECLINER.VALIDATION.fullmatch(par):
        return "", "« %s » n'est pas « Jean-Luc le JJ-MM-AAAA » à une date réelle et passée" % par
    if not re.fullmatch(r"A-\d+", action) or "\n| %s |" % action not in "\n" + backlog:
        return "", "« %s » n'est pas une action du BACKLOG de main" % action
    return "%s, %s" % (par, action), ""


def autoriser(p):
    """LE VERROU : dit si la stratégie peut partir, et fixe tout ce que la suite lira. [rend: 2]

    ① refuser ce que Jean-Luc n'a pas validé · ② `avancer` · ③ `p` · ④ main rapporté par `controler_la_machine` · ⑤ DEUX
    valeurs : l'état ; le détail (strategie, essai, accord, famille, base, nature), ou les motifs du refus · ⑥ sur main : la fiche est au
    registre ; ses réglages sont validés par Jean-Luc (L.reglages_non_valides) ; les accords donnés sont bons et n'ont pas servi :
    un accord sert quand le carnet porte un résultat NEUF de la demande qui l'a présenté, à sa version du code (ceux d'avant elle
    sont notés dans « deja_au_carnet ») ; sinon il reste entier.
    REJEU : un lancement rangé au carnet avait la même fiche, les mêmes réglages et le même code de signal ; il exige un accord. Sinon NOUVELLE : elle exige qu'une fiche complète ait déjà été rangée au carnet par un commit ancêtre de
    cette version · ⑦ — · ⑧ A-1494, A-787 ; la nature se constate, elle ne se déclare pas ; une grille ou un signal changés sous
    le même essai font une stratégie nouvelle · ⑨ une fiche ajoutée après coup à un vieux lancement ouvre aussi la porte ; JUGER exige
    alors la fiche de la stratégie elle-même · ⑩ — · ⑪ rend, ou lève. [sort: non]"""
    depot, sid, essai = p["depot"], p["strategie"], p["essai"]
    base = K.git(depot, "rev-parse", MAIN).decode().strip()

    def au_commit(commit, chemin):
        """Rend le texte d'un fichier à un commit, « » s'il n'y est pas. [rend: 1] ①–⑪ : git show. [sort: non]"""
        code, sortie, _err = K.REGISTRE.lancer_git(depot, ["show", "%s:%s" % (commit, chemin)])
        return sortie.decode("utf-8-sig") if code == 0 else ""

    def definition(commit):
        """Rend ce qui fait la stratégie à un commit : (fiche au registre, tableau des réglages, {module de signal : empreinte de
        son code}). [rend: 1] ①–⑪ : le module de la fiche et ceux de signal qu'il nomme ; textes explicatifs ignorés. [sort: non]"""
        fiche = [l for l in csv.DictReader(io.StringIO(au_commit(commit, L.C.REGISTRE_DES_STRATEGIES))) if l["id"] == sid]
        modules, a_lire = {}, [fiche[-1]["module_signal"]] if fiche else []
        while a_lire:
            m = a_lire.pop()
            if m not in modules:
                texte = au_commit(commit, m)
                modules[m] = K.LIRE_LE_CODE.empreinte_du_code(texte)
                a_lire += ["programmes/%s.py" % n for n in re.findall(r"\bMODULE_SIGNAL_\w+", texte)]
        return fiche, au_commit(commit, L.TABLEAU_VALIDE % (sid, essai)), modules
    fiche, reglages, _modules = ici = definition(base)
    motifs = [] if fiche else ["absente du registre des stratégies de main"]
    with tempfile.NamedTemporaryFile("w", suffix=".csv", encoding="utf-8") as fh:
        fh.write(reglages)
        fh.flush()
        motifs += L.reglages_non_valides(fh.name) if reglages else ["aucun tableau %s sur main" % (L.TABLEAU_VALIDE % (sid, essai))]
    backlog = au_commit(base, "BACKLOG_DECISIONS.md")
    accorde, refus = accord(p["accorde_par"], p["action"], backlog)
    famille, refus_2 = accord(p["famille_accordee_par"], p["famille_action"], backlog)
    motifs += [m for m in (refus, refus_2) if m]
    haut = insister(K.sommet, depot)
    index = [l for l in K.index_au_commit(depot, haut) if l["resultat"] != L.C.CARNET_ABANDONNE]
    du_meme = [l for l in index if (l["strategie"], l["essai"]) == (sid, essai)]
    for l in lire_la_branche(depot)[2]:
        d = json.loads(l["detail"]) if (l["etape"], l["etat"]) == ("AUTORISER", FAIT) and l["demande"] != p["demande"] else {}
        servi = {d.get("accord"), d.get("famille")} & {accorde, famille} - {""}
        if servi and (d["strategie"], d["essai"]) == (sid, essai) and any(
                x["commit_du_code"] == d["base"] and x["id_lancement"] not in d["deja_au_carnet"] for x in du_meme):
            motifs.append("l'accord « %s » a servi : %s a un résultat au carnet" % (servi.pop(), l["demande"]))
    rejeu = any(definition(l["commit_du_code"]) == ici for l in du_meme)
    if rejeu and not accorde:
        motifs.append("déjà au carnet avec la même fiche, les mêmes réglages et le même signal : un rejeu exige un accord daté et "
                      "son action")
    if not rejeu and not any(K.REGISTRE.lancer_git(depot, ["merge-base", "--is-ancestor", l["commit_du_code"], base])[0] == 0
                             for l in index if l["id_lancement"] in avec_fiche(depot, haut)):
        motifs.append("stratégie NOUVELLE, et le circuit n'a encore produit aucune fiche complète (A-787)")
    if motifs:
        return REFUS, {"message": " · ".join(motifs)}
    return FAIT, {"strategie": sid, "essai": essai, "accord": accorde, "famille": famille, "base": base,
            "nature": "REJEU" if rejeu else "NOUVELLE", "deja_au_carnet": [l["id_lancement"] for l in du_meme]}


def avec_fiche(depot, haut):
    """Rend les lancements du carnet qui ont leur fiche complète. [rend: 1] ①–⑪ : constatée par ses fichiers, jamais par un mot
    du code ; `haut` : le sommet du carnet. [sort: non]"""
    noms = K.git(depot, "ls-tree", "-r", "--name-only", haut).decode().splitlines()
    return {n.split("/")[0] for n in noms if n.count("/") == 1 and n.split("/")[1].startswith(FICHE)}


def geler(depot, base, dossier):
    """Fabrique le clone figé et la copie de travail à la version `base`. [rend: 2]

    ① que main n'avance pas pour cette stratégie · ② `lancer_la_commande` · ③ `depot`, `base` : 40 caractères, `dossier` :
    absent · ④ `depot` entier, qui connaît `base` · ⑤ DEUX valeurs : clone, copie (sans .git, A-861) · ⑥ un dépôt neuf qui
    emprunte les objets de `depot`, la même adresse, les mêmes identifiants ; « origin/main » posé sur `base`, et ABSENT de ce
    que « git fetch » rapporte ; copie par git archive · ⑦ — · ⑧ LANCER.poser_la_branche_de_jeu compare la base des morceaux
    à « origin/main » : figé, il reprend ; sinon il rejouerait les 63 morceaux · ⑨ le clone cesse de valoir si `depot` est
    effacé · ⑩ écrit environ 1,6 Go · ⑪ rend, ou lève. [sort: non]"""
    clone, copie = os.path.join(dossier, "clone"), os.path.join(dossier, "copie")
    os.makedirs(clone)
    os.makedirs(copie)
    K.git(clone, "init", "--quiet")
    objets = os.path.join(depot, K.git(depot, "rev-parse", "--git-path", "objects").decode().strip())
    with open(os.path.join(clone, ".git", "objects", "info", "alternates"), "w", encoding="utf-8") as fh:
        fh.write(os.path.realpath(objets) + "\n")
    for reglage in K.git(depot, "config", "--local", "--null", "--list").decode().split("\0"):
        cle, _, valeur = reglage.partition("\n")
        if cle == "remote.origin.url" or cle.split(".")[0] in ("user", "http", "credential", "url"):
            K.git(clone, "config", "--add", cle, valeur)
    K.git(clone, "config", "remote.origin.fetch", "+refs/heads/travail-*:refs/remotes/origin/travail-*")
    K.git(clone, "update-ref", MAIN, base)
    K.git(clone, "checkout", "--quiet", "--detach", base)
    archive = os.path.join(dossier, "copie.tar")
    K.git(clone, "archive", "--output=" + archive, base)
    subprocess.run(["tar", "-xf", archive, "-C", copie], check=True, timeout=L.DELAI_GIT)
    os.remove(archive)
    return clone, copie


def lancer_la_commande(p):
    """Lance LANCER_UNE_STRATEGIE.py dans une copie figée, et l'arrête dès qu'il ne fait plus qu'attendre GitHub. [rend: 3]

    ① le seul geste sur une stratégie · ② `travailler` · ③ `p` · ④ AUTORISER fait · ⑤ TROIS valeurs : le code, ou None si arrêté pendant
    l'attente ; l'état du lanceur ; la fin de sa sortie · ⑥ `geler` ; la commande ; toutes les deux
    secondes, son fichier d'état : « EN COURS » et une de L.PHRASES_D_ATTENTE → tout est envoyé, on l'arrête ; le bail est
    renouvelé toutes les RENOUVELER_S ; perdu → le lanceur est tué ; impossible à renouveler → on continue, `noter`
    revérifie avant d'écrire ; le dossier est effacé dans tous les cas · ⑦ secondes ·
    ⑧ le lanceur attendrait des heures dans une machine qui peut disparaître ; arrêté là, rien n'est en vol de son côté et la
    même commande reprend (A-1583) · ⑨ ⑨ ⑧ de l'en-tête · ⑩ ceux du lanceur · ⑪ celle du lanceur. [sort: non]"""
    dossier = os.path.join(p["travail"], p["demande"])
    shutil.rmtree(dossier, ignore_errors=True)
    os.makedirs(dossier)
    try:
        clone, copie = geler(p["depot"], p["base"], dossier)
        commande = [sys.executable, "-B", os.path.join(clone, "programmes", "LANCER_UNE_STRATEGIE.py"), copie, p["strategie"],
                    p["essai"], L.SUR_GITHUB + clone]
        commande += [L.DECLARER + p["famille"]] if p["famille"] else []
        # une étape déjà tentée dit au carnet que c'est une reprise : coupée après le rangement, elle serait refusée « déjà jouée »
        rejeu = p["accord"] or ("reprise du séquenceur %s, mêmes morceaux" % p["demande"] if p["deja_tente"] else "")
        commande += [L.REJEU + rejeu] if rejeu else []
        chaine, journal = L.V.dossier(copie, p["strategie"], p["essai"]), os.path.join(dossier, "sortie.txt")
        etat, code, renouvele = {}, None, time.monotonic()
        with open(journal, "w", encoding="utf-8") as fh:
            lance = subprocess.Popen(commande, stdin=subprocess.DEVNULL, stdout=fh, stderr=subprocess.STDOUT,
                                     start_new_session=True, env=K.REGISTRE.environnement_sans_lieu())
        try:
            while True:
                code = lance.poll()
                if os.path.exists(os.path.join(chaine, L.ETAT)):
                    with open(os.path.join(chaine, L.ETAT), encoding="utf-8") as fh:
                        etat = json.load(fh)
                if code is not None or (etat.get("statut") == "EN COURS"
                                        and any(m in etat.get("message", "") for m in L.PHRASES_D_ATTENTE)):
                    break
                if time.monotonic() - renouvele > RENOUVELER_S:
                    try:
                        tenir(p["depot"], p["appel"], p["demande"], p["etape"])
                    except L.V.Impossible:
                        pass
                    renouvele = time.monotonic()
                time.sleep(PAS_S)
        finally:
            if lance.poll() is None:
                os.killpg(lance.pid, signal.SIGKILL)
                lance.wait()
        with open(journal, encoding="utf-8", errors="replace") as fh:
            sortie = K.masquer(" ".join(fh.read().split())[-300:])
        return code, etat, sortie
    finally:
        shutil.rmtree(dossier, ignore_errors=True)


def version_du_code(depot, base, fichiers):
    """Dit de quel commit de main vient un verdict, sa date, et si le calcul a changé sur main depuis. [rend: 1]

    ① que Jean-Luc sache sur quel code il décide · ② `etat_lisible`, pour chaque verdict affiché · ③ `base` : 40 caractères ;
    `fichiers` : le code de calcul, ses données et les cours · ④ main rapporté par `controler_la_machine` · ⑤ UNE valeur : une
    phrase · ⑥ les fichiers qui diffèrent entre les deux commits · ⑦ — · ⑧ la version est figée au départ : on AFFICHE, on ne
    refuse pas (superviseur R-759 du 23-12-2026) · ⑨ ⑨ ⑦ de l'en-tête · ⑩ — · ⑪ rend, ou lève. [sort: non]"""
    date = datetime.datetime.fromisoformat(K.git(depot, "show", "-s", "--format=%cI", base).decode().strip())
    texte = "version du code : %s du %s" % (base[:9], date.astimezone(K.PARIS).strftime("%d-%m-%Y %Hh%M"))
    if not fichiers:
        return texte + " ; fichiers du calcul INCONNUS, comparaison avec main impossible"
    changes = [c for c in K.git(depot, "diff", "--name-only", "-z", "--no-renames", base, MAIN, "--", *fichiers).decode().split("\0") if c]
    return texte + (" ; depuis, sur main, %d fichier(s) du calcul ou des cours ONT CHANGÉ : %s" % (
        len(changes), ", ".join(changes[:5])) if changes else " ; depuis, ni le calcul ni les cours n'ont changé sur main")


def travailler(p):
    """Les étapes ENVOYER et JUGER sont la MÊME commande : elle envoie ce qui manque, ou rassemble, range et juge. [rend: 2]

    ① le geste, et ce qui en est PROUVÉ · ② `avancer` (ENVOYER), `juger` · ③ `p` · ④ — · ⑤ DEUX valeurs : l'état ; le détail · ⑥
    arrêtée pendant l'attente → LIVRÉ : tout est parti, avec la branche de jeu, sa pointe et le nombre de morceaux ; sinon, le
    lancement est-il AU CARNET ? « aucune opération » → verdict ; juge fini (« examen_final » dans l'état du lanceur) → verdict,
    si la fiche complète est rangée ou si c'est un rejeu ; tout le reste → INCONNU, quel que soit le code · ⑦ — · ⑧ le lanceur
    rend 1 pour une panne comme pour un refus, -9 s'il est tué, et dit « ÉCHEC » pour « aucune opération » · ⑨ — · ⑩ ceux du
    lanceur · ⑪ celle du lanceur. [sort: non]"""
    code, etat, sortie = lancer_la_commande(p)
    jeu = etat.get("branche_de_jeu", {})
    parti = {"branche": jeu["branche"], "pointe": jeu["pointe"], "morceaux": etat["tranches"]} if jeu else {}
    if code is None:
        return FAIT, parti
    carnet, haut = etat.get("carnet", {}), insister(K.sommet, p["depot"])
    rangee = next((l for l in K.index_au_commit(p["depot"], haut) if l["id_lancement"] == carnet.get("id_lancement")), None)
    vide = rangee and rangee["resultat"] == L.C.RESULTAT_AUCUNE_OPERATION
    fiche = bool(rangee) and rangee["id_lancement"] in avec_fiche(p["depot"], haut)
    message = str(etat.get("message") or sortie or "le lanceur n'a rien écrit")[:500]
    if not rangee or not (vide or "examen_final" in etat) or not (fiche or p["nature"] == "REJEU"):
        return INCONNU, dict(parti, message="code %s — %s%s" % (code, message, " — FICHE ABSENTE" if rangee and not fiche else ""))
    vues = carnet.get("empreintes", {})
    fichiers = [f for nature, f, _e in vues.get("detail", []) if nature != "lecture"]
    return FAIT, {"retenues": int(rangee["retenues_par_le_tri"] or 0), "carnet": rangee["id_lancement"], "fiche": fiche,
                  "resultat": "aucune opération" if vide else "", "fichiers": fichiers + [vues["cours_joues"]] if fichiers else []}


def juger(p):
    """Les étapes ATTENDRE puis JUGER. [rend: 2]

    ① le verdict, quand GitHub a fini · ② `avancer` · ③ `p` · ④ ENVOYER fait · ⑤ DEUX valeurs : l'état, ou ATTEND ; le détail ·
    ⑥ les passages vivants, PUIS les résultats sur la pointe, un morceau compté UNE fois même joué par plusieurs passages ; tous
    verts → `travailler`, même si un passage vit encore : il ne porte que des doublons, et le lanceur ne l'attend plus ; sinon,
    passage vivant ou dernier geste de moins de SILENCE_DU_DEPART → ATTEND ; sinon `travailler`, qui RENVOIE ce qui manque :
    c'est un INCONNU, et le troisième de suite arrête la file · ⑦ minutes · ⑧ 23-12-2026 : des morceaux renvoyés sur « -b2- »
    et « -b3- » pendant que les originaux tournaient · ⑨ des morceaux manquants attendent la fin de tout passage vivant, doublons
    compris · ⑩ fetch des résultats ; ceux de `travailler` · ⑪ celle de `travailler`. [sort: non]"""
    codes = L.T.famille(p["depot"], L.FAMILLE_GENERIQUE)[2][:p["morceaux"]]
    jumelles = insister(L.branches_supplementaires_existantes, p["depot"], p["branche"], p["pointe"], p["strategie"], p["essai"])
    vivants = insister(L.T.passages_vivants, p["depot"], [p["branche"]] + jumelles)
    resultats = insister(L.T.resultats_de_la_pointe, p["depot"], L.FAMILLE_GENERIQUE, codes, p["pointe"])
    verts = {c for _p, c, s in resultats if s == 0}
    attente = {"attente_min": round(depuis(p["envoye_le"])),
               "message": "%d morceaux finis sur %d, %d série(s) en cours" % (len(verts), len(codes), len(vivants))}
    if len(verts) < len(codes) and (vivants or depuis(p["dernier_geste"]) < SILENCE_DU_DEPART):
        return ATTEND, attente
    etat, detail = travailler(p)
    if etat == FAIT and "retenues" not in detail:
        return INCONNU, {"message": attente["message"] + " : ce qui manque est renvoyé"}
    return etat, dict(detail, attente_min=attente["attente_min"])


# ——— L'appel ———

def avancer(depot, travail, appel, d, journal):
    """Fait les étapes qui restent à une demande, dans l'ordre, jusqu'à ce qu'une ne soit pas LIVRÉE. [rend: 3]

    ① faire avancer UNE stratégie · ② `passer` · ③ `appel` ; `d` : sa ligne de FILE.csv ; `journal` · ④ le bail est pris ·
    ⑤ TROIS valeurs : les lignes à dire ; l'état de la dernière étape ; le détail de l'attente, ou None · ⑥ `p` : la demande, puis
    ce que les étapes faites ont écrit, qui la remplace ; par étape : bail à son nom ; elle rend son état et son détail ; une
    exception → INCONNU ; ATTEND → rien n'est écrit ; sinon la ligne va au journal · ⑦ — · ⑧ jamais de silence · ⑨ — · ⑩ ceux des
    étapes · ⑪ trois étapes au plus. [sort: non]"""
    dites, lignes = [], siennes(d["demande"], journal)
    p = dict(d, depot=depot, travail=travail, appel=appel, dernier_geste=lignes[-1]["heure"] if lignes else "",
             deja_tente=any((l["demande"], l["etape"], l["etat"]) == (d["demande"], "ENVOYER", PRIS)
                            and json.loads(l["detail"])["appel"] != appel for l in journal))
    faites = {l["etape"]: l for l in lignes if l["etat"] == FAIT}
    for l in faites.values():   # ce qui a été AUTORISÉ remplace la ligne de FILE.csv, qui a pu changer depuis
        p.update(json.loads(l["detail"]), envoye_le=l["heure"])
    for etape, faire in (("AUTORISER", autoriser), ("ENVOYER", travailler), ("JUGER", juger)):
        if etape in faites:
            continue
        tenir(depot, appel, d["demande"], etape)
        try:
            etat, detail = faire(dict(p, etape=etape))
        except Exception as e:  # noqa: BLE001 — dit, écrit au journal, jamais tu
            etat, detail = INCONNU, {"message": K.masquer("%s : %s" % (type(e).__name__, e))[:500]}
        if etat == ATTEND:
            return dites, etat, detail
        etape = "JUGER" if "retenues" in detail else etape   # l'envoi repris après une panne peut aller jusqu'au verdict
        l = ligne(d["demande"], etape, etat, detail)
        noter(depot, appel, l)
        dites.append("%s, %s : %s%s" % (d["demande"], ETAPES[etape], etat, " — " + detail["message"] if "message" in detail else ""))
        if etat != FAIT or "retenues" in detail:
            break
        p.update(detail, dernier_geste=l["heure"], envoye_le=l["heure"])
    return dites, etat, None


def etat_lisible(depot, file, journal, attente, reglages):
    """Rend l'état de la file, en mots simples, redit à CHAQUE appel. [rend: 2]

    ① que Jean-Luc voie où on en est, sur son téléphone, sans ouvrir un fichier · ② `passer` · ③ `file`, `journal` relus ;
    `attente` : le détail d'une attente vue à cet appel, ou None · ④ — · ⑤ DEUX valeurs : les lignes ; vrai si quelque chose est
    à regarder · ⑥ UN état par demande : à décider (versions retenues, jusqu'à « TRANCHÉ »), REFUSÉE (jusqu'à « TRANCHÉ » ou une
    demande plus récente), VERDICT (jusqu'à « TRANCHÉ » ou verdicts_affiches_jours), abandonnée (rien), sinon dans la file ; la
    première de la file : un autre appel y travaille, FILE ARRÊTÉE, à refaire, attend GitHub avec ses morceaux et sa fin prévue
    (médiane des attentes au journal ; aucune → « non connue »), ou à lancer · ⑦ minutes, jours · ⑧ décision de Jean-Luc du
    23-12-2026 à 21h03 ; un verdict dit une seule fois, la nuit, n'est lu par personne · ⑨ ⑨ ⑥ de l'en-tête · ⑩ — ·
    ⑪ rend la main. [sort: non]"""
    decisions, finies, restent = [], [], []
    tranchees = {l["demande"] for l in journal if l["etat"] == TRANCHE}
    for i, x in enumerate(file):
        lignes, nom = siennes(x["demande"], journal), "%s %s" % (x["strategie"], x["essai"])
        if not close(lignes):
            restent.append((x["demande"], nom, lignes))
            continue
        fin, detail = lignes[-1], json.loads(lignes[-1]["detail"])
        if x["demande"] in tranchees or fin["etat"] == ABANDON:
            continue
        if fin["etat"] == REFUS:
            if not any((y["strategie"], y["essai"]) == (x["strategie"], x["essai"]) for y in file[i + 1:]):
                finies.append("REFUSÉE PAR LE VERROU : %s — %s (demande %s)" % (nom, detail["message"], x["demande"]))
            continue
        base = json.loads(next(l for l in lignes if l["etape"] == "AUTORISER")["detail"])["base"]
        suite = "%s ; %s (demande %s)" % ("fiche complète au carnet" if detail["fiche"] else "FICHE ABSENTE",
                                          version_du_code(depot, base, detail["fichiers"]), x["demande"])
        if detail["retenues"]:
            decisions.append("DÉCISION POUR JEAN-LUC : %s a %d version(s) retenue(s) ; faut-il ouvrir l'examen final (les 30 %% jamais "
                             "vus, une seule fois) ? Le séquenceur ne l'ouvre jamais. %s" % (nom, detail["retenues"], suite))
        elif depuis(fin["heure"]) < 1440 * float(reglages["verdicts_affiches_jours"]):
            finies.append("VERDICT du %s : %s — %s ; %s" % (fin["heure"][:16].replace("T", " à "), nom,
                          detail["resultat"] or "aucune version retenue", suite))
    if not restent:
        return decisions + ["EN COURS : aucune stratégie, file finie"] + finies, False
    b, (demande, nom, lignes) = bail_de(journal), restent[0]
    n, seuil, minutes = inconnus(lignes), float(reglages["alerte_min"]), 0
    raison = "%s, sans résultat %d fois de suite — %s" % (ETAPES[lignes[-1]["etape"]], n, json.loads(lignes[-1]["detail"])["message"]) if n else ""
    if b and depuis(b["jusqu_a"]) < 0:
        minutes = depuis(b["depuis"])
        tete = "EN COURS : %s, %s, par un autre appel depuis %.1f h" % (nom, ETAPES[b["etape"]], minutes / 60)
    elif n >= int(reglages["inconnus_avant_l_arret"]):
        tete, seuil = "FILE ARRÊTÉE : %s, %s. Rien ne partira avant --abandonner=%s" % (nom, raison, demande), -1
    elif attente:
        minutes = attente["attente_min"]
        durees = sorted(d["attente_min"] for d in (json.loads(l["detail"]) for l in journal if l["etape"] == "JUGER" and l["etat"] == FAIT)
                        if "attente_min" in d)
        fin = maintenant() + datetime.timedelta(minutes=durees[len(durees) // 2] - minutes) if durees else None
        tete = "EN COURS : %s, calcul sur GitHub — %s, envoyés il y a %d min ; fin prévue : %s" % (
            nom, attente["message"], minutes, fin.strftime("vers %Hh%M") if fin else "non connue")
    else:
        tete = "EN COURS : %s, %s" % (nom, raison + " ; à refaire au prochain appel" if n else "à lancer")
    return decisions + (["À REGARDER, JEAN-LUC OU LE CHAT :"] if minutes > seuil else []) + [
        tete, "ENSUITE : " + (", ".join(nom for _d, nom, _l in restent[1:]) or "rien d'autre dans la file")] + finies, minutes > seuil


def passer(depot, travail):
    """Un appel complet du séquenceur. [rend: 2]

    ① faire avancer la file · ② `main`, les épreuves · ③ `depot`, `travail` absolus · ④ la branche existe · ⑤ DEUX valeurs : les
    lignes, l'état lisible en tête ; le code (⑤ de l'en-tête) · ⑥ `controler_la_machine` ; puis la PREMIÈRE demande non close :
    trop d'INCONNU de suite → la file est arrêtée ; le bail (pris une fois) ; `avancer` ; verdict ou refus → la suivante ; attend
    GitHub ou INCONNU → fini ; bail à un autre → n'écrire plus rien ; à la fin, bail rendu et `etat_lisible` · ⑦ — · ⑧ une
    stratégie à la fois, dans l'ordre · ⑨ — · ⑩ ceux d'`avancer` · ⑪ chaque tour clôt une demande ou s'arrête. [sort: non]"""
    dites, code, appel, attente = [], 3, uuid.uuid4().hex, None
    reglages = lire_les_reglages()
    controler_la_machine(depot, travail, reglages)

    def suivante():
        """La première demande non close et le journal, ou None si la file est finie ou arrêtée. [rend: 2] ①–⑪ : relit. [sort: non]"""
        haut, file, journal = lire_la_branche(depot)
        if not haut:
            raise L.V.Impossible("la branche « %s » n'existe pas : --ajouter la crée" % BRANCHE)
        d = next((x for x in file if not close(siennes(x["demande"], journal))), None)
        arretee = d and inconnus(siennes(d["demande"], journal)) >= int(reglages["inconnus_avant_l_arret"])
        return (None if arretee else d), journal
    pris = suivante()[0]
    try:
        if pris:
            tenir(depot, appel, pris["demande"], "AUTORISER", nouveau=True)
        while pris:
            d, journal = suivante()   # relue : l'état a pu changer avant la prise
            if not d:
                break
            neuves, etat, attente = avancer(depot, travail, appel, d, journal)
            dites += neuves
            code = 4 if code == 4 or etat in (REFUS, INCONNU) else 0
            if etat in (ATTEND, INCONNU):
                break
    except BailTenu:
        dites.append("UN AUTRE APPEL TRAVAILLE : cet appel n'écrit plus rien")
    finally:
        if pris:
            with contextlib.suppress(BailTenu):
                noter(depot, appel, ligne("", "", RENDU, {}))
    lignes, alerte = etat_lisible(depot, *lire_la_branche(depot)[1:], attente, reglages)
    return lignes + ["", "CE QUE CET APPEL A FAIT :"] + (dites or ["rien n'a tourné"]), 4 if alerte else code


def geste(depot, option, valeur):
    """Les trois gestes à la main : ajouter, abandonner, trancher. [rend: 1]

    ① écrire dans la file ou le journal sans éditer un fichier · ② `main` · ③ `option`, `valeur` (voir USAGE) · ④ — · ⑤ UNE
    valeur : une ligne à dire · ⑥ `ecrire` ; refus (ValueError) : nom mal formé, déjà en file, demande inconnue ou pas dans cet
    état, un appel en cours pour --abandonner ; un abandon après l'envoi se déclare aussi au carnet (K.abandonner) · ⑦ — · ⑧ sans
    cette déclaration, le radar du soir dirait le lancement « à vérifier » · ⑨ — · ⑩ pousse · ⑪ rend ou lève. [sort: non]"""
    if option == "--ajouter":
        m = [x.strip() for x in valeur.split("|", len(TABLES["FILE.csv"]) - 2)]
        if len(m) < 2 or not all(NOM.fullmatch(x) for x in m[:2]):
            raise ValueError("--ajouter mal formé, voir USAGE : « %s »" % valeur)
        valeur = "%s_%s_%s" % (m[0], m[1], maintenant().strftime("%Y-%m-%d_%Hh%Mm%S"))
        neuve = dict(zip(TABLES["FILE.csv"], [valeur] + m + [""] * 6))

    def composer(file, journal):
        """Compose la ligne du geste, ou le refuse. [rend: 2] ①–⑪ : voir `ecrire`. [sort: non]"""
        if option == "--ajouter":
            if any((x["strategie"], x["essai"]) == tuple(m[:2]) and not close(siennes(x["demande"], journal)) for x in file):
                raise ValueError("%s %s attend déjà dans la file" % tuple(m[:2]))
            return [neuve], []
        lignes, b = siennes(valeur, journal), bail_de(journal)
        fin = (lignes[-1]["etape"], lignes[-1]["etat"]) if lignes else ()
        if option == "--abandonner" and valeur in {x["demande"] for x in file} and fin != ("JUGER", FAIT) and ABANDON not in fin:
            if b and b["demande"] == valeur and depuis(b["jusqu_a"]) < 0:
                raise ValueError("un appel y travaille : réessayer après %s" % b["jusqu_a"][11:16])
            pointes.extend(d["pointe"] for d in (json.loads(l["detail"]) for l in lignes) if "pointe" in d)
            return [], [ligne(valeur, lignes[-1]["etape"] if lignes else "AUTORISER", ABANDON, {})]
        if option == "--tranchee" and fin and (fin[1] == REFUS or fin == ("JUGER", FAIT)):
            return [], [ligne(valeur, "JUGER", TRANCHE, {})]
        raise ValueError("%s : rien à faire pour « %s » (demande inconnue, ou pas dans cet état)" % (option, valeur))
    pointes = []
    ecrire(depot, composer)
    if not pointes:
        return "FAIT : %s %s" % (option, valeur)
    try:
        K.git(depot, "fetch", "--quiet", "--no-tags", "origin", pointes[-1], delai=L.DELAI_GIT)
        K.abandonner(depot, pointes[-1], "demande %s abandonnée au séquenceur" % valeur)
        suite = "déclaré au carnet"
    except (L.V.Impossible, ValueError) as e:
        suite = "NON déclaré au carnet : %s" % K.masquer(str(e))[:200]
    return "FAIT : %s %s ; %s" % (option, valeur, suite)


def main(argv):
    """La ligne de commande. [rend: 1]

    ① lire les options, rendre le code · ② `__main__` · ③ `argv`, voir USAGE · ④ — · ⑤ UNE valeur : ⑤ de l'en-tête · ⑥ un geste
    au plus, sinon `passer` ; tout ce qui empêche de conclure → code 2 · ⑦ — · ⑧ R-734 · ⑨ — · ⑩ affiche · ⑪ rend la main.
    [sort: non]"""
    lecteur = argparse.ArgumentParser(usage=__doc__.split("USAGE")[1].split("① RÔLE")[0], allow_abbrev=False)
    lecteur.add_argument("depot")
    lecteur.add_argument("--travail", default=os.path.join(tempfile.gettempdir(), "sequenceur_travail"))
    un_seul = lecteur.add_mutually_exclusive_group()
    for option in ("--ajouter", "--abandonner", "--tranchee"):
        un_seul.add_argument(option, dest="geste", type=lambda valeur, o=option: (o, valeur))
    a = lecteur.parse_args(argv[1:])
    print("SÉQUENCEUR — %s (Paris)" % maintenant().strftime("%d-%m-%Y %Hh%M"), flush=True)
    try:
        if a.geste:
            print(geste(os.path.abspath(a.depot), *a.geste))
            return 0
        lignes, code = passer(os.path.abspath(a.depot), os.path.abspath(a.travail))
    except Exception as e:  # noqa: BLE001 — rien n'est conclu, et c'est dit
        print("ARRÊT, rien n'est conclu (R-734) — %s : %s" % (type(e).__name__, K.masquer(str(e))))
        return 2
    print("\n".join(lignes))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
