#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DU LOT T — les types de marché de la grille R-505 v2 : lignes E2-2 (calme et agité mesurés par la
turbulence, fenêtre de 21 séances), E2-3 (seuils fixés par programme avec leur raison, résultat affiché aux autres
seuils, jamais rechoisi) et E2-4 (durées minimales de Pagan et Sossounov, condition d'expert remplie sous réserves).
Jeu 03-12-2026 (Paris), lot T du plan PLAN_DES_57_CRITERES. Simulation uniquement.

① RÔLE — Éprouver, cas par cas, ce que ces trois lignes exigent, sur les VRAIS programmes
  (programmes/DATER_LES_TYPES_DE_MARCHE.py, programmes/MODULE_QUAND_JOUER.py) et sur le VRAI indice ; puis SABOTER
  une copie du programme et exiger que le cas visé ROUGISSE (R-731 : une épreuve qui reste verte quand on retire ce
  qu'elle teste est une décoration).
② CONTEXTE D'APPEL — À la main ou sur GitHub :
  `python3 -B tests/EPREUVES_DU_LOT_T_Jeu_03-12-2026.py <racine>` : tous les cas, puis tous les sabotages ;
  `… <racine> --cas <nom>` : un seul cas, sur le vrai programme (code 0 s'il est vert, 1 s'il rougit) ;
  `… <racine> --sabotage "<nom>"` : un seul sabotage (code 0 si son cas ROUGIT, 1 s'il reste vert, 2 si le
  sabotage n'a pas pu se poser). Ces deux modes servent au prouveur des lignes branchées (A-1217 : « le programme
  neutralise la fonction nommée, joue le cas nommé seul et exige qu'il rougisse »).
  `… --un-cas <nom> <racine>` : le PROTOCOLE D'UN CAS du prouveur (CONTRATS_DES_FICHIERS.OPTION_D_UN_CAS, « --un-cas
  CAS RACINE ») ; il est ramené à `<racine> --cas <nom>` et rend les mêmes codes (0 vert, 1 rouge, 2 cas inconnu ou
  arguments faux). Ajouté le Ven 04-12-2026 (dette DETTE_UNCAS) : sans lui, le prouveur ne lançait jamais ce fichier
  et laissait E2-2 et E2-3 NON_ÉPROUVÉES.
③ ENTRÉE — argv[1] : la racine du dépôt ; argv[2..3] facultatifs, voir ②.
④ CONDITIONS D'ENTRÉE — Sous la racine : donnees/sources_indice/INDICE_CAC40.csv, donnees/CALENDRIER_EURONEXT.csv,
  donnees/REGLAGES_DES_TYPES_DE_MARCHE.csv et les programmes nommés dans PROGRAMMES ; tests/
  EPREUVES_DES_TYPES_DE_MARCHE_Ven_27-11-2026.py (on en IMPORTE les aides, R-708).
⑤ SORTIE — UN code de sortie (voir ②) ; sans option : 0 si tous les cas sont verts ET chaque sabotage fait rougir
  son cas, 1 sinon (R-734 : un contrôle qui n'a pas pu tourner ne se tait pas).
⑥ TRAITEMENT — ① charger le programme · ② jouer les cas · ③ pour chaque sabotage : copier les programmes de
  PROGRAMMES dans un dossier temporaire, remplacer UN fragment (présent exactement une fois, sinon échec), recharger,
  rejouer le cas visé, exiger qu'il rougisse.
⑦ UNITÉ — Séances, mois, fractions, écart-type de rendements logarithmiques quotidiens.
⑧ POURQUOI — Décisions de Jean-Luc : A-1215 (03-12-2026, 14h09, « Mesurer d'abord : critère écrit d'avance,
  comparaison de 5, 10, 21, 63 séances et du rapport 21/63 sur l'indice, puis fenêtre figée »), appliquée par
  A-1218 (21 séances) ; A-1216 (14h11, « Un agent expert neuf l'analyse et le vérifie, puis Cowork le relit »),
  appliquée par A-1219 (« oui sous réserves ») ; A-1078 étape 2 ③ (27-11-2026, 16h03 : « Les seuils […] sont fixés
  par programme, avec leur raison […], et le résultat est toujours AFFICHÉ aux autres seuils ») ; A-1067 (le garde-
  fou refuse le verdict tant qu'une ligne décidée n'a pas sa fonction réelle et une épreuve qui mord). R-731, R-732
  (cas tirés de vraies lignes de l'indice : la séance du 2008-10-10, les retournements mensuels du portage
  indépendant de la relecture V1), R-734.
⑨ CE QUI CLOCHE — ① Les cas lisent l'INDICE CAC 40 au-delà du 2018-10-12 (t1, t2 : toute la période ; t5 : jusqu'au
  2026-10-02 ; t6 : jusqu'au 2026-10-02) — permis : le découpage se fait sur l'indice seul (A-1064), jamais sur un
  résultat de stratégie ; aucun cas ne lit un cours d'action ni un résultat de stratégie. t4 date jusqu'au 2018-10-12.
  ② La réserve R1 de l'expert (époques des bouts « non terminées ») n'est PAS tranchée ici : t6 vérifie seulement que
  le champ `phase_terminee` est produit et affiché. ③ Le recalcul indépendant de t1 (écart-type de population) et de
  t4 (jointure par date) est écrit ici ; il reprend la définition de la loi, pas le code du programme.
⑩ EFFET — Écrit dans des dossiers temporaires, effacés à la fin ; ne touche pas la racine.
⑪ TERMINAISON — Rend la main ; tout est borné par les données.
"""
import contextlib, csv, importlib.util, io, math, os, shutil, statistics, sys, tempfile, traceback

PROG = "DATER_LES_TYPES_DE_MARCHE"
# Les programmes copiés pour un sabotage : DATER et ses trois voisins (comme l'épreuve L5), plus MODULE_QUAND_JOUER,
# lecteur du réglage de fenêtre pour le découpage du jour même (A-1105).
PROGRAMMES = (PROG, "CONTRATS_DES_FICHIERS", "CALENDRIER_DE_LA_BOURSE", "METEO_DU_MARCHE", "MODULE_QUAND_JOUER")
FENETRE_DECIDEE = 21           # séances — A-1215 et A-1218 (donnée décidée, comme les valeurs fixées par e01 de L5)
SEANCE_REELLE = "2008-10-10"   # R-732 : une vraie séance de l'indice, en pleine crise (agitée quel que soit le réglage)
COUPURE_70 = "2018-10-12"      # fin des 70 % (A-1215 ①)
TEMPORAIRES = []
ICI = os.path.dirname(os.path.abspath(__file__))


def _aides():
    """Importe les aides de l'épreuve L5 (R-708 : importer, jamais réécrire).

    ① RÔLE — Avoir `charger`, `racine_avec_reglages`, `doit_lever`, `PORTAGE_MOIS`, `FIN` de l'épreuve existante.
    ② CONTEXTE D'APPEL — Le haut de ce fichier.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — tests/EPREUVES_DES_TYPES_DE_MARCHE_Ven_27-11-2026.py est à côté de ce fichier.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — importlib par chemin ; le module ne fait rien à l'import (il ne définit que des fonctions).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — Ses dossiers temporaires vont dans SA liste TEMPORAIRES, vidée aussi par `main`.
    ⑩ EFFET — Exécute le haut du module importé.
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location("aides_l5", os.path.join(ICI, "EPREUVES_DES_TYPES_DE_MARCHE_Ven_27-11-2026.py"))
    a = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(a)
    return a


A = _aides()


def vols_independantes(prix, f):
    """Écart-type de population des f derniers rendements logarithmiques, recalculé ici, séance par séance.

    ① RÔLE — Donner une valeur attendue écrite SANS le code du programme (statistics.pstdev).
    ② CONTEXTE D'APPEL — `t1_fenetre_d_agitation`.
    ③ ENTRÉE — `prix` : les clôtures · `f` : la fenêtre, en séances.
    ④ CONDITIONS D'ENTRÉE — f ≥ 2.
    ⑤ SORTIE — UNE valeur : liste de même longueur que `prix`, None tant que f rendements ne sont pas connus.
      [rend: 1]
    ⑥ TRAITEMENT — rendements ln(p[i] ÷ p[i−1]) ; à la séance i (i ≥ f), pstdev des rendements i−f+1 … i.
    ⑦ UNITÉ — Écart-type d'un rendement quotidien en logarithme.
    ⑧ POURQUOI — Loi R-505 v2, étape 2 ② : « le CALME et l'AGITÉ se mesurent par la turbulence » ; A-1215 : la
      mesure du soir t n'utilise que ce qui est connu à la clôture de t.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    r = [None] + [math.log(prix[i] / prix[i - 1]) for i in range(1, len(prix))]
    return [None if i < f else statistics.pstdev(r[i - f + 1:i + 1]) for i in range(len(prix))]


def t1_fenetre_d_agitation(m, racine):
    """E2-2 — L'agitation du découpage se mesure sur la fenêtre DÉCIDÉE (21 séances), avec le seuil du 80e centile.

    ① RÔLE — Prouver que `dater` mesure la turbulence par `volatilites` à la fenêtre du fichier des réglages, et
      range calme ou agité par `seuil_d_agitation`.
    ② CONTEXTE D'APPEL — `CAS`.
    ③ ENTRÉE — `m` : le programme (original ou saboté) · `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien ; lève AssertionError si une propriété est fausse.
      [rend: rien]
    ⑥ TRAITEMENT — ① le réglage lu vaut 21 · ② `dater(racine)` : les 21 premières séances sont INCONNUES, la 22e
      non · ③ chaque volatilité égale le recalcul indépendant à 1e-6 près (arrondi du programme) · ④ le seuil égale le
      rang int(0,8 × N) des volatilités recalculées · ⑤ la séance réelle du 2008-10-10 porte la volatilité recalculée
      et l'agitation qui s'en déduit · ⑥ `volatilites` et `seuil_d_agitation` appelés directement donnent les mêmes
      valeurs.
    ⑦ UNITÉ — Séances ; écart-type de rendements logarithmiques.
    ⑧ POURQUOI — A-1215 et A-1218 (21 séances) ; A-1078 ⑦ et A-1064 ② (80e centile) ; R-732 (vraie séance).
    ⑨ CE QUI CLOCHE — Le seuil du découpage APRÈS COUP voit toute la période (⑨ ③ du programme) : c'est la loi pour
      dater le passé ; le jour même, MODULE_QUAND_JOUER prend le passé seul (cas t2).
    ⑩ EFFET — Lit les données.
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    reg = m.lire_les_reglages(racine)
    assert reg["fenetre_de_volatilite"] == FENETRE_DECIDEE, reg["fenetre_de_volatilite"]
    lignes, ctx = m.dater(racine)
    f = FENETRE_DECIDEE
    assert all(l["type"] == "INCONNU" for l in lignes[:f]) and lignes[f]["type"] != "INCONNU", \
        [l["type"] for l in lignes[f - 2:f + 2]]
    prix = [l["cloture"] for l in lignes]
    attendu = vols_independantes(prix, f)
    for l, v in zip(lignes, attendu):
        assert (l["volatilite"] == "") == (v is None), (l["date"], l["volatilite"], v)
        if v is not None:
            assert abs(l["volatilite"] - v) < 1e-6, (l["date"], l["volatilite"], v)
    connues = sorted(v for v in attendu if v is not None)
    seuil = connues[min(len(connues) - 1, int(0.80 * len(connues)))]
    assert abs(ctx["seuil_d_agitation"] - seuil) < 1e-15, (ctx["seuil_d_agitation"], seuil)
    k = next(i for i, l in enumerate(lignes) if l["date"] == SEANCE_REELLE)
    assert lignes[k]["agitation"] == (m.AGITE if attendu[k] > seuil else m.CALME) == m.AGITE, (lignes[k], attendu[k], seuil)
    direct = m.volatilites(prix, f)
    assert abs(direct[k] - attendu[k]) < 1e-15 and m.seuil_d_agitation(direct, 0.80) == ctx["seuil_d_agitation"]


def t2_jour_meme_lit_la_fenetre(m, racine):
    """E2-2 — Le découpage DU JOUR MÊME (celui qui décide du contrôle 3 et du hasard, A-1105) lit la même fenêtre.

    ① RÔLE — Prouver que `MODULE_QUAND_JOUER.decoupage_par_defaut` prend la fenêtre du fichier des réglages (21), et
      non une valeur écrite dans le code.
    ② CONTEXTE D'APPEL — `CAS`.
    ③ ENTRÉE — `m` : le programme des types (son dossier porte aussi MODULE_QUAND_JOUER) · `racine` : la racine.
    ④ CONDITIONS D'ENTRÉE — MODULE_QUAND_JOUER.py, METEO_DU_MARCHE.py et leurs voisins sont dans le dossier de `m`.
    ⑤ SORTIE — Rien ; lève si la propriété est fausse.
      [rend: rien]
    ⑥ TRAITEMENT — charger MODULE_QUAND_JOUER depuis le dossier de `m` (`_programmes_du_dossier`), puis exiger que
      `decoupage_par_defaut(racine).types` égale `decoupage_du_jour_meme(indice, 21, 0,80).types`, et diffère de celui à
      20 séances (l'ancien choix délégué d'A-1163).
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — A-1215 « À QUOI ÇA SERT » : « l'agitation mesurée LE JOUR MÊME décide du contrôle 3 du juge et du
      tirage du hasard (A-1105) ».
    ⑨ CE QUI CLOCHE — La différence avec 20 séances est mesurée sur toute la période de l'indice (51 séances au
      03-12-2026) ; si les deux fenêtres donnaient les mêmes types, le cas ne distinguerait plus rien (il rougit).
    ⑩ EFFET — Lit les données ; charge des modules sous leurs noms (retirés de sys.modules après).
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    with _programmes_du_dossier(os.path.dirname(os.path.abspath(m.__file__))) as (Q, D):
        dates, prix, _ = D.lire_l_indice(racine)
        ind = dict(zip(dates, prix))
        lu = Q.decoupage_par_defaut(racine).types
        a21 = Q.decoupage_du_jour_meme(ind, FENETRE_DECIDEE, 0.80).types
        a20 = Q.decoupage_du_jour_meme(ind, 20, 0.80).types
    n = sum(1 for d in a21 if a21[d] != a20[d])
    assert lu == a21 and n > 0, ("égal à 21 :", lu == a21, "diffère de 20 sur", n)


NOMS_IMPORTES = ("MODULE_QUAND_JOUER", "METEO_DU_MARCHE", PROG, "CALENDRIER_DE_LA_BOURSE", "CONTRATS_DES_FICHIERS")


@contextlib.contextmanager
def _programmes_du_dossier(dossier):
    """Charge MODULE_QUAND_JOUER et DATER_LES_TYPES_DE_MARCHE depuis un dossier, sous leurs noms, puis les oublie.

    ① RÔLE — MODULE_QUAND_JOUER importe ses voisins PAR LEUR NOM (`import DATER_LES_TYPES_DE_MARCHE as D`) : pour
      qu'un sabotage posé dans un dossier temporaire soit celui qu'il lit, le dossier passe en tête de sys.path et les
      noms sont retirés de sys.modules avant et après.
    ② CONTEXTE D'APPEL — `t2_jour_meme_lit_la_fenetre`.
    ③ ENTRÉE — `dossier` : le dossier des programmes (vrai ou saboté).
    ④ CONDITIONS D'ENTRÉE — Les programmes de NOMS_IMPORTES y sont.
    ⑤ SORTIE — UNE valeur (au `with`) : le couple (MODULE_QUAND_JOUER, DATER_LES_TYPES_DE_MARCHE).
      [rend: 1]
    ⑥ TRAITEMENT — retirer les noms, insérer le dossier, importer ; à la sortie, retirer le dossier et les noms.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le contrôle B3 de la grille lit les APPELS dans l'arbre syntaxique : l'appel à
      `decoupage_par_defaut` doit être écrit dans l'épreuve, pas dans un texte passé à un sous-processus.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Modifie sys.path et sys.modules le temps du `with`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    for n in NOMS_IMPORTES:
        sys.modules.pop(n, None)
    sys.path.insert(0, dossier)
    try:
        import MODULE_QUAND_JOUER as Q
        import DATER_LES_TYPES_DE_MARCHE as D
        yield Q, D
    finally:
        sys.path.remove(dossier)
        for n in NOMS_IMPORTES:
            sys.modules.pop(n, None)


def t3_raison_exigee(m, racine):
    """E2-3 — Un seuil se fixe avec sa raison : un réglage sans raison est refusé ; la fenêtre porte la sienne.

    ① RÔLE — Prouver que `lire_les_reglages` refuse une ligne dont la raison est vide, et que la ligne de la fenêtre
      cite les décisions A-1215 et A-1218.
    ② CONTEXTE D'APPEL — `CAS`.
    ③ ENTRÉE — `m`, `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien ; lève si la propriété est fausse.
      [rend: rien]
    ⑥ TRAITEMENT — ① le vrai fichier se lit · ② la même racine, raison de `fenetre_de_volatilite` vidée → refus ·
      ③ raison de `methode` réduite à des espaces → refus · ④ la raison réelle de la fenêtre nomme A-1215 et A-1218.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Loi R-505 v2, étape 2 ③ (A-1078) : « fixés par programme, avec leur raison ».
    ⑨ CE QUI CLOCHE — Le programme ne juge pas le SENS de la raison : non vide seulement.
    ⑩ EFFET — Écrit des racines temporaires.
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    m.lire_les_reglages(racine)
    A.doit_lever(m.lire_les_reglages, A.racine_avec_reglages(
        racine, lambda l: [x if x[0] != "fenetre_de_volatilite" else x[:4] + [""] for x in l]))
    A.doit_lever(m.lire_les_reglages, A.racine_avec_reglages(
        racine, lambda l: [x if x[0] != "methode" else x[:4] + ["   "] for x in l]))
    with open(os.path.join(racine, "donnees", "REGLAGES_DES_TYPES_DE_MARCHE.csv"), encoding="utf-8") as f:
        ligne = next(r for r in csv.reader(f) if r and r[0] == "fenetre_de_volatilite")
    assert "A-1215" in ligne[4] and "A-1218" in ligne[4], ligne[4][:120]


def _figer_dans(m, racine, jusqu_au):
    """Fige une période dans un dossier temporaire et rend le chemin du CSV.

    ① RÔLE — Aide commune à t4 et t6.
    ② CONTEXTE D'APPEL — `t4_sensibilite_jamais_choisie`, `t6_phase_terminee_affichee`.
    ③ ENTRÉE — `m`, `racine`, `jusqu_au` (AAAA-MM-JJ incluse).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le chemin du CSV figé, la sortie imprimée par `m.main` (option figer).
      [rend: 2]
    ⑥ TRAITEMENT — `m.main([prog, racine, "figer", jusqu_au, chemin])`, sortie capturée ; code non nul → lève.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Passer par `main` éprouve aussi l'AFFICHAGE (ce que voit Jean-Luc), pas seulement le fichier.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit trois fichiers dans un dossier temporaire.
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    t = tempfile.mkdtemp(prefix="lot_t_fige_"); TEMPORAIRES.append(t)
    chemin = os.path.join(t, "types.csv")
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        code = m.main([PROG + ".py", racine, "figer", jusqu_au, chemin])
    assert code == 0, sortie.getvalue()[-400:]
    return chemin, sortie.getvalue()


def t4_sensibilite_jamais_choisie(m, racine):
    """E2-3 — Le découpage figé est celui des réglages ; les autres seuils et fenêtres sont AFFICHÉS à côté, jamais choisis.

    ① RÔLE — Prouver que `figer` écrit, à côté du découpage, la sensibilité de `sensibilite` (Lunde et Timmermann à
      15, 20 et 25 % ; fenêtres 5, 10, 21, 63), justes, et que le découpage figé ne dépend que du fichier des réglages.
    ② CONTEXTE D'APPEL — `CAS`.
    ③ ENTRÉE — `m`, `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien ; lève si une propriété est fausse.
      [rend: rien]
    ⑥ TRAITEMENT — ① figer jusqu'au 2018-10-12 (les 70 % seuls) · ② la fiche porte les réglages du fichier, et les
      types figés sont ceux de `dater` au réglage du fichier · ③ le fichier de sensibilité a l'en-tête du contrat, une
      ligne par variante du contrat dans l'ordre, le rôle « AFFICHÉ, JAMAIS CHOISI » · ④ pour chaque variante, les
      comptes sont RECALCULÉS ici (dater sur la même période, jointure par date) · ⑤ la variante égale au réglage
      (fenêtre 21) change 0 séance · ⑥ l'affichage de `main` nomme le fichier et chaque variante.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Loi R-505 v2, étape 2 ③ et ligne `seuil_hausse_baisse` (A-1078) ; A-1215 ⑥.
    ⑨ CE QUI CLOCHE — Le recalcul ④ appelle `dater` du programme éprouvé : il vérifie les COMPTES, pas la datation.
    ⑩ EFFET — Écrit dans un dossier temporaire.
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    c = A.charger_contrats(m)
    chemin, dit = _figer_dans(m, racine, COUPURE_70)
    relu, fiche = m.lire_le_fige(chemin, racine)
    assert fiche["reglages"] == m.lire_les_reglages(racine), fiche["reglages"]
    ref, _ = m.dater(racine, jusqu_au=COUPURE_70)
    assert [l["type"] for l in relu] == [l["type"] for l in ref] and relu[-1]["date"] == COUPURE_70
    with open(chemin + m.SUFFIXE_SENSIBILITE, encoding="utf-8", newline="") as f:
        lec = csv.DictReader(f)
        assert lec.fieldnames == list(c.SENSIBILITE_DES_TYPES_DE_MARCHE), lec.fieldnames
        sens = list(lec)
    attendues = ([("seuil_de_hausse+seuil_de_baisse", s, {"methode": "LT", "seuil_de_hausse": s, "seuil_de_baisse": s})
                  for s in c.SEUILS_LT_AFFICHES] +
                 [("fenetre_de_volatilite", f, {"fenetre_de_volatilite": f}) for f in c.FENETRES_D_AGITATION_AFFICHEES])
    assert len(sens) == len(attendues), [l["variante"] for l in sens]
    par_date = {l["date"]: l for l in ref}
    for l, (param, valeur, surcharge) in zip(sens, attendues):
        assert l["parametre"] == param and float(l["valeur"]) == float(valeur), l
        assert l["role"] == c.ROLE_DE_LA_SENSIBILITE and l["motif"] == "", l
        autre, _ = m.dater(racine, surcharge, jusqu_au=COUPURE_70)
        communes = [a for a in autre if a["date"] in par_date]
        ds = sum(1 for a in communes if a["sens"] != par_date[a["date"]]["sens"])
        dt = sum(1 for a in communes if a["type"] != par_date[a["date"]]["type"])
        assert (int(l["seances_communes"]), int(l["sens_changes"]), int(l["types_changes"])) == (len(communes), ds, dt), \
            (l, len(communes), ds, dt)
        if param == "fenetre_de_volatilite" and float(valeur) == fiche["reglages"]["fenetre_de_volatilite"]:
            assert int(l["types_changes"]) == 0, l
        assert l["variante"] in dit, l["variante"]
    assert (chemin + m.SUFFIXE_SENSIBILITE) in dit and "jamais choisie" in dit


def t5_durees_minimales_des_auteurs(m, racine):
    """E2-4 — Les durées minimales de Pagan et Sossounov, celles des auteurs, sont appliquées au pas mensuel.

    ① RÔLE — Prouver que `dater_pagan_sossounov` applique `cycles_minimaux` et `phases_minimales` aux valeurs du
      programme publié (fenêtre ±8 mois, cycle 16, phase 4, levée 0,20 en logarithme, censure 4), au pas mensuel.
    ② CONTEXTE D'APPEL — `CAS`.
    ③ ENTRÉE — `m`, `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien ; lève si une propriété est fausse.
      [rend: rien]
    ⑥ TRAITEMENT — ① les réglages valent ceux d'A-1219 ① · ② sur l'indice jusqu'au 2026-10-02, au pas mensuel, les
      retournements sont ceux du PORTAGE INDÉPENDANT de la relecture V1 (PORTAGE_MOIS, importé de l'épreuve L5) ·
      ③ entre deux retournements, au moins 4 mois, sauf levée (|Δ log| > 0,20) · ④ entre deux sommets (deux creux),
      au moins 16 mois · ⑤ SANS durées minimales (réglage « non »), les retournements ne sont plus les mêmes ·
      ⑥ les cas fabriqués de l'épreuve L5 (e05 : phase minimale et levée en logarithme ; e06 : cycle minimal, règle
      des auteurs), importés.
    ⑦ UNITÉ — Mois ; logarithme du cours.
    ⑧ POURQUOI — A-1091 (sous condition), A-1102, A-1112 (pas mensuel) ; A-1216 et A-1219 : condition d'expert remplie
      sous réserves, Cowork doit encore relire (A-1216).
    ⑨ CE QUI CLOCHE — Sur les données réelles, la phase minimale et le cycle minimal sont REDONDANTS (chacun seul ne
      change aucun retournement mensuel du CAC 40, mesuré le 03-12-2026) : seuls les cas fabriqués ⑥ les séparent.
      La confrontation au programme Gauss des auteurs a été faite par l'expert (3 000 séries
      fabriquées, etudes/EXPERT_PAGAN_SOSSOUNOV_A1216_Jeu_03-12-2026), pas ici. Les propriétés ③ ④ sont vérifiées sur
      les retournements FINAUX : la règle des auteurs les garantit après son dernier passage.
    ⑩ EFFET — Lit les données.
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    r = m.lire_les_reglages(racine)
    assert {k: r[k] for k in ("methode", "pas_de_temps", "fenetre_des_sommets", "censure", "phase_minimale",
                              "cycle_minimal", "seuil_de_levee", "durees_minimales")} == {
        "methode": "PS", "pas_de_temps": "mensuel", "fenetre_des_sommets": 8.0, "censure": 4.0, "phase_minimale": 4.0,
        "cycle_minimal": 16.0, "seuil_de_levee": 0.20, "durees_minimales": "oui"}, r
    _, ctx = m.dater(racine, jusqu_au=A.FIN)
    pts = [(d[:7], s) for d, s in ctx["points"]]
    assert pts == A.PORTAGE_MOIS, pts
    dates, prix, _ = m.lire_l_indice(racine, A.FIN)
    rangs = m.fins_de_mois(dates)
    mois = {dates[k][:7]: i for i, k in enumerate(rangs)}
    x = {dates[k][:7]: math.log(prix[k]) for k in rangs}
    for (d1, s1), (d2, s2) in zip(pts, pts[1:]):
        assert mois[d2] - mois[d1] >= 4 or abs(x[d2] - x[d1]) > 0.20, (d1, d2)
    for (d1, s1), (d2, s2) in zip(pts, pts[2:]):
        assert s1 == s2 and mois[d2] - mois[d1] >= 16, (d1, d2)
    mensuel = [prix[k] for k in rangs]
    sans = m.dater_pagan_sossounov(mensuel, 8, 16, 4, 4, 0.20, durees_minimales=False)
    avec = m.dater_pagan_sossounov(mensuel, 8, 16, 4, 4, 0.20, durees_minimales=True)
    assert [(dates[rangs[i]][:7], s) for i, s in avec] == A.PORTAGE_MOIS and sans != avec, (sans, avec)
    # Sur le CAC 40 réel, chaque règle SEULE ne change rien (mesuré par le lot T : retirer la phase minimale, ou le
    # cycle minimal, laisse les retournements identiques — l'autre règle suffit). Les cas FABRIQUÉS À LA MAIN de
    # l'épreuve L5 isolent chaque règle ; on les importe (R-708) pour que ce cas rougisse si l'une manque.
    A.e05_levee_en_logarithme(m, racine)
    A.e06_cycles_regle_des_auteurs(m, racine)


def t6_phase_terminee_affichee(m, racine):
    """E2-4, réserve R1 — Le champ `phase_terminee` est produit dans le figé et AFFICHÉ ; rien n'est tranché.

    ① RÔLE — Vérifier, sans trancher R1 (qui revient à Jean-Luc, A-1219), que les époques des bouts sont marquées
      « non terminées » dans le découpage figé, que `epoques_non_terminees` les rend, et que `main` les affiche.
    ② CONTEXTE D'APPEL — `CAS`.
    ③ ENTRÉE — `m`, `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien ; lève si une propriété est fausse.
      [rend: rien]
    ⑥ TRAITEMENT — ① figer jusqu'au 2026-10-02 · ② le CSV a la colonne `phase_terminee`, chaque ligne vaut 0 ou 1,
      et 0 exactement sur la première et la dernière époque · ③ `epoques_non_terminees` rend ces deux époques, avec
      leurs premières et dernières dates · ④ la sortie de `main` porte une ligne « ÉPOQUE NON TERMINÉE » pour chacune,
      avec ses dates · ⑤ cas réel (constat de l'expert, R1) : la première époque commence le 2000-01-03 et porte le sens
      BAISSE.
    ⑦ UNITÉ — Dates.
    ⑧ POURQUOI — A-1219, réserve R1 : « la hausse de janvier à août 2000 est rangée en BAISSE « non terminée » » ;
      consigne du lot T : « vérifie seulement que le champ phase_terminee est bien produit et affiché ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit dans un dossier temporaire.
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    chemin, dit = _figer_dans(m, racine, A.FIN)
    with open(chemin, encoding="utf-8", newline="") as f:
        lec = csv.DictReader(f)
        assert "phase_terminee" in lec.fieldnames, lec.fieldnames
        lignes = list(lec)
    assert {l["phase_terminee"] for l in lignes} == {"0", "1"}, {l["phase_terminee"] for l in lignes}
    derniere = lignes[-1]["epoque"]
    ouvertes = sorted({l["epoque"] for l in lignes if l["phase_terminee"] == "0"}, key=int)
    assert ouvertes == ["1", derniere], ouvertes
    nt = m.epoques_non_terminees(lignes)
    attendu = []
    for e in ouvertes:
        sel = [l for l in lignes if l["epoque"] == e]
        attendu.append({"epoque": int(e), "sens": sel[0]["sens"], "premiere": sel[0]["date"], "derniere": sel[-1]["date"],
                        "seances": len(sel)})
    assert nt == attendu, (nt, attendu)
    assert attendu[0]["premiere"] == "2000-01-03" and attendu[0]["sens"] == "BAISSE", attendu[0]
    affiche = [l for l in dit.splitlines() if l.startswith("ÉPOQUE NON TERMINÉE")]
    assert len(affiche) == 2 and all(e["premiere"] in a and e["derniere"] in a for e, a in zip(attendu, affiche)), affiche


CAS = [t1_fenetre_d_agitation, t2_jour_meme_lit_la_fenetre, t3_raison_exigee, t4_sensibilite_jamais_choisie,
       t5_durees_minimales_des_auteurs, t6_phase_terminee_affichee]

# (nom, programme saboté, fragment du code, remplacement, cas qui doit rougir)
SABOTAGES = [
    ("T-S1 fenêtre écrite à 20 dans dater", PROG,
     'vols = [None] * na + volatilites(prix, int(reglages["fenetre_de_volatilite"]))', "vols = [None] * na + volatilites(prix, 20)",
     t1_fenetre_d_agitation),
    ("T-S2 volatilité : moyenne des écarts absolus", PROG,
     "out[i] = math.sqrt(sum((a - m) ** 2 for a in x) / fenetre)", "out[i] = sum(abs(a - m) for a in x) / fenetre",
     t1_fenetre_d_agitation),
    ("T-S3 seuil d'agitation au 75e centile écrit", PROG,
     "return connues[min(len(connues) - 1, int(centile * len(connues)))]",
     "return connues[min(len(connues) - 1, int(0.75 * len(connues)))]", t1_fenetre_d_agitation),
    ("T-S4 jour même : fenêtre écrite à 20", "MODULE_QUAND_JOUER",
     'decoupage_du_jour_meme(dict(zip(dates, prix)), reg["fenetre_de_volatilite"],',
     "decoupage_du_jour_meme(dict(zip(dates, prix)), 20,", t2_jour_meme_lit_la_fenetre),
    ("T-S5 raison non exigée", PROG, "        if len(l) < 5 or not l[4].strip():", "        if False:",
     t3_raison_exigee),
    ("T-S6 sensibilité : seuil LT 25 % omis", PROG, "for s in c.SEUILS_LT_AFFICHES]",
     "for s in c.SEUILS_LT_AFFICHES[:2]]", t4_sensibilite_jamais_choisie),
    ("T-S7 sensibilité : variantes datées sur tout l'indice", PROG,
     "autre, _ = dater(racine, dict(surcharge, **(amorce or {})), jusqu_au=jusqu_au)",
     "autre, _ = dater(racine, dict(surcharge, **(amorce or {})))",
     t4_sensibilite_jamais_choisie),
    ("T-S8 rechoisir : le figé prend la fenêtre de 63 séances", PROG,
     "    lignes, ctx = dater(racine, amorce, jusqu_au=jusqu_au)\n    with open(chemin",
     "    lignes, ctx = dater(racine, dict(amorce or {}, fenetre_de_volatilite=63), jusqu_au=jusqu_au)\n    with open(chemin",
     t4_sensibilite_jamais_choisie),
    ("T-S9 sensibilité non écrite par figer", PROG, "    variantes = sensibilite(racine, jusqu_au, lignes, amorce)\n",
     "    variantes = []\n", t4_sensibilite_jamais_choisie),
    ("T-S10 phase minimale ignorée", PROG, "if s - c < phase_min and not abs(x[s] - x[c]) > levee:", "if False:",
     t5_durees_minimales_des_auteurs),
    ("T-S11 cycle minimal ignoré", PROG, "if sommets[i] - sommets[i - 1] < cycle_min:", "if False:",
     t5_durees_minimales_des_auteurs),
    ("T-S12 phases des bords déclarées terminées", PROG, "terminee = 0 if e in (0, len(bornes) - 2) else 1",
     "terminee = 1", t6_phase_terminee_affichee),
    ("T-S13 époques non terminées non affichées", PROG, "            for e in epoques_non_terminees(relu):",
     "            for e in []:", t6_phase_terminee_affichee),
    # NEUTRALISATIONS : la fonction nommée par la grille rend une valeur vide dès son entrée (forme du prouveur, A-1217)
    ("T-N1 volatilites neutralisée", PROG,
     "    r = [None] + [math.log(prix[i] / prix[i - 1]) for i in range(1, len(prix))]\n    out = [None] * len(prix)\n",
     "    return [None] * len(prix)\n", t1_fenetre_d_agitation),
    ("T-N2 sensibilite neutralisée", PROG,
     '    c = _module("CONTRATS_DES_FICHIERS")\n    variantes = [("LT %g',
     '    return []\n    c = _module("CONTRATS_DES_FICHIERS")\n    variantes = [("LT %g', t4_sensibilite_jamais_choisie),
    ("T-N3 epoques_non_terminees neutralisée", PROG, "    par = {}\n    for l in lignes:\n        e = par.setdefault(",
     "    return []\n    par = {}\n    for l in lignes:\n        e = par.setdefault(", t6_phase_terminee_affichee),
]


def jouer(m, racine, cas):
    """Joue un cas et dit s'il passe.

    ① RÔLE — Isoler chaque cas : une erreur dans l'un ne cache pas les autres.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `m` : le programme · `racine` · `cas` : une fonction de CAS.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : vrai si le cas passe, et le message d'échec (vide s'il passe).
      [rend: 2]
    ⑥ TRAITEMENT — appel ; toute exception est un échec.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un cas qui n'a pas pu tourner est un échec, jamais un succès.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui du cas.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        cas(m, racine)
        return True, ""
    except Exception as e:
        return False, f"{type(e).__name__} : {str(e)[:300]}"


def saboter(racine, programme, fragment, remplacement):
    """Copie les programmes de PROGRAMMES, sabote UN fragment de l'un d'eux, et charge le programme des types copié.

    ① RÔLE — Fabriquer le programme saboté sans toucher la racine.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` · `programme` : le nom (sans .py) du programme à saboter · `fragment`, `remplacement`.
    ④ CONDITIONS D'ENTRÉE — Le fragment est présent EXACTEMENT une fois dans le programme visé.
    ⑤ SORTIE — UNE valeur : le module DATER_LES_TYPES_DE_MARCHE chargé depuis la copie.
      [rend: 1]
    ⑥ TRAITEMENT — copie, remplacement, chargement par `charger` de l'épreuve L5.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `saboter` de l'épreuve L5 ne sait saboter que DATER ; t2 exige de saboter MODULE_QUAND_JOUER, lu
      depuis le même dossier.
    ⑨ CE QUI CLOCHE — Deux fonctions de sabotage coexistent (celle de L5 et celle-ci) : celle-ci est la seule à copier
      MODULE_QUAND_JOUER ; les fusionner toucherait l'épreuve L5, hors du lot.
    ⑩ EFFET — Écrit un dossier temporaire.
    ⑪ TERMINAISON — Rend la main ou lève AssertionError (fragment absent ou multiple).
      [sort: non]
    """
    t = tempfile.mkdtemp(prefix="lot_t_sabotage_"); TEMPORAIRES.append(t)
    for nom in PROGRAMMES:
        shutil.copy2(os.path.join(racine, "programmes", nom + ".py"), os.path.join(t, nom + ".py"))
    cible = os.path.join(t, programme + ".py")
    with open(cible, encoding="utf-8") as f:
        code = f.read()
    assert code.count(fragment) == 1, f"fragment absent ou multiple dans {programme} : {fragment!r}"
    with open(cible, "w", encoding="utf-8") as f:
        f.write(code.replace(fragment, remplacement))
    return A.charger(t)


def nettoyer():
    """Efface les dossiers temporaires (les nôtres et ceux des aides importées).

    ① RÔLE — Ne rien laisser sur le disque. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — — ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — rmtree. ⑦ UNITÉ — — ⑧ POURQUOI — Disque partagé (≈ 3 Go libres).
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Efface. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    for t in TEMPORAIRES + A.TEMPORAIRES:
        shutil.rmtree(t, ignore_errors=True)


def main(argv):
    """Joue les cas et les sabotages, ou un seul cas, ou un seul sabotage.

    ① RÔLE — Le point d'entrée (voir ② du fichier).
    ② CONTEXTE D'APPEL — Ligne de commande.
    ③ ENTRÉE — `argv` : [programme, racine, (--cas NOM | --sabotage NOM)] ou [programme, --un-cas, NOM, racine].
    ④ CONDITIONS D'ENTRÉE — Celles du fichier.
    ⑤ SORTIE — UNE valeur : le code de sortie (② du fichier).
      [rend: 1]
    ⑥ TRAITEMENT — « --un-cas NOM RACINE » (protocole du prouveur) est d'abord RÉÉCRIT en « RACINE --cas NOM » : un
      seul chemin joue un cas seul (R-708 : deux implémentations d'une même chose divergent toujours) ; puis charger le
      vrai programme ; selon l'option, jouer.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731, R-734 ; A-1217 (le prouveur joue un cas seul).
    ⑨ CE QUI CLOCHE — Un nom de cas ou de sabotage inconnu rend 2 ; « --un-cas » avec un nombre d'arguments autre que
      deux rend 2.
    ⑩ EFFET — Affiche ; écrit et efface des dossiers temporaires.
    ⑪ TERMINAISON — Rend la main ; toute erreur est rattrapée (code 2 ou 1).
      [sort: non]
    """
    if argv[1:2] == ["--un-cas"]:
        # PROTOCOLE_D_UN_CAS (CONTRATS_DES_FICHIERS.OPTION_D_UN_CAS) : ramené au mode « --cas » existant
        if len(argv) != 4:
            print(f"UN CAS : arguments faux : {argv[2:]}"); return 2
        argv = [argv[0], argv[3], "--cas", argv[2]]
    if len(argv) < 2:
        print(__doc__.split("\n")[0]); return 2
    racine = os.path.abspath(argv[1])
    try:
        m = A.charger(os.path.join(racine, "programmes"))
        if len(argv) > 3 and argv[2] == "--cas":
            cas = {c.__name__: c for c in CAS}.get(argv[3])
            if cas is None:
                print(f"cas inconnu : {argv[3]}"); return 2
            ok, msg = jouer(m, racine, cas)
            print(f"{'VERT ' if ok else 'ROUGE'} {cas.__name__} {msg}")
            return 0 if ok else 1
        if len(argv) > 3 and argv[2] == "--sabotage":
            s = {x[0]: x for x in SABOTAGES}.get(argv[3])
            if s is None:
                print(f"sabotage inconnu : {argv[3]}"); return 2
            try:
                ms = saboter(racine, s[1], s[2], s[3])
            except Exception as e:
                print(f"SABOTAGE NON POSÉ : {e}"); return 2
            ok, msg = jouer(ms, racine, s[4])
            print(f"{'MORD    ' if not ok else 'NE MORD PAS'} {s[0]} → {s[4].__name__} {msg[:200]}")
            return 0 if not ok else 1
        echecs = 0
        for c in CAS:
            ok, msg = jouer(m, racine, c)
            echecs += not ok
            print(f"{'VERT ' if ok else 'ROUGE'} {c.__name__} {msg}")
        for nom, prog, frag, rempl, c in SABOTAGES:
            try:
                ms = saboter(racine, prog, frag, rempl)
                ok, msg = jouer(ms, racine, c)
            except Exception as e:
                ok, msg = True, f"sabotage non posé : {e}"
            echecs += ok
            print(f"{'MORD       ' if not ok else 'NE MORD PAS'} {nom} → {c.__name__} {msg[:160]}")
        print(f"BILAN : {len(CAS)} cas, {len(SABOTAGES)} sabotages, {echecs} échec(s)")
        return 0 if echecs == 0 else 1
    except Exception:
        traceback.print_exc()
        return 2
    finally:
        nettoyer()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
