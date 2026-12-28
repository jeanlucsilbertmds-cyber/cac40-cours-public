#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CONTRATS_DES_FICHIERS.py — Dim 13-09-2026 (Paris)
DÉCIDÉ · Rôle : nommer, UNE SEULE FOIS, les champs de chaque fichier que deux programmes se partagent.
Quand l'appeler : par tout programme qui écrit ou lit un fichier de liaison. Jamais recopier ses listes.

① RÔLE — Donner aux dix fichiers par lesquels les programmes du soir se parlent
  une seule liste de noms de champs, écrite à un seul endroit, et confronter
  chaque fichier à sa liste. Sans cela, celui qui écrit et celui qui lit se
  mettent d'accord de mémoire, et personne ne voit qu'ils ne sont pas d'accord.
② CONTEXTE D'APPEL — Trois appelants, relevés le 19-09-2026 en cherchant le nom
  de ce fichier dans tout le dépôt :
  ① .github/workflows/collecte_abc.yml, pas « Confronter les fichiers a leurs
  contrats » : il charge ce fichier comme module sous le nom `c` et appelle
  `confronter_tous` avec la racine du dépôt. Le pas porte `continue-on-error` :
  un écart rougit, il n'arrête pas la collecte des cours.
  ② le même fichier de circuit, dernier pas « Dire quels pas non bloquants sont
  tombes » : il appelle `fabrique_du_jour` deux fois, sur rapports/audit_du_jour.md
  puis sur gouvernance/PILOTE.md.
  ③ programmes/DETECTER_LES_SIGNAUX_GITHUB.py ligne 330, juste avant d'écrire les
  signaux, et programmes/TENIR_LES_POSITIONS.py ligne 1514, juste après les avoir
  lus : tous deux importent `verifier`.
  Les trois passent par un chargement de module, donc aucun des deux blocs de
  lancement de ce fichier ne s'exécute chez eux.
③ ENTRÉE — Aucun paramètre : c'est un programme, pas une fonction. Lancé à la
  main il accepte un argument, la racine du dépôt, qui ne sert jamais (⑨).
  Chargé comme module il ne lit rien : ses appelants passent eux-mêmes la racine.
④ CONDITIONS D'ENTRÉE — Aucune pour être chargé : ce fichier ne fait que déclarer
  des listes et des fonctions. Pour que `confronter_tous` rende un verdict utile,
  les dix fichiers nommés dans la table doivent exister sous la racine donnée.
⑤ SORTIE — Lancé à la main : un code de sortie, et rien d'autre. Chargé comme
  module : rien — ce sont ses fonctions qui rendent des valeurs.
⑥ TRAITEMENT — ① déclarer onze listes de noms de champs, et deux listes de valeurs
  admises : les sources des cours, les comptabilités (depuis le 27-09-2026) ·
  ①bis dire, par `noms_d_une_strategie`, sous quels noms le journal écrit une
  stratégie (depuis le 27-09-2026) · ①ter nommer UNE fois le registre des stratégies et le
  lire, la dernière ligne d'un identifiant faisant foi (`chemin_du_registre`,
  `lignes_du_registre`, `fiches_du_registre`, `fiches_des_lignes`, `lire_les_fiches` ; décision n°83,
  depuis le 05-11-2026) · ①quater déclarer les contrats de la loi et du juge (lot C de
  l'étape D, 05-11-2026) : la déclaration datée et ses champs P0, l'entrée du registre des
  essais, le verdict, le tableau de bord, et les fichiers « à venir » (FICHIERS_A_VENIR) ;
  lire la déclaration (`declarations_du_fichier`, `declaration_de_la_fiche`, `champs_de_la_declaration_manquants`) ;
  ramener un identifiant de fiche à sa forme canonique (`cle_d_identite`, `identite_de_la_fiche`, B2 du 11-11-2026) ;
  confronter une entrée JSON (`ecarts_d_une_entree`, `confronter_les_fichiers_a_venir`) ; dire ce qu'est une
  VERSION que k compte (décision de Jean-Luc du 05-11-2026 à 13h40) par une PROPRIÉTÉ en une phrase — la même
  lecture de jeu du juge —, que le lot S_kk écrit et éprouve, et son étalon en données
  (ETALON_DES_VERSIONS, lu par `cas_de_l_etalon_des_versions`) ; les contrats du lot DIV (TABLE_DES_DIVIDENDES, DISTRIBUTIONS_DECIDEES) ; lire un en-tête en
  colonnes à un seul endroit (`champs_de_l_en_tete`) ·
  ①quinquies (19-11-2026, A-923, A-925) déclarer le CONTRAT DE STRATÉGIE — les 13 cases qu'une fiche porte pour entrer
  dans la chaîne (CONTRAT_DE_STRATEGIE), deux réglages À DÉCIDER par Jean-Luc — et le contrôler (`manques_du_contrat`,
  qui APPELLE les contrôles du juge ; `avis_du_contrat`) ·
  ①sexies (27-11-2026, lot L4, A-1067) déclarer la GRILLE UNIQUE de R-505 v2 (GRILLE_R505, GRILLE_R505_V2, ses états,
  rôles et étapes), lue par programmes/CONTROLER_LA_GRILLE.py ·
  ② déclarer la table qui relie les noms de fichiers à ces listes · ③ définir les
  fonctions · ④ lancé à la main, jouer les six épreuves du contrat des signaux et sortir.
⑦ UNITÉ — Aucune grandeur physique : des NOMS DE CHAMPS et des NOMBRES DE CHAMPS.
  Les dates comparées par deux de ses fonctions sont des JOURS de calendrier, en
  heure de Paris.
⑧ POURQUOI — Ce fichier est né d'un maillon cassé, le 12-09-2026.
  `DETECTER_LES_SIGNAUX_GITHUB` écrivait un signal avec la clé « date ».
  `TENIR_LES_POSITIONS` le lisait en attendant « date_signal ». Aucun des deux
  n'avait tort : ils n'avaient simplement rien en commun. Le jour du premier
  signal, rien ne se serait ouvert — et personne ne l'aurait su, parce qu'un
  programme qui n'a rien à faire et deux programmes qui ne se parlent pas rendent
  le même silence.
  TROIS FAÇONS DE DÉTECTER CE DÉSACCORD ONT ÉTÉ ESSAYÉES, et chacune a appris
  quelque chose :
  · comparer les APPELS — il n'y a aucun appel entre les deux : ce sont deux
    processus, lancés par deux pas du circuit du soir, reliés par un fichier ;
  · comparer les CHAMPS aux deux bouts, autour du fichier — plus juste, mais ni
    le code ni les données ne les portent : les colonnes des deux fichiers
    centraux sont tirées des données elles-mêmes, et le fichier des signaux a sa
    liste de signaux vide presque tous les jours, un signal étant rare par
    construction ;
  · DÉCLARER ce qui se partage — c'est ce fichier, et c'est la règle « ce qui se
    calcule ne s'écrit jamais à la main » (R-728) appliquée aux noms de champs.
  CE QUE ÇA CHANGE : chaque bout se confronte AU CONTRAT, jamais l'un à l'autre.
  « date » et « date_signal » auraient été, l'un des deux, hors contrat, et donc
  visibles du côté où la faute avait été faite.
  CE QUE CE FICHIER N'EST PAS : il ne valide aucune VALEUR. Il nomme des champs
  et donne leur ordre ; il ne dit pas ce qu'on y met, ni leur unité, ni leur
  domaine. C'est le premier niveau, et il attrape la faute du 12-09-2026.
⑨ CE QUI CLOCHE —
  ① Le fichier porte DEUX blocs de lancement, et le second n'est jamais atteint.
  Le premier joue les épreuves puis sort ; le second, plus bas, confronte les dix
  fichiers, contrôle la date de deux fichiers fabriqués et affiche un bilan.
  Mesuré le 19-09-2026 : `python3 programmes/CONTRATS_DES_FICHIERS.py .` affiche
  « CONTRATS DES FICHIERS · épreuves », six lignes vertes, « 6/6 épreuves
  passent », et sort en 0 — la ligne « 10 fichier(s) sous contrat » n'apparaît
  jamais. L'argument de la ligne de commande est donc lu par du code mort, et le
  seul moyen de faire tourner la confrontation est de charger le fichier comme
  module, ce que fait le circuit du soir.
  ② Le texte de ce programme s'est mis à mentir sur son propre contenu. Il
  annonçait « il ne couvre qu'UN fichier de liaison sur les dix recensés », alors
  que les neuf autres ont été écrits le 13-09-2026, plus bas dans ce même
  fichier. Mesuré le 19-09-2026 : la table en porte dix.
  ③ Une onzième liste est déclarée et n'est employée nulle part. Elle décrit
  l'enveloppe du fichier des signaux — la séance, la stratégie, l'heure de calcul
  — mais la table fait pointer signaux_du_jour.json vers la liste des champs d'UN
  signal, pas vers elle. Mesuré le 19-09-2026 : son nom n'apparaît qu'à sa ligne
  de déclaration. Et elle est déjà fausse : le fichier réel porte huit clés, dont
  `univers` et `valeurs_sans_cette_seance`, qu'elle ne nomme pas.
  ④ Deux fonctions de ce fichier font le même travail — dire si un fichier
  fabriqué porte la date du jour — et une seule est appelée. Deux implémentations
  d'une même chose divergent toujours (R-708), et elles ont déjà divergé : le
  19-09-2026, sur le même rapports/audit_du_jour.md, l'une trouve la date du
  17-09-2026 et l'autre répond qu'il n'y a pas de date.
  ⑤ (05-11-2026, lot C) Le seuil C8 de SEUILS_D_EXIGENCE_SUR_LES_FRAIS (0,005) appartient
  à l'ancienne grille : R-505 ⑤ l'a remplacé par le barème réel. Il reste écrit ici, le
  seul nombre d'une donnée déclarée (épreuve C13 du lot C) ; le retirer est au BACKLOG.
  ⑥ (05-11-2026, lot C) Les contrats « à venir » (registre des essais, verdict, tableau de
  bord) se taisent tant que leur fichier n'existe pas ; le lot qui écrit le fichier les
  fait mordre en l'écrivant.
  ⑦ (05-11-2026, lot C) L'entrée PREENREGISTREMENT du registre des essais (L4) porte quatre
  champs P0 (`periode_conception`, `part_regardee`, `regle_univers`, `date_regle_univers`)
  que la déclaration datée porte aussi : deux écritures d'une même chose divergent toujours
  (R-708). Posé tel que L4 l'écrit ; à trancher au branchement de L4 (RAPPORT du lot C).
  ⑧ (05-11-2026, lot C, tours 2 et 3) La fonction qui dit si deux lignes sont la même version n'existe pas encore :
  le lot S_kk l'écrit dans le juge, avec sa règle et son épreuve. D'ici là, l'étalon des versions n'est confronté à
  aucun calcul réel, seulement à sa FORME, à ses ancres dans le registre et à sa couverture (épreuve du lot C) — pas
  à la vérité de ses cas. Les deux fichiers du lot DIV sont « à venir » : ils se taisent tant que le lot DIV n'est
  pas fusionné.
⑩ EFFET — LIT des fichiers, n'en écrit aucun, ne touche pas au réseau. Lancé à la
  main, il affiche huit lignes.
⑪ TERMINAISON — Lancé à la main, SORT DU PROGRAMME : 0 si les six épreuves
  passent, 1 sinon. Chargé comme module, il rend la main après avoir déclaré ses
  listes et ses fonctions. Un de ses appels peut ne pas revenir : `_epreuves`
  appelle `verifier`, qui lève sur un nom de contrat qui ne désigne pas une liste
  de textes.
⑫ DÉFINITIONS
  un contrat : une des listes de noms de champs déclarées dans ce programme
  un fichier de liaison : un fichier qu'un programme écrit et qu'un autre lit,
    seul lien entre deux programmes qui ne s'appellent jamais
  le circuit du soir : la suite de programmes lancés chaque soir à 20 h par
    GitHub Actions — collecte, versement, signaux, positions, mesure,
    surveillance.
  le radar : le programme programmes/audit_ecosysteme.py, lancé chaque soir, qui contrôle l'ensemble du système et range chacun de ses constats sous un numéro de maillon, par exemple 18-Tâches pour le contrôle des traces laissées par les tâches planifiées.
  le détecteur : programmes/DETECTER_LES_SIGNAUX_GITHUB.py, qui écrit les signaux
    du jour
  le teneur de positions : programmes/TENIR_LES_POSITIONS.py, qui lit les
    signaux et ouvre ou ferme les positions simulées
  la racine : le dossier reçu sur la ligne de commande, celui dont on classe les fichiers — en général un clone du dépôt.
  la table : `CRITERES_VALIDATION_EXPERTS`, lignes 1730 à 1740, qui porte les neuf seuils et le sens de comparaison de chacun
  le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet n'en étant qu'une copie de lecture
  un maillon : un groupe de contrôles du radar, désigné par un numéro et un nom, par exemple 18-Tâches pour le contrôle des traces laissées par les tâches planifiées.
  un signal : le repérage, sur la dernière séance connue, d'une configuration de cours qui déclenche une simulation d'achat.
"""

# ══════════════════════════════════════════════════════════════════════
# donnees/signaux_du_jour.json — écrit par DETECTER, lu par TENIR
# ══════════════════════════════════════════════════════════════════════
# MESURÉ AVANT D'ÊTRE ÉCRIT, le 13-09-2026, sur les deux bouts réels :
#   DETECTER écrit : cci, close, cmf, date, valeur
#   TENIR lit      : date_signal, strategie, valeur
# **Trois champs écrits que personne ne lit, deux champs lus que personne
# n'écrit. Un seul est commun : `valeur`.**
#
# LE CONTRAT TRANCHE, IL NE CONSTATE PAS. Il retient :
#   · `valeur` et `date_signal` — ce qu'il faut pour ouvrir une position ;
#   · `cmf`, `cci`, `close` — ce qui permet de relire un signal sans refaire
#     le calcul, et qui sert au cockpit.
# `strategie` N'EST PAS un champ du signal : le détecteur calcule une règle,
# il ne sait pas quelles stratégies la suivent. C'est l'adaptateur de TENIR qui
# l'ajoute, en lisant l'univers de chaque stratégie AU REGISTRE.
# `fiches` (A-925, 19-11-2026, décision de Jean-Luc du 19-11-2026 à 19h23 : le soir fait tourner PLUSIEURS modules de
# signal) : les identifiants des fiches du registre qui reçoivent ce signal — celles qui déclarent le signal qui l'a
# donné ET dont l'univers porte la valeur. Le teneur n'attribue un signal qu'à elles : sans ce champ, un signal du
# module RSI aurait été attribué à une fiche C5 dont l'univers porte la même valeur. Exemple réel (copie du
# 19-11-2026) : un signal C5 sur VEOLIA porte ["C5E10-OBS-V1", "C5E10-QA-V1"].

SIGNAL = ["valeur", "date_signal", "cmf", "cci", "close", "fiches"]

# L'ENVELOPPE du fichier, autour de la liste des signaux.
SIGNAUX_DU_JOUR = ["seance", "strategie", "calcule_le", "signaux",
                   "calibrage", "detail_indicateurs",
                   # écrits par programmes/DETECTER_LES_SIGNAUX_GITHUB.py et lus par
                   # programmes/MESSAGE_DU_SOIR.py, déclarés le 30-09-2026 (relecteur).
                   "univers", "valeurs_sans_cette_seance",
                   # écrit par programmes/DETECTER_LES_SIGNAUX_GITHUB.py les seuls soirs où la garde du
                   # soir mord (A-706, 11-11-2026), lu par programmes/MESSAGE_DU_SOIR.py.
                   "garde_du_soir"]
# Les champs de l'enveloppe que l'écrivain peut omettre : garde_du_soir n'est écrit que si la garde mord.
CHAMPS_FACULTATIFS_DE_SIGNAUX_DU_JOUR = ("garde_du_soir",)
# A-925 (19-11-2026) : deux champs FACULTATIFS de plus, écrits par programmes/DETECTER_LES_SIGNAUX_GITHUB.py —
# `calibrages` (le calibrage de chaque module, seulement s'il y en a plus d'un) et `fiches_mises_a_part` (les fiches
# suivies que le détecteur n'a pas pu servir ce soir, chacune {fiche, motif}), lu par programmes/TENIR_LES_POSITIONS.py,
# qui les compte dans sa sortie du pas `fiches_mises_a_part`. Ajoutés à part, sans toucher le bloc d'A-706 ci-dessus,
# que tests/EPREUVES_C_LE_SOIR_LIT_LA_FICHE_Mar_10-11-2026.py retire au mot près pour rejouer le contrat d'avant (ce
# contrat d'avant n'a pas CHAMPS_FACULTATIFS_DE_SIGNAUX_DU_JOUR : d'où `globals().get`, qui le prend vide).
SIGNAUX_DU_JOUR = SIGNAUX_DU_JOUR + ["calibrages", "fiches_mises_a_part"]
CHAMPS_FACULTATIFS_DE_SIGNAUX_DU_JOUR = (tuple(globals().get("CHAMPS_FACULTATIFS_DE_SIGNAUX_DU_JOUR", ()))
                                         + ("calibrages", "fiches_mises_a_part"))

# LES FICHIERS FABRIQUÉS CHAQUE SOIR ET LE MOTIF DE LEUR DATE, écrits une fois (R-708 :
# deux implémentations d'une même chose divergent toujours). Lus par programmes/
# MESSAGE_DU_SOIR.py, et par le second bloc principal de ce programme — qui ne
# s'exécute jamais, le premier bloc principal sortant avant lui (défaut ancien, relevé
# par le relecteur le 30-09-2026). Le circuit du soir (.github/workflows/
# collecte_abc.yml) en porte encore une copie littérale. Les deux sont consignés au
# BACKLOG sous A-510 (30-09-2026).
FABRIQUES_DU_SOIR = (
    ("rapports/audit_du_jour.md", r"CAC 40 . \w+ (\d{2}-\d{2}-\d{4})", "ecrit"),
    ("gouvernance/PILOTE.md", r"Fabriqu\u00e9 le \w+ (\d{2}-\d{2}-\d{4})", "fabrique"),
)

# LE REGISTRE DES STRAT\u00c9GIES : SON NOM VIT ICI, ET NULLE PART AILLEURS DANS LE CODE (n\u00b083, 05-11-2026).
# D\u00e9cision de Jean-Luc n\u00b083, du 01-11-2026 \u00e0 12h33, r\u00e9ponse \u00ab 1 \u00bb : \u00ab Quand une strat\u00e9gie a deux lignes au registre
# [\u2026] 1. La derni\u00e8re ligne ajout\u00e9e fait foi. Les pr\u00e9c\u00e9dentes restent comme historique. \u00bb On n'efface jamais une ligne,
# on en ajoute une (R-727). Le 05-11-2026, la d\u00e9cision n\u00b053 a ajout\u00e9 une seconde ligne `C5-EI-PARAMS` (premier
# identifiant \u00e9crit deux fois dans l'histoire du fichier), et les programmes n'en retenaient pas la m\u00eame : le teneur
# de positions gardait la derni\u00e8re, `JOUER_LES_VERSIONS.py` refusait la fiche (\u00ab trouv\u00e9e 2 fois \u00bb), le juge \u00e0 8
# crit\u00e8res prenait la premi\u00e8re, le juge des strat\u00e9gies jugeait les deux. Deux lectures d'une m\u00eame chose divergent
# toujours (R-708) : le NOM du fichier et sa LECTURE vivent donc ici, une fois (superviseur R-759 du 05-11-2026,
# d\u00e9faut 3), et tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py rougit d\u00e8s qu'une constante du code,
# hors de ce module, nomme ce fichier : un lecteur \u00e9crit demain \u00e0 sa fa\u00e7on est vu sans que personne pense \u00e0 lui.
# Le chemin est RELATIF \u00c0 LA RACINE du d\u00e9p\u00f4t ; le nom seul sert aux programmes qui cherchent le fichier \u00e0 plat (la
# copie des boucles Cowork, le dossier de travail du cockpit) : il se tire du chemin, il ne se recopie pas (R-708).
REGISTRE_DES_STRATEGIES = "donnees/cac40_strategies.csv"
NOM_DU_REGISTRE_DES_STRATEGIES = REGISTRE_DES_STRATEGIES.rsplit("/", 1)[-1]

# LES RACINES DE LA COPIE DES BOUCLES — les fichiers d'où part la liste que les boucles Cowork copient
# dans le dossier du projet (étape 5bis de leur texte), écrits une fois ici, en chemins sous la racine du
# dépôt. LA LISTE ENTIÈRE N'EST PLUS ÉCRITE À LA MAIN (16-11-2026, CERT-3 tour 2) : programmes/COPIER_POUR_LES_
# BOUCLES.py la DÉRIVE de ces racines, en suivant les imports réels de chaque programme copié, à tous les
# niveaux de son code, et les noms de programmes écrits dans ses chaînes, dans son propre dossier puis à la
# racine du dépôt. Raison : la liste écrite à la main se rouvrait à chaque lot — le superviseur R-759 du
# 15-11-2026 à 14h32 l'a jugée RUSTINE (etudes/PLAN_V7_SOUS_L_OUTIL_PLANNING/rapports_du_11-11-2026/
# SUPERVISEUR_CERTIFICATION_Dim_15-11-2026.md, réparation 10 (b) : « Le fond : une liste dérivée des
# imports ») ; et elle était aveugle à la racine : programmes/LIRE_LE_CODE.py importe emp.py, qui vit à la
# racine du dépôt, et la liste copiait le premier sans le second (relecteur du 16-11-2026, D2).
# Sont racines : les deux programmes que la boucle lance elle-même — le programme des positions (étape 5bis)
# et le module du signal, qu'elle charge par son nom pour recalculer les signaux (étape 3) — et les fichiers
# de données que lisent les programmes copiés, qu'aucun import ne nomme : le registre des stratégies, et
# le barème des frais avec la liste des valeurs taxées (A-550, 29-10-2026 : MODULE_POSITIONS.cout_d_un_ordre
# lit ces deux fichiers sous leur seul nom, à côté de lui, dans la copie à plat ; sans eux, la boucle ne
# chiffre plus un trade).
# HISTOIRE DE LA LISTE ÉCRITE À LA MAIN, gardée parce qu'elle dit pourquoi la dérivation existe. Le
# 01-10-2026, la fusion a donné à programmes/TENIR_LES_POSITIONS.py deux imports (CONTRATS_DES_FICHIERS,
# COMMUN) que la ligne `cp` des boucles ne copiait pas : leurs étapes 3 (signaux) et 5bis (positions)
# tombaient à l'import, et rien au dépôt ne pouvait le voir (relecture de Cowork aff6d33, réponse du Chat
# cc990b8, réparation 51fe7b2 ; décision de Jean-Luc du 01-10-2026 à 16h31 : « Fait ce qu'il faut pour
# réparer professionnellement »). La liste a ensuite grandi à la main, à chaque fois après qu'une épreuve
# eut rougi : le 15-10-2026, les deux programmes de l'historique long (ce module nomme
# programmes/REPARER_L_HISTORIQUE_LONG.py dans FICHIERS_REPARES, plus bas) ; le 27-10-2026, le lecteur
# unique des cours puis le calendrier de la bourse ; le 29-10-2026, le barème des frais ; le 16-11-2026,
# six programmes gagnés depuis le 11-11-2026 (la courbe des calculs, l'assemblage des vingt ans, le lecteur
# du code, le registre des essais, la reconstruction de l'historique long, le contrôle des cours). Pour ces
# six, mesuré par le relecteur du 16-11-2026 (D3) sur une copie à plat de la liste sans eux : seule la
# réparation de l'historique long tombait à l'import (« No module named 'RECONSTRUIRE_L_HISTORIQUE_LONG' ») ;
# le juge, lui, s'importait, parce qu'il charge la courbe, le lecteur du code et le registre des essais en
# différé, dans les fonctions qui s'en servent — il ne serait tombé qu'à l'appel de ces fonctions.
# tests/EPREUVES_DE_LA_COPIE_DES_BOUCLES_Jeu_01-10-2026.py confronte la liste dérivée à une seconde lecture
# des imports, indépendante, et importe chaque programme copié à plat dans un dossier jetable (E6). Que le
# texte des trois boucles appelle bien programmes/COPIER_POUR_LES_BOUCLES.py, c'est Cowork, seul à lire les
# tâches, qui le confronte.
RACINES_DE_LA_COPIE_DES_BOUCLES = (
    "programmes/TENIR_LES_POSITIONS.py",
    "programmes/MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py",
    REGISTRE_DES_STRATEGIES,
    "donnees/BAREME_FRAIS.csv",
    "donnees/VALEURS_TTF.csv",
)


def verifier(nom_du_contrat, champs_vus, sens):
    """Confronte des champs AU CONTRAT — jamais un bout à l'autre.

    ① RÔLE — Donner aux deux bouts d'un fichier partagé un juge commun. Celui qui
      écrit et celui qui lit ne se comparent jamais l'un à l'autre : chacun
      compare ses champs à la même liste déclarée dans ce programme. Un champ hors
      contrat est donc une faute contre la référence, et non contre l'autre
      programme : elle se voit du côté où elle a été faite.
    ② CONTEXTE D'APPEL — Trois appelants, relevés le 19-09-2026 en cherchant le
      nom `verifier` dans tout le dépôt :
      ① programmes/DETECTER_LES_SIGNAUX_GITHUB.py, ligne 330, juste AVANT d'écrire
      donnees/signaux_du_jour.json, avec `sens` valant 'ECRIT' ; un écart y arrête
      le programme en code 3 et rien n'est écrit.
      ② programmes/TENIR_LES_POSITIONS.py, ligne 1514, juste APRÈS avoir lu ce
      fichier, avec `sens` valant 'LU' ; un écart y fait rendre 1, et aucune
      position ne s'ouvre.
      ③ `_epreuves`, dans ce même programme, six fois de suite.
    ③ ENTRÉE — `nom_du_contrat` : le nom, en toutes lettres, d'une des listes
      déclarées dans ce programme ; les deux appelants du circuit du soir passent
      tous les deux 'SIGNAL'. `champs_vus` : la liste des noms de champs réellement
      présents, que les deux appelants obtiennent en prenant les clés du premier
      signal du fichier. `sens` : 'ECRIT' du côté de celui qui écrit, 'LU' du côté
      de celui qui lit.
    ④ CONDITIONS D'ENTRÉE — `nom_du_contrat` doit désigner une liste de textes
      déclarée au niveau de ce programme. `champs_vus` doit être une suite de
      textes. `sens` doit valoir exactement 'ECRIT' ou 'LU', en majuscules.
    ⑤ SORTIE — UNE valeur : une liste de phrases, vide si tout tient. Trois formes
      différentes. Contrat inconnu : une seule phrase, « contrat « X » inconnu —
      il n'est pas déclaré ici ». Champ vu que le contrat ne nomme pas : « ECRIT
      « date » : HORS CONTRAT SIGNAL ». Champ du contrat qui n'a pas été écrit :
      « NON ÉCRIT « date_signal » : le contrat SIGNAL le nomme » — et cette
      dernière forme n'est produite que lorsque `sens` vaut 'ECRIT'.
      [rend: 1]
    ⑥ TRAITEMENT — ① chercher, parmi les noms déclarés du programme, celui qui est
      demandé · ② s'il n'existe pas, rendre une seule phrase et s'arrêter là ·
      ③ nommer, par ordre alphabétique, les champs vus que le contrat ne porte
      pas · ④ si `sens` vaut 'ECRIT', nommer en plus les champs du contrat qui
      manquent · ⑤ rendre la liste.
    ⑦ UNITÉ — Un NOMBRE DE CHAMPS. Aucune grandeur physique.
    ⑧ POURQUOI — Le manque est traité différemment selon le sens, et c'est voulu.
      Celui qui ÉCRIT doit fournir tout le contrat : s'il oublie `date_signal`, le
      lecteur ne saura pas de quelle séance vient le signal et ne pourra pas ouvrir
      la position. Celui qui LIT a le droit de n'employer qu'une partie des
      champs : le teneur de positions n'emploie que `valeur` et `date_signal` sur
      les cinq déclarés, et exiger qu'il lise aussi `cmf`, `cci` et `close`
      n'apporterait rien et le ferait rougir à tort.
    ⑨ CE QUI CLOCHE —
      ① N'importe quel nom déclaré dans le programme est accepté comme contrat, y
      compris un nom qui ne désigne pas une liste de champs. Mesuré le 19-09-2026 :
      demander le contrat « verifier » — le nom de la fonction elle-même — arrête
      le programme sur « TypeError: 'function' object is not iterable » ; demander
      le contrat « CONTRATS_PAR_FICHIER » rend sans broncher « LU « a » : HORS
      CONTRAT CONTRATS_PAR_FICHIER », en prenant dix noms de fichiers pour des noms
      de champs. Les deux appelants du circuit du soir n'attrapent que l'absence du
      module : une erreur de type les arrêterait net.
      ② Une valeur de `sens` mal orthographiée éteint la moitié du contrôle sans
      rien dire. Mesuré le 19-09-2026 sur le contrat du signal, avec le seul champ
      `valeur` présenté : 'ECRIT' rend quatre écarts — `cci`, `close`, `cmf` et
      `date_signal` non écrits ; 'ecrit', en minuscules, rend une liste vide. Un
      écrivain qui se tromperait de casse serait déclaré conforme alors qu'il
      n'écrit qu'un champ sur cinq.
      ③ Ni l'ordre des champs ni leur répétition ne sont contrôlés : la comparaison
      se fait sur des ensembles. Un fichier qui porterait deux fois la même colonne
      passerait sans un mot.
    ⑩ EFFET — Aucun. Ne lit aucun fichier, n'écrit rien, n'affiche rien, ne touche
      pas au réseau : elle rend des phrases que son appelant affiche.
    ⑪ TERMINAISON — Rend la main quand ses entrées sont du bon type. PEUT LEVER
      `TypeError`, non rattrapée, si le nom donné désigne autre chose qu'une suite
      de textes — mesuré le 19-09-2026. Aucun de ses appels ne se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      un contrat : une des listes de noms de champs déclarées dans ce programme
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par
        GitHub Actions — collecte, versement, signaux, positions, mesure,
        surveillance.
      le teneur de positions : programmes/TENIR_LES_POSITIONS.py, qui lit les
        signaux et ouvre ou ferme les positions simulées
    
      CCI : l'indice du canal des matières premières, qui mesure de combien le cours s'écarte de sa moyenne récente ; sans unité, typiquement entre −200 et +200.
      CMF : le flux monétaire de Chaikin, qui mesure si l'argent entre ou sort d'une valeur ; sans unité, borné à ±1.
      le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet n'en étant qu'une copie de lecture
      le signal : le jour où la stratégie dit d'acheter ; l'achat lui-même a lieu à l'ouverture de la séance suivante
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    attendu = globals().get(nom_du_contrat)
    if attendu is None:
        return [f"contrat « {nom_du_contrat} » inconnu — il n'est pas déclaré ici"]
    ecarts = []
    for c in sorted(set(champs_vus) - set(attendu)):
        ecarts.append(f"{sens} « {c} » : HORS CONTRAT {nom_du_contrat}")
    if sens == "ECRIT":
        for c in sorted(set(attendu) - set(champs_vus)):
            ecarts.append(f"NON ÉCRIT « {c} » : le contrat {nom_du_contrat} le nomme")
    return ecarts


def _epreuves():
    """Le cas fondateur, rejoué : le contrat aurait-il vu le maillon cassé ?

    ① RÔLE — Rejouer sur le contrat d'aujourd'hui le désaccord du 12-09-2026, et
      dire s'il l'aurait vu. C'est la seule preuve que `verifier` fait son travail :
      sans elle, un contrat n'est qu'une liste de mots que personne n'a éprouvée.
    ② CONTEXTE D'APPEL — Le lancement du programme à la main, et lui seul. Aucun
      pas du circuit du soir ne l'appelle : relevé le 19-09-2026, le circuit charge
      ce fichier comme module et appelle `confronter_tous` et `fabrique_du_jour`,
      jamais les épreuves.
    ③ ENTRÉE — Aucun paramètre.
    ④ CONDITIONS D'ENTRÉE — Aucune : elle n'ouvre aucun fichier et se suffit des
      listes déclarées dans ce programme.
    ⑤ SORTIE — UNE valeur : vrai si les six épreuves passent, faux sinon. Les six
      verdicts sont affichés au passage, un par ligne.
      [rend: 1]
    ⑥ TRAITEMENT — ① présenter au contrat du signal le détecteur d'avant la
      correction, qui écrivait « date », et vérifier que « date » est dit hors
      contrat · ② vérifier que « date_signal » est dit non écrit · ③ présenter le
      détecteur corrigé et vérifier qu'aucun écart n'est rendu · ④ vérifier qu'un
      lecteur qui n'emploie que `valeur` et `date_signal` est accepté · ⑤ vérifier
      qu'un lecteur qui attend `strategie` est refusé · ⑥ vérifier qu'un nom de
      contrat inexistant est dit et non ignoré · ⑦ afficher le compte, et rendre
      vrai si les six sont passées.
    ⑦ UNITÉ — Un NOMBRE D'ÉPREUVES PASSÉES, sur six.
    ⑧ POURQUOI — Les six épreuves sont bâties sur un cas réellement survenu et non
      sur un exemple inventé : le 12-09-2026, le détecteur écrivait la clé « date »
      et le teneur de positions lisait « date_signal ». Une épreuve qui reproduit
      un défaut connu prouve que le contrôle l'aurait attrapé ; une épreuve inventée
      ne prouve que l'imagination de son auteur.
      Les épreuves ④ et ⑤ tiennent l'autre moitié de la propriété : un lecteur
      partiel est permis, un lecteur qui attend un champ absent du contrat est
      refusé. Sans elles, un contrôle qui refuserait tout resterait vert.
    ⑨ CE QUI CLOCHE —
      ① Le nombre attendu, six, est écrit à deux endroits de la fonction : dans la
      phrase affichée et dans la comparaison finale. Un chiffre qui existe ailleurs
      ne se recopie pas (R-708) : ajouter une septième épreuve sans toucher aux
      deux endroits fait rendre faux à un jeu qui passe entièrement.
      ② Le verdict porte sur un COMPTE et non sur une propriété. Le critère du
      projet est qu'un garde-fou porte sur une propriété, jamais sur un compte :
      ici, une épreuve supprimée par erreur ferait tomber le total à cinq, ce qui
      se lit comme un contrôle en échec alors que c'est une épreuve disparue.
      ③ Elle n'éprouve qu'un contrat sur onze. Les dix autres listes déclarées dans
      ce programme — positions, trades, mesures, cours maître, cours nouveaux,
      stratégies, lectures, socle, consensus, enveloppe des signaux — ne passent
      aucune épreuve, et rien ne dit qu'elles n'en passent pas.
      ④ Aucune épreuve ne sabote le contrôle lui-même. Toutes présentent des champs
      à `verifier` ; aucune ne vérifie que le jeu rougirait si `verifier` cessait de
      faire son travail.
    ⑩ EFFET — AFFICHE six lignes de verdict, puis une ligne vide et une ligne de
      compte. N'écrit aucun fichier, ne lit rien, ne touche pas au réseau.
    ⑪ TERMINAISON — Rend la main. Elle ne lève pas elle-même. Un de ses appels peut
      ne pas revenir : `verifier` lève `TypeError` si le nom de contrat demandé ne
      désigne pas une liste de textes — ce qui n'arrive sur aucun des six jeux
      qu'elle lui donne, mesuré le 19-09-2026, les six épreuves passant.
      [sort: non]
    ⑫ DÉFINITIONS
      un contrat : une des listes de noms de champs déclarées dans ce programme
      le détecteur : programmes/DETECTER_LES_SIGNAUX_GITHUB.py, qui écrit les
        signaux du jour
      le teneur de positions : programmes/TENIR_LES_POSITIONS.py, qui lit les
        signaux et ouvre ou ferme les positions simulées
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par
        GitHub Actions — collecte, versement, signaux, positions, mesure,
        surveillance.
    
      un cas : une épreuve de ce programme, c'est-à-dire un défaut déjà rencontré rejoué à l'identique pour vérifier qu'il n'est pas revenu.
      un garde-fou : une limite qui, franchie, fait cesser a la strategie de prendre position tout en continuant a la mesurer.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    bons = 0
    e = verifier("SIGNAL", ["valeur", "date", "cmf", "cci", "close"], "ECRIT")
    ok = any("date »" in x and "HORS CONTRAT" in x for x in e)
    print(f"  {'✅' if ok else '❌'} le détecteur d'hier, qui écrivait « date » : vu")
    bons += ok
    ok = any("date_signal" in x and "NON ÉCRIT" in x for x in e)
    print(f"  {'✅' if ok else '❌'} et « date_signal » manquant : vu aussi")
    bons += ok
    e2 = verifier("SIGNAL", ["valeur", "date_signal", "cmf", "cci", "close", "fiches"], "ECRIT")
    print(f"  {'✅' if not e2 else '❌'} le détecteur corrigé : aucun écart")
    bons += (not e2)
    e3 = verifier("SIGNAL", ["valeur", "date_signal"], "LU")
    print(f"  {'✅' if not e3 else '❌'} un lecteur qui n'emploie que deux champs : permis")
    bons += (not e3)
    e4 = verifier("SIGNAL", ["valeur", "strategie"], "LU")
    ok = any("strategie" in x for x in e4)
    print(f"  {'✅' if ok else '❌'} un lecteur qui attend « strategie » : refusé")
    bons += ok
    e5 = verifier("INCONNU", ["a"], "LU")
    print(f"  {'✅' if e5 else '❌'} un contrat qui n'existe pas : dit, pas ignoré")
    bons += bool(e5)
    print(f"\n  {bons}/6 épreuves passent")
    return bons == 6


if __name__ == "__main__":
    import sys
    print("CONTRATS DES FICHIERS · épreuves")
    sys.exit(0 if _epreuves() else 1)

# ═══════════════════════════════════════════════════════════════════
# LES NEUF AUTRES CONTRATS — écrits le 13-09-2026
#
# LA MÉTHODE DE LA PHOTOGRAPHIE v3 l exigeait : « ce qui se partage se déclare ». La
    # photographie est abandonnée depuis le 24-09-2026 (A-452) ; le principe reste écrit
    # dans les instructions du projet, au §7.
# Un seul fichier de liaison sur dix avait son contrat. Les neuf autres le
# reçoivent ici, RELEVÉS SUR LE FICHIER VIVANT et jamais de mémoire :
# l en-tête a été lu, le séparateur mesuré (celui qui donne le plus de
# colonnes), aucun nom n a été deviné.
#
# **CE QUE CE FICHIER N EST PAS** : il ne dit pas ce que les champs SIGNIFIENT,
# ni leur unité, ni leur domaine. Il dit leur NOM et leur ORDRE. C est le
# premier niveau, et il attrape la faute du 12-09 — un détecteur qui écrivait
# « date » quand le teneur lisait « date_signal ».
# ═══════════════════════════════════════════════════════════════════

# positions ouvertes — TENIR_LES_POSITIONS écrit, le cockpit et la mesure lisent
POSITION = [
    "strategie", "valeur", "date_signal", "date_entree",
    "prix_entree", "tp", "sl", "horizon_fin",
    "statut", "comptabilite", "regles_pre_trade", "explication",
    # UNE POSITION QUI DEVRAIT ÊTRE VENDUE MAIS DONT LES FRAIS NE SE CHIFFRENT PAS
    # (superviseur R-759, C3, 29-10-2026) : vide d'ordinaire ; sinon « AAAA-MM-JJ MOTIF :
    # raison » — le jour et le motif de la vente bloquée, et pourquoi (la liste des
    # valeurs taxées de l'année manque). La position reste OUVERTE ; la vente se refera à
    # l'identique, au bon jour et au bon prix, dès que la liste est déposée. Le radar
    # rougit sur toute position qui porte cette case.
    "frais_non_chiffrables",
]

# journal des trades clos — TENIR_LES_POSITIONS écrit, MESURER_LA_PERFORMANCE lit
# LA COMPTABILITÉ EST UNE COLONNE DEPUIS LE 27-09-2026 (défaut 3 de A-491, choix 1 de
# Jean-Luc à 21h32). Avant, elle n'était écrite que dans le texte de l'explication : la
# vente d'Unibail du 27-08 figurait deux fois par stratégie, une par comptabilité, et
# la mesure comptait les deux lignes dans chacune — « un jeton : 3 operation(s) ·
# cumul 1292.25 EUR » pour un seul trade réel à −2 796,25 €. Le teneur de positions
# remplissait bien la case, mais écrivait avec les colonnes du fichier existant, et
# `extrasaction="ignore"` la jetait sans un mot.
TRADE = [
    "strategie", "valeur", "date_entree", "prix_entree",
    "date_sortie", "prix_sortie", "motif_sortie", "pnl_net_eur",
    "prix_sortie_convention", "pnl_net_convention_eur", "comptabilite",
    "regles_pre_trade", "explication",
    # LE BARÈME QUI A PRODUIT CHAQUE MONTANT (A-550, ÉTUDE 18 A1bis, 29-10-2026) : le nom
    # d'une ligne de donnees/BAREME_FRAIS.csv. Deux colonnes, parce que la ligne
    # BUREAU_VERITAS du 27-07-2026 porte deux montants faits sous deux régimes (réel au
    # forfait de 300 €, convention au courtage de 0,15 %). Un montant ne se vérifie
    # qu'avec son barème ; les montants ne sont jamais réécrits.
    "bareme_reel", "bareme_convention",
]

# LE BARÈME DES FRAIS (A-550, ÉTUDE 18) — écrit à la main sur décision de Jean-Luc, lu par
# `programmes/MODULE_POSITIONS.py` (`cout_d_un_ordre`), seul endroit où se calcule le coût
# d'un ordre. Une ligne par élément de coût : courtage, taxe sur les transactions
# financières (« ttf »), forfait historique, frais de gestion d'un fonds coté. Taux en
# FRACTION (0,0015 vaut 0,15 %), montants et seuils en euros, dates AAAA-MM-JJ, case
# vide = sans objet (A-548). La première ligne du fichier est un commentaire « # … ».
# LA NATURE « impot_de_bourse » (A-1645, 24-12-2026) : l'impôt sur les opérations de bourse, perçu jusqu'au 31-12-2007 à
# l'achat ET à la vente. Pour elle SEULE, `taux_fraction` ET `montant_eur` sont remplis et s'ajoutent : impôt = taux ×
# valeur de l'ordre + montant (négatif pour l'abattement), une ligne par tranche (`valeur_ordre_min_eur` à
# `valeur_ordre_max_eur`). Raison : abattement et plafond tiennent ainsi dans les colonnes d'origine ; en ajouter aurait
# réécrit toutes les lignes existantes.
BAREME_FRAIS = [
    "nom_bareme", "instrument", "nature", "sens", "taux_fraction", "montant_eur",
    "valeur_ordre_min_eur", "valeur_ordre_max_eur", "debut", "fin", "source",
    "releve_le", "remarque",
]

# LES SEUILS D'EXIGENCE QUI PORTENT SUR LES FRAIS — ce ne sont PAS des tarifs (ÉTUDE 18, S11).
# Critère C8 de la grille de validation (REGISTRE) : un backtest doit avoir supposé au moins
# 0,5 % de frais par opération, en fraction. Un tarif se lit dans le barème, un seuil d'exigence
# se déclare ici avec son critère. (Jusqu'au 29-10-2026, le garde-fou des frais laissait passer tout
# nombre égal à ce seuil ; il n'exempte plus que par l'emplacement, voir juste dessous.)
SEUILS_D_EXIGENCE_SUR_LES_FRAIS = {"C8": 0.005}

# LES NOMBRES QUE LE GARDE-FOU DES FRAIS LAISSE PASSER, PAR LEUR EMPLACEMENT (superviseur R-759, C5 ④,
# 29-10-2026) : (nom du programme SANS « .py », dictionnaire, clé). Sans l'extension : écrit avec,
# le nom ferait passer ce programme pour une dépendance de ce module aux yeux de l'épreuve de la copie
# des boucles (tests/EPREUVES_DE_LA_COPIE_DES_BOUCLES_Jeu_01-10-2026.py, E1, mesuré le 29-10-2026). Jusqu'au 29-10-2026, le garde-fou laissait passer tout
# nombre ÉGAL au seuil C8 (0,005), où qu'il soit écrit : un vrai frais en dur de 0,5 % serait passé.
# Chaque ligne dit pourquoi ce nombre n'est pas un tarif.
EXEMPTIONS_DU_GARDE_FOU_DES_FRAIS = {
    # chiffre TÉMOIN de C5-EI au 26-04-2026 (mémo ETAT_REFLEXION du 27-04-2026) : les frais que son backtest
    # avait supposés, recopiés tels quels pour que le juge à huit critères retrouve 7 sur 8 — pas un tarif
    ("JUGER_SUR_8_CRITERES", "TEMOIN", "frais_pct"),
    # les frais du monde FICTIF en grappes de l'économètre (A-1380 ③), qui sert au banc des tricheurs et aux épreuves
    # du motif décalé : aucune opération réelle ne les paie — pas un tarif (défaut M-5 de Cowork, RELU 643f7175d)
    ("BANC_DES_TRICHEURS", "MONDE_EN_GRAPPES", "frais"),
}

# LE JOUR OÙ LE BARÈME RÉEL ENTRE EN SERVICE (A-550, superviseur R-759, C4, 29-10-2026). Tout
# trade VENDU ce jour-là ou après porte « REEL » dans `bareme_reel` et `bareme_convention` ; le
# radar (maillon 10bis) rougit sinon. Les étiquettes historiques (« HIST_* ») ne valent que pour
# les ventes d'avant. C'est le premier soir prévu du circuit avec le barème daté (jalon J5 du
# planning A-577) : SI LA MISE EN SERVICE GLISSE, CETTE DATE GLISSE DANS LE MÊME GESTE — un
# trade vendu entre-temps par l'ancien code n'aurait pas d'étiquette et rougirait au radar.
MISE_EN_SERVICE_DU_BAREME_REEL = "2026-10-30"

# LA LISTE ANNUELLE DES VALEURS TAXÉES (A-550) — une ligne par année et par valeur :
# `assujettie` vaut OUI ou NON, selon la liste publiée au BOFiP en décembre de l'année
# précédente. Lue par `programmes/MODULE_POSITIONS.py` (`valeur_taxee`).
# `taxee_jusqu_au` (lot L2, 27-11-2026) : pour une ligne OUI, le DERNIER jour d'achat taxé de l'année, AAAA-MM-JJ, de
# la même année ; vide = toute l'année. Un achat d'après ce jour n'est pas taxé. Raison : décision de Jean-Luc n°92 du
# 01-11-2026 à 12h44 — Peugeot (UG) taxée du 04-01 au 15-01-2021 seulement (fusion dans Stellantis), Stellantis
# (STLAP) non taxée en 2021 ; une liste par ANNÉE ne savait pas le dire. Une case remplie sur une ligne NON, ou hors
# de l'année, est refusée par `valeur_taxee` (ValueError).
VALEURS_TTF = [
    "annee", "mnemonique", "nom_usuel", "assujettie", "liste_reference", "source",
    "releve_le", "taxee_jusqu_au",
]

# LES COMPTABILITÉS ADMISES dans la colonne `comptabilite` des positions et du journal.
# Déclarées ICI une fois ; le teneur de positions et la mesure les importent (R-708 :
# deux implémentations d'une même chose divergent toujours). Une valeur hors de cette
# liste est refusée à l'écriture par le teneur, et arrête la mesure.
# un_jeton : une seule position à la fois par stratégie — ce que Jean-Luc gagnerait.
# jetons_illimites : tout signal est suivi — ce qui dit si la stratégie marche (R-604).
UN_JETON = "un_jeton"
JETONS_ILLIMITES = "jetons_illimites"
COMPTABILITES = (UN_JETON, JETONS_ILLIMITES)
# Les deux se lisent PAR LEUR NOM, jamais par leur rang dans la liste : inverser
# l'ordre de la liste ne doit rien changer (relecteur du Chat, 27-09-2026 : avec
# `UN_JETON, JETONS_ILLIMITES = COMPTABILITES`, inverser la liste appliquait la
# règle « une position à la fois » aux jetons illimités, calibrage toujours vert).

# LES CORRECTIONS DES COMPTES « UN JETON » (BACKLOG A-801, étape CORR du planning, 18-11-2026).
# SENS : un achat fait en un jeton contre la règle du départage (R-207bis : quand plusieurs valeurs signalent le
# même soir pour une stratégie, le jeton va à la plus survendue, le CCI le plus bas) est RETIRÉ des comptes un jeton
# et REMPLACÉ par l'achat que la règle donnait. Le journal des trades n'est JAMAIS réécrit : la ligne fautive y
# reste à l'octet ; elle est « marquée » par une ligne du fichier des corrections qui la recopie à l'identique, et la
# mesure de la performance la met de côté au lieu de la compter. Les jetons illimités ne sont jamais corrigés (tout
# signal y est suivi : les deux achats y sont déjà).
# DEUX FICHIERS, DEUX AUTEURS :
#  · CE QUI EST DÉCIDÉ s'écrit ICI, à la main, une entrée par décision de Jean-Luc : la stratégie, la séance du
#    signal, la valeur retirée, la valeur que sa décision nomme, la trace des signaux du soir (commit du dépôt et
#    chemin), et la décision avec ses mots. Rien n'y est chiffré.
#  · CE QUI SE CALCULE est ÉCRIT PAR UN PROGRAMME, `programmes/CORRIGER_LES_COMPTES_UN_JETON.py`, dans
#    `donnees/corrections_des_comptes_un_jeton.csv` : la copie à l'octet de la ligne retirée, et la ligne de
#    remplacement rejouée par la tenue des positions du soir (`TENIR_LES_POSITIONS.tenir` : départage, achat à
#    l'ouverture de la séance qui suit le signal, objectif, stop et échéance de la fiche, frais du barème daté lus
#    par `MODULE_POSITIONS`). R-728 : ce qui se calcule ne s'écrit jamais à la main.
# Le cas fondateur, A-801 : le soir du 20-10-2026, la stratégie C5E10-OBS-V1 a signalé ENGIE (CCI −57,03) et EIFFAGE
# (CCI −166,47) ; le circuit, qui ne départageait pas encore, a donné le jeton à ENGIE (2e de l'univers) au lieu
# d'EIFFAGE (5e, la plus survendue). La réparation R-207bis est installée sur main depuis le 16-11-2026 (8313ee33).
CORRECTIONS_UN_JETON_DECIDEES = [
    {"action": "A-801",
     "strategie": "C5E10-OBS-V1",
     "seance_du_signal": "2026-10-20",
     # la trace des signaux de ce soir-là : le fichier des signaux tel que le circuit l'a écrit et poussé le
     # 20-10-2026 à 21h59 (Paris), relu au dépôt par `git show` ; le programme refuse s'il ne le retrouve pas
     "signaux_du_soir": "553c2fd26aaf9be3e12e3e3347a46a791fbd84d3:donnees/signaux_du_jour.json",
     # LA FICHE DU SOIR DU SIGNAL, désignée par son EMPREINTE et jamais par sa place au registre (F3 de la relecture
     # de Cowork du 19-11-2026, A-924) : `empreinte_d_une_fiche` sur les cases qui font le rejeu. Mesurée le
     # 20-11-2026 à 01h51 (Paris) : la même sur la ligne C5E10-OBS-V1 du registre au commit des signaux (553c2fd2) et
     # sur celle de main aa384a7c. Une ligne AJOUTÉE plus tard à cette fiche ne change donc pas le rejeu.
     "empreinte_de_la_fiche": "ab897d8a05c3073d",
     "valeur_retiree": "ENGIE",
     # la valeur que la décision NOMME ; le programme la RETROUVE par le rejeu, et refuse si la règle en donne une autre
     "valeur_nommee_par_la_decision": "EIFFAGE",
     # les champs sur lesquels la ligne du journal doit égaler la ligne retirée (superviseur R-759 du 18-11-2026,
     # D2 : « prix, dates, motif, pnl ») ; `explication`, `regles_pre_trade` et les colonnes de barème n'y sont pas :
     # une note ajoutée à la ligne ENGIE ne doit pas faire sauter la correction
     "champs_compares": ("date_entree", "prix_entree", "date_sortie", "prix_sortie", "motif_sortie", "pnl_net_eur",
                         "prix_sortie_convention", "pnl_net_convention_eur"),
     "decision": "Jean-Luc, 15-11-2026 à 12h29, à « 1 on la garde, marquée · 2 on la retire des comptes » : « on le "
                 "retire des comptes, mais du coup tu fais bien l'achat d'Eiffage » (dictée : « phages » = Eiffage)"},
]
CORRECTIONS_UN_JETON = "donnees/corrections_des_comptes_un_jeton.csv"
NOM_DES_CORRECTIONS_UN_JETON = CORRECTIONS_UN_JETON.rsplit("/", 1)[-1]
GESTE_RETIREE = "RETIREE_DES_COMPTES_UN_JETON"
GESTE_AJOUTEE = "AJOUTEE_PAR_LA_REGLE"
# les colonnes : l'action du BACKLOG, le geste, les colonnes du journal des trades TELLES QUELLES (contrat TRADE,
# même ordre), et la cause en une phrase.
CORRECTION_UN_JETON = ["action", "geste"] + TRADE + ["cause"]
# L'IDENTITÉ D'UNE LIGNE DU JOURNAL, clé de la correction ET du cockpit (superviseur R-759 du 18-11-2026, D2) : la ligne
# visée est (stratégie, comptabilité « un jeton », valeur, jour d'achat) ; son JUMEAU est la même identité en jetons
# illimités — le circuit écrit les deux ensemble, une par comptabilité.
IDENTITE_D_UNE_LIGNE_DU_JOURNAL = ("strategie", "comptabilite", "valeur", "date_entree")
# LES CASES D'UNE FICHE QUI FONT LE REJEU d'une correction (F3, A-924) : l'identifiant, l'univers (quelles valeurs
# reçoivent le signal), l'objectif, le stop et l'horizon (comment la position se vend). Les autres cases (note,
# compteur, statut…) changent sans changer l'achat ni la vente rejoués.
CASES_DE_L_EMPREINTE_D_UNE_FICHE = ("id", "univers", "tp", "sl", "horizon")


def empreinte_d_une_fiche(ligne):
    """Rend l'empreinte d'une ligne du registre des stratégies sur les cases qui font le rejeu d'une correction.

    ① RÔLE — Désigner une fiche par une propriété STABLE, son contenu utile, et non par sa place au registre.
    ② CONTEXTE D'APPEL — `ligne_du_registre_par_empreinte`, ici, pour `fiche_de_la_decision` de
      `programmes/CORRIGER_LES_COMPTES_UN_JETON.py` (depuis le 21-12-2026 ; avant, `fiche_de_la_decision`
      l'appelait elle-même) ; l'épreuve `tests/EPREUVES_DE_LA_CORRECTION_UN_JETON_Mer_18-11-2026.py`.
    ③ ENTRÉE — `ligne` : un dictionnaire {colonne : texte}, une ligne du registre.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : seize caractères hexadécimaux, le début du SHA-256 des cases
      `CASES_DE_L_EMPREINTE_D_UNE_FICHE`, dans cet ordre, jointes par le séparateur d'unité (U+001F), une case absente
      valant le texte vide. Exemple réel : la ligne C5E10-OBS-V1 du 20-10-2026 rend « ab897d8a05c3073d ».
      [rend: 1]
    ⑥ TRAITEMENT — Joindre les cases, encoder en UTF-8, hacher, garder seize caractères.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — F3 de la relecture de Cowork du 19-11-2026 (A-924) : le rejeu prenait la DERNIÈRE ligne de la fiche ;
      une ligne ajoutée plus tard (univers, seuils) l'aurait fait diverger sans que la correction soit fausse. Le
      registre ne fait qu'ajouter des lignes (R-727) : la ligne désignée par l'empreinte y reste.
    ⑨ CE QUI CLOCHE — Les cases sont hachées telles qu'écrites : « +4.0% » et « +4% » donnent deux empreintes. Une
      ligne RÉÉCRITE sur place (et non ajoutée) dans l'une de ces cases fait perdre la fiche : le rejeu s'arrête alors
      (code 2 de l'épreuve), il ne se trompe pas.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    import hashlib as _hashlib
    texte = "\x1f".join((ligne.get(c) or "") for c in CASES_DE_L_EMPREINTE_D_UNE_FICHE)
    return _hashlib.sha256(texte.encode("utf-8")).hexdigest()[:16]


class CorrectionUnJetonImpossible(ValueError):
    """Une correction des comptes un jeton ne peut pas s'appliquer telle qu'elle est déclarée.

    ① RÔLE — Nommer la seule panne que lève `appliquer_les_corrections_un_jeton`, pour que la mesure l'attrape seule.
    ② CONTEXTE D'APPEL — Levée par `appliquer_les_corrections_un_jeton` ; attrapée par la mesure de la performance.
    ③ ENTRÉE — Le message, qui dit quelle ligne ou quelle déclaration ne tient pas.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une correction qui ne retrouve pas sa ligne ne doit jamais être sautée en silence : la mesure
      compterait alors l'achat retiré ET son remplacement, ou aucun des deux.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """


def journal_couvre(operations, date_de_reference):
    """Dit si un journal couvre un jour : au moins une ligne achetée ou vendue ce jour-là ou après.

    ① RÔLE — Distinguer un journal ARRÊTÉ AVANT le trade corrigé (un témoin figé, par exemple) d'un journal qui
      devrait le porter.
    ② CONTEXTE D'APPEL — `appliquer_les_corrections_un_jeton`, quand ni la ligne visée ni son jumeau ne sont au journal.
    ③ ENTRÉE — `operations` : les lignes du journal (dictionnaires, colonnes `date_entree` et `date_sortie`) ·
      `date_de_reference` : un jour AAAA-MM-JJ, le jour d'achat de la ligne retirée lu dans le fichier des corrections.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai si au moins une date d'achat ou de vente est ≥ `date_de_reference`.
      [rend: 1]
    ⑥ TRAITEMENT — ① refuser une date de référence illisible · ② lire TOUTES les dates d'achat et de vente ; une date
      vide ou illisible lève · ③ comparer leur maximum à la référence (dates ISO : l'ordre du texte est celui des
      jours ; le résultat ne dépend pas de l'ordre des lignes).
    ⑦ UNITÉ — Jours calendaires, textes AAAA-MM-JJ.
    ⑧ POURQUOI — Superviseur R-759 du 18-11-2026, verdict sur le témoin du 27-09-2026 de
      `tests/EPREUVES_DES_COMPTABILITES_Dim_27-09-2026.py` (qui n'a aucune ligne ENGIE et que la mesure arrêtait) :
      « la correction est « sans objet » si le journal ne couvre pas la date du trade corrigé […] au moins une ligne
      a une date_entree ou une date_sortie ≥ 2026-10-21, calculé sur toutes les lignes […] ; une date illisible ou
      vide fait ARRÊTER ; la date de référence se lit dans donnees/corrections_des_comptes_un_jeton.csv ».
    ⑨ CE QUI CLOCHE — LIMITE ADMISE (superviseur R-759 du 18-11-2026 à 16h22, sur N1 du relecteur du tour 5) : la
      couverture se juge sur les SEULES dates du journal, et AVANT de regarder si c'est le vrai journal. Un VRAI journal
      (`donnees/claude_journal_trades.csv` de la racine mesurée) TRONQUÉ avant la date de la ligne retirée (le
      2026-10-21 pour A-801), ou VIDÉ jusqu'à son en-tête (aucune date : `bool(dates)` rend faux), rend donc la
      correction SANS OBJET : la mesure finit en code 0, avec une simple ALERTE. Cas mesuré par le relecteur le
      18-11-2026 : le vrai journal réduit à ses 7 lignes d'avant le 21-10 (les 9 autres retirées) → code 0, ALERTE « SANS
      OBJET » (le journal vidé n'a pas été rejoué par la mesure entière). Cas particulier, celui du superviseur au tour
      5 : un journal arrêté entre le 29-10 et le 01-11-2026 n'a que les deux lignes ENGIE comme lignes ≥ 21-10 ; en les
      effaçant, on le ferait passer pour « non couvrant ». Aucune garde générale ne protège aujourd'hui le journal des
      trades contre une perte de lignes — `programmes/TENIR_LES_POSITIONS.py` l'avoue à son ⑨ : « une interruption
      laisse un journal tronque, et rien ne le detecterait au passage suivant ». Le remède n'est pas ici : action
      BACKLOG « garde : le journal des trades ne perd aucune ligne » (A-908, consignée le 18-11-2026).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève `CorrectionUnJetonImpossible` sur une date vide ou illisible.
      [sort: non]
    """
    import datetime as _dt

    def _jour(x, ou):
        """Rend un jour AAAA-MM-JJ lisible tel quel, ou lève.

        ① RÔLE — Lire une date du journal ou la date de référence.
        ② CONTEXTE D'APPEL — `journal_couvre`.
        ③ ENTRÉE — `x` : le texte · `ou` : d'où il vient, pour le message.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le texte AAAA-MM-JJ.
          [rend: 1]
        ⑥ TRAITEMENT — Dix caractères, et `date.fromisoformat` accepte.
        ⑦ UNITÉ — Jours.
        ⑧ POURQUOI — « une date illisible ou vide fait ARRÊTER » (superviseur R-759, 18-11-2026).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main ; lève `CorrectionUnJetonImpossible`.
          [sort: non]
        """
        try:
            if len(x) != 10:
                raise ValueError
            return _dt.date.fromisoformat(x).isoformat()
        except ValueError:
            raise CorrectionUnJetonImpossible("date %r illisible (%s) : la couverture du journal ne se calcule pas"
                                              % (x, ou))
    ref = _jour(date_de_reference, "date de référence du fichier des corrections")
    dates = [_jour((o.get(c) or "").strip(), "%s d'une ligne du journal" % c)
             for o in operations for c in ("date_entree", "date_sortie")]
    return bool(dates) and max(dates) >= ref


def verifier_la_ligne_ajoutee(decision, retiree, ajoutee, operations):
    """Refuse la ligne AJOUTÉE du fichier des corrections si le journal des trades ne la porte pas en jetons illimités.

    ① RÔLE — Garder, le soir, la ligne que la mesure va compter à la place de la ligne retirée : elle doit être la
      même que l'achat que le circuit a réellement suivi en jetons illimités.
    ② CONTEXTE D'APPEL — `appliquer_les_corrections_un_jeton`, une fois par décision, quand la ligne visée est au
      journal et égale à la ligne retirée, juste avant le remplacement ; `bloc_journal` du générateur du cockpit
      (programmes/GENERATEUR_COCKPIT_Sam_15-08-2026_21h50.py), sous chaque ligne retirée, avant de l'afficher — le
      cockpit est publié AVANT la mesure du soir (S1 du superviseur R-759, 20-11-2026) ; les épreuves.
    ③ ENTRÉE — `decision` : une entrée de `CORRECTIONS_UN_JETON_DECIDEES` · `retiree`, `ajoutee` : les deux lignes
      du fichier des corrections (dictionnaires) · `operations` : les lignes du journal des trades.
    ④ CONDITIONS D'ENTRÉE — La comptabilité et la stratégie de `ajoutee` ont déjà été contrôlées (« un_jeton », celle
      de la décision).
    ⑤ SORTIE — Aucune valeur : elle rend la main, ou elle lève.
      [rend: rien]
    ⑥ TRAITEMENT — ① la valeur ajoutée est celle que la décision NOMME (`valeur_nommee_par_la_decision`) · ② elle est
      achetée le même jour que la ligne retirée (le même signal donne les deux achats, à l'ouverture du lendemain) ·
      ③ le journal porte EXACTEMENT une ligne JUMELLE : même stratégie, comptabilité jetons illimités, même valeur,
      même jour d'achat (`IDENTITE_D_UNE_LIGNE_DU_JOURNAL`) · ④ la jumelle égale la ligne ajoutée sur les
      `champs_compares` de la décision (prix, dates, motif, résultats nets).
    ⑦ UNITÉ — Textes tels qu'écrits (euros, dates AAAA-MM-JJ).
    ⑧ POURQUOI — F1 de la relecture de Cowork du 19-11-2026 (RELU 21ff6013, A-924) : la ligne ajoutée était recopiée
      sans contrôle ; mesuré par Cowork sur la VRAIE ligne EIFFAGE, un résultat net porté de 3294.00 à 32940.00, ou
      EIFFAGE remplacée par LVMH, passaient la mesure du soir en code 0. Le circuit du soir n'appelle jamais
      `programmes/CORRIGER_LES_COMPTES_UN_JETON.py` : sans cette garde, rien ne prouve le soir que le fichier est le
      calcul (R-728). La jumelle existe parce que les jetons illimités suivent TOUT signal : l'achat que la règle
      donnait y est déjà, écrit par le circuit (le ④bis de `confronter`, dans CORRIGER, confronte le rejeu à la même
      ligne). Réparation suggérée par Cowork, appliquée telle quelle.
    ⑨ CE QUI CLOCHE — Les colonnes hors `champs_compares` de la ligne ajoutée (`explication`, `regles_pre_trade`,
      `bareme_reel`, `bareme_convention`) ne sont pas gardées : la mesure ne compte pas avec elles, et le cockpit ne
      les affiche pas pour cette ligne. Une décision dont l'achat de remplacement n'aurait PAS de jumelle en jetons
      illimités (une stratégie qui ne tiendrait qu'un jeton) ne pourrait pas s'appliquer : la mesure s'arrêterait ;
      aucune n'existe aujourd'hui.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève `CorrectionUnJetonImpossible` à la première condition qui ne tient pas.
      [sort: non]
    """
    a = decision["action"]
    quoi = "%s · %s · entrée %s" % (ajoutee.get("strategie"), ajoutee.get("valeur"), ajoutee.get("date_entree"))
    if (ajoutee.get("valeur") or "") != decision["valeur_nommee_par_la_decision"]:
        raise CorrectionUnJetonImpossible("%s : la ligne ajoutée porte %r, la décision nomme %r"
                                          % (a, ajoutee.get("valeur"), decision["valeur_nommee_par_la_decision"]))
    if (ajoutee.get("date_entree") or "") != (retiree.get("date_entree") or ""):
        raise CorrectionUnJetonImpossible("%s : la ligne ajoutée est achetée le %r, la ligne retirée le %r ; le même "
                                          "signal donne les deux achats le même jour"
                                          % (a, ajoutee.get("date_entree"), retiree.get("date_entree")))
    jumelle = tuple(JETONS_ILLIMITES if c == "comptabilite" else (ajoutee.get(c) or "")
                    for c in IDENTITE_D_UNE_LIGNE_DU_JOURNAL)
    trouvees = [o for o in operations if tuple((o.get(c) or "") for c in IDENTITE_D_UNE_LIGNE_DU_JOURNAL) == jumelle]
    if len(trouvees) != 1:
        raise CorrectionUnJetonImpossible("%s : la ligne ajoutée %s a %d jumelle(s) en jetons illimités au journal, "
                                          "attendu exactement une" % (a, quoi, len(trouvees)))
    ecarts = [c for c in decision["champs_compares"] if (trouvees[0].get(c) or "") != (ajoutee.get(c) or "")]
    if ecarts:
        raise CorrectionUnJetonImpossible("%s : la ligne ajoutée %s diffère de sa jumelle en jetons illimités au "
                                          "journal sur %s — le fichier des corrections n'est pas le calcul"
                                          % (a, quoi, ", ".join(ecarts)))


def appliquer_les_corrections_un_jeton(operations, chemin, vrai_journal):
    """Rend les opérations du journal corrigées en un jeton : la ligne retirée mise de côté, son remplacement à sa place.

    ① RÔLE — LE SEUL ENDROIT où les corrections décidées des comptes un jeton s'appliquent aux opérations lues au
      journal des trades, avant tout comptage.
    ② CONTEXTE D'APPEL — `main` de `programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py`, une fois, juste après
      son calibrage ; l'épreuve `tests/EPREUVES_DE_LA_CORRECTION_UN_JETON_Mer_18-11-2026.py`.
    ③ ENTRÉE — `operations` : les lignes du journal, lues en dictionnaires (clés du contrat TRADE) · `chemin` : le
      chemin du fichier des corrections (`CORRECTIONS_UN_JETON`), ou None s'il est introuvable · `vrai_journal` : vrai
      si les opérations viennent de `donnees/claude_journal_trades.csv` de la racine mesurée.
    ④ CONDITIONS D'ENTRÉE — Le fichier, s'il est donné, porte exactement les colonnes CORRECTION_UN_JETON.
    ⑤ SORTIE — QUATRE valeurs : la NOUVELLE liste des opérations (la liste reçue n'est pas modifiée) ; la liste des
      lignes retirées, chacune un dictionnaire de la ligne du fichier ; la liste des lignes ajoutées, de même forme ;
      la liste des actions SANS OBJET (ni la ligne visée ni son jumeau, dans un journal qui ne couvre pas leur jour
      ou qui n'est pas le vrai).
      [rend: 4]
    ⑥ TRAITEMENT — ① aucune décision déclarée et aucun fichier : rendre les opérations telles quelles · ② une
      décision déclarée sans fichier : lever · ③ lire le fichier et confronter son en-tête au contrat · ④ chaque ligne :
      action déclarée, geste connu, comptabilité « un_jeton », stratégie celle de la décision · ⑤ chaque décision
      déclarée a EXACTEMENT une ligne retirée et une ligne ajoutée · ⑥ chercher au journal la ligne VISÉE (identité
      `IDENTITE_D_UNE_LIGNE_DU_JOURNAL` de la ligne retirée) et son JUMEAU (même identité, jetons illimités) ; une clé
      en double → lever · ⑦ visée présente : elle doit égaler la ligne retirée sur les `champs_compares` de la
      décision, sinon lever ; la ligne ajoutée doit passer `verifier_la_ligne_ajoutee` (valeur nommée, même jour
      d'achat, une jumelle en jetons illimités au journal, égale sur les mêmes champs ; F1 d'A-924), sinon lever ;
      la remplacer, à son rang, par la ligne ajoutée (ses colonnes TRADE) · ⑧ visée absente
      et jumeau présent → lever (ligne effacée) · ⑨ les deux absentes : si le journal couvre le jour d'achat de la
      ligne retirée (`journal_couvre`, date lue dans le fichier) → lever sur le vrai journal, SANS OBJET sinon ; s'il ne
      le couvre pas (journal antérieur, témoin figé) → SANS OBJET ; une date illisible → lever.
    ⑦ UNITÉ — Des lignes du journal ; les montants restent les textes écrits (euros), sans conversion.
    ⑧ POURQUOI — Décision de Jean-Luc du 15-11-2026 à 12h29 (BACKLOG A-801) : l'achat ENGIE du 21-10-2026, fait en un
      jeton contre R-207bis, est « retiré des comptes », « mais du coup tu fais bien l'achat d'Eiffage ». Le journal ne
      se réécrit jamais : la correction vit à côté, la mesure la lit. Superviseur R-759 du 18-11-2026 (D2, verdict
      appliqué tel quel) : « Reconnaître la ligne à son identité […] ; cible là → correction ; cible absente et jumeau
      là → ARRÊT ; « les deux manquent » ne vaut « sans objet » que pour un journal qui n'est PAS
      donnees/claude_journal_trades.csv de la racine mesurée ; sur le vrai journal, ARRÊT ; la comparaison ne porte que
      sur les champs déclarés par la décision (prix, dates, motif, pnl) ; une clé en double ARRÊTE. » Cas réel qui l'a
      motivé : la première forme hachait les 8 premières lignes du journal ; une note ajoutée à la ligne 8 la rendait
      « sans objet » et ENGIE était recomptée.
    ⑨ CE QUI CLOCHE — Une épreuve qui fabrique son journal À LA PLACE du vrai, dans une copie du dépôt (E20 de
      `tests/EPREUVES_DU_BAREME_DES_FRAIS_Jeu_29-10-2026.py`), est un « vrai journal » pour cette règle : la mesure s'y
      arrête. Seule la mesure de la performance compte avec les corrections : le radar et le message du soir lisent
      le journal brut ; le cockpit dit la ligne retirée sans recompter, et n'affiche la ligne ajoutée qu'après
      `verifier_la_ligne_ajoutee`.
    ⑩ EFFET — Lit le fichier des corrections ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève `CorrectionUnJetonImpossible` pour toute correction qui ne tient pas, et
      OSError si le fichier ne se lit pas. Aucun appel qui ne revienne pas.
      [sort: non]
    """
    import csv as _csv
    decisions = {d["action"]: d for d in CORRECTIONS_UN_JETON_DECIDEES}
    if chemin is None:
        if decisions:
            raise CorrectionUnJetonImpossible(
                "%s introuvable alors que %d correction(s) sont décidées (%s) : sans lui, l'achat retiré serait compté"
                % (NOM_DES_CORRECTIONS_UN_JETON, len(decisions), ", ".join(sorted(decisions))))
        return list(operations), [], [], []
    with open(chemin, encoding="utf-8", newline="") as f:
        lecteur = _csv.DictReader(f)
        entete = list(lecteur.fieldnames or [])
        lignes = list(lecteur)
    if entete != CORRECTION_UN_JETON:
        raise CorrectionUnJetonImpossible("%s : en-tête %r, attendu le contrat CORRECTION_UN_JETON %r"
                                          % (NOM_DES_CORRECTIONS_UN_JETON, entete, CORRECTION_UN_JETON))
    par_action = {}
    for n, l in enumerate(lignes, start=2):
        a, g = l.get("action"), l.get("geste")
        if a not in decisions:
            raise CorrectionUnJetonImpossible("ligne %d : action %r non déclarée dans CORRECTIONS_UN_JETON_DECIDEES" % (n, a))
        if g not in (GESTE_RETIREE, GESTE_AJOUTEE):
            raise CorrectionUnJetonImpossible("ligne %d : geste %r inconnu" % (n, g))
        if l.get("comptabilite") != UN_JETON:
            raise CorrectionUnJetonImpossible("ligne %d : comptabilité %r ; seule %r se corrige"
                                              % (n, l.get("comptabilite"), UN_JETON))
        if l.get("strategie") != decisions[a]["strategie"]:
            raise CorrectionUnJetonImpossible("ligne %d : stratégie %r, la décision %s porte sur %r"
                                              % (n, l.get("strategie"), a, decisions[a]["strategie"]))
        par_action.setdefault(a, {}).setdefault(g, []).append(l)
    for a in decisions:
        gestes = par_action.get(a, {})
        if len(gestes.get(GESTE_RETIREE, [])) != 1 or len(gestes.get(GESTE_AJOUTEE, [])) != 1:
            raise CorrectionUnJetonImpossible(
                "%s : %d ligne(s) retirée(s) et %d ajoutée(s) dans %s ; attendu exactement une de chaque"
                % (a, len(gestes.get(GESTE_RETIREE, [])), len(gestes.get(GESTE_AJOUTEE, [])), NOM_DES_CORRECTIONS_UN_JETON))
    corrigees = list(operations)
    retirees, ajoutees, sans_objet = [], [], []
    for a, dec in decisions.items():
        r = par_action[a][GESTE_RETIREE][0]
        aj = par_action[a][GESTE_AJOUTEE][0]
        cle = tuple((r.get(c) or "") for c in IDENTITE_D_UNE_LIGNE_DU_JOURNAL)
        jumeau = tuple(JETONS_ILLIMITES if c == "comptabilite" else (r.get(c) or "")
                       for c in IDENTITE_D_UNE_LIGNE_DU_JOURNAL)
        cles = [tuple((o.get(c) or "") for c in IDENTITE_D_UNE_LIGNE_DU_JOURNAL) for o in corrigees]
        vises = [i for i, k in enumerate(cles) if k == cle]
        jumeaux = [i for i, k in enumerate(cles) if k == jumeau]
        quoi = "%s · %s · entrée %s" % (r.get("strategie"), r.get("valeur"), r.get("date_entree"))
        if len(vises) > 1 or len(jumeaux) > 1:
            raise CorrectionUnJetonImpossible("%s : clé en double au journal (%s : %d ligne(s) un jeton, %d en jetons "
                                              "illimités)" % (a, quoi, len(vises), len(jumeaux)))
        if not vises:
            if jumeaux:
                raise CorrectionUnJetonImpossible("%s : la ligne un jeton %s est absente du journal alors que son "
                                                  "jumeau en jetons illimités y est — ligne effacée" % (a, quoi))
            # LE JOURNAL COUVRE-T-IL LE JOUR DU TRADE CORRIGÉ ? (superviseur R-759 du 18-11-2026, témoin du 27-09) : la
            # date de référence est celle de la ligne retirée, LUE dans le fichier des corrections, jamais écrite ici
            if journal_couvre(corrigees, r.get("date_entree") or ""):
                if vrai_journal:
                    raise CorrectionUnJetonImpossible("%s : ni la ligne un jeton %s ni son jumeau ne sont au vrai "
                                                      "journal des trades, qui couvre pourtant le %s"
                                                      % (a, quoi, r.get("date_entree")))
            sans_objet.append(a)          # journal antérieur au trade, ou AUTRE journal : la correction ne le concerne pas
            continue
        ecarts = [c for c in dec["champs_compares"] if (corrigees[vises[0]].get(c) or "") != (r.get(c) or "")]
        if ecarts:
            raise CorrectionUnJetonImpossible("%s : la ligne un jeton %s diffère au journal sur %s — le journal a changé "
                                              "sous la correction" % (a, quoi, ", ".join(ecarts)))
        # LA LIGNE AJOUTÉE SE VÉRIFIE AVANT D'ÊTRE COMPTÉE (F1 de la relecture de Cowork du 19-11-2026, A-924)
        verifier_la_ligne_ajoutee(dec, r, aj, corrigees)
        corrigees[vises[0]] = {c: aj.get(c, "") for c in TRADE}
        retirees.append(r)
        ajoutees.append(aj)
    return corrigees, retirees, ajoutees, sans_objet

# historique des mesures, empilé jamais écrasé — MESURER écrit, le cockpit lit
MESURE = [
    "date_mesure", "strategie", "comptabilite", "etat",
    "n_operations", "gagnantes", "taux_reussite", "borne_basse_wilson",
    "point_mort", "verdict_c7", "cumul_net_eur", "esperance_eur",
    "facteur_profit", "serie_en_cours", "pertes_consecutives", "pire_chute_pct",
    "pire_chute_eur", "compteur", "seuil", "conformite_promis",
    "voyant_c7", "voyant_pertes", "voyant_chute", "temoin_permanent",
    "temoin_miroir", "rapport_gain_secousses", "source_calibrage",
]

# l historique des cours qui grandit — TENIR_L_HISTORIQUE écrit, tout le reste lit ;
# le même contrat pour l'historique long réparé (A-539) : REPARER_L_HISTORIQUE_LONG écrit,
# CONTROLER_L_HISTORIQUE_LONG lit — rien n'en est versé au maître sans décision de Jean-Luc
COURS_MAITRE = [
    "valeur", "date", "open", "high",
    "low", "close", "volume", "source",
]

# L'OPTION DE A-748 (E2c, 12 et 13-11-2026) : donnees/sources_societes_sorties/COURS_DE_REMPLACEMENT_DES_TROUS.csv,
# écrit par etudes/VINGT_ANS_PAR_YAHOO_Dim_08-11-2026/programmes/ecrire_les_remplacements_des_trous.py, lu par
# ASSEMBLER_LES_VINGT_ANS (`lire_les_cours_recoupes`) et par son épreuve. Les colonnes du maître, puis `retenue` (« oui »
# ou « non »), `decision` (la décision qui retient la ligne, vide pour « non ») et `preuve`. Exemple : ALO, 2006-07-17,
# … , « oui », « A-748 · décision de Jean-Luc du 12-11-2026 à 23h47 », « rapport SOURCE_DES_28_COURS_ALO_LI … ».
COURS_DE_REMPLACEMENT_DES_TROUS = COURS_MAITRE + ["retenue", "decision", "preuve"]

# LES SOURCES ADMISES dans la huitième colonne du maître — TENIR_L_HISTORIQUE refuse
# toute autre valeur. Cassure de Cowork du 24-09-2026 : une ligne versée avec la source
# « n_importe_quoi » entrait au maître sans un mot. Une source nouvelle s'ajoute ICI,
# sur décision de Jean-Luc, et nulle part ailleurs (R-708).
# CHAQUE SOURCE A SA PÉRIODE, bornes incluses, None = sans borne. Mesuré le 24-09-2026
# dans le maître : google du 2024-01-02 au 2026-09-08, abc à partir du 2026-09-09 —
# date de la bascule de la collecte vers ABC Bourse ; euronext, la bourse elle-même,
# publie tout le passé qu'on lui demande. Relecture de l'agent indépendant du Chat,
# 24-09-2026 : une ligne « abc » datée de 2023 entrait au maître.
SOURCES_ADMISES = {
    "google": (None, "2026-09-08"),
    "abc": ("2026-09-09", None),
    "euronext": (None, None),
}

# la collecte du soir — COLLECTER_ABC écrit, TENIR_L_HISTORIQUE lit
COURS_NOUVEAUX = [
    "valeur", "date", "open", "high",
    "low", "close", "volume",
]

# LES CONTRATS D'UN FICHIER DE COURS — les en-têtes qu'accepte programmes/LIRE_LES_COURS.py, le lecteur unique
# (R-111). Le fichier maître et l'historique long portent huit colonnes (COURS_MAITRE, la huitième dit la source) ;
# l'arrivée du soir (claude_cours_nouveaux.csv) et la référence Google (cac40_ohlcv.csv) en portent sept, sans source
# (COURS_NOUVEAUX), mesuré le 11-10-2026. Relecture de Cowork du 11-10-2026 (e183c98) : le lecteur refusait ces deux
# fichiers. Un fichier de cours nouveau se déclare ICI, une fois (R-708).
CONTRATS_DE_COURS = (COURS_MAITRE, COURS_NOUVEAUX)

# LES FICHIERS DE COURS FIGÉS — qu'aucun programme ne change plus : {chemin depuis la racine du dépôt : {"fin" : sa
# dernière séance, "sha256" : l'empreinte du fichier entier}}. Un fichier figé est attendu jusqu'à la date DÉCLARÉE ici,
# même quand l'appelant demande plus loin : les séances d'après ne sont pas des trous ; une fin tronquée reste un trou,
# et crie ; une empreinte différente dit « FICHIER FIGÉ MODIFIÉ » (relecture de Cowork du 12-10-2026, 81998cc : une
# clôture de Vinci augmentée de 10 % au milieu de la référence passait à « SIGNALÉ : 0 » ; et une date de fin donnée
# par l'appelant ramenait les 65 « trous de tout le marché »). La clé est le CHEMIN, pas le seul nom : relecture indépendante du
# 12-10-2026, une copie du maître amputée de cinq séances, posée sous archives/cac40_ohlcv.csv, se taisait. Relecture de Cowork du 12-10-2026 (108efa5) :
# lue par le module, la référence Google (arrêtée au 10-07-2026, Google mort le 10-09-2026) sortait 65 « trous de tout
# le marché » du 13-07 au 09-10-2026. FIGÉ SE DÉCLARE, IL NE SE DÉDUIT PAS : un fichier dont toutes les valeurs
# s'arrêtent le même jour, c'est aussi le maître quand la collecte du soir tombe pour tout le monde — et celui-là doit
# crier (A-441 : un rapport vieux de cinq jours, et rien ne le signalait). Un fichier ne s'ajoute ici que figé pour de
# bon, sur décision écrite : cac40_ohlcv.csv reste intact, c'est la référence validée contre FactSet (instructions du
# projet, § 10).
# Le témoin du golden est figé par définition (le jeu de données de sa prise, 01-08-2026). Mesuré le 12-10-2026 : la
# date la plus tardive des deux fichiers est le 2026-07-10 ; les empreintes sont celles de sha256sum sur ces fichiers
# (celle du témoin commence comme l'empreinte que le golden porte, e472c09da5679ec3).
# LES FICHIERS DE COURS INCRÉMENTS — ce qui arrive avant d'être versé, pas un historique : chaque valeur n'y est
# attendue qu'à partir de sa propre première barre, jamais depuis son entrée dans l'indice. Relecture indépendante du
# 12-10-2026 (pièce B) : l'arrivée du soir, où 10 valeurs commencent le 13-07-2026 et 30 le 31-07-2026, sortait 420
# « trous » que le maître couvre (ACCOR : 14 barres du 13 au 30-07-2026, source euronext). Un fichier de cours qui
# n'est ni ici ni figé est un historique : il doit couvrir, dès sa première date, chaque valeur alors dans l'indice.
FICHIERS_DE_COURS_INCREMENTS = ("donnees/claude_cours_nouveaux.csv",)

# LES FICHIERS DE COURS AU COURS BRUT DE PARIS (15-11-2026, plan V7 étape LU ③, BACKLOG A-713 ③) : chaque ligne y porte
# le cours tel que coté ce jour-là, jamais corrigé des opérations sur titre postérieures. Pour eux SEULS, le juge des
# stratégies calcule sur la courbe corrigée de R-108 ② (programmes/COURBE_DES_CALCULS.py : prix × facteurs des opérations
# postérieures, volume ÷ ces facteurs) ; le vrai cours reste ce que le lecteur rend (R-108 ①). Le témoin des 20 ans est
# au cours brut PAR CONSTRUCTION : l'assemblage (ASSEMBLER_LES_VINGT_ANS.assembler) ramène au brut les lignes « google »
# qu'une opération postérieure touche, et refuse celles dont le facteur est inconnu. Ni le maître ni la référence Google
# n'y sont : leurs lignes « google » sont déjà corrigées par Google, et leur appliquer les facteurs une seconde fois
# fabriquerait une marche (AIR LIQUIDE 2024-06-10 au maître, relecteur LU tour 1 du 12-11-2026, B2). Une NATURE SE
# DÉCLARE, ELLE NE SE DEVINE PAS dans les lignes. Écrit À LA MAIN : un témoin figé demain s'y ajoute à son gel
# (l'assemblage ne le fait pas encore — BACKLOG).
FICHIERS_DE_COURS_AU_COURS_BRUT = (
    # 03-12-2026, lot M2 (E3-TEMOIN-20-ANS, tri des questions ligne 15) : le témoin du 13-11 est passé en archives/,
    # sous un nom qui dit pourquoi (instructions du projet §2 et §8 : une seule version vivante, l'ancienne en archives/ ;
    # R-713 : une pièce d'archive garde son nom daté) ; DÉPLACÉ, jamais supprimé ni réécrit (même empreinte).
    # Il reste déclaré ici sous son nouveau chemin : des épreuves le relisent pour comparer l'ancien et le nouveau.
    "archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Ven_13-11-2026_10h59_REMPLACE_PAR_LE_TEMOIN_DU_02-12-2026_UNIVERS_B1.csv",
    # 02-12-2026, lot UNIVERS (B1 d'A-829, A-780) : le même assemblage, même coupure, plus les barres N3 gardées des 19
    # sociétés sorties qui ont reçu une clé de lecture SORTIE<numéro> (délégation A-1160) ; au cours brut comme lui.
    # 10-12-2026 (A-1377 ①) : passé en archives/ sous un nom qui dit pourquoi, DÉPLACÉ, même empreinte.
    "archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Mer_02-12-2026_18h50_REMPLACE_PAR_LE_TEMOIN_DU_10-12-2026_FINS_DE_SERIES.csv",
    # 10-12-2026, FINS DE SÉRIES (A-1377 ①, décision de Jean-Luc du 10-12-2026 à 17h33) : le même assemblage, même
    # coupure, plus la part ⑤ (Edenred 628 et Valeo 723 séances reconstruites de Yahoo, palier par palier) ; nouveau =
    # ancien + 1 351 lignes, aucune ligne de l'ancien changée (mesuré par comparaison triée le 10-12-2026).
    "temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv",
)

FICHIERS_DE_COURS_FIGES = {
    "temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv": {
        "fin": "2026-11-11",
        "sha256": "bb5ab8476720c238f3f33fb6202416fe873cddb5ff16c09101975c5e86500541"},
    "archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Mer_02-12-2026_18h50_REMPLACE_PAR_LE_TEMOIN_DU_10-12-2026_FINS_DE_SERIES.csv": {
        "fin": "2026-11-11",
        "sha256": "327cb3969ad9caf628e14f2a3338ee895ccc7aea2635011660e90aea5a957175"},
    "archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Ven_13-11-2026_10h59_REMPLACE_PAR_LE_TEMOIN_DU_02-12-2026_UNIVERS_B1.csv": {
        "fin": "2026-11-11",
        "sha256": "34795576d85ee80b743f059e21828480f7523ecf3a71a200c6f3e62043178a11"},
    "donnees/cac40_ohlcv.csv": {
        "fin": "2026-07-10",
        "sha256": "10e71dc94aed4ef2b4119a1a1c20545faea80ea8c53a2f1ef260ce96bee45f11"},
    "temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN_01-08-2026.csv": {
        "fin": "2026-07-10",
        "sha256": "e472c09da5679ec3758912d78e8c96f7a5225f39b84fc9ab02e0449dddfdf24a"},
}

# L'ÉTALONNAGE DÉSIGNÉ (décision de Jean-Luc du 20-11-2026 à 21h54, BACKLOG A-952, réponse « 1 » : rendre le versement,
# la moulinette, le juge, le détecteur et la mesure capables de tourner sur un dépôt qui ne porte que 2024 et après,
# A-945). Quatre contrôles comparent le circuit à un RÉSULTAT CONNU avant de conclure (R-720) : le juge rejoue C5 sur le
# témoin du golden, le versement exige que l'historique Google de référence reste dans le maître, la mesure retrouve le
# trade Bureau Veritas, le détecteur retrouve un signal connu par module. Un dépôt FABRIQUÉ n'a ni ces fichiers ni ces
# trades. Aucun contrôle n'est retiré : la variable d'environnement ci-dessous désigne un DOSSIER D'ÉTALONNAGE, rangé
# comme un dépôt (donnees/, gouvernance/, temoins/), où chaque programme lit SES fichiers de référence au lieu de la
# racine. NON POSÉE, RIEN NE CHANGE, À L'OCTET : c'est le cas du circuit (aucun workflow ne la pose). Posée, chaque
# programme l'ANNONCE sur sa sortie, et un dossier absent ARRÊTE le programme : jamais de repli silencieux.
VARIABLE_D_ETALONNAGE = "ETALONNAGE_DU_DEPOT"
# Les fichiers lus DANS le dossier d'étalonnage (chemins relatifs à ce dossier) :
ETALON_HISTORIQUE_DE_REFERENCE = "donnees/cac40_ohlcv.csv"          # versement : l'historique qui ne doit jamais manquer
ETALON_REFERENCE_DE_LA_MESURE = "donnees/REFERENCE_DE_LA_MESURE.json"  # mesure : l'opération connue et ses trois chiffres
ETALON_DES_SIGNAUX = "donnees/ETALONS_DES_SIGNAUX.json"              # détecteur : des étalons AJOUTÉS, par module
REFERENCE_DE_LA_MESURE = ["motif_de_la_valeur", "libelle", "pnl_net_eur", "pnl_net_convention_eur", "prix_entree"]
ETALON_D_UN_SIGNAL = ["nom", "valeur", "date", "reglages"]
# Le juge cherche dans le dossier, par son propre `trouver`, ses fichiers de calibrage habituels (golden_tests_*,
# TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN*, TABLEAU_100_TRADES_C5E10*, REFERENTIEL_VALEURS*).


class EtalonnageIntrouvable(ValueError):
    """Le dossier d'étalonnage est désigné mais ne se lit pas. ① RÔLE — porter le motif de l'arrêt. ② CONTEXTE D'APPEL —
    levée par `dossier_d_etalonnage`. ③ ENTRÉE — le motif. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — —. ⑥ TRAITEMENT — —.
    ⑦ UNITÉ — —. ⑧ POURQUOI — un étalon désigné et absent ne se remplace jamais par l'étalon habituel en silence.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — —."""


def dossier_d_etalonnage(racine):
    """Rend le dossier d'étalonnage désigné par la variable ETALONNAGE_DU_DEPOT, ou None si elle n'est pas posée.

    ① RÔLE — Dire à un programme du circuit OÙ lire ses fichiers de référence (A-952) : None, à la racine comme
      toujours ; un chemin, dans ce dossier.
    ② CONTEXTE D'APPEL — `main` de programmes/TENIR_L_HISTORIQUE.py, de programmes/MESURER_LA_PERFORMANCE_*.py, de
      programmes/DETECTER_LES_SIGNAUX_GITHUB.py et de programmes/JUGE_DES_STRATEGIES.py, une fois chacun, avant toute
      lecture d'un fichier de référence.
    ③ ENTRÉE — `racine` : la racine du dépôt reçue sur la ligne de commande ; la variable d'environnement
      ETALONNAGE_DU_DEPOT (chemin absolu, ou relatif à `racine`). Exemple : l'épreuve de bout en bout pose
      « etalonnage » pour <R>/etalonnage.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : None si la variable est ABSENTE de l'environnement ; sinon le chemin absolu du dossier.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire la variable · ② absente → None · ③ vide, ou désignant autre chose qu'un dossier → lever
      EtalonnageIntrouvable · ④ sinon rendre le chemin absolu (relatif → joint à `racine`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le défaut doit rester le comportement du circuit, à l'octet (condition d'A-952) : seule une
      variable ABSENTE le donne. Une variable vide ou fausse est une erreur de celui qui lance, jamais un retour
      discret à l'étalon habituel : le programme qui reçoit l'exception s'arrête et le dit (R-734).
    ⑨ CE QUI CLOCHE — ① Une variable d'environnement ne se voit pas dans la ligne de commande : chaque appelant
      l'ANNONCE sur sa sortie. ② Rien n'empêche un workflow de la poser : aucun ne la pose au 20-11-2026 (à
      surveiller par le radar, BACKLOG). ③ Un étalon FABRIQUÉ ne protège que ce qu'il fabrique : le dossier ne dit
      rien de la qualité de son contenu.
    ⑩ EFFET — Aucun (lit l'environnement et l'existence d'un dossier).
    ⑪ TERMINAISON — Rend la main, ou lève EtalonnageIntrouvable. Aucun appel ne peut ne pas revenir.
      [sort: non]
    """
    import os as _os
    if VARIABLE_D_ETALONNAGE not in _os.environ:
        return None
    v = _os.environ[VARIABLE_D_ETALONNAGE]
    if not v.strip():
        raise EtalonnageIntrouvable("la variable %s est posée mais vide : aucun dossier d'étalonnage désigné"
                                    % VARIABLE_D_ETALONNAGE)
    chemin = _os.path.abspath(v if _os.path.isabs(v) else _os.path.join(racine, v))
    if not _os.path.isdir(chemin):
        raise EtalonnageIntrouvable("le dossier d'étalonnage désigné par %s n'existe pas : %s"
                                    % (VARIABLE_D_ETALONNAGE, chemin))
    return chemin

# L'ÉTALONNAGE RÉSERVÉ AU SEUL CALIBRAGE DU JUGE (décision de Jean-Luc du 13-12-2026 à 13h22, « 1 » après « Que ferait
# un expert ? », BACKLOG A-1472). CE QUE CELA DIT : quand cette variable d'environnement est posée pour le jeu des
# versions (programmes/JOUER_LES_VERSIONS.py), sa fonction `calibrer_par_le_juge` la transmet au SEUL juge qu'elle lance,
# sous le nom VARIABLE_D_ETALONNAGE ci-dessus ; aucun autre processus ne la reçoit sous ce nom. Absente : rien ne change.
# POURQUOI : MESURÉ le 13-12-2026 dans la répétition à blanc (monde arrêté au 2018-05-14) : le calibrage du juge
# échoue, d'abord « FraisNonChiffrables : donnees/VALEURS_TTF.csv ne porte aucune liste pour 2024 », puis, ce fichier
# rendu, « sorties : 97/100 identiques » (dividendes 2024-2026 retirés de donnees/TABLE_DES_DIVIDENDES.csv) ; avec ces
# deux fichiers d'origine : « OK, l'instrument est calibre ». Ces fichiers ne se remettent PAS dans le monde arrêté :
# toute la chaîne les lit. Ils vivent dans un dossier à part, que seul le calibrage lit.
VARIABLE_D_ETALONNAGE_DU_CALIBRAGE = "ETALONNAGE_DU_CALIBRAGE_PAR_LE_JUGE"
# LES FICHIERS QUE LE CALIBRAGE DU JUGE LIT, chemins relatifs à la racine, motifs de `glob` (un seul fichier par motif).
# ÉTABLIE PAR LA MESURE, pas par lecture du code : journal du crochet d'audit (tests/outils/GARDE_DES_LECTURES_
# sitecustomize.py) du juge lancé sur C5-ETENDU-10 avec VARIABLE_D_ETALONNAGE posée, 13-12-2026 : il ouvre le golden,
# son témoin, le tableau des 100 trades et le référentiel (déjà lus dans l'étalon, A-952), et, par le module des
# positions, le barème des frais, la liste des valeurs taxées et la table des dividendes (lus SOUS LA RACINE avant le
# 13-12-2026 ; depuis, dans l'étalon quand il les porte : MODULE_POSITIONS.DOSSIER_DES_DONNEES_DU_CALIBRAGE).
# Lue par tests/REPETITION_A_BLANC_DU_JUGE_Jeu_10-12-2026.py pour bâtir le dossier ; un motif qui ne répond pas, ou
# répond deux fois, arrête la préparation. Si le calibrage lit un jour un fichier de plus, il échoue dans la répétition
# en le disant (« ARRÊT : le juge des stratégies ne se calibre pas ») : la liste se complète alors ICI.
FICHIERS_DE_L_ETALONNAGE_DU_JUGE = (
    "gouvernance/golden_tests_*.json",
    "temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN_*.csv",
    "donnees/TABLEAU_100_TRADES_C5E10_*.csv",
    "donnees/REFERENTIEL_VALEURS_*.csv",
    "donnees/BAREME_FRAIS.csv",
    "donnees/VALEURS_TTF.csv",
    "donnees/TABLE_DES_DIVIDENDES.csv",
)

# LES FICHES DONT L'UNIVERS BORNÉ EST ACCEPTÉ SUR LE REGARD UNIQUE — écrit À LA MAIN, sur décision écrite de Jean-Luc
# seulement : {identifiant de la fiche : « qui, quand, la réponse et la question »}. Le juge refuse une fiche dont l'univers
# ne voit pas des sociétés sorties de la composition historique dans la fenêtre du regard unique (garde M, superviseur
# R-759 du 14-11-2026 ②), sauf si elle est ici. Vide au 14-11-2026 : aucune décision.
UNIVERS_BORNES_ACCEPTES_SUR_LE_REGARD_UNIQUE = {}

# L'UNIVERS « COMPOSITION DU JOUR » (02-12-2026, lot UNIVERS du plan R505 ; reprend B3 de la branche travail-compo,
# 8b052a7b3, et répare ses défauts D-1, D-2 et D-5 relevés par Cowork le 19-11-2026). Décision de Jean-Luc du 14-11-2026
# à 16h29 (A-780, « 1 » à « Les actions réellement dans le CAC 40 à chaque date ») : IND-001-RETEST est jouée sur la
# composition réelle du CAC 40 de chaque séance, sociétés sorties comprises. Une fiche qui écrit CE MOT, SEUL, dans sa
# case « univers » est jouée par le juge sur toutes les valeurs du fichier de cours lu qui ont un passage dans l'indice
# (table des PASSAGES, par le lecteur unique), moins celles que le référentiel met hors univers par décision
# (ArcelorMittal, A-410) ; une valeur n'est achetée que si elle est dans l'indice le jour de l'achat (`achat_admis`).
# Écrit en clair, avec ses espaces : Jean-Luc le lit tel quel dans le registre. Exemple : la case « univers » d'une fiche
# porte « COMPOSITION DU JOUR » au lieu de « AC,AI,AIR,… ». Depuis le lot UNIVERS2 (02-12-2026), la moulinette le connaît
# aussi, toujours par `JUGE_DES_STRATEGIES.est_la_composition_du_jour` et `valeurs_jouees` (R-708) : PREPARER_LES_
# VARIABLES_DE_DECLINAISON_DES_STRATEGIES propose le mot seul (aucune déclinaison par valeur), DECLINER_LES_STRATEGIES
# le garde tel quel, JOUER_LES_VERSIONS joue les valeurs de la composition et chiffre leurs frais sur les cours joués,
# le contrat d'entrée (`manques_du_contrat`) refuse le mot mêlé à des codes. Avant ce lot, tous les quatre le refusaient
# (« pas une liste de codes du référentiel »).
UNIVERS_COMPOSITION_DU_JOUR = "COMPOSITION DU JOUR"

# LA DÉROGATION PAR FICHE DE LA GARDE M EST SUPPRIMÉE (A-1387, décision de Jean-Luc du 10-12-2026 à 23h21, « 1 » à
# « On supprime l'exception, pour qu'IND-001 suive la même règle que les autres ? »). Jusque-là vivait ici
# COMPOSITIONS_DU_JOUR_ACCEPTEES_SUR_LE_REGARD_UNIQUE, une table {fiche : (décision, M maximal)} lue par la garde M
# APRÈS le manque figé : une seule entrée, IND-001-RETEST, M figé 12 872, posée le 02-12-2026 à 18h52 par le Chat
# sur délégation (A-1160, A-1167, « DÉLÉGUÉ — À REVOIR PAR JEAN-LUC »). LE DÉFAUT (superviseur R-759 de la branche
# travail-tolerance-des-cours, 10-12-2026 vers 20h50, « RUSTINE, À REPRENDRE ») : quand le figé commun refusait, cette
# ligne acceptait encore sur un simple COMPTE, sans test d'inclusion ; ses 12 872 avaient été mesurés quand
# ArcelorMittal comptait dans le manque ; après A-1383, le manque mesuré d'IND-001 vaut 7 169 sur 2000-01-03 →
# 2023-12-29 : la marge passait de 861 à 5 703 séances (retirer 800, 4 000 ou 5 700 barres de TotalEnergies laissait
# IND-001 ACCEPTÉE sans mention, alors qu'une fiche neuve était refusée). RAISON (« Que ferait un expert ? ») : une
# règle avec une exception n'est plus une règle ; deux voies d'acceptation divergent (R-708). IND-001-RETEST suit
# désormais la seule règle d'A-1382 : le manque figé ci-dessous. Aucune table ne la remplace : rien ne doit la relire.

# LE MANQUE FIGÉ DE LA COMPOSITION DU JOUR (10-12-2026, A-1382 ①②, décision de Jean-Luc du 10-12-2026 à 19h07, « 1 » à
# « Que faire pour les suivantes ? » — « une seule tolérance pour toutes les stratégies : le manque mesuré sur le
# fichier des 20 ans, société par société, est accepté tel quel et figé ; s'il grandit, refus »). Sens : la garde M
# (`JUGE_DES_STRATEGIES.confronter_au_manque_fige`) accepte le manque d'une fiche « composition du jour », QUELLE
# QU'ELLE SOIT, s'il est INCLUS, séance × société, dans ce fichier ; elle refuse dès qu'une société ou une séance
# manque hors de lui, ou qu'il vaut pour un autre témoin que le fichier lu (empreinte). Le fichier est FABRIQUÉ par
# programmes/FIGER_LE_MANQUE_DE_LA_COMPOSITION.py (R-728), jamais écrit à la main ; son empreinte est déclarée ICI,
# à la main, comme celle d'un témoin figé : un figé élargi sans que cette ligne change est refusé (MANQUE FIGE
# MODIFIE). Il ne fait que diminuer à chaque comblement (envois ABC de Jean-Luc, A-1377 ①) : le refaire = relancer le
# programme sur le nouveau témoin, déclarer ici le nouveau chemin et la nouvelle empreinte, passer l'ancien en
# archives/ sous un nom qui dit pourquoi. ArcelorMittal N'Y EST PAS : A-1383 (décision de Jean-Luc du 10-12-2026 à
# 19h17, « 1 » à « Que ferait un expert ? ») en fait une EXCLUSION DÉCIDÉE (A-410), pas une donnée manquante ; elle
# sort du manque, et chaque verdict porte « ArcelorMittal écartée (A-410) » (biais non mesuré, dit au lecteur).
MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR = {
    # fabriqué le 10-12-2026 à 19h25 sur le témoin des 20 ans du 10-12-2026 (17h47, sha256 bb5ab8476720c238…),
    # ArcelorMittal écartée (A-1383) : 7 494 séances × sociétés, 42 sociétés, 2000-01-03 → 2026-11-11 ; empreinte
    # imprimée par le programme
    "chemin": "temoins/MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR_Jeu_10-12-2026_19h25.json",
    "sha256": "ea2480743e418e4c4f024e10553d0a9af9ac5b898656e35a9c16690ff072d0fa"}
# Les champs du figé (un JSON, lu par le juge, écrit par le programme) : « sert » (la décision), « fabrique_par » (le
# programme), « horodatage » (Europe/Paris, AAAA-MM-JJ_HHhMM), « temoin » (chemin lu), « sha256_du_temoin »
# (l'empreinte déclarée du témoin, FICHIERS_DE_COURS_FIGES), « periode » ([première, dernière] séance mesurée),
# « total » (la somme des séances × sociétés manquantes), « societes » (une entrée par société à qui il manque au moins
# une séance) ; et ceux d'une société : « cle » (numéro de la table des identités, ou « ISIN:<code> »), « societe »,
# « motif » (celui de `manques_de_la_composition`), « seances » (la liste triée AAAA-MM-JJ).
CHAMPS_DU_MANQUE_FIGE = ["sert", "fabrique_par", "horodatage", "temoin", "sha256_du_temoin", "periode", "total",
                         "societes"]
CHAMPS_D_UNE_SOCIETE_DU_MANQUE_FIGE = ["cle", "societe", "motif", "seances"]

# LES FICHES DÉJÀ VUES SUR LE REGARD UNIQUE, DONT UN ESSAI PEUT RECOPIER LES RÉGLAGES — écrit À LA MAIN, sur décision écrite
# de Jean-Luc seulement : {identifiant de la fiche : (« qui, quand, la réponse », EMPREINTE FIGÉE)}. Sens : la famille de
# ces fiches a déjà été jouée sur 2000-2023 (A-777), donc un ESSAI qui la rejoue À L'IDENTIQUE ne consomme aucun regard
# unique. « À l'identique » veut dire : l'empreinte des réglages de la fiche d'essai (`empreinte_des_reglages` du juge, la
# seule définition de « ce qui change un calcul » : réglages, CODE du module de signal sans ses commentaires, univers,
# période) est ÉGALE à la valeur figée ici. Cette valeur est celle de la fiche C5E10-QA-V1 de main (dernière ligne),
# alignée sur l'identifiant, la période et le statut de ESSAI-C5-2000-2026 (période calculée sur le témoin figé des
# 20 ans, module lu sur main), mesurée le 16-11-2026. Décision de Jean-Luc du 16-11-2026 à 23h03 (A-865, « 1 », pour
# « J'accepte de figer l'empreinte : tout changement du code de la C5 me sera soumis ») : l'option d'essai compare à
# cette valeur, JAMAIS à une référence lue dans la copie, que l'essai modifie lui-même (défaut B1 du relecteur neuf du
# 16-11-2026). Figer n'est pas une recopie fautive (R-708 : deux implémentations d'une même chose divergent toujours),
# car l'épreuve E-ancre (tests/EPREUVES_DE_L_ESSAI_SANS_REGARD_Lun_16-11-2026.py) la recalcule sur la version éprouvée
# et rougit au moindre écart — même modèle que les sha256 des témoins figés ci-dessus. Si C5 change légitimement,
# l'essai refuse en 2 et E-ancre rougit : c'est voulu (A-754), la suite est une décision de Jean-Luc. Lue par le juge
# des stratégies (`jeton_d_essai`) sous la seule option déclarée « --essai-sans-regard » (A-863 : une OPTION, jamais
# un préfixe de nom), refusée dans un dépôt (racine portant .git) et pour plus d'une version.
# RECALCULÉE LE 17-11-2026 avec la nouvelle définition de l'empreinte du code (emp.py, format « emp-v2 », stable entre
# versions de Python ; A-872), SANS AUCUN CHANGEMENT du code de la C5 ni du registre (0 ligne de différence avec main,
# c8c22f9d). Décision de Jean-Luc du 17-11-2026 à 07h47 (A-873, « 1 », pour « J'accepte le recalcul » : « le code de la
# C5 ne change pas : seule la façon de le mesurer change »). Mesurée identique sous Python 3.11, 3.12 et 3.13. L'ancienne
# valeur, e78ed2599b6c9cd2, n'était juste que sous Python 3.13 (3.11, le Python du circuit, rendait 3454ff4942063e7d).
FICHES_DEJA_VUES_SUR_LE_REGARD_UNIQUE = {
    "C5E10-QA-V1": ("Jean-Luc, A-853 16-11-2026 15h18 « 1 » ; A-863 16-11-2026 20h46 « 1 » ; A-865 16-11-2026 23h03 « 1 » ; "
                    "A-873 17-11-2026 07h47 « 1 » (recalcul emp-v2) ; "
                    "A-957 21-11-2026 00h49 « 1 » (refigée après A-928 D2, sorties de C5 identiques)",
                    "2373a2d54f9402b3"),
    # REFIGÉE LE 21-11-2026 (A-957). Avant : 813e12bed9ff8410 (A-873). Cause : le merge d2ba76264 du 20-11-2026 apporte
    # fcb45343a et 75d53bf56 (A-928 D2, radar aux seuils de la fiche) : `_c5e10_sortie` du module C5 reçoit `tp`, `sl` et
    # `horizon` en paramètres (None = les constantes de C5). Le CODE du module entre dans l'empreinte, donc elle change ;
    # emp.py, le registre, l'univers et la période ne changent pas (verrou FORMAT emp-v2 + sha256 d'emp.py tenu).
    # Décision de Jean-Luc du Sam 21-11-2026 à 00h49 (« 1 » à « Refiger la valeur de référence, après avoir prouvé que
    # C5 donne les mêmes résultats au centime ») ; critère : mêmes résultats avec le nouveau code = même stratégie.
    # PREUVE (21-11-2026, sur le témoin du golden 2024-01-02 -> 2026-07-10, aucune donnée d'avant 2024) : module de
    # 4747de7e8 (dernier vert) contre module de main 508221965 — backtest_c5etendu10 (74 op. jetons illimités,
    # +66 270,99 EUR ; 38 op. un jeton, +26 228,00 EUR) et `_c5e10_sortie` sur chacune des 5 151 séances de l'univers :
    # JSON identique à l'octet (sha256 c8d7f9c2c9241613…) ; sabotage (horizon 19) : JSON différent, la comparaison mord.
    # Calibrage du juge sur C5E10-QA-V1 (124 lignes, 100/100 sorties) : sorties identiques, hors horodatage et
    # empreinte du module. Valeur mesurée par E-ancre sous Python 3.11, 3.12 et 3.13.
}

# LE CODE DES FAMILLES DÉJÀ JOUÉES SUR 2000-2023, FIGÉ (L-11 et C13 du RELU Cowork du 25-11-2026 ; forme du superviseur
# R-759 du 25-11-2026, 14h36 ; DÉCISION DE JEAN-LUC du Mer 25-11-2026 à 15h09, « 1 » à « graver au contrat les empreintes
# du code de C5 »). {fiche déjà vue : (module de signal de RÉFÉRENCE, chemin relatif à la racine ; ENSEMBLE des
# empreintes emp-v2 du CODE de ce module, sans ses textes explicatifs)}. Sens : la garde de famille de la moulinette
# (VERIFIER_LA_CHAINE.famille_deja_jouee, A-777, décision C12) refuse ④ à une fiche dont le module de signal a l'une de
# ces empreintes, sauf déclaration explicite ; elle ne lit PLUS AUCUNE référence dans le registre de la copie — avant ce
# jour, une ligne C5E10-QA-V1 ajoutée sur un autre module, ou ses lignes retirées, laissaient juger C5 sans déclaration.
# L'ENSEMBLE NE FAIT QUE S'ALLONGER : une empreinte ancienne reste, parce qu'une copie de l'ancien code de C5 est toujours
# la famille C5. AUTO-VÉRIFICATION : si le module de référence existe sous la racine et que son empreinte n'est PAS dans
# l'ensemble, la garde lève « contrôle impossible » (code 2), pour forcer à refiger — piège connu : le code de C5 a changé
# le 20-11-2026 sans que la valeur figée suive (A-957, 21-11-2026). Refiger = ajouter la nouvelle empreinte, sur
# décision écrite de Jean-Luc citée ici. Valeur mesurée le 25-11-2026 par la fonction du juge
# (`JUGE_DES_STRATEGIES.lire_module_du_jour`, emp.py format emp-v2 — jamais recopiée, R-708) sur le module de
# travail-lanceur, identique à main (git diff vide sur ce fichier) : 9a540d210c78cf4b. Trou NOMMÉ, non fermé (L-5) :
# une copie de C5 dont UNE instruction change n'a plus la même empreinte et passe.
CODE_DES_FAMILLES_DEJA_JOUEES = {
    "C5E10-QA-V1": ("programmes/MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py",
                    frozenset({"9a540d210c78cf4b"})),
}
# LE VERROU DE LA VALEUR FIGÉE (E1, point 4, du superviseur R-759 du 17-11-2026, sur MAJ-1 du relecteur du même jour) :
# avec QUOI elle a été calculée — l'étiquette FORMAT d'emp.py et le sha256 des OCTETS d'emp.py. Raison : le geste
# légitime après un changement d'emp.py est de recalculer la valeur figée (A-873) ; un emp.py AFFAIBLI suivi d'un
# recalcul rendait tout vert (le relecteur a mesuré trois affaiblissements qui changent l'empreinte du module C5 :
# 30070c87e881616f normal, 4665fde8ec45c2cd, c9cc2b5ce0bbb301, d33013c03e74d087). L'épreuve E-ancre
# (tests/EPREUVES_DE_L_ESSAI_SANS_REGARD_Lun_16-11-2026.py) rougit si l'étiquette d'emp.py ou le sha256 de ses octets
# diffère d'ici — même un commentaire changé dans emp.py la fait rougir : c'est voulu, le sha256 est celui des octets.
# TOUT RECALCUL DE LA VALEUR FIGÉE DÛ À UN CHANGEMENT D'emp.py EXIGE, dans cet ordre : ① la propriété de MUTATION verte
# sur la nouvelle version d'emp.py (tests/EPREUVES_DE_L_EMPREINTE_STABLE_Mar_17-11-2026.py, simple ET --saboter) ;
# ② l'étiquette FORMAT changée dans emp.py si la forme change (une empreinte ancienne ne doit jamais passer pour une
# nouvelle) ; ③ la décision écrite de Jean-Luc, citée ici avec la valeur, le format et le sha256 nouveaux. Un
# changement d'emp.py qui ne change PAS la forme (texte explicatif, commentaire) ne change ni la valeur ni FORMAT :
# seul le sha256 se met à jour, sur décision de Jean-Luc aussi. RÈGLE PROPOSÉE PAR LE SUPERVISEUR, À VALIDER PAR
# JEAN-LUC (non tranchée au 17-11-2026). Valeurs relevées le 17-11-2026 sur emp.py de travail-e3c après E2 (BOM).
# GEL DU RECALCUL (superviseur R-759 du 17-11-2026 vers 22h55, préalable à l'installation de travail-e3c) : Étape ①
# insuffisante (relecteur du 17-11-2026, F1 : une normalisation qui perd de l'information — noms en minuscules,
# flottants arrondis, chaînes .strip() — passe la mutation ; F2 : la composition ne voit pas les fonctions imbriquées
# retirées) : AUCUN recalcul de la valeur figée tant que l'action P1 (propriété d'aller-retour de _forme + recalcul
# témoin) n'est pas close.
EMPREINTE_FIGEE_CALCULEE_AVEC = {
    "format": "emp-v2",
    "sha256_des_octets_d_emp_py": "bb8552236b6b9fcebf52698f46059a6a1ee2839c67a9590733364e8c5cd4e7a9",
}
# LA MARQUE D'UN ESSAI (A-863) : chaque ligne écrite par le juge ou la moulinette sous l'option d'essai commence par ce
# texte, et le fichier de résultats d'un essai porte la colonne COLONNE_DU_STATUT_D_ESSAI, remplie de ce texte, HORS du
# contrat RESULTATS_DES_VERSIONS : le tri (TRIER_LES_VARIANTES) refuse tout fichier qui la porte. Un essai n'est ni un
# résultat ni une sélection.
OPTION_D_ESSAI_SANS_REGARD = "--essai-sans-regard"
STATUT_D_ESSAI = "ESSAI — NI RÉSULTAT NI SÉLECTION"
COLONNE_DU_STATUT_D_ESSAI = "statut_d_essai"
# LA PARTIE DE RÉGLAGE SEULE (27-11-2026, lot L1-CORR du plan R505 ; R-505 v2, étape 3, validée par Jean-Luc le
# 27-11-2026 à 16h24, « 1 », A-1078 : « la moulinette joue toutes les versions déclarées sur les 70 % ») : l'option que
# JOUER_LES_VERSIONS passe au juge pour son calibrage, « <option><dernière séance lue>,<fin de la période jouée> » ; le juge
# coupe alors les cours à la dernière séance lue (refus si elle dépasse les 70 % moins la bande,
# `JUGE_DES_STRATEGIES.lecture_permise_pour_regler`), joue la fiche jusqu'à la fin donnée et NE JUGE PAS (`juger` n'est
# pas appelé) : aucune séance de la bande ni des 30 % n'est lue, rien des 30 % n'est affiché.
OPTION_DE_LA_PARTIE_DE_REGLAGE = "--partie-de-reglage="
# LA PARTIE DE RÉGLAGE JOUÉE, DITE PAR JOUER POUR L'ÉTAPE ④ (avis d'expert du 18-12-2026, cas (b) : l'étape ④ de
# ENCHAINER_LA_MOULINETTE lançait le juge sur les 20 ans sans reçu → RegardNonInscrit pour toute fiche qui couvre les
# années d'examen) : JOUER écrit UNE ligne « <préfixe><dernière séance lue>,<fin de la période jouée> » — les deux bornes
# qu'il passe lui-même au juge par OPTION_DE_LA_PARTIE_DE_REGLAGE — et l'étape ④ la relit dans la sortie de la tranche 0
# pour passer au juge EXACTEMENT les mêmes bornes (R-708 : une seule source, jamais recalculées ailleurs). Une borne
# fausse est sans danger : le juge refuse toute lecture hors des 70 % moins la bande (`lecture_permise_pour_regler`).
LIGNE_DE_LA_PARTIE_JOUEE = "PARTIE DE RÉGLAGE JOUÉE (pour l'étape ④) : "

# LE TEST DU PIRE IMPOSSIBLE FAUTE DE STOP, DIT PAR LE JUGE ET RELU PAR JOUER (25-12-2026, A-645) : quand une fiche « sans
# stop » détient une action dont le cours disparaît, le juge écrit cette phrase et rend 1 (A-1388, R-734). JOUER le lance
# pour prouver que l'INSTRUMENT est calibré : ce refus-là n'en dit rien. Il le reconnaît par cette phrase, et par elle
# seule (`JOUER_LES_VERSIONS.seul_empechement_sans_stop`). Un libellé lu par un programme se fixe une fois (R-741).
PIRE_NON_FAIT_SANS_STOP = "NON FAIT — fiche « sans stop » : "

# LES FICHIERS DE COURS QUI PORTENT LES SOCIÉTÉS SORTIES DE L'INDICE (14-11-2026, QE2 tour 2, superviseur R-759 ①) : pour
# eux, le lecteur unique attend chaque société sortie à chaque séance de sa présence dans l'indice, même sans aucune barre
# d'elle, et compte à part celles qu'il ne sait pas lire (sans mnémonique). Les autres (le maître, la référence Google,
# collectés pour les valeurs du référentiel) n'en attendent rien. Une propriété du CONTRAT du fichier, pas de ses barres :
# un témoin qui aurait perdu toutes les lignes de Peugeot S.A. (UG) les voit manquer. Écrit À LA MAIN : un témoin figé
# demain s'y ajoute au gel (l'assemblage ne le fait pas encore — au BACKLOG, A-829).
FICHIERS_DE_COURS_QUI_PORTENT_LES_SOCIETES_SORTIES = (
    "archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Ven_13-11-2026_10h59_REMPLACE_PAR_LE_TEMOIN_DU_02-12-2026_UNIVERS_B1.csv",
    # 02-12-2026, lot UNIVERS (B1 d'A-829) : le témoin qui porte AUSSI les 19 sociétés à clé de lecture SORTIE<numéro>
    # (en archives/ depuis le 10-12-2026, A-1377 ①)
    "archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Mer_02-12-2026_18h50_REMPLACE_PAR_LE_TEMOIN_DU_10-12-2026_FINS_DE_SERIES.csv",
    # 10-12-2026, FINS DE SÉRIES (A-1377 ①) : le même, plus les fins de séries d'Edenred et de Valeo
    "temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv",
)

# LES LIGNES D'UN FICHIER DE COURS ÉCARTÉES SUR DÉCISION — écrit À LA MAIN, une entrée par ligne écartée, sous le chemin
# du fichier (relatif à la racine). Un fichier figé n'est JAMAIS réécrit : la ligne y reste, et le lecteur unique
# (`LIRE_LES_COURS.lire`) la met de côté sous « ecartees » au lieu de la compter parmi les lignes mises à part ; une
# entrée qui ne retrouve pas sa ligne, à l'identique, arrête la lecture. « ligne » : la ligne CSV exacte ; « cause » :
# pourquoi elle est fausse, avec les faits ; « decision » : qui, quand, et la réponse donnée à quelle question.
LIGNES_ECARTEES_SUR_DECISION = {
    "archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Ven_13-11-2026_10h59_REMPLACE_PAR_LE_TEMOIN_DU_02-12-2026_UNIVERS_B1.csv": [
        {"ligne": "VK,2016-03-28,3.318,3.318,3.318,3.318,0,bnains archives (société sortie 66)",
         "cause": "barre fausse : le 2016-03-28 est le lundi de Pâques, Bourse de Paris fermée (calendrier Euronext) ; "
                  "barre plate 3,318 et volume 0 ; seule ligne du témoin un jour férié Euronext, seule date du témoin à "
                  "moins de 4 valeurs ; source « bnains archives (société sortie 66) »",
         "decision": "Jean-Luc, Sam 14-11-2026 à 13h41, « 1 » à : « Écarter la ligne VK du 2016-03-28 comme fausse, "
                     "avec sa cause notée »"},
    ],
}

# l état civil des stratégies — Jean-Luc décide, les programmes lisent
STRATEGIE = [
    "id", "nom", "chemin", "indicateurs",
    "tp", "sl", "n_trades", "wr",
    "net_2ans", "ann", "date_test", "statut",
    "note", "entree", "filtres", "kelly",
    "mcl", "horizon", "version", "etat_vie",
    "date_entree_etat", "compteur", "seuil_validation", "wr_promis",
    "wr_constate", "conformite", "forcage", "univers",
    "origine", "bloque_par", "rang_priorite", "etude_ref",
    "periode",
    # LE SIGNAL QUE LA FICHE NOMME (A-542 ① ②, 30-10-2026) — trois colonnes en fin de ligne, lues par UNE seule
    # fonction, `signal_de_la_fiche` de programmes/JUGE_DES_STRATEGIES.py (le juge, la moulinette et le juge à 8
    # critères l'appellent ; aucun ne lit ces colonnes ailleurs). Avant, ces trois programmes imposaient le signal
    # C5-ETENDU-10 à toute fiche. HORS DE CE PÉRIMÈTRE : le programme du soir DETECTER_LES_SIGNAUX_GITHUB.py calcule
    # toujours C5 par son chemin écrit en dur, quelle que soit la fiche (A-542 ③).
    #   module_signal   : chemin du module de signal, RELATIF À LA RACINE, exact, finissant par « .py », sans « .. »
    #   fonction_signal : nom de la fonction de ce module qui rend la liste des {"i": rang} des séances d'achat
    #   reglages_signal : vide, ou un objet JSON {"nom": valeur} passé à la fonction en arguments nommés
    # Une fiche sans module ou sans fonction est REFUSÉE par la porte 0 (« aucun signal nommé ») ; jamais complétée.
    "module_signal", "fonction_signal", "reglages_signal",
    # LES CASES QUE LE JUGE LIT AVANT DE JOUER (version B, 31-10-2026 ; points 5 et 9 du plan du juge) — une seule
    # fonction, `manques_du_jeu` de programmes/JUGE_DES_STRATEGIES.py, les lit (`porte_0` en tire ses refus, `jouer`
    # refuse sur la même liste) :
    #   entree            : (colonne déjà là, lue depuis le 31-10-2026) le moment d'achat ; jouable seulement
    #                       « OPEN_J+1 », « Open J+1 » ou « DÉFAUT » (l'ouverture du lendemain) ; toute autre valeur
    #                       (CLOSE, INTRADAY…) → NON JUGEABLE ; vide ou « — » → refusée.
    #   donnees_demandees : (colonne ajoutée en fin de ligne) les données que le signal demande, séparées par « , »,
    #                       « ; » ou « + » ; liste fermée d'aujourd'hui : « cours » (la série des cours de la valeur) et,
    #                       depuis le 22-12-2026 (C-35), « cours de toutes les valeurs » (celles de l'indice, jamais
    #                       au-delà du jour décidé : `JUGE_DES_STRATEGIES.VueDuMarche`) ; et, depuis le 24-12-2026
    #                       (A-1647), « avis des banques », demandé avec les cours de toutes les valeurs : la table
    #                       AVIS_DES_BANQUES, chaque avis à partir de sa `seance_connue`, soir par soir. Ce n'est pas le
    #                       consensus des analystes (R-207).
    #                       Toute autre donnée → NON JUGEABLE, donnée absente ; vide → refusée.
    #   filtres           : (colonne déjà là) un TEXTE AFFICHÉ, JAMAIS JOUÉ (décision de Jean-Luc du 31-10-2026 à
    #                       17h15, QJ-17) ; le juge écrit « filtres non joués : <texte> » sous chaque fiche jouée.
    "donnees_demandees",
]

# LA MARQUE D'UNE VERSION DE MOULINETTE (A-921, décision de Jean-Luc du Jeu 19-11-2026 à 12h31, réponse « 1 » : « la porte
# reconnaît une version de moulinette à une MARQUE écrite par la moulinette sur chaque fiche qu'elle fabrique, jamais à
# la forme du nom »). Aucune colonne de marque n'existait : la colonne `origine` du registre (STRATEGIE, ci-dessus), texte
# libre et vide sur 63 fiches sur 70 au 19-11-2026, porte la marque, sans changer l'en-tête du registre. Forme, et elle
# seule : MARQUE_DE_MOULINETTE, une espace, la stratégie, une espace, l'essai — exemple réel :
# « MOULINETTE (A-919) C5E10-OBS-V1 E01 ». ÉCRITE par programmes/ENCHAINER_LA_MOULINETTE.py (`ajouter_la_fiche`), qui
# ajoute la fiche de la version au registre de la copie ; LUE par programmes/VERIFIER_LA_CHAINE.py (`marque_de`), que le
# juge appelle. Une fiche dont la case commence par MARQUE_DE_MOULINETTE est gardée par la porte de la chaîne (A-919),
# quel que soit son identifiant. TROU ASSUMÉ (A-921) : une fiche fabriquée à la main SANS la marque n'est pas gardée.
COLONNE_DE_LA_MARQUE_DE_MOULINETTE = "origine"
MARQUE_DE_MOULINETTE = "MOULINETTE (A-919)"

# LA MARQUE D'UN EXAMEN FERMÉ (24-12-2026, BACKLOG A-1647). Une stratégie « à l'essai » se joue sur ses années de réglage
# seulement : son examen final (le regard unique sur les 30 % jamais vus, R-505 ③) ne doit pas s'ouvrir tout seul après
# l'entraînement, ce que fait le lanceur quand on lui donne --depot=. Pour cela, sa fiche porte la marque dans la case
# `bloque_par` du registre des stratégies, case déjà là et qu'aucun programme ne lisait. LUE À UN SEUL ENDROIT,
# `_examen_ferme` de programmes/JUGER_UNE_FICHE.py, avant toute lecture des années d'examen. La marque suffit n'importe
# où dans la case, sans regarder la casse ni les accents ; le reste de la case dit pourquoi. Elle ferme aussi toute
# fiche dont le signal est le même CODE. Le mot « examen » sans marque est refusé comme illisible ; « réexamen » est un
# autre mot, il ne ferme rien.
# OUVRIR EST UN GESTE ÉCRIT (superviseur R-759 du 24-12-2026, réserve R1) : la dernière ligne de la fiche porte, au début
# de la case, « EXAMEN ROUVERT (Jean-Luc, 05-01-2027, ses mots) » (date d'exemple). Effacer la marque n'ouvre rien : une ligne ajoutée
# plus bas sans l'une ni l'autre marque laisse fermé un examen qui l'a été. LE MOT « ROUVERT » EST PROPOSÉ PAR LE CHAT ;
# IL RESTE À VALIDER PAR JEAN-LUC. Le motif se lit sur la case sans accents et en majuscules.
COLONNE_DE_L_EXAMEN_FERME = "bloque_par"
MARQUE_D_EXAMEN_FERME = "EXAMEN FERMÉ"
MOTIF_D_EXAMEN_ROUVERT = r"EXAMEN ROUVERT \(JEAN-LUC, \d\d-\d\d-\d{4}\b[^,]*, [^)]*\w"

# LA STRATÉGIE À JOUER PAR LA FAMILLE GÉNÉRIQUE « MoulGen » (A-1559, décision de Jean-Luc du Sam 19-12-2026 à 22h22 :
# lancer une vraie stratégie d'une seule commande, l'étape ② « jouer » sur GitHub comprise). Sens : la table des
# épreuves longues (tests/LANCEMENT_DES_EPREUVES.json) n'admet que des arguments FIGÉS ; une famille par stratégie la
# remplirait (99 entrées sur 99 au 19-12-2026). Une seule famille, « MoulGen », lit donc la stratégie dans CE fichier de
# données, posé par le lanceur sur la branche jouée. QUEL : un objet JSON, exactement ces quatre champs, de ces types :
# « strategie » (texte non vide : l'identifiant de la fiche au registre, ex. « IND-001-RETEST »), « essai » (texte non
# vide, ex. « E01 »), « tranches » (entier ≥ 1, pas un booléen : le N du découpage, ≤ le N de la table, qui n'est
# qu'une capacité), « cours_du_maitre » (booléen : « --cours-du-maitre » passé à ⓪). Exemple :
# {"strategie": "IND-001-RETEST", "essai": "E01", "tranches": 47, "cours_du_maitre": false}.
# ÉCRIT par le lanceur (programmes/LANCER_UNE_STRATEGIE.py, lot de la conception du 19-12-2026) ; LU par
# programmes/DECOUPER_LA_MOULINETTE.py (`lire_la_strategie_a_jouer`, la seule lecture), que le mode
# « tranche-generique » et `chaine_de_la_commande` appellent. Chemin relatif à la racine d'une copie du dépôt.
STRATEGIE_A_JOUER = "donnees/combinatoires/STRATEGIE_A_JOUER.json"
CHAMPS_DE_LA_STRATEGIE_A_JOUER = ["strategie", "essai", "tranches", "cours_du_maitre"]
# LE CARNET DES RÉSULTATS (A-768 ③, décision de Jean-Luc du 14-11-2026 à 11h48, confirmée le 23-12-2026 à 14h53 : « le
# carnet serait bien intégré proprement au circuit […] Et il se resservira systématiquement ») : le résultat de CHAQUE
# version jouée, gagnante ou perdante, en ajout seul, écrit seulement par programmes/TENIR_LE_CARNET_DES_RESULTATS.py.
# OÙ : sur sa propre branche du dépôt privé (celui de BRANCHE_PRINCIPALE), comme le registre des essais vit sur
# BRANCHE_DES_REGARDS : un lancement y pousse sans toucher main ni attendre une installation, et tout clone la lit.
#   INDEX_DU_CARNET.csv        une ligne par lancement, colonnes CARNET_DES_RESULTATS
#   <id_lancement>/            les fichiers du lancement (résultats, tri, combinatoire, réglages validés, journal) et
#                              EMPREINTES_DU_CALCUL.csv (colonnes EMPREINTES_DU_CALCUL : un fichier de code ou de données par ligne)
BRANCHE_DU_CARNET = "carnet/resultats-des-strategies"
INDEX_DU_CARNET = "INDEX_DU_CARNET.csv"
CARNET_DES_RESULTATS = [
    "id_lancement",            # <stratégie>_<essai>_<AAAA-MM-JJ_HHhMMmSS de l'assemblage, heure de Paris> : jamais réutilisé ;
                               # « _vide-<8 caractères> » en plus pour une fiche sans aucune opération
    "strategie", "essai",      # la fiche (`id` du registre des stratégies) et son essai
    "joue_le",                 # date de l'assemblage des résultats, heure de Paris (journal de la chaîne)
    "versions",                # nombre de versions jouées (lignes du fichier de résultats)
    "retenues_par_le_tri",     # nombre de lignes du TRI
    "resultat",                # CARNET_VERSIONS_JOUEES ; RESULTAT_AUCUNE_OPERATION : la fiche n'achète jamais, rien à trier ;
                               # CARNET_ABANDONNE : envoyé sur GitHub, jamais assemblé (pointe et raison dans la mention) ;
                               # CARNET_TEMOIN : mesure faite à côté du circuit, jamais retenue
    "empreinte_des_reglages",  # celle de TOUT le lancement : la fiche et la combinatoire, sans leurs noms
    "empreinte_de_la_fiche",   # JUGE_DES_STRATEGIES.empreinte_des_reglages de la fiche de base
    "cours_joues", "empreinte_des_cours",   # le fichier de cours, et JOUER_LES_VERSIONS.empreinte_des_cours_jusqu_a
    "empreinte_du_code",       # le code de calcul ; le détail par fichier est dans EMPREINTES_DU_CALCUL.csv
    "empreinte_des_donnees",   # les fichiers de données, autres que les cours, que ce code nomme ; même détail
    "empreinte_de_la_regle_du_tri",   # le programme du tri et son seuil provisoire : hors du calcul, le tri se refait seul
    "commit_du_code",          # le commit de main sur lequel les tranches ont été jouées
    "passages_github",         # les numéros des passages publics, séparés par une espace
    "branche_des_tranches", "pointe_des_tranches",   # la branche de jeu, et son commit
    "empreinte_des_series",    # sha256 des séries quotidiennes (40 à 350 Mo), qui ne sont PAS au carnet
    "empreinte_des_resultats", "empreinte_du_tri",   # sha256 des deux fichiers rangés
    "raison_du_rejeu",         # vide, ou la raison écrite d'un rejeu voulu
    "mention",                 # vide, ou ce que le lecteur doit savoir de ce résultat
    "origine",                 # LANCEUR (rangé par le lancement) ou IMPORT (chaîne jouée avant le carnet)
    "range_le",                # date du rangement, heure de Paris
]
# nature : « code », « donnees », ou « lecture » (la valeur que le jeu tire du fichier, au lieu du fichier ; voir plus bas)
EMPREINTES_DU_CALCUL = ["nature", "fichier", "empreinte"]
CARNET_VERSIONS_JOUEES = "VERSIONS JOUÉES"
CARNET_ABANDONNE = "ABANDONNÉ"
# UN TÉMOIN (25-12-2026, A-1656) : une mesure faite à côté du circuit, dans des conditions qu'on ne peut pas tenir (achat à une
# clôture pas encore connue). Rangée pour être relue, zéro version, sans tri ni fiche : aucun programme ne la prend pour un résultat.
CARNET_TEMOIN = "TÉMOIN, JAMAIS RETENU"
ESSAI_D_UN_TEMOIN = "TEMOIN"
# LE PREMIER COMMIT DU CARNET, écrit UNE fois à l'installation dans donnees/REGLAGES_DU_REGISTRE_DES_ESSAIS.csv, sous cette
# clé : sans lui, un clone neuf ne distinguerait pas un carnet supprimé d'un carnet jamais créé.
CLE_DU_PREMIER_COMMIT_DU_CARNET = "premier_commit_du_carnet"
CARNET_INCONNU = "INCONNU"   # une empreinte qu'on ne peut pas retrouver ; deux INCONNU ne sont jamais « les mêmes »
CARNET_SANS_PASSAGE = "AUCUN (joué hors de GitHub)"
# LA FICHE COMPLÈTE D'UNE STRATÉGIE JOUÉE, RETENUE OU NON (complément d'A-787, demande de Jean-Luc du 23-12-2026 à 19h10 ;
# indicateurs décidés en A-788). ÉCRITE par programmes/FAIRE_LA_FICHE_COMPLETE.py après le tri : FICHE_<stratégie>_<essai>.csv,
# ces colonnes, une ligne par version montrée et par comptabilité ; à côté, le même contenu en texte court, « .txt ».
# RANGÉE au carnet dans le dossier du lancement. TOUT y vient des années de réglage (70 %), rien des années d'examen.
PREFIXE_DE_LA_FICHE = "FICHE_"
# Au carnet, la DÉCLARATION qu'un lancement n'aura jamais sa fiche : elle fait taire le rappel, elle n'est PAS une fiche. Écrite
# par TENIR_LE_CARNET_DES_RESULTATS.py (--fiche-impossible), écartée par ENCHAINER_LES_STRATEGIES.py (`avec_fiche`).
FICHE_DECLAREE_IMPOSSIBLE = PREFIXE_DE_LA_FICHE + "IMPOSSIBLE.txt"
# Le nombre de jours de bourse pour atteindre l'objectif : la médiane, parmi les opérations qui l'atteignent.
jours_pour_atteindre_l_objectif = "jours_pour_atteindre_l_objectif"
PREFIXE_D_UNE_FICHE_DEMANDEE = "DEMANDE_"   # une fiche demandée à la main n'a jamais le nom de la fiche officielle
FICHE_PLANCHER_DE_REUSSITE_PCT = 55   # borne basse de Wilson : décision de Jean-Luc du 14-11-2026 à 19h19, « 2 » (A-794)
FICHE_CREUX_AU_PLUS_EUR = 20000   # creux « 1 fois sur 20 sur 5 ans », en un jeton : Jean-Luc, 14-11-2026 à 19h21 (A-796)
FICHE_OPERATIONS_AU_MOINS = 100   # pour comparer un réglage non retenu ; choisi par le Chat, non décidé par Jean-Luc
REPERE_DE_LA_CHANCE = 0.05         # grille d'UN SEUL réglage : règle la précision de p70 et se lit à côté d'elle sur la fiche ;
                                   # NE DÉCIDE RIEN, la loi R-505 (p70 < 1 ÷ N) ne change pas (A-1656, 25-12-2026)
FICHE_PRESELECTION = 5            # réglages rejoués puis classés en un jeton ; choisi par le Chat, non décidé (A-787, choix 2)
SUFFIXE_DU_DETAIL = "_DETAIL"     # FICHE_<stratégie>_<essai>_DETAIL.txt : tous les réglages rejoués, les deux comptabilités
# Le fichier des témoins, une ligne par mesure : écrit par MESURER_LE_TEMOIN_COMME_LE_LIVRE, relu par
# TENIR_LE_CARNET_DES_RESULTATS --temoin ; les colonnes de la fiche complète, précédées de ce qui distingue un témoin d'un autre
ENTETE_D_UN_TEMOIN = ["nature", "temoin", "actif", "prix", "frais_comptes"]
FICHE_COMPLETE = [
    "id_version", "roles",     # ORIGINE, RETENUE (par le tri), PRÉSÉLECTIONNÉE ou DEMANDÉE ; « + » entre deux rôles
    "rang_du_choix",           # 1 = le réglage montré ; vide pour un réglage rejoué sans être comparé (`classer`)
    "strategie", "essai", "tp", "sl", "horizon", "quand_jouer", "comptabilite",
    "periode_debut", "periode_fin", "frontiere_70_30",   # première et dernière séances lues ; début des années d'examen
    "versions_essayees", "retenues_par_le_tri",
    "candidates_a_la_preselection",   # combien de réglages pouvaient être présélectionnés ; vide si la version est demandée
    "operations", "operations_par_mois", "jours_entre_deux_gains", "positions_en_meme_temps",
    "taux_reussite_pct", "taux_reussite_borne_basse_pct",   # la seconde : borne basse de Wilson à 95 %
    "point_mort_constate_pct",   # la réussite qui donnerait zéro, avec la gagnante et la perdante moyennes réelles
    "gain_moyen_eur", "gain_moyen_borne_basse_eur", "gagnante_moyenne_eur", "perdante_moyenne_eur", "gain_net_total_eur",
    "gain_net_par_an_eur", "gain_net_par_an_borne_basse_eur", "creux_1_sur_20_sur_5_ans_eur",   # les deux mesures d'A-793
    # et d'A-796 ; la seconde en un jeton seulement (vide en jetons illimités : 200 000 tirages)
    "pire_creux_eur", "jours_du_pire_creux", "pire_creux_rattrape",
    "jours_plus_long_creux_rattrape", "jours_du_creux_en_cours", "creux_en_cours_eur",   # A-798 : les deux durées
    "plus_longue_serie_de_pertes", "kelly", "sortino", "calmar",
    "sorties_objectif_pct", "sorties_stop_pct", "sorties_duree_pct", "sorties_autres_pct",
    "gagnantes_en_fin_de_duree",   # gains venus d'une vente en fin de durée, sans que l'objectif soit atteint
    "positions_jamais_vendues", "gain_net_jamais_vendues_eur",   # encore ouvertes à la fin des cours lus, comptées au
                               # dernier cours (A-1154) ; elles sont DANS les totaux, et montrées à part
    jours_pour_atteindre_l_objectif, "jours_pour_atteindre_l_objectif_moyenne", "jours_pour_atteindre_l_objectif_9_sur_10",
    "jours_de_garde", "jours_de_garde_moyenne",   # toutes les opérations, gagnantes ou non ; la première : la médiane
    "signaux_sans_cci",        # en un jeton : signaux écartés, leur rang du jour n'étant pas calculable
    "empreinte_des_resultats",   # sha256 du tableau des résultats dont vient la fiche
]
# UNE POSITION À LA FOIS, NON MESURÉE POUR UN ACHAT À PRIX FIXÉ (A-1666, relecture du 27-12-2026) : ce texte prend la place du nombre dans
# la case `operations` de la ligne « un_jeton », dont les autres mesures restent vides, et des trois cas et des départs perdants de la
# fourchette. Jamais zéro : zéro voudrait dire « aucun achat ». Écrit par FAIRE_LA_FICHE_COMPLETE ; lu par JOUER_UNE_LISTE_DE_REGLES
# et ENCHAINER_LES_STRATEGIES.
NON_MESURE_A_PRIX_FIXE = "non mesuré : achat à prix fixé, la veille on ne sait pas quels ordres passeront"
TEMOIN_COMME_LE_LIVRE = ENTETE_D_UN_TEMOIN + FICHE_COMPLETE
# LA FOURCHETTE SELON LE JOUR DE DÉPART (A-1669, Jean-Luc le 27-12-2026 à 00h34) : FOURCHETTE_<stratégie>_<essai>.csv, une ligne
# par version montrée et par durée, en un jeton. ÉCRITE et RANGÉE avec la fiche complète. À PART, et non des colonnes de plus
# à FICHE_COMPLETE : `lire_table` exige l'en-tête exact, les fiches déjà au carnet deviendraient illisibles. Son nom ne commence
# PAS par PREFIXE_DE_LA_FICHE : elle ne passe jamais pour une fiche. Absente au carnet : une ancienne
# fiche ; le lanceur refuse une fiche neuve sans elle. Nombres entiers. Aucun tirage au sort (Jean-Luc, 27-12-2026 à 12h47).
PREFIXE_DE_LA_FOURCHETTE = "FOURCHETTE_"
FOURCHETTE_SELON_LE_DEPART = [
    "id_version", "duree_ans",
    "mauvais_eur", "normal_eur", "bon_eur",   # gain net PAR AN, rangs 5 %, 50 % et 95 % des départs ; vides : période trop courte
    "departs_perdants_pct", "periodes_separees",   # la seconde : combien de fois la durée tient dans la période sans se recouvrir
    "departs_essayes",   # tous les jours de départ possibles
    "empreinte_des_resultats",
]
# CE QUE LE TRI A ÉCRIT DE SA DÉCISION (Jean-Luc, 27-12-2026 à 12h50) : SORTIE_DU_TRI_<stratégie>_<essai>.txt, copie à l'octet de la
# sortie de TRIER_LES_VARIANTES.py, que le carnet ne gardait pas. Rangée avec la fiche ; LUE pour dire la raison, jamais recalculée.
PREFIXE_DE_LA_SORTIE_DU_TRI = "SORTIE_DU_TRI_"
# LES FICHIERS QUE LE CODE DE CALCUL NOMME ET QUI NE COMPTENT PAS EN ENTIER dans `empreinte_des_donnees` : les registres
# partagés qui changent sans changer le calcul. Chacun porte ① LA VALEUR LUE À LA PLACE, obtenue en appelant la fonction
# du jeu nommée ici (jamais recopiée, R-708), ou « » : le jeu ne l'ouvre jamais ; ② sa raison. Sans cette liste, aucun
# lancement ne serait reconnu d'un soir à l'autre. ELLE SE PROUVE : tests/EPREUVES_DU_CARNET_DES_RESULTATS_Mer_23-12-2026.py
# (N20) joue pour de vrai et relève les fichiers ouverts ; un fichier ouvert qui n'est ni dans l'empreinte ni ici avec
# une valeur la fait rougir. Un fichier oublié ici ne fait jamais refuser à tort : il fait dire « données différentes ».
CARNET_LU_AUTREMENT = {
    "donnees/cours_maitre.csv": ("COURBE_DES_CALCULS.lire_les_operations",
                                 "grandit chaque soir ; le jeu en tire la liste des opérations sur titre, et les cours "
                                 "joués ont leur propre empreinte"),
    REGISTRE_DES_STRATEGIES: ("JUGE_DES_STRATEGIES.empreinte_des_reglages",
                              "grandit à chaque fiche ; seule la fiche jouée compte"),
    "donnees/DECLARATIONS_DATEES.csv": ("JOUER_LES_VERSIONS.case_des_types_de_la_declaration",
                                        "grandit à chaque déclaration ; le jeu en tire le découpage figé des types de "
                                        "marché que nomme celle de la fiche jouée"),
    "gouvernance/REGISTRE_REGLES.md": ("JOUER_LES_VERSIONS.seuil_du_type_perdant",
                                       "change à chaque règle ; le jeu en tire le seuil d'un type de marché perdant"),
    "donnees/claude_cours_nouveaux.csv": ("", "cours du soir, versés ensuite dans le fichier maître"),
    "donnees/indice_cac40_quotidien.csv": ("", "écrit chaque soir pour la météo du marché"),
    "donnees/meteo_du_marche.csv": ("", "écrit chaque soir par la météo du marché"),
    "donnees/historique_mesures.csv": ("", "écrit chaque soir : la performance du direct"),
    "donnees/signaux_du_jour.json": ("", "écrit chaque soir : les signaux du jour"),
    "donnees/claude_positions_ouvertes.csv": ("", "écrit chaque soir : les positions du direct"),
    "donnees/claude_journal_trades.csv": ("", "écrit chaque soir : les opérations du direct"),
    "donnees/claude_journal_lectures.csv": ("", "journal des lectures du soir"),
    "donnees/PROVENANCE_DES_FICHIERS.csv": ("", "dit d'où vient chaque donnée ; les données ont leur empreinte"),
    "donnees/GRILLE_R505_V2.csv": ("", "suivi des critères de la loi, lu par la porte du juge"),
    "donnees/RECU_DES_LIGNES_BRANCHEES.json": ("", "preuve des lignes de cette grille"),
    "gouvernance/PILOTE.md": ("", "fabriqué chaque soir"),
    "gouvernance/SOCLE.csv": ("", "la liste des fichiers vivants, fabriquée"),
}
TYPES_DE_LA_STRATEGIE_A_JOUER = {"strategie": str, "essai": str, "tranches": int, "cours_du_maitre": bool}

# LOT 0 — INTERFACES COMMUNES DES AGENTS DE MERCREDI 11-11-2026 (plan V7 ; écrit le Lun 09-11-2026). Ce que A, B, C et D
# LISENT dans la fiche et les fichiers partagés, fixé une fois, pour qu'aucun d'eux n'écrive dans ce fichier-ci. Un besoin
# nouveau mercredi ne s'ajoute pas ici par un agent : il se signale au Chat, qui l'ajoute en un seul geste.
#
# ① LA COLONNE `horizon` DE LA FICHE (agent A écrit la vente, B la reçoit au jugement) — trois formes, et elles seules :
#    « N » ou « Nj », N entier > 0, en SÉANCES · le mot `MOT_DE_L_HORIZON_AUCUNE` de programmes/COMMUN.py (« aucune » au
#    09-11-2026 ; il vit LÀ, une fois — R-708 : deux exemplaires d'une même valeur divergent toujours) = aucune durée
#    maximale, la position ne sort que sur objectif ou stop · tout le reste (vide, « 0 », « Intraday » de la fiche
#    C2-001…) est ILLISIBLE et refusé. En mémoire, « aucune » est `COMMUN.HORIZON_AUCUNE`, jamais None ; `lire_horizon`
#    le refuse (None), `lire_horizon_ou_aucune` le rend. Dans un fichier JSON — les `reglages` d'une déclaration datée —
#    il s'écrit par la chaîne de ce même mot, jamais par null : null y veut déjà dire « absent ». L'`hypothese` d'une
#    entrée du registre des essais ne le porte plus depuis le 14-11-2026 : elle porte l'empreinte des réglages du juge,
#    où « aucune » s'écrit par ce même mot (`JUGE_DES_STRATEGIES.empreinte_des_reglages`, CARNET partie 1). Deux essais qui ne diffèrent que par « 20 » / « aucune » sont deux essais différents.
#
# ② CE QUE LE CIRCUIT DU SOIR LIT DANS LA FICHE (agent C, détecteur seul) — les colonnes ci-dessous, chacune par LE
#    lecteur qui existe déjà, en l'IMPORTANT sans le modifier : C n'écrit pas dans le juge. Les lecteurs sont nommés
#    « programme:fonction », sans extension (même raison que FICHIERS_A_VENIR, plus bas).
LECTEURS_DE_LA_FICHE_POUR_LE_SOIR = {
    "module_signal": "JUGE_DES_STRATEGIES:signal_de_la_fiche",     # rend la fonction de signal et ses réglages
    "fonction_signal": "JUGE_DES_STRATEGIES:signal_de_la_fiche",
    "reglages_signal": "JUGE_DES_STRATEGIES:signal_de_la_fiche",
    "univers": "JUGE_DES_STRATEGIES:mnemoniques_de_l_univers",      # rend la liste des mnémoniques, la clé des valeurs
    "tp": "TENIR_LES_POSITIONS:reglages_du_registre",              # seuils et horizon : déjà lus par le soir
    "sl": "TENIR_LES_POSITIONS:reglages_du_registre",
    "horizon": "TENIR_LES_POSITIONS:reglages_du_registre",
}
# La GARDE DU SOIR (refuser une stratégie que le juge refuse, plan V6 bloc 9, confiée à C) : la colonne ou le fichier
# qui porte le refus N'EST PAS TRANCHÉ au 09-11-2026 (`etat_vie` de la fiche, ou le dernier verdict de `verdicts/`) —
# voir la note du lot 0. Rien n'est donc déclaré ici pour elle.
#
# ③ LE REGISTRE DES ESSAIS ET LA DÉCLARATION DATÉE (agent B) : leurs contrats existent déjà, plus bas
#    (NATURES_DES_ENTREES_D_ESSAI, DECLARATION_DATEE) et NE CHANGENT PAS au lot 0, hormis la façon d'écrire « aucune »
#    (①). Le BANC d'essai et l'épreuve à vérité connue (agent D) n'ont pas encore de fichier nommé : pas de contrat.

# journal des passages de collecte
LECTURE = [
    "horodatage_passage_paris", "modifiedTime_sheet_paris", "derniere_date_vue", "seance_nouvelle_oui_non",
    "statut",
]

# le calendrier de la Bourse de Paris — écrit à la main depuis la page officielle
# d'Euronext, lu par programmes/CALENDRIER_DE_LA_BOURSE.py (30-09-2026, R-758 : il
# reprend au circuit la connaissance des jours fériés que seules les boucles Cowork
# avaient). `etat` vaut FERME, DEMI_SEANCE (la bourse est ouverte), COUVERT_DEPUIS
# ou COUVERT_JUSQU_AU (les bornes au-delà desquelles le fichier ne sait rien).
# DEPUIS LE 27-10-2026, SES DEUX DERNIÈRES COLONNES SONT CELLES D'UN FICHIER ÉCRIT À LA MAIN
# (COLONNES_DES_SOURCES_A_LA_MAIN : source, citation, fichiers_cites) : le contrôle et la réparation
# de l'historique long lisent désormais le calendrier officiel (A-555 (b), décision de Jean-Luc du
# 27-10-2026 : combler les cinq demi-séances avec toute leur trace), et un fichier lu par la chaîne
# des 20 ans doit se remonter jusqu'à sa source (K23, A-578). `source` porte la page officielle,
# relue le 27-10-2026 ; `citation`, ce qu'elle dit du jour, puis l'histoire du premier relevé
# (08-09-2026, texte des boucles, ligne 179).
CALENDRIER = [
    "date", "etat", "source", "citation", "fichiers_cites",
]

# qui est vivant — FABRIQUER_LE_SOCLE écrit, le radar lit
SOCLE = [
    "chemin", "etat", "pourquoi", "lu_par",
]

# les extractions Boursorama — module consensus
CONSENSUS = [
    "date_extraction", "date_ref_ouvree", "valeur", "recommandation",
    "dernier_cours", "objectif_cours", "potentiel", "nb_analystes",
    "niveau",
]

# les cours bruts de la Bourse de Paris archivés par bnains.org, 2000 → 02-2017 — LIRE_LES_ARCHIVES_BNAINS
# écrit, REPARER_L_HISTORIQUE_LONG et CONTROLER_L_HISTORIQUE_LONG lisent (A-539, 04-10-2026).
# `code` : le code sous lequel bnains a rangé la ligne (SICOVAM avant 2003, ISIN ensuite).
COURS_BNAINS = [
    "valeur", "date", "code", "libelle",
    "open", "high", "low", "close", "volume",
]

# les droits de souscription vus dans les archives bnains — LIRE_LES_ARCHIVES_BNAINS écrit,
# CONTROLER_L_HISTORIQUE_LONG lit : la clôture du droit à son premier jour de cotation, rapportée à
# celle de l'action le même jour, dit de combien une série ajustée peut changer de rapport aux cours
# bruts le jour du détachement (A-539, 04-10-2026 ; relecture de Cowork de 21h54). Ce premier jour
# n'est PAS le jour du détachement : bnains montre souvent le droit une séance plus tard (07-10-2026).
DROITS_BNAINS = [
    "valeur", "code", "libelle", "premiere_seance", "derniere_seance", "seances",
    "cloture_premiere_seance",
]

# les jours de détachement officiels des droits de souscription — écrit À LA MAIN, une ligne par
# droit, chacune avec la phrase qui la prouve et son adresse ; CONTROLER_L_HISTORIQUE_LONG lit
# (A-539, 07-10-2026). La clé de jointure avec DROITS_BNAINS est (valeur, libellé du droit).
# Les trois dernières colonnes ne se remplissent que pour un droit ABSENT des archives bnains : les
# chiffres du document (cours de la veille, prix de souscription, actions anciennes pour une
# nouvelle), dont la valeur théorique du droit se CALCULE (AXA, juin 2006).
DETACHEMENTS_OFFICIELS = [
    "valeur", "libelle_du_droit", "jour_du_detachement", "source", "citation",
    "cours_veille", "prix_souscription", "anciennes_pour_une_nouvelle",
    # ajouté le 09-10-2026 (A-555 ⑥) : la valeur, en euros PAR ACTION de la société, de ce qui est
    # distribué en nature (actions d'une autre société) ; remplie seule avec `cours_veille`, les deux
    # colonnes du droit restant vides ; vide pour un droit ou des actions gratuites
    "valeur_distribuee",
    # ajouté le 10-10-2026 (décision de Jean-Luc, 09h39 : la règle officielle) : le dividende, en euros par
    # action, que les actions NOUVELLES ne toucheront pas et que les anciennes portent encore le jour du
    # détachement ; le droit vaut alors (cours − prix − dividende) ÷ (n + 1) — Société Générale, 21-02-2008,
    # 0,90 € : le document donne 5,86 € = (77,72 − 47,50 − 0,90) ÷ 5. Vide le plus souvent.
    "dividende_non_attache",
    # ajouté le 10-10-2026 (décision de Jean-Luc, 13h18 : « 1 » à « Écrire le programme qui confronte chaque citation
    # et chaque chiffre déclaré à son document gardé, et refuse ce qui n'y est pas ») : les phrases que la ligne tient
    # de ses documents GARDÉS, « fichier :: phrase », séparées par « ¦ » ; le fichier est celui du registre
    # temoins/DOCUMENTS_DES_DROITS_REGLE_OFFICIELLE_Sam_10-10-2026/DOCUMENTS.csv. Remplie par
    # etudes/outils/RELEVER_LES_PHRASES_DES_DOCUMENTS_GARDES.py, confrontée par
    # programmes/CONFRONTER_LES_CHIFFRES_AUX_DOCUMENTS.py. Exemple (Société Générale 2008) :
    # « SOCIETE_GENERALE_2008_BALO_2008-02-13.pdf :: Le prix de souscription est de 47,50 euros par action ».
    "phrases_des_documents_gardes",
    # ajouté le 10-10-2026 (même décision ; relecture indépendante du même jour) : pour chaque chiffre de la ligne
    # qu'aucune phrase gardée n'écrit, la raison, « nom_de_colonne : chiffre — raison », séparées par « ¦ » ; la raison
    # COMMENCE par le chiffre déclaré. La confrontation REFUSE un chiffre non prouvé sans raison ou dont la raison ne
    # commence pas par lui, et une raison pour un chiffre prouvé. Exemple (Kering 2013) :
    # « valeur_distribuee : 2,50375 — 10-10-2026 : calculée dans la citation, 20,03 € (ouverture de Groupe Fnac …) ÷ 8 ».
    "chiffres_sans_document",
    "fichiers_cites",
]

# les fenêtres où bnains porte des cours FAUX, ajustés d'avance d'un événement à venir — écrit À LA
# MAIN, une ligne par fenêtre, chacune avec sa source officielle, la phrase qui la prouve et la mesure
# qui le montre ; CONTROLER_L_HISTORIQUE_LONG les écarte de l'extrait bnains avant tout calcul, et
# REPARER_L_HISTORIQUE_LONG avec lui (A-539, 07-10-2026). Société Générale, 05-10-2009 : clôture
# officielle 52,20 €, bnains 49,47 €.
BARRES_BNAINS_FAUSSES = [
    "valeur", "premiere_seance", "derniere_seance", "source", "citation", "mesure", "fichiers_cites",
]

# LES BARRES DE PARIS RECTIFIÉES SUR DÉCISION — ÉCRIT À LA MAIN, une ligne par (valeur, séance) (04-11-2026, choix D6 à D9
# faits par le Chat sous la délégation de Jean-Luc du 01-11-2026 à 16h39, n°129). Chaque ligne dit une RÈGLE, jamais un
# cours : le cours se CALCULE depuis la source brute (R-728). Lu par programmes/CONTROLER_L_HISTORIQUE_LONG.py
# (`rectifier_paris`, dans `lire_paris`) : la réparation ET le rejeu de K23 voient donc le même Paris (R-708). `regle` est
# une clé de REGLES_DE_RECTIFICATION ; `depuis` dit d'où part la règle (une date AAAA-MM-JJ, un code de l'archive, ou
# vide). Les trois dernières colonnes sont COLONNES_DES_SOURCES_A_LA_MAIN (K23). Exemple : AIRBUS, 2001-06-19, « barre du
# fichier d'un autre jour », 2001-06-20 — chez bnains, les fichiers des 19 et 20-06-2001 sont échangés (30 valeurs sur
# 30 confrontables à Yahoo, trous_40 § 4.3).
BARRES_DE_PARIS_RECTIFIEES = ["valeur", "date", "regle", "depuis", "source", "citation", "fichiers_cites"]
# Les règles admises, et ce que `depuis` doit porter pour chacune. « barre du fichier d'un autre jour » : la barre de
# l'extrait bnains de la même valeur au jour `depuis` (lue AVANT toute rectification : deux jours échangés se rectifient
# l'un par l'autre sans s'écraser). « plus bas et plus haut ramenés à l'ouverture et à la clôture » : la barre du jour, plus
# bas = min(plus bas, ouverture, clôture), plus haut = max(plus haut, ouverture, clôture) ; `depuis` vide ; refusée si
# elle ne change rien. « ligne d'un autre code dans l'archive du jour » : la ligne de code `depuis` du fichier du jour de
# l'archive bnains (donnees/sources_bnains/archives_bnains/<année>.ZIP), là où l'extrait ne l'a pas prise — exemple :
# BOUYGUES, 2011-11-04, FR0011121888 (« BOUYGUES OPR »).
# Chaque règle porte un NOM (13-11-2026, superviseur R-759 après le gel, c13) : les programmes et les épreuves désignent une
# règle par son nom, jamais par sa position dans REGLES_DE_RECTIFICATION — une adresse par position attacherait une
# sûreté à la mauvaise règle, sans un mot, si l'ordre du tuple changeait.
REGLE_AUTRE_JOUR = "barre du fichier d'un autre jour"
REGLE_RAMENEE = "plus bas et plus haut ramenés à l'ouverture et à la clôture"
REGLE_AUTRE_CODE = "ligne d'un autre code dans l'archive du jour"
REGLES_DE_RECTIFICATION = (REGLE_AUTRE_JOUR, REGLE_RAMENEE, REGLE_AUTRE_CODE)
# LA SÛRETÉ DE CHAQUE RÈGLE (05-11-2026, superviseur R-759 de VINGT, D3) : les colonnes de cours (contrat COURS_MAITRE,
# celui de historique_long_repare.csv) qu'une barre rectifiée par cette règle NE GARANTIT PAS. Une conséquence de la règle, écrite UNE
# fois, ici, et lue par `bornes_non_sures` de programmes/CONTROLER_L_HISTORIQUE_LONG.py : jamais un mot dans une citation.
# « ramenés » : la barre de bnains était incohérente ; ramener le plus bas et le plus haut à l'ouverture et à la clôture la
# rend cohérente, mais le vrai plus bas est AU PLUS celui écrit, et le vrai plus haut AU MOINS celui écrit (choix D6 :
# « plus bas ou plus haut NON SÛR » ; Yahoo dément la règle sur une partie des barres, trous_40). Exemple réel : SAFRAN
# 2015-12-31. Les deux autres règles reprennent une barre telle que l'archive l'écrit : aucune borne n'est en doute.
BORNES_NON_SURES_PAR_REGLE = {REGLE_AUTRE_JOUR: (),
                              REGLE_RAMENEE: ("high", "low"),
                              REGLE_AUTRE_CODE: ()}

# les clôtures de la même action à la Bourse de Francfort (Yahoo, symbole « .F »), du 03-01-2000 au
# 28-02-2017 — écrit par etudes/outils/CONFRONTER_A_FRANCFORT.py ; CONTROLER_L_HISTORIQUE_LONG et
# REPARER_L_HISTORIQUE_LONG les lisent comme TROISIÈME source, pour trancher entre Yahoo et bnains
# (A-539, 07-10-2026). BNP Paribas, 13-09-2011 : bnains 28,00, Francfort 27,995, Yahoo 27,15.
COURS_DE_FRANCFORT = ["valeur", "symbole", "date", "close"]

# L'indice CAC 40, une clôture par séance, relevé à DEUX sources : les archives quotidiennes de bnains
# (ligne « CAC 40 », code FR0003500008) et Yahoo (^FCHI) ; une case vide quand la source n'a rien.
# Écrit par etudes/outils/LIRE_L_INDICE_CAC40.py ; CONTROLER_L_HISTORIQUE_LONG et REPARER_L_HISTORIQUE_LONG
# le lisent pour dire, une séance où Yahoo et bnains se contredisent sur plusieurs valeurs, laquelle des
# deux reproduit l'indice (A-539, 07-10-2026). 07-05-2010 : les clôtures de Paris reproduisent l'indice,
# celles de Yahoo s'en écartent de 7,5 points.
INDICE_CAC40 = ["date", "bnains", "yahoo"]
# Lu aussi, depuis le 10-10-2026, par programmes/CALENDRIER_DE_LA_BOURSE.py (`lire_les_seances`) : c'est le
# calendrier des séances du passé (R-110 ① : une séance est un jour où l'indice est publié).
# Lu aussi, depuis le 27-11-2026, par programmes/DATER_LES_TYPES_DE_MARCHE.py (lot L5 du plan R505).

# LES TYPES DE MARCHÉ (A-1064, A-1078 étape 2, A-1091 ; décisions de Jean-Luc du 27-11-2026). Le découpage de
# l'indice CAC 40 en HAUSSE ou BAISSE croisé avec CALME ou AGITÉ vit à UN seul endroit,
# programmes/DATER_LES_TYPES_DE_MARCHE.py (R-708). C'est une datation APRÈS COUP (un sommet n'est connu que des mois
# plus tard ; le seuil d'agitation est pris sur toute la période) : elle sert à JUGER le passé (les époques de
# l'étape 2) et à l'afficher, JAMAIS comme indicateur du jour — ni pour le réglage « quand jouer » de la moulinette,
# ni pour la météo, ni pour le hasard du contrôle 2 (A-1079, Jean-Luc, 27-11-2026 à 16h30 ; A-1105). Le type du jour
# même vient de MODULE_QUAND_JOUER.decoupage_du_jour_meme, et MODULE_QUAND_JOUER.admis refuse un découpage après coup
# (lot I1FIX3, 29-11-2026, défaut L5-2 de Cowork : avant, cette ligne annonçait la moulinette et la météo comme
# lecteurs de ce découpage).
# ① SES RÉGLAGES : donnees/REGLAGES_DES_TYPES_DE_MARCHE.csv, une ligne par paramètre ; `unite` dit dans quelle
# unité la valeur est écrite (les durées de Pagan et Sossounov sont en MOIS, converties en séances par le
# programme) ; `source` dit d'où vient la valeur, `raison` pourquoi elle est là.
REGLAGES_DES_TYPES_DE_MARCHE = ["parametre", "valeur", "unite", "source", "raison"]
# Les paramètres attendus, chacun avec son unité ; un paramètre absent, en double, inconnu ou dans une autre
# unité est REFUSÉ par `lire_les_reglages`.
# La levée de Pagan et Sossounov se mesure sur le LOGARITHME du cours (programme des auteurs, bbstkjae.prg,
# `abs(x[nind]-x[cind]) .> .2` sur « the log of monthly US stock prices ») : son unité est « logarithme ».
# Le pas de temps (quotidien ou mensuel) est un choix déclaré (défaut D6 de la relecture V1 du 27-11-2026).
# Le paramètre `retrait_dans_un_cycle` du lot L5 est RETIRÉ le 27-11-2026 (lot L5-CORR, défaut D1) : la règle
# des auteurs le tranche (« choose highest peak and lowest trough », bbstkjae.prg l.278).
PARAMETRES_DES_TYPES_DE_MARCHE = (
    ("methode", "—"), ("pas_de_temps", "—"), ("fenetre_des_sommets", "mois"), ("censure", "mois"),
    ("phase_minimale", "mois"), ("cycle_minimal", "mois"), ("seuil_de_levee", "logarithme"),
    ("durees_minimales", "—"), ("seuil_de_hausse", "fraction"), ("seuil_de_baisse", "fraction"),
    ("fenetre_de_volatilite", "seances"), ("centile_d_agitation", "fraction"),
)
# PS : Pagan et Sossounov (sommets et creux dans une fenêtre, puis durées minimales) ; LT : Lunde et Timmermann
# (filtre d'amplitude, seuils de hausse et de baisse).
METHODES_DES_TYPES_DE_MARCHE = ("PS", "LT")
# quotidien : les séances, durées converties au nombre mesuré de séances par mois ; mensuel : les cours de fin de
# mois, comme les auteurs, chaque retournement reporté sur la dernière séance de son mois.
PAS_DE_TEMPS_DES_TYPES_DE_MARCHE = ("quotidien", "mensuel")
# ② SA SORTIE, une ligne par séance : `sens` HAUSSE ou BAISSE ; `epoque` numéro de la phase (1 = la première) ;
# `phase_terminee` 1 si la phase a ses deux bouts datés, 0 pour les deux phases ouvertes des bords ;
# `volatilite` écart-type glissant des rendements quotidiens (vide tant qu'il n'est pas connu) ; `agitation`
# CALME, AGITE ou INCONNUE ; `type` l'un de TYPES_DE_MARCHE_ADMIS.
TYPES_DE_MARCHE = ["date", "cloture", "sens", "epoque", "phase_terminee", "volatilite", "agitation", "type"]
TYPES_DE_MARCHE_ADMIS = ("HAUSSE_CALME", "HAUSSE_AGITEE", "BAISSE_CALME", "BAISSE_AGITEE", "INCONNU")
# ③ LE DÉCOUPAGE FIGÉ (A-1063, A-1064 ⑤ : figé AVANT de regarder les résultats d'une stratégie) : l'option
# `figer` de DATER_LES_TYPES_DE_MARCHE.py écrit le CSV au contrat TYPES_DE_MARCHE et, à côté, une fiche JSON
# (même chemin + « .fige.json ») portant ces clés : la période (`jusqu_au`, première et dernière séance, nombre),
# l'empreinte des séances lues (`empreinte_entree`, sha256 des lignes « date;clôture » datées), celle du fichier de
# l'indice, des réglages, du programme et du CSV écrit (`empreinte_sortie`), les réglages, les points, l'heure.
FIGEAGE_DES_TYPES_DE_MARCHE = ("jusqu_au", "premiere_seance", "derniere_seance", "seances", "empreinte_entree",
                               "empreinte_indice", "empreinte_reglages", "empreinte_programme", "empreinte_sortie",
                               "reglages", "points", "fige_le")
# ④ LA CASE `epoques` DE LA DÉCLARATION NOMME LE DÉCOUPAGE FIGÉ (lot essai-m1-juge, 03-12-2026 ; décision de
# Jean-Luc du 03-12-2026 à 08h25, « 1 », BACKLOG A-1197 : « c'est le JUGE qui s'adapte. MODULE_JUGEMENT lit les
# QUATRE TYPES DE MARCHÉ REGROUPÉS de R-505 v2 (A-1078), et non plus des époques chronologiques contiguës »). La case
# s'écrit « TYPES DE MARCHÉ FIGÉS : <chemin du CSV figé, relatif à la racine> @ <empreinte_sortie de sa fiche> » :
# le chemin dit QUEL découpage, l'empreinte interdit de le changer après la déclaration (R-505 v2 étape 2 ⑤ : « figé
# AVANT de regarder les résultats d'une stratégie »). Écrit ICI une fois (R-708) ; lu par
# `MODULE_JUGEMENT.lire_la_case_des_types_de_marche`, et par elle seule.
MARQUE_DES_TYPES_DE_MARCHE_FIGES = "TYPES DE MARCHÉ FIGÉS :"
# ⑤ LA SENSIBILITÉ DU DÉCOUPAGE, AFFICHÉE ET JAMAIS CHOISIE (lot T, 03-12-2026 ; ligne E2-3 de la grille). La loi
# R-505 v2, étape 2 ③ (décision de Jean-Luc du 27-11-2026 à 16h03, A-1078) : « Les seuils (baisse de 15, 20 ou 25 % ;
# fenêtre de volatilité) sont fixés par programme, avec leur raison […], et le résultat est toujours AFFICHÉ aux autres
# seuils » ; table des seuils de la loi, ligne `seuil_hausse_baisse` : « résultat toujours affiché aussi par le filtre
# de Lunde et Timmermann aux seuils de 15, 20 et 25 % ». Décision de Jean-Luc du 03-12-2026 à 14h09 (A-1215) : la
# fenêtre d'agitation se choisit parmi 5, 10, 21 et 63 séances (et le rapport 21/63) par une mesure, « toutes les
# fenêtres sont affichées à côté, en sensibilité, et ne servent jamais à rechoisir ». Les valeurs ci-dessous sont
# les VARIANTES AFFICHÉES, jamais un réglage : le découpage figé ne lit que donnees/REGLAGES_DES_TYPES_DE_MARCHE.csv.
# Le rapport 21/63 n'est pas une fenêtre de volatilité de DATER_LES_TYPES_DE_MARCHE (aucun seuil « naturel », ⑨ ⑤ du
# programme de la mesure) : il n'est pas affiché ici ; son score est dans la mesure d'A-1218.
# Lunde et Timmermann ont deux seuils (hausse et baisse) ; la loi en donne trois valeurs sans dire lequel : la
# variante les met TOUS LES DEUX à la même valeur, comme l'option `mesures` du programme depuis le lot L5.
SEUILS_LT_AFFICHES = (0.15, 0.20, 0.25)            # fraction (0,20 = 20 %)
FENETRES_D_AGITATION_AFFICHEES = (5, 10, 21, 63)   # séances
# Le fichier de sensibilité, écrit par `DATER_LES_TYPES_DE_MARCHE.figer` À CÔTÉ du découpage figé (même chemin +
# « .sensibilite.csv »), APRÈS lui : une ligne par variante. `variante` son nom ; `parametre` et `valeur` le réglage
# changé ; `seances_communes`, `sens_changes`, `types_changes` les séances de la période, et combien changent de sens
# ou de type par rapport au découpage figé ; `phases_terminees` le nombre d'époques terminées de la variante ;
# `motif` vide, ou « impossible : … » si la variante ne peut pas dater la période ; `role` toujours
# ROLE_DE_LA_SENSIBILITE.
SENSIBILITE_DES_TYPES_DE_MARCHE = ["variante", "parametre", "valeur", "seances_communes", "sens_changes",
                                   "types_changes", "phases_terminees", "motif", "role"]
ROLE_DE_LA_SENSIBILITE = "AFFICHÉ, JAMAIS CHOISI"

# LA NATURE DE CHAQUE TROU — la seule chose qu'on ne calcule pas sur un trou (R-111 ⑤, décision de Jean-Luc du
# 10-10-2026). Un trou est une séance du calendrier sans cours pour une valeur ; la liste des trous se RECALCULE à
# chaque lecture par programmes/LIRE_LES_COURS.py, qui seul lit ce fichier. On n'y écrit que ce qu'on a DÉCIDÉ :
# `nature` vaut SUSPENSION (cotation suspendue par Euronext), DONNEE_PERDUE (la Bourse a coté, la source ne l'a pas
# gardé) ou INCONNUE (cherché sans trouver) ; `preuve` dit d'où vient la nature (un avis d'Euronext, par exemple) ;
# `decide_par` et `le` disent qui l'a tranchée et quand (R-109 : Jean-Luc décide). Une ligne par valeur et par
# séance. Exemple à trancher : Bouygues, du 03 au 10-11-2011, 6 séances sans cours dans l'historique réparé.
NATURE_DES_TROUS = ["mnemonique", "date", "nature", "preuve", "decide_par", "le"]
NATURES_DES_TROUS = ("SUSPENSION", "DONNEE_PERDUE", "INCONNUE")

# LES DEUX TABLES DE LA RÈGLE I-3 (17-08-2026 : une table des sociétés avec leurs entrées et sorties de l'indice, une
# table de leurs identités datées). Décision de Jean-Luc du 11-10-2026 à 22h57 (« Oui » : les construire, sans toucher
# au référentiel des valeurs que lisent quinze programmes) et du 12-10-2026 à 07h47 (« Oui dépose les »).
# LES PASSAGES — FABRIQUÉ par etudes/outils/RELEVER_LA_COMPOSITION_DU_CAC40.py, jamais écrit à la main (R-728) : une
# ligne par suite continue de séances où une ligne de cotation était dans le CAC 40, depuis le 03-01-2000.
# `isin_bnains` et `libelle_bnains` sont ceux de l'historique archivé par bnains ; `derniere_seance` est vide pour
# une ligne encore dans l'indice ; `preuve_entree` et `preuve_sortie` disent d'où vient chaque date (l'avis officiel
# d'Euronext, sinon la note ou la colonne de bnains). Exemple : Aventis, dernière séance le 18-06-2004 (avis 2004-1786,
# « provisoirement retirée … à l'issue de la séance du 18 juin 2004 »).
PASSAGES_DANS_LE_CAC40 = ["isin_bnains", "libelle_bnains", "premiere_seance", "derniere_seance", "preuve_entree",
                          "preuve_sortie"]
# LES IDENTITÉS — écrit À LA MAIN, une ligne par société et par période où son nom coté, son mnémonique et son ISIN
# sont restés les mêmes. `numero` est le numéro interne de la société, stable quand elle change de nom ; `debut` vide
# veut dire « avant le 03-01-2000 », `fin` vide « aujourd'hui » ; `preuve` cite la source ; `etat` dit ce qui reste à
# faire (« relevé par agent », « à compléter », « à trancher »). Exemple : Engie, numéro 14, trois lignes — Gaz de
# France (GAZ), GDF SUEZ (GSZ) du 22-07-2008, ENGIE (ENGI) du 31-07-2015, même ISIN FR0010208488.
IDENTITES_DES_SOCIETES = ["numero", "societe", "debut", "fin", "nom_cote", "mnemonique", "isin", "preuve", "etat"]
# Ce que la colonne `mnemonique` porte quand le mnémonique d'une société n'a pas été trouvé (25 sociétés au
# 14-11-2026, dont Dexia, numéro 41). Lu par l'ASSEMBLAGE des 20 ans, qui n'écrit pas les barres d'une telle société, et
# par le LECTEUR UNIQUE, qui ne la reconnaît sous aucun mnémonique (livraison QE, A-713 ①, 14-11-2026) : un seul
# endroit pour les deux bouts (R-708 : deux écritures d'une même valeur divergent toujours).
MNEMONIQUE_NON_TROUVE = "non trouvé"

# LES AVIS DES BANQUES (24-12-2026, A-1647 étape 2) — une seule table des avis publiés par les banques sur les sociétés du
# CAC 40, chacun rattaché à la séance où l'on pouvait le connaître. ÉCRITE par programmes/FABRIQUER_LES_AVIS_DES_BANQUES.py,
# jamais à la main (R-728) ; LUE par le seul programmes/LIRE_LES_AVIS_DES_BANQUES.py (R-708). Le sens de chaque colonne :
#   mnemonique           la clé de la société, celle du lecteur des cours (« AC », « SORTIE67 »)
#   banque               le nom unique de la banque (donnees/sources_avis/BANQUES_DES_AVIS.csv)
#   date_publication     AAAA-MM-JJ ; la plus TARDIVE quand deux sources donnent le même avis à deux dates
#   heure                HH:MM à Paris, vide si la source ne la donne pas
#   seance_connue        la séance à la CLÔTURE de laquelle l'avis est réputé connu : c'est la seule date qu'un signal lit
#   nature               NOTE (l'avis lui-même) · OBJECTIF (le titre ne parle que de l'objectif de cours) · MENTION (la
#                        banque est citée, l'avis n'a pas été lu)
#   avis_avant, avis_apres  acheter · conserver · vendre · vide (inconnu)
#   sens                 relevé · abaissé · maintenu · ouverture · vide (inconnu)
#   origine_du_sens      ECRIT (la source le dit) · DEDUIT (comparé au dernier avis connu de la même banque) · vide
#   jours_depuis_l_avis_avant  quand avis_avant est déduit : l'âge en jours de calendrier de cet avis ; vide sinon
#   objectif, devise     l'objectif de cours lu, vide le plus souvent
#   sources              « finanzen », « bfm » ou « bfm+finanzen »
#   lignes_d_origine     « fichier:ligne » de chaque ligne réunie, séparées par « + »
AVIS_DES_BANQUES = ["mnemonique", "banque", "date_publication", "heure", "seance_connue", "nature", "avis_avant",
                    "avis_apres", "sens", "origine_du_sens", "jours_depuis_l_avis_avant", "objectif", "devise", "sources",
                    "lignes_d_origine"]
NIVEAUX_D_UN_AVIS = ("vendre", "conserver", "acheter")   # du plus bas au plus haut : l'ordre dit « relevé » ou « abaissé »
SENS_D_UN_AVIS = ("relevé", "abaissé", "maintenu", "ouverture")
NATURES_D_UN_AVIS = ("NOTE", "OBJECTIF", "MENTION")
ORIGINES_DU_SENS_D_UN_AVIS = ("ECRIT", "DEDUIT")
# Les trois tables ÉCRITES À LA MAIN que lit le fabricant. BANQUES : chaque écriture d'une banque, son nom unique, sa
# nature (BANQUE, ou PRESSE : un journal n'est pas une banque), le numéro de la société cotée qu'elle est elle-même
# (`societe_maison` : une banque ne se note pas) et la raison d'un rapprochement. SOCIETES : le nom de société d'une
# source, entre deux dates, et le numéro qu'il désigne dans IDENTITES_DES_SOCIETES ; numéro vide = on ne sait pas, rien
# n'est relié, et `raison` dit pourquoi ; suite_coupee = « oui » quand la société change à la date de début (fusion) : un
# avis d'avant cette date ne sert plus d'avis d'avant. TITRES : un titre de BFM Bourse que les motifs liraient mal ;
# `ligne_d_origine` (« fichier:ligne », comme dans la table), son texte exact, sa juste lecture et sa raison.
BANQUES_DES_AVIS = ["ecriture", "banque", "nature", "societe_maison", "raison"]
SOCIETES_DES_AVIS = ["source", "nom_source", "debut", "fin", "numero", "suite_coupee", "raison"]
TITRES_LUS_A_LA_MAIN = ["ligne_d_origine", "texte", "nature", "avis_avant", "avis_apres", "sens", "raison"]

# Les ajustements que Yahoo applique à ses cours, jugés un par un contre une source officielle (A-539, 08-10-2026).
# Écrit À LA MAIN, une ligne par ajustement, chacune avec sa preuve — comme DETACHEMENTS_OFFICIELS. Lu par
# etudes/outils/MESURER_LES_AJUSTEMENTS_DE_YAHOO.py, qui mesure chaque ajustement et signale celui qui n'a pas de
# ligne ici. Crédit Agricole, 22-05-2018 : Yahoo déclare une division « 27 pour 26 » ; le dividende était payé en
# espèces seulement — la division est fausse. La dernière colonne, facteur_a_defaire, n'est remplie que pour un
# ajustement que la réparation retire (décision de Jean-Luc du 08-10-2026 à 11h14 : « S'il y a des erreurs, il faut
# les corriger ») : « a/b », chiffres du document officiel ; les cours d'avant la date sont multipliés par a/b et les
# volumes divisés, ce qui annule ce que Yahoo a fait. Lu aussi par CONTROLER_L_HISTORIQUE_LONG (`lire_a_defaire`).
AJUSTEMENTS_DE_YAHOO = ["valeur", "date", "ce_que_yahoo_declare", "verdict", "source", "citation", "facteur_a_defaire",
                        "fichiers_cites"]
# Les dividendes et les divisions que Yahoo déclare pour chaque valeur, relevés par le même outil (une ligne par
# événement ; montant en euros pour un dividende, rapport nouvelles ÷ anciennes pour une division).
EVENEMENTS_YAHOO = ["valeur", "symbole", "type", "date", "montant_ou_rapport"]

# Le journal des réparations de l'historique long — programmes/REPARER_L_HISTORIQUE_LONG.py écrit une ligne par geste
# posé sur une ligne de cours (valeur, date) ; programmes/CONTROLER_L_HISTORIQUE_LONG.py lit (K20 : les lignes
# « aligné » ; K23 : chaque ligne du fichier se refait en rejouant ce journal, `lignes_non_rejouees`). `close_avant`
# vide : la ligne n'existe pas avant le geste ; `close_apres` vide : le geste retire la ligne (ou ne l'écrit pas) ;
# `depart` : d'où part le geste — « ligne » (l'état de la ligne à ce moment), « paris » (la barre brute de bnains du
# jour, hors barres prouvées fausses : `lire_paris`), vide quand le geste n'écrit pas de ligne ;
# `facteur` : le facteur EFFECTIVEMENT appliqué aux quatre prix du
# départ, en pleine précision ; `facteur_volume` : celui appliqué au volume du départ. Un geste qui n'applique rien
# (« gardé ») écrit 1 et 1 ; un facteur seulement mesuré, non appliqué, va dans la `raison`. Exemple : ACCOR,
# 2000-01-03, « défait », 33.8269 → 48.00000567595679, facteur 1.4189891972352415, facteur_volume 0.704727, départ
# « ligne ». Déclaré le 13-10-2026 (A-578) ; `facteur_volume` et `depart` ajoutés, `facteur` en pleine précision, le
# 18-10-2026 : la réparation appliquait des divisions et un facteur de volume que le journal n'écrivait pas, et K23
# refusait 1 010 gestes et 611 lignes qu'on ne pouvait pas refaire (superviseur R-759 du même jour).
JOURNAL_DES_REPARATIONS = ["valeur", "date", "geste", "close_avant", "close_apres", "facteur", "raison",
                           "facteur_volume", "depart"]
# Les gestes du journal, et d'où chacun part — un seul endroit (R-708). programmes/REPARER_L_HISTORIQUE_LONG.py en DÉDUIT
# la colonne `depart` au moment d'écrire ; K23 (CONTROLER_L_HISTORIQUE_LONG, `lignes_non_rejouees`) refuse un geste
# absent d'ici ou écrit avec un autre départ. « ligne » : le geste part de l'état de la ligne ; « paris » : de la barre
# brute de bnains du jour ; vide : le geste retire la ligne ou ne l'écrit pas. Mesuré sur le journal du 18-10-2026 :
# chaque geste n'y a qu'un seul départ (superviseur n° 2, R-759). Raison : un geste renommé ou inventé passait (relecture
# du 18-10-2026). Exemple : « comblé » → « paris ».
GESTES_DU_JOURNAL = {"défait": "ligne", "ajusté": "ligne", "aligné": "ligne", "gardé": "ligne",
                     "reconstruit": "paris", "recalé": "paris", "corrigé": "paris", "remplacé": "paris", "comblé": "paris",
                     "retiré": "", "écarté": "", "non comblé": "",
                     # depuis le 31-10-2026 : une séance posée depuis la barre d'ABC Bourse du jour (décision de Jean-Luc
                     # de 20h11, annexe n°37ter : Unibail du 01-03-2017 au 13-04-2023)
                     "versé": "abc"}
# Les deux valeurs de la colonne `source` de l'historique long réparé : la ligne vient de Yahoo (le fichier d'origine),
# ou d'une barre de Paris (bnains). Toute autre valeur est refusée par K23 (relecture du 18-10-2026 : « Yahoo », vide,
# « bnain » passaient). Exemple : AIR LIQUIDE, 2000-01-04, comblé depuis Paris → « bnains ».
SOURCE_YAHOO, SOURCE_PARIS = "yahoo", "bnains"
# Depuis le 31-10-2026, une troisième : la ligne vient d'une barre de Paris téléchargée chez ABC Bourse (décision de
# Jean-Luc du 31-10-2026 à 20h11, annexe n°37ter : « tu donnes bien l'origine, j'espère »). Exemple :
# UNIBAIL-RODAMCO-WESTFIELD, 2017-03-01 → « abc ».
SOURCE_ABC = "abc"
# La provenance des fichiers (A-578, décision de Jean-Luc du 13-10-2026, « Les deux, dans l'ordre ») — écrit À LA MAIN
# ou par le programme qui produit le fichier : une ligne par fichier produit, dans un état donné (son empreinte).
# `fichier` : le chemin depuis la racine du dépôt · `sha256` : l'empreinte du fichier dans cet état · `produit_par` : le
# chemin du programme qui l'a écrit, ou TELECHARGEMENT pour un fichier pris hors du dépôt, ou ECRIT_A_LA_MAIN · `lu` :
# les chemins des fichiers lus, séparés par « ; » (vide pour un téléchargement et pour un fichier écrit à la main) ·
# `adresse` : d'où vient un téléchargement (vide pour un fichier écrit à la main) · `le` : la date de production,
# AAAA-MM-JJ · `preuve` : la décision ou le commit qui l'atteste (obligatoire pour un fichier écrit à la main). Exemple
# attendu : l'archive 2000 de bnains, « téléchargement », adresse sur www.bnains.org, empreinte b6c465a7…
# (donnees/sources_bnains/ARCHIVES_BNAINS.csv).
PROVENANCE_DES_FICHIERS = ["fichier", "sha256", "produit_par", "lu", "adresse", "le", "preuve"]
# Les deux sortes de premier maillon d'une chaîne de provenance, valeurs de `produit_par` (K23, `maillons_manquants`) :
# TELECHARGEMENT — un fichier pris hors du dépôt, à une adresse http(s), avec son empreinte ; ECRIT_A_LA_MAIN — un fichier
# écrit par une personne ou un agent à partir de documents, présent au dépôt, sans fichier lu ni adresse, avec sa preuve,
# et qui cite sa source LIGNE PAR LIGNE dans les colonnes COLONNES_DES_SOURCES_A_LA_MAIN : `source`, des adresses
# http(s) entières séparées par « ; » (ou vide) ; `citation`, non vide ; `fichiers_cites`, des chemins de fichiers du
# dépôt séparés par « ; » (ou vide), chacun PRÉSENT au dépôt et remonté à son tour (un fichier cité absent est refusé,
# même inscrit comme téléchargement : réponse de Jean-Luc du 19-10-2026, « 1 — Oui, le refuser ») ; au moins une
# adresse ou un fichier cité par ligne. La
# colonne `fichiers_cites` (dernière colonne de DETACHEMENTS_OFFICIELS, BARRES_BNAINS_FAUSSES et AJUSTEMENTS_DE_YAHOO) :
# décision de Jean-Luc du 19-10-2026 à 08h23 (« 1 » à « Une colonne à part pour les fichiers cités ») ; chercher des
# chemins dans le texte libre de `source` laissait des trous (superviseur n° 2 du même jour). Décision de Jean-Luc du 19-10-2026 à
# 07h05 (« 1 » à « Ajouter au registre une origine « écrit à la main », avec sa preuve ») ; la condition des colonnes
# vient du superviseur du même jour (R-759) : sans elle, le fichier Yahoo nettoyé, d'origine perdue, inscrit « à la
# main », passait K23. Exemple : donnees/sources_bnains/BARRES_BNAINS_FAUSSES.csv, chaque ligne avec sa source et sa
# citation. « Au dépôt » veut dire, dans K23, « dans le dossier contrôlé » : le verdict qui fait foi est celui d'une
# copie fraîche du dépôt (décision de Jean-Luc du 19-10-2026 à 19h56 ; voir le ④ de `maillons_manquants`).
# LES DIVISIONS PROUVÉES PAR UN DOCUMENT OFFICIEL — ÉCRIT À LA MAIN, une ligne par division (31-10-2026, lot de
# comblement d'A-633). Lu par programmes/RECONSTRUIRE_L_HISTORIQUE_LONG.py (`lire_divisions_officielles`), qui en fait
# des opérations de la liste unique, de preuve « document officiel ». Une division de cette table est PORTÉE par le
# comblement d'un début de série ; la même division vue seulement chez bnains l'ARRÊTE (règle de fond du superviseur
# R-759 du 31-10-2026, 19h30). `actions_avant` et `actions_apres` : une action d'avant devient `actions_apres ÷
# actions_avant` actions ; le facteur de la courbe d'avant la date vaut `actions_avant ÷ actions_apres`. `date` : la
# première séance de Paris au nouveau cours. Les trois dernières colonnes sont COLONNES_DES_SOURCES_A_LA_MAIN (K23).
# Exemple : STMICROELECTRONICS, 2000-05-09, 1, 3 (« three-for-one stock split », 6-K de 2000 ; décision de Jean-Luc du
# 31-10-2026 à 19h23).
DIVISIONS_OFFICIELLES = ["valeur", "date", "actions_avant", "actions_apres", "source", "citation", "fichiers_cites"]

# LES DIVISIONS D'ACTIONS DES SOCIÉTÉS SORTIES DU CAC 40 — ÉCRIT À LA MAIN, une ligne par division (22-12-2026, A-807
# LU2-1 et A-1624). Lu par programmes/COURBE_DES_CALCULS.py (`divisions_des_sorties`) : sans lui, une division se lit comme
# une chute de moitié ou plus. `date` est la première séance où le cours du témoin des 20 ans est divisé.
FICHIER_DES_DIVISIONS_DES_SORTIES = "donnees/sources_officielles/DIVISIONS_DES_SOCIETES_SORTIES.csv"
DIVISIONS_DES_SOCIETES_SORTIES = ["mnemonique", "date", "actions_avant", "actions_apres", "source", "ce_que_dit_la_source"]
# LES BARRES DE YAHOO DÉGRADÉES — ÉCRIT À LA MAIN, une ligne par barre (31-10-2026, décision de Jean-Luc de 21h04,
# annexe n°47). Lu par programmes/REPARER_L_HISTORIQUE_LONG.py (`lire_les_degradees`) : chaque barre est écartée (geste
# « écarté », la barre entière dans la raison) puis comblée depuis Paris par `combler`. `constat` : la mesure qui la
# condamne (volume recopié, barre plate, clôture fausse). Les trois dernières colonnes sont
# COLONNES_DES_SOURCES_A_LA_MAIN (K23). Exemple : ACCOR, 2008-12-01, « D volume recopié ; volume +55.1% ; … ».
BARRES_YAHOO_DEGRADEES = ["valeur", "date", "constat", "source", "citation", "fichiers_cites"]
# LES CAUSES DES SÉANCES SANS COURS — ÉCRIT À LA MAIN (31-10-2026, décision de Jean-Luc de 21h08, annexe n°48). Lu par
# programmes/CONTROLER_LES_CAUSES_DES_TROUS.py : toute séance du calendrier sans cours d'une valeur de l'historique long
# est couverte par une ligne et une seule (valeur, debut, fin inclus), dont la cause est dans CAUSES_DES_TROUS, avec une
# preuve (document ou mesure) ; « source perdue » exige les sources cherchées et leur réponse. Exemple : ENGIE,
# 2000-01-03, 2005-07-07, « pas encore cotée », avis Euronext d'admission de Gaz de France du 07-07-2005.
CAUSES_DES_SEANCES_SANS_COURS = ["valeur", "debut", "fin", "cause", "preuve", "sources_cherchees"]
CAUSES_DES_TROUS = ("pas encore cotée", "plus cotée", "hors indice", "suspension", "source perdue")
TELECHARGEMENT, ECRIT_A_LA_MAIN = "téléchargement", "écrit à la main"
COLONNES_DES_SOURCES_A_LA_MAIN = ("source", "citation", "fichiers_cites")

# Les fichiers RÉPARÉS : chacun avec le programme qui l'écrit, depuis la racine du dépôt (A-578, 13-10-2026). Un fichier
# réparé se DÉCLARE, il ne se déduit pas de son en-tête : relecture de Cowork du 13-10-2026 (91d4ac8, cassure I) — le
# fichier réparé privé de sa colonne `source` et inscrit au registre de provenance comme « téléchargement » faisait passer
# K23 de 1 623 cas à 0. Programmes/CONTROLER_L_HISTORIQUE_LONG.py juge chaque fichier déclaré ici par le journal des
# réparations, exige sa colonne `source`, et refuse qu'il soit inscrit au registre sous un autre producteur.
FICHIERS_REPARES = {
    "donnees/sources_yahoo/historique_long_repare.csv": "programmes/REPARER_L_HISTORIQUE_LONG.py",
}

# ══════════════════════════════════════════════════════════════════════════════════════════════════════════════════
# LES CONTRATS DE LA LOI ET DU JUGE — lot C de l'étape D, Jeu 05-11-2026 (plan V3, lot C ; superviseur R-759 « avant
# D » du 05-11-2026, §1 « C »). Ce que la déclaration datée, le juge, le registre des essais et le cockpit se
# partagent. POUR L'ÉTAPE D, CE FICHIER N'A QU'UN ÉCRIVAIN, LE LOT C : les autres lots (DIV, S_ep, S_per, S_kk, J1…)
# lui remettent leurs champs dans un FRAGMENT_CONTRAT.md, pour que les conflits se règlent à un seul endroit
# (superviseur, §3 point 3). La loi qu'ils servent est R-505, préparée le 04-11-2026 et NON FIGÉE : ses seuils vivent
# dans la table « LES SEUILS DE CETTE LOI » du REGISTRE, et AUCUN seuil n'est écrit ici (R-743 ②, R-708).
# ══════════════════════════════════════════════════════════════════════════════════════════════════════════════════

# LA DÉCLARATION DATÉE (R-505 ①) — « le texte, écrit et daté avant de regarder, qui fixe tout ce qui sera jugé » (R-505,
# LES MOTS). Sans elle, ou incomplète, le juge rend NON JUGEABLE en nommant le champ qui manque (R-505 ①, ⑫).
# ÉCRIT À LA MAIN (lot P0D : le Chat prépare, Jean-Luc confirme, DÉL-D21) ; LU par `declaration_de_la_fiche` et
# `champs_de_la_declaration_manquants`, plus bas, et par elles seules : le NOM et la LECTURE du fichier vivent ici,
# comme pour le registre des stratégies (n°83). Une ligne = une déclaration ; on n'efface ni ne modifie jamais une
# ligne : une déclaration corrigée est une ligne de plus, et la dernière écrite AVANT le regard fait foi.
# POURQUOI UN FICHIER À PART, et non des colonnes du registre des stratégies (choix technique du lot C, annoncé avant
# d'écrire, `D/lot_C/PROGRES.md`, 13h08 ; raison ① reprise après la décision de Jean-Luc du 05-11-2026 à 13h40) :
# ① le registre ne se corrige pas en place (n°83, R-727) : remplir les déclarations de 68 fiches en colonnes du
# registre y ajouterait 68 lignes. Depuis la décision de Jean-Luc du 05-11-2026 à 13h40 (Q-G5, COMPTES_DE_K plus bas),
# k ne compte que les lignes qui changent un calcul : ces 68 lignes ne changeraient donc pas k, mais elles
# doubleraient le registre sans aucune stratégie de plus, et chaque lecteur du registre les lirait ; ② 32 programmes et épreuves nomment le registre, dont tout le circuit du
# soir (relevé par programmes/QUI_TOUCHE_CE_FICHIER.py le 05-11-2026) — un fichier neuf n'en touche aucun ; ③ « rejuger
# crée une nouvelle entrée, datée » (R-505 ③) : c'est un journal daté, pas un état civil.
# Le fichier est né le 05-11-2026 avec son seul en-tête : aucune fiche n'est déclarée, toutes sont NON JUGEABLES, ce
# qui est la vérité du jour (grille ⓪ ligne 10 : « en l'état NON JUGEABLE »).
DECLARATIONS_DATEES = "donnees/DECLARATIONS_DATEES.csv"
# LA BRANCHE PRINCIPALE — la version officielle, dont l'histoire fait foi pour le juge (instructions du projet, §6 :
# « Aucune → la version officielle »). UNE constante, ici (superviseur R-759 de B2/B3 du 11-11-2026, 23h32, section 1 :
# « origin/main » était écrit à quatre endroits, R-708). Ajoutée par les missions J et B2 (tour 2) du plan V7, chacune
# de son côté ; la fusion de la mission REGARD (12-11-2026) n'en garde qu'une définition. La porte du juge la lit, une
# fois, pour exiger que HEAD SOIT cette branche, avec un arbre propre (mission REGARD ; c'était « contienne »), et
# `JUGE_DES_STRATEGIES.k_a_la_date` y lit k (et non sur HEAD). TENIR_LE_REGISTRE_DES_ESSAIS la prend pour défaut ;
# DECLARER_UNE_STRATEGIE la lit dedans (plus de paramètre `branche` : ancrage réparé, mission REGARD tour 3).
BRANCHE_PRINCIPALE = "origin/main"
# LA BRANCHE DES REGARDS — LA seule inscription du regard pour tout le système (superviseur R-759 de la porte J, 12-11-2026,
# 00h09, réponse 1 : « Le support est le registre des essais […] sur une branche dédiée du dépôt privé, en avance rapide
# seulement »). Le registre des essais (`registre_essais/<16 hex>.json`, NATURES_DES_ENTREES_D_ESSAI plus bas) ne vit
# PLUS sur le disque de travail ni sur la branche principale : `TENIR_LE_REGISTRE_DES_ESSAIS._ecrire` le commite et le
# POUSSE sur cette branche avant de rendre la main, et `lire_le_registre` lit l'UNION des entrées jamais ajoutées sur
# elle, après `fetch`. Le dépôt distant est celui de BRANCHE_PRINCIPALE (le préfixe avant « / » : « origin »), jamais
# écrit une seconde fois (R-708). Le nom commence par « regards/ » pour qu'une règle GitHub « pas de forçage, pas de
# suppression » sur `regards/**` la couvre si elle est un jour posée (impossible sur le dépôt privé avec l'abonnement
# actuel : 403, superviseur REGARD, M2) ; la réécriture forcée et la suppression sont des voies de faussaire, hors de la
# limite J1 décidée par Jean-Luc le 12-11-2026 à 08h58 (« 1 · Empêcher l'erreur (recommandé) », BACKLOG A-708).
BRANCHE_DES_REGARDS = "regards/registre-des-essais"
# LA FENÊTRE DU REGARD UNIQUE PAR DÉFAUT — les années que R-505 ③ réserve à un seul regard (« années jamais vues,
# regardées une seule fois ») tant qu'aucune déclaration datée ne fixe d'autres années d'examen pour une fiche
# (superviseur GITHUB du 11-11-2026, réponse 2 : « Tant qu'aucune fiche n'est déclarée, la fenêtre par défaut 2000-2023
# s'applique à tout, et elle bloque »). Déplacée depuis `donnees/REGARD_UNIQUE.csv` de la branche v7-github (« fenêtre
# écrite par l'agent GITHUB du plan V7 le 11-11-2026, À CONFIRMER par Jean-Luc »), où elle vivait dans la version même
# qu'elle garde (M3 du superviseur GITHUB). `JUGE_DES_STRATEGIES.jouer` la lit ici : toute séance jouée qui y tombe exige
# le reçu d'une inscription au registre des essais. SON EMPREINTE est figée à côté, comme FICHIERS_DE_COURS_FIGES :
# `fenetre_du_regard_unique` la recalcule et lève si l'une change sans l'autre — un filet contre l'ACCIDENT (une
# borne retouchée en passant), pas contre un auteur qui change les deux (limite J1, décidée par Jean-Luc le 12-11-2026 à 08h58, « 1 · Empêcher l'erreur (recommandé) », BACKLOG A-708).
# Le cas 2 de R-505 (la moulinette RÈGLE sur 70 % des 20 ans) n'a pas de sortie ici : question J1 du superviseur GITHUB.
FENETRE_DU_REGARD_UNIQUE = ("2000-01-01", "2023-12-31")
EMPREINTE_DE_LA_FENETRE_DU_REGARD_UNIQUE = "332a6feabeaae51d"
NOM_DES_DECLARATIONS_DATEES = DECLARATIONS_DATEES.rsplit("/", 1)[-1]
# LA FRONTIÈRE 70/30 DÉCIDÉE — LA MÊME POUR TOUTES LES STRATÉGIES DU CAS 2 (BACKLOG A-1155, décision de Jean-Luc du
# 02-12-2026 à 17h07 : « Examen du 15-10-2018 au 29-12-2023 » ; frontière calculée par l'agent M1PREP le 02-12-2026 :
# 2018-10-15 ; rappelée par Jean-Luc le 03-12-2026 à 08h22, A-1197 : « la frontière 70/30 est la même pour toutes les
# stratégies »). Écrite ICI une fois (R-708) et lue par `MODULE_JUGEMENT.frontiere_refusee`, la seule comparaison :
# le juge rend NON JUGEABLE toute fiche du cas 2 dont la frontière ou le début des années d'examen en diffère (JQ-4,
# A-1196 ①). POURQUOI une date écrite et non recalculée : la décision porte sur CETTE date ; la recalculer sur un autre
# calendrier la déplacerait sans décision. La frontière n'entre PAS dans `empreinte_des_reglages` : une seule valeur
# est admise, il n'y a donc pas deux stratégies qui ne diffèrent que par elle.
FRONTIERE_70_30_DECIDEE = "2018-10-15"
# LA FIN DES ANNÉES D'EXAMEN DÉCIDÉE — LA MÊME POUR TOUTES LES STRATÉGIES DU CAS 2 (même décision, BACKLOG A-1155, Jean-Luc
# le 02-12-2026 à 17h07 : « Examen du 15-10-2018 au 29-12-2023 »). Écrite ICI une fois, À CÔTÉ DE LA FRONTIÈRE (R-708 :
# deux écritures d'une même chose divergent toujours), et lue par la même et seule comparaison,
# `MODULE_JUGEMENT.frontiere_refusee` : une déclaration du cas 2 dont les années d'examen finissent ailleurs est NON
# JUGEABLE avant tout regard (défaut R4-2 du RELU Cowork du 03-12-2026 : la fin n'était comparée à rien — une
# déclaration « 2018-10-15..2020-01-02 » aurait été jugée sur deux ans au lieu de cinq, sans que personne le dise).
# POURQUOI une date écrite et non recalculée : comme la frontière, la décision porte sur CETTE date.
FIN_DES_ANNEES_D_EXAMEN_DECIDEE = "2023-12-29"
# LE GARDE-FOU DE LA GRILLE (A-1067, Jean-Luc le 27-11-2026 à 13h25 : « toutes les décisions qu'on prend […] seront
# bien branchées sur le circuit. Parce que si on fait tout ça et qu'à la fin, le circuit ne fonctionne pas et que tu me
# reposes la question et que tu me dis "Ah oui, c'est vrai, on l'a noté, mais on ne l'a pas fait", ça n'a pas de sens » ;
# réglé par étape par A-1109 : le verdict attend les lignes des étapes 1 à 5, PRINCIPE, VERDICT et AFFICHAGE comprises).
# La porte (`JUGER_UNE_FICHE._refus_de_la_grille`) appelle `CONTROLER_LA_GRILLE.motifs_de_refus_du_verdict` AVANT TOUT
# REGARD ; une liste non vide rend NON TRANCHÉE avec ce motif (lot M1FUS8, 03-12-2026, défaut R4-1 du RELU Cowork).
# LE MOT EST PROVISOIRE : Jean-Luc ne l'a pas choisi ; c'est la forme existante la plus proche de ses autres refus
# (« MESURE MANQUANTE <contrôle> », celle que la grille rend quand une mesure manque). Le premier contrôle bloquant
# rendu est « grille ».
MOTIF_DU_REFUS_DE_LA_GRILLE = "MESURE MANQUANTE grille"
# LA LOI R-505 v2 QUE LIT LE GARDE-FOU, EN ATTENTE DE SON INSTALLATION AU REGISTRE (étape I1 du plan R505) : tant
# qu'elle n'est pas au REGISTRE (gouvernance/REGISTRE_REGLES.md ne porte pas « R-505 — VERSION 2 », mesuré le
# 03-12-2026 sur origin/main et origin/lot-r505-I1), le garde-fou lit DEUX COPIES À L'OCTET de la branche travail-carte :
# ① LE CORPS de la loi en vigueur, etudes/R505_V2/R505_v2_corps.md, copié au commit 75e24e7e0 (03-12-2026 ; blob
# 6eebe8aca1ab, dernier changement du corps : 3b7960d4b, A-1166) — lot M1FUS10, exigence B4 du superviseur R-759 du
# 03-12-2026 : la copie précédente était la loi ASSEMBLÉE (R505_v2_complet.md, blob 44df4ca37cab), en retard sur le
# corps depuis le 02-12-2026 (A-1152, A-1154, A-1157, A-1162, A-1166 absents ; elle disait encore « 0,05 au départ »
# pour la PBO) ; elle est en archives/ sous un nom qui dit pourquoi ; ② BACKLOG_DECISIONS.md au commit 8ac9acbb1 (blob
# b1f58ca40088 : la grille cite A-1058 à A-1166, que le BACKLOG de cette branche, arrêté à A-1057, ne porte pas).
# Vérifiable : `git hash-object` de chaque copie = le blob cité.
# À L'INSTALLATION (I1) : ces deux chemins redeviennent `CONTROLER_LA_GRILLE.LOI_PAR_DEFAUT` et `BACKLOG_PAR_DEFAUT`
# (None ici = le défaut du programme), et les copies partent en archives/ sous un nom qui dit pourquoi.
# ⑨ Le corps n'a pas de « complet » réassemblé à jour sur travail-carte (constat du lot M1FUS9) : si le Chat réassemble,
# la copie se refait à l'octet et l'empreinte de LOI-EMPREINTE se recalcule.
LOI_R505_V2_EN_ATTENTE_D_I1 = ("etudes/R505_V2/EN_ATTENTE_D_I1/R505_v2_corps_COPIE_DE_travail-carte_75e24e7e0_"
                               "Jeu_03-12-2026.md")
BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1 = ("etudes/R505_V2/EN_ATTENTE_D_I1/BACKLOG_DECISIONS_COPIE_DE_travail-carte_"
                                             "8ac9acbb1_Jeu_03-12-2026.md")
# LES PROGRAMMES DU JUGE — LES TROIS RACINES d'où part l'empreinte `empreinte_code_juge` d'une déclaration datée.
# Décision de Jean-Luc du 03-12-2026 à 08h27, « 1 », BACKLOG A-1198 : « l'empreinte « du juge » inscrite dans une
# déclaration couvre les TROIS programmes du juge, JUGE_DES_STRATEGIES, MODULE_JUGEMENT et JUGER_UNE_FICHE » ; « la
# liste vient d'une seule source ». COMPLÉTÉE par la décision de Jean-Luc du 04-12-2026 à 20h20, « 1 » à « La photo
# couvre automatiquement tous les programmes que le juge utilise », BACKLOG A-1257 : l'empreinte couvre TOUS les
# modules du dépôt importés, directement ou non, par ces trois programmes, « relevés AUTOMATIQUEMENT … jamais par une
# liste écrite à la main ». Cette liste n'est donc plus la liste complète : c'est le POINT DE DÉPART de la fermeture
# que calcule `DECLARER_UNE_STRATEGIE.programmes_du_juge` (la seule, R-708 : deux implémentations d'une même chose
# divergent toujours), lue par `empreintes_du_code`, que l'écrivain ET le lecteur de la déclaration appellent.
# Chemins relatifs à la racine.
PROGRAMMES_DU_JUGE = ("programmes/JUGE_DES_STRATEGIES.py", "programmes/MODULE_JUGEMENT.py",
                      "programmes/JUGER_UNE_FICHE.py")
# LES CHARGEMENTS DYNAMIQUES DU JUGE QUE L'ANALYSE NE SAIT PAS RATTACHER (A-1257) — et SEULEMENT eux, UN SITE PAR
# ENTRÉE. Tout le reste (`import`, `from … import`, chargeurs dont le fichier s'écrit en clair, passe par un paramètre
# suivi jusqu'à ses appels, ou par `trouver(racine, "MOTIF")` résolu par la fonction même du juge) est relevé par
# `DECLARER_UNE_STRATEGIE.programmes_du_juge`, qui LÈVE ImportIntrouvable (R-734 : jamais un oubli silencieux) sur : un
# site qu'il ne sait pas résoudre et qui n'est pas ici ; une entrée d'ici qui ne sert plus (déclaration périmée) ; une
# entrée qui répond à PLUS D'UN site (deux appels écrits pareil dans la même fonction).
# Lu PAR ANALYSE (ast.literal_eval), jamais exécuté : valeurs littérales seulement.
# CLÉ : « fichier::fonction::appel », où « appel » est le texte EXACT de l'appel qui charge, tel que `ast.unparse` le
# réécrit (espaces et guillemets normalisés). Une clé par SITE, jamais par fonction (superviseur R-759 du 04-12-2026 à
# 20h56, point ① : une clé « fichier::fonction » absorbait EN SILENCE tout chargement ajouté plus tard dans la même
# fonction — mesuré : MODULE_ESPION chargé par JUGE_DES_STRATEGIES::main restait hors de l'empreinte, rien n'était levé).
# Relevé le 04-12-2026 sur essai-empreinte (de595acba). Valeur : (sorte, valeur) —
#   « hors_empreinte », raison : ce qui est chargé n'est pas du code du juge et a sa propre empreinte ;
#   « noms_du_contrat », NOM : le chargement prend ses modules dans les valeurs « MODULE.fonction » du NOM du contrat.
# La sorte « modules » (un nom de fichier écrit à la main) n'existe plus : `trouver(…, "MODULE_STATISTIQUES")` se
# résout par la règle même de `trouver` (R-708), appelée et non recopiée.
CHARGEMENTS_DYNAMIQUES_DU_JUGE = {
    # `charger_module(chemin, …)` sur la case `module_signal` de la fiche : le MODULE DE SIGNAL, couvert par
    # `empreinte_code_signal` de la même déclaration (contrat DECLARATION_DATEE).
    "programmes/JUGE_DES_STRATEGIES.py::signal_de_la_fiche::charger_module(chemin, 'signal_' + "
    "hashlib.sha256(chemin.encode('utf-8')).hexdigest()[:12])": (
        "hors_empreinte", "le module de signal de la fiche : couvert par empreinte_code_signal"),
    # `importlib.import_module(module)` sur chaque mesureur « MODULE.fonction » branché au contrat.
    "programmes/JUGER_UNE_FICHE.py::_mesureurs::importlib.import_module(module)": (
        "noms_du_contrat", "MESUREURS_DU_JUGE"),
}
# Les champs P0 de la grille (plan V3, lot C : période de conception, part déjà regardée, univers défini par une règle
# datée, lignée mère → fille, hypothèse écrite d'avance, nombre de paramètres libres, moment du regard écrit d'avance,
# biais du survivant). Les quatre premiers portent LES NOMS QUE LE REGISTRE DES ESSAIS EMPLOIE DÉJÀ (fragment de L4,
# `ENTREE_PREENREGISTREMENT`, plus bas) : traduire en aval, c'est entretenir le désaccord. Le neuvième champ du plan,
# « N », n'est PAS ici : la grille le dit « tenu par le juge » (C-9) et le registre des essais le CALCULE
# (`compter_les_essais`, « N n'est écrit nulle part », fragment de L4) ; il est un affichage du verdict, plus bas.
CHAMPS_P0 = [
    "periode_conception",     # les années regardées pour inventer et régler (« années de réglage », R-505 LES MOTS) :
                              # « 2024-01-02..2026-07-10 »
    "part_regardee",          # chaque période dont un résultat a été vu, avec la date du regard ; « aucune » s'écrit
                              # (grille P0 : « 2000-2023, rejeu du 28-10, pour C5E10-QA-V1 »)
    "regle_univers",          # l'univers défini par une règle datée, et les seules valeurs présentes dans le CAC 40 à
                              # chaque date (R-505 ①, I-8, C-6)
    "date_regle_univers",     # AAAA-MM-JJ, la date où cette règle a été écrite
    "lignee",                 # mère → filles, par leurs identifiants au registre (C-9) ; « aucune » s'écrit
    "hypothese",              # l'hypothèse écrite d'avance, en une phrase (C-16)
    "raison",                 # POURQUOI elle devrait gagner : qui perd en face, et pourquoi — OBLIGATOIRE (R-505 v2
                              # étape 1 ; décision de Jean-Luc du 27-11-2026 à 18h06, « 1 », A-1090) ; affichée au
                              # verdict sans décider. Vide = MANQUE ; « inconnue » écrit est accepté (A-1090)
    "parametres_libres",      # le nombre de réglages libres (C-16), un entier
    "moment_du_regard",       # quand les années d'examen seront regardées, écrit d'avance (R-505 ③, C-4)
    "biais_du_survivant",     # la déclaration du biais du survivant, même pour 2024-2026 (C-20)
]
DECLARATION_DATEE = [
    "fiche_id",               # l'identifiant de la fiche au registre des stratégies (colonne `id`)
    "date_declaration",       # AAAA-MM-JJTHH:MM:SS+01:00, heure de Paris avec son décalage, À LA SECONDE (A-1288,
                              # 04-12-2026) ; les lignes écrites avant la réparation sont à la minute et se lisent
                              # HH:MM:00 (jamais réécrites : append only) ; k se compte À CETTE DATE
                              # (R-505 ⑤) ; c'est ainsi que la déclaration « fixe k » (R-505 ①) — k se calcule, il ne
                              # s'écrit pas à la main (R-728)
    "declaree_par",           # qui a écrit la ligne (« Chat », « Jean-Luc »)
    "confirmee_par",          # « Jean-Luc, JJ-MM-AAAA HHhMM, <ses mots ou le n° du relevé> » (DÉL-D21) ; vide = non confirmée
    "cas",                    # 1 (stratégie figée) ou 2 (réglée sur les 20 ans) — R-505, LES DEUX CAS
] + CHAMPS_P0 + [
    # le reste de ce que R-505 ① dit que la déclaration fixe
    "annees_d_examen",        # les années qui jugent : « 2000-01-03..2023-12-29 »
    "regard_sans_decision",   # l'exception des années déjà regardées (R-505) : la déclaration de Jean-Luc, sa date et sa
                              # source (n°26 pour C5) ; LE SEUL CHAMP QUI PEUT RESTER VIDE (CHAMPS_FACULTATIFS_…)
    "empreinte_code_juge",    # la règle figée : l'empreinte du code du juge…
    "empreinte_code_signal",  # … et celle du code du signal (sans ses textes)
    "reglages",               # … et ses réglages, en JSON {"nom": valeur}
    "bareme",                 # les lignes de donnees/BAREME_FRAIS.csv et l'année de donnees/VALEURS_TTF.csv employées
    "reference_hasard",       # la référence d'achat au hasard (R-505 ⑥)
    "temoins",                # les témoins déclarés, qui comptent dans k (n°57, DÉL-D37) ; « aucun » s'écrit
    "epoques",                # le découpage, fixé avant de regarder (R-505 ⑦) : « 2000-01-03..2007-12-31 ; 2008-… »
    "regle_de_departage",     # quand plusieurs valeurs signalent le même jour en un jeton (R-207bis, DÉL-D17)
    "source",                 # d'où vient chaque valeur de la ligne (R-728)
    "repere_du_soir",         # LE REPÈRE DU CIRCUIT DU SOIR (A-1374, R-768), CALCULÉ à la déclaration par
                              # `DECLARER_UNE_STRATEGIE.repere_du_soir` : JSON {"date", "reglages", "valeur"} ou
                              # « AUCUN — <raison> » ; vide dans les lignes écrites avant le 10-12-2026
]
# LA CASE DU REPÈRE DU SOIR (10-12-2026) — décision de Jean-Luc du 10-12-2026 à 12h55 (BACKLOG A-1374, « 1 » à « où
# ranger ce repère figé : 1. Dans la déclaration datée de la stratégie (recommandé) ») : le repère (l'étalon) du circuit
# du soir d'une stratégie neuve est calculé UNE SEULE FOIS, à sa déclaration datée, sur le témoin du golden, et RANGÉ
# DANS CETTE DÉCLARATION ; chaque soir il est LU tel quel et le module doit le retrouver ; jamais recalculé. Ce contrat
# était gelé : la décision l'ouvre pour UNE case, ajoutée EN DERNIER. Raison mesurée par le superviseur R-759 du
# 10-12-2026 : un repère recalculé chaque soir glisse en silence (2026-07-09 → 2026-07-08, calibrage resté vert). Règle
# R-768 du registre. Les lignes et les états anciens du fichier (au commit d'un regard passé) portent l'en-tête SANS
# cette case : la lecture (`declarations_du_fichier`) accepte cette forme, et y lit une case vide.
DECLARATION_DATEE_AVANT_LE_REPERE = DECLARATION_DATEE[:-1]
# Les champs de la déclaration qui peuvent rester vides : l'exception n'existe que si Jean-Luc l'a déclarée ; le repère
# du soir manque aux lignes d'avant le 10-12-2026 (sans repère, le soir met la stratégie à part, A-1374 — il ne rend
# pas une déclaration NON JUGEABLE). Tout autre champ vide est un champ qui MANQUE : « aucune », « aucun » ou « 0 »
# s'écrivent (vide n'est pas « aucune »).
CHAMPS_FACULTATIFS_DE_LA_DECLARATION = ("regard_sans_decision", "repere_du_soir")
# LA RAISON « INCONNUE » EST UNE RAISON DÉCLARÉE (lot W2e-FIX, 27-11-2026). La loi R-505 v2 (étape 1) rend la case
# OBLIGATOIRE et dit aussi : « une stratégie qui gagne vraiment sans explication connue n'est pas refusée » (décision de
# Jean-Luc du 27-11-2026 à 18h06, « 1 », A-1090). Seule une case VIDE manque (un oubli) ; « inconnue », « aucune » ou
# toute autre phrase écrite est une déclaration, comme ailleurs dans ce contrat (« vide n'est pas aucune »). Le lot W2e
# refusait une liste de mots (« aucune », « inconnue »…) : c'était plus strict que la loi, et la loi l'emporte.
# Les deux cas de R-505 (décision de Jean-Luc du 01-11-2026 à 00h12, n°61), tels que la colonne `cas` les écrit.
CAS_DE_LA_LOI = ("1", "2")
# LES CHAMPS QUI SE CALCULENT (R-728 : « ce qui se calcule ne s'écrit jamais à la main ») — ajouté le 11-11-2026 par
# la mission B3 du plan V7 (découpe du lot B par le superviseur R-759 du 11-11-2026, 22h19, point 5 : « B3 — la
# déclaration datée »). `DECLARER_UNE_STRATEGIE.preparer_une_declaration` les REMPLIT et refuse qu'un appelant les
# donne ; `DECLARER_UNE_STRATEGIE.lire_la_declaration` RECALCULE les deux empreintes au moment du regard et rend la
# fiche NON JUGEABLE si elles diffèrent : le code jugé n'est plus la « règle figée » que la déclaration fixait (R-505 ①).
# La date se calcule à l'horloge (heure de Paris) : écrite à la main, elle pourrait précéder un regard qu'elle suit.
# Le repère du soir se calcule aussi (A-1374, 10-12-2026) : par `DECLARER_UNE_STRATEGIE.repere_du_soir`.
CHAMPS_CALCULES_DE_LA_DECLARATION = ("date_declaration", "empreinte_code_juge", "empreinte_code_signal", "repere_du_soir")
# LA LECTURE CONTRÔLÉE DE LA DÉCLARATION — ce que rend `DECLARER_UNE_STRATEGIE.lire_la_declaration`, la porte que le
# juge (agent J du plan V7, `juger_une_fiche`) appelle au lieu de recevoir une liste de champs manquants de son
# appelant. Raison (superviseur R-759 du 11-11-2026, 22h19, point 2) : la grille passait la déclaration sur
# `declaration_manquants == []` venu de l'appelant ; « une liste vide ne distingue pas « j'ai lu et il n'y a rien »
# de « je n'ai pas lu » ». Ici la liste est calculée en lisant le fichier, jamais reçue.
LECTURE_DE_LA_DECLARATION = [
    "fiche_id",                  # la fiche demandée
    "instant_du_regard",         # l'instant du regard demandé, ISO avec décalage (« 2026-11-20T20:00:00+01:00 »)
    "branche",                   # la branche dont l'histoire prouve l'antériorité (« origin/main »), ou None
    "etat",                      # une valeur de ETATS_DE_LA_LECTURE_DE_LA_DECLARATION
    "champs_en_defaut",          # COMPLETE : [] · NON_JUGEABLE : liste NON VIDE de champs de DECLARATION_DATEE, dans
                                 # l'ordre du contrat · ILLISIBLE : None. C'est l'entrée `declaration_manquants` de
                                 # `MODULE_JUGEMENT.grille_de_validation`, passée TELLE QUELLE.
    "raisons",                   # liste de phrases « champ : raison » (ou « fichier : raison »), vide si COMPLETE
    "declaration",               # la ligne qui fait foi, {champ : texte}, ou None
    "engagee",                   # True : la ligne était sur la branche avant le premier regard · False : non, ou non
                                 # vérifiable · None : aucune ligne lue
    "empreintes_calculees",      # {"empreinte_code_juge": …, "empreinte_code_signal": …} recalculées au moment de la
                                 # lecture ; une valeur None si elle n'a pas pu se calculer
    "empreinte_de_la_declaration",  # 16 caractères hexadécimaux : sha256 de la ligne CSV de la déclaration telle que
                                 # `ajouter_une_declaration` l'écrit ; la clé « empreinte » de VERDICT.declaration ; None
]
# COMPLETE : aucun champ en défaut · NON_JUGEABLE : déclaration absente, incomplète, mal formée, non engagée avant le
# regard, ou dont une empreinte recalculée diffère (le juge rend NON JUGEABLE en nommant le premier champ, R-505 ①) ·
# ILLISIBLE : le fichier ou l'instant n'a pas pu se lire (R-734 : ce qui n'a pas pu se mesurer ne passe jamais ; la
# grille reçoit None, son contrôle ① est INCONNU, aucune validation possible).
ETATS_DE_LA_LECTURE_DE_LA_DECLARATION = ("COMPLETE", "NON_JUGEABLE", "ILLISIBLE")

# LE REGISTRE DES ESSAIS — fragment de L4, tour 3 (31-10-2026, `lot_L4/FRAGMENT_CONTRAT.md`, commit 5f2880c), POSÉ TEL
# QUEL : une entrée = un fichier JSON immuable `registre_essais/<16 hex>.json`, nommé par l'empreinte de ses octets,
# écrit par TENIR_LE_REGISTRE_DES_ESSAIS seul (appelé par `jouer` du juge branché). Le choix du contrat d'une entrée se
# fait par sa clé `nature`. Le 05-11-2026, ce programme et ce dossier ne sont PAS dans la base de D (le lot L4 est
# clos sur copie, pas fusionné) : le contrat est « à venir » (FICHIERS_A_VENIR, plus bas).
ENTREE_ESSAI_COMMUNS = [
    "nature",            # PREENREGISTREMENT (écrit AVANT le calcul) ou RESULTAT (écrit après)
    "horodatage_paris",  # 2026-10-31T02:30:00+01:00 — n'ordonne qu'UNE chose : le compte des jugements d'une entrée
                         # RESULTAT antérieurs à un instant (`COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.strategies_deja_jugees`,
                         # RESULTAT_D_UN_JUGEMENT plus bas ; lot I1FIX2, 28-11-2026)
    "alea",              # 8 caractères hexadécimaux : rend uniques deux entrées identiques écrites la même seconde
]
ENTREE_PREENREGISTREMENT = ENTREE_ESSAI_COMMUNS + [
    "fiche_id",            # identifiant de la fiche (un fait, hors de l'hypothèse), TEL QU'ÉCRIT au registre des
                           # stratégies (`identite_de_la_fiche`, B2 du 11-11-2026) ; jamais de préfixe : le calibrage est
                           # un GENRE (case suivante), pas une partie de l'identité (superviseur R-759 du 11-11-2026,
                           # 23h32, point 4.4). L'ancien exemple « CALIBRAGE:C5-ETENDU-10 » était faux : C5-ETENDU-10
                           # n'est pas un identifiant du registre (relecteur de B2, D4 ; question J4 pour Jean-Luc)
    "genre_d_essai",       # l'un de GENRES_D_ESSAI : « ESSAI » (un calcul de la stratégie), « CALIBRAGE » (un calcul qui
                           # règle un outil sur la fiche) ; ajouté par B2 le 11-11-2026
    "famille",             # famille déclarée (--famille= du juge), NON_DECLARE sinon
    "mere",                # empreinte_hypothese du contexte qui englobe le calcul (lignée, C-9) ; vide sinon
    "hypothese",           # ce que `jouer` calcule vraiment, EXACTEMENT trois cases depuis le 14-11-2026 (CARNET partie 1,
                           # superviseur R-759 §4.3) : empreinte_des_reglages (16 hexadécimaux, celle du juge,
                           # `JUGE_DES_STRATEGIES.empreinte_des_reglages`), periode, bareme — les réglages n'y sont
                           # plus recopiés case par case (TENIR_LE_REGISTRE_DES_ESSAIS.CASES_DE_L_HYPOTHESE)
    "empreinte_hypothese", # empreinte de `hypothese` en écriture canonique : CE QUI COMPTE DANS N
    "octets",              # {libellé: [chemin relatif, empreinte des octets ou ABSENT]} — sert à refaire l'essai
    "periode_conception", "part_regardee", "regle_univers", "date_regle_univers",   # grille C-2, C-6 ; NON_DECLARE
    "sommet_principal",    # CALCULÉ : le commit (40 caractères) de BRANCHE_PRINCIPALE que ce regard voit, ou « INCONNU » —
                           # l'ancre de la déclaration datée (superviseur ANCRAGE du 12-11-2026, §4.1 ; décision de
                           # Jean-Luc du 12-11-2026 à 09h04, « Reparer ») ; ajouté par la mission REGARD, tour 3
]
ENTREE_RESULTAT = ENTREE_ESSAI_COMMUNS + [
    "preenregistrement",   # nom (sans .json) de l'entrée PREENREGISTREMENT de cet essai
    "resultat",            # dictionnaire (juge : n, wr, net, motifs, empreinte_operations…) ou null
    "echec",               # « TypeErreur: message » si le calcul est tombé, vide sinon
]
NATURES_DES_ENTREES_D_ESSAI = {"PREENREGISTREMENT": ENTREE_PREENREGISTREMENT, "RESULTAT": ENTREE_RESULTAT}
# LE REÇU D'UN ENVOI (lot M1FUS4, 03-12-2026 ; décision du Chat par délégation A-1160, A-1184, à 09h50 : « la porte juge
# EN UN SEUL APPEL toutes les versions d'un même envoi », R-505 v2, étape 5, « LE JUGE, UNE SEULE FOIS, SUR LES 30 % ») :
# UN préenregistrement couvre toutes les versions d'un même envoi de moulinette (même marque : mère et essai). Il se
# reconnaît à DEUX choses ensemble, sans aucun champ de plus au contrat : sa `famille` vaut FAMILLE_D_UN_ENVOI, et son
# `octets` porte une clé « LIBELLE_D_UNE_VERSION_DE_L_ENVOI + identifiant canonique » par version, valeur [chemin des
# séries de la version, empreinte de leurs octets] (ce qui sert à refaire le jugement). Son `fiche_id` est la MÈRE.
# Une seule lecture : `TENIR_LE_REGISTRE_DES_ESSAIS.versions_d_un_recu_d_envoi` (R-708).
FAMILLE_D_UN_ENVOI = "ENVOI_AU_JUGE"
LIBELLE_D_UNE_VERSION_DE_L_ENVOI = "version_envoyee:"
# LE JOURNAL DES JUGEMENTS (lot I1FIX2, 28-11-2026 ; A-1082, Jean-Luc, 27-11-2026 à 16h46, À FAIRE : « compter k par
# programme à partir du journal des jugements, jamais à la main »). Les clés que la porte de jugement inscrit dans la case
# `resultat` d'une entrée RESULTAT : écrites par `JUGER_UNE_FICHE.juger_une_fiche` (seul écrivain de résultats au
# 28-11-2026), lues par `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.strategies_deja_jugees`, qui compte chaque entrée qui les
# porte comme UN jugement (hors « NON JUGEABLE ») dans k. Une entrée RESULTAT sans ces clés (échec du calcul, `resultat`
# null) n'est pas un jugement. Le dossier `verdicts/` (VERDICT, plus bas) n'a pas d'écrivain : il n'est pas lu pour k.
RESULTAT_D_UN_JUGEMENT = ["verdict", "motif", "premier_controle_bloquant"]
# Les genres d'un essai préenregistré (case `genre_d_essai`). Le calibrage reste RATTACHÉ à sa fiche ; s'il compte comme
# regard est un réglage lu par le registre des essais (question J3 pour Jean-Luc), jamais décidé ici.
GENRES_D_ESSAI = ("ESSAI", "CALIBRAGE")
# LA branche principale : définie UNE fois plus haut, à côté de DECLARATIONS_DATEES (fusion J + B2 tour 2 par la mission
# REGARD du 12-11-2026 : les deux branches l'avaient ajoutée chacune ; une seule définition reste, R-708).

# LE VERDICT (R-505 ⑫ : « Écrire le verdict dans un fichier, avec sa date, le nom de sa règle, k, le seuil, l'empreinte
# du code du juge, et le premier contrôle qui bloque » ; plan V3, lot C : « grille et date, motifs, risque, k, empreinte
# du code du juge »). Écrit par le juge (lot JG), une entrée JSON immuable par verdict dans `verdicts/` — « un verdict
# ne se réécrit jamais : rejuger crée une nouvelle entrée, datée, à côté de la première » (R-505 ③) ; le dossier et la
# forme d'entrée immuable reprennent ceux du registre des essais (L4), choix du lot C que JG peut contester par son
# fragment. « À venir » tant que JG n'écrit pas.
# LE JUGE CALCULE ET AFFICHE TOUS LES CONTRÔLES (grille, règle commune (a)) : chaque clé de CONTROLES_DU_VERDICT est
# présente dans chaque verdict, avec son état ; un contrôle sans objet (la PBO en cas 1) porte SANS_OBJET, jamais rien.
VERDICT = [
    "regle",                      # le nom de la règle, LU AU REGISTRE (« R-505 v1 du 04-11-2026 », DÉL-D24)
    "date_verdict",               # AAAA-MM-JJTHH:MM:SS+01:00, heure de Paris
    "fiche_id",                   # l'identifiant de la fiche jugée
    "cas",                        # une valeur de CAS_DE_LA_LOI
    "declaration",                # {"date_declaration": …, "empreinte": …} de la ligne lue, ou null (→ NON JUGEABLE)
    "verdict",                    # un mot de MOTS_DU_VERDICT
    "motif",                      # NON TRANCHÉE : un mot de MOTIFS_DE_NON_TRANCHEE (MESURE MANQUANTE suivi du contrôle) ;
                                  # NON JUGEABLE : le champ de la déclaration qui manque ; sinon vide
    "premier_controle_bloquant",  # la clé du premier contrôle BLOQUE ou INCONNU, dans l'ordre de CONTROLES_DU_VERDICT
    "k",                          # un objet K_DU_VERDICT
    "seuil_de_preuve",            # le nombre 0,05 ÷ k, calculé avec la valeur LUE dans la table de la loi
    "controles",                  # {clé de CONTROLES_DU_VERDICT : objet CONTROLE_DU_VERDICT}
    "affichages",                 # {clé de AFFICHAGES_DU_VERDICT : objet AFFICHAGE_DU_VERDICT} — ne décide jamais
    "lignes_de_la_composition",   # A-1394 (Jean-Luc, 11-12-2026 à 12h20, « 1 avec documentation en autoportant total
                                  # partout ou il faut ») : liste de textes, vide pour une fiche à univers écrit ; pour
                                  # une fiche « composition du jour », la ligne de la garde M (avec « <société> écartée
                                  # (A-410) », A-1383) et la ligne du test « en supposant le pire » (A-1388) — le verdict
                                  # de l'examen final les porte comme celui du réglage ; ne décide jamais
    "lignes_de_la_fin_de_l_examen",   # 18-12-2026 : liste de textes, vide sans jeu ; la phrase du recul de la fin
                                  # des achats (décision de Jean-Luc du 18-12-2026 à 16h30 : « délai le plus long
                                  # des versions + 1 », même règle qu'A-1100 ; défaut B1 du superviseur de 17h03 :
                                  # le verdict ne le disait pas) et celle du nombre de positions encore ouvertes à
                                  # la dernière séance d'examen, vendues à sa clôture, frais compris (décision de
                                  # Jean-Luc du 18-12-2026 à 19h07 : « l'écrire dans le verdict ») ; ne décide jamais
    "empreinte_code_juge",        # l'empreinte du code du juge qui a rendu ce verdict
    "preenregistrement",          # le nom de l'entrée PREENREGISTREMENT du registre des essais qui a produit les chiffres
]
# Les mots du verdict et les motifs de NON TRANCHÉE, tels que R-505 ⑫ les écrit (DÉL-D16, DÉL-D40). Ce sont des VALEURS
# ADMISES, comme COMPTABILITES ; l'épreuve du lot C rougit si l'un d'eux n'est plus écrit tel quel au REGISTRE.
MOTS_DU_VERDICT = ("Validée sur des années jamais utilisées pour la régler (R-505)", "RÉFUTÉE", "NON TRANCHÉE",
                   "NON JUGEABLE")
MOTIFS_DE_NON_TRANCHEE = ("TROP PETIT", "DONNÉES DE CHOIX", "NE BAT PAS ZÉRO", "NE BAT PAS LE HASARD",
                          "ÉPOQUE PERDANTE", "TROP D'ESSAIS", "KELLY", "DRAPEAU", "MESURE MANQUANTE")
# Les contrôles, dans l'ordre de R-505 (① à ⑩), puis ceux dont le RÔLE attend Jean-Luc : le taux face au point mort et
# la borne basse du gain (anciens C7 et C8, question Q-G3), le gain et le creux en un jeton (question Q-G2 ; le creux
# est le « risque » du plan V3 et de la grille ⑤).
CONTROLES_DU_VERDICT = (
    "declaration",                 # ① déclaration datée, écrite avant le regard
    "annees_d_examen",             # ② aucune séance qui n'est pas une année d'examen
    "regard_unique",               # ③ un seul regard, au moment écrit
    "observations_independantes",  # ④ mesurées (lot S_ep) ; plancher lu à la table
    "gain_bat_zero",               # ⑤ gain moyen frais et taxe payés, au seuil 0,05 ÷ k
    "bat_le_hasard",               # ⑥ au même seuil
    "types_ou_elle_joue",          # R-505 v2, étape 5, contrôle 3 (lot J, 03-12-2026) : ne perd à coup sûr dans aucun
                                   # type de marché OÙ ELLE JOUE, découpage DU JOUR MÊME (A-1064, A-1079, A-1105,
                                   # A-1220) ; `MODULE_JUGEMENT.controle_ou_la_version_joue`
    "epoques",                     # ⑦ aucun type de marché perdant à coup sûr, découpage APRÈS COUP (A-1096) — PAS le
                                   # contrôle 3 « où la version joue » du jour même (A-1105) : c'est
                                   # `types_ou_elle_joue` ; minimum d'époques gagnantes affiché (lot S_per)
    "surapprentissage",            # ⑧ cas 2 seulement (lot S_dsr)
    "sharpe_degonfle",             # ⑧ cas 2 seulement (lot S_dsr)
    "kelly",                       # ⑨ filet (lot S_kk)
    "voisins",                     # ⑩ drapeau
    "frais_doubles",               # ⑩ drapeau
    "taux_face_au_point_mort",     # Q-G3
    "borne_basse_du_gain",         # Q-G3
    "gain_un_jeton",               # Q-G2
    "creux_un_jeton",              # Q-G2
)
CONTROLE_DU_VERDICT = [
    "etat",     # une valeur de ETATS_D_UN_CONTROLE
    "valeur",   # le nombre mesuré, ou null
    "seuil",    # le seuil appliqué, LU à la table de la loi ou calculé, ou null
    "raison",   # pourquoi INCONNU, BLOQUE ou SANS_OBJET ; vide si PASSE
    "role",     # une valeur de ROLES_D_UN_CONTROLE
    "detail",   # objet : les champs de DETAILS_DES_CONTROLES pour ce contrôle, ou {}
]
ETATS_D_UN_CONTROLE = ("PASSE", "BLOQUE", "INCONNU", "SANS_OBJET")
# LE RÔLE D'UN CONTRÔLE : une CONDITION fait le verdict ; un AFFICHAGE est calculé et montré, il ne décide pas. Les
# questions Q-G2 et Q-G3 (« condition, simple affichage, ou rien ») se répondent donc par une VALEUR que le juge lit, et
# jamais par une réécriture du code (consigne du lot C). La source de ce rôle, une fois Jean-Luc décidé, est la loi.
ROLES_D_UN_CONTROLE = ("CONDITION", "AFFICHAGE")
# LES CHAMPS QUE LES LOTS DE MESURE DEMANDENT, par contrôle (superviseur « avant D », §1 : S_ep, S_per, S_kk, S_dsr). Ils
# sont exigés dans `detail` quand le contrôle est PASSE ou BLOQUE, c'est-à-dire mesuré. PROPOSITION DU LOT C : chaque lot
# peut les renommer par son fragment, et le second commit de C les aligne (rien n'est figé ici avant ce fragment).
DETAILS_DES_CONTROLES = {
    # S_ep (n°106, n°107) : la mesure, la taille des groupes qui sert au tirage, la méthode et sa référence
    "observations_independantes": ["n_operations", "observations_independantes", "taille_des_groupes", "methode",
                                   # le minimum calculé (A-782) et sa raison, écrits par le juge dans les deux cas
                                   # depuis le 05-12-2026 (MODULE_JUGEMENT, contrôle ④) ; None quand il n'est pas calculé
                                   "minimum_a_782", "raison_du_minimum", "au_dessus_du_minimum"],
    # S_per (n°58, n°80, n°79) : chaque époque déclarée, et le minimum calculé AVANT le regard
    "epoques": ["epoques", "epoques_gagnantes", "minimum_d_epoques_gagnantes",
                # lot V (A-1232) : les opérations achetées dans une phase NON TERMINÉE, exclues du contrôle, affichées
                "epoques_non_terminees"],
    # S_kk (n°88) : le Kelly entier, sur les gains réels nets
    "kelly": ["kelly", "gain_moyen_net_eur"],
    # S_dsr (n°109) : sans nombre d'essais compté, l'état est INCONNU (A-525), jamais 0 ni 1
    "surapprentissage": ["pbo", "nombre_d_essais"],
    # Lot SHARPE (02-12-2026, A-1152) : « nombre_d_essais » est N, le NOMBRE DE GROUPES de versions semblables ;
    # « versions_couvertes » est le nombre de versions dans ces groupes, que la grille confronte à k (D2 du tour 3).
    "sharpe_degonfle": ["sharpe_degonfle", "nombre_d_essais", "versions_couvertes"],
    # Lot J (03-12-2026) : le contrôle 3 du jour même — le réglage lu, les types où il fait jouer, une ligne
    # EPOQUE_DU_VERDICT par type de marché (les quatre ; « hors du réglage » pour ceux où la version ne joue pas), le
    # nombre d'opérations EXCLUES parce que leur signal tombe un jour sans type mesuré le jour même (A-1117 appliqué)
    "types_ou_elle_joue": ["quand_jouer", "types_ou_elle_joue", "types", "operations_exclues_sans_type"],
}
# LES DEUX MÉTHODES DU NOMBRE D'ESSAIS du Sharpe dégonflé (lot ONC-REPLI, 09-12-2026 ; décision prise sous la délégation
# de Jean-Luc du 06-12-2026, sur avis d'expert du 09-12-2026) : « ONC » — N est le nombre de groupes d'ONC au plafond ;
# « REPLI_BONFERRONI » — ONC a levé une exception ou rendu au moins le plafond − 1 groupes, et chaque version vivante est
# son propre groupe (N = nombre de versions) ; « ONC_ECLATE » (lot ONC-ECLATE, 09-12-2026, défaut ONC-2 du RELU de
# Cowork de 18h55, avis du superviseur R-759, décision du Chat sous la même délégation) — les groupes d'ONC, chacun
# éclaté en composantes connexes de ses liens significatifs — Spearman ET chevauchement des jours actifs (réparation R-a
# du 09-12-2026) ET Kendall exact sur les jours communs, OU série entière identique — mêmes jours de trade, mêmes
# gains au centime (lot ONC-KENDALL du 10-12-2026, BACKLOG A-1368, A-1369 et A-1373) —, au risque global de la loi ÷ nombre de paires —, jamais moins
# de groupes qu'ONC ; c'est la méthode du JUGE quand le repli ne joue pas. « ONC » seul reste admis : un plafond
# explicite (épreuves, mesures) le rend, et une mesure écrite avant le lot ONC-ECLATE le porte. ÉCRIVAIN :
# `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.regrouper_en_disant_la_methode` (METHODE_ONC, METHODE_REPLI, METHODE_ECLATE) ;
# LECTEURS : le juge — `MODULE_JUGEMENT._mesure` et `_ecarts_d_un_verdict`, par `ecarts_des_champs_facultatifs`.
# Raison : « rien de silencieux » — un N venu du repli ou de l'éclatement ne doit jamais se lire comme un N d'ONC.
METHODES_DU_NOMBRE_D_ESSAIS = ("ONC", "REPLI_BONFERRONI", "ONC_ECLATE")
# LES CHAMPS FACULTATIFS DU DÉTAIL D'UN CONTRÔLE (lot ONC-REPLI) : {contrôle : {champ : valeurs admises, ou None pour
# un texte quelconque}}. FACULTATIFS, et non ajoutés à DETAILS_DES_CONTROLES, parce que les mesures fabriquées par les
# épreuves (bloc 5A, PBO, réunion 3…) et le mesureur N = k (`MODULE_JUGEMENT.mesurer_le_sharpe_degonfle`) ne les portent
# pas : les rendre obligatoires rendrait ces mesures INCONNUES. RÈGLE : tous présents ou tous absents ; « ONC » sans
# raison ; « REPLI_BONFERRONI » et « ONC_ECLATE » avec une raison non vide (pour l'éclatement : les deux comptes). Le juge réel (`JUGER_UNE_FICHE._sharpe_degonfle`) les porte
# TOUJOURS (épreuve E10 de tests/EPREUVES_DU_SHARPE_DEGONFLE_PAR_GROUPES_Mer_02-12-2026.py).
CHAMPS_FACULTATIFS_DES_CONTROLES = {
    "sharpe_degonfle": {"methode_du_nombre_d_essais": METHODES_DU_NOMBRE_D_ESSAIS, "raison_de_la_methode": None},
}


def ecarts_des_champs_facultatifs(nom, cle, detail):
    """Rend les écarts des champs FACULTATIFS du détail d'un contrôle à leur contrat ; liste vide si tout tient.

    ① RÔLE — La règle UNIQUE (R-708) des champs de CHAMPS_FACULTATIFS_DES_CONTROLES, appliquée par le lecteur d'une
      mesure (`MODULE_JUGEMENT._mesure`) ET par le vérificateur d'un verdict écrit (`_ecarts_d_un_verdict`).
    ② CONTEXTE D'APPEL — Ces deux fonctions, une fois par contrôle.
    ③ ENTRÉE — `nom` : le chemin de l'objet, pour la phrase · `cle` : le contrôle · `detail` : le dictionnaire du détail.
    ④ CONDITIONS D'ENTRÉE — `detail` est un dictionnaire.
    ⑤ SORTIE — UNE valeur : une liste de phrases, vide si tout tient (aussi quand le contrôle n'a pas de champ
      facultatif, ou quand aucun n'est présent).
      [rend: 1]
    ⑥ TRAITEMENT — ① les champs facultatifs du contrôle ; aucun présent → [] · ② présents en partie → écart · ③ chaque
      champ : un texte, et, si des valeurs sont admises, l'une d'elles · ④ pour `methode_du_nombre_d_essais` : « ONC »
      exige une raison vide, « REPLI_BONFERRONI » et « ONC_ECLATE » une raison non vide.
    ⑦ UNITÉ — Des noms de champs et des valeurs admises.
    ⑧ POURQUOI — Lot ONC-REPLI (09-12-2026) : la méthode retenue pour N doit être visible là où N est rapporté, et un
      repli sans raison serait un repli silencieux.
    ⑨ CE QUI CLOCHE — Facultatifs : une mesure sans ces champs passe (voir le commentaire de
      CHAMPS_FACULTATIFS_DES_CONTROLES) ; c'est une épreuve, pas ce contrat, qui exige que le juge réel les porte.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    champs = CHAMPS_FACULTATIFS_DES_CONTROLES.get(cle) or {}
    presents = [c for c in champs if c in detail]
    if not presents:
        return []
    if len(presents) != len(champs):
        return [f"{nom} : champs facultatifs de {cle} présents en partie ({', '.join(presents)}) : tous ou aucun "
                f"({', '.join(champs)})"]
    ecarts = []
    for c, admises in champs.items():
        v = detail[c]
        if not isinstance(v, str):
            ecarts.append(f"{nom} : {c} = {v!r} n'est pas un texte")
        elif admises is not None and v not in admises:
            ecarts.append(f"{nom} : {c} « {v} » HORS CONTRAT {admises}")
    m, r = detail.get("methode_du_nombre_d_essais"), detail.get("raison_de_la_methode")
    if not ecarts and "methode_du_nombre_d_essais" in champs:
        if m == METHODES_DU_NOMBRE_D_ESSAIS[0] and r:
            ecarts.append(f"{nom} : méthode {m} avec une raison de repli ({r[:80]!r})")
        if m == METHODES_DU_NOMBRE_D_ESSAIS[1] and not r.strip():
            ecarts.append(f"{nom} : méthode {m} SANS raison : un repli silencieux")
        if m == METHODES_DU_NOMBRE_D_ESSAIS[2] and not r.strip():
            ecarts.append(f"{nom} : méthode {m} SANS raison : un éclatement sans ses deux comptes")
    return ecarts

# LES CONTRÔLES DONT LE DÉTAIL PORTE UNE LISTE DE LIGNES EPOQUE_DU_VERDICT, et sous quel champ (lot J : une
# propriété du contrat, lue par `_ecarts_d_un_verdict`, plutôt qu'un nom de contrôle écrit dans le vérificateur)
LIGNES_PAR_TYPE_DES_CONTROLES = {"epoques": "epoques", "types_ou_elle_joue": "types"}
# Une époque du contrôle ⑦, dans la liste `detail.epoques` (lot S_per).
# Depuis A-1197 (03-12-2026) une ligne est un des QUATRE TYPES DE MARCHÉ regroupés (`type_de_marche`) ; `debut` et `fin`
# sont sa première et sa dernière séance d'examen ; `note` dit « aucune opération » (A-1113) ou « trop peu pour prouver
# une perte » (R-505 v2, ⓔ).
# `n_seances` (séances d'examen du type) et `observations_retenues` : R-505 v2 ⓔ, A-1107, « le nombre de jours et
# d'opérations de chaque type est AFFICHÉ » (E3 du superviseur R-759, 03-12-2026 ; avant, `observations_retenues` était
# calculé puis effacé par ce filtre).
# `p_pertes_plus_frequentes` et `alerte_pertes_plus_frequentes` (A-1255, Jean-Luc, 04-12-2026 à 20h14, « 1 » à
# « Seulement l'afficher ») : le test du signe (A-1246, à virgule par A-1252) NE BLOQUE PLUS un type de marché ; il est
# AFFICHÉ dans une colonne intitulée « pertes plus fréquentes qu'ailleurs » (INTITULE_DES_PERTES_PLUS_FREQUENTES), avec
# sa probabilité (nombre dans [0, 1], ou null quand elle ne se calcule pas) et un signal tiré de
# ALERTES_DES_PERTES_PLUS_FREQUENTES. Le type passe ; Jean-Luc décide à la main de l'exclure. Raison
# (SUPERVISEUR_SIGNE3.md) : ce test répond à « perd-il plus SOUVENT qu'ailleurs ? », pas à « perd-il de l'ARGENT ? » ;
# bloquant, il bloquait à tort des types RENTABLES de 9 à 35 % du temps.
COLONNES_DES_PERTES_PLUS_FREQUENTES = ("p_pertes_plus_frequentes", "alerte_pertes_plus_frequentes")
EPOQUE_DU_VERDICT = ["type_de_marche", "debut", "fin", "n_seances", "n_operations", "observations_retenues",
                     "gain_moyen_eur", "p_perdante", "gagnante", "note"] + list(COLONNES_DES_PERTES_PLUS_FREQUENTES)
# L'intitulé AFFICHÉ de la colonne (A-1255, mots de la décision), lu par AFFICHER_LE_VERDICT — jamais recopié (R-708).
INTITULE_DES_PERTES_PLUS_FREQUENTES = "pertes plus fréquentes qu'ailleurs"
# Les TROIS valeurs admises de `alerte_pertes_plus_frequentes`, écrites par MODULE_JUGEMENT.perte_a_coup_sur_d_un_type
# et confrontées par l'écrivain ET par le lecteur (« ce qui se partage se déclare ») :
#   "⚠️"      — p < le seuil `epoque_perdante` (5 %, n°58), gain moyen du type STRICTEMENT négatif (N25), et Student
#               a tranché (pas « trop peu », R-505 v2 ⓔ) : à regarder par Jean-Luc ;
#   ""        — pas de signal (p ≥ seuil, type gagnant ou nul, trop peu, aucune opération, type hors du réglage) ;
#   "INCONNU" — la probabilité ne se mesure pas : nombre d'observations indépendantes retenu INCONNU, pour le type ou
#               pour la SEULE stratégie (A-1113 ; cas manquant du superviseur SIGNE3, point ④) ; p vaut alors null.
ALERTES_DES_PERTES_PLUS_FREQUENTES = ("⚠️", "", "INCONNU")
# k (R-505 ⑤, lot S_kk) : compté À LA DATE DE LA DÉCLARATION, témoins déclarés compris.
K_DU_VERDICT = [
    "valeur",               # k
    "date_de_comptage",     # la date de la déclaration, à laquelle le registre a été compté
    "lignes_du_registre",   # le nombre de lignes du registre à cette date
    "fiches_du_registre",   # le nombre de fiches (identifiants distincts) à cette date
    "versions_comptees",    # le nombre de VERSIONS du registre à cette date (la propriété, plus bas)
    "temoins",              # le nombre de témoins déclarés comptés
    "compte",               # une valeur de COMPTES_DE_K : ce que k a compté
    # RÉUNION 3 (03-12-2026, VERDICT-FICHIER ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) : DEUX NOMBRES DISTINCTS, jamais l'un
    # pour l'autre. « valeur » est k d'A-1082 (Jean-Luc, 27-11-2026 à 16h46 : les versions réellement ENVOYÉES au
    # juge, regroupées par ressemblance, plus les autres stratégies déjà jugées) — il divise la barre 0,05 ÷ k.
    "n_du_sharpe_degonfle",  # N d'A-1239 (Jean-Luc, 03-12-2026 à 21h15, « 1 » : « la barre du juge (Sharpe dégonflé)
                             # compte toutes les versions jouées, regroupées par ressemblance ; cela remplace sur ce
                             # point A-1082 ») — le nombre de GROUPES de toutes les versions JOUÉES, lu au détail du
                             # contrôle sharpe_degonfle ; null quand ce contrôle n'est pas mesuré
    "versions_jouees_couvertes",  # le nombre de versions jouées dans ces groupes (`versions_couvertes`), ou null
]
# Q-G5 TRANCHÉE par Jean-Luc le 05-11-2026 à 13h40, réponse « 1 », précisée ainsi : k compte chaque VERSION QUI CHANGE UN
# CALCUL — « une ligne ajoutée au registre des stratégies qui modifie un réglage de calcul (signal, valeurs, objectif,
# stop, horizon, entrée effective) compte comme un essai, une ligne qui ne change aucun calcul ne compte pas » ; le
# programme le décide « en comparant les réglages de calcul de la ligne à ceux de la ligne précédente de la même
# stratégie ». Exemple réel donné par Jean-Luc : C5-EI-PARAMS, lignes 65 et 70 DU FICHIER donnees/cac40_strategies.csv
# (en-tête = ligne 1 du fichier), case `entree` vide puis « DÉFAUT », mêmes 48 opérations : la ligne 70 du fichier ne
# compte pas. Lecture du lot C, à confirmer par S_kk : la première ligne d'une fiche compte toujours, elle n'a pas de
# précédente. Le programme qui compte est au lot S_kk ; il écrit cette valeur dans `compte`, et la lit ici (« trancher
# Q-G5 dans le code » reste une rustine interdite, superviseur « avant D », S_kk). Les lignes et les fiches restent
# affichées dans K_DU_VERDICT.
COMPTES_DE_K = ("chaque_version_qui_change_un_calcul",
                # réunion 3 : le compte de k du JUGE depuis A-1082 (`COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.k_du_juge`),
                # écrit par `JUGER_UNE_FICHE.composer_le_verdict`
                "versions_envoyees_par_ressemblance_et_strategies_jugees")

# CE QU'EST UNE VERSION — LA PROPRIÉTÉ, EN UNE PHRASE (superviseur R-759 du 05-11-2026, 14h58-15h05) : DEUX LIGNES
# D'UNE MÊME FICHE SONT LA MÊME VERSION SI ET SEULEMENT SI LE JUGE, EN LES LISANT COMME IL LES LIT POUR JOUER, EN TIRE
# EXACTEMENT LA MÊME CHOSE ; la fonction du juge qui la porte, sa règle et son épreuve sont écrites et éprouvées par
# le lot S_kk, dans le même geste — ce contrat ne les déclare pas.
# RETIRÉS (directive ⑩ : rien ne se supprime sans le dire ; RAPPORT du lot C, tours 2 et 3) :
#   · au tour 2 — REGLAGES_DE_CALCUL, COLONNES_LUES_PAR_LE_JUGE_SANS_CALCUL et COLONNES_DE_CALCUL_EN_ATTENTE_DE_JEAN_LUC :
#     une liste de colonnes oubliait `indicateurs` et comparait des textes (« +5.0 % » comptait comme un calcul neuf) ;
#   · au tour 3 (superviseur R-759 du 05-11-2026, 15h55-15h57, « ARRÊTER ET SIMPLIFIER ») — FONCTIONS_A_VENIR,
#     DEFINITION_DU_VIDE, ENTREE_VIDE_LUE_POUR_COMPTER_LES_VERSIONS, le paragraphe « LA FONCTION QUI PORTE LA
#     PROPRIÉTÉ… », celui de « LA SEULE LECTURE QUI S'AJOUTE… » et la description de ce que le juge tire d'une ligne :
#     un contrat décrit les FICHIERS que deux programmes se partagent, pas le cahier des charges d'une fonction qui
#     n'existe pas ; cette déclaration n'avait aucun lecteur hors de l'épreuve du lot C, et elle se contredisait
#     (« porte_0 et jouer la consomment » contre « vide → DÉFAUT pour cette comparaison seulement »). Tout ce contenu
#     part au lot S_kk (D/lot_C_t3/TRANSMIS_A_S_KK.md), avec la règle qui lève la contradiction : seul le programme
#     qui compte k remplace une entrée vide par DÉFAUT avant de lire la ligne ; porte_0 et jouer continuent de
#     refuser la case vide.
# L'ÉTALON — les six réglages nommés par Jean-Luc le 05-11-2026 à 13h40 (« signal, valeurs, objectif, stop, horizon,
# entrée effective »). ILS NE DÉCIDENT PLUS RIEN : ils sont l'étalon de l'épreuve. Pour chacun, l'étalon des versions
# (plus bas) porte au moins un cas où une ligne qui le change fait 2 versions.
REGLAGES_NOMMES_PAR_JEAN_LUC = ("signal", "valeurs", "objectif", "stop", "horizon", "entree_effective")
# Ce que le juge tire d'une ligne pour jouer, élément par élément (la liste du superviseur R-759 du 05-11-2026,
# 14h58-15h05). Sert à l'ÉTALON seulement : chaque cas à 2 versions dit lequel change, et chaque élément a au moins un
# cas. Ne décide rien — c'est la fonction du juge, écrite par S_kk, qui décide ; si elle tire un jour autre chose, la
# trace de S_kk le verra.
ELEMENTS_DE_LA_LECTURE_DE_JEU = ("seuils", "horizon", "valeurs", "moment_d_achat", "signal", "bornes_de_la_periode",
                                 "donnees_demandees")
# L'ÉTALON DES VERSIONS, EN DONNÉES — des paires de lignes d'une même fiche, avec le nombre de versions attendu. Lu par
# l'épreuve du lot C (sa forme, ses ancres, sa couverture) et par l'épreuve de S_kk (qui confronte la fonction du
# juge à chaque cas), par `cas_de_l_etalon_des_versions` et par elle seule. Nom fixe, comme les déclarations datées : il est lu
# par son nom, au contrat. Une paire est soit DEUX VRAIES LIGNES du registre (`ligne_du_fichier_b` remplie), soit UNE
# vraie ligne et sa copie dont UNE case change (`colonne_changee`, `valeur_b`). Les numéros sont des LIGNES DU FICHIER
# du registre, en-tête = ligne 1 (relecture du lot C, D7 : l'unité voyage avec le nombre).
# SENS DE `versions_attendues` (superviseur R-759 du 05-11-2026, 15h55-15h57, (b)3) : `versions_attendues` est ce que
# le compteur de k (lot S_kk) doit rendre pour cette paire ; la façon de lire appartient à S_kk. L'épreuve du lot C
# n'éprouve que la FORME de l'étalon, jamais la vérité de ses cas.
ETALON_DES_VERSIONS = "temoins/ETALON_DES_VERSIONS.csv"
NOM_DE_L_ETALON_DES_VERSIONS = ETALON_DES_VERSIONS.rsplit("/", 1)[-1]
CAS_D_ETALON = [
    "cas",                            # un nom court, unique
    "fiche",                          # l'identifiant (`id`) des deux lignes
    "ligne_du_fichier_a",             # ligne du fichier du registre de la première ligne
    "ligne_du_fichier_b",             # ligne du fichier de la seconde, ou vide si la seconde est fabriquée
    "colonne_changee",                # la case changée dans la copie fabriquée, ou vide
    "valeur_b",                       # sa valeur dans la copie fabriquée, TELLE QUELLE (blancs compris)
    "versions_attendues",             # une valeur de VERSIONS_D_UN_CAS
    "ce_que_le_juge_tire_autrement",  # un élément de ELEMENTS_DE_LA_LECTURE_DE_JEU si 2 versions, vide si 1
    "mot_de_jean_luc",                # un mot de REGLAGES_NOMMES_PAR_JEAN_LUC, ou vide
    "source",                         # qui a mesuré ou décidé ce cas, et quand
]
VERSIONS_D_UN_CAS = ("1", "2")
# LES AFFICHAGES DU VERDICT — VERSION 2 (lot A du plan R505, 03-12-2026). Ils ne décident JAMAIS : R-505 v2, « CE QUE
# LE VERDICT AFFICHE, SANS DÉCIDER » — « Chaque affichage qui deviendrait une condition doublerait un test déjà fait et
# augmenterait le risque de rejeter une bonne stratégie par malchance (A-1081, A-1084, A-1085) ». Mais ils RETIENNENT
# le verdict tant qu'ils ne sont pas construits et branchés (décision de Jean-Luc du 03-12-2026 à 14h01, A-1214,
# réponse « 1 » à « 1 · Le juge attend que les 14 affichages soient construits · 2 · Le juge rend le verdict et
# signale les affichages manquants ») : c'est le garde-fou de la grille (CONTROLER_LA_GRILLE) qui le fait, pas eux.
# Écrits par `AFFICHER_LE_VERDICT.afficher_le_verdict` (UNE fonction, appelée par `JUGER_UNE_FICHE._rendre`), lus par
# le contrôle intérieur du verdict (`_ecarts_d_un_verdict`). Une clé par affichage ; entre parenthèses, l'élément de
# la loi et la ligne de la grille (donnees/GRILLE_R505_V2.csv) :
#   raison (① AFF-1, A-1090) · temoin (② AFF-2 : l'ACTION au hasard le même jour, n°57, n°79) · avantage_du_moment
#   (② AFF-2 : la phrase « l'avantage vient du moment — à comparer au fonds indiciel », DÉL-D14) · revente_au_hasard
#   (③ AFF-3) · taux_face_au_point_mort (④ AFF-4, A-1084) · pire_cas_en_argent (⑤ AFF-5, A-1085) ·
#   achat_conservation_du_cac40 (⑥ AFF-6, A-1088) · reglages_voisins (⑦ AFF-7, A-1066) · gain_moyen_par_operation et
#   probabilite_de_gain (⑧ AFF-8, n°94, n°98) · types_de_marche_et_surapprentissage (⑨ AFF-9) · sortino_et_calmar
#   (⑩ AFF-10, DÉL-D27) · operations_necessaires (⑪ AFF-11, DÉL-D39) · origine_du_gain (AFF-ORIGINE-DU-GAIN, A-1081) ·
#   deux_probabilites (AFF-DEUX-PROBABILITES, A-1078) · retires_par_la_purge (AFF-RETIRES-PAR-LA-PURGE, A-1106) ·
#   jours_par_type (AFF-JOURS-PAR-TYPE, A-1107) · nombre_d_essais (version 1, grille C-9 : N, le nombre d'essais du
#   registre — GARDÉ, la loi v2 ne le retire pas ; directive ⑩ : rien ne se retire sans accord).
#   assez_de_donnees (E5-4 et E4-4, A-1071, A-1103 : le nombre de séances qu'il faudrait pour voir sur les 30 % le
#   gain mesuré sur les 70 %, AFFICHÉ — lot des manques du juge, 05-12-2026 ; jamais dans CONTROLES_DU_VERDICT).
# VERSION 1 (05-11-2026) : temoin, avantage_du_moment, probabilite_de_gain, gain_moyen_par_operation,
# operations_necessaires, nombre_d_essais — toutes GARDÉES sous le même nom ; la version 2 en ajoute douze.
AFFICHAGES_DU_VERDICT = ("raison", "temoin", "avantage_du_moment", "revente_au_hasard", "taux_face_au_point_mort",
                         "pire_cas_en_argent", "achat_conservation_du_cac40", "reglages_voisins",
                         "gain_moyen_par_operation", "probabilite_de_gain", "types_de_marche_et_surapprentissage",
                         "sortino_et_calmar", "operations_necessaires", "origine_du_gain", "deux_probabilites",
                         "retires_par_la_purge", "jours_par_type", "nombre_d_essais", "assez_de_donnees")
# UN AFFICHAGE : son état (une valeur de ETATS_D_UN_AFFICHAGE), sa valeur (un nombre, un texte, un objet, ou null), sa
# confiance (fourchette, tirages… ou null) et sa raison (pourquoi INCONNU ou NON_BRANCHE ; la phrase montrée sinon).
# « etat » est un AJOUT de la version 2 : un affichage absent doit se distinguer d'un affichage nul (« INCONNU » : la
# mesure n'a pas pu se faire ; « NON_BRANCHE » : le code qui la ferait n'existe pas encore, A-1214).
AFFICHAGE_DU_VERDICT = ["etat", "valeur", "confiance", "raison"]
ETATS_D_UN_AFFICHAGE = ("MONTRE", "INCONNU", "NON_BRANCHE")

# LE TABLEAU DE BORD DU COCKPIT (AVIS_COCKPIT.md, §2.1 et §3.1 point 7) : « les programmes calculent, un seul fichier
# résume, la page affiche ». Écrit par le programme résumeur RESUMER_POUR_LE_COCKPIT (lot CKa, pas encore écrit), lu par
# le générateur du cockpit. Un bloc par écran de l'avis (0 bandeau, 1 circuit, 2 positions, 3 signaux, 4 cours,
# 5 calendrier, 6 stratégies, 7 alertes) ; « fabrique_le » (AAAA-MM-JJTHH:MM+01:00) est un ajout du lot C, pour que la page
# dise la date du fichier sans la calculer. Chaque chiffre est un objet CHIFFRE_DU_TABLEAU ; une source absente s'écrit
# CHIFFRE_ABSENT, que la page affiche « absente », jamais « 0 » (avis, §2.1 point 3).
TABLEAU_DE_BORD = ["fabrique_le", "bandeau", "circuit", "positions", "signaux", "cours", "calendrier", "strategies",
                   "alertes"]
CHIFFRE_DU_TABLEAU = ["valeur", "source", "date"]
CHIFFRE_ABSENT = ["valeur", "etat"]

# LA TABLE DES DIVIDENDES — fragment du lot DIV, TOUR 3 (D/lot_DIV_t3/FRAGMENT_CONTRAT.md, 05-11-2026, qui remplace
# celui du tour 2, gardé sous FRAGMENT_CONTRAT_TOUR2_REMPLACE_PAR_LE_TOUR3.md), POSÉ TEL QUEL. UN CHAMP AJOUTÉ au tour
# 3, `couverte_jusqu_au` (superviseur R-759 du 05-11-2026 avant le tour 3 de DIV, T1) : le dernier jour que la SOURCE
# de la ligne couvre pour cette valeur (AAAA-MM-JJ). Au tour 2, la table avait perdu les onze
# colonnes qui dépendaient d'une courbe (superviseur R-759 du 05-11-2026, « ARRÊTER ET SIMPLIFIER » ; décision de
# Jean-Luc du 05-11-2026 à 14h22, « 1 », Q-DIV5 : date et montant de Yahoo tels quels, écarts signalés, jamais
# corrigés). Écrite par FABRIQUER_LA_TABLE_DES_DIVIDENDES (lot DIV, commits 49261cb7, c4bd620e et 8317391c, pas encore
# fusionnés le 05-11-2026) ; lue par son épreuve, par CONFRONTER_LES_DIVIDENDES_A_LA_COURBE (qui signale et n'écrit rien), demain par
# `jouer` (lot J3, R-113). Une ligne par dividende déclaré par une source ; une valeur inconnue est une case VIDE,
# jamais 0 ; la clé (`mnemonique`, `date_detachement`) est unique, toutes sources confondues. Le sens et l'unité de
# chaque colonne sont au fragment. RÈGLE POUR LE LECTEUR (J3), du fragment : le montant à retirer du stop et de
# l'objectif, et à ajouter au gain, se calcule dans la courbe que `jouer` lit — montant = `rendement` × clôture de la
# veille de `date_detachement` dans cette courbe ; une ligne « MONTANT INCONNU » ne se crédite pas, et cela se dit.
# COUVERTURE, du fragment du tour 3 : la table couvre une valeur jusqu'au plus tard des `couverte_jusqu_au` de SES
# lignes ; au-delà, l'absence de ligne veut dire « on ne sait pas », jamais « aucun dividende » — `jouer` doit refuser
# ou signaler une position de cette valeur qui dépasse ce jour (BACKLOG proposé par DIV, avec A-555). Une valeur sans
# aucune ligne n'a aucune couverture écrite. La table ne porte plus ni le nom ni l'empreinte d'une courbe : une seule
# table sert au maître et à l'historique long.
TABLE_DES_DIVIDENDES = ["valeur", "mnemonique", "source", "date_detachement", "montant_source", "unite_source",
                        "cloture_source_veille", "rendement", "statut", "couverte_jusqu_au"]
# LES DISTRIBUTIONS DÉCIDÉES — même fragment (inchangées aux tours 2 et 3). Fichier ÉCRIT À LA MAIN, sur décision de Jean-Luc (n°89 : Unibail,
# 07-10-2010) ; lu par FABRIQUER_LA_TABLE_DES_DIVIDENDES (`lire_les_decidees`). Seule unité lue : « euro du jour ».
DISTRIBUTIONS_DECIDEES = ["valeur", "date", "montant", "unite"] + list(COLONNES_DES_SOURCES_A_LA_MAIN)

# LES FICHIERS « À VENIR » — des contrats que les lots de D et la suite CODENT, pour des fichiers que personne n'écrit
# encore le 05-11-2026 : {chemin depuis la racine : (nom du contrat, programme écrivain SANS « .py », lot qui l'écrit)}.
# Un chemin qui finit par « / » est un DOSSIER d'entrées JSON (`*.json`), chacune confrontée ; un chemin en « .csv » est
# un fichier en colonnes, confronté par son en-tête (lot DIV, 05-11-2026). Le programme est nommé sans
# son extension : écrit avec, il passerait pour une dépendance de ce module aux yeux de l'épreuve de la copie des boucles
# (même raison que EXEMPTIONS_DU_GARDE_FOU_DES_FRAIS). DÈS QU'UN FICHIER DE CE CHEMIN EXISTE, IL EST CONFRONTÉ par
# `confronter_tous` ; TANT QU'IL N'EXISTE PAS, LE CONTRAT SE TAIT — c'est la limite (son ⑨) : le lot qui écrit le
# fichier le fait passer dans CONTRATS_PAR_FICHIER, ou le laisse ici, dans le même geste que son écrivain.
# LE REGISTRE DES TRAVAUX (20-11-2026, question de Jean-Luc à 19h40 : « comment piloter un graphe d'actions parallèles
# si tu ne sais pas qui fait quoi ? »). Écrit par les programmes LIVRER et INSTALLER à chaque lancement (une ligne au
# lancement, une à la fin ; ajout seul), et par QUI_FAIT_QUOI « noter » ; lu par QUI_FAIT_QUOI, qui confronte chaque
# ligne à GitHub et à git. UN FICHIER JSON PAR ENTRÉE (réparation du 20-11-2026, superviseur R-759 : « RUSTINE, À
# REPRENDRE, AVEC SIMPLIFICATION ») : chaque entrée est un fichier neuf, jamais un ajout à un fichier existant, pour
# qu'un « pull --rebase » entre deux poussées ne crée jamais de conflit ; un dossier en « / » est confronté fichier par
# fichier (`confronter_les_fichiers_a_venir`).
REGISTRE_DES_TRAVAUX = "etudes/REGISTRE_DES_TRAVAUX/"
TRAVAUX = ["etape", "branche", "executant", "identifiant", "lance_le", "fini_le", "resultat"]
EXECUTANTS_DES_TRAVAUX = ("github", "cowork", "chat")

# CE QUE LES ROBOTS ÉCRIVENT DIRECTEMENT SUR MAIN (RÉPARTITEUR DE TRAVAUX — répartir sur GitHub, sur Cowork et sur le
# Chat —, décision de Jean-Luc du 09-12-2026 de 16h12 à 16h19 ; superviseur R-759 du même jour, écart 3 « ARRÊTER ET
# SIMPLIFIER »). Lu par programmes/INSTALLER.py (`code_entre`, gardes G1 et G2) : un commit sur main entre la pointe
# relue et l'installation n'est toléré que s'il ne touche que ces fichiers-là (ou des notes), et jamais un exécutable.
# Lu AUSSI, depuis le 19-12-2026 (A-1535), par programmes/PORTES_DU_PREMIER_VERDICT.py (`meme_code_du_calibrage`, porte
# E5-K-CALIBRAGE-VERT, par `INSTALLER.meme_code(..., ecrits_sur_main=True)`) : un calibrage de k joué avant un commit
# qui ne touche que ces fichiers reste valable. AJOUTER UN MOTIF ICI ÉLARGIT DONC AUSSI LA PORTE DU VERDICT : un fichier
# ajouté que le calibrage de k lirait ne rouvrirait plus l'épreuve (seul le fichier des cours y est vérifié, par
# `_cours_reecrits`). Un ajout se pèse pour les deux lecteurs.
# Une DÉCLARATION, fichier par fichier : chaque motif est une expression régulière sur le chemin ENTIER depuis la racine,
# « [^/]* » ne franchit jamais un dossier ; à droite, l'écrivain. Relevé sur l'histoire réelle de main du 20-11 au
# 09-12-2026 (« git log --first-parent --no-merges --name-only », auteurs autres que le Chat) : sous donnees/, huit
# fichiers et JAMAIS cac40_strategies.csv. Un robot qui écrit un fichier nouveau sur main fera refuser les
# installations jusqu'à ce qu'il soit déclaré ici : refus du bon côté.
ECRITS_SUR_MAIN_PAR_LES_ROBOTS = (
    (r"donnees/signaux_du_jour\.json", "collecte-abc"),
    (r"donnees/historique_mesures\.csv", "collecte-abc"),
    (r"donnees/claude_cours_nouveaux\.csv", "collecte-abc"),
    (r"donnees/cours_maitre\.csv", "actions (TENIR_L_HISTORIQUE)"),
    (r"donnees/meteo_du_marche\.csv", "collecte-abc"),
    (r"donnees/indice_cac40_quotidien\.csv", "collecte-abc"),
    (r"donnees/claude_positions_ouvertes\.csv", "collecte-abc"),
    (r"donnees/claude_journal_trades\.csv", "collecte-abc"),
    (r"gouvernance/PILOTE\.md", "collecte-abc"),
    (r"rapports/AUDIT_ECOSYSTEME\.md", "collecte-abc"),
    (r"rapports/audit_du_jour\.md", "collecte-abc"),
    (r"rapports/meteo_du_marche\.md", "collecte-abc"),
    (r"rapports/collecte_abc_\d{4}-\d\d-\d\d\.md", "collecte-abc"),
    (r"rapports/CERTIFICAT_DE_LA_VERSION\.md", "certification-publique"),
    (r"rapports/certificats_partiels/TRANCHE_\d+\.json", "certification-publique"),
    (r"rapports/journal_du_circuit/circuit_\d+_\d+_[a-z0-9_]+\.log", "circuit-public, certification-publique"),
    (r"rapports/durees_des_epreuves_en_secondes\.csv", "durees-publiees"),
    (r"rapports/claude_batch_du_soir\.md", "Cowork, circuit du soir"),
)
# CE QUI COMPTE TOUJOURS COMME DU CODE, quel que soit le dossier (même décision, même avis) : un fichier dont
# l'extension s'exécute ou se lit comme une suite d'ordres ; et un fichier en colonnes dont l'en-tête porte une case du
# groupe du signal (GROUPE_DU_SIGNAL, plus bas) — une fiche de stratégie : le juge EXÉCUTE le module qu'elle nomme
# (JUGE_DES_STRATEGIES.signal_de_la_fiche). Les autres marques (bit exécutable, « #! » en tête) sont lues par INSTALLER.
EXTENSIONS_EXECUTABLES = (".py", ".pyw", ".sh", ".bash", ".zsh", ".ps1", ".bat", ".cmd", ".yml", ".yaml", ".js",
                          ".mjs", ".rb", ".pl", ".r", ".ipynb", ".toml", ".cfg", ".ini")

FICHIERS_A_VENIR = {
    "registre_essais/": ("NATURES_DES_ENTREES_D_ESSAI", "TENIR_LE_REGISTRE_DES_ESSAIS", "L4"),
    REGISTRE_DES_TRAVAUX: ("TRAVAUX", "LIVRER", "LIVRER"),
    "verdicts/": ("VERDICT", "JUGE_DES_STRATEGIES", "JG"),
    INDEX_DU_CARNET: ("CARNET_DES_RESULTATS", "TENIR_LE_CARNET_DES_RESULTATS", "CARNET"),
    "rapports/tableau_de_bord.json": ("TABLEAU_DE_BORD", "RESUMER_POUR_LE_COCKPIT", "CKa"),
    # Le lot DIV demandait ces deux lignes dans CONTRATS_PAR_FICHIER (fragment, §3). Elles sont ici, parce que
    # CONTRATS_PAR_FICHIER rend « INTROUVABLE » pour un fichier absent : tant que le lot DIV n'est pas fusionné, le
    # circuit du soir rougirait. Elles passent dans CONTRATS_PAR_FICHIER à l'assemblage de D (RAPPORT du lot C).
    "donnees/TABLE_DES_DIVIDENDES.csv": ("TABLE_DES_DIVIDENDES", "FABRIQUER_LA_TABLE_DES_DIVIDENDES", "DIV"),
    "donnees/sources_dividendes/DISTRIBUTIONS_DECIDEES.csv": ("DISTRIBUTIONS_DECIDEES", "ÉCRIT À LA MAIN", "DIV"),
}

# LA GRILLE UNIQUE DE R-505 VERSION 2 (lot L4 du plan R505, 27-11-2026 ; BACKLOG A-1067, demande de Jean-Luc du
# 27-11-2026 à 13h25 : « toutes les décisions qu'on prend […] seront bien branchées sur le circuit »). Une ligne par
# critère ou affichage de la loi : décision au BACKLOG, extrait de la loi copié tel quel, fonction du code qui
# l'applique, épreuve qui le prouve, état. Écrite à la main au fil des décisions (c'est une déclaration, pas un calcul) ;
# lue par programmes/CONTROLER_LA_GRILLE.py, qui refuse tout verdict tant qu'une ligne décidée n'est pas BRANCHÉE.
# Séparateur « ; ». Le sens de chaque colonne est écrit en tête de programmes/CONTROLER_LA_GRILLE.py.
GRILLE_R505 = "donnees/GRILLE_R505_V2.csv"
NOM_DE_LA_GRILLE_R505 = GRILLE_R505.rsplit("/", 1)[-1]
GRILLE_R505_V2 = ["identifiant", "libelle", "role", "etape", "decisions", "phrase_de_la_loi", "seuils_de_la_loi",
                  "fonction", "epreuve", "etat", "constat"]
# PLUS_TARD : seulement là où la loi écrit elle-même « plus tard » (le contrôleur l'exige mot pour mot) ; ne bloque pas.
ETATS_DE_LA_GRILLE = ("DÉCIDÉ_NON_BRANCHÉ", "BRANCHÉ", "PLUS_TARD")
ROLES_DE_LA_GRILLE = ("DÉCIDE", "AFFICHE")
ETAPES_DE_LA_GRILLE = ("PRINCIPE", "1", "2", "3", "4", "5", "6", "VERDICT", "AFFICHAGE", "DIRECT")

# LA LISTE DES SOURCES D'IDÉES (règle R-779, BACKLOG A-1664 ; Jean-Luc, 25-12-2026 à 15h18). Une ligne par source (livre,
# compte X ou Instagram, projet GitHub…), une étape avant le catalogue des idées. POURQUOI : ses pistes se perdaient d'une
# conversation à l'autre. Écrite par le Chat, à la main ; lue par programmes/CONTROLER_LES_SOURCES.py. Elle vit dans
# echanges/ parce qu'elle s'écrit souvent sur main, et qu'un changement sous donnees/ y fait refuser l'installation en cours.
LISTE_DES_SOURCES = "echanges/REFERENTIEL_DES_SOURCES.csv"
SOURCES_COLONNES = ["numero", "nom", "type", "donne", "etat", "pourquoi", "a_revoir", "contenu", "demande", "lien"]
# Les dix familles (case « type »), validées par Jean-Luc le 25-12-2026 à 16h18.
FAMILLES_DES_SOURCES = ("livres", "Instagram", "X", "GitHub", "sources internes", "newsletters et avis",
                        "plateformes de traders", "données de marché", "données officielles", "autres")
SOURCE_ECARTEE = "ÉCARTÉE"
ETATS_DES_SOURCES = ("À EXAMINER", "À ACHETER", "EN ATTENTE", "SUIVIE", "EXPLOITÉE", SOURCE_ECARTEE)

# LE CATALOGUE DES IDÉES DE STRATÉGIE, EN TABLEAU (lot L8 du plan V3 ; R-512 ① ; BACKLOG A-594 point 3, A-605, A-671
# point 2 ; décision de Jean-Luc n°24 du 31-10-2026 à 15h31, « 1 » : « numéro, source, date ; données nécessaires
# choisies dans une liste fermée ; moment d'achat choisi dans une liste fermée ; type (signal par valeur, comparaison
# entre valeurs, signal sur tout le marché) ; état (au catalogue, non testable, en fiche, jugée, réfutée, en vie) »).
# Une ligne par idée C-nn. Il remplace le TEXTE de l'ÉTUDE 10 comme lieu du catalogue ; l'ÉTUDE 10 reste intacte.
# ÉCRIT par programmes/TENIR_LE_CATALOGUE_DES_IDEES.py seulement (ajout en fin de fichier, jamais de réécriture d'une
# ligne ; trois exceptions : `relier`, qui ajoute à une idée la référence « FICHE:<id> » de sa stratégie (26-12-2026) ;
# `reclasser`, qui change la seule case `categorie` d'une ligne et garde l'ancienne dans ses
# références, « RECLASSEMENT:<date> — avant : <ancienne> — <raison> » ; et, le 23-12-2026, la colonne `categorie` ajoutée aux 179 lignes d'alors par
# etudes/CATALOGUE_DES_IDEES_L8_Dim_20-12-2026/VERSER_LES_CATEGORIES_ET_LES_IDEES.py, avec, sur ces lignes, 37 cases
# `references` et 2 cases `donnees` changées ; puis 8 catégories et 2 références changées sans trace, avant que `reclasser`
# existe : commits c7a9814ff et be4200d98) ; LU par le même
# programme (contrôles de n°24, liste par catégorie, relevé par station). Séparateur « ; », UTF-8.
# L'ÉTAT N'EST PAS UNE COLONNE : il se DÉDUIT à chaque lecture (R-728 : ce qui se calcule ne s'écrit jamais à la main ;
# plan V3, lot L8 : « aucune colonne station ou depuis de plus ») — ① / ①bis des cases `donnees` et `moment_d_achat`
# confrontées aux listes du juge, ② et au-delà de la dernière ligne des fiches nommées dans `references` (R-513 ①) et des
# verdicts du registre des essais (R-512 ③). Deux colonnes s'ajoutent aux cases de n°24 : `idee` (l'idée elle-même,
# sans laquelle une ligne ne dit rien) et `references` (où l'idée est écrite : « ETUDE10:<ligne> », « INVENTAIRE:<ligne>
# », « VIDEO:<Ixx> », « RELEVE:<ligne> », « FICHE:<id au registre des stratégies> », « ESSAI:<mot> — <où> », « TEXTE:<…> »,
# « RECLASSEMENT:<…> », séparées par « | »).
# Une case qu'on ne peut pas remplir s'écrit « VIDE — <motif> » : jamais devinée, jamais vide sans motif.
# `phrase_simple` (décision de Jean-Luc du 20-12-2026 à 23h09 : « ce que je voudrais, c'est que le catalogue des idées
# soit aussi avec une phrase simple. De la même façon que tu l'as fait sur les stratégies du laboratoire ») : l'idée en
# une phrase courte, sans jargon (tout indicateur dit en mots), qui dit quoi acheter, quand, et quand revendre si la
# source le dit ; fondée sur la source ouverte ; sinon « Je ne sais pas » suivi du pourquoi. Jamais vide (contrôlé).
CATALOGUE_DES_IDEES = "donnees/CATALOGUE_DES_IDEES.csv"
NOM_DU_CATALOGUE_DES_IDEES = CATALOGUE_DES_IDEES.rsplit("/", 1)[-1]
CATALOGUE_DES_IDEES_COLONNES = ["numero", "idee", "phrase_simple", "categorie", "source", "date", "donnees",
                                "moment_d_achat", "type", "references"]
# LES 18 CATÉGORIES DE STRATÉGIES (BACKLOG A-1644 ; Jean-Luc, 23-12-2026 à 22h48 : « les catégories sont super. Il faut
# absolument que tu les gardes quelque part »). POURQUOI : une catégorie dit la RAISON DE GAGNER d'une idée, jamais son
# indicateur ; elle montre que le RSI, la Stochastique et le CCI font le même pari. La liste vit ICI et nulle part
# ailleurs (deux copies d'une même liste divergent toujours, R-708) : nom → sens, dans l'ordre d'A-1644, qui est leur
# numéro. Les 16 premières datent de 22h48 ; les deux dernières, du même soir à 23h41 (Jean-Luc : « 1 », « Oui, les deux,
# avec ces garde-fous ») : on n'en ajoute une que si un juge neuf échoue à la faire entrer dans les autres ; un nom
# existant ne change jamais ; une catégorie n'est pas une promesse de gain et ne lance aucun test. La case `categorie` d'une ligne porte exactement l'une de ces formes, jamais rien :
#   · un des 18 noms ;
#   · CATEGORIE_INCONNUE : l'idée est gardée, son classement reste à finir ;
#   · « répétition de : C-nn » : la même idée est déjà au catalogue sous C-nn ;
#   · « hors sujet : <motif> » : la ligne ne dit pas quoi acheter (façon de vendre, taille de la mise, méthode…).
# Les deux dernières gardent leur numéro (R-512 ①) mais ne comptent pas parmi les idées différentes.
CATEGORIES_DU_CATALOGUE = {
    "Vendeur pressé": "des gens pressés de vendre font trop baisser le cours, il revient",
    "Repli dans une hausse": "un petit recul dans une montée de fond s'efface",
    "Retard sur ses semblables": "une action en retard sur les sociétés du même métier les rattrape",
    "Élan": "ce qui monte continue, car beaucoup réagissent lentement",
    "Tournant": "repérer le début d'une montée",
    "Acteur obligé": "un fonds ou une société doit acheter ou vendre à une date connue",
    "Nouvelle mal digérée": "le cours met du temps à tenir compte d'une nouvelle",
    "Avant la publication": "deviner de bons résultats",
    "Suivre les mieux informés": "dirigeants, analystes, grands fonds",
    "État du marché entier": "acheter quand tout le monde a peur, ou seulement quand le marché va bien",
    "Trace des gros ordres": "la quantité échangée trahit un gros acheteur",
    "Niveaux où les ordres s'entassent": "chiffre rond, ancien plus bas",
    "Calendrier et heure": "fin de mois, nuit, saison",
    "Biais des porteurs": "beaucoup vendent trop tôt leurs actions gagnantes",
    "Revenu et valeur de la société": "dividende, bénéfices, prix bon marché",
    "Machine sans raison": "un programme trouve un motif sans dire pourquoi",
    "Changement de pouvoir": "l'action vaut plus parce que celui qui décide dans la société change, ou n'a plus le même "
                             "intérêt",
    "Risque payé": "on gagne en moyenne un peu plus en gardant l'action quand d'autres refusent l'incertitude",
}
CATEGORIE_INCONNUE = "logique inconnue"
CATEGORIE_REPETITION = "répétition de"
CATEGORIE_HORS_SUJET = "hors sujet"
# LA FICHE D'UNE IDÉE, UN SEUL FORMAT (décision de Jean-Luc du 26-12-2026 à 18h02 et 18h05, « 1 » deux fois). POURQUOI : chaque
# conversation écrivait ses fiches à sa façon ; on ne pouvait ni les comparer, ni les comprendre six mois après. NOTER une idée
# reste une ligne avec sa source, jamais bloquée ; la TESTER exige sa fiche, huit rubriques, aucune vide (« non dit » si la source
# ne le dit pas). La fiche d'une idée refusée est la même : la raison du refus va dans la rubrique 8 (BACKLOG A-1660).
# Un fichier par idée, <numéro du catalogue>.md. Dans echanges/ et non dans donnees/ : toute conversation peut l'écrire sur la
# version officielle sans faire refuser une installation en cours. LES TITRES VIVENT ICI, ET NULLE PART AILLEURS (R-708) ; lus
# par programmes/TENIR_LES_FICHES_DES_IDEES.py.
DOSSIER_DES_FICHES_DES_IDEES = "echanges/fiches_des_idees"
RUBRIQUES_D_UNE_FICHE = (
    "L'idée, et pourquoi elle marcherait",
    "Quand acheter",
    "Quand vendre",
    "D'où elle vient, et ce qu'on a vraiment lu",
    "Ce que l'auteur a mesuré",
    "Ce qui joue contre",
    "Chez nous : données, nombre d'occasions, idées voisines",
    "Décision : laquelle, quand, pourquoi, et ce qui la ferait changer",
)
A_REMPLIR = "À REMPLIR"        # le mot du modèle : une ligne qui commence ainsi compte comme vide
# LES STRATÉGIES D'AVANT LA FICHE : les identifiants du registre des stratégies le 26-12-2026, jour de la décision. Elles se
# testent sans fiche ; toute autre en exige une. POURQUOI UNE LISTE FIGÉE : la plupart des lignes du registre n'ont pas de date
# d'inscription, donc « nouvelle » ne se lit pas sur la ligne. Une oubliée ici serait refusée, jamais acceptée en silence.
# N'Y RIEN AJOUTER sans décision de Jean-Luc.
STRATEGIES_D_AVANT_LA_FICHE = frozenset("""
    C1-001 C1-001-RETEST C1-002 C1-002-RETEST C1-003 C1-003-RETEST C1-004 C1-004-RETEST C1-005 C1-005-RETEST
    C1-006 C1-006-RETEST C1-007 C1-007-RETEST C2-001 C2-GAP-CONSENSUS C3-001 C3-001-RETEST C4-001 C4-001-RETEST
    C4-002 C4-002-RETEST C4-BOLL C4-BOLL-RETEST C4-MFI C4-MFI-RETEST C4-RAV C4-RAV-ELARGI C4-RAV-RETEST C5-EI
    C5-EI-PARAMS C5-EI-RETEST C5-TRIPLE C5-TRIPLE-RETEST C5-VOL C5-VOL-RETEST C5E10-A4-OOS C5E10-OBS-V1
    C5E10-QA-V1 C5E10-SELECTION C5E10-TP5-SL5 CONNORS-RSI2-LIVRE CONNORS-RSI2-SOUS5 EXCL-BQ EXCL-BQ-RETEST
    EXCL-INDIV EXCL-INDIV-RETEST FORCE-REL-252 IND-001 IND-001-RETEST IND-002 IND-002-RETEST IND-003
    IND-003-RETEST IND-004 IND-004-RETEST IND-005 IND-005-RETEST IND-006 IND-006-RETEST IND-007 IND-007-RETEST
    IND-008 IND-008-RETEST IND-009 IND-009-RETEST IND-010 IND-010-RETEST MA200-S1 MA200-S2 MA200-S3
    PEU-LIQUIDES-60 RETOUR-MOYENNE-200
""".split())
# CE QU'UN ESSAI PASSÉ A DONNÉ (référence « ESSAI:<mot> — <où c'est écrit> ») : mot → (l'étape affichée, sa précision, la
# note si une fiche existe). POURQUOI : l'étape se déduit de la fiche et du juge ; une idée essayée par une étude, sans
# fiche, y paraîtrait neuve. « Idée » est réservé à ce qui n'a jamais été essayé (retouche demandée le 23-12-2026 :
# « Idée · déjà essayée : échec » se contredisait). Le mot rapporte un FAIT PASSÉ, avec sa source ; il change
# l'AFFICHAGE, jamais la station de R-512 : une idée réfutée avant les règles actuelles peut encore repasser par elles
# (décision de Jean-Luc du 31-10-2026, A-667). Une fiche l'emporte : l'idée est alors au laboratoire, et la note le dit.
ESSAIS_PASSES_DU_CATALOGUE = {
    "échouée": ("Écartée", "essai du passé", "essai du passé : échec"),
    "essai ancien, à refaire": ("À refaire", "", ""),
    "sans conclusion": ("À refaire", "essai sans conclusion", "essai du passé : sans conclusion"),
    "écartée avant essai": ("Écartée", "avant tout essai", ""),
}
# LES TROIS LISTES FERMÉES DES CASES. Les types sont les mots de n°24. Les données et les moments d'achat sont les mots
# du balayage du 31-10-2026 (A-671 ; etudes/JOURNEE_31-10-2026/balayage/idees.py, ses codes ① et ②, tels que
# INVENTAIRE_DES_IDEES.csv les écrit) : ces deux listes ne sont PAS décidées par Jean-Luc — question ouverte du lot L8,
# appliquée en attendant parce qu'elle est la seule écrite. « autre, présente » et « autre, absente » se suivent de
# « : <nom de la donnée> ».
DONNEES_DU_CATALOGUE = ("cours journaliers d'une valeur", "cours de plusieurs valeurs le même jour", "indice CAC 40",
                        "consensus des analystes", "dates de résultats/publications", "dividendes", "cours intraday",
                        "autre, présente", "autre, absente")
MOMENTS_D_ACHAT_DU_CATALOGUE = ("ouverture du lendemain", "prix fixé pour le lendemain seulement",   # le second : A-1666, 27-12-2026
                                "clôture du jour (habitude de l'auteur ; transposable à l'ouverture du lendemain)",
                                "clôture du jour (c'est l'idée même)", "ordre à cours limité / à seuil",
                                "ouverture J+2 / J+3 ou attente", "pendant la séance", "autre (avant une date)")
TYPES_DU_CATALOGUE = ("signal par valeur", "comparaison entre valeurs", "signal sur tout le marché")
# LE NOM, POUR LE JUGE, DES DONNÉES DU CATALOGUE QU'IL SAIT FOURNIR. « Disponible chez nous » (n°24) se lit dans la seule
# liste du juge, JUGE_DES_STRATEGIES.DONNEES_FOURNIES (A-646), jamais recopiée ici (R-708) : une donnée du catalogue
# absente de cette table, ou traduite en un nom que le juge ne fournit pas, rend l'idée « non testable aujourd'hui,
# donnée absente ». Le jour où le juge fournit l'indice, il suffit d'une ligne ici. « cours de plusieurs valeurs le
# même jour » y est depuis le 24-12-2026 : depuis le 22-12-2026 (A-1623) le juge donne ces cours à la fiche qui demande
# « cours de toutes les valeurs ». L'indice existe au dépôt, mais le juge ne le fournit pas encore.
DONNEES_DU_CATALOGUE_POUR_LE_JUGE = {"cours journaliers d'une valeur": "cours",
                                     "cours de plusieurs valeurs le même jour": "cours de toutes les valeurs"}
# LES SAUTS DE STATION CONNUS, relevés le 23-12-2026. Un saut : une idée a une fiche au registre des stratégies alors que
# sa ligne est incomplète, ou demande une donnée ou un moment d'achat que le juge n'a pas (interdit par R-512).
# POURQUOI CETTE LISTE (Cowork, 24-12-2026, CA-3 : « un rouge permanent finit par ne plus être lu ») : ces fiches étaient
# déjà à l'inventaire du 31-10-2026, avant que R-512 n'existe (04-11-2026) ; on ne les réécrit pas, donc le contrôle
# resterait rouge pour toujours et un saut NOUVEAU ne se verrait pas. Elles restent affichées (« SAUT CONNU ») ; tout
# autre saut est un défaut. (numéro, raison exacte) → (les fiches de l'idée ce jour-là, pourquoi). Une fiche de plus, une
# raison qui change : défaut. Un saut réparé dont la ligne reste ici : défaut aussi, pour que la liste ne fasse que
# raccourcir. N'Y RIEN AJOUTER sans décision de Jean-Luc.
SAUTS_DE_STATION_CONNUS = {
    ("C-18", "ligne incomplète"): (
        ("EXCL-BQ", "EXCL-BQ-RETEST"), "règle sur la liste d'actions (les banques) : elle n'a pas de moment d'achat"),
    ("C-33", "ligne incomplète"): (
        ("C2-GAP-CONSENSUS",), "le moment d'achat n'est pas dit dans la source"),
    ("C-33", "donnée absente : consensus des analystes"): (
        ("C2-GAP-CONSENSUS",), "le juge ne reçoit pas l'avis des analystes"),
    ("C-61", "donnée absente : consensus des analystes, cours intraday"): (
        ("C2-001",), "le juge ne reçoit ni l'avis des analystes ni les cours pendant la séance"),
    ("C-61", "moment d'achat non jouable : pendant la séance"): (
        ("C2-001",), "l'idée achète pendant la séance, le juge n'achète qu'à l'ouverture du lendemain"),
    ("C-62", "ligne incomplète"): (
        ("C3-001", "C3-001-RETEST"), "lecture à l'œil de graphiques : aucune règle écrite"),
    ("C-120", "ligne incomplète"): (
        ("C5E10-A4-OOS",), "fiche vide : un contrôle de méthode, pas une stratégie"),
    ("C-121", "ligne incomplète"): (
        ("EXCL-INDIV", "EXCL-INDIV-RETEST"), "règle « juger action par action » : elle n'a pas de moment d'achat"),
}
PREFIXE_D_UNE_CASE_VIDE = "VIDE — "
# LE REÇU DE LA PREUVE DES LIGNES BRANCHÉES (lot M1FUS12, 03-12-2026 ; exigence 1 du superviseur R-759 de fusion11,
# réparation décidée par le Chat par délégation, A-1160). POURQUOI : l'empreinte « lignes= » que la faute affichait se
# recopiait (attaques A1, A1bis, A2 : 48 lignes passées BRANCHÉ à la main, empreinte recopiée, porte ouverte). Une ligne
# BRANCHÉE se PROUVE désormais par programme : programmes/PROUVER_LES_LIGNES_BRANCHEES.py neutralise, sur une copie
# jetable, les fonctions nommées par la ligne, joue SEUL chaque cas nommé, et exige qu'il passe de vert à rouge, une
# fonction neutralisée ayant été atteinte. Il écrit ce reçu ; `CONTROLER_LA_GRILLE.motifs_de_refus_du_verdict` le lit.
# FABRIQUÉ, JAMAIS ÉCRIT À LA MAIN : son sceau (sha256 du reçu sans le sceau) refuse une retouche ; ses empreintes le
# lient à l'état exact de la grille (octets du fichier), de chaque fonction nommée (texte de sa définition), de chaque
# fichier d'épreuve (octets) et du prouveur lui-même. Depuis A-1230 (décision de Jean-Luc du 03-12-2026 à 19h48 : « le
# prouveur reste une alarme : il refuse une ligne qu'il prouve mal construite, mais ne suffit jamais seul à l'ouvrir »),
# la porte ne refuse que les lignes que le reçu dit REFUSÉES ; une ligne non éprouvée ou changée est AFFICHÉE pour Cowork.
RECU_DES_LIGNES_BRANCHEES = "donnees/RECU_DES_LIGNES_BRANCHEES.json"
# LES PORTES DU PREMIER VERDICT RÉEL (A-1371 ①, décision de Jean-Luc du 10-12-2026 à 09h19 : « Oui, évidemment, si
# c'est l'objectif, vas-y. » ; branche travail-portes-du-premier-verdict, 10-12-2026). Deux lignes de la grille R-505 v2
# disent une condition à remplir AVANT le premier verdict réel ; la porte du juge (`JUGER_UNE_FICHE._refus_de_la_grille`)
# appelle `PORTES_DU_PREMIER_VERDICT.motifs_des_portes_du_premier_verdict`, qui les vérifie :
# ① E5-K-CALIBRAGE-VERT (A-1349, Jean-Luc le 05-12-2026 à 23h47 ; A-1057, A-1082) : le dernier résultat GitHub de
#   l'épreuve qui calibre le compte des essais k, sur l'histoire du code jugé, est vert. Son code dans la table
#   tests/LANCEMENT_DES_EPREUVES.json :
CODE_DU_CALIBRAGE_DE_K = "EssaisRessemblance"
# ② P-BANC (A-1094, Jean-Luc le 27-11-2026 à 18h53 ; A-1093, A-1095 ; A-1379) : « la méthode entière passe le banc des
#   stratégies simulées, puis les experts et Cowork ». La porte LIT un CONSTAT DATÉ, écrit par le Chat (jamais par un
#   programme qui se l'accorderait) : un fichier JSON par constat, dans ce dossier, nommé
#   CONSTAT_P_BANC_<AAAA-MM-JJ_HHhMM>.json (heure de Paris) ; le plus récent par son nom fait foi, l'ancien reste (R-713).
DOSSIER_DES_CONSTATS_DU_BANC = "gouvernance/constats_p_banc"
NOM_D_UN_CONSTAT_DU_BANC = r"CONSTAT_P_BANC_(\d{4}-\d{2}-\d{2}_\d{2}h\d{2})\.json"
# Les clés d'un constat, toutes obligatoires : `forme` (FORME_DU_CONSTAT_DU_BANC) · `date` (la même que dans le nom) ·
# `conditions` : {condition : entrée}, exactement CONDITIONS_DU_CONSTAT_DU_BANC. Une entrée porte
# CLES_D_UNE_CONDITION_DU_BANC : `remplie` (vrai ou faux de JSON, rien d'autre) · `source` (où se lit la preuve : un
# fichier du dépôt et son commit, un passage GitHub, un RELU de Cowork…) · `par` (qui l'atteste). Une condition n'est
# REMPLIE que si `remplie` vaut vrai ET que `source` et `par` sont des textes non vides.
# FORME v2 (10-12-2026, A-1381, décision de Jean-Luc à 19h05 : « passer le banc » veut dire que la borne HAUTE à 95 %
# (Wilson, z = 1,96) du taux de stratégies sans talent validées vaut AU PLUS 5 %, mesurée sur le banc ordinaire ET sur
# le banc des tricheurs, au réglage en service ; le vrai chiffre est toujours affiché ; depuis A-1481 du 16-12-2026 :
# le « banc ordinaire » est DEUX bancs, B1 ET B2, qui doivent passer tous les deux). La condition « banc », quand
# elle est dite remplie, porte EN PLUS la clé `bancs` : {banc : chiffres}, exactement BANCS_DU_CONSTAT_DU_BANC ; les
# chiffres d'un banc portent CHIFFRES_D_UN_BANC (et, pour un banc qui joue des vraies stratégies, CHIFFRES_DES_VRAIES :
# voir « CE QUE MESURE CHAQUE BANC » plus bas) : `n` (entier ≥ 1 : idées sans talent COMPTÉES selon le dénominateur
# de CE banc, DENOMINATEUR_DU_BANC plus bas — depuis A-1477 du 16-12-2026, TOUTES les idées sans talent essayées pour
# le banc ordinaire (depuis A-1481 : les bancs B1 et B2), les seules ARRIVÉES AU JUGE pour le banc des tricheurs ;
# avant A-1477 : « arrivées au juge »
# pour les deux) · `denominateur` (texte, EXACTEMENT la valeur de DENOMINATEUR_DU_BANC pour ce banc, A-1477) ·
# `validees` (entier, 0 ≤ validees ≤ n : celles qu'elle a validées) · `borne_haute` (nombre, FRACTION : la borne haute
# de Wilson écrite par le Chat, que la porte RECALCULE par `MODULE_JUGEMENT.bornes_de_wilson` et compare à
# TOLERANCE_DE_LA_BORNE_ECRITE près) · `reglage` (texte non vide : le réglage lu, commit ou empreinte ; la porte ne
# vérifie pas qu'il est « en service ») · `vraies_jugees` (entier ≥ 1 : VRAIES stratégies, à talent simulé, arrivées au
# juge sur ce banc) · `vraies_reconnues` (entier, 0 ≤ vraies_reconnues ≤ vraies_jugees : celles qu'il a validées).
# Ces deux derniers ajoutés le 10-12-2026 (superviseur R-759, point 2) pour A-1381 : « Le taux de VRAIES stratégies
# reconnues est affiché SANS seuil : Jean-Luc le juge » — la porte EXIGE leur présence et leur forme, et les AFFICHE ;
# elle ne les compare à AUCUN seuil. Tout chiffre lu doit être FINI (`math.isfinite`) : `json.load` accepte NaN et
# Infinity (superviseur R-759, point 1). La forme reste « v2 » : aucun constat dont la condition « banc » est remplie
# n'existait au 10-12-2026 (les deux constats déposés la disent NON remplie). Un constat v1 ne porte pas ces
# chiffres : il est refusé (forme).
FORME_DU_CONSTAT_DU_BANC = "CONSTAT_P_BANC v2"
CLES_DU_CONSTAT_DU_BANC = ("forme", "date", "conditions")
CONDITIONS_DU_CONSTAT_DU_BANC = ("banc", "experts", "cowork")
CLES_D_UNE_CONDITION_DU_BANC = ("remplie", "source", "par")
# CE QUE MESURE CHAQUE BANC (11-12-2026, défaut PC-4 du RELU PRÉPARATOIRE de Cowork, BLOQUANT selon A-1057) : les deux
# chiffres des VRAIES stratégies ne sont exigés QUE d'un banc qui en JOUE. Le banc des tricheurs
# (programmes/BANC_DES_TRICHEURS.py, A-1379 ③) ne joue QUE des idées sans talent (θ = 0, TALENT_DU_TRICHEUR) : il
# n'a aucune vraie stratégie, il n'écrit aucun de ces deux chiffres, et les exiger de lui laissait la porte fermée
# pour toujours, ou forçait à les inventer ou à les recopier du banc ordinaire (R-708 : un chiffre qui existe ailleurs
# ne se recopie pas ; R-728 : ce qui se calcule ne s'écrit pas à la main). A-1381 dit « le taux de VRAIES stratégies
# reconnues est affiché SANS seuil » : ce taux n'est donc pas une condition de la porte, il ne peut pas en devenir une
# pour un banc qui n'en a pas. Règle, par propriété : un banc de BANCS_QUI_JOUENT_DES_VRAIES porte les chiffres
# communs ET CHIFFRES_DES_VRAIES ; tout autre banc porte les chiffres communs et AUCUN chiffre de CHIFFRES_DES_VRAIES —
# un tel chiffre sur un banc qui ne joue aucune vraie stratégie est refusé, parce qu'il ne peut être qu'inventé ou
# recopié. Les bancs B1 et B2 (programmes/BANC_DES_STRATEGIES_SIMULEES.py) jouent tous les deux des idées à talent
# simulé : B1 tire ses talents dans TALENTS (0 ; 0 ; 0,10 ; 0,20 ; 0,40), B2 dans TALENTS_B2 (0 ; 0 ; 0,20 ; 0,40 ;
# 0,60) — lu dans le code du banc le 16-12-2026 ; tous deux sont donc dans BANCS_QUI_JOUENT_DES_VRAIES.
# LES DEUX BANCS DE STRATÉGIES SIMULÉES, B1 ET B2, DOIVENT PASSER (A-1481, REGISTRE R-517 ⑤). Qui, quand, quels mots :
# décision de Jean-Luc du Mer 16-12-2026 à 13h53, réponse « 1 » à la question du Chat « Je retiens « les deux bancs
# doivent passer » ? », posée après l'avis d'expert. D'où ça vient : défaut PB-1 du RELU de Cowork (commit 2855b563) —
# jusque-là le constat portait UN banc « ordinaire », et rien ne disait lequel : ce fichier l'appelait « banc B2 »,
# alors que l'exemple d'A-1477, l'entrée J-39 du journal, R-517 ⑤ et l'épreuve B12 prenaient B1 ; celui qui écrit le
# constat pouvait donc prendre le banc qui l'arrange (la porte vérifie un mot, pas la provenance des chiffres). Ce qui
# est décidé : le banc « ordinaire » est remplacé par DEUX bancs nommés, exigés ENSEMBLE, chacun compté sur TOUTES les
# idées sans talent essayées, chacun avec ses chiffres par type de marché, chacun avec une borne haute de Wilson à 95 %
# au plus 5 % ; le banc des tricheurs reste tel quel (arrivées au juge). La règle la plus stricte prime : exiger les
# deux supprime le choix. Chiffres du jour (passage GitHub 49736591481) : B1 1/192, borne haute 2,89 % ; B2 0/96,
# borne 3,8 % (réassemblé par Cowork, RELU 2855b563) — les deux passent.
# (Précision du 16-12-2026 : ce chiffre B1 est celui du contrôle 1 « dsr_groupes » ; au calcul EN VIGUEUR
# « dsr_a1239 » (A-1239, décision de Jean-Luc du 03-12-2026 à 21h15), même passage, filtre large 0,5, PBO ≤ 0,3, B1
# donne 0/192, borne haute 1,96 % — c'est le chiffre du constat ; B2 au même réglage : 0/96, borne 3,85 %.)
# PROPRIÉTÉ, pas énumération : la porte boucle
# sur BANCS_DU_CONSTAT_DU_BANC et exige ses clés EXACTEMENT ; ajouter ou retirer un banc se fait ICI seulement.
# Un constat encore écrit avec la clé « ordinaire » est refusé (clés différentes) : aucun constat au dépôt n'a la
# condition « banc » remplie au 16-12-2026 (les deux de gouvernance/constats_p_banc la disent NON remplie), la forme
# reste donc « v2 ».
# D'où viennent les chiffres de chaque banc (affiché par la porte avec la ligne du banc ; la porte ne le vérifie pas) :
# B1 ET B2 SE LISENT TOUS LES DEUX PAR « --assembler », chacun sur SES propres sorties (correction du 16-12-2026,
# défaut d'affichage trouvé par le Chat en préparant le constat). Ce texte disait que B2 venait de « --assembler-b2 » :
# c'est faux pour la porte. `--assembler-b2` rend le tableau du DÉGONFLAGE de B2 (le Sharpe dégonflé en vigueur
# contre le calcul A, A-1239), FIGÉ à la largeur du filtre large 0.1 (programmes/BANC_DES_STRATEGIES_SIMULEES.py,
# LARGEUR_DU_TABLEAU_B2) ; le réglage en service, celui du constat, a un filtre large de 0.5. Les chiffres de B2 à ce
# réglage se lisent dans le tableau de `--assembler` lancé sur les sorties du banc B2 : le détail par largeur, par
# calcul du contrôle 1 et par dérive. Le mode d'assemblage ne distingue donc pas B1 de B2 : ce sont les SORTIES lues
# (une famille de versions par idée pour B1, plusieurs pour B2) qui les distinguent.
PROVENANCE_DES_BANCS = {
    "B1": "programmes/BANC_DES_STRATEGIES_SIMULEES.py --assembler sur les sorties du banc B1 (une famille de versions par idée)",
    "B2": "programmes/BANC_DES_STRATEGIES_SIMULEES.py --assembler sur les sorties du banc B2, au réglage du constat (plusieurs familles par idée)",
    "tricheurs": "programmes/BANC_DES_TRICHEURS.py --assembler (idées sans talent arrivées au juge)",
}
BANCS_DU_CONSTAT_DU_BANC = ("B1", "B2", "tricheurs")
BANCS_QUI_JOUENT_DES_VRAIES = ("B1", "B2")
CHIFFRES_D_UN_BANC = ("n", "validees", "borne_haute", "reglage", "denominateur")
CHIFFRES_DES_VRAIES = ("vraies_jugees", "vraies_reconnues")
# LE DÉNOMINATEUR DE CHAQUE BANC — SUR QUOI SE COMPTE LE TAUX DE FAUSSES VALIDATIONS (A-1477, REGISTRE R-517 ⑤).
# Qui, quand, quels mots : décision de Jean-Luc du Mer 16-12-2026 à 12h25, réponse « 1 » à la question du Chat « Pour
# le banc ordinaire, quel dénominateur retenir ? », après la recommandation d'expert ; ses mots exigés : « tu mets
# absolument une explication autoportante et complète […] au bons endroits ».
# Ce qui est décidé : le taux de fausses validations du banc ORDINAIRE se calcule sur TOUTES les idées SANS talent
# essayées — les filtres des 70 % PUIS le juge, c'est-à-dire le circuit entier — et non plus sur les seules idées
# arrivées au juge ; le banc des TRICHEURS reste calculé sur les idées ARRIVÉES AU JUGE, parce qu'il est fabriqué
# pour atteindre le juge : c'est le juge seul qu'il teste. Deux conditions de Jean-Luc : ① les chiffres du banc
# ordinaire s'affichent PAR TYPE DE MARCHÉ (la dérive annuelle du monde simulé : 0, 0,06, 0,12…), en particulier le
# monde à forte tendance ; ② les tricheurs restent sur les arrivées.
# D'où ça vient : objection B3 de l'expert neuf statisticien (rapport du 16-12-2026) : « Au banc ordinaire B2, 8 idées
# sans talent seulement sont arrivées au juge. Avec 0 validée sur 8, la borne vaut 0,32 : la condition est
# inatteignable. Avec 0 sur 96 idées, elle vaut 0,038. » Le principe était déjà écrit dans A-1381 (R-517 ⑤) : « le
# juge n'est pas la seule protection » — ce que les filtres des 70 % arrêtent protège aussi.
# Exemple réel (banc B1, passage GitHub 49736591481, pointe 5bd0f9cdc, réglage en service : filtre large 0,5, contrôle
# 1 dsr_groupes, PBO ≤ 0,3) : idées sans talent validées, dérive 0 : 0/80 · dérive 0,06 : 0/80 · dérive 0,12 : 1/32 ;
# en tout 1/192, borne haute de Wilson 0,0289 (sous 0,05) ; versions envoyées au juge 2 + 5 + 21 = 28, donc au plus 28
# idées arrivées : 1/28, borne 0,177 (au-dessus). Monde à forte tendance (0,12) : 1/32, borne [0,6 % ; 15,7 %].
# (Précision du 16-12-2026, défaut relevé par le statisticien et l'économètre à la 2e passe des experts : ces
# chiffres B1 sont ceux du contrôle 1 « dsr_groupes », dit ici à tort « en service » ; le calcul EN VIGUEUR du
# contrôle 1 est « dsr_a1239 » (A-1239, décision de Jean-Luc du 03-12-2026 à 21h15 ; `CALCUL_EN_VIGUEUR` de
# `programmes/BANC_DES_STRATEGIES_SIMULEES.py`). Au réglage en service — filtre large 0,5, contrôle 1 dsr_a1239, PBO
# ≤ 0,3, même passage, `tests/donnees_banc_b1/ASSEMBLAGE_B1_49736591481.txt`, bloc « largeur 0.5 · contrôle 1
# dsr_a1239 · PBO ≤ 0.3 (registre) » — B1 donne 0/192 (dérive 0 : 0/80 · 0,06 : 0/80 · 0,12 : 0/32, fourchette
# [0 % ; 10,7 %]), borne haute de Wilson 1,96 % : c'est le chiffre que porte le constat. B2 au même réglage : 0/96,
# borne 3,85 %.)
# Limite : ce choix a été fait APRÈS avoir vu ces chiffres (la bonne pratique est de le fixer avant).
# Comment le remettre en cause : changer UNE valeur ci-dessous (la porte refusera tout constat écrit avec l'ancienne) ;
# simplifier : un seul dénominateur pour les deux bancs ; automatiser : faire écrire le constat par le banc lui-même.
# La porte (`PORTES_DU_PREMIER_VERDICT._raison_contre_les_chiffres`) REFUSE un banc dont le chiffre `denominateur`
# manque ou diffère de cette table : un constat compté sur l'autre dénominateur ne peut pas ouvrir la porte.
# Depuis A-1481 (16-12-2026, 13h53) : le « banc ordinaire » d'A-1477 est devenu DEUX bancs, B1 et B2, comptés tous
# les deux sur toutes les idées sans talent essayées.
DENOMINATEUR_DU_BANC = {"B1": "toutes_les_idees_sans_talent", "B2": "toutes_les_idees_sans_talent",
                        "tricheurs": "arrivees_au_juge"}
# Le sens en clair de chaque dénominateur, affiché par `PORTES_DU_PREMIER_VERDICT.chiffres_du_banc`.
SENS_DES_DENOMINATEURS = {
    "toutes_les_idees_sans_talent": "sur TOUTES les idées sans talent essayées (filtres des 70 % puis juge : le "
                                    "circuit entier)",
    "arrivees_au_juge": "sur les seules idées sans talent ARRIVÉES AU JUGE (le juge seul)",
}
# LES CHIFFRES PAR TYPE DE MARCHÉ (condition ① d'A-1477) : un banc de BANCS_CHIFFRES_PAR_DERIVE porte EN PLUS le
# chiffre CHIFFRE_PAR_DERIVE : {dérive annuelle en texte (« 0 », « 0.06 », « 0.12 ») : {"n": entier ≥ 1, "validees":
# entier, 0 ≤ validees ≤ n}}, au moins une dérive ; la SOMME des n égale le `n` du banc et la somme des validées son
# `validees` (le détail recompose le total, sinon l'un des deux est faux). Les chiffres par dérive sont AFFICHÉS avec
# leur borne haute de Wilson, SANS seuil : le seuil 0,05 porte sur le total (A-1381) ; Jean-Luc juge le détail, en
# particulier le monde à forte tendance (1/32, borne 15,7 % dans l'exemple réel ci-dessus). Un autre banc PEUT porter
# ce chiffre (il est alors vérifié de la même façon) mais n'y est pas tenu : la condition ① d'A-1477 vise le banc
# ordinaire. Le banc des tricheurs découpe pourtant déjà ses arrivées par dérive (assemblage réel 48680599922 :
# dérive 0 : 0/36, dérive 0,06 : 0/140, réunis 0/176) ; l'exiger de lui aussi serait un simple ajout à ce tuple.
# Depuis A-1481 : B1 ET B2 (la condition ① d'A-1477 visait « le banc ordinaire », qui est devenu ces deux bancs).
BANCS_CHIFFRES_PAR_DERIVE = ("B1", "B2")
CHIFFRE_PAR_DERIVE = "par_derive"
# LES COMPTES QUE LA GARDE DES BANCS IDENTIQUES COMPARE (réparation du 16-12-2026, avis du superviseur R-759 sur
# PB-7, point ③ : « déclarer une fois la liste des comptes »). La garde (`PORTES_DU_PREMIER_VERDICT.
# _refus_des_chiffres_du_banc`, traitement ⑥) refuse deux bancs qui jouent des vraies stratégies (B1, B2) dont TOUS
# ces comptes sont égaux : deux mesures distinctes ne donnent pas les mêmes comptes, l'un est recopié de l'autre
# (A-1481, décision de Jean-Luc du 16-12-2026 à 13h53 : les deux bancs doivent passer, chacun par SA mesure).
# Ce qui y figure : les MESURES — n (idées sans talent essayées), validees (celles que le circuit a validées à tort),
# vraies_jugees et vraies_reconnues (vraies stratégies jugées, reconnues), et le détail par dérive (CHIFFRE_PAR_DERIVE,
# comparé dérive par dérive en NOMBRES : « 0.06 » et « 0.060 » sont la même dérive — deux clés de même valeur dans un
# même banc sont refusées au test d'entrée). Ce qui n'y figure JAMAIS : borne_haute (elle se recalcule depuis n et
# validees ; la comparer laissait passer une copie à la borne retouchée dans la tolérance, 0.02891 au lieu de 0.0289,
# défaut PB-7 du RELU de Cowork 6f407f898), reglage et denominateur (des textes, qui se réécrivent sans rien mesurer).
# Ajouter un chiffre ici : il est comparé ; en retirer un : une copie qui ne diffère que par lui est refusée à tort
# (épreuve B13 l, m). Limite : une copie dont UN compte est retouché passe encore — la vraie preuve serait la
# provenance de chaque banc (lien vers le rapport de son passage), question ouverte pour Jean-Luc (BACKLOG A-1484).
COMPTES_COMPARES_ENTRE_BANCS = ("n", "validees", "vraies_jugees", "vraies_reconnues", CHIFFRE_PAR_DERIVE)
# A-1381 : la borne haute à 95 % au plus 5 % — z = 1,96, seuil 0,05 (une FRACTION, pas 5 pourcents). En clair :
# sur 100 stratégies sans talent, le juge en laisse passer 5 au plus, preuve à l'appui. Avec 0 validée sur n, la borne
# vaut 3,84 ÷ (n + 3,84) : il faut n ≥ 73. Pourquoi 5 % et non 1 % (A-1381) : norme statistique pour juger une
# méthode ; le juge n'est pas la seule protection (au banc B2, 8 idées sans talent sur 96 arrivent au juge) ; au
# seuil 1 %, il faudrait 381 stratégies. Le vrai chiffre est toujours affiché. Règle : REGISTRE R-517 ⑤.
# Depuis A-1477 (16-12-2026), « n » se compte selon DENOMINATEUR_DU_BANC : pour le banc ordinaire, TOUTES les idées
# sans talent essayées (c'est la phrase ci-dessus, « 8 sur 96 arrivent au juge », qui rendait le seuil inatteignable
# sur les seules arrivées : 0 sur 8 donne une borne de 0,32).
Z_DU_BANC = 1.96
SEUIL_DE_LA_BORNE_DU_BANC = 0.05
# L'écart toléré entre la borne écrite au constat et la borne recalculée (FRACTION) : un arrondi à quatre décimales
# (0,0385 pour 0,03848) passe, une borne d'un autre calcul ne passe pas.
TOLERANCE_DE_LA_BORNE_ECRITE = 0.00005
# Le début de chaque raison rendue par ces portes (« premier verdict refusé : <identifiant de la ligne> — <raison> ») :
# les épreuves qui lisent les raisons de la porte les reconnaissent par lui.
PREFIXE_DES_PORTES_DU_PREMIER_VERDICT = "premier verdict refusé : "
# Le séparateur des raisons que le juge met bout à bout dans UNE case de ses raisons (« grille » : les lignes non
# branchées, puis les raisons des portes du premier verdict) ; tout lecteur de cette case la découpe par lui. Une
# raison qui le CONTIENT est coupée en deux à la lecture : le 11-12-2026, le refus d'E5-K-CALIBRAGE-VERT
# (« … (HEAD 5bcd50181f4e ; 0 passage(s) de ce code au dépôt, … ») a fait rougir E5G de la répétition générale
# (passage 48658236985). JUGER_UNE_FICHE._refus_de_la_grille le remplace donc par « · » UNE fois, dans CHAQUE raison
# qu'il rend (grille, reçu, portes, exceptions) — et non plus chez un seul producteur (superviseur R-759 du
# 11-12-2026, « RUSTINE, À REPRENDRE » sur aa443b42e).
SEPARATEUR_DES_RAISONS_DU_JUGE = " ; "
# FORME v2 (lot M1FUS13, 03-12-2026, superviseur R-759 de fusion12, exigences E2 à E4 et « simplifier » §1.4) : le reçu
# est LIÉ LIGNE PAR LIGNE, et non plus aux octets de toute la grille — retoucher le constat d'une ligne n'invalide plus
# les autres. Les clés du reçu, toutes obligatoires. `forme` : FORME_DU_RECU · `fabrique_le` : date et heure de Paris ·
# `portee` : « TOUTES » ou la liste des identifiants éprouvés · `prouveur` : sha256 des octets du prouveur (changer la
# méthode invalide tout) · `depot` : {controle, avant, apres} — le contrôle de propreté du dépôt
# avant et après le passage (« git status » ou « inventaire ») · `origine` : {passage, pointe} — GITHUB_RUN_ID et
# POINTE_JOUEE lus dans l'environnement du passage, vides hors du circuit GitHub · `lignes` : {identifiant : entrée} ·
# `sceau` : sha256 du JSON canonique (clés triées, ensure_ascii) du reçu privé de `sceau`.
# FORME v3 (A-1230, 03-12-2026) : la clé `carrefour` est RETIRÉE avec le seuil de carrefour (superviseur R-759 de
# fusion13, §1 : le seuil dépendait du nombre de lignes non branchées et du libellé des étapes) ; l'empreinte d'une
# ligne couvre sa phrase de la loi et ses seuils (N14).
CLES_DU_RECU = ("forme", "fabrique_le", "portee", "prouveur", "depot", "origine", "lignes", "sceau")
FORME_DU_RECU = "RECU_DES_LIGNES_BRANCHEES v3"
# Les clés d'une entrée de `lignes`. `etat`, `fonction`, `epreuve` : les cases de la ligne, telles quelles ·
# `empreintes_des_fonctions` : {MODULE:fonction : sha256 du texte de sa définition, ou "" si introuvable} ·
# `empreintes_des_epreuves` : {tests/F.py : sha256 des octets} · `empreinte_de_la_ligne` : sha256 de tout cela, plus
# la phrase de la loi et les seuils de la ligne (N14)
# (CONTROLER_LA_GRILLE.empreinte_de_la_ligne, un seul calcul) — c'est elle que la porte et le fichier des relectures du
# sens comparent · `cas` : une entrée par épreuve {epreuve, code_sans, atteintes_sans, seules : {fonction : {code,
# atteinte}}, mordent_seules, mord, pourquoi} · `verdict` : un mot de VERDICTS_DU_RECU · `raison` : pourquoi,
# en clair · `jamais_atteintes` : les fonctions nommées qu'aucun cas n'atteint au jeu de référence (affiché).
CLES_D_UNE_LIGNE_DU_RECU = ("etat", "fonction", "epreuve", "empreintes_des_fonctions", "empreintes_des_epreuves",
                            "empreinte_de_la_ligne", "cas", "verdict", "raison", "jamais_atteintes")
VERDICTS_DU_RECU = ("PROUVÉE", "REFUSÉE", "NON_ÉPROUVÉE")
# LES DEUX VERROUS DE LA PORTE (lot M1FUS13 ; recommandés par le superviseur R-759 de fusion12, §1 et §7 E2-E3).
# ÉTEINTS PAR DÉFAUT : leur activation attend l'accord de Jean-Luc (question J1 : « la preuve par programme ne prouve que
# la DÉPENDANCE ; l'ouverture exige en plus une relecture du sens par Cowork, et un reçu fabriqué par GitHub seul »).
# CE RÉGLAGE, ÉCRIT EN CLAIR, EST LE SEUL INTERRUPTEUR : passer une valeur à True l'allume, au prochain dépôt, visible
# dans le diff. Aucune variable d'environnement ne l'allume ni ne l'éteint.
#  « RECU_DU_CIRCUIT » (verrou ①) : la porte refuse un reçu qui ne vient pas du circuit des épreuves longues. Preuve
#    retenue (la plus simple qui tienne avec ce qui existe, A-1120) : le reçu porte `origine` = {passage : GITHUB_RUN_ID,
#    pointe : POINTE_JOUEE} ; sous tests/resultats/epreuves_longues/<passage>/<CODE_DU_PROUVEUR_AU_CIRCUIT>/, rangé par
#    tests/outils/rapatrier_les_epreuves_longues.py, RESULTAT.json nomme le prouveur et la même pointe, et SORTIE.txt
#    (la sortie capturée par le joueur du circuit) contient le sceau du reçu. Contournable volontairement (écrire ces
#    fichiers à la main), plus par inadvertance : un prouveur lancé sur la machine du Chat n'a pas de passage.
#  « RELECTURE_DU_SENS » (verrou ②) : la porte exige, pour chaque ligne BRANCHÉE de sa portée, une ligne de
#    RELECTURES_DU_SENS au verdict SENS_CONFIRMÉ, écrite par un relecteur de RELECTEURS_DU_SENS, à l'empreinte de la
#    ligne du moment ; une ligne SENS_REFUSÉ à cette empreinte ferme la porte.
VERROUS_DE_LA_PORTE = {"RECU_DU_CIRCUIT": False, "RELECTURE_DU_SENS": False}
# Le code de l'épreuve longue qui fait tourner le prouveur au circuit (table `epreuves_longues` de
# tests/LANCEMENT_DES_EPREUVES.json) et le chemin du rangement du rapatrieur.
CODE_DU_PROUVEUR_AU_CIRCUIT = "ProuverLesLignes"
RESULTATS_DES_EPREUVES_LONGUES = "tests/resultats/epreuves_longues"
# Les marques qui encadrent le reçu imprimé par le prouveur (`--imprimer-le-recu`) : c'est par la sortie capturée
# (SORTIE.txt) qu'il revient du circuit au dépôt privé ; `--extraire-le-recu SORTIE.txt` le réécrit à sa place.
MARQUES_DU_RECU_IMPRIME = ("=== RECU DES LIGNES BRANCHEES : DEBUT ===", "=== RECU DES LIGNES BRANCHEES : FIN ===")
# LE FICHIER DES RELECTURES DU SENS (verrou ②, lot M1FUS13). ÉCRIT PAR COWORK SEUL (le relecteur, rôle séparé de
# l'auteur de la grille), une ligne par relecture : « ce cas prouve-t-il CETTE phrase de la loi ? la fonction nommée
# porte-t-elle le critère ? ». Lu par CONTROLER_LA_GRILLE.motifs_du_recu quand le verrou ② est allumé. Séparateur « ; ».
# `identifiant` : la ligne de la grille · `empreinte_de_la_ligne` : celle du reçu au moment de la relecture (une ligne
# changée depuis n'est plus couverte) · `verdict` : un mot de VERDICTS_DU_SENS · `relecteur` : un mot de
# RELECTEURS_DU_SENS · `date` : AAAA-MM-JJ_HHhMM, Paris · `motif` : la raison en clair (obligatoire pour SENS_REFUSÉ).
RELECTURES_DU_SENS = "donnees/RELECTURES_DU_SENS.csv"
NOM_DES_RELECTURES_DU_SENS = RELECTURES_DU_SENS.rsplit("/", 1)[-1]
COLONNES_DES_RELECTURES_DU_SENS = ["identifiant", "empreinte_de_la_ligne", "verdict", "relecteur", "date", "motif"]
VERDICTS_DU_SENS = ("SENS_CONFIRMÉ", "SENS_REFUSÉ")
RELECTEURS_DU_SENS = ("Cowork",)
# Fichier « à venir » : personne ne l'écrit encore (Cowork l'écrira après l'accord J1) ; dès qu'il existe, il est
# confronté par son en-tête (`confronter_les_fichiers_a_venir`).
FICHIERS_A_VENIR[RELECTURES_DU_SENS] = ("COLONNES_DES_RELECTURES_DU_SENS", "ÉCRIT PAR COWORK", "M1FUS13")
# LE PROTOCOLE D'UN CAS — ce que doit savoir faire un fichier d'épreuve dont un cas prouve une ligne BRANCHÉE :
# `python3 -B tests/F.py --un-cas CAS RACINE` joue CE CAS SEUL sur la racine donnée et sort 0 (vert), 1 (rouge ; une
# exception levée dans le cas est un rouge) ou un autre code (le cas n'a pas pu se jouer : cas inconnu, préparation
# tombée). Un fichier qui ne le sait pas faire ne prouve aucune ligne : elle est NON_ÉPROUVÉE, et la porte la refuse.
OPTION_D_UN_CAS = "--un-cas"
# La marque de la neutralisation : la fonction neutralisée écrit sa référence MODULE:fonction dans le fichier que nomme
# la variable d'environnement VARIABLE_DE_LA_TRACE, puis lève une exception de la classe EXCEPTION_DU_PROUVEUR.
EXCEPTION_DU_PROUVEUR = "SabotageDuProuveur"
VARIABLE_DE_LA_TRACE = "PROUVEUR_TRACE"

# La table qui relie un fichier à son contrat — un seul endroit.
CONTRATS_PAR_FICHIER = {
    # la grille unique de R-505 v2 (lot L4, 27-11-2026) : confrontée dès le premier jour
    NOM_DE_LA_GRILLE_R505: GRILLE_R505_V2,
    # la déclaration datée, née avec son seul en-tête le 05-11-2026 (lot C) : confrontée dès le premier jour
    NOM_DES_DECLARATIONS_DATEES: DECLARATION_DATEE,
    # l'étalon des versions, écrit à la main au tour 2 du lot C (05-11-2026) : confronté dès le premier jour
    NOM_DE_L_ETALON_DES_VERSIONS: CAS_D_ETALON,
    "journal_des_reparations.csv": JOURNAL_DES_REPARATIONS,
    "PROVENANCE_DES_FICHIERS.csv": PROVENANCE_DES_FICHIERS,
    "bnains_cac40.csv": COURS_BNAINS,
    "historique_long_repare.csv": COURS_MAITRE,
    "DROITS_BNAINS.csv": DROITS_BNAINS,
    "DETACHEMENTS_OFFICIELS.csv": DETACHEMENTS_OFFICIELS,
    "DIVISIONS_OFFICIELLES.csv": DIVISIONS_OFFICIELLES,
    "DIVISIONS_DES_SOCIETES_SORTIES.csv": DIVISIONS_DES_SOCIETES_SORTIES,
    "BARRES_YAHOO_DEGRADEES.csv": BARRES_YAHOO_DEGRADEES,
    "CAUSES_DES_SEANCES_SANS_COURS.csv": CAUSES_DES_SEANCES_SANS_COURS,
    "BARRES_BNAINS_FAUSSES.csv": BARRES_BNAINS_FAUSSES,
    "COURS_DE_REMPLACEMENT_DES_TROUS.csv": COURS_DE_REMPLACEMENT_DES_TROUS,
    "BARRES_DE_PARIS_RECTIFIEES.csv": BARRES_DE_PARIS_RECTIFIEES,
    "COURS_DE_FRANCFORT.csv": COURS_DE_FRANCFORT,
    "INDICE_CAC40.csv": INDICE_CAC40,
    "NATURE_DES_TROUS.csv": NATURE_DES_TROUS,
    "PASSAGES_DANS_LE_CAC40.csv": PASSAGES_DANS_LE_CAC40,
    "IDENTITES_DES_SOCIETES.csv": IDENTITES_DES_SOCIETES,
    # les avis des banques et leurs trois tables écrites à la main (A-1647, 24-12-2026)
    "AVIS_DES_BANQUES.csv": AVIS_DES_BANQUES,
    "BANQUES_DES_AVIS.csv": BANQUES_DES_AVIS,
    "SOCIETES_DES_AVIS.csv": SOCIETES_DES_AVIS,
    "TITRES_LUS_A_LA_MAIN.csv": TITRES_LUS_A_LA_MAIN,
    "AJUSTEMENTS_DE_YAHOO.csv": AJUSTEMENTS_DE_YAHOO,
    "EVENEMENTS_YAHOO.csv": EVENEMENTS_YAHOO,
    "claude_positions_ouvertes.csv": POSITION,
    "claude_journal_trades.csv": TRADE,
    # écrit par CORRIGER_LES_COMPTES_UN_JETON, lu par la mesure (A-801, 18-11-2026)
    NOM_DES_CORRECTIONS_UN_JETON: CORRECTION_UN_JETON,
    "BAREME_FRAIS.csv": BAREME_FRAIS,
    "VALEURS_TTF.csv": VALEURS_TTF,
    "historique_mesures.csv": MESURE,
    "cours_maitre.csv": COURS_MAITRE,
    "cac40_ohlcv.csv": COURS_NOUVEAUX,
    "claude_cours_nouveaux.csv": COURS_NOUVEAUX,
    NOM_DU_REGISTRE_DES_STRATEGIES: STRATEGIE,
    # le catalogue des idées en tableau (lot L8, 20-12-2026) : confronté dès le premier jour
    NOM_DU_CATALOGUE_DES_IDEES: CATALOGUE_DES_IDEES_COLONNES,
    LISTE_DES_SOURCES.rsplit("/", 1)[-1]: SOURCES_COLONNES,
    "claude_journal_lectures.csv": LECTURE,
    "SOCLE.csv": SOCLE,
    "historique_consensus.csv": CONSENSUS,
    "CALENDRIER_EURONEXT.csv": CALENDRIER,
    "signaux_du_jour.json": SIGNAL,
}


# LES ÉTATS DE VIE QUE LE CIRCUIT DU SOIR SUIT (étape E8 du planning, plan V7 bloc 9, BACKLOG A-644 ; R-513 ①, loi
# préparée par le Chat sous la délégation de Jean-Luc du 01-11-2026, non figée : « Lire l'état d'une fiche dans la seule
# colonne `etat_vie` »). Ce sont les deux états de la station EN VIE que la table de R-513 affiche « ⭐ VIVANTE » :
# `QA` (l'épreuve du vivant) et `PRODUCTION` (jouable en vrai). `SUSPENDUE`, aussi à la station EN VIE, n'y est PAS :
# la même table ne lui donne aucun affichage « VIVANTE », et le soir ne la suivait donc pas avant le 18-11-2026. Jusqu'au
# 18-11-2026, le détecteur et le teneur des positions lisaient chacun, par une copie du même critère, la colonne
# d'affichage `statut` (« contient VIVANTE ») ; mesuré le 18-11-2026 sur la dernière ligne des 68 fiches : les deux
# critères désignent les mêmes fiches (C5E10-QA-V1 et C5E10-OBS-V1), le changement ne change donc rien ce soir-là.
ETATS_SUIVIS_PAR_LE_SOIR = ("QA", "PRODUCTION")
# L'ÉTAT D'UNE VERSION DE MOULINETTE (20-11-2026) : une version se joue AU LABORATOIRE (JOUER_LES_VERSIONS, le tri, le
# juge), jamais au soir ; `refus_des_versions` de JOUER la passe donc au contrat sous cet état, pour que les contrôles du
# soir (« sans stop », « aucune », `lecture_du_soir`) ne refusent pas une version d'une fiche suivie par le soir. Mesuré le
# 20-11-2026 sans lui : 245 refus faux sur 3 675 versions de C5E10-QA-V1 (toutes celles à « sans stop », que PREPARER ⓪
# propose). Le même mot est écrit À PART par programmes/ENCHAINER_LA_MOULINETTE.py (ligne de version au registre) et par
# PREPARER_LA_MOULINETTE_D_ESSAI.ETAT_DE_LA_FICHE_D_ESSAI : trois écritures (R-708), à réunir (BACKLOG, à consigner).
ETAT_D_UNE_VERSION_DE_MOULINETTE = "LABO"


def suivie_par_le_soir(fiche):
    """Dit si le circuit du soir doit suivre une fiche : son état de vie le demande, et elle déclare ses valeurs.

    ① RÔLE — LE critère « cette fiche est une stratégie décidée, que le soir fait tourner », une fois pour le détecteur
      des signaux et pour le teneur des positions. Il ne juge pas la fiche : la garde du soir (`fiche_suivie` du juge)
      dit ensuite si elle est jouable, et la met à part avec son motif sinon.
    ② CONTEXTE D'APPEL — `fiches_du_soir` de programmes/DETECTER_LES_SIGNAUX_GITHUB.py ; `tenir_pour_de_vrai` de
      programmes/TENIR_LES_POSITIONS.py ; les épreuves du soir.
    ③ ENTRÉE — `fiche` : une ligne du registre des stratégies, la DERNIÈRE de son identifiant (n°83, `fiches_du_registre`).
    ④ CONDITIONS D'ENTRÉE — Aucune : une case absente vaut vide.
    ⑤ SORTIE — UNE valeur : vrai si `etat_vie`, sans blancs de bord et en majuscules, est dans ETATS_SUIVIS_PAR_LE_SOIR
      et si `univers` n'est pas vide. Exemple réel : C5E10-QA-V1 (`etat_vie` « QA », univers « EN,BVI,FGR,RNO,URW,VIE »)
      → vrai ; IND-001-RETEST (`LABO`) → faux.
      [rend: 1]
    ⑥ TRAITEMENT — Lire `etat_vie` et `univers`, comparer.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Jean-Luc décide, et sa décision s'écrit dans l'état de la fiche (plan V7, bloc 5m ⑥ : « son état passe à
      celui que la règle prévoit ; le circuit du soir applique alors la durée et les réglages de cette fiche ») ; R-513 :
      l'état se lit à un seul endroit, `statut` n'est qu'un affichage. Le critère était écrit deux fois (détecteur,
      teneur) : deux écritures d'une même chose divergent toujours (R-708).
    ⑨ CE QUI CLOCHE — Une fiche à `statut` « ⭐ VIVANTE » mais `etat_vie` hors de ces deux états n'est plus suivie, sans
      un mot ici : c'est la fiche « à deux stations » que `tests/EPREUVE_UNE_STATION_PAR_FICHE_Mer_04-11-2026.py` fait
      rougir (R-513 ③), pas ce critère.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    etat = (fiche.get("etat_vie") or "").strip().upper()
    return etat in ETATS_SUIVIS_PAR_LE_SOIR and bool((fiche.get("univers") or "").strip())


# ══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
# LE CONTRAT DE STRATÉGIE (BACKLOG A-923, décision de Jean-Luc du 19-11-2026 à 19h09, réponse « 1 » : « contrat de
# stratégie + épreuve par propriétés de toute la chaîne » ; A-925, 19-11-2026 à 19h23, réponse « 1 » : écrire le contrat
# maintenant, étape 1 de l'étude ETUDE_CONTRAT_ET_PROPRIETES du 19-11-2026, 19h14). CE QU'UNE FICHE DOIT PORTER POUR
# ENTRER DANS LA CHAÎNE, en un seul endroit. Chaque case NOMME le contrôle qui existe déjà (« programme:fonction »,
# comme LECTEURS_DE_LA_FICHE_POUR_LE_SOIR) : `manques_du_contrat` APPELLE ces contrôles, il ne les recopie pas (R-708 :
# deux écritures d'une même chose divergent toujours). Trois ajouts seulement, mesurés comme trous par l'étude : T1
# (l'univers connu du référentiel ET de donnees/VALEURS_TTF.csv pour chaque année taxée de la période), T2 (une période mal
# formée ne cache plus les autres manques), T3 (un seuil au-delà de la borne donne un AVIS). Les cases d'identité et
# de résultats écrites par le juge (A-788) ne sont PAS des cases d'entrée. Simulation uniquement.
# ══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
CONTRAT_DE_STRATEGIE = (
    {"case": "id", "type": "texte", "admis": "non vide ; la DERNIÈRE ligne d'un identifiant fait foi au registre",
     "source": "décision n°83 (01-11-2026) ; CONTRATS_DES_FICHIERS:fiches_des_lignes",
     "controle": "CONTRATS_DES_FICHIERS:manques_du_contrat"},
    {"case": "indicateurs", "type": "texte libre", "admis": "non vide",
     "source": "JUGE_DES_STRATEGIES:CHAMPS_OBLIGATOIRES ; A-541 (complément du 07-10-2026)",
     "controle": "JUGE_DES_STRATEGIES:porte_0"},
    {"case": "univers", "type": "mnémoniques séparés par « , »",
     "admis": "non vide ; chaque mnémonique au référentiel des valeurs ET chiffrable à l'achat (donnees/VALEURS_TTF.csv) "
              "à chaque date de la période où une ligne de taxe du barème des verdicts s'applique",
     "source": "JUGE_DES_STRATEGIES:CHAMPS_OBLIGATOIRES ; JUGE_DES_STRATEGIES:fiche_suivie (référentiel, au soir) ; "
               "MODULE_POSITIONS:valeur_taxee (A-550) ; étude A-923, trou T1",
     "controle": "JUGE_DES_STRATEGIES:porte_0 + JUGE_DES_STRATEGIES:mnemoniques_absents_du_referentiel + "
                 "MODULE_POSITIONS:cout_d_un_ordre (barème des verdicts)"},
    {"case": "tp", "type": "pourcent écrit, ou une vente sur signal « clôture > MM5 », ou « sans objectif »",
     "admis": "fraction finie > 0, sans signe moins, au-dessus des frais (A8) ; AUCUNE borne haute (A-1149, A-1150) ; ou "
              "« clôture > MMn », « clôture < MMn » (A-1659) ou « clôture = plus haut de n », n ≥ 2, ou « RSI2 > s », s de 1 à 99 (vente après la "
              "première clôture qui donne le signal, COMMUN:lire_vente_sur_signal, A-645), admise au laboratoire, refusée au soir ; ou « sans objectif » (A-1666, "
              "27-12-2026), admis et refusé de même, s'il reste un stop ou une durée pour vendre (A2)",
     "source": "JUGE_DES_STRATEGIES:seuil_de_la_fiche ; A-547, A-548 ; A-1150",
     "controle": "JUGE_DES_STRATEGIES:porte_0 (seuil_de_la_fiche_ou_aucun)"},
    {"case": "sl", "type": "pourcent écrit, ou « sans stop »",
     "admis": "fraction finie > 0, sans signe plus, au plus 100 % (A5 ; 100 % pile vaut « sans stop ») ; « sans stop » "
              "admis au laboratoire, refusé au soir",
     "source": "JUGE_DES_STRATEGIES:seuil_de_la_fiche_ou_aucun ; A-541 (19-10-2026 20h22) ; A-645 ; A-1150",
     "controle": "JUGE_DES_STRATEGIES:porte_0 ; JUGE_DES_STRATEGIES:lecture_du_soir (fiche suivie par le soir)"},
    {"case": "horizon", "type": "« N », « Nj » (N entier > 0, en séances) ou « aucune »",
     "admis": "« aucune » refusé au soir tant que donnees/REGLAGES_DU_SOIR.csv ne dit pas « accepter »",
     "source": "COMMUN:lire_horizon_ou_aucune ; contrat du lot 0 ① (plus haut) ; JUGE_DES_STRATEGIES:soir_accepte_aucune",
     "controle": "JUGE_DES_STRATEGIES:porte_0 ; JUGE_DES_STRATEGIES:lecture_du_soir (fiche suivie par le soir)"},
    {"case": "periode", "type": "« AAAA-MM-JJ -> AAAA-MM-JJ »",
     "admis": "deux dates du calendrier, début ≤ fin ; la fenêtre du regard unique n'est PAS contrôlée ici (À DÉCIDER "
              "par Jean-Luc, relecteur neuf du 19-11-2026, I1)",
     "source": "JUGE_DES_STRATEGIES:porte_0 (obligatoire depuis le 29-08-2026)",
     "controle": "JUGE_DES_STRATEGIES:porte_0 (bornes_de_la_periode)"},
    {"case": "module_signal", "type": "chemin relatif à la racine",
     "admis": "finit par .py, sans « .. », ni absolu ; le fichier existe et se DÉCLARE module de signal",
     "source": "JUGE_DES_STRATEGIES:manques_du_signal ; JUGE_DES_STRATEGIES:declaration_de_signal ; A-542",
     "controle": "JUGE_DES_STRATEGIES:porte_0 + JUGE_DES_STRATEGIES:signal_de_la_fiche"},
    {"case": "fonction_signal", "type": "nom Python", "admis": "la fonction existe dans le module et s'appelle",
     "source": "JUGE_DES_STRATEGIES:manques_du_signal ; JUGE_DES_STRATEGIES:signal_de_la_fiche ; A-542",
     "controle": "JUGE_DES_STRATEGIES:porte_0 + JUGE_DES_STRATEGIES:signal_de_la_fiche"},
    {"case": "reglages_signal", "type": "vide, ou objet JSON {\"nom\": valeur}",
     "admis": "clés = noms Python, acceptées par la signature de la fonction (facultative mais contrôlée)",
     "source": "JUGE_DES_STRATEGIES:signal_de_la_fiche (inspect.signature(...).bind) ; A-542",
     "controle": "JUGE_DES_STRATEGIES:porte_0 + JUGE_DES_STRATEGIES:signal_de_la_fiche"},
    {"case": "entree", "type": "texte", "admis": "OPEN_J+1, Open J+1, DÉFAUT (liste fermée) ; ou, depuis le 27-12-2026 (A-1666), « prix fixé N % sous la clôture » "
              "(N de plus de 0 à moins de 100, COMMUN:lire_achat_a_prix_fixe) : ordre valable la seule séance qui suit le signal, admis "
              "au laboratoire avec « sans stop », et « sans objectif » ou une vente sur signal ; refusé au soir",
     "source": "JUGE_DES_STRATEGIES:manques_du_jeu, moment_d_achat, ENTREES_JOUABLES ; R-601 ; A-1666",
     "controle": "JUGE_DES_STRATEGIES:porte_0 (manques_du_jeu)"},
    {"case": "donnees_demandees", "type": "liste séparée par « , », « ; » ou « + »", "admis": "« cours » ; « cours de toutes les valeurs » depuis le 22-12-2026 (C-35) ; « avis des banques », avec la précédente, depuis le 24-12-2026 (A-1647)",
     "source": "JUGE_DES_STRATEGIES:manques_du_jeu, DONNEES_FOURNIES",
     "controle": "JUGE_DES_STRATEGIES:porte_0 (manques_du_jeu)"},
    {"case": "etat_vie", "type": "mot",
     "admis": "QA ou PRODUCTION → suivie par le soir (contrôles du soir en plus) ; liste fermée À DÉCIDER (avis)",
     "source": "CONTRATS_DES_FICHIERS:suivie_par_le_soir, ETATS_SUIVIS_PAR_LE_SOIR ; R-513 ① ; étude A-923, trou T5",
     "controle": "CONTRATS_DES_FICHIERS:avis_du_contrat"},
)
CASES_DU_CONTRAT = tuple(c["case"] for c in CONTRAT_DE_STRATEGIE)

# LA BORNE HAUTE DES SEUILS EST DÉCIDÉE (02-12-2026 à 13h29, BACKLOG A-1150, Jean-Luc : « 1 », à « Aucune borne haute
# pour l'objectif ; le stop limité à 100 % ») : plus d'avis sur la grandeur d'un seuil ; un stop au-delà de 100 % est
# REFUSÉ par le critère A5 (CRITERES_IMPOSSIBLES, plus bas), un objectif n'a aucune borne haute. Avant, un seuil au-delà
# de COMMUN.POURCENT_MAXIMUM (50 %, la borne de la GRILLE de voisinage, jamais décidée pour la fiche) donnait un avis.
# À DÉCIDER PAR JEAN-LUC (étude A-923, trou T5 ; A-769) — le contrat NE TRANCHE PAS : la liste fermée des états de vie.
# None : l'avis ne se donne que sur une case vide. Candidate connue : les six états d'A-194 que le radar écrit
# (programmes/audit_ecosysteme.py, ETATS_OFFICIELS) — non recopiés ici (R-708).
ETATS_DE_VIE_ADMIS = None

# ══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
# LES STRATÉGIES IMPOSSIBLES (BACKLOG A-1148, A-1149, A-1150 ; typologie v2 du 02-12-2026). EN UNE PHRASE : une fiche
# n'est SORTIE du circuit que si elle est IMPOSSIBLE — sans sens physique ou arithmétique ; tout réglage VOULU par une
# décision de Jean-Luc (« sans stop », A-541 ; horizon « aucune », A-645 ; objectif très haut, A-1149 ; vente sur signal,
# A-645 ; « sans objectif », A-1666) est TRAITÉ, jamais sorti ici. Décision de Jean-Luc du 02-12-2026 à 13h13 (A-1148) : « il faut bien sûr que le
# circuit détecte qu'il y a un problème et sorte proprement ces stratégies qui sont délirantes ». Les huit critères
# vivent ICI, une fois (R-708 : deux écritures d'une même chose divergent toujours) ; `criteres_impossibles` les mesure,
# `manques_du_contrat` les rend avec leur numéro, et chaque maillon qui refuse écrit la fiche au fichier des mises à part
# (FICHES_MISES_A_PART) puis CONTINUE avec les autres.
# Le numéro voyage dans le texte du refus sous la forme « — critère A<n> : <raison> » (MARQUE_DU_CRITERE) :
# `critere_d_un_refus` le relit. Un refus du contrat qui n'est pas un de ces huit cas (univers hors référentiel, moment
# d'achat non jouable, « sans stop » au soir…) garde son motif, sans numéro : critère CRITERE_HORS_TYPOLOGIE.
# ══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
CRITERES_IMPOSSIBLES = (
    {"numero": "A1", "raison": "case vide ou illisible (id, univers, période, module ou fonction du signal) : il n'y a "
                               "rien à calculer"},
    {"numero": "A2", "raison": "aucune façon de sortir (ni objectif, ni stop, ni durée) : la position ne se fermerait "
                               "jamais"},
    {"numero": "A3", "raison": "objectif nul, négatif ou écrit avec « − » pour une stratégie qui achète : on vendrait à "
                               "perte par construction (A-547, A-548, A-1148)"},
    {"numero": "A4", "raison": "stop nul, négatif ou écrit avec « + » : un stop au-dessus du prix d'achat n'est pas un "
                               "stop de perte (A-547, A-548)"},
    {"numero": "A5", "raison": "stop au-delà de 100 % : une baisse de plus de 100 % n'existe pas (A-1149, A-1150) ; "
                               "100 % pile vaut « sans stop » et n'est pas refusé"},
    {"numero": "A6", "raison": "horizon nul ou négatif : on vendrait avant d'avoir acheté"},
    {"numero": "A7", "raison": "période dont le début suit la fin, ou date hors du calendrier : aucune séance à jouer"},
    {"numero": "A8", "raison": "objectif sous les frais : le point mort dépasse 100 %, on perd même en gagnant à chaque "
                               "fois (E1-D2)"},
)
RAISON_DU_CRITERE = {c["numero"]: c["raison"] for c in CRITERES_IMPOSSIBLES}
MARQUE_DU_CRITERE = " — critère %s : %s"
CRITERE_HORS_TYPOLOGIE = "contrat (hors A1-A8)"
# Les critères qui sont des contrôles NEUFS (aucun autre contrôle du contrat ne les voit) : eux seuls ajoutent un refus ;
# les autres (A1, A2, A3, A4, A6, A7) nomment un refus que la porte 0 ou le contrôle de l'id rend déjà.
CRITERES_QUI_AJOUTENT_UN_REFUS = ("A5", "A8")
# Les cases que A1 contrôle, telles que la typologie v2 les nomme (« id, univers, période, module ou fonction du
# signal ») ; une autre case vide (tp, sl, horizon…) reste un refus du contrat sans numéro — c'est A2 qui juge
# l'absence de TOUTE sortie.
CASES_DU_CRITERE_A1 = ("id", "univers", "periode", "module_signal", "fonction_signal")

# LE FICHIER DES MISES À PART (A-1148 ; principe du versement partiel tranché par Jean-Luc le 30-10-2026 à 13h55, A-638 :
# la ligne fautive est mise à part et nommée, les autres passent). Chaque maillon du soir et de la chaîne ⓪→④ y AJOUTE
# une ligne par fiche qu'il refuse ou qui plante chez lui, puis continue. Jamais réécrit : on ajoute. Sous la racine où
# le maillon tourne (le dépôt le soir, la copie de la chaîne pour la moulinette).
FICHES_MISES_A_PART = "rapports/FICHES_MISES_A_PART.csv"
FICHE_MISE_A_PART = ["id", "critere", "raison", "maillon", "heure_paris"]
# Le RÉSULTAT « aucune opération » n'est pas un critère d'impossibilité (A-208 : « 0 opération SILENCIEUSEMENT » était
# le défaut ; il faut le dire) : il s'écrit au même fichier sous ce nom, pour que TRIER et Jean-Luc le voient (E1-D5).
RESULTAT_AUCUNE_OPERATION = "aucune opération (résultat, pas une panne)"
# Le code de sortie de JOUER_LES_VERSIONS pour ce résultat nommé (ni 0 : rien n'est joué ni écrit ; ni 1 : ce n'est pas un
# refus ; ni 2 : le contrôle a tourné). ENCHAINER_LA_MOULINETTE le rend tel quel et le dit.
CODE_RESULTAT_AUCUNE_OPERATION = 4

# Les contrôles qui touchent au SIGNAL et au SOIR rendent des motifs qui ne nomment pas toujours leur case (« le module
# … n'expose pas la fonction … », « sans stop : … ») : ils sont alors attribués au GROUPE de cases que ce contrôle lit.
GROUPE_DU_SIGNAL = ("module_signal", "fonction_signal", "reglages_signal")
GROUPE_DU_SOIR = ("tp", "sl", "horizon")   # et « entree » à prix fixé (A-1666), dont le refus nomme l'achat


class ContratImpossible(RuntimeError):
    """Le contrat n'a pas pu être contrôlé : un fichier ou un programme qu'il lit manque (R-734).

    ① RÔLE — Distinguer « la fiche ne suit pas le contrat » (une liste de refus) de « le contrôle n'a pas tourné ».
    ② CONTEXTE D'APPEL — Levée par `manques_du_contrat` ; rattrapée par `main` de
      programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py (code 2), par `main` de
      programmes/JOUER_LES_VERSIONS.py (code 2, avant le calibrage depuis le 20-11-2026) et par `porte_du_juge` de
      programmes/VERIFIER_LA_CHAINE.py (convertie en `Impossible`, code 2 du juge). Les trois codes 2 sont éprouvés par
      tests/EPREUVES_DU_CONTRAT_DE_STRATEGIE_Jeu_19-11-2026.py (E16, E17, E19) depuis le 20-11-2026.
    ③ ENTRÉE — Le motif, en texte.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune (exception). [rend: 0]
    ⑥ TRAITEMENT — Celui de RuntimeError.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un contrôle qui n'a pas pu tourner rend un code de sortie non nul ; une liste vide rendue
      faute de référentiel serait un « conforme » faux.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — — [sort: non]
    """


_MODULES_DU_CONTRAT = {}
# LE CHEMIN DU RÉFÉRENTIEL, TROUVÉ UNE FOIS PAR RACINE (20-11-2026, M5 du RELU e77edfacf) : `J.trouver` descend tout le
# dépôt (mesuré le 20-11-2026 : 90 % des 6,3 s de 61 appels du contrat) ; JOUER_LES_VERSIONS passe désormais CHAQUE
# version au contrat (2 695 pour C5E10-OBS-V1). Seul le CHEMIN est gardé, RÉSOLU comme sa clé (M2 du RELU 33ee384ae),
# et il est retrouvé s'il n'existe plus ; la table est relue à chaque appel. Même usage que `_MODULES_DU_CONTRAT`, une
# mémoire par processus. Gain re-mesuré le 20-11-2026 : `J.trouver` coûte 0,17 s par appel sur un clone complet (dont
# .git), 0,03 s sur un worktree ; soit environ 7,6 min ou 81 s pour 2 695 versions.
_REFERENTIELS_DU_CONTRAT = {}


def _case_du_motif(motif, cases_du_controle):
    """Rend la case qu'un motif de refus nomme, parmi les cases que lit le contrôle qui l'a rendu, ou leur groupe.

    ① RÔLE — Nommer la case de chaque refus, pour que Jean-Luc corrige toutes les cases en un passage.
    ② CONTEXTE D'APPEL — `manques_du_contrat`, une fois par motif rendu par un contrôle appelé.
    ③ ENTRÉE — `motif` : le texte rendu par le contrôle · `cases_du_controle` : le tuple des cases que ce contrôle lit
      (toutes pour `porte_0`, GROUPE_DU_SIGNAL pour `signal_de_la_fiche`, GROUPE_DU_SOIR pour `lecture_du_soir`).
    ④ CONDITIONS D'ENTRÉE — `motif` est un texte.
    ⑤ SORTIE — UNE valeur : un texte, le nom de la case citée en PREMIER dans le motif (mot entier, parmi
      `cases_du_controle` seulement), sinon les noms de `cases_du_controle` joints par « / ». Exemples réels : « tp illisible : lu '—' »
      → « tp » ; « NON JUGEABLE — moment d'achat non jouable : entree lu 'CLOSE' … » → « entree » ; « … le module
      programmes/x.py n'expose pas la fonction 'f' » → « module_signal/fonction_signal/reglages_signal ».
      [rend: 1]
    ⑥ TRAITEMENT — chercher chaque case comme mot entier (lettres, chiffres, souligné) ; garder la plus à gauche.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Propriété, pas énumération : les contrôles existants commencent leurs motifs par le nom de la case
      (`manques_du_signal`, `seuil_de_la_fiche`, `porte_0`) ; renommer un message ne change pas la règle.
      Le choix est BORNÉ aux cases du contrôle (mandat inversé de l'auteur, 19-11-2026) : un réglage de signal nommé
      « periode » (IND-001-RETEST porte {"periode": 14, …}) cité dans un refus de `signal_de_la_fiche` était attribué à
      la case `periode`, et le contrôle de l'univers par VALEURS_TTF était alors sauté.
    ⑨ CE QUI CLOCHE — Un motif de `porte_0` qui citerait une AUTRE case avant la sienne serait mal attribué ; aucun
      n'est mesuré ainsi le 19-11-2026.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    import re as _re
    trouvees = []
    for c in cases_du_controle:
        m = _re.search(r"(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])" % _re.escape(c), motif)
        if m:
            trouvees.append((m.start(), c))
    return min(trouvees)[1] if trouvees else "/".join(cases_du_controle)


def dates_d_achat_a_controler(debut, fin):
    """Rend les dates où le contrat demande si un achat se chiffre : le début de la période, puis le 1er de chaque mois.

    ① RÔLE — Échantillonner la période d'une fiche pour `manques_du_contrat` : la taxe dépend de l'ANNÉE (liste de
      donnees/VALEURS_TTF.csv) et de la DATE (lignes « ttf » de donnees/BAREME_FRAIS.csv, avec début et fin).
    ② CONTEXTE D'APPEL — `manques_du_contrat`, une fois par fiche dont la période est lisible.
    ③ ENTRÉE — `debut`, `fin` : les bornes rendues par `JUGE_DES_STRATEGIES.bornes_de_la_periode`.
    ④ CONDITIONS D'ENTRÉE — Deux dates « AAAA-MM-JJ » du calendrier, début ≤ fin.
    ⑤ SORTIE — UNE valeur : la liste des dates, croissante, sans doublon, toutes dans [début, fin]. Exemple réel :
      C5-EI-PARAMS (2024-04-29 -> 2026-03-11) → ['2024-04-29', '2024-05-01', …, '2026-03-01'], 24 dates.
      [rend: 1]
    ⑥ TRAITEMENT — le début, puis le 1er de chaque mois qui suit, jusqu'à la fin comprise.
    ⑦ UNITÉ — Des dates AAAA-MM-JJ (jours du calendrier, pas des séances).
    ⑧ POURQUOI — Les lignes de taxe du barème commencent toutes un 1er du mois (01-08-2012, 01-01-2017, 01-04-2025 au
      19-11-2026) : chaque ligne qui touche la période est donc vue au moins une fois, et chaque année où un achat
      paierait la taxe aussi.
    ⑨ CE QUI CLOCHE — Une ligne de taxe qui commencerait et finirait entre deux 1ers du mois, après le début, ne
      serait pas vue. Aucune n'existe au 19-11-2026.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    import datetime as _dt
    d = _dt.date.fromisoformat(debut)
    f = _dt.date.fromisoformat(fin)
    dates = [d]
    m = _dt.date(d.year + (d.month == 12), d.month % 12 + 1, 1)
    while m <= f:
        dates.append(m)
        m = _dt.date(m.year + (m.month == 12), m.month % 12 + 1, 1)
    return [x.isoformat() for x in dates]


def criteres_impossibles(fiche, J=None):
    """Rend les critères d'impossibilité A1 à A7 qu'une fiche touche, chacun avec sa case et ce qui a été lu.

    ① RÔLE — Mesurer, sur la seule fiche, les critères de CRITERES_IMPOSSIBLES qui ne demandent aucun fichier (A8, le
      point mort, demande les frais : `objectif_sous_les_frais`).
    ② CONTEXTE D'APPEL — `manques_du_contrat`, une fois par fiche ; les épreuves du contrat.
    ③ ENTRÉE — `fiche` : un dictionnaire de champs (ligne du registre) · `J` : le module du juge (None : importé).
    ④ CONDITIONS D'ENTRÉE — Aucune : une case absente vaut vide.
    ⑤ SORTIE — UNE valeur : la liste des triplets (numéro, case, ce qui a été lu), dans l'ordre A1 → A7, vide si la fiche
      n'en touche aucun. Exemples : `tp` « -3% » → [("A3", "tp", "tp lu '-3%'")] ; `sl` « -150% » → [("A5", "sl", …)] ;
      `sl` « -100% » → [] (100 % pile vaut « sans stop ») ; C5E10-QA-V1 du registre → [].
      [rend: 1]
    ⑥ TRAITEMENT — A1 : une case de CASES_DU_CRITERE_A1 vide (`J.VIDE`), ou une période qui n'a pas la forme « date ->
      date » · A2 : `tp` vide ou « sans objectif » ET `sl` vide, « sans stop » ou 100 % ET `horizon` vide ou « aucune » · A3 : `tp` écrit avec
      « - », ou lu par `J.pourcent` à zéro, négatif ou non fini · A4 : `sl` (hors « sans stop ») écrit avec « + », ou lu
      à zéro ou non fini · A5 : `sl` lu au-delà de COMMUN.STOP_MAXIMUM_EN_FRACTION · A6 : `horizon` écrit en entier
      (« N » ou « Nj ») nul ou négatif · A7 : période de la bonne forme que `J.bornes_de_la_periode` refuse (date hors
      calendrier, début après la fin).
    ⑦ UNITÉ — Les seuils lus en FRACTIONS (0,04 = 4 %) ; l'horizon en séances.
    ⑧ POURQUOI — A-1148 : une fiche impossible doit être sortie AVEC SA RAISON, sans faire tomber les autres ; la raison
      se lit sur une PROPRIÉTÉ de la fiche, pas sur le texte d'un message (renommer un message ne change pas le critère).
      Les lectures sont celles du juge (`J.pourcent`, `J.bornes_de_la_periode`, `J.VIDE`, R-708).
    ⑨ CE QUI CLOCHE — ① La FORME de la période (A1 contre A7) et la forme entière de l'horizon (A6) sont relues ici par
      un motif : une seconde écriture d'une forme que `bornes_de_la_periode` et `lire_horizon_ou_aucune` portent déjà
      (R-708), parce que ces deux fonctions ne disent pas POURQUOI elles refusent. ② Une vente
      sur signal remplit la case `tp` : A2 ne la touche pas (A-645) ; un `tp` vide est de toute façon refusé.
      ③ Une vente à découvert (C-109) viserait une baisse : A3 la refuserait — décision ouverte, comportement d'avant.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    import math as _math
    import re as _re
    import COMMUN as _COMMUN
    if J is None:
        import JUGE_DES_STRATEGIES as J

    _lu = lambda case: str(fiche.get(case) if fiche.get(case) is not None else "").strip()   # noqa: E731
    _vide = lambda case: _lu(case).lower() in J.VIDE                                          # noqa: E731

    trouves = []
    forme_de_la_periode = _re.match(r"^\d{4}-\d{2}-\d{2}\s*->\s*\d{4}-\d{2}-\d{2}$", _lu("periode"))
    for case in CASES_DU_CRITERE_A1:
        if _vide(case) or (case == "periode" and not forme_de_la_periode):
            trouves.append(("A1", case, "%s lu %r" % (case, _lu(case))))
    sl_texte = _lu("sl")
    sl_sans_stop = _COMMUN.est_le_mot_du_stop_aucun(sl_texte)
    sl_v = None if (sl_sans_stop or _vide("sl")) else J.pourcent(sl_texte)
    h = _COMMUN.lire_horizon_ou_aucune(_lu("horizon"))
    if ((_vide("tp") or _COMMUN.est_le_mot_de_l_objectif_aucun(_lu("tp")))   # « sans objectif » : A-1666, 27-12-2026
            and (_vide("sl") or sl_sans_stop or sl_v == _COMMUN.STOP_MAXIMUM_EN_FRACTION)
            and (_vide("horizon") or h is _COMMUN.HORIZON_AUCUNE)):
        trouves.append(("A2", "tp", "tp %r, sl %r, horizon %r" % (_lu("tp"), sl_texte, _lu("horizon"))))
    if not _vide("tp"):
        tp_v = J.pourcent(_lu("tp"))
        if _lu("tp")[:1] == "-" or (tp_v is not None and not (_math.isfinite(tp_v) and tp_v > 0)):
            trouves.append(("A3", "tp", "tp lu %r" % _lu("tp")))
    if not sl_sans_stop and not _vide("sl"):
        if sl_texte[:1] == "+" or (sl_v is not None and not (_math.isfinite(sl_v) and sl_v > 0)):
            trouves.append(("A4", "sl", "sl lu %r" % sl_texte))
        elif sl_v is not None and sl_v > _COMMUN.STOP_MAXIMUM_EN_FRACTION:
            trouves.append(("A5", "sl", "sl lu %r, soit %g %% de perte" % (sl_texte, round(sl_v * 100, 6))))
    m_h = _re.match(r"^([+-]?\d+)\s*[jJ]?$", _lu("horizon"))
    if m_h and int(m_h.group(1)) <= 0:
        trouves.append(("A6", "horizon", "horizon lu %r" % _lu("horizon")))
    if forme_de_la_periode and J.bornes_de_la_periode(_lu("periode"))[1] is not None:
        trouves.append(("A7", "periode", J.bornes_de_la_periode(_lu("periode"))[1]))
    return trouves


def objectif_sous_les_frais(fiche, codes, dates, mod_pos, mod_jug, bareme, J=None):
    """Rend le motif du critère A8 (objectif sous les frais) si une valeur de l'univers y tombe, sinon None.

    ① RÔLE — Dire si l'objectif de la fiche couvre les frais d'un aller-retour : sinon le point mort dépasse 100 % et la
      stratégie perd même en gagnant à chaque fois (critère A8, E1-D2 : « +0,01 % » → 138,18 %).
    ② CONTEXTE D'APPEL — `manques_du_contrat`, une fois par fiche dont l'univers est connu et la période lisible.
    ③ ENTRÉE — `fiche` · `codes` : les mnémoniques connus de l'univers · `dates` : les dates d'achat où regarder ·
      `mod_pos` : MODULE_POSITIONS chargé · `mod_jug` : MODULE_JUGEMENT chargé · `bareme` : le nom du barème des
      verdicts · `J` : le juge (None : importé).
    ④ CONDITIONS D'ENTRÉE — Les codes sont au référentiel et chiffrables (vérifié avant par `manques_du_contrat`).
    ⑤ SORTIE — UNE valeur : None, ou le texte « point mort impossible … pour <valeur> le <date> ». Exemple : `tp`
      « +0.01% », `sl` « -1.8% », TTE le 2024-04-29 → un texte ; C5E10-QA-V1 (+4 %, −2,5 %) → None.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire `tp` et `sl` par `J.seuil_de_la_fiche_ou_aucun` ; illisible, ou stop au-delà de 100 % (A5) :
      None (un autre critère le dit) ; « sans stop » se compte comme COMMUN.STOP_MAXIMUM_EN_FRACTION (100 %, même effet)
      · ② pour chaque valeur et chaque date : `mod_jug.point_mort_en_fractions`, LA fonction du point mort (R-708) ;
      la PointMortImpossible de sa garde `_impossible` (point mort hors de 0 à 100) donne le motif ; une LookupError (frais non
      chiffrables) est laissée au contrôle de l'univers.
    ⑦ UNITÉ — Seuils en FRACTIONS ; point mort en pourcents.
    ⑧ POURQUOI — A-1148, typologie v2, critère 8 ; refuser à l'ENTRÉE ce que la mesure du soir refusait en levant pour
      toutes les fiches (E1-D2).
    ⑨ CE QUI CLOCHE — ① Seules les dates données sont regardées (`manques_du_contrat` passe le début et la fin de la
      période) : une taxe propre à une date intermédiaire ne serait pas vue. ② Seule MODULE_JUGEMENT.PointMortImpossible est attrapée (02-12-2026) : une autre
      ValueError (barème corrompu) remonte, le contrôle n'a pas tourné.
    ⑩ EFFET — Aucun (le module des positions lit son barème au premier appel).
    ⑪ TERMINAISON — Rend toujours la main, sauf ce que lève `frais_ordre` hors LookupError (barème illisible).
      [sort: non]
    """
    import COMMUN as _COMMUN
    if J is None:
        import JUGE_DES_STRATEGIES as J
    try:
        tp = J.seuil_de_la_fiche_ou_aucun(fiche, "tp")
        sl = J.seuil_de_la_fiche_ou_aucun(fiche, "sl")
    except ValueError:
        return None
    if isinstance(tp, _COMMUN.VenteSurSignal):   # pas d'objectif, donc aucun objectif sous les frais (A-645)
        return None
    if tp is _COMMUN.OBJECTIF_AUCUN:             # de même « sans objectif » (A-1666)
        return None
    if sl is _COMMUN.STOP_AUCUN:
        sl = _COMMUN.STOP_MAXIMUM_EN_FRACTION
    if sl > _COMMUN.STOP_MAXIMUM_EN_FRACTION:
        return None
    for c in codes:
        for d in dates:
            try:
                mod_jug.point_mort_en_fractions(tp, sl, mod_pos, c, d, bareme)
            except LookupError:
                continue
            except mod_jug.PointMortImpossible as e:   # elle seule (une autre ValueError lève : contrôle impossible)
                return "%s — pour %s le %s" % (e, c, d)
    return None


def critere_d_un_refus(texte):
    """Rend le numéro du critère d'impossibilité qu'un refus du contrat porte, sinon CRITERE_HORS_TYPOLOGIE.

    ① RÔLE — Relire le numéro (« A3 ») qu'a posé `manques_du_contrat`, pour l'écrire au fichier des mises à part.
    ② CONTEXTE D'APPEL — `mettre_a_part_les_refus`.
    ③ ENTRÉE — `texte` : un refus « <case> : <motif>[ — critère A<n> : <raison>] ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : « A1 » … « A8 », ou CRITERE_HORS_TYPOLOGIE.
      [rend: 1]
    ⑥ TRAITEMENT — chercher la marque MARQUE_DU_CRITERE ; garder le numéro s'il est dans RAISON_DU_CRITERE.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le numéro voyage avec le motif (un seul texte, R-708).
    ⑨ CE QUI CLOCHE — Un motif qui contiendrait lui-même « — critère A9 : » serait lu hors typologie : voulu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    import re as _re
    m = _re.search(r" — critère (A\d+) : ", str(texte))
    return m.group(1) if m and m.group(1) in RAISON_DU_CRITERE else CRITERE_HORS_TYPOLOGIE


def mettre_a_part(racine, ident, critere, raison, maillon):
    """Ajoute UNE ligne au fichier des mises à part : cette fiche est sortie par ce maillon, pour ce critère.

    ① RÔLE — L'écriture unique du fichier FICHES_MISES_A_PART (A-1148) : chaque maillon l'appelle, aucun ne l'écrit
      lui-même (R-708).
    ② CONTEXTE D'APPEL — Les maillons de la chaîne ⓪→④ (PREPARER, JOUER_LES_VERSIONS, la porte du juge de
      VERIFIER_LA_CHAINE) et du soir (DETECTER_LES_SIGNAUX_GITHUB, TENIR_LES_POSITIONS, MESURER_LA_PERFORMANCE), au
      moment où ils écartent une fiche ; `mettre_a_part_les_refus`.
    ③ ENTRÉE — `racine` : la racine où le maillon tourne · `ident` : l'identifiant de la fiche · `critere` : « A1 » …
      « A8 », CRITERE_HORS_TYPOLOGIE, RESULTAT_AUCUNE_OPERATION ou un texte court du maillon · `raison` : le motif ·
      `maillon` : le nom du programme.
    ④ CONDITIONS D'ENTRÉE — `racine` est un dossier où l'on peut écrire.
    ⑤ SORTIE — UNE valeur : le chemin du fichier écrit.
      [rend: 1]
    ⑥ TRAITEMENT — ① créer rapports/ si besoin · ② fichier absent ou vide : écrire l'en-tête FICHE_MISE_A_PART ;
      présent : exiger que son en-tête soit FICHE_MISE_A_PART (sinon ValueError, rien n'est écrit) · ③ ajouter la ligne,
      l'heure de Paris au format AAAA-MM-JJ_HHhMM, les retours à la ligne du motif remplacés par « ⏎ ».
    ⑦ UNITÉ — L'heure : heure de Paris (Europe/Paris), à la minute.
    ⑧ POURQUOI — Consigne du 02-12-2026 (lot SORTIR) : « une fiche refusée ou qui plante est écrite dans UN fichier des
      mises à part (id, critère, raison, maillon, heure de Paris) et le traitement CONTINUE pour les autres ».
    ⑨ CE QUI CLOCHE — ① Deux maillons qui écriraient au même instant sur la même racine pourraient mêler leurs lignes :
      aucun ne tourne en même temps qu'un autre sur une même racine au 02-12-2026. ② Le fichier grandit sans fin ; aucune
      purge n'est décidée.
    ⑩ EFFET — ÉCRIT (ajoute) sous `racine`.
    ⑪ TERMINAISON — Rend la main, ou lève OSError / ValueError (en-tête étranger).
      [sort: non]
    """
    import csv as _csv
    import os as _os
    from datetime import datetime as _dt
    from zoneinfo import ZoneInfo as _Z
    chemin = _os.path.join(racine, FICHES_MISES_A_PART)
    _os.makedirs(_os.path.dirname(chemin), exist_ok=True)
    neuf = not _os.path.exists(chemin) or _os.path.getsize(chemin) == 0
    if not neuf:
        with open(chemin, encoding="utf-8", newline="") as f:
            entete = next(_csv.reader(f), [])
        if entete != FICHE_MISE_A_PART:
            raise ValueError("%s : en-tête %r, attendu %r (contrat FICHE_MISE_A_PART) — rien n'est écrit"
                             % (chemin, entete, FICHE_MISE_A_PART))
    with open(chemin, "a", encoding="utf-8", newline="") as f:
        w = _csv.writer(f)
        if neuf:
            w.writerow(FICHE_MISE_A_PART)
        w.writerow([ident, critere, " ⏎ ".join(str(raison).splitlines()), maillon,
                    _dt.now(_Z("Europe/Paris")).strftime("%Y-%m-%d_%Hh%M")])
    return chemin


def mettre_a_part_les_refus(racine, ident, refus, maillon):
    """Écrit au fichier des mises à part une ligne par refus du contrat, son critère relu dans le texte.

    ① RÔLE — Le geste commun des maillons qui appellent `manques_du_contrat` et refusent la fiche.
    ② CONTEXTE D'APPEL — PREPARER ⓪, JOUER_LES_VERSIONS ②, la porte du juge (VERIFIER_LA_CHAINE).
    ③ ENTRÉE — `racine`, `ident`, `maillon` : ceux de `mettre_a_part` · `refus` : la liste rendue par
      `manques_du_contrat` (ou d'autres motifs du maillon, sans numéro).
    ④ CONDITIONS D'ENTRÉE — Celles de `mettre_a_part`.
    ⑤ SORTIE — UNE valeur : le nombre de lignes écrites.
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque refus : `mettre_a_part(racine, ident, critere_d_un_refus(r), r, maillon)`.
    ⑦ UNITÉ — Des lignes.
    ⑧ POURQUOI — Une écriture, un seul endroit (R-708).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de `mettre_a_part`.
    ⑪ TERMINAISON — Celle de `mettre_a_part`.
      [sort: non]
    """
    for r in refus:
        mettre_a_part(racine, ident, critere_d_un_refus(r), r, maillon)
    return len(refus)


def frais_non_chiffrables(mod_pos, nom_du_bareme, a_chiffrer):
    """Rend, pour chaque valeur à acheter, les années où son achat ne se chiffre pas (aucune ligne de taxe unique).

    ① RÔLE — LA boucle « l'achat se chiffre-t-il ? » du contrat (trou T1, A-923), écrite une fois pour l'univers écrit
      (`manques_du_contrat`) et pour la composition du jour (`programmes/JOUER_LES_VERSIONS.py`, sur les cours joués).
    ② CONTEXTE D'APPEL — `manques_du_contrat` ④ (univers écrit) ; `main` de programmes/JOUER_LES_VERSIONS.py, une fois,
      pour une fiche « composition du jour », après la coupe des cours à la partie de réglage et avant tout jeu ;
      l'épreuve tests/EPREUVES_DE_LA_MOULINETTE_SUR_LA_COMPOSITION_DU_JOUR_Mer_02-12-2026.py.
    ③ ENTRÉE — `mod_pos` : le module de positions chargé · `nom_du_bareme` : le barème des verdicts
      (`J.bareme_des_verdicts`) · `a_chiffrer` : la liste des (nom dit dans le refus, mnémoniques ou clés dont UNE doit
      se chiffrer, dates AAAA-MM-JJ à contrôler).
    ④ CONDITIONS D'ENTRÉE — Les dates existent au calendrier des séances (sinon `cout_d_un_ordre` lève ValueError,
      rendue en ContratImpossible).
    ⑤ SORTIE — UNE valeur : la liste des (nom, années AAAA où aucune clé ne se chiffre), dans l'ordre de `a_chiffrer`,
      vide si tout se chiffre. Exemple mesuré le 02-12-2026 (témoin des 20 ans, composition du jour, toute la période
      d'IND-001-RETEST) : Teleperformance, achats dans l'indice du 2024-01-02 au 2025-09-12, aucune ligne en 2024 ni
      2025 ; sur 2000-2023 : aucune valeur.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque valeur, chaque date (une année déjà manquante est sautée) : `cout_d_un_ordre` de
      `mod_pos`, achat de `mod_pos.CAPITAL` sous `nom_du_bareme`, clé après clé jusqu'à la première qui se chiffre ;
      LookupError (FraisNonChiffrables) pour toutes → l'année manque ; ValueError ou OSError → ContratImpossible.
    ⑦ UNITÉ — Des années ; le capital est celui du module (euros), sans effet sur la réponse.
    ⑧ POURQUOI — R-708 (deux écritures d'une même chose divergent toujours) : la boucle vivait dans
      `manques_du_contrat` seul ; la composition du jour en a besoin sur les valeurs RÉELLEMENT jouées, que seul
      JOUER_LES_VERSIONS connaît (il lit les cours). Le comportement de l'univers écrit est inchangé (une clé par
      valeur, les mêmes dates, le même refus).
    ⑨ CE QUI CLOCHE — Les dates sont celles que l'appelant donne : échantillonnées pour l'univers écrit
      (`dates_d_achat_a_controler`, son ⑨) ; pour la composition du jour, JOUER donne une séance de présence par mois.
    ⑩ EFFET — Lit le barème et VALEURS_TTF par le module de positions (qui les garde en mémoire) ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main, ou lève ContratImpossible (frais illisibles ou fichier absent : le contrôle n'a pas
      tourné, R-734). Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    out = []
    for c, alternatives, dates_c in a_chiffrer:
        manquent = []
        for d in dates_c:
            if d[:4] in manquent:
                continue
            for m in alternatives:
                try:
                    mod_pos.cout_d_un_ordre(m, d, "achat", mod_pos.CAPITAL, bareme=nom_du_bareme)
                    break
                except LookupError:      # FraisNonChiffrables : pas de liste pour l'année, ou pas de ligne unique
                    continue
                except (ValueError, OSError) as e:  # barème ou liste illisible OU ABSENT : le contrôle n'a
                    # pas tourné (R-734). OSError depuis le 20-11-2026 : sans donnees/VALEURS_TTF.csv,
                    # `_lire_un_tableau` lève FileNotFoundError, qui sortait du contrat en trace Python (code 1)
                    # alors que le ④ annonçait ContratImpossible (mesuré sur une copie sans ce fichier).
                    raise ContratImpossible("frais non lisibles pour %s le %s : %s: %s"
                                            % (m, d, type(e).__name__, e))
            else:   # aucune clé ne se chiffre ce jour-là
                manquent.append(d[:4])
        if manquent:
            out.append((c, manquent))
    return out


def manques_du_contrat(fiche, racine, J=None, mod_pos=None, mod_jug=None):
    """Rend la liste des cases d'une fiche qui manquent ou ne suivent pas le contrat de stratégie, chacune nommée.

    ① RÔLE — LE contrôle d'entrée d'une fiche dans la chaîne (A-923) : il APPELLE les contrôles existants, chacun pour
      sa case (CONTRAT_DE_STRATEGIE, colonne « controle »), et ajoute le trou T1 de l'étude (univers connu du
      référentiel ET de la liste des valeurs taxées pour chaque année de la période où l'achat paie la taxe).
    ② CONTEXTE D'APPEL — `main` de programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py (⓪, une fois par
      lancement) ; `main` de programmes/JOUER_LES_VERSIONS.py (la fiche, puis chaque version par `refus_des_versions`,
      avant le calibrage) ; `porte_du_juge` de programmes/VERIFIER_LA_CHAINE.py (fiche marquée de moulinette, avant ④) ;
      l'épreuve tests/EPREUVES_DU_CONTRAT_DE_STRATEGIE_Jeu_19-11-2026.py.
    ③ ENTRÉE — `fiche` : un dictionnaire de champs (ligne du registre des stratégies) · `racine` : la racine du dépôt
      ou d'une copie (où sont le module de signal, le référentiel, le réglage du soir et MODULE_POSITIONS.py) · `J` :
      le module du juge (None : importé) · `mod_pos` : le module de positions (None : chargé sous `racine` comme le
      juge le charge, `J.trouver` puis `J.charger_module`, gardé en mémoire par chemin) · `mod_jug` : le module
      MODULE_JUGEMENT que lit le critère A8 (None : chargé sous `racine` de la même façon, par son chemin RÉSOLU,
      gardé en mémoire par chemin ; donné : employé tel quel, ni cherché ni résolu — A-1182, sur le modèle de `mod_pos`).
    ④ CONDITIONS D'ENTRÉE — Une case absente vaut vide. Le référentiel des valeurs, MODULE_POSITIONS.py et
      donnees/VALEURS_TTF.csv se trouvent sous `racine`, sinon ContratImpossible.
    ⑤ SORTIE — UNE valeur : la liste des refus, VIDE si la fiche suit le contrat ; chaque refus est un texte
      « <case> : <motif> », dans l'ordre des cases du contrat, suivi de « — critère A<n> : <raison> » quand c'est un
      des huit cas impossibles (CRITERES_IMPOSSIBLES). Exemple réel (19-11-2026) : MA200-S1 rend, entre autres,
      « univers : mnémonique(s) absent(s) du référentiel : A TRANCHER — VOIR ETUDE_REF » (hors typologie, sans numéro) ;
      C5E10-QA-V1 au `sl` « -150% » rend « sl : sl lu '-150%', soit 150 % de perte — critère A5 : stop au-delà … ».
      [rend: 1]
    ⑥ TRAITEMENT — ① `id` vide (VIDE du juge) → refus · ② `J.porte_0`, qui rend tous les manques, motif précis
      d'une période mal formée en tête (trou T2 ; depuis le 02-12-2026, lot E1FIX, plus de second appel) · ③ si aucune case du signal n'est refusée : `J.signal_de_la_fiche` (le module existe, se
      déclare, se charge, la fonction existe, les réglages s'appliquent) · ④ univers lisible (non vide) : les codes de
      `J.mnemoniques_de_l_univers` absents de `J.table_mnemoniques` du référentiel, par
      `J.mnemoniques_absents_du_referentiel` (la règle du soir) ; puis, période lue par `J.bornes_de_la_periode` (la
      lecture de `porte_0`), chaque code connu passé à `cout_d_un_ordre` de MODULE_POSITIONS — achat de `CAPITAL` sous
      `J.bareme_des_verdicts`, la fonction et le barème que `jouer` emploie à chaque achat — à chaque date de
      `dates_d_achat_a_controler`, par `frais_non_chiffrables` ; une FraisNonChiffrables (LookupError) donne le refus,
      l'année nommée. Univers « composition du jour » (lot UNIVERS2, 02-12-2026) : reconnu par
      `J.est_la_composition_du_jour` ; mêlé à des codes → refus « univers » ; seul → ni référentiel ni frais ici (⑨ ⑫)
      · ⑤ fiche suivie par le soir (`suivie_par_le_soir`) et seuils/horizon passés :
      `J.lecture_du_soir` · ⑥ attribuer chaque motif à sa case (`_case_du_motif`) · ⑦ (02-12-2026, A-1148) les critères
      d'impossibilité : `criteres_impossibles` (A1 à A7) et, au contrôle de l'univers quand `tp` et `sl` passent,
      `objectif_sous_les_frais` (A8, `mod_jug` s'il est donné, sinon MODULE_JUGEMENT chargé sous `racine` comme
      MODULE_POSITIONS ; univers « composition
      du jour » : aucune valeur connue ici, A8 ne regarde rien — réunion 3, ⑫) ; un refus dont la
      case touche un critère reçoit « — critère A<n> : <raison> » ; A5 et A8 (CRITERES_QUI_AJOUTENT_UN_REFUS), contrôles
      neufs, deviennent un refus quand aucun refus ne les dit ·
      ⑧ trier dans l'ordre du contrat.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-923 : l'inventaire du 19-11-2026 (68 identifiants × 14 maillons) a trouvé des refus que `porte_0`
      ne voyait pas — univers « A TRANCHER » accepté par la porte du juge (mesuré `(True, [])`) puis refusé à ⓪ et au
      soir ; une valeur absente de VALEURS_TTF fait lever `jouer` en plein calcul (« FraisNonChiffrables … 0 ligne(s)
      pour 'AAA' en 2024 »). Le contrôle vit au contrat parce qu'il dit ce qu'une fiche DOIT porter ; il appelle le
      juge pour chaque règle parce que les règles y vivent déjà (R-708).
    ⑨ CE QUI CLOCHE — ① `signal_de_la_fiche` EXÉCUTE le module déclaré à son premier chargement (son ⑨ ②). ② La
      règle « hors univers » du référentiel (MT, A-410) n'est lue que par PREPARER (dans son `main`, pas dans une
      fonction) : MT passe ce contrat, comme il passe `fiche_suivie` — deux règles qui divergent (R-708), à décider.
      ③ Un univers qui répète un code (« TTE,TTE ») passe ici et au juge, PREPARER le refuse : même divergence.
      ④ Depuis le 19-11-2026 (relecteur neuf, M2 ③), une année de la période SANS liste dans VALEURS_TTF où une ligne
      de taxe s'applique (2027 et au-delà au 19-11-2026, la ligne à 0,4 % n'ayant pas de fin) est REFUSÉE, comme
      `jouer` lèverait ; une période qui déborde sur une année sans cours est donc refusée même si `jouer` n'y
      achèterait rien. ⑤ Les dates sont échantillonnées (`dates_d_achat_a_controler`, son ⑨). ⑥ Les motifs du signal
      et du soir qui ne nomment pas leur case sont attribués au groupe (GROUPE_DU_SIGNAL, GROUPE_DU_SOIR). ⑦ Les cinq
      clauses du module de signal (étude A.3) ne sont pas contrôlées ici, hors la déclaration et la signature.
      ⑧ LA FENÊTRE DU REGARD UNIQUE (2000-01-01..2023-12-31, `fenetre_du_regard_unique`) N'EST PAS UNE CASE DU CONTRAT :
      une fiche dont la période y entre (IND-001-RETEST, 2000-01-03 -> 2026-10-30) PASSE le contrat, puis `jouer` la
      refuse à ② sans reçu d'inscription (RegardNonInscrit, R-505 ③). Relevé par le relecteur neuf du 19-11-2026 (I1) ;
      comportement GARDÉ sur consigne du Chat (« c'est une décision de Jean-Luc ») : faut-il un reçu pour entrer, un
      refus ou un avis — À DÉCIDER par Jean-Luc.
      ⑨ Un ValueError ou un OSError de `cout_d_un_ordre` (barème ou liste illisible ou absent, autre que l'absence
      d'une ligne ; OSError depuis le 20-11-2026) lève ContratImpossible : il dit que le contrôle n'a pas tourné, pas
      que la valeur manque. ⑩ Le CHEMIN du référentiel est gardé par racine pour la durée du processus
      (`_REFERENTIELS_DU_CONTRAT`, 20-11-2026) : un référentiel RENOMMÉ en cours de processus, l'ancien restant en place,
      ne serait pas vu ; un référentiel effacé l'est (le chemin est recherché). Depuis le 20-11-2026 (M2 du RELU
      33ee384ae), le chemin gardé est RÉSOLU (`realpath`), comme la clé : un lien re-pointé en cours de processus ne
      fait plus lire à une racine le référentiel d'une autre (épreuve E25, sabotage S19). Un référentiel qui serait
      lui-même un lien re-pointé en cours de processus, vers un autre fichier existant, ne serait pas vu. La CLÉ résolue
      est gardée par l'épreuve E26 (une racine qui est elle-même un lien, re-pointée : refus attendu ; sabotage S20)
      et la table relue à chaque appel par E27 (sabotage S21), depuis le 20-11-2026 (relecteur neuf du tour 5, MS1, MS2).
      ⑪ LES FRAIS SUIVENT LE MODULE, PAS LA RACINE (relecteur neuf du tour 5, moyen n° 3, 20-11-2026 ; non réparé,
      consigné) : MODULE_POSITIONS est chargé par son chemin RÉSOLU, et il cherche donnees/VALEURS_TTF.csv et
      donnees/BAREME_FRAIS.csv à côté de son propre fichier (`_chemin_des_donnees`, `__file__`). Une racine dont
      programmes/MODULE_POSITIONS.py est un LIEN lit donc les frais de la racine CIBLE du lien, pas les siens. Et
      VALEURS_TTF n'est pas relue entre deux appels : le module la garde (`_CACHE` de MODULE_POSITIONS) pour la durée
      du processus, et le module lui-même est gardé par chemin (`_MODULES_DU_CONTRAT`) ; une liste changée en cours de
      processus n'est pas vue. Aucune épreuve ne le mesure.
      ⑫ COMPOSITION DU JOUR (lot UNIVERS2, 02-12-2026, choix D-U3 délégué, A-1160) : les valeurs achetées dépendent du
      fichier de cours, que ce contrôle ne lit pas ; il ne chiffre donc pas leurs frais. JOUER_LES_VERSIONS le fait sur
      les cours qu'il va jouer, avant tout jeu, par `frais_non_chiffrables`. La porte du juge (VERIFIER_LA_CHAINE) et
      le juge seul ne le font pas : un achat non chiffrable y lève FraisNonChiffrables au jeu (la fiche « EN ÉCHEC »,
      jamais un chiffre faux). Mesuré le 02-12-2026 sur le témoin des 20 ans : Teleperformance (TEP), dans l'indice du
      2024-01-02 au 2025-09-12, n'a aucune ligne en 2024 ni 2025 dans VALEURS_TTF — un jugement sur 2024-2025 tomberait.
      ⑬ A8 SUIT LE MODULE DE JUGEMENT PAR SON CHEMIN RÉSOLU quand `mod_jug` n'est pas donné (lot SORTIR, 1817cfc0e) :
      sur une racine dont programmes/ est fait de LIENS (le dépôt fabriqué de l'épreuve par propriétés, « --suite-seule »),
      il chargeait MODULE_JUGEMENT du dépôt réel, et la garde A-945 de l'épreuve refusait la lecture (610 ouvertures
      refusées, A945 JUG POS ACC rouges sur 66e7a8a03 et 9580fade5, 02-12-2026). Remède (A-1182) : le paramètre
      `mod_jug`, comme `mod_pos` l'a été pour le même défaut le 20-11-2026 ; la suite passe le module qu'elle a chargé.
      Le chemin résolu est GARDÉ quand `mod_jug` manque, comme pour `mod_pos` : la clé du cache `_MODULES_DU_CONTRAT`
      est le fichier réel, deux racines liées au même fichier partagent un seul chargement, et changer cela ferait
      diverger les deux branches (R-708). Les appelants qui ne passent pas `mod_jug` (PREPARER, JOUER_LES_VERSIONS,
      VERIFIER_LA_CHAINE, les épreuves du contrat) gardent ce comportement ; aucune épreuve ne mesure qu'un `mod_jug`
      DONNÉ est bien celui que lit A8, hors la suite (sabotage : retirer `mod_jug` de l'appel de la suite rougit A945).
    ⑩ EFFET — LIT le référentiel, VALEURS_TTF, le barème des frais et le réglage du soir ; CHARGE (exécute) le module de signal déclaré et
      MODULE_POSITIONS et MODULE_JUGEMENT quand `mod_pos` / `mod_jug` ne sont pas donnés ; garde en mémoire le chemin du référentiel de chaque racine (`_REFERENTIELS_DU_CONTRAT`). N'écrit rien.
    ⑪ TERMINAISON — Rend la main, ou lève ContratImpossible (référentiel, MODULE_POSITIONS ou MODULE_JUGEMENT introuvables quand `mod_pos` / `mod_jug` manquent, référentiel,
      barème des frais ou VALEURS_TTF illisibles ou absents). Un module de signal dont le chargement ne revient pas bloque l'appel (⑪ de `signal_de_la_fiche`).
      [sort: non]
    """
    import os as _os
    if J is None:
        import JUGE_DES_STRATEGIES as J
    refus = []
    a8 = []          # le motif du critère A8, posé au contrôle de l'univers (il lui faut les frais)
    if (fiche.get("id") or "").strip().lower() in J.VIDE:
        refus.append(("id", "aucun identifiant"))
    # ② LA PORTE DU JUGE, ET TOUS SES MANQUES MÊME QUAND LA PÉRIODE EST MAL FORMÉE (trou T2). Depuis le 02-12-2026
    # (lot E1FIX, défaut E1-D1) `porte_0` rend TOUJOURS trois valeurs et relève elle-même tous les manques, motif de
    # période en tête : le second appel « sans période » qui comblait le trou ici est retiré (R-708 : la propriété vit
    # à UN endroit, la porte du juge ; le sabotage S4 de l'épreuve du contrat vise désormais la porte).
    motifs = [str(m) for m in J.porte_0(fiche)[1]]
    for m in motifs:
        refus.append((_case_du_motif(m, CASES_DU_CONTRAT), m))
    deja = {c for c, _ in refus}
    # ③ LE SIGNAL NOMMÉ SE CHARGE (existence, déclaration, fonction, réglages)
    if not deja & set(GROUPE_DU_SIGNAL):
        try:
            J.signal_de_la_fiche(racine, fiche)
        except ValueError as e:
            refus.append((_case_du_motif(str(e), GROUPE_DU_SIGNAL), str(e)))
    # ④ L'UNIVERS : AU RÉFÉRENTIEL, PUIS À LA LISTE DES VALEURS TAXÉES DE CHAQUE ANNÉE DE LA PÉRIODE (trou T1)
    if "univers" not in deja:
        f_ref = _REFERENTIELS_DU_CONTRAT.get(_os.path.realpath(racine))
        if not f_ref or not _os.path.isfile(f_ref):
            f_ref = J.trouver(racine, "REFERENTIEL_VALEURS")
            if not f_ref:
                raise ContratImpossible("référentiel des valeurs introuvable sous %s" % racine)
            # LE CHEMIN GARDÉ EST RÉSOLU (M2 du RELU 33ee384ae, 20-11-2026) : la clé l'est déjà ; un chemin non résolu
            # passant par un lien lirait, une fois le lien re-pointé, le référentiel d'une AUTRE racine (E25, S19).
            f_ref = _os.path.realpath(f_ref)
            _REFERENTIELS_DU_CONTRAT[_os.path.realpath(racine)] = f_ref
        try:
            table = J.table_mnemoniques(f_ref)
        except (OSError, ValueError) as e:
            raise ContratImpossible("référentiel illisible : %s: %s" % (type(e).__name__, e))
        # LE MOT « COMPOSITION DU JOUR » (A-780 ; lot UNIVERS2 du 02-12-2026, B3 dans la moulinette) : reconnu par LA
        # fonction du juge (`J.est_la_composition_du_jour`, R-708) ; mêlé à des codes, refusé ici comme le juge le
        # refuserait au jeu. Ce n'est pas un mnémonique : il ne passe pas au référentiel ; les frais de ses valeurs se
        # contrôlent sur les cours joués, dans JOUER_LES_VERSIONS (plus bas, D-U3).
        try:
            compo = J.est_la_composition_du_jour(fiche.get("univers") or "")
        except ValueError as e:
            refus.append(("univers", str(e)))
            compo = None
        codes = J.mnemoniques_de_l_univers(fiche.get("univers") or "") if compo is False else []
        inconnus = J.mnemoniques_absents_du_referentiel(codes, table)   # la règle du soir, une seule (R-708)
        if inconnus:
            refus.append(("univers", "mnémonique(s) absent(s) du référentiel : " + ", ".join(inconnus)))
        bornes = J.bornes_de_la_periode(fiche.get("periode"))[0]        # la lecture de `porte_0`, une seule (R-708)
        if "periode" not in deja and bornes is not None and compo is not None:
            if mod_pos is None:
                f_pos = J.trouver(racine, "MODULE_POSITIONS.py")
                if not f_pos:
                    raise ContratImpossible("MODULE_POSITIONS.py introuvable sous %s" % racine)
                f_pos = _os.path.realpath(f_pos)
                if f_pos not in _MODULES_DU_CONTRAT:
                    _MODULES_DU_CONTRAT[f_pos] = J.charger_module(f_pos, "pos_du_contrat")
                mod_pos = _MODULES_DU_CONTRAT[f_pos]
            # « L'ACHAT SE CHIFFRE-T-IL ? » SE DEMANDE À LA FONCTION QUE `jouer` APPELLE À CHAQUE ACHAT :
            # `cout_d_un_ordre`, sous le barème des verdicts (`J.bareme_des_verdicts`). C'est elle qui décide si une
            # ligne de taxe s'applique à la date, puis appelle `valeur_taxee` (relecteur neuf du contrat, M2 ③ : choisir
            # les années par « l'année a une liste dans VALEURS_TTF » était une seconde définition).
            nom_du_bareme = J.bareme_des_verdicts(None, mod_pos)
            dates = dates_d_achat_a_controler(*bornes)
            # UNIVERS ÉCRIT : chaque code connu, sur toutes les dates échantillonnées, par `frais_non_chiffrables` (la
            # boucle d'avant le 02-12-2026, déplacée telle quelle pour servir aussi à JOUER_LES_VERSIONS). COMPOSITION DU
            # JOUR : rien ici — les valeurs achetées dépendent du fichier de cours, que ce contrôle ne lit pas ;
            # JOUER_LES_VERSIONS fait le contrôle sur les cours qu'il va jouer, AVANT tout jeu (lot UNIVERS2, D-U3).
            a_chiffrer = [] if compo else [(c, [c], dates) for c in codes if c not in inconnus]
            for c, annees in frais_non_chiffrables(mod_pos, nom_du_bareme, a_chiffrer):
                refus.append(("univers", "%s sans ligne unique dans donnees/VALEURS_TTF.csv pour : %s (les frais "
                                         "ne se chiffreraient pas, A-550)" % (c, ", ".join(annees))))
            # A8 — L'OBJECTIF COUVRE-T-IL LES FRAIS ? (A-1148, E1-D2) Demandé à la fonction du point mort, sous le même
            # barème, au début et à la fin de la période, sur les valeurs connues de l'univers.
            if not {"tp", "sl"} & {c for c, _ in refus}:
                # `mod_jug` DONNÉ : employé tel quel, comme `mod_pos` (A-1182) — une racine de liens ne fait plus lire
                # le module du dépôt réel. Absent : cherché sous `racine`, chemin résolu, gardé par chemin (⑨ ⑬).
                if mod_jug is None:
                    f_jug = J.trouver(racine, "MODULE_JUGEMENT.py")
                    if not f_jug:
                        raise ContratImpossible("MODULE_JUGEMENT.py introuvable sous %s" % racine)
                    f_jug = _os.path.realpath(f_jug)
                    if f_jug not in _MODULES_DU_CONTRAT:
                        _MODULES_DU_CONTRAT[f_jug] = J.charger_module(f_jug, "jug_du_contrat")
                    mod_jug = _MODULES_DU_CONTRAT[f_jug]
                motif_a8 = objectif_sous_les_frais(fiche, [c for c in codes if c not in inconnus], list(bornes),
                                                   mod_pos, mod_jug, nom_du_bareme, J=J)
                if motif_a8:
                    a8.append(motif_a8)
    # ⑤ UNE FICHE SUIVIE PAR LE SOIR SE LIT COMME LE SOIR LA LIT (« sans stop », « aucune »)
    deja = {c for c, _ in refus}
    if suivie_par_le_soir(fiche) and not deja & set(GROUPE_DU_SOIR):
        try:
            J.lecture_du_soir(racine, fiche)
        except ValueError as e:
            refus.append((_case_du_motif(str(e), GROUPE_DU_SOIR), "lecture du soir : " + str(e)))
    # ⑥ LES CRITÈRES D'IMPOSSIBILITÉ A1 À A8 (A-1148) : chaque refus dont la case touche un critère en porte le numéro et
    # la raison ; un critère que nul refus n'a encore dit (A2, A5, A6, A8 le plus souvent) devient un refus de plus.
    criteres = criteres_impossibles(fiche, J=J) + [("A8", "tp", m) for m in a8]
    par_case = {}
    for numero, case, _lu in criteres:
        par_case.setdefault(case, numero)
    dits = set()
    marques = []
    for case, motif in refus:
        numero = par_case.get(case.split("/")[0])
        if numero:
            dits.add(numero)
            motif += MARQUE_DU_CRITERE % (numero, RAISON_DU_CRITERE[numero])
        marques.append((case, motif))
    refus = marques
    for numero, case, lu in criteres:
        # SEULS A5 ET A8 SONT DES CONTRÔLES NEUFS (02-12-2026) : les autres critères NOMMENT un refus que le contrat rend
        # déjà (porte 0, id, période) ; les ajouter ici doublerait ces contrôles, et le retrait de l'un ne se verrait
        # plus (sabotage S5 de l'épreuve du contrat, « id vide accepté », resté vert sur 515c422f4 ; R-708).
        if numero in CRITERES_QUI_AJOUTENT_UN_REFUS and numero not in dits:
            dits.add(numero)
            refus.append((case, lu + MARQUE_DU_CRITERE % (numero, RAISON_DU_CRITERE[numero])))
    ordre = {c: k for k, c in enumerate(CASES_DU_CONTRAT)}
    refus.sort(key=lambda r: ordre.get(r[0].split("/")[0], len(ordre)))
    return ["%s : %s" % r for r in refus]


def avis_du_contrat(fiche, J=None):
    """Rend les AVIS du contrat sur une fiche : ce que Jean-Luc n'a pas encore tranché. N'arrête jamais rien.

    ① RÔLE — Signaler, sans refuser, un état de vie vide ou hors de la liste, tant que la liste n'est pas décidée
      (ETATS_DE_VIE_ADMIS).
    ② CONTEXTE D'APPEL — `main` de programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py (affichés) ;
      l'épreuve du contrat.
    ③ ENTRÉE — `fiche` : un dictionnaire de champs · `J` : le module du juge (None : importé ; gardé pour les appelants).
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : la liste des avis, textes « <case> : AVIS — <motif> ». Exemple : `etat_vie` vide →
      « etat_vie : AVIS — case vide (liste fermée des états À DÉCIDER par Jean-Luc, A-769) » ; `tp` « +150% » → aucun
      avis (A-1150).
      [rend: 1]
    ⑥ TRAITEMENT — `etat_vie` vide, ou hors de ETATS_DE_VIE_ADMIS si la liste est décidée : avis.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Consigne du Chat du 19-11-2026 (A-925) : « NE TRANCHE PAS ce qui revient à Jean-Luc […] rends un AVIS,
      pas un refus ». La borne haute des seuils, l'autre avis d'avant, est TRANCHÉE le 02-12-2026 à 13h29 (A-1150) :
      aucune borne pour l'objectif, le stop refusé au-delà de 100 % (critère A5, un refus de `manques_du_contrat`).
    ⑨ CE QUI CLOCHE — Les avis ne sont affichés qu'à ⓪ : la porte du juge rend des refus seulement.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    avis = []
    etat = (fiche.get("etat_vie") or "").strip().upper()
    if not etat:
        avis.append("etat_vie : AVIS — case vide (liste fermée des états À DÉCIDER par Jean-Luc, A-769)")
    elif ETATS_DE_VIE_ADMIS is not None and etat not in ETATS_DE_VIE_ADMIS:
        avis.append("etat_vie : AVIS — %r hors de ETATS_DE_VIE_ADMIS" % etat)
    return avis


def noms_d_une_strategie(ligne_du_registre):
    """Rend les noms sous lesquels le journal des trades peut écrire une stratégie.

    ① RÔLE — Dire, en un seul endroit, quels noms désignent une stratégie du
      registre dans le journal des trades, pour que la mesure et le radar
      rattachent chaque trade à la même stratégie.
    ② CONTEXTE D'APPEL — `main` de MESURER_LA_PERFORMANCE, une fois par stratégie
      vivante, et une fois de plus par stratégie vivante pour dénoncer un nom
      partagé ; le maillon 13 du radar (`audit_ecosysteme.py`), une fois par
      stratégie vivante (QA ou PRODUCTION) du registre ; depuis le 28-09-2026, le
      maillon 17 du radar, jusqu'à trois fois par ligne du registre (toutes les
      lignes, celles en service, celles qui déclarent un univers), et
      `reglages_du_registre` de `TENIR_LES_POSITIONS.py`, une fois par ligne du
      registre, pour ranger seuils et horizon sous chacun des noms.
    ③ ENTRÉE — `ligne_du_registre` : une ligne de `donnees/cac40_strategies.csv`,
      un dictionnaire qui porte `id` et `nom`.
    ④ CONDITIONS D'ENTRÉE — Aucune : une case absente vaut vide.
    ⑤ SORTIE — UNE valeur : un ensemble de textes, vide si la ligne n'a ni
      identifiant ni nom. Exemple réel : la ligne `C5E10-OBS-V1` du registre rend
      {"C5E10-OBS-V1", "COURS_BAS_ARGENT_REVIENT_10"}.
      [rend: 1]
    ⑥ TRAITEMENT — ① prendre l'identifiant, sans espaces autour · ② prendre le
      nom jusqu'à la première parenthèse, sans espaces autour · ③ rendre les deux,
      sans le texte vide.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le journal porte deux écritures d'une même stratégie : le teneur
      de positions écrit l'identifiant depuis le 12-09-2026 (`C5E10-OBS-V1`), les
      lignes plus anciennes le nom court (`COURS_BAS_ARGENT_REVIENT_10`). Le
      rapprochement se fait par ÉGALITÉ, jamais par morceau : par morceau,
      Bureau Veritas, écrit `C5-ETENDU-10`, allait aux deux stratégies, dont les
      noms longs contiennent tous deux ce texte (défaut 3 de A-491, 27-09-2026).
    ⑨ CE QUI CLOCHE — Un nom court n'est pas unique au registre : mesuré le
      27-09-2026 par le relecteur du Chat, 28 noms y désignent plusieurs lignes,
      par exemple « Signal RAV — Retour a la Valeur » pour `C4-RAV` et
      `C4-RAV-RETEST`. Sans effet sur les deux stratégies vivantes ce jour-là. Le
      radar écarte et signale un nom qui désignerait deux stratégies vivantes ;
      la mesure le signale aussi, mais compte les mêmes trades dans les deux —
      consigné dans A-493.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return {(ligne_du_registre.get("id") or "").strip(),
            (ligne_du_registre.get("nom") or "").split(" (")[0].strip()} - {""}


def chemin_du_registre(racine):
    """Rend le chemin du registre des stratégies sous une racine, au dépôt ou dans une copie à plat.

    ① RÔLE — Dire où lire le registre quand le programme peut tourner au dépôt (`donnees/`) OU dans une copie à
      plat, sans que ce programme écrive lui-même le nom du fichier (n°83).
    ② CONTEXTE D'APPEL — `reglages_du_registre` de `programmes/TENIR_LES_POSITIONS.py` (une fois par appel ; il
      tourne au dépôt et dans la copie à plat des boucles Cowork) et `main` de
      `programmes/CONSTRUIRE_LE_REGISTRE_EXPERIENCES.py` (une fois).
    ③ ENTRÉE — `racine` : un dossier, la racine du dépôt ou celle d'une copie.
    ④ CONDITIONS D'ENTRÉE — Aucune : un dossier sans registre rend le chemin du dépôt, qui n'existe pas.
    ⑤ SORTIE — UNE valeur : un chemin. Le premier qui existe parmi, dans cet ordre : `<racine>/donnees/<nom>`,
      `<racine>/<nom>`, puis les deux mêmes avec les soulignés du nom changés en espaces ; sinon
      `<racine>/donnees/<nom>`. Exemple : au dépôt, `<racine>/donnees/cac40_strategies.csv`.
      [rend: 1]
    ⑥ TRAITEMENT — ① former les quatre chemins à partir de REGISTRE_DES_STRATEGIES · ② rendre le premier qui existe,
      sinon le premier.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Ces quatre graphies sont celles que `reglages_du_registre` essayait, écrites par lui le 12-09-2026
      (« chercher à plat une source qui vit dans `donnees/` », quatrième occurrence du même défaut ce jour-là) ;
      `CONSTRUIRE_LE_REGISTRE_EXPERIENCES` en essayait deux. Elles sont tirées du chemin déclaré ici, jamais
      recopiées (R-708).
    ⑨ CE QUI CLOCHE — ① Les graphies à espaces viennent du temps où le Drive renommait les fichiers ; aucune copie
      d'aujourd'hui ne les porte (non mesuré au-delà du dépôt), elles sont gardées pour ne rien retirer sans accord.
      ② `CONSTRUIRE_LE_REGISTRE_EXPERIENCES` n'essayait pas les graphies à espaces : il les accepte désormais.
    ⑩ EFFET — Regarde si des fichiers existent ; n'en lit aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import os as _os
    dossier, nom = REGISTRE_DES_STRATEGIES.rsplit("/", 1)
    essais = [_os.path.join(racine, dossier, nom), _os.path.join(racine, nom)]
    essais += [_os.path.join(racine, dossier, nom.replace("_", " ")), _os.path.join(racine, nom.replace("_", " "))]
    return next((p for p in essais if _os.path.exists(p)), essais[0])


def lignes_du_registre(chemin):
    """Rend TOUTES les lignes du registre des stratégies, dans l'ordre du fichier, doublons compris.

    ① RÔLE — La lecture de l'HISTORIQUE : chaque ligne écrite, même celles qu'une ligne ajoutée plus bas remplace
      (n°83 : « Les précédentes restent comme historique »). La seule lecture du fichier ; `fiches_du_registre` part
      d'elle.
    ② CONTEXTE D'APPEL — `fiches_du_registre`, une fois par appel ; et les ÉPREUVES qui ont besoin de l'historique
      (aujourd'hui : `tests/EPREUVES_DE_LA_LECTURE_DE_LA_FICHE_Sam_31-10-2026.py`, qui éprouve la première ligne de
      `C5-EI-PARAMS`, gardée telle quelle ; `tests/EPREUVES_DES_COMPTABILITES_Dim_27-09-2026.py`, qui réécrit le
      registre de sa copie ; `tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py`) ; et
      `lignes_du_registre_pour_compter_k`, ici, pour le compte de k du juge ; et `ligne_du_registre_par_empreinte`,
      ici, pour le rejeu des corrections un jeton (21-12-2026) ; et `cases_ecrites_au_registre`, ici, pour le verrou de
      l'examen (24-12-2026). AUCUN fichier de
      `programmes/` autre que ce contrat ne l'appelle : un programme qui lirait toutes les lignes jugerait une ligne
      que n°83 a remplacée (superviseur R-759 du 05-11-2026 à 09h05, propriété P1). Le cas G4 de
      `tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py` le garde.
    ③ ENTRÉE — `chemin` : le chemin du fichier du registre (REGISTRE_DES_STRATEGIES sous une racine, ou le nom seul
      dans une copie à plat).
    ④ CONDITIONS D'ENTRÉE — Le fichier existe, en UTF-8 (avec ou sans marque d'ordre d'octets), une première ligne
      d'en-tête.
    ⑤ SORTIE — UNE valeur : la liste des lignes, chacune un dictionnaire {colonne : texte}. Exemple réel au
      05-11-2026 : 69 lignes, dont deux d'identifiant `C5-EI-PARAMS` (la 64e et la 69e).
      [rend: 1]
    ⑥ TRAITEMENT — Ouvrir le fichier, le lire par `csv.DictReader`, rendre la liste.
    ⑦ UNITÉ — Des lignes du fichier, en-tête exclu.
    ⑧ POURQUOI — Une seule lecture du fichier (R-708) : l'encodage, les fins de ligne et la façon de couper les cases
      ne se décident qu'ici.
    ⑨ CE QUI CLOCHE — Une ligne plus courte que l'en-tête porte None dans ses dernières cases (comportement de
      `csv.DictReader`), comme avant n°83.
    ⑩ EFFET — Lit le fichier.
    ⑪ TERMINAISON — Rend la main ; lève FileNotFoundError si le fichier manque.
      [sort: non]
    """
    import csv as _csv
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        return list(_csv.DictReader(f))


def lignes_du_registre_pour_compter_k(octets):
    """Rend toutes les lignes d'un registre des stratégies PASSÉ, donné par ses octets, pour compter k.

    ① RÔLE — La lecture de l'historique dont a besoin le compte de k (lot S_kk) : k compte chaque version écrite au
      registre, doublons compris, au commit de la date de déclaration. Elle vit ici, au contrat, parce que la lecture
      de l'historique est réservée au contrat (superviseur R-759 du 05-11-2026 à 09h05, propriété P1, gardée par G4 de
      `tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py`).
    ② CONTEXTE D'APPEL — `JUGE_DES_STRATEGIES.k_a_la_date`, une fois par compte de k.
    ③ ENTRÉE — `octets` : le contenu du registre à un commit passé (sortie de `git show <commit>:<registre>`).
    ④ CONDITIONS D'ENTRÉE — Des octets UTF-8 (avec ou sans marque d'ordre d'octets), une première ligne d'en-tête.
    ⑤ SORTIE — UNE valeur : la liste des lignes, chacune un dictionnaire {colonne : texte}, comme `lignes_du_registre`.
      [rend: 1]
    ⑥ TRAITEMENT — Écrire les octets dans un fichier temporaire, le lire par `lignes_du_registre` (la seule lecture du
      fichier, R-708), effacer le fichier.
    ⑦ UNITÉ — Des lignes du fichier, en-tête exclu.
    ⑧ POURQUOI — Fusion du bloc 3 (08-11-2026) : le lot S_kk, écrit avant P1, lisait cette histoire depuis le juge par
      `lignes_du_registre`, et G4 rougissait. Compter k exige toutes les lignes : la lecture se déplace ici, le compte
      reste au juge, inchangé.
    ⑨ CE QUI CLOCHE — Rien n'empêche un programme d'appeler cette fonction pour JUGER une ligne remplacée : son nom dit
      à quoi elle sert, aucun contrôle ne le garde (G4 ne voit que `lignes_du_registre`).
    ⑩ EFFET — Écrit puis efface un fichier temporaire.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import os as _os
    import tempfile as _tempfile
    with _tempfile.TemporaryDirectory() as dossier:
        chemin = _os.path.join(dossier, NOM_DU_REGISTRE_DES_STRATEGIES)
        with open(chemin, "wb") as f:
            f.write(octets)
        return lignes_du_registre(chemin)


def ligne_du_registre_par_empreinte(chemin, strategie, empreinte):
    """Rend la ligne du registre des stratégies d'une stratégie qui porte une empreinte, même remplacée depuis.

    ① RÔLE — La lecture de l'historique dont a besoin le rejeu d'une correction des comptes un jeton : retrouver la
      fiche DU SOIR DU SIGNAL par son contenu (`empreinte_d_une_fiche`), et non par sa place, même si une ligne
      ajoutée plus bas l'a remplacée depuis. Elle vit ici, au contrat, parce que la lecture de l'historique est
      réservée au contrat (superviseur R-759 du 05-11-2026 à 09h05, propriété P1, gardée par G4 de
      `tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py`).
    ② CONTEXTE D'APPEL — `fiche_de_la_decision` de `programmes/CORRIGER_LES_COMPTES_UN_JETON.py`, une fois par
      décision rejouée.
    ③ ENTRÉE — `chemin` : le chemin du fichier du registre (REGISTRE_DES_STRATEGIES sous une racine) · `strategie` :
      l'identifiant, exemple « C5E10-OBS-V1 » · `empreinte` : seize caractères hexadécimaux, exemple réel
      « ab897d8a05c3073d » (la ligne C5E10-OBS-V1 du 20-10-2026, voir `empreinte_d_une_fiche`, ⑤).
    ④ CONDITIONS D'ENTRÉE — Celles de `lignes_du_registre`.
    ⑤ SORTIE — UNE valeur : la DERNIÈRE ligne (dictionnaire {colonne : texte}) dont l'identifiant est `strategie` et
      l'empreinte est `empreinte` ; None si aucune. Plusieurs lignes de même empreinte sont égales sur toutes les
      cases de l'empreinte, celles qui font le rejeu.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire toutes les lignes par `lignes_du_registre` (la seule lecture du fichier, R-708) · ② garder
      celles dont la case `id` (vide si absente) égale `strategie` et dont `empreinte_d_une_fiche` égale `empreinte` ·
      ③ rendre la dernière, ou None.
    ⑦ UNITÉ — Une ligne du fichier.
    ⑧ POURQUOI — Depuis ae65aad033 (20-11-2026), `fiche_de_la_decision` appelait `lignes_du_registre` elle-même, et
      G4 rougissait (vrai écart à P1, mesuré le 21-12-2026 : /home/claude/diag_rouges/RAPPORT.md). Réparé le
      21-12-2026 (décision de Jean-Luc du 21-12-2026 à 09h03, « réparation ensuite ») : la lecture de l'historique se
      déplace ici, ce qu'en fait le rejeu reste à CORRIGER_LES_COMPTES_UN_JETON, inchangé — le même geste que
      `lignes_du_registre_pour_compter_k` pour le compte de k.
    ⑨ CE QUI CLOCHE — Rien n'empêche un programme d'appeler cette fonction pour JUGER une ligne remplacée : son nom dit
      à quoi elle sert, aucun contrôle ne le garde (G4 ne voit que `lignes_du_registre`). Une ligne RÉÉCRITE sur place
      dans une case de l'empreinte n'est plus trouvée (None) : voir `empreinte_d_une_fiche`, ⑨.
    ⑩ EFFET — Lit le fichier.
    ⑪ TERMINAISON — Rend la main ; lève FileNotFoundError si le fichier manque. Un de mes appels peut-il ne pas
      revenir ? Non.
      [sort: non]
    """
    bonnes = [l for l in lignes_du_registre(chemin)
              if (l.get("id") or "") == strategie and empreinte_d_une_fiche(l) == empreinte]
    return bonnes[-1] if bonnes else None


def cases_ecrites_au_registre(racine, identifiant, colonne):
    """Rend tout ce qu'une case d'une fiche du registre des stratégies a porté, lignes remplacées comprises.

    ① RÔLE — La lecture de l'historique dont a besoin le verrou de l'examen : savoir si une ligne ancienne d'une fiche
      portait une marque que la dernière n'a plus. Elle vit ici, au contrat, parce que la lecture de l'historique est
      réservée au contrat (superviseur R-759 du 05-11-2026 à 09h05, propriété P1, gardée par G4 de
      `tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py`).
    ② CONTEXTE D'APPEL — `_examen_ferme` de programmes/JUGER_UNE_FICHE.py, quand la dernière ligne ne tranche pas.
    ③ ENTRÉE — `racine` : la racine du dépôt · `identifiant` : celui de la fiche · `colonne` : le nom de la case, exemple « bloque_par ».
    ④ CONDITIONS D'ENTRÉE — Celles de `lire_les_fiches`.
    ⑤ SORTIE — UNE valeur : la liste des textes de la case, dans l'ordre du fichier ; vide si la fiche n'y est pas.
      [rend: 1]
    ⑥ TRAITEMENT — lire toutes les lignes par `lignes_du_registre`, garder celles de la fiche (`cle_d_identite`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Ajouter une ligne est le geste normal du registre (R-727) : sans l'histoire, une marque oubliée et une
      marque retirée exprès s'écrivent pareil (superviseur R-759 du 24-12-2026, réserve R1).
    ⑨ CE QUI CLOCHE — Une ligne réécrite sur place, ou une fiche renommée, n'a plus d'histoire ici.
    ⑩ EFFET — Lit le fichier.
    ⑪ TERMINAISON — Rend la main ; lève FileNotFoundError si le fichier manque.
      [sort: non]
    """
    import os as _os
    return [l.get(colonne) or "" for l in lignes_du_registre(_os.path.join(racine, REGISTRE_DES_STRATEGIES))
            if cle_d_identite(l.get("id")) == cle_d_identite(identifiant)]


def fiches_du_registre(chemin):
    """Rend les fiches du registre des stratégies : pour chaque identifiant, la DERNIÈRE ligne écrite (n°83).

    ① RÔLE — LA lecture du registre pour tout programme qui veut savoir ce qu'une stratégie EST aujourd'hui :
      décision de Jean-Luc n°83 du 01-11-2026 à 12h33, « La dernière ligne ajoutée fait foi. Les précédentes restent
      comme historique. »
    ② CONTEXTE D'APPEL — `lire_les_fiches` ; et chaque programme qui trouve le fichier par son propre chemin (le
      cockpit, le juge des stratégies, le radar…) après l'avoir nommé par NOM_DU_REGISTRE_DES_STRATEGIES.
    ③ ENTRÉE — `chemin` : le chemin du fichier du registre.
    ④ CONDITIONS D'ENTRÉE — Celles de `lignes_du_registre`.
    ⑤ SORTIE — UNE valeur : un dictionnaire {identifiant : ligne}, chaque valeur étant la DERNIÈRE ligne qui porte
      cet identifiant, et chaque fiche rangée À LA PLACE DE CETTE DERNIÈRE LIGNE dans le fichier (voir
      `fiches_des_lignes`, ⑤ et ⑧). Exemple réel au 05-11-2026 : 68 fiches pour 69 lignes ; `C5-EI-PARAMS` rend la
      ligne ajoutée par la décision n°53, celle dont la case `entree` vaut « DÉFAUT », et vient en dernier, après
      `C5E10-TP5-SL5`.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire toutes les lignes par `lignes_du_registre` · ② les ranger par `fiches_des_lignes`.
    ⑦ UNITÉ — Des fiches (une par identifiant).
    ⑧ POURQUOI — Voir ① ; pour l'ordre, `fiches_des_lignes`, ⑧.
    ⑨ CE QUI CLOCHE — Voir `fiches_des_lignes`, ⑨.
    ⑩ EFFET — Lit le fichier.
    ⑪ TERMINAISON — Rend la main ; lève FileNotFoundError si le fichier manque.
      [sort: non]
    """
    return fiches_des_lignes(lignes_du_registre(chemin))


def fiches_des_lignes(lignes):
    """Applique LA règle de n°83 à des lignes déjà lues : pour chaque identifiant, la DERNIÈRE ligne fait foi.

    ① RÔLE — Écrire une fois la règle de la décision de Jean-Luc n°83 (01-11-2026, 12h33 : « La dernière ligne
      ajoutée fait foi. Les précédentes restent comme historique. »), pour les programmes qui lisent eux-mêmes le
      fichier avec leur propre lecteur de tableau.
    ② CONTEXTE D'APPEL — `fiches_du_registre`, une fois par appel ; `main` de
      `programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py` et de `programmes/DECLINER_LES_STRATEGIES.py`,
      qui reçoivent le chemin du registre sur leur ligne de commande et le lisent par `COMMUN.lire_csv` (leur lecture
      ratée se dit « lecture ratée de … », une forme que leurs épreuves exigent).
    ③ ENTRÉE — `lignes` : une liste de dictionnaires {colonne : texte}, dans l'ordre du fichier.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un dictionnaire {identifiant : ligne}, chaque valeur étant la DERNIÈRE ligne qui porte
      cet identifiant, et chaque fiche rangée À LA PLACE DE CETTE DERNIÈRE LIGNE : les fiches se suivent dans l'ordre
      où leurs lignes qui font foi se suivent dans le fichier. Exemple réel au 05-11-2026 : 68 fiches pour les 69
      lignes du registre ; `C5-EI-PARAMS` (64e et 69e lignes) rend la ligne ajoutée par la décision n°53, celle dont
      la case `entree` vaut « DÉFAUT », et vient en dernier, après `C5E10-TP5-SL5` (68e ligne).
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque ligne, dans l'ordre du fichier : retirer la fiche déjà rangée sous sa case `id` telle
      qu'elle est écrite, s'il y en a une, puis ranger la ligne sous cette case, en dernière place.
    ⑦ UNITÉ — Des fiches (une par identifiant).
    ⑧ POURQUOI — La valeur : n°83. L'ordre : le registre ne fait qu'ajouter des lignes (R-727), sa seule chronologie
      fiable est donc la place dans le fichier — la case `date_entree_etat` a au moins trois formes et est vide sur
      des lignes (superviseur R-759 du 05-11-2026 à 09h05, D1). Le cockpit lit cette place comme une date (« une
      ligne de vie […] donne l'état civil d'une stratégie à une date ») : la carte QA prend la plus récente, la liste
      des « 6 dernières archivées » les six dernières. Rangée à sa PREMIÈRE apparition (le tour de n°83, avant cette
      réparation), une stratégie qui reçoit une ligne gardait sa vieille place : mesuré le 05-11-2026, une ligne
      ajoutée à C5E10-QA-V1 (objectif +6 %) laissait la carte QA montrer C5E10-OBS-V1, et C1-001 archivée par une
      ligne ajoutée n'entrait pas dans les « 6 dernières archivées ». La place de la fiche est celle de sa ligne qui
      fait foi ; cet ordre vit ICI, jamais chez un lecteur (R-708).
      DEPUIS LE 14-11-2026, LE COCKPIT NE LIT PLUS CETTE PLACE COMME UNE DATE (décision de Jean-Luc du 14-11-2026 à
      11h35, « le cockpit est complètement débile, il ne lit pas la date, mais il lit le positionnement, c'est ça?
      […] C'est donc ça qu'il faut corriger, non? ») : une ligne de jugement ajoutée à une fiche la plaçait « en
      dernier » et changeait la carte QA sans qu'aucun réglage ait changé. Ce qui est RÉCENT se lit désormais dans
      la case `date_entree_etat`, par `ranger_par_date_d_entree` ; la place rendue ici reste l'ordre des fiches,
      et la VALEUR de chaque fiche reste sa dernière ligne (n°83), inchangée.
    ⑨ CE QUI CLOCHE — ① La clé est la case `id` telle qu'écrite : deux graphies d'un même identifiant (une espace en
      trop) feraient deux fiches (mesuré le 05-11-2026 : aucun identifiant du registre ne porte d'espace autour,
      aucun n'est vide). ② Une ligne sans case `id` est rangée sous le texte vide. ③ Le repli du radar
      (`_lire_le_registre` de `programmes/audit_ecosysteme.py`, le soir où ce contrat ne se charge pas, A-250)
      recopie la règle de la VALEUR, pas celle de l'ORDRE : il range à la première apparition. Lu : le radar compte
      et cherche dans ces fiches, il n'en tire aucun « plus récent » ; non éprouvé (au BACKLOG avec X7, le repli sans
      dent).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    fiches = {}
    for ligne in lignes:
        cle = ligne.get("id") or ""
        fiches.pop(cle, None)        # la place de la fiche est celle de sa DERNIÈRE ligne (⑧)
        fiches[cle] = ligne
    return fiches



_JOURS_DE_LA_SEMAINE = ("Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim")   # l'ordre de date.weekday()


def date_d_entree_dans_l_etat(ligne):
    """Lit la case `date_entree_etat` d'une ligne du registre des stratégies : la date, ou la raison de son refus.

    ① RÔLE — Dire, à UN SEUL endroit (R-708 : deux implémentations d'une même chose divergent toujours), le jour où
      une stratégie est entrée dans son état de vie, pour que ce qui est « récent » se lise dans une DATE et non
      dans la place d'une ligne (décision de Jean-Luc du 14-11-2026 à 11h35, « il ne lit pas la date, mais il lit
      le positionnement […] C'est donc ça qu'il faut corriger »).
    ② CONTEXTE D'APPEL — `ranger_par_date_d_entree`, une fois par fiche ; et les épreuves
      tests/EPREUVES_DE_L_ORDRE_PAR_LA_DATE_Sam_14-11-2026.py.
    ③ ENTRÉE — `ligne` : un dictionnaire {colonne : texte}, une ligne du registre ; seule la case
      `date_entree_etat` est lue (colonne 21 du fichier). Exemple réel : la fiche C5E10-OBS-V1 porte « 2026-08-11 ».
    ④ CONDITIONS D'ENTRÉE — `ligne` a une méthode `get`. Une case absente vaut une case vide.
    ⑤ SORTIE — DEUX valeurs : la date en AAAA-MM-JJ, ou None · la raison du refus, ou None quand la date est lue.
      Raisons : « VIDE » · « MAL FORMÉE « … » » · « IMPOSSIBLE « … » » (un 30 février) · « JOUR DE LA SEMAINE FAUX
      « … » ». Mesuré le 14-11-2026 sur les 70 lignes de donnees/cac40_strategies.csv : 61 VIDES, 3 en AAAA-MM-JJ,
      6 en Jjj_JJ-MM-AAAA_HHhMM (Dim_12-07-2026_18h22 rend 2026-07-12), aucune mal formée.
      [rend: 2]
    ⑥ TRAITEMENT — ① lire la case, le texte vide si elle manque · ② vide ou faite d'espaces → « VIDE » · ③ essayer
      la forme AAAA-MM-JJ, puis la forme d'horodatage du projet Jjj_JJ-MM-AAAA_HHhMM, le texte ENTIER devant
      correspondre · ④ aucune des deux → « MAL FORMÉE » · ⑤ construire la date ; si elle n'existe pas →
      « IMPOSSIBLE » · ⑥ forme horodatée : l'heure doit tenir dans une journée, sinon « MAL FORMÉE », et le jour de
      la semaine écrit doit être celui de la date, sinon « JOUR DE LA SEMAINE FAUX » · ⑦ rendre la date.
    ⑦ UNITÉ — Un JOUR du calendrier, AAAA-MM-JJ ; l'heure de la forme horodatée est vérifiée puis IGNORÉE.
    ⑧ POURQUOI — Les deux formes sont celles que le registre porte réellement (mesure en ⑤). Le texte entier doit
      correspondre et le jour de la semaine doit concorder parce qu'une date mal tapée qui serait lue quand même
      se classerait en silence : elle doit être SIGNALÉE, jamais classée au hasard (consigne du lot, 14-11-2026).
      Seul le jour compte : la forme AAAA-MM-JJ ne porte pas d'heure, et comparer une heure à une absence d'heure
      inventerait un ordre.
    ⑨ CE QUI CLOCHE — ① Deux fiches entrées le même jour sont EX AEQUO, même si leurs heures diffèrent ; c'est à
      l'appelant de le dire (voir `ranger_par_date_d_entree`). ② Une espace autour d'une date valide la fait
      refuser (« MAL FORMÉE ») : choix de rigueur, aucun cas au 14-11-2026. ③ La case dit l'entrée dans l'état ;
      rien ne vérifie qu'elle a été mise à jour quand l'état a changé (une ligne ajoutée qui recopie l'ancienne
      date garde l'ancienne date — c'est ce qu'on veut pour une ligne de jugement, pas pour un changement d'état).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; ne lève pas.
      [sort: non]
    """
    import re as _re
    import datetime as _dt
    brut = ligne.get("date_entree_etat") or ""
    if not brut.strip():
        return None, "VIDE"
    jour_ecrit = None
    m = _re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", brut)
    if m:
        a, mo, j = (int(x) for x in m.groups())
    else:
        m = _re.fullmatch(r"(Lun|Mar|Mer|Jeu|Ven|Sam|Dim)_(\d{2})-(\d{2})-(\d{4})_(\d{2})h(\d{2})", brut)
        if not m:
            return None, f"MAL FORMÉE « {brut} »"
        jour_ecrit = m.group(1)
        j, mo, a, hh, mm = (int(m.group(k)) for k in (2, 3, 4, 5, 6))
        if hh > 23 or mm > 59:
            return None, f"MAL FORMÉE « {brut} »"
    try:
        d = _dt.date(a, mo, j)
    except ValueError:
        return None, f"IMPOSSIBLE « {brut} »"
    if jour_ecrit is not None and _JOURS_DE_LA_SEMAINE[d.weekday()] != jour_ecrit:
        return None, f"JOUR DE LA SEMAINE FAUX « {brut} »"
    return d.isoformat(), None


def ranger_par_date_d_entree(fiches):
    """Range des fiches de la plus RÉCENTE à la plus ancienne par leur date d'entrée dans l'état, et met à part celles
    dont la date ne se lit pas.

    ① RÔLE — L'ordre d'AFFICHAGE du registre (quelle fiche occupe une carte, quelles sont « les dernières
      archivées »), écrit une fois (R-708). Il ne touche pas à la VALEUR des fiches : pour l'état d'une fiche, sa
      dernière ligne fait foi (n°83, `fiches_des_lignes`), et cela ne change pas.
    ② CONTEXTE D'APPEL — `carte_strategie` et `bloc_surveillance` de
      programmes/GENERATEUR_COCKPIT_Sam_15-08-2026_21h50.py ; les épreuves
      tests/EPREUVES_DE_L_ORDRE_PAR_LA_DATE_Sam_14-11-2026.py.
    ③ ENTRÉE — `fiches` : une suite de dictionnaires, par exemple les fiches en QA rendues par `fiches_du_registre`.
    ④ CONDITIONS D'ENTRÉE — Chaque élément a une méthode `get`. Une suite vide est acceptée.
    ⑤ SORTIE — DEUX valeurs : ① les GROUPES, une liste de couples (date AAAA-MM-JJ, liste des fiches entrées ce
      jour-là), du jour le plus récent au plus ancien ; un groupe de plus d'une fiche est un EX AEQUO · ② les SANS
      DATE, une liste de couples (fiche, raison rendue par `date_d_entree_dans_l_etat`), dans l'ordre reçu. Mesuré
      le 14-11-2026 sur les fiches en QA du registre : un seul groupe en tête, (2026-08-11, [C5E10-OBS-V1]), puis
      (2026-07-27, [C5E10-QA-V1]), aucun sans date ; sur les 30 fiches archivées : aucun groupe, 30 sans date.
      [rend: 2]
    ⑥ TRAITEMENT — ① pour chaque fiche, lire sa date par `date_d_entree_dans_l_etat` · ② sans date → la mettre à
      part avec sa raison · ③ sinon la ranger sous sa date · ④ trier les dates de la plus récente à la plus ancienne.
    ⑦ UNITÉ — Des fiches ; des jours du calendrier.
    ⑧ POURQUOI — Le cockpit lisait la PLACE d'une fiche comme une date : mesuré par le relecteur de la branche
      v7-E4 (note echanges/A_RELIRE_E4.md, D2), une ligne de jugement ajoutée à C5E10-QA-V1 faisait passer la
      carte QA de C5E10-OBS-V1 à C5E10-QA-V1 sans qu'aucun réglage ait changé, et C1-002, archivée en mars 2026,
      entrait dans les « 6 dernières archivées ». Les SANS DATE sont rendus à part, jamais rangés : les classer
      par leur place, ou en tête, ou en queue, serait les classer au hasard ; l'appelant doit les SIGNALER.
      Les EX AEQUO sont rendus ensemble pour la même raison : aucun ordre interne n'est inventé.
    ⑨ CE QUI CLOCHE — ① À l'intérieur d'un groupe et parmi les sans date, les fiches gardent l'ordre reçu, qui est
      celui du fichier : cet ordre n'a pas de sens et ne doit servir qu'à les ÉNUMÉRER, jamais à en choisir une.
      ② Au 14-11-2026, aucune fiche archivée n'a de date (mesure en ⑤) : « les dernières archivées » ne peuvent
      être montrées qu'une fois les dates remplies — question à Jean-Luc dans echanges/A_RELIRE.md.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; ne lève pas.
      [sort: non]
    """
    par_jour = {}
    sans_date = []
    for fiche in fiches:
        jour, raison = date_d_entree_dans_l_etat(fiche)
        if jour is None:
            sans_date.append((fiche, raison))
        else:
            par_jour.setdefault(jour, []).append(fiche)
    return [(jour, par_jour[jour]) for jour in sorted(par_jour, reverse=True)], sans_date


def lire_les_fiches(racine):
    """Rend les fiches du registre des stratégies d'une racine : {identifiant : DERNIÈRE ligne} (n°83).

    ① RÔLE — Le chemin le plus court pour un programme qui tourne au dépôt : la racine suffit.
    ② CONTEXTE D'APPEL — Les programmes et les épreuves qui lisent le registre sous `donnees/` d'une racine (le teneur
      de positions, l'épreuve de l'arrivée des signaux, l'épreuve du registre…).
    ③ ENTRÉE — `racine` : la racine du dépôt ou d'une copie qui en garde l'arborescence.
    ④ CONDITIONS D'ENTRÉE — `<racine>/donnees/cac40_strategies.csv` existe (REGISTRE_DES_STRATEGIES).
    ⑤ SORTIE — UNE valeur : celle de `fiches_du_registre`.
      [rend: 1]
    ⑥ TRAITEMENT — Joindre REGISTRE_DES_STRATEGIES à la racine, appeler `fiches_du_registre`.
    ⑦ UNITÉ — Des fiches.
    ⑧ POURQUOI — La forme prescrite par le superviseur R-759 du 05-11-2026 (défaut 3) : `lire_les_fiches(racine)` →
      {id : DERNIÈRE ligne}.
    ⑨ CE QUI CLOCHE — Ne cherche pas la copie à plat (voir `chemin_du_registre`) : un programme qui tourne aussi à
      plat passe par `chemin_du_registre` puis `fiches_du_registre`.
    ⑩ EFFET — Lit le fichier.
    ⑪ TERMINAISON — Rend la main ; lève FileNotFoundError si le fichier manque.
      [sort: non]
    """
    import os as _os
    return fiches_du_registre(_os.path.join(racine, REGISTRE_DES_STRATEGIES))


def cle_d_identite(identifiant):
    """Rend la forme sous laquelle deux identifiants de fiche se comparent : sans espaces autour, casse ignorée.

    ① RÔLE — La seule comparaison d'identifiants de fiche du projet (R-708) ; `identite_de_la_fiche` s'en sert.
    ② CONTEXTE D'APPEL — `identite_de_la_fiche`, une fois par identifiant du registre et une fois pour le nom cherché.
    ③ ENTRÉE — `identifiant` : un texte.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte comparable.
      [rend: 1]
    ⑥ TRAITEMENT — `str(identifiant).strip().casefold()`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecteur neuf du lot B, tour 4, N1 MAJEUR (11-11-2026) : « C5-ETENDU-10 » suivi d'une espace, ou en
      minuscules, faisait tomber le regard à zéro sur la même hypothèse.
    ⑨ CE QUI CLOCHE — Les espaces insécables, tirets typographiques et autres variantes Unicode ne sont pas ramenés
      (non éprouvé, relecteur de B2).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return str(identifiant).strip().casefold()


def identite_de_la_fiche(racine, fiche_id, fiches=None):
    """Rend la FORME CANONIQUE d'un identifiant de fiche : l'identifiant tel qu'il figure au registre des stratégies.

    ① RÔLE — Le SEUL endroit où un identifiant écrit devient canonique (superviseur R-759 du 11-11-2026, 23h32, point
      4.1) ; chaque lecture d'un fichier qui nomme une fiche (déclarations, registre des essais) passe par lui.
    ② CONTEXTE D'APPEL — `declarations_du_fichier`, `declaration_de_la_fiche` ; le registre des essais
      (`TENIR_LE_REGISTRE_DES_ESSAIS`, à l'écriture et à la lecture) ; la porte du juge (agent J).
    ③ ENTRÉE — `racine` · `fiche_id` : le nom écrit · `fiches` : {identifiant : ligne} du registre déjà lu
      (`lire_les_fiches`), ou None pour le lire.
    ④ CONDITIONS D'ENTRÉE — `donnees/cac40_strategies.csv` sous la racine (si `fiches` est None).
    ⑤ SORTIE — DEUX valeurs : l'identifiant tel qu'écrit au registre, ou None ; et la raison (vide s'il est rendu).
      [rend: 2]
    ⑥ TRAITEMENT — ① pas un texte, ou vide → None · ② lire le registre (illisible → None) · ③ les identifiants dont la
      `cle_d_identite` est celle du nom : aucun → None (INCONNU) ; plusieurs → None (ambigu) ; un → le rendre.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un nom mal écrit faisait une fiche nouvelle, sans regard ni essai (N1 ; D1, D2, D5 du relecteur de
      B2). R-505 : « toute version essayée compte comme un essai et comme une stratégie à part entière » (n°25,
      A-666) : elle a sa ligne au registre. Un identifiant inconnu est INCONNU, jamais une fiche vide (A-226).
    ⑨ CE QUI CLOCHE — ① Aucun préfixe n'est admis : « CALIBRAGE:X » est inconnu (le calibrage est un genre,
      GENRES_D_ESSAI). ② `C5-ETENDU-10`, nom de la stratégie de production (R-201), n'est pas au registre : il est
      inconnu ici ; quel identifiant porte C5 est la question J4 pour Jean-Luc.
    ⑩ EFFET — Lit un fichier si `fiches` est None.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not isinstance(fiche_id, str) or not fiche_id.strip():
        return None, "fiche non nommée : %r" % (fiche_id,)
    if fiches is None:
        try:
            fiches = lire_les_fiches(racine)
        except (OSError, ValueError) as ex:
            return None, "registre des stratégies illisible : %s" % ex
    trouvees = [i for i in fiches if cle_d_identite(i) == cle_d_identite(fiche_id)]
    if not trouvees:
        return None, "fiche « %s » inconnue du registre des stratégies" % fiche_id
    if len(trouvees) > 1:
        return None, "fiche « %s » ambiguë au registre des stratégies : %s" % (fiche_id, ", ".join(trouvees))
    return trouvees[0], ""


def declarations_du_fichier(racine):
    """Rend TOUTES les lignes de `donnees/DECLARATIONS_DATEES.csv`, dans l'ordre du fichier, chaque `fiche_id` sous sa
    forme canonique.

    ① RÔLE — LA lecture du fichier des déclarations (R-708) : `declaration_de_la_fiche` et la lignée du registre des
      essais lisent par elle.
    ② CONTEXTE D'APPEL — `declaration_de_la_fiche` ; `TENIR_LE_REGISTRE_DES_ESSAIS.lignee_de_la_fiche` et
      `bilan_de_la_fiche`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe, en UTF-8, son en-tête est exactement DECLARATION_DATEE, ou la forme
      d'avant le repère du soir (DECLARATION_DATEE_AVANT_LE_REPERE, A-1374) ; le registre des stratégies existe.
    ⑤ SORTIE — UNE valeur : la liste des lignes, des dictionnaires {champ : texte} (copies), `fiche_id` canonique.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire par `csv.DictReader` · ② refuser un en-tête hors contrat ; la forme d'avant le repère est
      acceptée, sa case `repere_du_soir` lue vide (10-12-2026) · ③ pour chaque ligne,
      `identite_de_la_fiche` : un identifiant inconnu, vide ou ambigu LÈVE, en nommant la ligne.
    ⑦ UNITÉ — Des lignes du fichier.
    ⑧ POURQUOI — Superviseur R-759 du 11-11-2026, 23h32, point 4.2 : « chaque LECTURE de fichier rend des identifiants
      déjà canoniques » ; « une entrée dont l'identifiant est inconnu est un DÉFAUT du fichier », jamais ignorée (D5 du
      relecteur de B2). Avant, `declaration_de_la_fiche` comparait à l'octet (relecteur de B2, D1 et D6c).
      LA FORME D'AVANT LE REPÈRE (décision de Jean-Luc du 10-12-2026 à 12h55, A-1374, qui ouvre le contrat pour UNE
      case) : `declaration_engagee` et la porte du juge relisent le fichier tel qu'il était au commit d'un regard
      passé, avant cette case ; le refuser rendrait illisible toute déclaration ancienne.
    ⑨ CE QUI CLOCHE — Le fichier est lu en entier à chaque appel (il est petit : une ligne par déclaration).
    ⑩ EFFET — Lit deux fichiers.
    ⑪ TERMINAISON — Rend la main ; lève FileNotFoundError (fichier absent) ou ValueError (en-tête, identifiant).
      [sort: non]
    """
    import csv as _csv
    import os as _os
    with open(_os.path.join(racine, DECLARATIONS_DATEES), encoding="utf-8-sig", newline="") as f:
        lecteur = _csv.DictReader(f)
        lignes = [dict(l) for l in lecteur]
        if lecteur.fieldnames not in (DECLARATION_DATEE, DECLARATION_DATEE_AVANT_LE_REPERE):
            raise ValueError(f"{DECLARATIONS_DATEES} : en-tête hors contrat DECLARATION_DATEE ({lecteur.fieldnames})")
    # LA FORME D'AVANT LE REPÈRE (A-1374) : la case manque, elle se lit vide — jamais inventée.
    # Une ligne écrite sans la case (ligne sans repère, `ligne_csv_de_la_declaration`) se relit None : vide aussi.
    for ligne in lignes:
        ligne["repere_du_soir"] = ligne.get("repere_du_soir") or ""
    if not lignes:
        return []
    fiches = lire_les_fiches(racine)
    for numero, ligne in enumerate(lignes, 2):          # la ligne 1 est l'en-tête
        canon, raison = identite_de_la_fiche(racine, ligne.get("fiche_id"), fiches)
        if canon is None:
            raise ValueError(f"{DECLARATIONS_DATEES}, ligne {numero} : {raison}")
        ligne["fiche_id"] = canon
    return lignes


def fenetre_du_regard_unique():
    """Rend la fenêtre du regard unique par défaut, après avoir confronté ses bornes à leur empreinte figée.

    ① RÔLE — LA lecture de FENETRE_DU_REGARD_UNIQUE (R-708) : `JUGE_DES_STRATEGIES.jouer` l'appelle pour savoir si une
      séance jouée exige le reçu d'une inscription au registre des essais.
    ② CONTEXTE D'APPEL — `JUGE_DES_STRATEGIES._garde_du_regard_unique`, à chaque `jouer` ; l'épreuve du regard unique.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le couple (début, fin), textes AAAA-MM-JJ, bornes comprises.
      [rend: 1]
    ⑥ TRAITEMENT — ① écrire « début..fin » · ② SHA-256, 16 premiers caractères · ③ différent de
      EMPREINTE_DE_LA_FENETRE_DU_REGARD_UNIQUE → lever.
    ⑦ UNITÉ — Des jours.
    ⑧ POURQUOI — Une borne retouchée en passant (« 2000 » devenu « 2010 ») rétrécirait la garde sans que rien rougisse ;
      l'empreinte figée exige de changer DEUX choses ensemble, et le dit (superviseur GITHUB, réponse 2a : « une
      empreinte figée comme FICHIERS_DE_COURS_FIGES. Cela attrape l'accident »).
    ⑨ CE QUI CLOCHE — ① Un auteur qui change les deux passe : la garde est écrite dans la version qu'elle garde (M3 du
      superviseur GITHUB) ; le contrôle « la fenêtre de la version CONTIENT celle de main » est au pas 7, côté circuit,
      non fait (GitHub, hors mission). ② Le cas 2 de R-505 n'a pas de fenêtre propre (J1 GITHUB, en attente).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError si l'empreinte ne tient pas.
      [sort: non]
    """
    import hashlib as _hashlib
    texte = "%s..%s" % FENETRE_DU_REGARD_UNIQUE
    if _hashlib.sha256(texte.encode("utf-8")).hexdigest()[:16] != EMPREINTE_DE_LA_FENETRE_DU_REGARD_UNIQUE:
        raise ValueError("fenêtre du regard unique %s : son empreinte n'est plus %s — une borne a changé sans elle"
                         % (texte, EMPREINTE_DE_LA_FENETRE_DU_REGARD_UNIQUE))
    return FENETRE_DU_REGARD_UNIQUE


# LES MESUREURS DE LA PORTE DU JUGE — les mesures que la grille de R-505 attend de l'extérieur (`mesures_externes` de
# `MODULE_JUGEMENT.grille_de_validation`), et QUI les prend : {clé de la mesure : « MODULE.fonction » ou None}. Une clé à
# None n'a pas encore d'auteur : la porte ne la passe pas, la grille rend le contrôle INCONNU et le nomme. Chaque fonction
# nommée reçoit (racine, fiche, ops) et rend (mesure ou None, raison). DÉCLARÉS ICI ET LUS PAR LA PORTE, jamais un
# dictionnaire du module de la porte que l'appelant remplace (relecteur J, D4 ; superviseur J du 12-11-2026, réponse 3d :
# « V2 ne doit plus exister QUE par une mutation globale. Ce n'est pas une défense : la réassignation reste possible »).
# Un futur auteur se branche en écrivant son nom ICI, dans un commit — le chemin qui se relit.
MESUREURS_DU_JUGE = {
    "kelly": "JUGER_UNE_FICHE._kelly",   # R-505 ⑨ : le Kelly entier sur les gains réels nets (lu par J)
    "voisins": None,            # R-505 ⑩ : les 26 voisins à ±10 % — lot du voisinage (v7-voisinage)
    "frais_doubles": None,      # R-505 ⑩ : courtage et taxe × 2 — sans auteur
    "gain_un_jeton": None,      # Q-G2 — sans auteur
    "creux_un_jeton": None,     # Q-G2 — sans auteur
    # R-505 v2, étape 5, contrôle 5 (A-1093 ; seuil 0,30 figé par A-1157) : BRANCHÉ le 03-12-2026 (lot M1FUS3). Le
    # calcul `MODULE_SURAPPRENTISSAGE.mesurer_le_surapprentissage` (CSCV) prend la matrice séances × versions des 70 % ;
    # elle existe depuis le lot SERIESK (les séries quotidiennes de toutes les versions jouées, posées par J1PREP au
    # chemin SERIES_DES_VERSIONS_ENVOYEES) — la raison de l'absence d'auteur (A-1071, W2b) est levée. Le mesureur lit
    # ces séries, coupées à la frontière 70/30, et divise chaque gain par la mise d'un jeton (son ⑨ : l'unité diffère
    # de celle du banc B2 — question à Jean-Luc).
    "surapprentissage": "JUGER_UNE_FICHE._surapprentissage",
    # R-505 v2, étape 5, contrôle 1 (A-1095 ; A-1152 du 02-12-2026 : N = nombre de groupes ; A-1385 du 10-12-2026 :
    # V = 1/(T − 1), la variance du Sharpe sous le pur hasard, et non plus V sur les groupes ; A-1156 :
    # le calcul publié CONFIRMÉ sur le banc B2) : le calcul existe (`MODULE_JUGEMENT.mesurer_le_sharpe_degonfle_par_groupes`,
    # groupes par `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.regrouper_en_disant_la_methode` depuis le 09-12-2026 : ONC
    # plafonné à 30, A-1166 ; la garde « même partition au plafond et à sa moitié » d'A-1173 est RETIRÉE — mesurée sur
    # le banc B2 (26 refus dont 11 sur des partitions justes, 14 effondrées sur 17 laissées passer) — et remplacée par
    # le repli Bonferroni quand ONC lève ou atteint plafond − 1, la méthode étant rendue au verdict ; sinon, lot
    # ONC-ECLATE du 09-12-2026, chaque groupe d'ONC éclaté par les liens significatifs, Spearman et chevauchement). TOUJOURS SANS AUTEUR (lot M1FUS3, 03-12-2026) — ARRÊT SUR UNE QUESTION À JEAN-LUC : le calcul confirmé
    # (banc B2, `BANC_DES_STRATEGIES_SIMULEES`, et ③ de `MODULE_SHARPE_DEGONFLE.sharpe_degonfle_par_groupes` : séries
    # « alignées sur les MÊMES séances » que la version jugée) prend le Sharpe de chaque groupe sur les 30 % de TOUTES
    # les versions envoyées ; la porte juge UNE fiche, sous UN reçu de regard, et la garde du regard unique
    # (`JUGE_DES_STRATEGIES._garde_du_regard_unique`) refuse de jouer les 30 % d'une autre fiche sous ce reçu. Brancher
    # demande soit que la porte juge en UN appel toutes les versions d'un même envoi (un regard par version), soit de
    # mesurer V sur les 70 % (écart au banc qui a fondé A-1156). Aucun des deux n'est décidé.
    # BRANCHÉ le 03-12-2026 (lot M1FUS4 ; décision du Chat par délégation A-1160, A-1184, à 09h50, l'option 1 : « la
    # porte juge EN UN SEUL APPEL toutes les versions d'un même envoi », un reçu pour l'envoi, les 30 % joués pour chaque
    # version, un verdict par version ; l'option 2, l'écart des Sharpe sur les 70 %, est écartée : moins prudente, et
    # elle s'écarte du banc qui a fondé A-1156). Le mesureur ne mesure QUE dans `JUGER_UNE_FICHE.juger_un_envoi`, qui
    # lui passe les rendements des 30 % de toutes les versions et leurs groupes (MESURES_D_UN_ENVOI) ; appelé par
    # `juger_une_fiche` (une fiche seule), il rend None et sa raison : le contrôle 1 est alors INCONNU.
    "sharpe_degonfle": "JUGER_UNE_FICHE._sharpe_degonfle",
}
# LES MESURES QUI PORTENT SUR UN ENVOI ENTIER (lot M1FUS4) : leur mesureur reçoit en plus `envoi=` (les données de
# toutes les versions de l'envoi) ; sans lui, il rend None et sa raison.
MESURES_D_UN_ENVOI = ("sharpe_degonfle",)

# LES SEUILS DE R-505 VERSION 2 QUE LE REGISTRE NE PORTE PAS ENCORE (lot L3 du plan R505, 27-11-2026) — un fichier de
# données UNIQUE, lu par `MODULE_JUGEMENT.table_des_seuils_en_attente`, que la porte du juge (`JUGER_UNE_FICHE`) pose
# PAR-DESSUS la table du REGISTRE. Plusieurs clés (CLES_DES_SEUILS_EN_ATTENTE ci-dessous) ; la première, `surapprentissage_maximum`, le seuil de la probabilité de
# surapprentissage, 0,05 au départ (décision de Jean-Luc du 27-11-2026 à 18h53, A-1093), FIGÉ à 0,30 le 02-12-2026 à
# 17h20 (« Ok pour le 1, figé le 0,30 », A-1157 ; porté au fichier par le lot M1FUS9), le REGISTRE portant 0,30 au titre
# de la version 1 (n°109). Raison : le mandat L3 exige ce seuil « lu à UN seul endroit […] jamais en dur dans le
# code » avant l'installation. À L'INSTALLATION de R-505 v2 au REGISTRE (étape I1) : la ligne passe au REGISTRE, le
# fichier part en archives/ sous un nom qui dit pourquoi, sa lecture sort de la porte (R-708). Les colonnes sont celles
# d'une ligne de la table « LES SEUILS DE CETTE LOI » (clé, valeur, sens, source), lues de la même façon par
# `MODULE_JUGEMENT.seuil_de_la_loi`. Une clé qui n'est pas listée ici est REFUSÉE : ce fichier n'est pas une grille
# (la grille unique des critères est le lot L4).
# LES GAINS QUOTIDIENS DES VERSIONS ENVOYÉES AU JUGE (réunion I1 du plan R505, 28-11-2026 ; contradiction C3 de la
# relecture V2) : une ligne par (version, séance), gains en euros mesurés sur les 70 %, colonnes SERIE_D_UNE_VERSION_ENVOYEE.
# ÉCRIVAIN (lot SERIESK, 28-11-2026) : la moulinette, `JOUER_LES_VERSIONS.series_des_versions`, à côté de chaque fichier
# de tranche (`chemin_des_series_a_cote`), par une fabrication UNIQUE : `MODULE_COURBE_DU_COMPTE.courbe_du_compte`, champ
# `gains_eur` (gain du compte de chaque séance, valorisé chaque soir à la clôture, frais le jour de la vente — la méthode
# de l'expert du 14-11-2026) ; l'assemblage des tranches les réunit à côté du fichier assemblé. Les MÊMES colonnes
# partout : SERIE_D_UNE_VERSION_ENVOYEE est l'en-tête de chaque morceau ET de l'assemblé. FORME CREUSE : une ligne par
# séance où la version tient une position ; LE CALENDRIER EST L'UNION DES DATES (le lecteur l'établit ainsi) : une
# séance où aucune version ne tient de position s'écrit par une ligne à 0 de la première version qui a des opérations
# (gain nul exact, rien n'est inventé). Une version sans aucune opération terminée n'a AUCUNE ligne (série nulle,
# exclue de la corrélation : expert du 14-11, ligne 64). Aucune date à la frontière 70/30 ni après : l'écrivain refuse,
# et le lecteur refuse quand on lui donne la frontière. Les gains s'écrivent par repr() (le flottant exact, relu à
# l'identique).
# LES SÉRIES VONT AU JUGE EN MORCEAUX, POSÉS UNE FOIS (décision de Jean-Luc A-1294, option ① ; conception du superviseur
# R-759 du 05-12-2026 à 00h50, jugée « DE FOND », PLAN_R505/preuves/SUPERVISEUR_SERIES.md). AVANT : l'assemblé (195 Mo
# pour les 3 150 versions d'IND-001-RETEST E01) était recopié ENTIER sous chaque version envoyée au juge, 131 fois, alors
# qu'il dépasse à lui seul la limite de 100 Mo par fichier de GitHub. DEPUIS : les morceaux sont les séries À CÔTÉ DES
# TRANCHES, dans la chaîne posée sur main (`CHAINE_<STRATÉGIE>_<ESSAI>/e2/tranche_<k>_SERIES_QUOTIDIENNES.csv`, chemin
# calculé par `chemin_des_series_a_cote` du fichier témoigné « 2-tranche-<k> » au journal de la chaîne, jamais en dur) ;
# l'assemblé reste dans la copie de la moulinette et NE PART PAS sur main (la seule exclusion, faite par
# `PREPARER_J1PREP.fichiers_de_la_chaine_a_poser` ; le journal ne témoigne d'aucun fichier de séries, il ne ment donc
# pas). Mesure du superviseur : l'en-tête du morceau 0 puis le corps (sans sa ligne d'en-tête) de chaque morceau, dans
# l'ordre de k, redonne l'assemblé OCTET POUR OCTET (sha256 5e683ad9… pour IND-001-RETEST E01) : le lecteur du juge lit
# donc exactement les mêmes octets qu'avant, et aucun chiffre ne peut changer.
# LE CHEMIN PAR VERSION (SERIES_DES_VERSIONS_ENVOYEES, INCHANGÉ) PORTE DÉSORMAIS UN RELEVÉ DES MORCEAUX de quelques Ko,
# colonnes RELEVE_DES_MORCEAUX, les mêmes octets pour chaque version de l'envoi. Il est gardé parce qu'il n'est pas QUE
# de la donnée (piège P-A du superviseur) : `TENIR_LE_REGISTRE_DES_ESSAIS.commit_j1prep` et
# `JUGER_UNE_FICHE._series_fixees_au_commit_j1prep` repèrent le commit J1PREP par « le premier commit qui a AJOUTÉ ce
# chemin », défense contre les attaques T8 et A4 ; le reçu du regard épingle son empreinte (champ `octets`). Le relevé
# fixé au commit J1PREP fixe à son tour chaque morceau par son sha256 COMPLET (piège P-B).
# UN SEUL ÉCRIVAIN DU RELEVÉ : `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.ecrire_le_releve_des_morceaux` (appelé par
# `PREPARER_J1PREP.preparer` et par l'étape « juger » de `ENCHAINER_LA_MOULINETTE`) ; UN SEUL LECTEUR :
# `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.lire_le_releve_des_morceaux` (le relevé) et `lire_les_series_d_un_envoi` (les
# séries, relevé vérifié). Sans relevé, k est INCONNU.
SERIES_DES_VERSIONS_ENVOYEES = "donnees/SERIES_DES_VERSIONS_ENVOYEES_AU_JUGE/{fiche_id}.csv"
SERIE_D_UNE_VERSION_ENVOYEE = ["id_version", "date", "gain_eur"]
SUFFIXE_DES_SERIES_A_COTE = "_SERIES_QUOTIDIENNES.csv"
# LE RELEVÉ DES MORCEAUX (A-1294 ; superviseur R-759 du 05-12-2026, §1 point 3), au chemin SERIES_DES_VERSIONS_ENVOYEES :
# une ligne par morceau, écrites dans l'ordre de k.
#   chaine       : le dossier de la chaîne, relatif à la racine (« CHAINE_IND-001-RETEST_E01 ») ; le même sur toutes
#                  les lignes ;
#   n            : le nombre de morceaux (= le nombre de témoins « 2-tranche-* » du journal) ; le même partout ;
#   k            : le rang du morceau, entier de 0 à n − 1, chacun une fois ;
#   fichier      : le chemin du morceau, relatif à la chaîne (« e2/tranche_0_SERIES_QUOTIDIENNES.csv ») ;
#   octets       : sa taille en octets ;
#   sha256       : son sha256 complet, 64 caractères hexadécimaux ;
#   sha256_reuni : le sha256 du flux « en-tête du morceau 0 + corps des morceaux 0 … n − 1 dans l'ordre de k »,
#                  c'est-à-dire de l'assemblé ; le même sur toutes les lignes (5e683ad9… pour IND-001-RETEST E01).
RELEVE_DES_MORCEAUX = ["chaine", "n", "k", "fichier", "octets", "sha256", "sha256_reuni"]
# LA TAILLE MAXIMALE D'UN FICHIER POSÉ SUR MAIN (A-1294 ; superviseur, §1 point 5 ④), en OCTETS : 50 Mio = 52 428 800.
# GitHub avertit à 50 Mio et refuse un fichier de 100 Mio. `PREPARER_J1PREP.preparer` refuse un morceau qui ne reste pas
# SOUS cette taille, AVANT toute écriture. Ce qui fixe la taille d'un morceau : les versions par tranche (DECOUPER) ×
# environ 62 Ko par version (mesure du superviseur sur IND-001-RETEST E01 : 195 315 931 octets ÷ 3 150 versions).
TAILLE_MAXIMALE_D_UN_FICHIER_POSE = 50 * 1024 * 1024


def chemin_des_series_a_cote(f_resultats):
    """Rend le chemin du fichier des séries quotidiennes écrit à côté d'un fichier de résultats de la moulinette.

    ① RÔLE — Nommer UNE fois (R-708 : deux écritures d'une même chose divergent toujours) le fichier des séries que
      JOUER écrit et que l'assemblage réunit (lot SERIESK, 28-11-2026) ; depuis A-1294 (05-12-2026), les séries À CÔTÉ
      DES TRANCHES sont les MORCEAUX que le juge lit, relevés au chemin SERIES_DES_VERSIONS_ENVOYEES.
    ② CONTEXTE D'APPEL — `JOUER_LES_VERSIONS.main` et `assembler` ; `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.calibrer_sur_c5`
      et `morceaux_temoignes` (la liste des morceaux d'une chaîne, pour l'écrivain du relevé, PREPARER_J1PREP et la
      porte du juge) ; `PREPARER_J1PREP` (l'assemblé, comparé puis laissé hors de main) ; les épreuves.
    ③ ENTRÉE — `f_resultats` : le chemin d'un fichier de résultats ou de tranche (exemple réel de l'enchaîneur :
      `CHAINE_C5E10-OBS-V1_E01/e2/tranche_0.csv`).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le chemin, même dossier, « .csv » final remplacé par SUFFIXE_DES_SERIES_A_COTE
      (`…/e2/tranche_0_SERIES_QUOTIDIENNES.csv`).
      [rend: 1]
    ⑥ TRAITEMENT — retirer « .csv » s'il termine le nom, ajouter le suffixe.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les séries suivent leur fichier de résultats : une tranche, ses séries ; un assemblage, les siennes.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    base = f_resultats[:-4] if f_resultats.endswith(".csv") else f_resultats
    return base + SUFFIXE_DES_SERIES_A_COTE
SEUILS_EN_ATTENTE_DU_REGISTRE = "donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv"
SEUIL_EN_ATTENTE = ["cle", "valeur", "sens", "source"]
# Lot W2c (27-11-2026) : les deux seuils de la ressemblance pour la mise en service (A-791, étape 6 ⑤), lus par
# programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py ; la table de R-505 v2 les porte en prose sur la ligne « ressemblance ».
# Lot L3-FIX (27-11-2026) : `sharpe_degonfle_risque_maximum`, le risque maximal du contrôle 1 (Sharpe dégonflé, N = k),
# 0,05 SANS division par k (BACKLOG A-1095, corrigée le 27-11-2026 à 21h19) ; une clé à part parce que
# `seuil_de_preuve` (0,05 ÷ k) sert encore au calcul « gain > 0 » (affiché en cas 2, condition en cas 1), au minimum
# d'observations et aux époques ; le contrôle 2 (jour au hasard) lit `seuil_du_hasard`, 0,05 ÷ k, inchangé.
# Lot W2b (27-11-2026) : `puissance_visee`, la puissance de l'analyse de puissance du contrôle 4 (A-1071 ; R-505 v2,
# « À PRÉCISER » ⑦ : 80 %), lue par `MODULE_COURBE_DU_COMPTE.puissance_visee` ; la table de la loi n'en a pas de ligne.
# Lot I1FIX3 (29-11-2026) : `tirages_du_hasard_maximum`, le plafond du nombre de tirages du contrôle 2, 1 000 000 ; au-delà,
# INCONNU (décision de Jean-Luc du 28-11-2026 à 22h57, A-1133), lu par `MODULE_CONTROLE_2_DU_HASARD.plafond_des_tirages`.
# Lot M1FUS10 (03-12-2026, exigence B1 du superviseur R-759) : `refutation_borne_haute`, le niveau de la voie RÉFUTÉE
# (« 0,05 (fourchette à 95 %, sur la courbe au jour le jour) » de la table du corps de R-505 v2 ; décision de Jean-Luc
# A-1074, 27-11-2026 à 15h09, « Ok, je confirme donc les 4 verdicts » ; DÉL-D40) : la table du REGISTRE (version 1) ne
# la porte pas, et sans elle RÉFUTÉE était inatteignable par la porte réelle (les épreuves l'atteignaient par leur table
# synthétique). Lue par `MODULE_JUGEMENT.grille_de_validation` (seuil_de_la_loi).
# Lot E4-2 (05-12-2026 ; A-1301, superviseur R-759 du 05-12-2026, condition ⑦) : `hasard_filtre_large_70`, la LARGEUR du
# filtre large du jour au hasard sur les 70 % (ligne E4-2 de la grille). Sa valeur est « EN ATTENTE DU BANC (A-1301) »
# jusqu'à ce que `BANC_DES_STRATEGIES_SIMULEES --fixer-la-largeur` l'écrive (le seul écrivain) ; lue par
# `MODULE_CONTROLE_2_DU_HASARD.largeur_du_filtre_large`, qui la refuse tant qu'elle n'est pas un nombre — le tri
# s'arrête alors (code 1). La clé et sa ligne entrent dans le MÊME commit : une clé du contrat absente du fichier, ou
# l'inverse, rend TOUTES les clés « ILLISIBLE » (`MODULE_JUGEMENT.table_des_seuils_en_attente`), donc tout le juge
# INCONNU.
CLES_DES_SEUILS_EN_ATTENTE = ("surapprentissage_maximum", "ressemblance_correlation_minimum",
                              "ressemblance_chevauchement_minimum", "sharpe_degonfle_risque_maximum",
                              "puissance_visee", "tirages_du_hasard_maximum", "refutation_borne_haute",
                              "hasard_filtre_large_70")
# A-1388 (décision de Jean-Luc du 10-12-2026 à 23h26, « 1 mais documente en auto portant ») : la perte supposée quand le
# cours d'une action détenue disparaît. Seule valeur admise : « stop » (vendue au STOP de la stratégie dès la première
# séance manquante). Lue par JUGE_DES_STRATEGIES.regle_du_pire. Ajoutée À PART pour ne pas changer la ligne précédente.
CLES_DES_SEUILS_EN_ATTENTE += ("pire_cours_manquant",)
# LA SEULE VALEUR ADMISE DE « pire_cours_manquant » (A-1388) : toute autre valeur fait refuser le test du pire (dit).
PIRE_COURS_MANQUANT_ADMIS = ("stop",)


def declaration_de_la_fiche(racine, fiche_id, avant):
    """Rend la déclaration datée d'une fiche qui fait foi pour un regard : la dernière écrite AVANT lui (R-505 ①).

    ① RÔLE — Retenir, parmi les lignes rendues par `declarations_du_fichier` (LA lecture du fichier), celle qui fait foi. R-505 ① : « Exiger la déclaration
      datée, écrite avant le regard, sinon rendre NON JUGEABLE en nommant le champ qui manque ». Cette fonction trouve
      la ligne ; `champs_de_la_declaration_manquants` nomme ce qui manque.
    ② CONTEXTE D'APPEL — Le 05-11-2026 : l'épreuve du lot C seule (tests/EPREUVES_DES_CONTRATS_DE_LA_LOI_Jeu_05-11-2026.py).
      Destinée au juge (lot JG) et aux épreuves du lot P0D, qui ne relisent jamais ce fichier à leur façon (R-708).
    ③ ENTRÉE — `racine` : la racine du dépôt ou d'une copie qui en garde l'arborescence. `fiche_id` : un identifiant
      du registre des stratégies (« C5E10-QA-V1 » ; « c5e10-qa-v1 » ou « C5E10-QA-V1 » suivi d'une espace se ramènent à
      lui par `identite_de_la_fiche`). `avant` : la date du regard, texte ISO AVEC son
      décalage horaire (« 2026-11-20T20:00:00+01:00 ») — sans valeur par défaut : une lecture sans date de regard
      prendrait une déclaration écrite après lui.
    ④ CONDITIONS D'ENTRÉE — Celles de `declarations_du_fichier` (le registre des stratégies n'est lu que si le fichier
      porte au moins une ligne).
    ⑤ SORTIE — UNE valeur : la ligne retenue, un dictionnaire {champ : texte}, `fiche_id` canonique, ou None si la fiche
      n'a aucune déclaration datée strictement avant `avant`, ou si elle est inconnue du registre des stratégies. Exemple réel au 05-11-2026 : None pour toute fiche, le fichier
      n'ayant que son en-tête.
      [rend: 1]
    ⑥ TRAITEMENT — ① `declarations_du_fichier` (identifiants canoniques ; en-tête ou identifiant faux → lève) · ③ lire
      `avant` en date avec décalage · ③bis forme canonique de `fiche_id` (inconnue → None) · ④ parcourir les lignes de
      la fiche dans l'ordre du fichier, lire la date de chacune, et
      garder la DERNIÈRE dont la date précède strictement `avant` · ⑤ la rendre.
    ⑦ UNITÉ — Des lignes du fichier ; les dates sont des instants, comparés avec leur décalage.
    ⑧ POURQUOI — La dernière ligne dans l'ORDRE DU FICHIER, comme pour le registre (n°83 : le fichier ne fait
      qu'ajouter, sa place est sa chronologie) ; parmi celles écrites AVANT le regard (R-505 ① : « écrite avant le
      regard »), parce qu'une déclaration écrite après avoir vu le résultat ne protège de rien (R-505 ①, Raison).
      Une date illisible LÈVE au lieu d'être sautée : sautée, elle ferait retenir une déclaration plus ancienne sans
      le dire. La comparaison des identifiants se fait sur la forme canonique (B2, 11-11-2026) : elle se faisait à
      l'octet (relecteur de B2, D1, D6c).
    ⑨ CE QUI CLOCHE — ① La date est celle que la ligne déclare ; rien ici ne la confronte à la date du commit qui a
      ajouté la ligne (à faire par le lot P0D ou JG, avec l'historique du dépôt). ② Deux lignes de même fiche dans le
      désordre des dates : c'est l'ordre du fichier qui décide, pas la plus grande date. ③ LA SECONDE MÊME DE LA
      DATE (superviseur R-759 du 04-12-2026, 23h49 ; A-1288, A-1289) : la comparaison est STRICTE et l'instant du jeu
      est tronqué à la seconde (JOUER, JUGER) ; un regard dans la seconde même d'une déclaration ne la retient pas et
      rend, EN SILENCE, la déclaration PRÉCÉDENTE de la fiche (ou None). L'écrivain ferme cette fenêtre :
      `DECLARER_UNE_STRATEGIE.preparer_une_declaration` date à la seconde et ne rend la ligne qu'une fois sa seconde
      finie ; un regard lancé en parallèle, pendant l'écriture, la relit encore (limite consignée). « < » reste : « <= »
      retiendrait une déclaration écrite après un regard de la même seconde. Une ligne ancienne, à la minute (HH:MM),
      se lit HH:MM:00 : écrite en réalité plus tard dans sa minute, elle est retenue par un regard de cette minute
      qui l'a précédée — le trou que la date à la seconde ferme pour les lignes nouvelles, pas pour les anciennes.
    ⑩ EFFET — Lit le fichier.
    ⑪ TERMINAISON — Rend la main. LÈVE ValueError (en-tête hors contrat, identifiant de ligne inconnu ou ambigu,
      `avant` sans décalage, date de ligne illisible ou sans décalage) et FileNotFoundError (fichier absent).
      [sort: non]
    """
    import datetime as _dt
    lignes = declarations_du_fichier(racine)
    limite = _dt.datetime.fromisoformat(avant)
    if limite.tzinfo is None:
        raise ValueError(f"date du regard sans décalage horaire : « {avant} »")
    if not lignes:
        return None
    canon, _raison = identite_de_la_fiche(racine, fiche_id)
    if canon is None:
        return None                                     # une fiche inconnue n'a pas de déclaration (NON JUGEABLE)
    retenue = None
    for numero, ligne in enumerate(lignes, 2):          # la ligne 1 est l'en-tête
        if ligne["fiche_id"] != canon:
            continue
        try:
            date = _dt.datetime.fromisoformat(ligne["date_declaration"])
        except (TypeError, ValueError):
            raise ValueError(f"{DECLARATIONS_DATEES}, ligne {numero} : date_declaration illisible "
                             f"« {ligne['date_declaration']} »")
        if date.tzinfo is None:
            raise ValueError(f"{DECLARATIONS_DATEES}, ligne {numero} : date_declaration sans décalage horaire")
        if date < limite:
            retenue = ligne
    return retenue


def champs_de_la_declaration_manquants(declaration):
    """Nomme les champs qui manquent à une déclaration datée — ce qui la rend NON JUGEABLE (R-505 ①, ⑫).

    ① RÔLE — Dire, champ par champ, pourquoi une fiche n'est pas jugeable, au lieu de la juger « par défaut » (plan V3,
      lot P0D : « Une fiche sans déclaration complète reste NON JUGEABLE, jamais jugée par défaut »).
    ② CONTEXTE D'APPEL — Le 05-11-2026 : l'épreuve du lot C seule. Destinée au juge (JG), juste après
      `declaration_de_la_fiche`.
    ③ ENTRÉE — `declaration` : la ligne rendue par `declaration_de_la_fiche`, ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des champs manquants, dans l'ordre de DECLARATION_DATEE ; vide si la déclaration
      est complète. None (aucune déclaration) rend tous les champs non facultatifs. Exemple : une ligne de C5E10-QA-V1
      dont `lignee` est vide rend ["lignee"].
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque champ du contrat qui n'est pas dans CHAMPS_FACULTATIFS_DE_LA_DECLARATION : manquant
      si la case est absente ou vide après retrait des espaces — `raison` comprise : « inconnue » écrit est accepté
      (A-1090 : une stratégie sans explication connue n'est pas refusée ; lot W2e-FIX) ; et `cas` manquant si sa
      valeur n'est pas dans CAS_DE_LA_LOI.
    ⑦ UNITÉ — Des noms de champs.
    ⑧ POURQUOI — « vide n'est pas aucune » : une case vide peut être un oubli ; « aucune » écrit est une déclaration.
      Le juge nomme le premier champ de cette liste dans le `motif` du verdict NON JUGEABLE (VERDICT).
    ⑨ CE QUI CLOCHE — Elle ne juge pas le CONTENU d'une case remplie (une hypothèse d'un mot passe ; une raison qui
      ne dit pas « qui perd en face » passe, « inconnue » aussi, voulu par la loi) : c'est le travail
      du relecteur des déclarations (P0D) et de l'examen de la logique (A-605), pas d'un contrat.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    exiges = [c for c in DECLARATION_DATEE if c not in CHAMPS_FACULTATIFS_DE_LA_DECLARATION]
    if declaration is None:
        return exiges
    # la raison suit la règle commune : vide = manque ; « inconnue » écrit est une déclaration (A-1090, lot W2e-FIX)
    manquants = [c for c in exiges if not (declaration.get(c) or "").strip()]
    if "cas" not in manquants and (declaration.get("cas") or "").strip() not in CAS_DE_LA_LOI:
        manquants.append("cas")
        manquants.sort(key=DECLARATION_DATEE.index)
    return manquants


def cas_de_l_etalon_des_versions(racine):
    """Rend les cas de l'étalon des versions, chacun une paire de lignes d'une même fiche et son nombre de versions.

    ① RÔLE — LA lecture de l'étalon des versions (ETALON_DES_VERSIONS) : pour chaque cas, bâtir les DEUX lignes que le
      compteur de k (lot S_kk) devra lire, et dire combien de versions il doit en tirer. L'épreuve de S_kk appelle
      cette fonction, puis son compteur sur chaque paire ; la façon de lire appartient à S_kk.
    ② CONTEXTE D'APPEL — L'épreuve du lot C (`tests/EPREUVES_DES_CONTRATS_DE_LA_LOI_Jeu_05-11-2026.py`, C18 et C19),
      demain l'épreuve du lot S_kk. Aucune tâche du soir.
    ③ ENTRÉE — `racine` : la racine du dépôt, ou d'une copie qui garde l'arborescence (`temoins/`, `donnees/`).
    ④ CONDITIONS D'ENTRÉE — L'étalon et le registre des stratégies existent sous la racine (le registre est trouvé par
      `chemin_du_registre`).
    ⑤ SORTIE — DEUX valeurs : ① la liste des cas BIEN FORMÉS, chacun un dictionnaire {cas, fiche, ligne_a, ligne_b
      (deux dictionnaires {colonne : texte}, des copies), versions_attendues (l'entier 1 ou 2), colonne_changee,
      ce_que_le_juge_tire_autrement, mot_de_jean_luc, source} ; ② la liste des fautes, une phrase par cas écarté.
      Exemple réel au 05-11-2026 : le cas `jean_luc_lignes_65_70` rend les lignes 65 et 70 du fichier du registre,
      fiche C5-EI-PARAMS, 1 version.
      [rend: 2]
    ⑥ TRAITEMENT — ① lire le registre par `lignes_du_registre` ; si le fichier compte plus de lignes que de lignes de
      données plus l'en-tête, une ligne s'étend sur plusieurs lignes du fichier : rendre ([], une faute), les numéros
      ne sont pas fiables · ② lire l'étalon par `csv.DictReader` · ③ pour chaque cas : nom non vide et unique ; ligne
      a du fichier présente, d'identifiant `fiche` ; si `ligne_du_fichier_b` est remplie, la ligne b est cette vraie
      ligne, de même identifiant, et aucune case n'est changée ; sinon la ligne b est une copie de la ligne a où
      `colonne_changee` (une colonne de STRATEGIE, jamais `id`, qui fait la fiche) prend `valeur_b`, qui doit
      différer · ④ `versions_attendues` dans VERSIONS_D_UN_CAS ; `ce_que_le_juge_tire_autrement` dans
      ELEMENTS_DE_LA_LECTURE_DE_JEU et rempli SI ET SEULEMENT SI 2 versions ; `mot_de_jean_luc` dans
      REGLAGES_NOMMES_PAR_JEAN_LUC, et seulement sur un cas à 2 versions ; `source` remplie.
    ⑦ UNITÉ — Des cas ; les numéros sont des LIGNES DU FICHIER du registre, en-tête = ligne 1.
    ⑧ POURQUOI — Le superviseur R-759 du 05-11-2026 (« tour suivant », 4) : écrire l'étalon EN DONNÉES, lisibles par
      l'épreuve de S_kk, et non par une seconde lecture du juge écrite dans une épreuve (R-708 : deux implémentations
      d'une même chose divergent toujours). Une seule lecture de l'étalon, ici, comme pour le registre (n°83).
    ⑨ CE QUI CLOCHE — ① Elle ne dit pas si un cas est VRAI (si le juge en tire bien 1 ou 2 versions) : cela, seule
      la fonction que S_kk écrit dans le juge le dira, et elle n'existe pas le 05-11-2026. ② Une copie fabriquée ne change qu'UNE case : un
      cas qui en changerait deux doit être écrit avec deux vraies lignes. ③ Les numéros tiennent tant que le registre
      ne fait que grandir par le bas (n°83, R-727) ; une ligne insérée au milieu les décalerait, et la faute
      « identifiant » le dirait.
    ⑩ EFFET — Lit deux fichiers.
    ⑪ TERMINAISON — Rend la main ; lève FileNotFoundError si l'étalon ou le registre manque. Aucun de ses appels ne
      boucle.
      [sort: non]
    """
    import csv as _csv
    import os as _os
    une_version, deux_versions = VERSIONS_D_UN_CAS
    chemin = chemin_du_registre(racine)
    lignes = lignes_du_registre(chemin)
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        lignes_du_fichier = sum(1 for _ in f)
    if lignes_du_fichier != len(lignes) + 1:
        return [], [f"registre : {lignes_du_fichier} lignes du fichier pour {len(lignes)} lignes de données et l'en-tête "
                    f"— une ligne s'étend sur plusieurs lignes du fichier, les numéros de l'étalon ne sont pas fiables"]

    def ligne_du_fichier(texte):
        """Rend la ligne de données du registre qui occupe une ligne du fichier, ou None.

        ① RÔLE — Traduire un numéro de LIGNE DU FICHIER (en-tête = 1) en ligne de données.
        ② CONTEXTE D'APPEL — `cas_de_l_etalon_des_versions`, deux fois par cas au plus.
        ③ ENTRÉE — `texte` : la case `ligne_du_fichier_a` ou `ligne_du_fichier_b` de l'étalon, telle quelle.
        ④ CONDITIONS D'ENTRÉE — Aucune ligne de données ne s'étend sur plusieurs lignes du fichier (vérifié avant).
        ⑤ SORTIE — UNE valeur : le dictionnaire de la ligne, ou None si le texte n'est pas un entier entre 2 et le
          nombre de lignes de données plus 1. Exemple réel : « 65 » rend la première ligne de C5-EI-PARAMS.
          [rend: 1]
        ⑥ TRAITEMENT — lire l'entier, rendre la ligne de données de rang n − 2 (l'en-tête est la ligne 1 du fichier).
        ⑦ UNITÉ — Lignes du fichier.
        ⑧ POURQUOI — Jean-Luc a donné son exemple en lignes du fichier (65 et 70) ; l'unité voyage avec le nombre (D7).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        n = int(texte) if texte.strip().isdigit() else 0
        return lignes[n - 2] if 2 <= n <= len(lignes) + 1 else None

    with open(_os.path.join(racine, ETALON_DES_VERSIONS), encoding="utf-8-sig", newline="") as f:
        lus = list(_csv.DictReader(f))
    cas, fautes, noms = [], [], set()
    for brut in lus:
        e = {c: (brut.get(c) or "") for c in CAS_D_ETALON}
        nom, fiche = e["cas"].strip(), e["fiche"].strip()
        if not nom or nom in noms:
            fautes.append(f"cas « {nom} » : nom vide ou en double")
            continue
        noms.add(nom)
        a = ligne_du_fichier(e["ligne_du_fichier_a"])
        if a is None or (a.get("id") or "").strip() != fiche:
            fautes.append(f"{nom} : la ligne {e['ligne_du_fichier_a']!r} du fichier n'est pas une ligne de « {fiche} »")
            continue
        colonne = e["colonne_changee"].strip()
        if e["ligne_du_fichier_b"].strip():
            b = ligne_du_fichier(e["ligne_du_fichier_b"])
            if b is None or (b.get("id") or "").strip() != fiche or colonne or e["valeur_b"]:
                fautes.append(f"{nom} : la ligne {e['ligne_du_fichier_b']!r} du fichier n'est pas une ligne de "
                              f"« {fiche} », ou une paire de vraies lignes change une case")
                continue
            b = dict(b)
        else:
            if colonne not in STRATEGIE or colonne == "id" or (a.get(colonne) or "") == e["valeur_b"]:
                fautes.append(f"{nom} : colonne « {colonne} » hors contrat STRATEGIE, `id`, ou valeur inchangée")
                continue
            b = dict(a)
            b[colonne] = e["valeur_b"]
        attendu, tire, mot = (e["versions_attendues"].strip(), e["ce_que_le_juge_tire_autrement"].strip(),
                              e["mot_de_jean_luc"].strip())
        if (attendu not in VERSIONS_D_UN_CAS or (tire and tire not in ELEMENTS_DE_LA_LECTURE_DE_JEU)
                or (mot and mot not in REGLAGES_NOMMES_PAR_JEAN_LUC) or bool(tire) != (attendu == deux_versions)
                or (mot and attendu != deux_versions) or not e["source"].strip()):
            fautes.append(f"{nom} : versions « {attendu} », élément « {tire} », mot « {mot} » ou source vide — un cas à "
                          f"{deux_versions} versions dit ce que le juge tire autrement, un cas à {une_version} ne le dit pas")
            continue
        cas.append({"cas": nom, "fiche": fiche, "ligne_a": dict(a), "ligne_b": b, "versions_attendues": int(attendu),
                    "colonne_changee": colonne, "ce_que_le_juge_tire_autrement": tire, "mot_de_jean_luc": mot,
                    "source": e["source"].strip()})
    return cas, fautes

def _ecarts_de_cles(nom, nom_du_contrat, trouves, attendus):
    """Nomme les champs du contrat absents et les champs hors contrat d'un objet — sans couper la liste.

    ① RÔLE — La comparaison d'un ensemble de clés à un contrat, pour les fichiers « à venir » et leurs sous-objets.
    ② CONTEXTE D'APPEL — `ecarts_d_une_entree` et `_ecarts_d_un_verdict`, une fois par objet confronté.
    ③ ENTRÉE — `nom` : ce qu'on confronte, pour la phrase (« verdicts/ab12.json, controles.kelly ») ; `nom_du_contrat` :
      le nom du contrat, pour la phrase ; `trouves` : les clés présentes ; `attendus` : les clés du contrat.
    ④ CONDITIONS D'ENTRÉE — `trouves` et `attendus` sont des suites de textes.
    ⑤ SORTIE — UNE valeur : une liste de phrases, vide si les deux ensembles sont égaux. Deux formes : « N champ(s) du
      contrat X ABSENT(s) — a, b » et « N champ(s) HORS CONTRAT X — c ».
      [rend: 1]
    ⑥ TRAITEMENT — ① les attendus absents, dans l'ordre du contrat · ② les présents hors contrat, dans l'ordre trouvé.
    ⑦ UNITÉ — Des noms de champs.
    ⑧ POURQUOI — Les mêmes phrases que `confronter_tous`, pour que le circuit du soir les lise de la même façon ; mais
      la liste n'est jamais coupée (le ⑨ ④ de `confronter_tous` : coupée à cinq sans le dire).
    ⑨ CE QUI CLOCHE — L'ordre des clés et leurs doublons ne sont pas vus (un objet JSON n'a pas de doublon après
      lecture).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    manquants = [c for c in attendus if c not in trouves]
    surnumeraires = [c for c in trouves if c not in attendus]
    ecarts = []
    if manquants:
        ecarts.append(f"{nom} : {len(manquants)} champ(s) du contrat {nom_du_contrat} ABSENT(s) — " + ", ".join(manquants))
    if surnumeraires:
        ecarts.append(f"{nom} : {len(surnumeraires)} champ(s) HORS CONTRAT {nom_du_contrat} — "
                      + ", ".join(str(c) for c in surnumeraires))
    return ecarts


def ecarts_des_pertes_plus_frequentes(nom, ligne):
    """Confronte la colonne « pertes plus fréquentes qu'ailleurs » d'UNE ligne de type (EPOQUE_DU_VERDICT) au contrat.

    ① RÔLE — La seule confrontation des VALEURS des deux champs d'A-1255 (`p_pertes_plus_frequentes`,
      `alerte_pertes_plus_frequentes`), partagée par l'écrivain, le lecteur et le vérificateur des verdicts (R-708 :
      deux implémentations d'une même chose divergent toujours).
    ② CONTEXTE D'APPEL — `MODULE_JUGEMENT.perte_a_coup_sur_d_un_type` (l'écrivain, à chaque type jugé) ;
      `AFFICHER_LE_VERDICT.afficher_les_types_de_marche` (le lecteur, à chaque ligne affichée) ; `_ecarts_d_un_verdict`
      (chaque ligne d'un verdict relu) ; l'épreuve tests/EPREUVES_DU_LOT_J_Jeu_03-12-2026.py (J6).
    ③ ENTRÉE — `nom` : ce qu'on confronte, pour la phrase · `ligne` : la ligne d'un type (dictionnaire).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste de phrases, vide si la colonne tient.
      [rend: 1]
    ⑥ TRAITEMENT — ① `ligne` n'est pas un dictionnaire → une phrase · ② l'alerte est une des
      ALERTES_DES_PERTES_PLUS_FREQUENTES · ③ la probabilité est null ou un nombre fini dans [0, 1] (un booléen est
      refusé) · ④ alerte « INCONNU » ⇔ probabilité null hors des lignes sans mesure : « INCONNU » exige null ; « ⚠️ »
      exige un nombre.
    ⑦ UNITÉ — Une probabilité, sans unité.
    ⑧ POURQUOI — « Ce qui se partage se déclare » : le champ est écrit par le juge et lu par l'affichage ; chacun se
      confronte au contrat. Un « ⚠️ » sans probabilité, ou une probabilité à côté d'« INCONNU », serait une colonne
      qui se contredit sous les yeux de Jean-Luc.
    ⑨ CE QUI CLOCHE — Le lien entre l'alerte et le seuil (p < seuil, gain moyen < 0) n'est pas confronté ici : le seuil
      n'est pas dans la ligne ; c'est le travail de l'épreuve J6.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import math
    if not isinstance(ligne, dict):
        return [f"{nom} : la ligne n'est pas un objet EPOQUE_DU_VERDICT"]
    ecarts = []
    a, p = ligne.get("alerte_pertes_plus_frequentes"), ligne.get("p_pertes_plus_frequentes")
    if a not in ALERTES_DES_PERTES_PLUS_FREQUENTES:
        ecarts.append(f"{nom} : alerte_pertes_plus_frequentes « {a} » HORS CONTRAT ALERTES_DES_PERTES_PLUS_FREQUENTES")
    if p is not None and (isinstance(p, bool) or not isinstance(p, (int, float)) or not math.isfinite(p)
                          or not 0 <= p <= 1):
        ecarts.append(f"{nom} : p_pertes_plus_frequentes = {p!r} : ni null ni une probabilité dans [0, 1]")
    if a == "INCONNU" and p is not None:
        ecarts.append(f"{nom} : alerte « INCONNU » avec une probabilité ({p!r}) : la colonne se contredit")
    if a == "⚠️" and p is None:
        ecarts.append(f"{nom} : alerte « ⚠️ » sans probabilité : la colonne se contredit")
    return ecarts


def _ecarts_d_un_verdict(nom, v):
    """Confronte l'INTÉRIEUR d'un verdict à ses sous-contrats : contrôles, affichages, k, mots admis.

    ① RÔLE — Un verdict a la bonne liste de clés et pourtant un contrôle oublié, un état mal écrit ou un k sans sa
      façon de compter : ce sont les fautes que les lots S_ep, S_per, S_kk et JG peuvent faire chacun de leur côté.
    ② CONTEXTE D'APPEL — `ecarts_d_une_entree`, pour une entrée dont le contrat est VERDICT.
    ③ ENTRÉE — `nom` : le chemin de l'entrée, pour la phrase. `v` : l'objet du verdict, déjà lu.
    ④ CONDITIONS D'ENTRÉE — `v` est un dictionnaire (vérifié par l'appelant).
    ⑤ SORTIE — UNE valeur : une liste de phrases, vide si tout tient.
      [rend: 1]
    ⑥ TRAITEMENT — ① `verdict` dans MOTS_DU_VERDICT ; `motif` d'un NON TRANCHÉE commençant par un mot de
      MOTIFS_DE_NON_TRANCHEE ; `cas` dans CAS_DE_LA_LOI · ② `k` : clés de K_DU_VERDICT, `compte` dans COMPTES_DE_K ;
      `lignes_de_la_composition` (A-1394) et `lignes_de_la_fin_de_l_examen` (décisions de Jean-Luc du 18-12-2026 à
      16h30 et 19h07 : le recul de la fin des achats et les positions vendues à la clôture de la dernière séance
      d'examen, dits dans le verdict) sont des listes de textes ·
      ③ `controles` : exactement les clés de CONTROLES_DU_VERDICT, chacune un objet CONTROLE_DU_VERDICT, `etat` et
      `role` dans leurs valeurs admises ; si l'état est PASSE ou BLOQUE et que le contrôle est dans
      DETAILS_DES_CONTROLES, son `detail` porte exactement ces champs, plus ceux de CHAMPS_FACULTATIFS_DES_CONTROLES
      qui sont présents (lot ONC-REPLI : tous ou aucun, `ecarts_des_champs_facultatifs`) ; chaque ligne par type (champ nommé par
      LIGNES_PAR_TYPE_DES_CONTROLES) porte EPOQUE_DU_VERDICT, et sa colonne « pertes plus fréquentes qu'ailleurs »
      tient (`ecarts_des_pertes_plus_frequentes`, A-1255) · ④ `affichages` : exactement AFFICHAGES_DU_VERDICT, chacun un objet AFFICHAGE_DU_VERDICT
      dont l'`etat` est dans ETATS_D_UN_AFFICHAGE (version 2, lot A du 03-12-2026).
    ⑦ UNITÉ — Des noms de champs et des valeurs admises.
    ⑧ POURQUOI — « Le juge calcule et affiche tous les contrôles » (grille, règle commune (a)) : un contrôle absent du
      fichier est un contrôle que personne ne peut relire. Les valeurs admises sont confrontées, comme les sources du
      maître (SOURCES_ADMISES) : un « PASSÉ » accentué serait lu par le cockpit comme un état inconnu.
    ⑨ CE QUI CLOCHE — ① Les valeurs NUMÉRIQUES (k, seuil, valeurs mesurées) ne sont pas confrontées à leur calcul :
      c'est le travail des épreuves du juge. ② `premier_controle_bloquant` n'est pas confronté à l'ordre des contrôles.
      ③ Le `detail` d'un contrôle INCONNU ou SANS_OBJET n'est pas confronté (il peut être vide).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    ecarts = []
    if v.get("verdict") not in MOTS_DU_VERDICT:
        ecarts.append(f"{nom} : verdict « {v.get('verdict')} » HORS CONTRAT MOTS_DU_VERDICT")
    if v.get("verdict") == "NON TRANCHÉE" and not str(v.get("motif") or "").startswith(MOTIFS_DE_NON_TRANCHEE):
        ecarts.append(f"{nom} : motif « {v.get('motif')} » HORS CONTRAT MOTIFS_DE_NON_TRANCHEE")
    if str(v.get("cas")) not in CAS_DE_LA_LOI:
        ecarts.append(f"{nom} : cas « {v.get('cas')} » HORS CONTRAT CAS_DE_LA_LOI")
    k = v.get("k")
    if not isinstance(k, dict):
        ecarts.append(f"{nom} : k n'est pas un objet K_DU_VERDICT")
    else:
        ecarts += _ecarts_de_cles(f"{nom}, k", "K_DU_VERDICT", list(k), K_DU_VERDICT)
        if k.get("compte") not in COMPTES_DE_K:
            ecarts.append(f"{nom}, k : compte « {k.get('compte')} » HORS CONTRAT COMPTES_DE_K")
    lc = v.get("lignes_de_la_composition")
    if not (isinstance(lc, list) and all(isinstance(x, str) for x in lc)):
        ecarts.append(f"{nom} : lignes_de_la_composition n'est pas une liste de textes (A-1394)")
    lf = v.get("lignes_de_la_fin_de_l_examen")
    if not (isinstance(lf, list) and all(isinstance(x, str) for x in lf)):
        ecarts.append(f"{nom} : lignes_de_la_fin_de_l_examen n'est pas une liste de textes (décisions de Jean-Luc du "
                      f"18-12-2026 à 16h30 et 19h07)")
    controles = v.get("controles")
    if not isinstance(controles, dict):
        ecarts.append(f"{nom} : controles n'est pas un objet")
        controles = {}
    ecarts += _ecarts_de_cles(f"{nom}, controles", "CONTROLES_DU_VERDICT", list(controles), CONTROLES_DU_VERDICT)
    for cle, c in controles.items():
        ici = f"{nom}, controles.{cle}"
        if not isinstance(c, dict):
            ecarts.append(f"{ici} : n'est pas un objet CONTROLE_DU_VERDICT")
            continue
        ecarts += _ecarts_de_cles(ici, "CONTROLE_DU_VERDICT", list(c), CONTROLE_DU_VERDICT)
        if c.get("etat") not in ETATS_D_UN_CONTROLE:
            ecarts.append(f"{ici} : etat « {c.get('etat')} » HORS CONTRAT ETATS_D_UN_CONTROLE")
        if c.get("role") not in ROLES_D_UN_CONTROLE:
            ecarts.append(f"{ici} : role « {c.get('role')} » HORS CONTRAT ROLES_D_UN_CONTROLE")
        if c.get("etat") in ("PASSE", "BLOQUE") and cle in DETAILS_DES_CONTROLES:
            detail = c.get("detail") if isinstance(c.get("detail"), dict) else {}
            # lot ONC-REPLI : les champs facultatifs présents s'ajoutent aux attendus, et suivent leur règle
            facultatifs = [c for c in (CHAMPS_FACULTATIFS_DES_CONTROLES.get(cle) or {}) if c in detail]
            ecarts += _ecarts_de_cles(f"{ici}.detail", f"DETAILS_DES_CONTROLES[{cle}]", list(detail),
                                      list(DETAILS_DES_CONTROLES[cle]) + facultatifs)
            ecarts += ecarts_des_champs_facultatifs(f"{ici}.detail", cle, detail)
            champ_l = LIGNES_PAR_TYPE_DES_CONTROLES.get(cle)
            epoques = detail.get(champ_l) if champ_l else []
            for i, epoque in enumerate(epoques if isinstance(epoques, list) else [epoques]):
                trouves = list(epoque) if isinstance(epoque, dict) else []
                ecarts += _ecarts_de_cles(f"{ici}.detail.{champ_l}[{i}]", "EPOQUE_DU_VERDICT", trouves,
                                          EPOQUE_DU_VERDICT)
                # A-1255 : les VALEURS de la colonne « pertes plus fréquentes qu'ailleurs »
                ecarts += ecarts_des_pertes_plus_frequentes(f"{ici}.detail.{champ_l}[{i}]", epoque)
    affichages = v.get("affichages")
    if not isinstance(affichages, dict):
        ecarts.append(f"{nom} : affichages n'est pas un objet")
        affichages = {}
    ecarts += _ecarts_de_cles(f"{nom}, affichages", "AFFICHAGES_DU_VERDICT", list(affichages), AFFICHAGES_DU_VERDICT)
    for cle, a in affichages.items():
        trouves = list(a) if isinstance(a, dict) else []
        ecarts += _ecarts_de_cles(f"{nom}, affichages.{cle}", "AFFICHAGE_DU_VERDICT", trouves, AFFICHAGE_DU_VERDICT)
        # (lot A, version 2 des affichages) l'état d'un affichage est une valeur admise, comme celui d'un contrôle
        if isinstance(a, dict) and a.get("etat") not in ETATS_D_UN_AFFICHAGE:
            ecarts.append(f"{nom}, affichages.{cle} : etat « {a.get('etat')} » HORS CONTRAT ETATS_D_UN_AFFICHAGE")
    return ecarts


# Les confrontations de l'INTÉRIEUR d'une entrée, par nom de contrat : un contrat absent d'ici n'est confronté que sur
# ses clés du premier niveau.
CONFRONTATIONS_INTERIEURES = {"VERDICT": _ecarts_d_un_verdict}


def ecarts_d_une_entree(nom, objet, nom_du_contrat):
    """Confronte un objet JSON (une entrée, un fichier « à venir ») au contrat nommé.

    ① RÔLE — Une seule façon de confronter une entrée JSON, que le circuit du soir et les épreuves des lots appellent :
      un lot qui écrit une entrée peut s'y confronter AVANT de l'écrire, comme le détecteur le fait avec `verifier`.
    ② CONTEXTE D'APPEL — `confronter_les_fichiers_a_venir`, une fois par fichier trouvé ; l'épreuve du lot C.
    ③ ENTRÉE — `nom` : le chemin de l'entrée, pour la phrase. `objet` : ce que `json.load` a rendu. `nom_du_contrat` :
      le nom, en toutes lettres, d'une liste de ce module, ou d'un dictionnaire {valeur de la clé « nature » : liste}
      (NATURES_DES_ENTREES_D_ESSAI).
    ④ CONDITIONS D'ENTRÉE — `nom_du_contrat` est déclaré dans ce module (sinon KeyError).
    ⑤ SORTIE — UNE valeur : une liste de phrases, vide si l'entrée tient.
      [rend: 1]
    ⑥ TRAITEMENT — ① refuser ce qui n'est pas un objet · ② pour un contrat à natures, choisir la liste par la clé
      « nature », et refuser une nature inconnue · ③ confronter les clés · ④ appeler la confrontation intérieure du
      contrat s'il en a une (CONFRONTATIONS_INTERIEURES).
    ⑦ UNITÉ — Des noms de champs.
    ⑧ POURQUOI — Le registre des essais a deux sortes d'entrées dans un même dossier (fragment de L4) : le contrat se
      choisit par ce que l'entrée dit d'elle-même, jamais par son nom de fichier (une empreinte).
    ⑨ CE QUI CLOCHE — Le tableau de bord n'est confronté qu'à son premier niveau : la forme de chaque chiffre
      (CHIFFRE_DU_TABLEAU, CHIFFRE_ABSENT) attend que le lot CKa fixe la forme de ses blocs.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève KeyError sur un nom de contrat inconnu.
      [sort: non]
    """
    contrat = globals()[nom_du_contrat]
    if not isinstance(objet, dict):
        return [f"{nom} : n'est pas un objet JSON — contrat {nom_du_contrat}"]
    if isinstance(contrat, dict):
        nature = objet.get("nature")
        if nature not in contrat:
            return [f"{nom} : nature « {nature} » HORS CONTRAT {nom_du_contrat}"]
        contrat, nom_du_contrat = contrat[nature], f"{nom_du_contrat}[{nature}]"
    ecarts = _ecarts_de_cles(nom, nom_du_contrat, list(objet), contrat)
    interieur = CONFRONTATIONS_INTERIEURES.get(nom_du_contrat)
    if interieur is not None:
        ecarts += interieur(nom, objet)
    return ecarts


def confronter_les_fichiers_a_venir(base):
    """Confronte chaque fichier « à venir » QUI EXISTE à son contrat ; se tait sur ceux qui n'existent pas encore.

    ① RÔLE — Faire mordre les contrats que les lots de D codent (registre des essais, verdict, tableau de bord, table
      des dividendes et distributions décidées du lot DIV) dès le
      premier fichier écrit, sans faire rougir le circuit du soir tant que leur écrivain n'existe pas.
    ② CONTEXTE D'APPEL — `confronter_tous`, une fois, à la fin : le pas « Confronter les fichiers a leurs contrats » du
      circuit du soir le reçoit donc sans changement. L'épreuve du lot C.
    ③ ENTRÉE — `base` : la racine du dépôt ou d'une copie.
    ④ CONDITIONS D'ENTRÉE — La racine est un dossier lisible.
    ⑤ SORTIE — UNE valeur : une liste de phrases ; vide le 05-11-2026, aucun de ces fichiers n'existant.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque chemin de FICHIERS_A_VENIR : ① un chemin en « / » est un dossier : prendre ses
      `*.json`, triés ; sinon le fichier seul · ② rien s'il n'existe pas · ③ un fichier qui ne finit pas par « .json »
      est en colonnes (la table des dividendes, lot DIV, depuis le 05-11-2026) : son en-tête, lu par
      `champs_de_l_en_tete`, est confronté au contrat · ④ sinon lire le fichier en JSON, un fichier illisible étant un
      écart, et le confronter par `ecarts_d_une_entree`.
    ⑦ UNITÉ — Des noms de champs et des fichiers.
    ⑧ POURQUOI — Le chemin est déclaré, pas cherché dans l'arborescence comme le fait `confronter_tous` (son ⑨ ② :
      deux fichiers de même nom, le premier trouvé gagne) : une copie de travail ailleurs ne masque pas le vrai.
    ⑨ CE QUI CLOCHE — ① UN CONTRAT À VENIR SE TAIT TANT QUE SON FICHIER N'EXISTE PAS : un écrivain qui écrirait
      ailleurs, ou jamais, ne serait pas vu. Le lot qui crée l'écrivain fait passer la ligne dans CONTRATS_PAR_FICHIER
      ou la garde ici, dans le même geste. ② Les fichiers d'un dossier qui ne finissent pas par « .json » sont ignorés.
    ⑩ EFFET — Lit les fichiers trouvés.
    ⑪ TERMINAISON — Rend la main ; peut lever si un fichier existe mais ne s'ouvre pas (droits).
      [sort: non]
    """
    import json as _json
    import os as _os
    ecarts = []
    for chemin, (nom_du_contrat, _ecrivain, _lot) in FICHIERS_A_VENIR.items():
        cible = _os.path.join(base, chemin)
        if chemin.endswith("/"):
            entrees = sorted(_os.path.join(cible, f) for f in _os.listdir(cible)
                             if f.endswith(".json")) if _os.path.isdir(cible) else []
        else:
            entrees = [cible] if _os.path.isfile(cible) else []
        for entree in entrees:
            nom = _os.path.relpath(entree, base)
            if not entree.endswith(".json"):       # un fichier en colonnes : son en-tête, lu comme confronter_tous le lit
                trouves = champs_de_l_en_tete(entree)
                if trouves is None:
                    ecarts.append(f"{nom} : VIDE — pas même un en-tête")
                else:
                    ecarts += _ecarts_de_cles(nom, nom_du_contrat, trouves, globals()[nom_du_contrat])
                continue
            try:
                with open(entree, encoding="utf-8") as f:
                    objet = _json.load(f)
            except ValueError as e:
                ecarts.append(f"{nom} : ILLISIBLE ({type(e).__name__})")
                continue
            ecarts += ecarts_d_une_entree(nom, objet, nom_du_contrat)
    return ecarts


def date_ecrite(base, chemin, motif):
    """Lit la date (et l heure, si elle suit) qu un fichier fabriqué porte dans son en-tête.

    ① RÔLE — Porter à UN SEUL endroit la lecture de la date d écriture d un fichier
      fabriqué. Deux façons de lire la même date divergent toujours (R-708) :
      `fabrique_du_jour` la compare au jour, programmes/FAUT_IL_RATTRAPER.py la
      compare à la séance attendue, programmes/MESSAGE_DU_SOIR.py l affiche ; tous
      la prennent ici.
    ② CONTEXTE D'APPEL — `fabrique_du_jour`, dans ce programme ;
      programmes/FAUT_IL_RATTRAPER.py ; programmes/MESSAGE_DU_SOIR.py.
    ③ ENTRÉE — `base` : la racine du dépôt · `chemin` : le fichier sous cette racine,
      avec des barres obliques · `motif` : l expression qui capture la date dans son
      premier groupe, par exemple celle de FABRIQUES_DU_SOIR pour
      rapports/audit_du_jour.md.
    ④ CONDITIONS D'ENTRÉE — La date se trouve dans les 600 premiers caractères, et le
      groupe rend trois nombres séparés par des tirets, année en tête ou en queue.
    ⑤ SORTIE — TROIS valeurs : la date en AAAA-MM-JJ, ou None · l heure en HH:MM
      quand l en-tête l écrit juste après la date sous la forme « 20h21 », sinon
      None · la raison quand la date manque (« ABSENT » si le fichier n existe pas,
      « SANS DATE » si le motif ne trouve rien), ou None quand la date est lue.
      [rend: 3]
    ⑥ TRAITEMENT — ① composer le chemin · ② dire l absence · ③ lire 600 caractères ·
      ④ chercher le motif · ⑤ remettre la date en année-mois-jour · ⑥ lire l heure
      qui suit la date, s il y en a une.
    ⑦ UNITÉ — Une date du calendrier ; une heure de Paris, telle que l écrit le
      fichier.
    ⑧ POURQUOI — Extraite de `fabrique_du_jour` le 01-10-2026, quand un deuxième
      programme a eu besoin de la même date : le rattrapage du matin (A-515,
      décision de Jean-Luc du 01-10-2026 à 00h01, « 1 »). L heure s y ajoute le même
      jour (relecteur) : un rapport écrit le matin et un rapport écrit le soir
      portent la même date, et seul l ordre des heures dit lequel suit le calcul
      des signaux.
    ⑨ CE QUI CLOCHE — Un motif sans groupe de capture, ou une date écrite avec des
      barres obliques, lève IndexError (mesuré le 19-09-2026 sur `fabrique_du_jour`,
      dont c est le corps).
    ⑩ EFFET — Lit les 600 premiers caractères du fichier.
    ⑪ TERMINAISON — Rend la main ; peut lever IndexError (voir ⑨).
      [sort: non]
    """
    import re as _re, os as _os
    p = _os.path.join(base, *chemin.split("/"))
    if not _os.path.isfile(p):
        return None, None, "ABSENT"
    t = open(p, encoding="utf-8", errors="replace").read(600)
    m = _re.search(motif, t)
    if not m:
        return None, None, "SANS DATE"
    ecrit = m.group(1)
    # le motif peut rendre AAAA-MM-JJ ou JJ-MM-AAAA : on normalise
    n = ecrit.split("-")
    h = _re.match(r"\s+(\d{2})h(\d{2})\b", t[m.end(1):])
    return ((ecrit if len(n[0]) == 4 else f"{n[2]}-{n[1]}-{n[0]}"),
            (f"{h.group(1)}:{h.group(2)}" if h else None), None)


def fabrique_du_jour(base, chemin, motif, quoi):
    """Dit si un fichier FABRIQUE porte la date d aujourd hui.

    ① RÔLE — Dire si un fichier refait chaque soir porte bien la date du jour.
      Le 16-09-2026, les deux fichiers que le rituel de début de session fait lire
      — rapports/audit_du_jour.md et gouvernance/PILOTE.md — étaient figés depuis
      trois jours : ils étaient commités par le même pas du circuit, ce pas
      tombait, et tous les passages restaient verts. Le rapport lu ce matin-là
      datait du dimanche précédent, et son lecteur a cru lire celui du jour. Un
      contrôle de date a été posé sur le rapport le matin même ; le PILOTE n'en
      avait toujours pas, alors qu'il porte déjà sa date en tête sous la forme
      « Fabriqué le ... » — le même défaut, le même jour, et un seul des deux
      surveillé. Cette fonction couvre les deux, et tout fichier fabriqué à venir.
    ② CONTEXTE D'APPEL — Un seul appelant, relevé le 19-09-2026 :
      .github/workflows/collecte_abc.yml, dernier pas « Dire quels pas non
      bloquants sont tombes », qui charge ce programme comme module et appelle la
      fonction deux fois de suite, une fois par fichier surveillé. Ce pas est le
      dernier du circuit parce que le rapport du radar est écrit par un pas
      antérieur : appelée plus tôt, la fonction trouverait la date de la veille et
      rougirait chaque soir.
    ③ ENTRÉE — `base` : la racine du dépôt ; l'appelant passe la variable
      d'environnement GITHUB_WORKSPACE, et un point à défaut. `chemin` : le chemin
      du fichier surveillé sous cette racine, écrit avec des barres obliques ; les
      deux valeurs réellement passées sont « rapports/audit_du_jour.md » et
      « gouvernance/PILOTE.md ». `motif` : l'expression qui trouve la date dans
      l'en-tête du fichier et la capture dans son premier groupe ; l'appelant passe
      pour le premier fichier un motif qui cherche « CAC 40 », un caractère, un
      mot, puis une date en jour-mois-année, et pour le second un motif qui cherche
      « Fabriqué le », un mot, puis la même forme de date. `quoi` : le verbe à
      insérer dans la phrase de reproche — « ecrit » pour le premier fichier,
      « fabrique » pour le second.
    ④ CONDITIONS D'ENTRÉE — Le motif doit porter exactement un groupe de capture,
      et ce groupe doit rendre une date séparée par des tirets, écrite soit
      année-mois-jour, soit jour-mois-année. La date doit se trouver dans les 600
      premiers caractères du fichier : au-delà, elle n'est pas lue. Mesuré le
      19-09-2026 sur rapports/audit_du_jour.md, ces 600 caractères couvrent les dix
      premières lignes, et la date est en première ligne.
    ⑤ SORTIE — UNE valeur, de deux natures. Rien du tout quand le fichier porte la
      date du jour. Sinon une phrase à afficher, de trois formes : fichier absent,
      date introuvable dans l'en-tête, ou date différente de celle du jour. Exemple
      réel, mesuré le 19-09-2026 sur le dépôt : « rapports/audit_du_jour.md : ecrit
      le 17-09-2026, aujourd hui est le 2026-09-19 — LE CIRCUIT DU SOIR N A PAS
      TOURNE ».
      [rend: 1]
    ⑥ TRAITEMENT — ① lire la date par `date_ecrite` (depuis le 01-10-2026 : elle
      compose le chemin, dit l'absence, lit les 600 premiers caractères, cherche le
      motif et remet la date en année-mois-jour) · ② rendre une phrase si le
      fichier n'existe pas · ③ rendre une phrase si le motif ne trouve rien · ④ la
      comparer à la date du jour à Paris · ⑤ rendre une phrase si elles diffèrent,
      avec la date en jour-mois-année, rien sinon.
    ⑦ UNITÉ — Des JOURS de calendrier, en heure de Paris. Aucune heure n'est
      comparée : un fichier écrit à 00 h 05 et un fichier écrit à 23 h 55 le même
      jour sont également du jour.
    ⑧ POURQUOI — La fonction ne connaît aucun fichier par son nom : l'appelant lui
      donne le chemin, le motif et le verbe. Le critère du projet tient en une
      question — si je renomme un fichier, mon contrôle change-t-il d'avis ? Ici
      non ; surveiller un fichier fabriqué de plus coûte une ligne chez l'appelant,
      et aucune ici. La forme contraire vit dans ce même programme :
      `audit_du_jour_est_du_jour` épelle son fichier et son motif, et elle ne
      trouve plus la date depuis que l'en-tête qu'elle cherche a été retiré.
      Et le contrôle ne juge pas le CONTENU : il compare deux dates. Un rapport
      périmé est complet, cohérent et faux ; aucune lecture de son texte ne le
      trahit, seule sa date le fait.
    ⑨ CE QUI CLOCHE —
      ① Un motif mal formé arrête le programme au lieu de rendre une phrase.
      Mesuré le 19-09-2026 : un motif sans groupe de capture s'arrête sur
      « IndexError: no such group », et un motif qui capture une date écrite avec
      des barres obliques, « 19/09/2026 », s'arrête sur « IndexError: list index
      out of range » au moment de la découpe par tirets. Le motif venant de
      l'appelant, une faute de frappe chez lui tombe ici. Le pas du circuit qui
      l'appelle se termine par une instruction qui avale l'échec : l'arrêt y
      passerait inaperçu.
      ② La phrase rendue affirme une cause qu'elle n'a pas mesurée : « LE CIRCUIT
      DU SOIR N A PAS TOURNE ». La fonction n'a comparé que deux dates. Mesuré le
      19-09-2026 sur le dépôt, les deux fichiers portent le 17-09-2026 et la phrase
      accuse le circuit entier, alors qu'un seul pas peut être tombé, ou que le
      circuit peut simplement ne pas tourner le week-end.
      ③ La date reprochée et la date du jour ne s'écrivent pas de la même façon
      dans la même phrase. Mesuré le 19-09-2026 : « ecrit le 17-09-2026, aujourd
      hui est le 2026-09-19 ». Le lecteur doit retourner l'une des deux pour les
      comparer, et c'est justement la comparaison qui est en jeu.
      ④ Un fichier daté du lendemain est traité comme un fichier périmé, avec la
      même phrase « N A PAS TOURNE ». La fonction ne compare pas deux dates dans le
      temps, elle regarde seulement si elles sont égales.
    ⑩ EFFET — LIT les 600 premiers caractères du fichier désigné. N'écrit rien,
      n'affiche rien, ne touche pas au réseau. Charge quatre modules du langage à
      chaque appel plutôt qu'une fois pour toutes.
    ⑪ TERMINAISON — Rend la main dans tous les cas prévus. PEUT LEVER `IndexError`,
      non rattrapée, sur un motif sans groupe de capture ou sur une date qui n'est
      pas séparée par des tirets — les deux mesurés le 19-09-2026. Aucun de ses
      appels ne se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      un fichier fabriqué : un fichier qu'un programme réécrit en entier à chaque
        passage, et que personne n'édite à la main
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par
        GitHub Actions — collecte, versement, signaux, positions, mesure,
        surveillance.
      le radar : le programme programmes/audit_ecosysteme.py, lancé chaque soir, qui contrôle l'ensemble du système et range chacun de ses constats sous un numéro de maillon, par exemple 18-Tâches pour le contrôle des traces laissées par les tâches planifiées.
      le rituel de début de session : les gestes imposés à l'ouverture d'une
        conversation — relever la date, cloner le dépôt, lire le PILOTE, lire le
        rapport du radar
    
      la racine : le dossier reçu sur la ligne de commande, celui dont on classe les fichiers — en général un clone du dépôt.
      un motif : un morceau de nom passé à une fonction de recherche, par exemple trouve("REGISTRE_REGLES"), au lieu du nom complet du fichier.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    from datetime import datetime as _DT
    from zoneinfo import ZoneInfo as _ZI
    ecrit_iso, _heure, raison = date_ecrite(base, chemin, motif)
    if raison == "ABSENT":
        return f"{chemin} ABSENT — le rituel de session lit un fichier qui n existe pas"
    if raison:
        return (f"{chemin} ne porte PAS sa date d ecriture — "
                f"impossible de savoir s il est du jour")
    # la phrase dit la date en jour-mois-année, comme l écrivent les deux fichiers
    # surveillés (FABRIQUES_DU_SOIR) : la phrase reste celle d avant le 01-10-2026
    ecrit = f"{ecrit_iso[8:10]}-{ecrit_iso[5:7]}-{ecrit_iso[:4]}"
    auj = _DT.now(_ZI("Europe/Paris"))
    if ecrit_iso != auj.strftime("%Y-%m-%d"):
        return (f"{chemin} : {quoi} le {ecrit}, aujourd hui est le "
                f"{auj.strftime('%Y-%m-%d')} — LE CIRCUIT DU SOIR N A PAS TOURNE")
    return None


def audit_du_jour_est_du_jour(base):
    """Dit si `rapports/audit_du_jour.md` a ete ecrit AUJOURD HUI.

    ① RÔLE — Dire si le rapport du radar a été écrit aujourd'hui. C'est la première
      version du contrôle de date, écrite le 16-09-2026 pour ce seul fichier.
      `fabrique_du_jour`, dans ce même programme, fait le même travail pour
      n'importe quel fichier fabriqué, et c'est elle que le circuit du soir appelle.
    ② CONTEXTE D'APPEL — Aucun appelant. Recherche du nom
      `audit_du_jour_est_du_jour` dans les fichiers de programme, de circuit et de
      documentation du dépôt le 19-09-2026 : il n'apparaît qu'à sa propre ligne de
      définition.
    ③ ENTRÉE — `base` : la racine du dépôt sous laquelle chercher
      rapports/audit_du_jour.md. Aucun appelant, donc aucune valeur réellement
      passée.
    ④ CONDITIONS D'ENTRÉE — Le fichier rapports/audit_du_jour.md doit porter, dans
      ses 400 premiers caractères, la mention « ECRIT LE » suivie d'une date écrite
      année-mois-jour.
    ⑤ SORTIE — UNE valeur, de deux natures. Rien du tout si la date lue est celle
      du jour. Sinon une phrase à afficher, de trois formes : fichier absent,
      mention de date introuvable, ou date différente de celle du jour.
      [rend: 1]
    ⑥ TRAITEMENT — ① composer le chemin rapports/audit_du_jour.md sous la racine ·
      ② rendre une phrase si le fichier n'existe pas · ③ lire ses 400 premiers
      caractères · ④ y chercher « ECRIT LE » suivi d'une date, et rendre une phrase
      s'il n'y en a pas · ⑤ comparer cette date à celle du jour à Paris · ⑥ rendre
      une phrase si elles diffèrent, rien sinon.
    ⑦ UNITÉ — Des JOURS de calendrier, en heure de Paris.
    ⑧ POURQUOI — Le contrôle compare deux dates et ne juge pas le contenu : un
      rapport périmé est complet et cohérent, et rien dans son texte ne dit qu'il a
      trois jours. C'est exactement ce qui s'est produit le 16-09-2026 : le radar
      écrivait un fichier au nom daté, le circuit du soir en commitait un au nom
      fixe, les deux ne se rencontraient jamais, le fichier lu au rituel du matin
      datait du 13-09-2026 — et il portait sa date, sans que rien au monde ne la
      compare à celle du jour.
    ⑨ CE QUI CLOCHE —
      ① Elle ne trouve plus jamais la date, parce qu'elle cherche une mention qui
      n'existe plus. « ECRIT LE » a été ajouté en tête du rapport le matin du
      17-09-2026 puis retiré l'après-midi, un second écrivain sur le même fichier
      ayant été jugé pire que le défaut qu'il réparait. Mesuré le 19-09-2026 :
      compter les « ECRIT LE » dans rapports/audit_du_jour.md donne 0, et la
      fonction rend « rapports/audit_du_jour.md ne porte PAS sa date d ecriture —
      impossible de savoir s il est du jour ». Le fichier porte pourtant sa date,
      en première ligne : « # AUDIT ÉCOSYSTÈME CAC 40 — Jeu 17-09-2026 23h56
      (Paris) ».
      ② Elle épelle ce que sa voisine tient par une propriété : le chemin, le motif
      et le verbe sont écrits dans son corps, alors que `fabrique_du_jour` les reçoit
      de son appelant. Deux implémentations d'une même chose divergent toujours
      (R-708), et elles ont déjà divergé : le 19-09-2026, sur le même fichier, la
      voisine trouve la date du 17-09-2026 et celle-ci répond qu'il n'y a pas de
      date.
      ③ C'est du code mort qui reste vert. Personne ne l'appelle, aucune épreuve ne
      la joue, et son défaut ① n'apparaît qu'en l'appelant à la main.
    ⑩ EFFET — LIT les 400 premiers caractères de rapports/audit_du_jour.md. N'écrit
      rien, n'affiche rien, ne touche pas au réseau. Charge quatre modules du
      langage à chaque appel.
    ⑪ TERMINAISON — Rend toujours la main. Elle ne lève pas : son motif porte un
      groupe de capture, et la date qu'il accepte est déjà en année-mois-jour, donc
      aucune découpe n'est faite. Aucun de ses appels ne se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      le radar : le programme programmes/audit_ecosysteme.py, lancé chaque soir, qui contrôle l'ensemble du système et range chacun de ses constats sous un numéro de maillon, par exemple 18-Tâches pour le contrôle des traces laissées par les tâches planifiées.
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par
        GitHub Actions — collecte, versement, signaux, positions, mesure,
        surveillance.
      le rituel de début de session : les gestes imposés à l'ouverture d'une
        conversation — relever la date, cloner le dépôt, lire le PILOTE, lire le
        rapport du radar
      un fichier fabriqué : un fichier qu'un programme réécrit en entier à chaque
        passage, et que personne n'édite à la main
    
      la racine : le dossier reçu sur la ligne de commande, celui dont on classe les fichiers — en général un clone du dépôt.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    import re as _re, os as _os
    from datetime import datetime as _DT
    from zoneinfo import ZoneInfo as _ZI
    p = _os.path.join(base, "rapports", "audit_du_jour.md")
    if not _os.path.isfile(p):
        return "rapports/audit_du_jour.md ABSENT — le rituel de session lit un fichier qui n existe pas"
    t = open(p, encoding="utf-8", errors="replace").read(400)
    m = _re.search(r"ECRIT LE (\d{4}-\d{2}-\d{2})", t)
    if not m:
        return ("rapports/audit_du_jour.md ne porte PAS sa date d ecriture — "
                "impossible de savoir s il est du jour")
    ecrit = m.group(1)
    auj = _DT.now(_ZI("Europe/Paris")).strftime("%Y-%m-%d")
    if ecrit != auj:
        return (f"rapports/audit_du_jour.md a ete ecrit le {ecrit}, aujourd hui est le {auj} — "
                f"LE CIRCUIT DU SOIR N A PAS TOURNE, et son verdict est perime")
    return None


def champs_de_l_en_tete(chemin):
    """Lit les noms de champs de l'en-tête d'un fichier en colonnes — LA lecture d'en-tête de la confrontation.

    ① RÔLE — Porter à un seul endroit la lecture de l'en-tête que `confronter_tous` faisait en ligne, pour que les
      fichiers « à venir » en colonnes (la table des dividendes, lot DIV) soient lus de la même façon (R-708).
    ② CONTEXTE D'APPEL — `confronter_tous`, pour chaque fichier en colonnes de CONTRATS_PAR_FICHIER ;
      `confronter_les_fichiers_a_venir`, pour chaque fichier « à venir » qui n'est pas du JSON (depuis le 05-11-2026,
      lot C, qui l'a sortie de `confronter_tous` sans changer un geste).
    ③ ENTRÉE — `chemin` : le chemin d'un fichier en colonnes.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe et s'ouvre.
    ⑤ SORTIE — UNE valeur : la liste des noms de champs, dans l'ordre de l'en-tête ; None si le fichier n'a aucune ligne
      utile. Exemple réel : ["valeur", "date", "montant", "unite", "source", "citation", "fichiers_cites"] pour
      donnees/sources_dividendes/DISTRIBUTIONS_DECIDEES.csv du lot DIV.
      [rend: 1]
    ⑥ TRAITEMENT — ① prendre la première ligne qui n'est ni vide ni un commentaire (« # » ou « "# ») · ② choisir comme
      séparateur celui des trois — point-virgule, virgule, tabulation — qui la découpe en le plus de morceaux ·
      ③ découper, ôter les espaces et les guillemets de bord.
    ⑦ UNITÉ — Des noms de champs.
    ⑧ POURQUOI — Le séparateur est mesuré sur l'en-tête, pas supposé (⑧ de `confronter_tous`, mesuré le 19-09-2026 :
      gouvernance/SOCLE.csv sépare par des points-virgules, donnees/cours_maitre.csv par des virgules).
    ⑨ CE QUI CLOCHE — Les ⑨ ⑤ et ⑥ de `confronter_tous` vivent ici : aucun des trois séparateurs présent → le
      point-virgule est choisi et l'en-tête entier devient un seul nom ; le découpage ignore les guillemets.
    ⑩ EFFET — Lit le fichier jusqu'à sa première ligne utile.
    ⑪ TERMINAISON — Rend la main ; peut lever si le fichier ne s'ouvre pas (droits).
      [sort: non]
    """
    ligne = None
    for l in open(chemin, encoding="utf-8-sig", errors="replace"):
        if l.strip() and not l.startswith("#") and not l.startswith(chr(34) + "#"):
            ligne = l.rstrip("\n\r"); break
    if ligne is None:
        return None
    sep = max((";", ",", "\t"), key=lambda x: ligne.count(x))
    return [c.strip().strip(chr(34)) for c in ligne.split(sep)]


# ══════════════════════════════════════════════════════════════════════════════════════════════════════════════════
# LE FICHIER DE RÉSULTATS DE LA MOULINETTE — Mer 11-11-2026 (plan V7, bloc 5l ①, mission « TRI »).
# ÉCRIT par `programmes/JOUER_LES_VERSIONS.py` (une ligne par version jouée, `RESULTATS_<STRATÉGIE>_<ESSAI>.csv`) ;
# LU par `programmes/TRIER_LES_VARIANTES.py` (le tri, A-541 fonction ③) et, pour ses trois chiffres, par la
# comparaison au témoin de résultats de JOUER_LES_VERSIONS. Les quatorze premiers champs sont ceux que JOUER écrivait
# avant ce jour, relevés dans son code et sur le vrai fichier
# etudes/IND-001-RETEST/moulinette_a_blanc_2024-2026/RESULTATS_IND-001-RETEST_E01.csv (9 800 lignes).
# Les sept derniers sont ajoutés le 11-11-2026 : `fin_ecrite_dans_la_fiche` (la fin de période de la fiche ; la
# colonne `periode_fin` porte désormais la FIN CALCULÉE, plan V7 bloc 5g) ; `cours_joues` et `empreinte_des_cours` (le
# fichier de cours joué, relatif à la racine, et l'empreinte de ses séances jusqu'à la fin de la fiche (12-11-2026,
# M2 : `JOUER_LES_VERSIONS.empreinte_des_cours_jusqu_a`) : le 11-11-2026, des résultats disaient « 2000-01-03 »
# joués sur des cours qui commencent en 2024) ; `frontiere_70_30`, `embargo_seances` et les trois colonnes « _70 » :
# les chiffres de la SEULE partie de réglage, coupée par `MODULE_JUGEMENT.coupure_70_30` comme le juge la coupe
# (relecteur neuf du tour 1 de la mission TRI, D1 : le tri choisissait sur les 30 % gardés pour le jugement).
# Un fichier écrit avant le 11-11-2026 n'a pas ces colonnes : le tri le refuse, il ne sait pas séparer ses 30 %.
# Pas de confrontation automatique : ces fichiers n'ont pas de chemin fixe (un par stratégie et par essai).
# LES DEUX DÉCOUPAGES DES MESURES PAR TYPE (lot M, 03-12-2026) et LA DATE QUI RANGE UNE OPÉRATION dans chacun —
# celle que lit le contrôle du juge qui s'en sert : « jour_meme » = MODULE_QUAND_JOUER.decoupage_par_defaut, au jour du
# SIGNAL (A-1105 ; `admis` et le contrôle 3 du lot J lisent `date_signal`) ; « apres_coup » = le figé de l'étape 2, au
# jour de l'ACHAT (`MODULE_JUGEMENT.controle_des_types_de_marche` lit `date_entree`). Les noms de colonnes ci-dessus
# sont fabriqués des mêmes mots ; l'épreuve EPREUVES_DU_LOT_M confronte les deux.
DECOUPAGES_MESURES_PAR_TYPE = {"jour_meme": "date_signal", "apres_coup": "date_entree"}
# Les deux mesures gardées par type (A-1220 ② : « opérations, gain »).
MESURES_PAR_TYPE = ("operations", "gain_net_euros")


def colonne_par_type(mesure, decoupage, type_):
    """Rend le nom de la colonne d'une mesure par type de marché du fichier RESULTATS_DES_VERSIONS.

    ① RÔLE — La seule fabrique de ces noms (R-708) : le contrat, JOUER_LES_VERSIONS et les épreuves l'appellent.
    ② CONTEXTE D'APPEL — La liste RESULTATS_DES_VERSIONS (au chargement) ; `JOUER_LES_VERSIONS.mesures_par_type`.
    ③ ENTRÉE — `mesure` : un de MESURES_PAR_TYPE · `decoupage` : une clé de DECOUPAGES_MESURES_PAR_TYPE · `type_` : un
      de TYPES_DE_MARCHE_ADMIS.
    ④ CONDITIONS D'ENTRÉE — Les trois sont connus ; sinon ValueError (un nom inventé ne doit pas passer).
    ⑤ SORTIE — UNE valeur : « <mesure>_70_<découpage>_<type> », par exemple « gain_net_euros_70_jour_meme_BAISSE_CALME ».
      [rend: 1]
    ⑥ TRAITEMENT — contrôler, assembler.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le suffixe « _70 » dit que la colonne ne porte que la partie de réglage (le tri ne lit que les 70 %).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ou lève ValueError.
      [sort: non]
    """
    if mesure not in MESURES_PAR_TYPE or decoupage not in DECOUPAGES_MESURES_PAR_TYPE or \
            type_ not in TYPES_DE_MARCHE_ADMIS:
        raise ValueError("colonne par type inconnue : %r, %r, %r" % (mesure, decoupage, type_))
    return "%s_70_%s_%s" % (mesure, decoupage, type_)


# LE NOM DE LA COLONNE DE LA CONDITION 3 DU TRI (E4-3, réunion 2) : écrit ici une fois (R-708) ; JOUER l'écrit, le tri la lit.
COLONNE_DES_TYPES_PERDANTS_70 = "types_perdants_70"
# LE NOM DE LA COLONNE DU NOMBRE RETIRÉ PAR LA PURGE (lot R3B, 03-12-2026, ligne AFF-RETIRES-PAR-LA-PURGE ; loi R-505 v2,
# A-1106 : « Une opération retirée par la purge ne compte d'aucun côté ; leur nombre est affiché ») : écrit ici une
# fois (R-708) ; JOUER l'écrit (`JOUER_LES_VERSIONS.retirees_par_la_purge_70`), la porte du juge le lit pour
# l'AFFICHER (`JUGER_UNE_FICHE.mesures_des_70_pour_l_affichage`). Le tri ne le lit jamais : un affichage ne décide pas.
COLONNE_DES_RETIREES_PAR_LA_PURGE_70 = "operations_70_retirees_par_la_purge"
# LES QUATRE COLONNES D'E4-2 (lot essai-e42, 05-12-2026 ; A-1301, décision de Jean-Luc du 05-12-2026 vers 01h05 : « au
# tri (étape 4 de la loi), comme E4-3 : JOUER écrit p70 et p_hasard_70, TRIER compare à 1/N et à la largeur lue au
# fichier des seuils » ; superviseur R-759 du 05-12-2026, §3.1 et §3.3) : écrites ici une fois (R-708) ; JOUER les écrit
# (`JOUER_LES_VERSIONS.condition_e4_2_70`), le tri les lit (`TRIER_LES_VARIANTES.passe_le_critere`).
# p70 : la probabilité qu'une version SANS talent fasse aussi bien sur les 70 % (`MODULE_JUGEMENT.
#   probabilite_que_le_gain_soit_du_hasard`, au seuil 1 ÷ N de l'essai) ; texte « %.6g », vide si non mesurée.
COLONNE_P70 = "p70"
# p_hasard_70 : la part des tirages du jour au hasard du même type (199 tirages, `MODULE_CONTROLE_2_DU_HASARD.
#   TIRAGES_DU_FILTRE_LARGE`) qui font aussi bien que la version sur les 70 % (`mesurer_le_hasard`) ; vide si non mesurée.
COLONNE_P_HASARD_70 = "p_hasard_70"
# tirages_hasard_70 : le nombre de tirages exploités qui a donné p_hasard_70 (une DONNÉE, pas une constante : le tri
#   vérifie DÉL-D38, « 1 ÷ tirages passe sous la barre ») ; vide si non mesurée.
COLONNE_TIRAGES_HASARD_70 = "tirages_hasard_70"
# placements_log10_hasard_70 (défaut M-2 de Cowork, RELU f001408cb ; décision de Jean-Luc du 13-12-2026 à 18h05, « 1 »,
#   après l'avis d'expert : « le TRI des 70 % applique la MÊME règle des placements que le juge ») : le logarithme
#   décimal du nombre total de placements distincts du jour au hasard des 70 % (case `placements_log10` du rendu de
#   `MODULE_JUGEMENT.etalon_hasard`, produit des départs des grappes), écrit « %.17g » pour être relu à l'identique ;
#   le tri le passe à `MODULE_CONTROLE_2_DU_HASARD.juger_les_placements` avec la largeur du filtre large. Vide si
#   p_hasard_70 est vide.
COLONNE_PLACEMENTS_HASARD_70 = "placements_log10_hasard_70"
# LA CASE DES GRAPPES NON PLACÉES FAUTE D'ACTIONS PERMISES (superviseur R-759 du 17-12-2026, amendement A2 ; délégation
#   de Jean-Luc du 16-12-2026 à 07h22, « Tu as délégation pour terminer tout les traitements selon les avis de
#   l'expert ») : une case du rendu de `MODULE_JUGEMENT.etalon_hasard` en mode « meme_type » — le nombre d'opérations,
#   cumulé sur les tirages, dont la grappe n'a pas pu être placée en ESSAIS_DU_MOTIF essais faute d'actions permises
#   aux jours de ses étiquettes. Un entier ≥ 0. ÉCRIVAIN : `MODULE_JUGEMENT.etalon_hasard`. LECTEUR :
#   `MODULE_CONTROLE_2_DU_HASARD.mesurer_le_hasard`, qui rend INCONNU si elle n'est pas nulle (jamais une grappe
#   retirée en silence : sans elle, le hasard serait calculé sans les grappes les plus chargées — les achats massifs,
#   souvent des rebonds — un biais de sélection impossible à signer) et l'AFFICHE dans ses cases. Avant le
#   17-12-2026, ces grappes tombaient dans `operations_sans_achat_termine` (la borne d'A-1128, la fin des données),
#   au message trompeur.
CASE_SANS_ACTIONS_PERMISES = "operations_sans_actions_permises"
# raison_e4_2_70 : vide si les deux probabilités sont mesurées ; sinon ce qui les empêche (« p70 : … ; hasard : … »).
COLONNE_RAISON_E4_2_70 = "raison_e4_2_70"
# ═══ LOT DES MANQUES DU JUGE (05-12-2026 ; A-1347, décision de Jean-Luc du 05-12-2026 à 21h42) — DEUX AFFICHAGES NÉS
# SUR LES 70 %, ÉCRITS PAR LA MOULINETTE, LUS PAR LA PORTE DU JUGE, JAMAIS PAR LE TRI (un affichage ne décide pas) ═══
# AFF-ORIGINE-DU-GAIN (A-1081, Jean-Luc, 27-11-2026 à 16h40 : le jour, l'action et la revente au hasard, « joués DES DEUX
# CÔTÉS de la coupure ») : sur les 70 %, le JOUR au hasard est déjà mesuré (p_hasard_70, E4-2, ci-dessus : relu, jamais
# refait, R-708) ; l'ACTION au hasard le même jour (mode « valeur » de `MODULE_JUGEMENT.etalon_hasard`) et la REVENTE au
# hasard (mode « revente ») sont écrites ici, avec le MÊME nombre de tirages que le jour (TIRAGES_DU_FILTRE_LARGE, 199)
# — `JOUER_LES_VERSIONS.origine_du_gain_70`. p en texte « %.6g », tirages en entier ; vides si non mesurés, et la raison
# le dit.
COLONNE_P_ACTION_AU_HASARD_70 = "p_action_au_hasard_70"
COLONNE_TIRAGES_ACTION_AU_HASARD_70 = "tirages_action_au_hasard_70"
COLONNE_P_REVENTE_AU_HASARD_70 = "p_revente_au_hasard_70"
COLONNE_TIRAGES_REVENTE_AU_HASARD_70 = "tirages_revente_au_hasard_70"
COLONNE_RAISON_ORIGINE_DU_GAIN_70 = "raison_origine_du_gain_70"
# E4-4 et E5-4 (A-1103, Jean-Luc, 27-11-2026 à 21h38 : « on le fait sur les 70 % » ; 22h04 : AFFICHÉ, ne bloque plus) :
# la TAILLE D'EFFET de l'analyse de puissance, mesurée sur la courbe du compte au cours des 70 % de la version
# (`MODULE_COURBE_DU_COMPTE.effet_de_la_courbe`, appelée par `JOUER_LES_VERSIONS.effet_des_70`). Clé de l'effet →
# colonne ; Sharpe, asymétrie et aplatissement en texte « %.17g » (le flottant relu à l'identique), séances en entier ;
# vides si non mesurés, et la raison le dit.
COLONNES_DE_L_EFFET_70 = {"sharpe_par_seance": "sharpe_par_seance_70", "asymetrie": "asymetrie_70",
                          "aplatissement": "aplatissement_70", "n_seances": "seances_de_la_courbe_70"}
COLONNE_RAISON_EFFET_70 = "raison_effet_70"
RESULTATS_DES_VERSIONS = [
    "id_version", "strategie", "essai", "versions_dans_l_essai", "tp", "sl", "horizon", "univers",
    "periode_debut", "periode_fin", "operations", "reussite_pourcents_exacte", "gain_net_euros", "bareme",
    "fin_ecrite_dans_la_fiche", "cours_joues", "empreinte_des_cours", "frontiere_70_30", "embargo_seances",
    "operations_70", "reussite_pourcents_exacte_70", "gain_net_euros_70",
    # Les positions encore ouvertes à la fin des cours (versions sans durée maximale), MISES À PART, hors du total :
    # leur nombre et leur gain ou perte du moment (décision de Jean-Luc du 12-11-2026 à 09h18 ; R1 du superviseur
    # de la vente, tour 3, 13-11-2026). Zéro et « 0.00 » pour une version à durée chiffrée. Jamais lues par le tri.
    "operations_a_part_fin_des_donnees", "gain_net_euros_a_part_fin_des_donnees",
    # L'EMPREINTE DES RÉGLAGES de la version (14-11-2026, CARNET partie 1 ; superviseur R-759, §4.2) : celle de la fiche
    # fusionnée qu'on joue, écrite par JOUER au moment du jeu (`JOUER_LES_VERSIONS.empreinte_de_la_version`, qui appelle
    # `JUGE_DES_STRATEGIES.empreinte_des_reglages`, la seule définition). Le tri compte une version une fois PAR CETTE
    # COLONNE ; une fiche du registre aux mêmes réglages porte la même. Un fichier écrit avant ce jour ne l'a pas : le
    # tri le refuse (champ absent).
    "empreinte_des_reglages",
    # L'EMPREINTE DE LA FICHE DE BASE (14-11-2026, CARNET tour 3 ; superviseur R-759, §1.3) : `empreinte_des_reglages`
    # de la fiche jouée, la même sur toutes les lignes d'un fichier. Elle est une COLONNE COMMUNE du tri (ci-dessous) :
    # deux fichiers joués avec un code de module, un signal ou une période différents arrêtent le tri.
    "empreinte_de_la_fiche",
    # L'EMPREINTE DU BARÈME (19-11-2026, superviseur R-759, tour 3, I2 : la dérive du tarif se RÉPARE) : sha256 du
    # CONTENU des lignes de donnees/BAREME_FRAIS.csv qui portent le nom de la colonne `bareme`, telles que
    # MODULE_POSITIONS les lit, calculé par `JOUER_LES_VERSIONS.empreinte_du_bareme`, la seule définition. Écrite par
    # JOUER ; relue par la porte du juge (programmes/VERIFIER_LA_CHAINE.py), qui la recalcule sur le barème que le
    # juge utiliserait. Exemple : courtage REEL 0.0015 → 0.015 change l'empreinte sous le même nom « REEL ».
    "empreinte_du_bareme",
    # ═══ LOT M DU PLAN R505 (03-12-2026) — CHAMPS NEUFS, TOUS DE LA SEULE PARTIE DE RÉGLAGE (« _70 ») ═══
    # E2-1, E2-5 (A-1064, A-1078, A-1222) : LE DÉCOUPAGE FIGÉ LU par la moulinette, écrit tel que la case `epoques` d'une
    # déclaration le nomme (« TYPES DE MARCHÉ FIGÉS : <chemin> @ <empreinte> », MARQUE_DES_TYPES_DE_MARCHE_FIGES) : la
    # moulinette et le juge lisent le MÊME figé par la même fonction (`MODULE_JUGEMENT.lire_la_case_des_types_de_marche`).
    # Colonne commune du tri (ci-dessous) : deux fichiers joués sur deux figés différents ne se mêlent pas.
    "types_de_marche_figes",
    # E3-S1 (principe de Jean-Luc du 23-10-2026, loi R-505 v2 étape 3, « LA SORTIE » ① : « une position ne sort qu'à
    # l'objectif ou au stop […] les 20 jours restent un repère, avec une alerte sans vente au-delà de la 20e séance ») :
    # le NOMBRE d'opérations des 70 % tenues plus de SEANCES_DE_L_ALERTE_SANS_VENTE séances du calendrier. Une ALERTE,
    # jamais une vente ni une condition du tri.
    "operations_70_au_dela_de_l_alerte",
    # E4-3 (réunion 2, 03-12-2026 ; loi R-505 v2, étape 4, condition 3 : « pas de perte à coup sûr dans un type de marché
    # OÙ LA VERSION JOUE » ; A-1079, A-1220) : le NOMBRE de types de marché où la version joue (son réglage « quand
    # jouer », découpage DU JOUR MÊME, A-1105) qui sont perdants à coup sûr sur les opérations des 70 %, jugé par
    # `MODULE_JUGEMENT.controle_ou_la_version_joue` (le contrôle 3 de l'étape 5, R-708). Case VIDE si le contrôle est
    # INCONNU. Lu par le tri : plus de zéro → la version ne passe pas ; vide → non mesurable, elle ne passe pas.
    COLONNE_DES_TYPES_PERDANTS_70,
    # AFF-RETIRES-PAR-LA-PURGE (lot R3B, 03-12-2026 ; A-1106) : le NOMBRE d'opérations des 70 % que la purge de
    # `MODULE_JUGEMENT.coupure_70_30` retire (`n_purgees` : pour un horizon chiffré, celles revendues sur la frontière
    # ou après, A-1144 ; pour « aucune », celles non refermées avant la bande). Un entier ≥ 0, jamais vide. AFFICHÉ au
    # verdict, jamais lu par le tri.
    COLONNE_DES_RETIREES_PAR_LA_PURGE_70,
    # E4-2 (A-1301) : les deux probabilités que le tri compare, le nombre de tirages et la raison (voir leurs
    # constantes plus haut). Un fichier écrit avant le 05-12-2026 ne les porte pas : l'assemblage et le tri le refusent
    # (en-tête différent du contrat) — la moulinette se rejoue.
    COLONNE_P70, COLONNE_P_HASARD_70, COLONNE_TIRAGES_HASARD_70, COLONNE_RAISON_E4_2_70,
    # M-2 (décision de Jean-Luc du 13-12-2026 à 18h05, « 1 », après l'avis d'expert) : les placements du hasard
    # des 70 %. Un fichier écrit avant le 13-12-2026 ne la porte pas : l'assemblage et le tri le refusent (en-tête
    # différent du contrat) — la moulinette se rejoue, comme pour E4-2.
    COLONNE_PLACEMENTS_HASARD_70,
    # LOT DES MANQUES DU JUGE (05-12-2026) : l'origine du gain et la taille d'effet des 70 %, AFFICHÉES au verdict (voir
    # leurs constantes plus haut). Un fichier écrit avant le 05-12-2026 au soir ne les porte pas : l'assemblage et le tri
    # le refusent (en-tête différent du contrat) — la moulinette se rejoue, comme pour E4-2.
    COLONNE_P_ACTION_AU_HASARD_70, COLONNE_TIRAGES_ACTION_AU_HASARD_70, COLONNE_P_REVENTE_AU_HASARD_70,
    COLONNE_TIRAGES_REVENTE_AU_HASARD_70, COLONNE_RAISON_ORIGINE_DU_GAIN_70,
] + list(COLONNES_DE_L_EFFET_70.values()) + [COLONNE_RAISON_EFFET_70] + [
    # E3-MESURES-PAR-TYPE (loi R-505 v2, étape 3 : « mesure pour chacune le gain, les opérations, le résultat par époque
    # et par type de marché » ; A-1220, Jean-Luc 03-12-2026 14h23 : ce qu'elle aurait fait ailleurs « gardé quelque part
    # […] pour d'autres analyses ») : pour CHAQUE découpage de DECOUPAGES_MESURES_PAR_TYPE et chaque type de
    # TYPES_DE_MARCHE_ADMIS (INCONNU compris : un jour sans type n'est jamais rangé d'office), le nombre d'opérations
    # et le gain net des 70 %, en euros. Écrits par JOUER_LES_VERSIONS.mesures_par_type, jamais écrasés (le fichier
    # de résultats ne se réécrit pas). La somme sur les cinq types égale `operations_70` et `gain_net_euros_70`.
    colonne_par_type(mesure, decoupage, type_)
    for decoupage in DECOUPAGES_MESURES_PAR_TYPE
    for type_ in TYPES_DE_MARCHE_ADMIS
    for mesure in MESURES_PAR_TYPE
]


def cases_de_l_effet_70(effet, raison):
    """Rend les cases de l'effet des 70 % d'une ligne de RESULTATS_DES_VERSIONS : l'ÉCRITURE, à un seul endroit.

    ① RÔLE — Le contrat de l'effet des 70 % (COLONNES_DE_L_EFFET_70, COLONNE_RAISON_EFFET_70), côté écrivain (« ce qui
      se partage se déclare » : l'écrivain et le lecteur se confrontent au contrat, instructions du projet §7).
    ② CONTEXTE D'APPEL — `JOUER_LES_VERSIONS.effet_des_70`, une fois par version ; les épreuves.
    ③ ENTRÉE — `effet` : le rendu d'`MODULE_COURBE_DU_COMPTE.effet_de_la_courbe` (dictionnaire) ou None · `raison` :
      texte (vide si mesuré).
    ④ CONDITIONS D'ENTRÉE — Un effet porte les clés de COLONNES_DE_L_EFFET_70 (sinon KeyError).
    ⑤ SORTIE — UNE valeur : {colonne : texte}, les cinq colonnes.
      [rend: 1]
    ⑥ TRAITEMENT — effet None → cases vides et la raison (« non mesuré » si vide) ; sinon Sharpe, asymétrie,
      aplatissement en « %.17g », séances en entier, raison vide.
    ⑦ UNITÉ — Sharpe par séance ; sans unité ; séances.
    ⑧ POURQUOI — « %.17g » relit le même flottant : l'affichage à la porte est le calcul de la moulinette.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève KeyError.
      [sort: non]
    """
    if effet is None:
        cases = {c: "" for c in COLONNES_DE_L_EFFET_70.values()}
        cases[COLONNE_RAISON_EFFET_70] = raison or "non mesuré"
        return cases
    cases = {COLONNES_DE_L_EFFET_70[k]: "%.17g" % effet[k] for k in ("sharpe_par_seance", "asymetrie", "aplatissement")}
    cases[COLONNES_DE_L_EFFET_70["n_seances"]] = int(effet["n_seances"])
    cases[COLONNE_RAISON_EFFET_70] = ""
    return cases


def effet_70_de_la_ligne(ligne):
    """Rend (effet, raison) relus d'une ligne de RESULTATS_DES_VERSIONS : la LECTURE de l'effet des 70 %.

    ① RÔLE — Le contrat de l'effet des 70 %, côté lecteur (voir `cases_de_l_effet_70`).
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE.mesures_des_70_pour_l_affichage`, une fois par verdict ; les épreuves.
    ③ ENTRÉE — `ligne` : un dictionnaire {colonne : texte} lu du fichier de résultats assemblé.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : l'effet {mode : "au_cours", sharpe_par_seance, asymetrie, aplatissement, n_seances} ou
      None, et la raison (vide si relu).
      [rend: 2]
    ⑥ TRAITEMENT — ① une colonne absente → None, « fichier joué avant le lot des manques du juge » · ② la raison écrite
      non vide → None et elle · ③ conversion (float, int) ; une erreur → None et sa raison.
    ⑦ UNITÉ — Celles de `cases_de_l_effet_70`.
    ⑧ POURQUOI — Le mode « au_cours » est le seul que la moulinette mesure (`effet_de_la_courbe` refuse la courbe
      lissée) : il est rendu ici, texte de `MODULE_COURBE_DU_COMPTE.AU_COURS`, que l'épreuve M1 confronte.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    colonnes = list(COLONNES_DE_L_EFFET_70.values()) + [COLONNE_RAISON_EFFET_70]
    if any(c not in ligne for c in colonnes):
        return None, "colonnes de l'effet des 70 % absentes : fichier joué avant le lot des manques du juge (05-12-2026)"
    if (ligne.get(COLONNE_RAISON_EFFET_70) or "").strip():
        return None, "effet des 70 %% non mesuré par la moulinette : %s" % ligne[COLONNE_RAISON_EFFET_70].strip()
    try:
        effet = {"mode": "au_cours"}
        for k, c in COLONNES_DE_L_EFFET_70.items():
            effet[k] = int(ligne[c]) if k == "n_seances" else float(ligne[c])
    except (TypeError, ValueError) as e:
        return None, "effet des 70 %% illisible : %s" % e
    return effet, ""


def cases_de_l_origine_du_gain_70(p_action, tirages_action, p_revente, tirages_revente, raison):
    """Rend les cases de l'origine du gain des 70 % (action et revente au hasard) : l'ÉCRITURE, à un seul endroit.

    ① RÔLE — Le contrat AFF-ORIGINE-DU-GAIN côté 70 %, côté écrivain.
    ② CONTEXTE D'APPEL — `JOUER_LES_VERSIONS.origine_du_gain_70`, une fois par version ; les épreuves.
    ③ ENTRÉE — `p_action`, `p_revente` : deux p (nombre ou None) · `tirages_action`, `tirages_revente` : deux nombres
      de tirages (entier ou None) · `raison` : texte.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {colonne : texte ou entier}, les cinq colonnes.
      [rend: 1]
    ⑥ TRAITEMENT — p en « %.6g » (la forme de p_hasard_70), tirages en entier ; None → vide.
    ⑦ UNITÉ — p sans unité ; tirages.
    ⑧ POURQUOI — La même forme que les cases d'E4-2 : les trois p du côté 70 % se lisent pareil.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return {COLONNE_P_ACTION_AU_HASARD_70: "" if p_action is None else "%.6g" % p_action,
            COLONNE_TIRAGES_ACTION_AU_HASARD_70: "" if tirages_action is None else int(tirages_action),
            COLONNE_P_REVENTE_AU_HASARD_70: "" if p_revente is None else "%.6g" % p_revente,
            COLONNE_TIRAGES_REVENTE_AU_HASARD_70: "" if tirages_revente is None else int(tirages_revente),
            COLONNE_RAISON_ORIGINE_DU_GAIN_70: raison or ""}


def origine_du_gain_70_de_la_ligne(ligne):
    """Rend ({jour, action, revente}, raison) relus d'une ligne de RESULTATS_DES_VERSIONS : le côté 70 % du tableau.

    ① RÔLE — Le contrat AFF-ORIGINE-DU-GAIN côté 70 %, côté lecteur : le JOUR est p_hasard_70 (E4-2, relu), l'ACTION et
      la REVENTE les deux colonnes du lot des manques du juge.
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE.mesures_des_70_pour_l_affichage`, une fois par verdict ; les épreuves.
    ③ ENTRÉE — `ligne` : {colonne : texte}.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : {jour, action, revente} (chacun un nombre ou None) ou None si les colonnes manquent, et
      la raison (vide si les trois sont relus ; sinon les raisons écrites par la moulinette).
      [rend: 2]
    ⑥ TRAITEMENT — ① colonnes absentes → None · ② chaque p : vide → None ; sinon float ; illisible → None et la raison ·
      ③ raison = les raisons écrites non vides (E4-2 pour le jour, celle de l'origine pour les deux autres) quand un p
      manque.
    ⑦ UNITÉ — p sans unité.
    ⑧ POURQUOI — Un p manquant se DIT (A-208 : un zéro se dit, il ne se tait pas).
    ⑨ CE QUI CLOCHE — Le jour au hasard des 70 % passe par `MODULE_CONTROLE_2_DU_HASARD.mesurer_le_hasard` (exclusions
      d'A-1117, gardes d'A-1118 et A-1128) ; celui des 30 % affiché par la porte, par `MODULE_JUGEMENT.p_du_hasard` sur
      le rendu de l'étalon, sans ces gardes : deux lectures d'un même tirage, consignées (lot des manques du juge).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    sources = {"jour": COLONNE_P_HASARD_70, "action": COLONNE_P_ACTION_AU_HASARD_70,
               "revente": COLONNE_P_REVENTE_AU_HASARD_70}
    if any(c not in ligne for c in list(sources.values()) + [COLONNE_RAISON_ORIGINE_DU_GAIN_70]):
        return None, ("colonnes de l'origine du gain des 70 % absentes : fichier joué avant le lot des manques du juge "
                      "(05-12-2026)")
    valeurs, raisons = {}, []
    for nom, c in sources.items():
        texte = (ligne.get(c) or "").strip()
        try:
            valeurs[nom] = float(texte) if texte else None
        except ValueError:
            valeurs[nom] = None
            raisons.append("%s illisible (%r)" % (c, texte))
    if valeurs["jour"] is None and (ligne.get(COLONNE_RAISON_E4_2_70) or "").strip():
        raisons.append("jour : %s" % ligne[COLONNE_RAISON_E4_2_70].strip())
    if (valeurs["action"] is None or valeurs["revente"] is None) and \
            (ligne.get(COLONNE_RAISON_ORIGINE_DU_GAIN_70) or "").strip():
        raisons.append(ligne[COLONNE_RAISON_ORIGINE_DU_GAIN_70].strip())
    manque = [n for n, v in valeurs.items() if v is None]
    if manque and not raisons:
        raisons.append("non mesuré : %s" % ", ".join(manque))
    return valeurs, " ; ".join(raisons) if manque else ""


# LE SEUIL DE L'ALERTE SANS VENTE, en séances du calendrier (R-112) : la 20e séance du principe du 23-10-2026, écrite
# dans la loi R-505 v2, étape 3, « LA SORTIE » ①. Écrit ICI une fois (R-708) ; lu par JOUER_LES_VERSIONS.
SEANCES_DE_L_ALERTE_SANS_VENTE = 20
# LE DÉCOUPAGE FIGÉ QUE LA MOULINETTE LIT PAR DÉFAUT (A-1222 : « un figé des types de marché existe […] la moulinette
# doit LIRE ce figé », lot T, essai-lot-T 5b6f35a32). Écrit comme une case `epoques` ; l'option `--types-figes=` de
# JOUER_LES_VERSIONS en nomme un autre (épreuves). L'empreinte est `empreinte_sortie` de sa fiche .fige.json : un figé
# changé est refusé par `lire_le_fige`. REPOINTÉ le 03-12-2026 (réunion 4) sur le figé ARRÊTÉ AU 2026-10-30, dernière
# fin de mois (A-1231, qui tranche R3 d'A-1222 ; A-1112), produit à 22h41 par DATER_LES_TYPES_DE_MARCHE.py `figer`,
# essai-fige-1030 29dd8709c. L'ancien (arrêté au 2026-11-11, 14h35, @ ecd879fe303872f4) reste au dépôt (R-713) ; deux
# séances changent de type (2013-07-05, 2014-10-17 : le seuil d'agitation, 80e centile de la période figée, bouge).
# REPOINTÉ le 06-12-2026 (A-1346, décision de Jean-Luc du 05-12-2026 à 20h15 ; fait par le Chat sous la délégation du
# 06-12-2026 à 00h19, A-1350) sur le figé DATÉ SUR L'INDICE DEPUIS 1990 (amorce, DATER_LES_TYPES_DE_MARCHE.lire_l_amorce)
# puis coupé au 2000-01-03, même fin de mois (2026-10-30) et même fenêtre (21) que le précédent : l'époque 1 de
# 2000-2003 (824 séances) n'est plus « non terminée » ; volatilité, agitation et dates identiques au précédent ; 169
# séances de 2000 changent de sens (réserve R1 de l'expert, etudes/EXPERT_PAGAN_SOSSOUNOV_A1216_Jeu_03-12-2026). Le
# précédent (22h41 du 03-12, @ 8afc09db5e39169d) reste au dépôt (R-713). Les déclarations datées sont refaites dans le
# même lot (sabotage SR1c du lot R3A : un contrat repointé sans redéclarer doit être refusé).
TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE = (
    "TYPES DE MARCHÉ FIGÉS : donnees/types_de_marche/"
    "TYPES_DE_MARCHE_FIGES_FENETRE_21_AMORCE_1990_2000-01-03_AU_2026-10-30_Sam_05-12-2026_20h55.csv @ 72db4ed891d193ef")
# LOT R3A (03-12-2026, Q-R2-1 = J-b du lot M ; A-1197, E2-5, A-1063, A-1064 ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160 ③) :
# l'option, sans valeur, que l'enchaîneur (ENCHAINER_LA_MOULINETTE, étape « jouer ») passe TOUJOURS à
# JOUER_LES_VERSIONS. Avec elle, JOUER lit le figé que NOMME la case `epoques` de la DÉCLARATION DATÉE de la mère (la
# case que la porte du juge lit, A-1197), jamais TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE ; une déclaration absente ou
# une case qui ne nomme pas de figé ARRÊTE le jeu, motif dit. Raison : le même découpage figé sert des deux côtés de la
# coupure (R-505 v2, étape 2 ⑤) ; avant, rien ne reliait le figé lu par la moulinette à celui lu par le juge (J-b du
# lot M), et une répétition sur indice fabriqué rougissait à « E2 jouer ». Écrite ICI une fois (R-708).
OPTION_TYPES_DE_LA_DECLARATION = "--types-de-la-declaration"
# Les SEULES colonnes qu'un critère du tri peut lire : celles de la partie de réglage. Les colonnes `operations`,
# `reussite_pourcents_exacte` et `gain_net_euros` portent la période ENTIÈRE, 30 % compris : elles servent à la
# comparaison au témoin de résultats de JOUER_LES_VERSIONS, jamais au tri.
COLONNES_DU_TRI = ("operations_70", "reussite_pourcents_exacte_70", "gain_net_euros_70")
# Les colonnes qui doivent porter UNE seule valeur sur tous les fichiers que le tri réunit : sinon les versions n'ont
# pas été jouées dans les mêmes conditions (relecteur neuf, D4).
COLONNES_COMMUNES_A_UN_TRI = ("periode_debut", "periode_fin", "fin_ecrite_dans_la_fiche", "bareme", "cours_joues",
                              "empreinte_des_cours", "frontiere_70_30", "empreinte_de_la_fiche", "empreinte_du_bareme",
                              # lot M (E2-5) : un seul découpage figé par tri
                              "types_de_marche_figes")

def confronter_tous(base):
    """Confronte CHAQUE fichier de liaison à son contrat. Rend la liste des écarts.

    ① RÔLE — Donner leur valeur aux listes déclarées dans ce programme. Une liste
      de champs qui n'est jamais confrontée au fichier est une déclaration
      d'intention : le fichier peut perdre une colonne, en gagner une ou en
      renommer une, et rien ne le dit. Cette fonction ouvre les dix fichiers de
      liaison, lit leur en-tête et nomme chaque écart.
    ② CONTEXTE D'APPEL — Un seul appelant, relevé le 19-09-2026 :
      .github/workflows/collecte_abc.yml, pas « Confronter les fichiers a leurs
      contrats », qui charge ce programme comme module sous le nom `c` et appelle la
      fonction avec la racine du dépôt. Le pas sort en 1 dès qu'un écart est rendu,
      mais il porte `continue-on-error` : il rougit, il n'arrête pas la collecte des
      cours.
    ③ ENTRÉE — `base` : la racine sous laquelle chercher les dix fichiers.
      L'appelant passe la variable d'environnement GITHUB_WORKSPACE.
    ④ CONDITIONS D'ENTRÉE — La racine doit être un dossier lisible. Aucun fichier
      n'est exigé : un fichier manquant est rendu comme écart, jamais comme erreur.
    ⑤ SORTIE — UNE valeur : une liste de phrases, vide quand chaque fichier porte
      exactement les champs de son contrat — ce qui était le cas le 19-09-2026 sur
      le dépôt. Cinq formes différentes : introuvable · illisible, pour un fichier
      de signaux mal formé · vide, pas même un en-tête · N champs du contrat
      absents · N champs hors contrat.
      [rend: 1]
    ⑥ TRAITEMENT — ① pour chacun des dix noms de la table, parcourir l'arborescence
      sous la racine en sautant les dossiers archives, .git, __pycache__ et
      _site_travail, jusqu'à trouver un fichier de ce nom · ② rendre un écart si
      aucun n'est trouvé · ③ pour le fichier de signaux, le charger et passer au
      suivant si sa liste de signaux est vide, sinon prendre les clés de son premier
      signal · ④ pour un fichier en colonnes, prendre la première ligne qui n'est ni
      vide ni un commentaire, choisir comme séparateur celui des trois — point-
      virgule, virgule, tabulation — qui découpe cette ligne en le plus de morceaux,
      puis découper — ce geste vit dans `champs_de_l_en_tete` depuis le 05-11-2026
      (lot C), sans changement · ⑤ nommer les champs du contrat absents, puis les champs
      présents que le contrat ne nomme pas · ⑥ ajouter les écarts des fichiers « à venir »
      qui existent (`confronter_les_fichiers_a_venir`, depuis le 05-11-2026, lot C).
    ⑦ UNITÉ — Un NOMBRE DE CHAMPS, et un nombre de fichiers. Aucune grandeur
      physique.
    ⑧ POURQUOI — Le séparateur n'est pas supposé, il est mesuré sur l'en-tête
      lui-même. Les dix fichiers ne sont pas écrits de la même façon : mesuré le
      19-09-2026, donnees/cours_maitre.csv sépare ses colonnes par des virgules et
      gouvernance/SOCLE.csv par des points-virgules. Un contrôle qui supposerait la
      virgule verrait dans le second une seule colonne nommée
      « chemin;etat;pourquoi;lu_par », et rendrait un écart faux sur un fichier
      juste.
      Les lignes de commentaire sont sautées pour la même raison d'observation :
      gouvernance/SOCLE.csv commence par trois lignes de commentaire, dont deux
      entre guillemets, et son en-tête n'est qu'en quatrième ligne.
      Et la fonction ne corrige rien. Un écart peut être une régression comme une
      évolution voulue — une colonne ajoutée exprès la veille. Trancher appartient à
      Jean-Luc : le contrôle rend l'écart lisible, il ne décide pas.
    ⑨ CE QUI CLOCHE —
      ① Le fichier des signaux n'est presque jamais contrôlé. Quand sa liste de
      signaux est vide, la fonction passe au suivant sans rien dire — et un signal
      est rare par construction. Mesuré le 19-09-2026 : donnees/signaux_du_jour.json
      porte une liste de signaux vide, la fonction rend zéro écart, et le seul
      contrat pour lequel des épreuves existent n'a pas été confronté du tout. Le
      pas du circuit affiche alors le même silence que si tout avait été vérifié.
      ② Deux fichiers de même nom à deux endroits : le premier trouvé gagne, et
      rien ne dit qu'il y en a un second. Mesuré le 19-09-2026 dans un dossier
      d'épreuve portant deux fichiers nommés SOCLE.csv, l'un conforme, l'autre
      réduit à deux colonnes nommées X et Y : le parcours rencontre d'abord le
      conforme, la fonction rend zéro écart, et la copie fautive n'est jamais
      ouverte. Le projet tient deux fichiers de même nom à deux endroits pour un
      défaut et jamais pour une intention ; ce contrôle ne le voit pas.
      ③ Les dossiers écartés du parcours sont épelés par leur nom : archives, .git,
      __pycache__, _site_travail. Un dossier de travail créé demain sous un autre
      nom sera parcouru, et une copie qu'il contient pourra être prise pour le
      fichier officiel.
      ④ La liste des champs en écart est coupée à cinq noms sans le dire. Mesuré le
      19-09-2026 sur un fichier d'épreuve réduit aux colonnes a et b : la phrase
      rendue est « historique_mesures.csv : 27 champ(s) du contrat ABSENT(s) —
      date_mesure, strategie, comptabilite, etat, n_operations ». Le compte est
      juste, la liste en montre cinq sur vingt-sept, et rien ne signale la coupure.
      ⑤ Quand aucun des trois séparateurs n'est présent, le point-virgule est choisi
      quand même et l'en-tête entier devient un seul nom de champ. Mesuré le
      19-09-2026 sur un en-tête séparé par des espaces : « cours_maitre.csv : 1
      champ(s) HORS CONTRAT — valeur date open high low close volume source ».
      L'écart est bien signalé, mais la cause affichée est un nom de colonne absurde
      et non « séparateur introuvable ».
      ⑥ Le module de lecture des fichiers en colonnes est chargé et jamais employé :
      il est importé en tête de la fonction, et aucun appel ne s'en sert. Le
      découpage est fait à la main, ce qui ignore les guillemets : un nom de colonne
      contenant le séparateur serait coupé en deux.
      ⑦ (05-11-2026, lot C) Les fichiers « à venir » qui n'existent pas encore se taisent :
      voir le ⑨ de `confronter_les_fichiers_a_venir`.
    ⑩ EFFET — LIT l'arborescence sous la racine, puis la première ligne utile de
      chacun des fichiers trouvés — ou le contenu entier pour le fichier de signaux,
      qui est chargé en mémoire. N'écrit rien, n'affiche rien, ne touche pas au
      réseau.
    ⑪ TERMINAISON — Rend la main dans tous les cas prévus. Elle ne lève pas sur un
      fichier de signaux mal formé : l'échec de chargement est rattrapé et rendu
      comme écart. Elle peut lever si un fichier trouvé ne s'ouvre pas du tout, par
      exemple faute de droits de lecture. Aucun de ses appels ne se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      un contrat : une des listes de noms de champs déclarées dans ce programme
      un fichier de liaison : un fichier qu'un programme écrit et qu'un autre lit,
        seul lien entre deux programmes qui ne s'appellent jamais
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par
        GitHub Actions — collecte, versement, signaux, positions, mesure,
        surveillance.
    
      la racine : le dossier reçu sur la ligne de commande, celui dont on classe les fichiers — en général un clone du dépôt.
      la table : `CRITERES_VALIDATION_EXPERTS`, lignes 1730 à 1740, qui porte les neuf seuils et le sens de comparaison de chacun
      le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet n'en étant qu'une copie de lecture
      le projet : le dossier reçu sur la ligne de commande, celui que le radar examine
      un signal : le repérage, sur la dernière séance connue, d'une configuration de cours qui déclenche une simulation d'achat.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    import csv as _csv, json as _json, os as _os
    ecarts = []
    for nom, attendus in CONTRATS_PAR_FICHIER.items():
        chemin = None
        for r, sd, fs in _os.walk(base):
            sd[:] = [x for x in sd if x not in ("archives", ".git", "__pycache__", "_site_travail")]
            if nom in fs:
                chemin = _os.path.join(r, nom); break
        if chemin is None:
            ecarts.append(f"{nom} : INTROUVABLE — un contrat sans fichier est un lien mort")
            continue
        if nom.endswith(".json"):
            try:
                d = _json.load(open(chemin, encoding="utf-8"))
            except Exception as e:
                ecarts.append(f"{nom} : ILLISIBLE ({type(e).__name__})"); continue
            sg = d.get("signaux") or []
            if not sg:
                continue   # pas de signal ce jour-la : rien a confronter, et ce n est pas un ecart
            trouves = list(sg[0].keys())
        else:
            trouves = champs_de_l_en_tete(chemin)
            if trouves is None:
                ecarts.append(f"{nom} : VIDE — pas même un en-tête"); continue
        manquants = [c for c in attendus if c not in trouves]
        surnumeraires = [c for c in trouves if c not in attendus]
        if manquants:
            ecarts.append(f"{nom} : {len(manquants)} champ(s) du contrat ABSENT(s) — "
                          + ", ".join(manquants[:5]))
        if surnumeraires:
            ecarts.append(f"{nom} : {len(surnumeraires)} champ(s) HORS CONTRAT — "
                          + ", ".join(surnumeraires[:5]))
    # LES FICHIERS « À VENIR » (lot C, 05-11-2026) : confrontés s'ils existent, muets sinon (FICHIERS_A_VENIR).
    ecarts += confronter_les_fichiers_a_venir(base)
    return ecarts


if __name__ == "__main__":
    import sys as _sys
    base = _sys.argv[1] if len(_sys.argv) > 1 else "."
    ec = confronter_tous(base)
    # LES DEUX FICHIERS QUE LE RITUEL FAIT LIRE, surveilles de la meme facon.
    # LE MOTIF SE CALIBRE SUR L EN-TETE QUE LE PROGRAMME ECRIT VRAIMENT.
    # Mon premier motif cherchait « ECRIT LE AAAA-MM-JJ » — un en-tete que
    # j avais ajoute le matin puis RETIRE l apres-midi, quand Cowork a
    # montre qu il creait un second ecrivain sur le fichier.
    # **Le controle cherchait donc une ligne qui n existait plus, et
    # rendait « ne porte PAS sa date » sur un fichier qui la porte.**
    # Le radar ecrit : « # AUDIT ECOSYSTEME CAC 40 — Mer 16-09-2026 17h50 ».
    # Les deux fichiers et leurs motifs vivent dans FABRIQUES_DU_SOIR (30-09-2026).
    for _ch, _mo, _q in FABRIQUES_DU_SOIR:
        _d = fabrique_du_jour(base, _ch, _mo, _q)
        if _d:
            ec = list(ec) + [_d]
    print(f"  {len(CONTRATS_PAR_FICHIER)} fichier(s) sous contrat")
    if ec:
        print(f"  *** {len(ec)} ECART(S) ***")
        for e in ec:
            print("   !!", e)
        _sys.exit(1)
    print("  aucun ecart : chaque fichier porte exactement les champs de son contrat")

# SÉRIE DE L'INDICE CAC 40 DIVIDENDES RÉINVESTIS (PX1GR), MENSUELLE — lue par AFFICHER_LE_VERDICT pour AFF-6 (A-1352,
# A-783, A-315). Deux exports Investing de Jean-Luc du 06-12-2026 ; chaque ligne « AAAA-MM-01 » porte la CLÔTURE DU MOIS
# (format français : « 15.436,40 ») ; les deux fichiers se recouvrent sur 2020 et y concordent. Écrit ici une fois (R-708).
SERIES_PX1GR_MENSUELLES = (
    "donnees/sources_indice/investing_PX1GR_mensuel_06-12-2026/PX1GR_mensuel_2000-01_2020-12.csv",
    "donnees/sources_indice/investing_PX1GR_mensuel_06-12-2026/PX1GR_mensuel_2020-01_2026-12.csv",
)

# LES CIRCUITS GITHUB ET LA BRANCHE main — QUI EMPÊCHE UNE INSTALLATION (règle A-818, assouplie le 09-12-2026).
# Règle A-818 (Jean-Luc, 15-11-2026 à 15h42) : INSTALLER n'installait que si AUCUN passage GitHub ne tournait ni
# n'attendait, au dépôt public comme au privé. Décision de Jean-Luc du 09-12-2026 à 17h23, « Alors c'est oui », à la
# proposition du Chat : A-818 ne bloque plus que pour le CIRCUIT DU SOIR et la CERTIFICATION, plus pour les passages
# d'épreuves. Raison : à 17h06, l'installation de travail-tranches-grille (DÉPLOYABLE) avait été refusée « ARRÊT (code 3)
# — 3 passage(s) en cours » alors que ce n'étaient que des « Epreuves longues d'un tenant », dont chaque tâche joue une
# pointe fixée d'avance : une installation ne change rien à ce qu'elles jouent.
# LA PROPRIÉTÉ, en une phrase : un passage EMPÊCHE l'installation si son circuit LIT ou POUSSE main (au privé, ou au
# public que REPUBLIER pousse juste après) ailleurs qu'à la pointe fixée à son départ ; il NE L'EMPÊCHE PAS si toutes
# ses tâches travaillent sur une pointe figée et ne poussent que sur des branches autres que main.
# ET SUR UNE VERSION EN ATTENTE SEULEMENT : un passage toléré ici bloque quand même s'il tourne sur main (ou toute branche
# qui ne commence pas par « travail- ») — superviseur R-759 du 09-12-2026, voir INSTALLER.classer_un_passage.
# POURQUOI UNE TABLE ET PAS LA SEULE LECTURE DE LA FICHE : ce qu'un programme Python lancé par une fiche fait de main ne
# se lit pas dans la fiche. Le classement est donc DÉCLARÉ ici,
# entrée par entrée, avec sa preuve ; et `ecarts_d_un_circuit_a_pointe_figee` VÉRIFIE sur le texte de la fiche chaque
# entrée déclarée non bloquante (tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py, famille K, qui rougit aussi
# si une fiche du dépôt, du fabricant ou de circuits_publics_a_installer/ n'est pas classée ici).
# Clé : (dépôt, fichier de la fiche) ; dépôt « public » ou « prive » — INSTALLER cherche par le FICHIER (« path » du
# passage rendu par l'API de GitHub). « nom » : le « name: » de la fiche, pour le lecteur (confronté par l'épreuve K1).
# Un fichier absent d'ici BLOQUE (prudence, R-734). Relevé du Chat du 09-12-2026, preuves ligne par ligne sur le public à a40a317 et le privé à
# 088932382 (numéros de ligne de ces versions-là).
import re as _re   # module sans import en tête : comme les fonctions plus haut, sous le nom _re
DEPOT_DES_CIRCUITS_PUBLIC, DEPOT_DES_CIRCUITS_PRIVE = "public", "prive"
CIRCUITS_ET_MAIN = {
    (DEPOT_DES_CIRCUITS_PUBLIC, "circuit_du_soir.yml"): {
        "nom": "Circuit du soir", "bloque": True,
        "raison": "nommé par la décision du 09-12-2026 ; le job « collecte » reclone le privé SANS ref (l.140-145, "
                  "donc main au départ du job, pas du passage) et pousse sur main à plusieurs pas (l.210-391), dont "
                  "un « git push » nu sans pull (l.261)"},
    (DEPOT_DES_CIRCUITS_PUBLIC, "certifier_la_version.yml"): {
        "nom": "Certifier la version", "bloque": True,
        "raison": "nommé par la décision du 09-12-2026 ; « ref: main » (l.59), « git fetch -q origin main » puis "
                  "lecture des certificats partiels à la pointe de main (l.316-317), « pull --rebase origin main » "
                  "et poussée sur main (l.220, 339, 366)"},
    (DEPOT_DES_CIRCUITS_PUBLIC, "epreuves_longues.yml"): {
        "nom": "Epreuves longues d'un tenant", "bloque": False,
        "raison": "le job « preparer » clone la version demandée une fois (ref: inputs.version, l.85) et fixe sa "
                  "pointe (sha, l.184) ; « jouer » clone le privé à cette pointe (ref: needs.preparer.outputs.sha, "
                  "l.217) et le vérifie (l.296) ; la seule poussée va sur epreuves-longues/<passage>/<code> (l.363)"},
    (DEPOT_DES_CIRCUITS_PUBLIC, "series_longues.yml"): {
        "nom": "Series longues de sabotages", "bloque": False,
        "raison": "même forme que les épreuves longues : « preparer » fixe la pointe (ref: inputs.version l.158, sha "
                  "l.302) ; « jouer » et « rassembler » clonent needs.preparer.outputs.sha (l.330, 494) et le vérifient "
                  "(l.394, 592) ; poussées sur series-longues/<passage>/… seulement (l.463, 671), lecture des seules "
                  "branches des parts (l.520)"},
    (DEPOT_DES_CIRCUITS_PUBLIC, "demande_de_serie.yml"): {
        "nom": "Demande de serie (relais)", "bloque": False,
        "raison": "ne clone pas le privé et ne pousse rien : il lit le commit public qui l'a lancé (checkout l.42, "
                  "fetch-depth 2) et appuie sur un bouton (gh workflow run, l.281-290) ; un circuit qu'il lance est "
                  "classé pour lui-même quand il tourne (la certification lancée par une demande « examen » bloque)"},
    (DEPOT_DES_CIRCUITS_PUBLIC, "alimenter_github.yml"): {
        "nom": "Alimenter GitHub", "bloque": True,
        "raison": "« git clone » du privé SANS branche (l.61 : main au moment du clone) ; ALIMENTER_GITHUB.py publie "
                  "au public avec le fabricant de main et lit refs/remotes/origin/main (programme l.628-629) : une "
                  "installation suivie de REPUBLIER change main sous ses pieds (prudence : il LIT main)"},
    (DEPOT_DES_CIRCUITS_PUBLIC, "publication_automatique.yml"): {
        "nom": "Publication automatique des versions en attente", "bloque": True,
        "raison": "fiche de circuits_publics_a_installer/, NON INSTALLÉE au public le 09-12-2026 ; « git clone » du "
                  "privé SANS branche (l.53 : main) pour publier les versions en attente (prudence : il LIT main)"},
    (DEPOT_DES_CIRCUITS_PUBLIC, "essai_archives_web.yml"): {
        "nom": "Essai archives du web", "bloque": True,
        "raison": "posée à la main au public (absente du privé) ; checkout du privé sans ref (l.18-20 : main) puis "
                  "« git pull -q --rebase && git push -q » (l.34) : pousse sur main"},
    (DEPOT_DES_CIRCUITS_PUBLIC, "telecharger_consensus_archive.yml"): {
        "nom": "Telecharger le consensus archive", "bloque": True,
        "raison": "posée à la main au public (absente du privé) ; checkout du privé sans ref (l.24-26 : main) puis "
                  "« git pull -q --rebase && git push -q » (l.43) : pousse sur main"},
    (DEPOT_DES_CIRCUITS_PRIVE, "collecte_abc.yml"): {
        "nom": "Collecte ABC Bourse", "bloque": True,
        "raison": "modèle du circuit du soir : « git pull --rebase origin main && git push » (l.84, 243, 292, 438), "
                  "« git push » nu (l.162)"},
    (DEPOT_DES_CIRCUITS_PRIVE, "collecte_consensus.yml"): {
        "nom": "Relevé du consensus EasyBourse", "bloque": True,
        "raison": "« git pull --rebase origin main && git push » (l.51) : pousse sur main"},
    (DEPOT_DES_CIRCUITS_PRIVE, "comparer_google_abc.yml"): {
        "nom": "Comparer Google et ABC", "bloque": True,
        "raison": "« git pull --rebase origin main && git push » (l.63) : pousse sur main"},
    (DEPOT_DES_CIRCUITS_PRIVE, "rattrapage_du_matin.yml"): {
        "nom": "Rattrapage du matin", "bloque": True,
        "raison": "relance la collecte sur la branche par défaut (« gh workflow run collecte_abc.yml --ref "
                  "default_branch », l.50) : il déclenche une poussée sur main"},
    (DEPOT_DES_CIRCUITS_PRIVE, "certifier.yml"): {
        "nom": "Certifier la version", "bloque": True,
        "raison": "ne pousse pas (checkout du commit du passage, l.43 ; CERTIFIER_LA_VERSION.py sans git push) et ne "
                  "tourne plus (quota du privé) ; classé BLOQUANT parce qu'il porte le nom de la certification que la "
                  "décision du 09-12-2026 nomme (la règle la plus stricte prime)"},
}

# Les motifs de `ecarts_d_un_circuit_a_pointe_figee`, chacun avec la VRAIE ligne qui l'a calibré (R-732).
# « ref: main » (certifier_la_version.yml l.59) ; « origin main », « origin/main », « refs/heads/main » (circuit_du_soir.yml
# l.114, certifier_la_version.yml l.316) ; la branche par défaut (rattrapage_du_matin.yml l.50).
MOTIF_DE_MAIN_NOMMEE = _re.compile(r"(?:\bref:\s*[\"']?main\b|\borigin[ /]main\b|refs/heads/main\b|"
                                   r"--ref\s+[\"']?main\b|default_branch)")
# Une COMMANDE git et sa sous-commande : « git », ses options (« -C <dossier> », « -c <clé=valeur> », « -q »…, un
# tableau « "${A[@]}" »), puis le mot de la sous-commande. Calibré sur « git "${A[@]}" fetch » (series_longues.yml l.520)
# et sur un cas qui doit ÉCHOUER : « le clone du depot prive » dans un message (epreuves_longues.yml l.112), qui n'est pas
# une commande « clone ».
MOTIF_D_UNE_COMMANDE_GIT = _re.compile(r"\bgit(?:\s+(?:-[Cc]\s+\S+|-\S+|\"\$\{?\w+(?:\[@\])?\}?\"))*\s+([a-z-]+)\b")
# Où finit une commande dans une ligne de shell.
FIN_D_UNE_COMMANDE = _re.compile(r"\s*(?:;|&&|\|\||\||\bthen\b|$)")
REF_D_UNE_POINTE_FIGEE = _re.compile(r"^\s*ref:\s*\$\{\{\s*(?:needs\.[A-Za-z0-9_-]+\.outputs\.sha|inputs\.version)\s*\}\}\s*$")


def ecarts_d_un_circuit_a_pointe_figee(texte):
    """Rend ce qui, dans le texte d'une fiche de circuit, contredit « toutes ses tâches travaillent sur une pointe figée
    et ne poussent pas sur main ».

    ① RÔLE — Vérifier sur la fiche elle-même chaque circuit que CIRCUITS_ET_MAIN déclare non bloquant (décision de
      Jean-Luc du 09-12-2026 à 17h23, A-818).
    ② CONTEXTE D'APPEL — L'épreuve tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py (famille K), sur les fiches
      du dépôt, de circuits_publics_a_installer/ et du fabricant.
    ③ ENTRÉE — `texte` : le texte entier d'une fiche `.github/workflows/*.yml`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des écarts « l.<n> <motif> : <ligne> » ; vide si rien ne contredit.
      [rend: 1]
    ⑥ TRAITEMENT — Lignes de commentaire (« # » en tête) sautées. Chaque ligne passe les MOTIFS_DE_MAIN_DANS_UNE_FICHE.
      Chaque pas « uses: actions/checkout » qui porte « repository: » (un AUTRE dépôt que celui du passage, cloné à la
      branche par défaut s'il n'a pas de ref) doit porter une ligne « ref: » de la forme REF_D_UNE_POINTE_FIGEE ; le
      pas s'étend jusqu'à la première ligne non vide dont le retrait n'est pas plus grand que celui de son tiret.
    ⑦ UNITÉ — Numéros de ligne comptés à partir de 1.
    ⑧ POURQUOI — Décision du 09-12-2026, mot pour mot : « Alors c'est oui » (A-818 ne bloque plus que pour le circuit
      du soir et la certification, plus pour les passages d'épreuves) ; la raison vérifiée par le Chat : « chaque tâche
      clone le privé à une pointe fixée (ref: needs.preparer.outputs.sha) […] une installation ne change rien à ce
      qu'elle joue ». Une déclaration qui n'est pas vérifiée sur la fiche finirait par mentir.
    ⑨ CE QUI CLOCHE — Lecture de texte, pas de YAML : une branche passée par une variable (« $BRANCHE » valant main)
      ou ce que fait un programme Python lancé par la fiche n'est pas vu. « ref: ${{ inputs.version }} » est admis ici
      parce qu'il fixe la pointe du job de préparation, mais il N'ADMET PAS main : une épreuve ou une série sur main
      encore en attente clonerait le main d'après l'installation et tomberait (pointe demandée ≠ pointe actuelle,
      epreuves_longues.yml l.111 ; code public ≠ privé, l.142 — superviseur R-759 du 09-12-2026). Ce cas est fermé par
      la BRANCHE du passage : INSTALLER.classer_un_passage ne tolère un circuit à pointe figée que sur « travail-… ».
      Un circuit déclaré BLOQUANT n'est pas vérifié ici : bloquer de trop n'est jamais dangereux.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    lignes = texte.splitlines()
    ecarts = []
    for i, ligne in enumerate(lignes, 1):
        if ligne.lstrip().startswith("#"):
            continue
        if MOTIF_DE_MAIN_NOMMEE.search(ligne):
            ecarts.append(f"l.{i} main nommée comme référence : {ligne.strip()[:120]}")
        for m in MOTIF_D_UNE_COMMANDE_GIT.finditer(ligne):
            reste = ligne[m.end():]
            reste = reste[:FIN_D_UNE_COMMANDE.search(reste).start()]
            if m.group(1) == "clone":
                ecarts.append(f"l.{i} clone sans pointe (main au moment du clone) : {ligne.strip()[:120]}")
            elif m.group(1) == "push" and ":refs/heads/" not in reste:
                ecarts.append(f"l.{i} poussée sans destination « <commit>:refs/heads/<branche> » : {ligne.strip()[:120]}")
    for i, ligne in enumerate(lignes):
        m = _re.match(r"^(\s*)-\s+uses:\s*actions/checkout@", ligne)
        if not m:
            continue
        tiret = len(m.group(1))
        pas = []
        for suite in lignes[i + 1:]:
            if suite.strip() and len(suite) - len(suite.lstrip(" ")) <= tiret:
                break
            pas.append(suite)
        if any(_re.match(r"^\s*repository:", s) for s in pas) and not any(REF_D_UNE_POINTE_FIGEE.match(s) for s in pas):
            ecarts.append(f"l.{i + 1} clone d'un autre dépôt sans « ref: » de pointe figée : {ligne.strip()}")
    return ecarts


# LES BRANCHES DE JEU DU LANCEUR (A-1559) — une forme de NOM partagée par six lecteurs : ALIMENTER_GITHUB (qui ne les
# fait jamais jouer), ETAT_DES_TRAVAUX, QUI_FAIT_QUOI, RELEVER_LE_PERIMETRE, BOUCLE_DE_CHECK (qui ne les comptent
# jamais comme un travail). LANCER_UNE_STRATEGIE les nomme par BRANCHE_DE_JEU (« travail-jouer-%s-%s-tranches »).
# Le motif exige le préfixe ET le suffixe : « travail-shb1-tranches » (une vraie version en attente, 12-12-2026)
# reste un travail ; « travail-tranches-grille » aussi. Écrit ici, et non dans ALIMENTER_GITHUB, depuis le
# 20-12-2026 : ETAT_DES_TRAVAUX est lu par le juge, et charger ALIMENTER_GITHUB depuis lui faisait entrer dans
# l'empreinte du juge un chargement que l'analyse ne sait pas résoudre (le fabricant de main) — l'empreinte n'était
# plus calculée, et le test d'arrivée rougissait (passage 50582726113, 20-12-2026 à 06h58).
MOTIF_DES_BRANCHES_DE_JEU = _re.compile(r"^travail-jouer-[A-Za-z0-9._-]+-tranches$")


def branche_de_jeu(nom):
    """Rend vrai si `nom` est une branche de jeu du lanceur (travail-jouer-<S>-<E>…-tranches), jamais un travail.

    ① RÔLE — La seule reconnaissance d'une branche de jeu (R-708 : deux implémentations d'une même chose divergent
      toujours).
    ② CONTEXTE D'APPEL — ALIMENTER_GITHUB, ETAT_DES_TRAVAUX, QUI_FAIT_QUOI, RELEVER_LE_PERIMETRE, BOUCLE_DE_CHECK.
    ③ ENTRÉE — `nom` : le nom court. Exemples : « travail-jouer-IND-001-RETEST-E01-tranches » → vrai ;
      « travail-shb1-tranches », « travail-b » → faux.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un booléen.
      [rend: 1]
    ⑥ TRAITEMENT — MOTIF_DES_BRANCHES_DE_JEU.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Commentaire de MOTIF_DES_BRANCHES_DE_JEU.
    ⑨ CE QUI CLOCHE — La forme est recopiée de LANCER_UNE_STRATEGIE.BRANCHE_DE_JEU (texte, non importé).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return bool(MOTIF_DES_BRANCHES_DE_JEU.match(nom))
