#!/usr/bin/env python3
# verif_backlog.py — v2.3 — 24-12-2026 (Paris) — v2.2, 01-08-2026 21h19 : ajout du statut « A DECIDER » (proposition non validee par Jean-Luc) — controle du BACKLOG + ACTION CENTER
# NOM FIXE (exception a la regle d horodatage des noms) : ce script est appele par son nom
# par le Chat et par l audit de 22h (A-46). La version vit dans CET en-tete.
# v1 : doublons d'ID, trous de numerotation, renvois obscurs, tampon.
# v2 ajoute : statuts valides · CLOSE sans preuve interdit · vieillissement >14 j ·
#             coherence de la ligne SANTE · date de MAJ presente sur les statuts vivants.
# 30-09-2026 : trois elements en tete de chaque action (fonction trois_elements).
# 24-12-2026 : tout est strict (❌) pour une ligne neuve, seulement compte (⚠) pour une ancienne ; un numero porte
#             par deux lignes reste ❌ a tout age (R-757, validee par Jean-Luc le 24-12-2026 a 12h56 ; A-1652).
# 15-11-2026 (GHUB ②, F1) : cette ligne seule distingue ce programme des copies rangees dans des etudes ; code inchange.
"""Contrôle le tableau des décisions du projet, y pose un tampon horodaté, et rend
un code de sortie.

① RÔLE — Empêcher que la liste des décisions du projet dérive sans que personne
  le voie. Le fichier contrôlé, BACKLOG_DECISIONS.md, est un tableau dont chaque
  ligne porte sept cases : un identifiant de la forme `A-282`, un titre, un
  statut, un responsable, une origine, une décision et une preuve. Ce programme
  relit ce tableau, affiche ce qui ne tient pas, et réécrit en tête du fichier
  une ligne unique — le tampon — qui dit combien d'actions ont été comptées,
  comment elles se répartissent par statut, et à quelle heure la lecture a eu
  lieu. Exemple de tampon produit le 19-09-2026 sur un backlog d'épreuve de
  quatre lignes : « CONTRÔLE AUTOMATIQUE : ÉCHEC — 4 actions au tableau
  (CLOSE 1 · EN COURS 1 · À FAIRE 2) — v2.2 — 19-09-2026 22h34 (Paris) ».
② CONTEXTE D'APPEL — Deux appelants, dont un seul est automatique.
  ① programmes/audit_ecosysteme.py, maillon 16 : il lance ce programme en
  sous-processus sur une COPIE du backlog déposée dans le dossier temporaire du
  système sous le nom `_bl_audit.md`, avec une limite de 60 secondes, puis ne
  retient que le code de sortie, la dernière ligne affichée et les lignes
  d'affichage commençant par ❌ ou ⚠.
  ② Jean-Luc ou le Chat, à la main, sur le vrai fichier.
③ ENTRÉE — La ligne de commande, un seul argument : le chemin du fichier à
  contrôler. Sans argument, le programme prend `/mnt/project/BACKLOG_DECISIONS.md`.
④ CONDITIONS D'ENTRÉE — Le fichier doit exister, se lire en UTF-8, compter au
  moins trois lignes, et être accessible EN ÉCRITURE : ce programme ne fait pas
  que lire, il réécrit le fichier qu'on lui donne.
⑤ SORTIE — Un code de sortie, et rien d'autre : 0 si aucune erreur n'a été
  trouvée, 1 s'il y en a au moins une. Les avertissements ne changent pas ce
  code. Tout le reste est affiché à l'écran.
⑥ TRAITEMENT — ① lire le fichier en entier · ② relever les numéros d'action et
  signaler ceux qui manquent · ③ relever TOUTES les lignes du tableau, le bloc qui suit
  l'en-tête « | ID | », quel que soit leur nombre de cases ; un seul ❌ si ce bloc est
  coupé, et la suite est lue aussi ; ❌ pour une action écrite dans un autre tableau ; ❌ pour un numéro porté par deux lignes, à tout âge, et pour
  une ligne du tableau sans numéro lisible · ④ contrôler chaque ligne : sept cases,
  trois éléments en tête, statut connu, date du statut, preuve si elle est close ;
  un manque est ❌ pour une ligne neuve (PREMIERE_LIGNE_STRICTE et après), compté en
  ⚠ pour une ancienne · ⑤ relever les lignes vivantes sans mouvement depuis plus de
  14 jours · ⑥ comparer le nombre annoncé par la ligne SANTÉ DU PILOTAGE au nombre
  de lignes réellement trouvées · ⑦ écrire le tampon dans le fichier ·
  ⑧ afficher le verdict, l'unicité du backlog, le tampon, l'empreinte du
  fichier et une question au Chat.
⑦ UNITÉ — Les actions se comptent en LIGNES DE TABLEAU. Le vieillissement se
  compte en JOURS de calendrier, avec un seuil de 14. L'empreinte affichée est
  un nombre hexadécimal de 16 caractères. L'horodatage est en heure de Paris.
⑧ POURQUOI — Deux écrivains touchent le même fichier sans mémoire commune : le
  Chat rédige le backlog pendant une session, Jean-Luc le dépose ensuite, et
  rien ne prouve que le dépôt a pris. Le tampon donne un repère comparable :
  quand Jean-Luc colle la sortie du programme au Chat, le Chat compare le tampon
  affiché au dernier tampon qu'il a lui-même écrit ; s'ils diffèrent, le dépôt
  n'a pas pris. Ce besoin est consigné dans le code sous l'identifiant A-189,
  daté du 12-08-2026.
  Le nom de ce fichier est FIXE, sans horodatage, contrairement à la règle
  d'horodatage des noms du projet, parce que l'audit de 22h l'appelle par son
  nom (A-46) : un nom daté le rendrait introuvable le lendemain. La version vit
  donc dans le commentaire d'en-tête.
⑨ CE QUI CLOCHE —
  ① Le message final ment sur ce qui a été écrit. Quand une erreur est trouvée,
  le programme affiche « NON tamponné OK. » alors qu'il vient d'écrire le tampon
  dans le fichier. Mesuré le 19-09-2026 sur un backlog d'épreuve portant une
  ligne CLOSE sans preuve : la sortie annonce « NON tamponné OK. » et la
  deuxième ligne du fichier porte « CONTRÔLE AUTOMATIQUE : ÉCHEC — 4 actions au
  tableau ». Un lecteur qui croit le message cherche un tampon qui est déjà là.
  ② Le doublon de backlog s'affiche mais ne fait pas rougir. Avec deux fichiers
  voisins dans le même dossier, le programme affiche « ❌ DOUBLON DE BACKLOG —
  2 fichiers » et sort quand même en code 0 : mesuré le 19-09-2026. L'audit de
  22h ne juge son maillon 16 que sur ce code, et n'ajoute à son rapport que les
  lignes commençant par ⚠ : la ligne ❌ disparaît entièrement. Un pas vert sur
  un contrôle qui vient de trouver une faute est un silence.
  ③ La dernière ligne affichée n'est pas un résumé. L'audit prend la dernière
  ligne de l'affichage pour résumé du maillon 16 ; mesuré le 19-09-2026, cette
  dernière ligne est « tampon que tu as toi-même écrit. Divergence = le dépôt
  n'a pas pris. » — un morceau de phrase adressé au Chat, sans aucun chiffre. Le
  compte d'actions est trois lignes plus haut dans l'affichage.
  ④ Le chemin par défaut vise le projet monté, `/mnt/project/BACKLOG_DECISIONS.md`,
  alors que le backlog a quitté le projet pour le dépôt : la fonction
  `chemin_backlog` de programmes/audit_ecosysteme.py ne lit plus que la racine du
  dossier examiné, sans repli, depuis le 24-12-2026 (A-1652). Un lancement sans argument contrôle donc une copie qui peut être
  en retard, ou rien du tout : le 19-09-2026, `ls /mnt/project` ne trouve aucun
  dossier de ce nom.
  ⑤ La version du programme est écrite à deux endroits : dans le commentaire
  d'en-tête du fichier et dans la chaîne de caractères qui compose le tampon,
  toutes deux à « v2.3 ». Un chiffre qui existe ailleurs ne se recopie pas
  (R-708) : corriger le programme sans toucher la chaîne fait poser un tampon
  qui annonce une version périmée, et personne ne le verra.
⑩ EFFET — RÉÉCRIT le fichier passé en argument à chaque passage, que le contrôle
  réussisse ou échoue, en remplaçant la première ligne de tampon trouvée ou en
  insérant une nouvelle ligne juste après la première ligne du fichier. Aucun
  autre fichier n'est écrit. Aucun accès réseau. Le dossier du fichier est lu
  pour y chercher d'autres backlogs.
⑪ TERMINAISON — SORT DU PROGRAMME avec le code rendu par `main` : 0 si aucune
  erreur, 1 sinon. Et un de ses appels peut ne pas revenir : `main` lève une
  erreur non rattrapée sur un fichier de moins de trois lignes, mesuré le
  19-09-2026.
⑫ DÉFINITIONS
  le backlog : le fichier BACKLOG_DECISIONS.md, tableau daté des décisions et
    des actions du projet
  une action : une ligne de ce tableau, identifiée par `A-` suivi d'un nombre
  le tampon : la ligne d'horodatage posee en tete du backlog par programmes/verif_backlog.py, qui annonce elle-meme un nombre d'actions
  un statut vivant : un statut qui n'est pas terminé — À DÉCIDER, À FAIRE,
    EN COURS ou BLOQUÉE
  l'audit de 22h : programmes/audit_ecosysteme.py, lancé chaque soir, qui
    contrôle l'ensemble du système et délègue le backlog à ce programme
  le Chat : la conversation qui rédige la gouvernance du projet et dépose ses
    versions
  le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet n'en
    étant qu'une copie de lecture
  l'empreinte : le nombre SHA-256 calculé sur le contenu d'un fichier ; deux fichiers de même empreinte ont le même contenu
  le tableau des décisions : le fichier `BACKLOG_DECISIONS.md`, dont chaque ligne porte un identifiant de la forme `A-238`
"""
import re, sys, os
from datetime import datetime, date
from zoneinfo import ZoneInfo

# « DÉCIDÉ » ajouté le 24-12-2026 : CHOIX DU CHAT, non une décision de Jean-Luc ; 192 lignes l'employaient. « FAIT » et
# « PROPOSÉ » restent refusés pour une ligne neuve : « CLOSE » et « À DÉCIDER » disent déjà la même chose.
STATUTS={"À DÉCIDER","À FAIRE","EN COURS","BLOQUÉE","CLOSE","RÈGLE","FUSIONNÉE","DÉCIDÉ"}
VIVANTS={"À DÉCIDER","À FAIRE","EN COURS","BLOQUÉE"}
AUJ=datetime.now(ZoneInfo("Europe/Paris")).date()
# LE SEUIL, ÉCRIT ICI ET NULLE PART AILLEURS (l'épreuve le lit ici). Jean-Luc, 24-12-2026 à 12h56, « 1 », à « Strict à
# partir d'aujourd'hui, avertissement pour les anciennes » : à partir de ce numéro, le premier libre ce jour-là, tout
# manque d'une ligne est ❌ ; avant lui, il est compté en ⚠ (R-757, A-1652).
PREMIERE_LIGNE_STRICTE = 1655
NOMBRE_DE_CASES = 7     # l'en-tête du tableau : ID · Action · Statut·MAJ · Responsable · Origine · Déclencheur · Preuve
TROIS_ELEMENTS = ("**EN BREF** :", "**SI ON LE FAIT** :", "**SI ON NE LE FAIT PAS** :")
MOTS_PAR_ELEMENT = 80   # la consigne d'écriture de la nuit du 30-09 demandait 40 mots au plus ; 80 laisse de la marge sans laisser passer un élément enfoui


def trois_elements(texte):
    """Dit si le texte d'une action commence par ses trois éléments, dans l'ordre.

    ① RÔLE — Reconnaître une action qui porte en tête « EN BREF », « SI ON LE FAIT »
      et « SI ON NE LE FAIT PAS », pour que chacune se comprenne d'un coup d'œil.
    ② CONTEXTE D'APPEL — `main`, une fois par ligne du tableau des décisions.
    ③ ENTRÉE — `texte` : la deuxième case de la ligne, telle qu'elle est écrite.
    ④ CONDITIONS D'ENTRÉE — Aucune : un texte vide rend False.
    ⑤ SORTIE — UNE valeur : True si le texte commence par le premier élément, porte
      les deux autres juste après, dans cet ordre, chacun suivi d'une phrase non vide
      d'au plus MOTS_PAR_ELEMENT mots, la troisième fermée par « — » ; False sinon.
      [rend: 1]
    ⑥ TRAITEMENT — ① vérifier le début · ② chercher chaque élément après le
      précédent, puis le « — » après le troisième · ③ exiger, entre deux bornes, une
      phrase non vide et courte.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Jean-Luc, 29-09-2026 à 22h09 : « trouve le moyen de
      systématiquement ajouter ces trois éléments en en-tête de chaque future
      action ». Un programme le garantit, pas la mémoire (R-754). Exemple réel :
      l'action A-502 commence par « **EN BREF** : ajouter au rituel… ».
    ⑨ CE QUI CLOCHE — Il vérifie la présence et l'ordre des trois étiquettes, pas
      la justesse des phrases qui les suivent.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    t = (texte or "").strip()
    if not t.startswith(TROIS_ELEMENTS[0]):
        return False
    debuts = []
    pos = 0
    for e in TROIS_ELEMENTS:
        pos = t.find(e, pos)
        if pos < 0:
            return False
        debuts.append(pos)
        pos += len(e)
    fin_tete = t.find(" — ", pos)
    if fin_tete < 0:
        return False
    bornes = debuts[1:] + [fin_tete]
    for e, d, f in zip(TROIS_ELEMENTS, debuts, bornes):
        phrase = t[d + len(e):f].strip()
        # une phrase par élément : non vide, et courte — un élément enfoui loin dans
        # le texte d'origine laisse entre deux étiquettes un long passage
        if not any(c.isalpha() for c in phrase) or len(phrase.split()) > MOTS_PAR_ELEMENT:
            return False
    return True

def lire_une_ligne(ligne):
    """Rend le numéro et les cases d'une ligne d'action du tableau, ou rien si la ligne n'en est pas une.

    ① RÔLE — Voir toute ligne d'action, même mal formée : une ligne qu'on ne voit pas ne peut pas être en rouge.
    ② CONTEXTE D'APPEL — `main`, une fois par ligne du fichier.
    ③ ENTRÉE — `ligne` : une ligne du BACKLOG, telle qu'elle est écrite.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur, None, ou TROIS : le numéro entier, l'identifiant, la liste des cases, numéro compris.
      [rend: 1 ou 3]
    ⑥ TRAITEMENT — ① trouver « A-n » dans la première case, quels que soient les espaces, le gras ou ce qui
      l'entoure · ② couper la ligne à chaque barre, sauf « \\| », qui est une barre du texte · ③ ôter les blancs.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Jusqu'au 24-12-2026, le motif exigeait sept cases séparées par des espaces : 109 lignes sur 1331,
      dont presque toutes les récentes, n'étaient contrôlées par rien (A-1652).
    ⑨ CE QUI CLOCHE — Une ancienne ligne dont le texte porte une barre a des cases décalées ; elle n'est comptée qu'en ⚠.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    m = re.match(r"^\s*(?:\|[^|]*?|[\s*`~_\[]*)\bA-(\d+)([A-Za-z]*)[^|]*\|", ligne)
    if not m:
        return None
    dedans = re.sub(r"(?<!\\)\|$", "", re.sub(r"^\|", "", ligne.strip()))
    return int(m.group(1)), "A-%d%s" % (int(m.group(1)), m.group(2)), [c.strip() for c in re.split(r"(?<!\\)\|", dedans)]


def manques_de_la_ligne(aid, cases):
    """Rend ce qui manque à une ligne d'action, sans regarder si elle est neuve ou ancienne.

    ① RÔLE — Dire, en un seul endroit, ce qu'est une ligne bien écrite.
    ② CONTEXTE D'APPEL — `main`, une fois par action.
    ③ ENTRÉE — `aid` : l'identifiant, « A-1655 » · `cases` : ses cases, rendues par `lire_une_ligne`.
    ④ CONDITIONS D'ENTRÉE — `cases` a au moins une case.
    ⑤ SORTIE — UNE valeur : la liste des manques, chacun (sorte, précision) ; vide si la ligne est bien écrite.
      [rend: 1]
    ⑥ TRAITEMENT — ① le numéro, écrit seul dans sa case · ② le nombre de cases · ③ les trois éléments en tête · ④ l'état,
      dans STATUTS · ⑤ sa date, « ·JJ/MM », qui existe · ⑥ une preuve si l'état est CLOSE.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `main` range chaque manque en ❌ ou en ⚠ d'après le seul numéro : ni exemption, ni liste (Jean-Luc,
      24-12-2026 à 12h56, A-1652).
    ⑨ CE QUI CLOCHE — « Neuve » se lit sur le numéro : une ligne neuve qui prend un ancien numéro libre, ou suivi de
      « bis », n'est qu'en ⚠. Cela arrive : une branche ouverte plus tôt apporte ses lignes sous des numéros plus petits
      (32 des 269 lignes neuves du 10 au 24-12-2026, mesuré par le superviseur).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    manques = []
    titre, etat, preuve = (cases + [""] * NOMBRE_DE_CASES)[1], (cases + [""] * NOMBRE_DE_CASES)[2], (cases + [""] * NOMBRE_DE_CASES)[6]
    if cases[0] != aid:
        manques.append(("numéro mal écrit", f"« {cases[0]} »"))
    if len(cases) != NOMBRE_DE_CASES:
        manques.append((f"pas {NOMBRE_DE_CASES} cases", f"{len(cases)} trouvée(s) (une barre dans le texte s'écrit « \\| »)"))
    if not trois_elements(titre):
        manques.append(("sans ses trois éléments en tête", "EN BREF · SI ON LE FAIT · SI ON NE LE FAIT PAS (R-757)"))
    base = etat.split("·")[0].strip()
    if base not in STATUTS:
        manques.append(("état inconnu", f"« {etat[:60]} » ; admis : {', '.join(sorted(STATUTS))}"))
    if date_de_l_etat(etat) is None:
        manques.append(("état sans date", f"« {etat[:60]} » ; attendu ÉTAT·JJ/MM"))
    if base == "CLOSE" and preuve in ("", "—", "-"):
        manques.append(("CLOSE sans preuve", "la dernière case est vide"))
    return manques


def date_de_l_etat(etat):
    """Rend la date de mise à jour écrite après l'état d'une action, ou rien si elle manque ou n'existe pas.

    ① RÔLE — Lire « EN COURS·24/12 » à un seul endroit, pour le contrôle et pour l'âge.
    ② CONTEXTE D'APPEL — `manques_de_la_ligne`, et `main` pour l'âge d'une action vivante.
    ③ ENTRÉE — `etat` : la troisième case d'une ligne.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : une date, ou None.
      [rend: 1]
    ⑥ TRAITEMENT — ① chercher « ·JJ/MM » juste après l'état · ② lui donner l'année en cours, ou la précédente si le jour
      est à venir · ③ rendre None si ce jour n'existe pas.
    ⑦ UNITÉ — Une DATE de calendrier, à Paris.
    ⑧ POURQUOI — L'année n'est pas écrite au tableau.
    ⑨ CE QUI CLOCHE — Une date de plus d'un an paraît récente ; une date à venir passe pour celle de l'an dernier.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    m = re.match(r"^[^·]*·\s*(\d{2})/(\d{2})(?!\d)", etat)
    for annee in (AUJ.year, AUJ.year - 1) if m else ():
        try:
            d = date(annee, int(m.group(2)), int(m.group(1)))
        except ValueError:
            continue
        if d <= AUJ:
            return d
    return None


def controle_unicite(p):
    """Dit s'il existe plus d'un backlog dans le dossier du fichier contrôlé.

    ① RÔLE — Faire voir, dans l'affichage du soir, qu'un second backlog est apparu
      à côté du premier, et nommer celui qui vient d'être lu. Sans ce relevé, deux
      fichiers voisins vivent en parallèle et personne ne sait lequel fait foi.
    ② CONTEXTE D'APPEL — `main`, une seule fois, après l'écriture du tampon et avant
      l'affichage de l'empreinte du fichier. Jamais appelée ailleurs.
    ③ ENTRÉE — `p` : le chemin du fichier backlog. Un seul appelant, `main`, et il
      transmet sans le modifier l'argument reçu sur la ligne de commande, par exemple
      `/mnt/project/BACKLOG_DECISIONS.md` quand le programme est lancé sans argument.
    ④ CONDITIONS D'ENTRÉE — Aucune. Un chemin vide, inexistant ou dont le dossier
      est illisible ne la fait pas tomber.
    ⑤ SORTIE — UNE valeur : une liste de textes à afficher, de trois formes
      différentes. DEUX lignes si plusieurs fichiers ont été trouvés : le constat et
      la consigne. UNE ligne si un seul a été trouvé. Une liste VIDE si aucun n'a été
      trouvé, ou si le dossier n'a pas pu être listé.
      [rend: 1]
    ⑥ TRAITEMENT — ① prendre le dossier du chemin reçu, et le dossier courant si le
      chemin n'en porte pas · ② lister ce dossier, et rendre une liste vide si le
      système refuse · ③ garder les noms qui commencent par BACKLOG_DECISIONS,
      majuscules et minuscules confondues, triés · ④ composer le message selon le
      nombre trouvé.
    ⑦ UNITÉ — Un NOMBRE DE FICHIERS.
    ⑧ POURQUOI — Un dépôt qui répond « garder les deux » crée une seconde copie sous
      un nom voisin : `BACKLOG_DECISIONS (1).md`, `BACKLOG_DECISIONS_2.md`. Les deux
      copies vivent alors ensemble, le Chat écrit dans l'une, l'audit lit l'autre, et
      aucun des deux ne s'en aperçoit. Le projet impose qu'un seul backlog vive, sous
      un nom fixe (A-67), et ce contrôle a été demandé pour cette raison (A-170).
      Afficher le nom du fichier lu sert en plus à rendre la version lisible dans la
      notification du soir, sans avoir à ouvrir le fichier.
    ⑨ CE QUI CLOCHE —
      ① Le contrôle porte sur le DOSSIER, jamais sur le fichier reçu, et son seul
      appelant automatique le met en défaut. L'audit de 22h copie le backlog sous le
      nom `_bl_audit.md` dans le dossier temporaire du système avant de lancer ce
      programme : dans ce dossier, aucun nom ne commence par BACKLOG_DECISIONS, la
      fonction rend une liste vide, et rien du tout ne s'affiche. Mesuré le
      19-09-2026, sur un dossier neuf contenant le seul fichier `_bl_audit.md` :
      l'affichage ne porte ni « Backlog unique » ni « DOUBLON DE BACKLOG ». Le
      contrôle d'unicité ne tourne donc que lors d'un lancement à la main.
      ② Le contrôle épelle un nom au lieu de porter sur une propriété. Un fichier
      d'archive rangé à côté du backlog est compté comme un doublon : avec
      BACKLOG_DECISIONS.md et BACKLOG_DECISIONS_ARCHIVE_2025.md dans le même dossier,
      la sortie mesurée le 19-09-2026 est « ❌ DOUBLON DE BACKLOG — 2 fichiers :
      BACKLOG_DECISIONS.md, BACKLOG_DECISIONS_ARCHIVE_2025.md ». Le critère qui
      tranche tient en une question : si je renomme un fichier, mon contrôle
      change-t-il d'avis ? Ici oui, donc il épelle.
      ③ Le second message dit « Supprimer les autres », alors que rien ne se supprime
      sans validation dans ce projet : une version antérieure se range en archive
      sous un nom qui dit pourquoi elle est tombée.
      ④ Le texte rendu affiche « dans le projet », alors que la fonction n'a regardé
      qu'un seul dossier, celui du fichier reçu. Un second backlog rangé ailleurs ne
      sera jamais vu, et l'affichage « ✅ Backlog unique dans le projet » promet
      pourtant davantage.
    ⑩ EFFET — LIT la liste des noms d'un dossier. N'écrit aucun fichier, ne touche
      pas au réseau, et n'affiche rien elle-même : elle rend des textes que son
      appelant affiche.
    ⑪ TERMINAISON — Rend toujours la main. Elle ne lève pas : l'échec de lecture du
      dossier est rattrapé et rendu sous forme de liste vide. Aucun de ses appels ne
      se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      le backlog : le fichier BACKLOG_DECISIONS.md, tableau daté des décisions et
        des actions du projet
      le tampon : la ligne d'horodatage posee en tete du backlog par programmes/verif_backlog.py, qui annonce elle-meme un nombre d'actions
      l'audit de 22h : programmes/audit_ecosysteme.py, lancé chaque soir, qui
        contrôle l'ensemble du système et délègue le backlog à ce programme
      le Chat : la conversation qui rédige la gouvernance du projet et dépose ses
        versions
    
      l'empreinte : le nombre SHA-256 calculé sur le contenu d'un fichier ; deux fichiers de même empreinte ont le même contenu
      le projet : le dossier reçu sur la ligne de commande, celui que le radar examine
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    d = os.path.dirname(os.path.abspath(p)) or "."
    try:
        candidats = sorted(f for f in os.listdir(d)
                           if f.upper().startswith("BACKLOG_DECISIONS"))
    except OSError:
        return []
    msgs = []
    if len(candidats) > 1:
        msgs.append("❌ DOUBLON DE BACKLOG — %d fichiers : %s"
                    % (len(candidats), ", ".join(candidats)))
        msgs.append("   Un seul doit vivre (A-67). Supprimer les autres.")
    elif len(candidats) == 1:
        msgs.append("✅ Backlog unique dans le projet : %s" % candidats[0])
    return msgs

def main(p):
    """Contrôle le backlog, y écrit le tampon, affiche le verdict, rend 0 ou 1.

    ① RÔLE — Réduire l'état d'un tableau de décisions à un seul chiffre que l'audit
      du soir peut juger, et laisser dans le fichier lui-même une trace horodatée de
      ce qui a été compté. Sans ce chiffre, le maillon 16 de l'audit n'aurait rien à
      regarder ; sans le tampon, personne ne saurait quelle version a été lue.
    ② CONTEXTE D'APPEL — Le lancement du programme, et lui seul. Sa valeur de retour
      est passée directement à la sortie du processus.
    ③ ENTRÉE — `p` : le chemin du fichier backlog à contrôler. Un seul appelant, le
      lancement du programme, et il passe le premier argument de la ligne de
      commande, ou `/mnt/project/BACKLOG_DECISIONS.md` quand aucun argument n'est
      donné.
    ④ CONDITIONS D'ENTRÉE — Le fichier doit exister, se lire en UTF-8, compter au
      moins trois lignes, et être accessible en écriture.
    ⑤ SORTIE — UNE valeur : un entier. 0 si la liste des erreurs est vide, 1 sinon.
      Les avertissements, eux, ne changent jamais cette valeur.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire le fichier en entier · ② relever tous les numéros
      d'action du texte et signaler ceux qui manquent entre 1 et le plus grand ·
      ③ relever toutes les lignes du tableau (`lire_une_ligne`) ; ❌ pour un numéro
      porté par deux lignes, une ligne sans numéro lisible, une action hors du bloc · ④ compter les
      lignes par statut · ⑤ pour chacune, relever ses manques (`manques_de_la_ligne`) :
      ❌ à partir de PREMIERE_LIGNE_STRICTE, un ⚠ par sorte pour les anciennes ; et
      relever les vivantes à plus de 14 jours sans mouvement · ⑥ comparer le nombre annoncé par
      la ligne SANTÉ DU PILOTAGE au nombre de lignes trouvées · ⑦ — · ⑧ afficher les erreurs puis les avertissements · ⑨ composer le
      tampon et l'écrire dans le fichier, en remplaçant la première ligne de tampon
      trouvée ou en l'insérant en deuxième ligne · ⑩ afficher le bilan, le résultat
      du contrôle d'unicité, le tampon, puis le nom du fichier, son nombre de lignes
      et son empreinte · ⑪ afficher la question au Chat · ⑫ rendre 0 ou 1.
      une trace : le fichier qu'une tâche planifiée laisse derrière elle quand elle a tourné — rapport de boucle, rapport d'audit, cockpit, historique des mesures.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
    ⑦ UNITÉ — Les actions se comptent en LIGNES DE TABLEAU. L'âge d'une action se
      compte en JOURS de calendrier, seuil 14. L'empreinte est un nombre hexadécimal
      de 16 caractères, calculé sur le texte du fichier APRÈS pose du tampon. Les
      dates de mise à jour s'écrivent jour puis mois, sans année. L'horodatage du
      tampon est en heure de Paris.
    ⑧ POURQUOI — Les constats sont rangés en deux tas, les erreurs et les
      avertissements, et seuls les premiers font rougir. Une action vieille de plus
      de 14 jours ou un numéro absent est une information, pas une faute : la monter
      en erreur ferait échouer l'audit tous les soirs pour la même raison, et une
      alerte permanente apprend à ne plus regarder. C'est exactement ce qui s'est
      produit ici, et le code le consigne : l'écart « 383 lignes contre 382 »
      revenait à chaque contrôle depuis des jours, le diagnostic était déjà écrit en
      commentaire dans le fichier, et personne n'avait fait le geste jusqu'au
      13-09-2026.
      Un manque d'une ligne neuve se répare le jour même, donc il rougit ; ceux des
      anciennes seraient rouges tous les soirs, donc ils se comptent (Jean-Luc,
      24-12-2026 à 12h56, A-1652). Jusqu'à ce jour, deux motifs comptaient les lignes
      et leur écart était signalé (A-284) ; un seul les lit toutes désormais.
    ⑨ CE QUI CLOCHE —
      ① Tombe sur un fichier de moins de trois lignes. La troisième ligne du texte
      est lue sans vérifier qu'elle existe, pour y chercher le tampon. Mesuré le
      19-09-2026 sur un fichier de deux lignes : le programme s'arrête sur
      « IndexError: list index out of range », sans avoir écrit le tampon, et
      l'audit range alors son maillon 16 en avertissement « non exécutable » au lieu
      de dire que le backlog est illisible.
      ② — (réparé le 24-12-2026 : une date du 29 février ne fait plus tomber le programme)
      ③ Une action qui existe est déclarée absente. Le relevé des numéros n'accepte
      que des chiffres après « A- » et exige une fin de mot juste après, donc il ne
      voit pas un identifiant à suffixe ; le relevé des lignes du tableau, lui, les
      accepte. Mesuré le 19-09-2026 sur un tableau portant A-1, A-2bis et A-3 : la
      sortie annonce « 3 actions » et, dans le même affichage, « numéros absents du
      fichier : [2] ». L'action 2 est pourtant là, comptée, sous les yeux du lecteur.
      ④ et ⑤ — (la comparaison des deux comptages n'existe plus depuis le 24-12-2026)
      ⑥ Un second tampon plus ancien survit. Le remplacement ne touche que la
      PREMIÈRE ligne de tampon rencontrée. Mesuré le 19-09-2026 sur un fichier en
      portant deux : après passage, le fichier porte toujours deux lignes
      « CONTRÔLE AUTOMATIQUE », dont l'ancienne, inchangée, en troisième ligne. Rien
      ne dit au lecteur laquelle fait foi.
      ⑦ Le vieillissement suppose l'année. Une date postérieure à aujourd'hui est
      reculée d'un an, sans autre vérification. Mesuré le 19-09-2026 sur un statut
      « EN COURS ·01/01 » : le programme annonce « sans mouvement depuis >14 j :
      A-284 (261 j) ». Une action réellement mise à jour le 01/01 de l'année
      suivante serait lue comme ayant 261 jours de retard.
      ⑧ Il n'existe aucun mode lecture seule. Le fichier est réécrit à chaque
      passage, même quand rien n'a changé et même quand le contrôle échoue. L'audit
      de 22h s'en protège en copiant le backlog avant de lancer le programme ; un
      lancement à la main, lui, modifie le vrai fichier, et c'est la seule façon de
      savoir ce que le contrôle dirait.
    ⑩ EFFET — RÉÉCRIT entièrement le fichier reçu, succès ou échec, en y posant le
      tampon. LIT le dossier de ce fichier pour y chercher d'autres backlogs.
      Affiche de six à une dizaine de lignes. Aucun autre fichier n'est touché,
      aucun accès réseau.
    ⑪ TERMINAISON — Rend la main avec 0 ou 1 dans le cas normal. PEUT LEVER une
      erreur non rattrapée, qui arrête alors le programme : sur un fichier de moins
      de trois lignes, mesuré le 19-09-2026. Aucun de ses appels ne se
      termine : `controle_unicite` rend toujours la main.
      [sort: non]
    ⑫ DÉFINITIONS
      le backlog : le fichier BACKLOG_DECISIONS.md, tableau daté des décisions et
        des actions du projet
      une action : une ligne de ce tableau, identifiée par `A-` suivi d'un nombre
      le tampon : la ligne d'horodatage posee en tete du backlog par programmes/verif_backlog.py, qui annonce elle-meme un nombre d'actions
      un statut vivant : un statut qui n'est pas terminé — À DÉCIDER, À FAIRE,
        EN COURS ou BLOQUÉE
      la ligne SANTÉ DU PILOTAGE : une ligne du backlog qui annonce elle-même un
        nombre d'actions, écrite à la main et comparée ici au nombre compté
      l'audit de 22h : programmes/audit_ecosysteme.py, lancé chaque soir, qui
        contrôle l'ensemble du système et délègue le backlog à ce programme
      le Chat : la conversation qui rédige la gouvernance du projet et dépose ses
        versions
    """
    s=open(p,encoding="utf-8").read()
    err=[]; warn=[]
    # ---- v1 : IDs dans tout le fichier ----
    ids=re.findall(r"\bA-(\d+)\b",s)
    nums={int(x) for x in ids}
    # LE TABLEAU est le bloc de lignes qui suit l'en-tête « | ID | », jusqu'à la première qui n'en est pas. Jusque-là, il
    # allait de la première à la dernière ligne portant un numéro : un second tableau plus bas citant A-635 rendait
    # 211 ❌ (superviseur du 24-12-2026, B1). Dedans, TOUTES les lignes sont lues, quel que soit leur nombre de cases.
    L=s.split("\n")
    lues=[lire_une_ligne(l) for l in L]
    debut=next((i for i,l in enumerate(L) if re.match(r"^\s*\|\s*ID\s*\|",l)),None)
    fin=len(L) if debut is None else debut+1
    while fin<len(L) and (L[fin].lstrip().startswith("|") or lues[fin]): fin+=1
    if debut is None: err.append("en-tête « | ID | » introuvable : aucune ligne du tableau n'a pu être lue")
    dedans=list(range(debut+2,fin)) if debut is not None else []
    # COUPÉ PAR UNE LIGNE VIDE OU UNE PHRASE, C'EST LE MÊME TABLEAU : plus bas, un bloc de lignes à barre qui porte des
    # actions sans avoir son propre en-tête (« |---| » en deuxième ligne) en est la suite. Un seul ❌, et ses lignes sont
    # contrôlées comme les autres : sans cela, 734 ❌ pour une ligne vide, et un double devenu muet (superviseur, N1).
    suite,i=[],fin
    while debut is not None and i<len(L):
        j=i
        while j<len(L) and (L[j].lstrip().startswith("|") or (j>i and lues[j])): j+=1
        if any(lues[i:j]) and not (j>i+1 and re.match(r"^\s*\|[\s:|-]*-[\s:|-]*$",L[i+1])): suite+=range(i,j)
        i=max(j,i+1)
    if suite: err.append(f"tableau coupé à la ligne {fin+1} du fichier : {sum(1 for i in suite if lues[i])} action(s) derrière la coupure")
    dedans+=suite
    rows=[lues[i] for i in dedans if lues[i]]
    vus=set()
    for n,aid,_ in rows:
        if aid.lower() in vus: err.append(f"doublon au tableau : {aid} — un numéro ne désigne qu'une action, à tout âge")
        vus.add(aid.lower())
    # une ligne du tableau dont le numéro ne se lit pas échapperait à tout : ❌
    for i in dedans:
        if not lues[i]:
            err.append(f"ligne {i+1} du fichier : une ligne du tableau sans numéro d'action lisible : « {L[i][:60]} »")
    # jusqu'au dernier numéro du TABLEAU : un numéro d'exemple cité dans un texte (A-99999) faisait chercher, un par un,
    # cent mille absents (12 s le 24-12-2026)
    # une ligne d'action écrite dans un AUTRE tableau, qui a son propre en-tête, ne serait contrôlée par rien : ❌ ; mais
    # citer une action connue, sans ses sept cases, n'en est pas une
    dedans=set(dedans)
    for i,r in enumerate(lues):
        if r and i not in dedans and L[i].lstrip().startswith("|") and (len(r[2])==NOMBRE_DE_CASES or r[1].lower() not in vus):
            err.append(f"{r[1]} : ligne {i+1} du fichier, une action hors du tableau")
    trous=[n for n in range(1,max((r[0] for r in rows),default=0)+1) if n not in nums]
    if trous: warn.append(f"numéros absents du fichier : {trous}")
    # ---- v2 : chaque ligne ; le numéro seul dit si un manque est ❌ (neuve) ou compté en ⚠ (ancienne) ----
    vieux=[]
    anciennes={}
    compte={}
    for n,aid,cases in rows:
        etat=cases[2] if len(cases)>2 else ""
        base=etat.split("·")[0].strip()
        b=base if base in STATUTS else "état hors liste"
        compte[b]=compte.get(b,0)+1
        for sorte,precision in manques_de_la_ligne(aid,cases):
            if n>=PREMIERE_LIGNE_STRICTE: err.append(f"{aid} : {sorte} — {precision}")
            else: anciennes.setdefault(sorte,[]).append(aid)
        d=date_de_l_etat(etat)
        if base in VIVANTS and d and (AUJ-d).days>14: vieux.append(f"{aid} ({(AUJ-d).days} j)")
    for sorte,ids_ in anciennes.items():
        warn.append(f"{len(ids_)} ligne(s) d'avant A-{PREMIERE_LIGNE_STRICTE} : {sorte} : " + ", ".join(ids_))
    if vieux: warn.append("sans mouvement depuis >14 j : "+", ".join(vieux))
    # sante annoncee vs comptee
    m=re.search(r"SANTÉ DU PILOTAGE : (\d+) actions",s)
    if m and int(m.group(1))!=len(rows):
        err.append(f"ligne SANTÉ ({m.group(1)}) ≠ lignes du tableau ({len(rows)})")
    # ---- verdict + tampon ----
    et=" · ".join(f"{k} {v}" for k,v in sorted(compte.items()))
    horo=datetime.now(ZoneInfo("Europe/Paris")).strftime("%d-%m-%Y %Hh%M")
    if err:
        print("ÉCHEC —",len(err),"erreur(s) :")
        for e in err: print("  ❌",e)
    for w in warn: print("  ⚠",w)
    ligne=f"> **CONTRÔLE AUTOMATIQUE : {'OK' if not err else 'ÉCHEC'}** — {len(rows)} actions au tableau ({et}) — v2.3 — {horo} (Paris)"
    s2=re.sub(r"^> \*\*CONTRÔLE AUTOMATIQUE.*$",ligne,s,count=1,flags=re.M)
    if "CONTRÔLE AUTOMATIQUE" not in s2.splitlines()[2] and "CONTRÔLE AUTOMATIQUE" not in s2:
        s2=s.split("\n",1)[0]+"\n"+ligne+"\n"+s.split("\n",1)[1]
    open(p,"w",encoding="utf-8").write(s2)
    print(("OK — fichier tamponné." if not err else "NON tamponné OK."),f"{len(rows)} actions · {et}")
    # A-170 — unicité du backlog + version lisible dans la notification de 22h
    for m in controle_unicite(p): print(m)
    print("TAMPON :", ligne.replace("> **","").replace("**",""))
    # A-189 — carte d'identité du fichier lu + question au Chat (JL, 12/08).
    # But : quand Jean-Luc colle ce résultat au Chat, le Chat compare ce tampon
    # au dernier tampon qu'il a lui-même écrit — deux écrits, aucun souvenir.
    import hashlib
    empreinte = hashlib.sha256(s2.encode("utf-8")).hexdigest()[:16]
    print(f"FICHIER LU : {os.path.basename(p)} · {len(s2.splitlines())} lignes · empreinte {empreinte}")
    print(f"❓ CHAT — j'ai lu le backlog tamponné [{len(rows)} actions · voir date du TAMPON ci-dessus].")
    print("   Est-ce bien la dernière version produite en session ? Compare au dernier")
    print("   tampon que tu as toi-même écrit. Divergence = le dépôt n'a pas pris.")
    return 0 if not err else 1

if __name__=="__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv)>1 else "/mnt/project/BACKLOG_DECISIONS.md"))
