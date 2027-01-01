"""ÉPREUVES DU BLOC 5a (agent B, plan V7) — la grille de validation, le registre des essais, la déclaration datée.
Simulation uniquement. Mercredi 11-11-2026.

LE SENS EN TÊTE — Le bloc 5 doit rendre « un verdict « validée » qui veut dire quelque chose ». Ces épreuves vérifient,
sur des cas dont on connaît la réponse : qu'une stratégie au gain net franc, qui bat le hasard, est validée ; qu'une
stratégie perdante est réfutée ; qu'il manque une mesure, une ligne de la loi, une déclaration ou un tirage, et la
validation tombe ; que les seuils et les rôles se LISENT dans la table de R-505 (changer la table change le verdict,
sans changer le code) ; que le registre des essais compte les hypothèses distinctes et voit une entrée altérée ou
antidatée ; que la déclaration s'ajoute sans réécrire et ne compte que commitée avant le regard. Une épreuve qui reste
verte quand on retire ce qu'elle teste est une décoration (R-731) : `--saboter` casse le code de toutes les façons de la table SABOTAGES (dont celles des relecteurs, portées) et
chacune doit faire rougir au moins un cas. AUCUN JUGEMENT DE C5 SUR 2000-2023 : les données sont synthétiques, ou de
vrais cours de 2024-2026 joués par un signal sans talent (cas V1).

USAGE : python3 -B tests/EPREUVES_B_DU_BLOC_5A_Mer_11-11-2026.py <racine> [--saboter | nom de sabotage]
CODE : 0 si Z0 est vert et que chaque sabotage joué fait rougir au moins un cas ; 1 sinon ; 2 si une cible de
sabotage est introuvable, si le nom est inconnu ou si les données manquent (R-734).

① RÔLE — Prouver que le bloc 5a fait ce que dit sa note, et que chaque garde a des dents.
② CONTEXTE D'APPEL — À la main ; par la certification (`programmes/CERTIFIER_LA_VERSION.py`), qui lance chaque fichier
  de tests/ avec la racine, puis avec « --saboter ». Ce programme se relance en « --cas <copie> <racine> ».
③ ENTRÉE — La racine du dépôt ; « --saboter » ou un nom de sabotage, facultatif.
④ CONDITIONS D'ENTRÉE — Sous la racine : les programmes MODULE_JUGEMENT, TENIR_LE_REGISTRE_DES_ESSAIS,
  DECLARER_UNE_STRATEGIE, CONTRATS_DES_FICHIERS, COMMUN, JUGE_DES_STRATEGIES, MODULE_POSITIONS ; `emp.py` ;
  `gouvernance/REGISTRE_REGLES.md` ; `donnees/DECLARATIONS_DATEES.csv`, `donnees/cac40_strategies.csv`,
  `donnees/cours_maitre.csv` ; git.
⑤ SORTIE — Le code de sortie dit en « CODE » ; une ligne par cas et par sabotage.
  [rend: 1]
⑥ TRAITEMENT — ① pour Z0 puis chaque sabotage : copier les trois programmes du bloc et leurs deux voisins dans un
  dossier temporaire, appliquer le sabotage (un texte présent UNE fois) · ② relancer ce programme en « --cas » sur la
  copie · ③ Z0 doit être vert ; un sabotage doit faire rougir au moins un cas.
⑦ UNITÉ — Probabilités sans unité ; gains en EUROS ; points morts en POURCENTS ; durées en SÉANCES.
⑧ POURQUOI — R-731, R-732 (un cas tiré d'une vraie ligne : G0, D1, D5, V1), R-734.
⑨ CE QUI CLOCHE — ① Le cas V1 ne connaît pas la vérité d'avance (signal périodique) : il exige seulement un verdict au
  contrat et jamais « Validée » sans étalon de hasard. ② Le juge (`juger`) n'appelle pas encore la grille : ces
  épreuves appellent la grille directement, l'appel par le juge sera éprouvé par l'agent A. ③ Les sabotages ne portent
  que sur les trois programmes du bloc 5a.
⑩ EFFET — Écrit et efface des dossiers temporaires (dont des dépôts git jetables) ; n'écrit rien sous la racine.
⑪ TERMINAISON — Chaque relance « --cas » est bornée à 600 secondes ; un dépassement compte comme rouge.
  [sort: oui — code de sortie]
"""
import csv, importlib.util, io, json, os, shutil, subprocess, sys, tempfile

ICI = os.path.abspath(__file__)
# LE RÉGLAGE GIT DE LA MACHINE N'ENTRE PAS DANS LE VERDICT (étape MIN du plan V7, A-751 ⑤, RF-2 de Cowork du
# 13-11-2026) : une machine qui signe ses commits par un service réseau faisait rougir les commits jetables de cette
# épreuve, et le garde-fou criait « sortie fabriquée ». Voir tests/outils/GIT_SANS_LA_MACHINE.py.
_sp_git = importlib.util.spec_from_file_location("GIT_SANS_LA_MACHINE", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "outils", "GIT_SANS_LA_MACHINE.py"))
_git_sans_la_machine = importlib.util.module_from_spec(_sp_git)
_sp_git.loader.exec_module(_git_sans_la_machine)
_git_sans_la_machine.isoler_git_de_la_machine()
GRILLE = "programmes/MODULE_JUGEMENT.py"
C2 = "programmes/MODULE_CONTROLE_2_DU_HASARD.py"   # lot I1FIX : cible de S03 et Y02
ESSAIS = "programmes/TENIR_LE_REGISTRE_DES_ESSAIS.py"
DECL = "programmes/DECLARER_UNE_STRATEGIE.py"
# (28-11-2026, réunion I1) la grille appelle `MODULE_CONTROLE_2_DU_HASARD.controle_2` (contrôle ⑥, A-1081), qui importe
# MODULE_QUAND_JOUER : les deux voisins sont copiés avec elle.
VOISINS = ("programmes/CONTRATS_DES_FICHIERS.py", "programmes/COMMUN.py", "programmes/MODULE_CONTROLE_2_DU_HASARD.py",
           "programmes/MODULE_QUAND_JOUER.py",
           # (lot M1FUS7) le registre des essais lit la marque de moulinette par VERIFIER_LA_CHAINE.marque_de depuis le
           # lot M1FUS6 (`_unite_du_regard`), importé du DOSSIER DU MODULE : la copie du bloc doit le porter (G15 rouge
           # sur GitHub, passage 47080205730 : « No module named 'VERIFIER_LA_CHAINE' »)
           "programmes/VERIFIER_LA_CHAINE.py",
           # (lot V, 03-12-2026) la voie RÉFUTÉE lit le mode de la courbe à MODULE_COURBE_DU_COMPTE (A-1071), qui
           # importe MODULE_POSITIONS et MODULE_SHARPE_DEGONFLE
           "programmes/MODULE_COURBE_DU_COMPTE.py", "programmes/MODULE_POSITIONS.py",
           "programmes/MODULE_SHARPE_DEGONFLE.py",
           # (fusion finale, 11-12-2026) G1b compose le verdict par la seule composition, AFFICHER_LE_VERDICT (R-708)
           "programmes/AFFICHER_LE_VERDICT.py")

# LES SABOTAGES : (fichier, texte présent UNE fois, remplacement). Chacun retire ce qu'un cas teste.
SABOTAGES = {
    "S01_gain_sans_seuil": [(GRILLE, '"PASSE" if p_gain < s_preuve else "BLOQUE"', '"PASSE"')],
    "S02_hasard_lu_a_l_envers": [(GRILLE, "if g >= net_strategie)", "if g <= net_strategie)")],
    # S03, S15, X12, Y02 recalés le 28-11-2026 (lot I1FIX) : la réunion I1 a porté la garde des tirages insuffisants
    # (DÉL-D38) dans `MODULE_CONTROLE_2_DU_HASARD.controle_2`, et remplacé « le plus grand p de tous les modes décide »
    # par « seul le jour au hasard du même type décide, les autres modes s'affichent » (A-1081, A-1105). Même visée :
    # S03 retire la garde · S15 laisse décider un mode affiché (le « hasard le plus doux » d'aujourd'hui) · X12 laisse
    # passer un rendu sans mode · Y02 relâche la garde à 1 ÷ (n + 1).
    # S03 RECALÉ le 05-12-2026 (lot essai-largeur, ROUGES_REU9B C2 ; superviseur R-759 du 05-12-2026 03h58, §4 point 4) :
    # la scission de `controle_2` (lot E4-2, commit dda81d236) a porté la garde des tirages insuffisants dans
    # `juger_la_barre` (« 1 ÷ tirages ≥ barre → INCONNU », DÉL-D38). Même intention : les tirages ne sont jamais
    # insuffisants. L'ancienne ancre (« if 1.0 / n_t >= seuil: ») était présente 0 fois → « --saboter » rendait 2
    # (passage GitHub 47461819801).
    "S03_tirages_jamais_insuffisants": [(C2, "        if 1.0 / tirages >= seuil:", "        if False:")],
    "S04_inconnu_ne_bloque_pas": [(GRILLE, '        if etat == "INCONNU":\n            return cle', '        pass')],
    # S05_role_toujours_condition RETIRÉ le 28-11-2026 (lot GRILLE du plan R505) : la lecture du rôle à la table ne sert plus à aucune clé (ROLE_LU_A_LA_TABLE vide : les rôles viennent de R-505 v2) ; un sabotage de ce chemin est muet par construction
    "S06_declaration_ignoree": [(GRILLE, 'if c["declaration"]["etat"] == "BLOQUE":', "if False:")],
    "S07_annees_ignorees": [(GRILLE, "elif seances_hors_examen > 0:", "elif False:")],
    "S08_c7_a_l_envers": [(GRILLE, "bas > point_mort_pct) else", "bas < point_mort_pct) else")],
    "S09_k_ignore": [(GRILLE, "        nombre = nombre / k\n", "        nombre = nombre\n")],
    "S10_plancher_ignore": [(GRILLE, '"PASSE" if n_obs >= plancher else "BLOQUE"', '"PASSE"')],
    # LOT V (03-12-2026) : V1 juge l'ancien `net` (G3g) · V2 RÉFUTÉE par opération (G3c) · V3 courbe lissée admise (G3d)
    # RECALÉ LE 04-12-2026 (réunion 5, R6-4 du RELU Cowork c2db2c4d5) : la réunion 3 (700f30a3e) a mis la ligne en mode
    # strict, dans un `try` ; le sabotage retire toujours la conversion au gain jugé (« pass » garde le `try` valide).
    "V1_gain_hors_glissement": [(GRILLE, "        ops = operations_au_gain_juge(ops, exiger=True)\n", "        pass\n")],
    "V2_refutation_par_operation": [(GRILLE, "        jours, _rc = rendements_de_la_courbe(courbe_du_compte)\n",
                                     "        jours, _rc = list(gains), \"\"\n")],
    "V3_courbe_lissee_admise": [(GRILLE, '    if courbe.get("mode") != CC.AU_COURS:', "    if False:")],
    "S11_refutation_sans_condition": [(GRILLE, '_nombre_fini(rr["p_perdante"]) and rr["p_perdante"] < niveau',
                                       '_nombre_fini(rr["p_perdante"])')],
    "S12_embargo_faux": [(GRILLE, 'return int(nombre), ""', 'return int(nombre) + 1, ""')],
    "S13_embargo_sans_au_moins": [(GRILLE, 'm = re.search(r"au moins\\s+(\\d+)", texte.lower())', "m = None")],
    "S14_cas1_juge_le_surapprentissage": [(GRILLE, '        elif cas == "1":\n            c[cle] = _controle("SANS_OBJET"',
                                            '        elif cas == "jamais":\n            c[cle] = _controle("SANS_OBJET"')],
    "S15_hasard_le_plus_doux": [(GRILLE, '        decideurs = [h for h in hasard if h.get("mode") == "meme_type"]',
                                 '        decideurs = [h for h in hasard if h.get("mode") != "meme_type"] '
                                 'or [h for h in hasard if h.get("mode") == "meme_type"]')],
    "S16_c8_a_l_envers": [(GRILLE, '("PASSE" if basse > 0 else "BLOQUE")', '("PASSE" if basse < 0 else "BLOQUE")')],
    # S21 recalé par la mission REGARD (12-11-2026) : la création exclusive vit dans `_pousser_l_entree` (une entrée de
    # même nom déjà sur la branche des regards fait lever), plus dans un `os.open(O_EXCL)` du disque.
    "S21_ecriture_non_exclusive": [(ESSAIS, '                    raise FileExistsError("entrée %s déjà inscrite sur la branche des regards" % nom)',
                                    "                    continue")],
    "S22_alteration_invisible": [(ESSAIS, "if hashlib.sha256(octets).hexdigest()[:16] != nom:", "if False:")],
    "S23_essais_refaits_comptes": [(ESSAIS, "    return len(hyp), \"\"",
                                    "    return sum(1 for e in entrees.values() if e[\"nature\"] == "
                                    "\"PREENREGISTREMENT\" and (fiche_id is None or e[\"fiche_id\"] == fiche_id)), \"\"")],
    "S24_compte_hors_de_la_branche": [(ESSAIS, '        if code != 0:\n            return "INCONNU", "le commit %s n\'est pas un ancêtre',
                                       '        if False:\n            return "INCONNU", "le commit %s n\'est pas un ancêtre')],
    # S28 et Y01 SUIVENT LE JUGE (12-11-2026) : REGARD tour 3 (13f55ff6) a réindenté la boucle de l'ajout seul et
    # réécrit le choix du premier regard ; leurs anciennes cibles étaient absentes (« --saboter » rendait 2). Même
    # propriété visée, cible actuelle.
    "S28_effacement_commis_invisible": [(ESSAIS, '            if chemin not in version:\n                defauts.append(',
                                         '            if False:\n                defauts.append(')],
    "S29_regard_sans_chevauchement": [(ESSAIS, "if p[0] <= examen[1] and examen[0] <= p[1]:", "if False:")],
    "S25_resultat_orphelin_admis": [(ESSAIS, 'if saines.get(p, {}).get("nature") != "PREENREGISTREMENT":',
                                     'if saines.get(p, {}).get("nature") == "jamais":')],
    "S27_registre_abime_compte": [(ESSAIS, "    if defauts:\n        return \"INCONNU\", \"registre des essais abîmé",
                                   "    if False:\n        return \"INCONNU\", \"registre des essais abîmé")],
    "S31_declaration_reecrit_le_fichier": [(DECL, 'nouveau = avant + (b"" if avant.endswith(b"\\n") else b"\\n") + ',
                                            'nouveau = avant.split(b"\\n")[0] + b"\\n" + ')],
    # S35 : l'ajout seul retiré ET la relecture qui l'aurait vu : seul le cas D2 de l'épreuve reste pour le voir
    "S35_reecriture_sans_relecture": [(DECL, 'nouveau = avant + (b"" if avant.endswith(b"\\n") else b"\\n") + ',
                                       'nouveau = avant.split(b"\\n")[0] + b"\\n" + '),
                                      (DECL, '    if not relu.startswith(avant.rstrip(b"\\n")):', "    if False:")],
    "S32_declaration_incomplete_admise": [(DECL, "    if defauts:\n        raise ValueError(\"déclaration refusée",
                                           "    if False:\n        raise ValueError(\"déclaration refusée")],
    # S33 recalé, S34 RETIRÉ (mission REGARD tour 3, décision de Jean-Luc du 12-11-2026 à 09h04, « Reparer ») :
    # l'ancre est le `sommet_principal` du premier regard, et la marche de l'histoire du fichier des déclarations
    # (que S34 sabotait) n'existe plus.
    "S33_ancre_au_sommet_meme_apres_un_regard": [(DECL, "    ancre = sommet\n    if regard:", "    ancre = sommet\n    if False:")],
    # LES DOUZE SABOTAGES DU RELECTEUR (/tmp/relB_sondes/sabotages.sh), PORTÉS : même défaut, texte de la version 2
    # X01, Y10, Z01 RECIBLÉS LE 03-12-2026 (lot essai-m1-porte) : depuis A-1197 (lot essai-m1-juge), le contrôle ⑦ de la
    # grille passe par `controle_des_types_de_marche` (les quatre types regroupés), plus par `controle_des_epoques`
    # (époques chronologiques), que la grille n'appelle plus. Leurs anciennes cibles visaient `controle_des_epoques` :
    # X01 et Y10 sont devenus MUETS (GitHub, passage 47067500276), et le texte de Z01 existe désormais deux fois (code 2).
    # Même défaut visé, texte du contrôle que la grille appelle.
    "X01_epoques_toujours_passe": [(GRILLE, '    if perdantes:\n        rendu["etat"] = "BLOQUE"', '    if False:\n        rendu["etat"] = "BLOQUE"')],
    "X02_frais_doubles_ignore": [(GRILLE, '_controle("PASSE" if m["gain_moyen_frais_doubles_eur"] > 0 else "BLOQUE",',
                                  '_controle("PASSE",')],
    "X03_sharpe_ignore": [(GRILLE, '_controle("PASSE" if 1.0 - m["sharpe_degonfle"] < s_dsr else "BLOQUE",',
                           '_controle("PASSE",')],
    "X04_declaration_inconnue_valide": [(GRILLE, 'c["declaration"] = _controle("INCONNU", raison=rejet("declaration_manquants")',
                                         'c["declaration"] = _controle("PASSE", raison=rejet("declaration_manquants")')],
    # X05_role_illisible_affichage RETIRÉ le 28-11-2026 (lot GRILLE du plan R505) : même raison que S05
    "X06_creux_ignore": [(GRILLE, '''    if m is None:
        c["creux_un_jeton"] = _controle("INCONNU", raison=r)''', '''    if m is None:
        c["creux_un_jeton"] = _controle("PASSE", raison=r)''')],
    "X07_resultats_multiples_admis": [(ESSAIS, '    defauts += ["préenregistrement %s : %d résultats" % (p, n) for p, n in '
                                       'sorted(vus.items()) if n > 1]', '    pass')],
    # réunion 3 : le texte visé existe DEUX fois (`commit_j1prep` le recopie) — l'ancre porte la ligne suivante de
    # `histoire_lisible`, la seule visée (une occurrence)
    "X08_superficiel_admis": [(ESSAIS, '    if code != 0 or sortie.strip() != b"false":\n        return None, "histoire absente : dépôt '
                               'superficiel ou illisible"\n    code, sortie = git("rev-parse", "--verify", "--quiet", '
                               'branche + "^{commit}")', '    if False:\n        return None, "histoire absente : dépôt '
                               'superficiel ou illisible"\n    code, sortie = git("rev-parse", "--verify", "--quiet", '
                               'branche + "^{commit}")')],
    "X09_empreinte_hypothese_non_verifiee": [(ESSAIS, '            if recalc != e["empreinte_hypothese"]:', '            if False:')],
    # X10_c8_role_affichage_force RETIRÉ le 28-11-2026 (lot GRILLE du plan R505) : C8 EST un affichage par la loi v2 (A-1085) : forcer AFFICHAGE est la loi, plus un sabotage
    "X11_kelly_absent_passe": [(GRILLE, '''    if m is None:
        c["kelly"] = _controle("INCONNU", raison=r)''', '''    if m is None:
        c["kelly"] = _controle("PASSE", raison=r)''')],
    "X12_hasard_mode_illisible_ignore": [(GRILLE, "        if sans_mode:\n", "        if False:\n")],
    "X13_inclusion_accepte_un_etat_hors_contrat": [(GRILLE, "if not isinstance(etat, str) or etat not in etats or not "
                                                    "isinstance(role, str) or role not in roles:", "if False:")],
    "X14_garde_regard_texte_admis": [(GRILLE, '"regards_anterieurs": garder("regards_anterieurs", regards_anterieurs, '
                                      'textes(regards_anterieurs),', '"regards_anterieurs": garder("regards_anterieurs", '
                                      'regards_anterieurs, True,')],
    # X15 GARDÉ, X15b AJOUTÉ LE 29-12-2026 (A-1668) : le contrôle « mieux que le hasard » ne tire plus rien, et X15 devenait muet. Sa garde sert
    # encore aux hasards « action » et « revente », affichés : le cas G2d-nan l'éprouve à nu. X15b est la faute équivalente du nouveau
    # contrôle : une probabilité illisible n'y est plus refusée ; le cas G2j doit rougir
    "X15b_probabilite_illisible_a_meteo_egale": [(C2, "if isinstance(p, bool) or not isinstance(p, (int, float)) or not 0.0 <= p <= 1.0:", "if False:")],
    "X15_nan_dans_les_tirages": [(GRILLE, "if not _nombre_fini(net_strategie) or not all(_nombre_fini(g) for g in gains):",
                                  "if False:")],
    "X16_domaine_ignore": [(GRILLE, "    if not dans.get(domaine, False):", "    if False:")],
    # LES SABOTAGES SURVIVANTS DU RELECTEUR DU TOUR 2, et ceux des réparations du tour 3
    "Y01_premier_regard_le_dernier": [(ESSAIS, "    return min(vus, key=lambda n: (ajout[n], n)), \"\"",
                                       "    return max(vus, key=lambda n: (ajout[n], n)), \"\"")],
    # Y02 RECALÉ le 05-12-2026 (réunion 10 ; ROUGES_REU10 C4, superviseur R-759 REU10 §5, « DE FOND ») : même cause que
    # S03 — la scission de `controle_2` a porté l'inégalité DÉL-D38 dans `juger_la_barre` (« 1 ÷ tirages ≥ barre »,
    # MODULE_CONTROLE_2_DU_HASARD, une occurrence, le MÊME texte que l'ancre de S03 : chacun est joué seul). L'ancienne
    # ancre (« if 1.0 / n_t >= seuil: ») était présente 0 fois → « --saboter » rendait 2 (passage GitHub 47487732262),
    # cachée en REU9B derrière S03. Même intention : la règle relâchée à 1 ÷ (tirages + 1). S'il ne mord plus, c'est
    # qu'aucun cas ne pose « 1 ÷ tirages = seuil » exactement : retour au superviseur, l'ancre ne change pas.
    "Y02_D38_relache_a_1_sur_n_plus_1": [(C2, "        if 1.0 / tirages >= seuil:",
                                          "        if 1.0 / (tirages + 1) >= seuil:")],
    # (28-12-2026, A-1668) la note et ses avertissements retirés du détail de la grille → G2g rougit ; la garde « ne prouve rien » → G2i
    "Y02b_note_tue_par_la_grille": [(GRILLE, '                                                   "a_meteo_egale": r2.get("a_meteo_egale"),\n', "")],
    "Y02c_ce_qui_ne_prouve_rien_valide": [(C2, '    if meteo["ne_prouve_rien"]:', "    if False:")],
    "Y03_C7_elargi_de_5_points": [(GRILLE, "bas > point_mort_pct) else", "bas + 5 > point_mort_pct) else")],
    "Y04_chevauchement_strict": [(ESSAIS, "if p[0] <= examen[1] and examen[0] <= p[1]:", "if p[0] < examen[1] and examen[0] < p[1]:")],
    "Y05_refutee_sans_regard_unique": [(GRILLE, 'c["annees_d_examen"]["etat"] == "PASSE" and c["regard_unique"]["etat"] == "PASSE"',
                                        'c["annees_d_examen"]["etat"] == "PASSE"')],
    # Y06 RECIBLÉ (lot M1FUS7) : le lot M1FUS4 a ajouté au filtre du périmètre la clause des reçus d'envoi ; même visée
    # (toute entrée, de toute fiche, devient un regard)
    "Y06_regard_de_toutes_les_fiches": [(ESSAIS, '        if perimetre != "toutes" and e["fiche_id"] not in perimetre \\\n'
                                                 '                and not set(versions_d_un_recu_d_envoi(e) or ()) & set(perimetre):\n'
                                                 '            continue',
                                         '        if False:\n            continue')],
    "Y07_strictesse_ignoree": [(GRILLE, '    if (sens == "<=" and not valeur <= ref) or (sens == ">=" and not valeur >= ref):',
                                '    if False:')],
    "Y08_mesure_incomplete_admise": [(GRILLE, "    if ecarts:\n        return None, \" ; \".join(ecarts)\n    entiers",
                                      "    if False:\n        return None, \" ; \".join(ecarts)\n    entiers")],
    "Y09_mesure_mal_typee_admise": [(GRILLE, "        elif not _nombre_fini(v):\n            return None, \"%s : %s = %r n'est pas un nombre fini\"",
                                     "        elif False:\n            return None, \"%s : %s = %r n'est pas un nombre fini\"")],
    # Y10 RECIBLÉ LE 04-12-2026 (essai-y05) : le lot J (0461bbe39) a SORTI le jugement d'un type dans
    # `perte_a_coup_sur_d_un_type` ; l'ancienne cible (« inconnues.append(... proba["motif"]) ») n'existait plus
    # (« --saboter » rendait 2 sur GitHub, passage 47251199769). Même défaut visé : un type dont p n'a pas pu se
    # mesurer est admis comme s'il passait. Cible de G14-m.
    # Y10 RECIBLÉ UNE SECONDE FOIS (réunion 9, 04-12-2026) : A-1255 (essai-signe4, e265e4641) a glissé, entre
    # « if proba["motif"]: » et « return "INCONNU", … », la colonne du signe mise à INCONNU et sa confrontation au
    # contrat ; l'ancre de deux lignes n'existait plus (« --saboter » rendait 2 sur GitHub, passage 47423978668).
    # L'ancre est désormais le retour lui-même, précédé de la confrontation (texte unique dans le module). Même
    # défaut visé, même cible : G14-m.
    "Y10_epoque_p_non_mesuree_admise": [(GRILLE, '        _confronter_la_colonne_du_signe(ligne)\n'
                                                 '        return "INCONNU", proba["motif"]',
                                         '        _confronter_la_colonne_du_signe(ligne)\n'
                                         '        return "PASSE", ""')],
    "Y11_kelly_strict": [(GRILLE, '_controle("PASSE" if m["kelly"] >= kmin else "BLOQUE"', '_controle("PASSE" if m["kelly"] > kmin else "BLOQUE"')],
    "Y12_voisins_sans_compte": [(GRILLE, '        ok_v = m["n_voisins"] == n_exige and m["n_voisins_gagnants"] == m["n_voisins"]',
                                 '        ok_v = m["n_voisins_gagnants"] == m["n_voisins"]')],
    # LES SABOTAGES SURVIVANTS DU RELECTEUR DU TOUR 3 (M01 à M12, rapport brut du 11-11-2026), PORTÉS sur le code de
    # ce tour, et ceux des réparations D1, D2, D4, D5 et du regard par fiche
    # Z01 RECIBLÉ LE 04-12-2026 (essai-y05) : même cause que Y10 — le lot J (0461bbe39) a sorti la comparaison au seuil
    # dans `perte_a_coup_sur_d_un_type` ; l'ancienne cible était absente (code 2). Même défaut : « < » relâché en « <= ».
    "Z01_M01_epoque_perdante_au_sens_large": [(GRILLE, '    if proba["p_perdante"] < seuil_epoque:\n        return "PERDANT", ',
                                               '    if proba["p_perdante"] <= seuil_epoque:\n        return "PERDANT", ')],
    # Z02_M02_minimum_moins_un RETIRÉ le 28-11-2026 (lot GRILLE du plan R505) : le minimum d'époques gagnantes ne bloque plus (A-1096) ; sa cible n'existe plus ; le sabotage inverse (le minimum qui bloque à nouveau) est S7 de tests/EPREUVES_DES_LIGNES_DE_LA_GRILLE_Sam_28-11-2026.py
    "Z03_M03_refutation_au_sens_large": [(GRILLE, 'rr["p_perdante"] < niveau', 'rr["p_perdante"] <= niveau')],
    "Z04_M04_gain_un_jeton_nul_admis": [(GRILLE, '_controle("PASSE" if m["gain_un_jeton_eur"] > 0 else "BLOQUE"',
                                         '_controle("PASSE" if m["gain_un_jeton_eur"] >= 0 else "BLOQUE"')],
    "Z05_M05_strictesse_relachee_de_1pct_vers_le_haut": [(GRILLE, '(sens == "<=" and not valeur <= ref)',
                                                          '(sens == "<=" and not valeur <= ref * 1.01)')],
    "Z06_M06_strictesse_relachee_de_1pct_vers_le_bas": [(GRILLE, '(sens == ">=" and not valeur >= ref)',
                                                         '(sens == ">=" and not valeur >= ref * 0.99)')],
    "Z07_M07_sharpe_au_sens_large": [(GRILLE, '1.0 - m["sharpe_degonfle"] < s_dsr', '1.0 - m["sharpe_degonfle"] <= s_dsr')],
    "Z08_M08_pbo_jusqu_a_moins_un": [(GRILLE, 'not 0.0 <= v <= 1.0', 'not -1.0 <= v <= 1.0')],
    # Z09 et Z10 RECIBLÉS LE 03-12-2026 (lot essai-m1-porte), même cause que X01, Y10 et Z01 : leurs textes visaient
    # la lecture des époques chronologiques (`lire_les_epoques`, `lu["parts_des_seances"]`, `lu["motif"]`) que la grille
    # ne fait plus depuis A-1197 (présents 0 fois : code 2, masqué sur GitHub par l'arrêt sur Z01). Z09 : le minimum
    # AFFICHÉ calculé à 0,05 au lieu du seuil de preuve (G17b le voit) ; Z10 : la case sans la marque des types figés
    # passe au lieu d'être INCONNU « NON JUGEABLE — epoques » (les perturbations « epoques déclarées … » le voient).
    # Z09 RECIBLÉ LE 04-12-2026 (essai-y05) : le lot V (7ab103bb6) a ajouté `seances_non_terminees=` à l'appel ; la
    # parenthèse fermante de l'ancienne cible n'y est plus (code 2). Même défaut : le seuil de preuve remplacé par 0,05.
    "Z09_D1_minimum_au_seuil_005": [(GRILLE, 'x = controle_des_types_de_marche(ops, types_des_seances, s_epoque, s_preuve,',
                                     'x = controle_des_types_de_marche(ops, types_des_seances, s_epoque, 0.05,')],
    "Z10_D1_motif_des_epoques_ignore": [(GRILLE, '        return _controle("INCONNU", raison=rejet_d_entree or (\n'
                                                 '            "NON JUGEABLE — epoques : la case ne nomme pas',
                                         '        return _controle("PASSE", raison=rejet_d_entree or (\n'
                                         '            "NON JUGEABLE — epoques : la case ne nomme pas')],
    "Z11_D2_essais_non_confrontes_a_k": [(GRILLE, 'elif kk is None or m[ESSAIS_CONFRONTES_A_K[cle]] < kk:', 'elif kk is None:')],
    "Z12_D4_voisins_sans_reference": [(GRILLE, '        r = _au_moins_aussi_strict(nom, x, REFERENCES_DES_DRAPEAUX[nom])\n        if r:\n',
                                       '        r = _au_moins_aussi_strict(nom, x, REFERENCES_DES_DRAPEAUX[nom])\n        if False:\n')],
    "Z13_D4_ecart_des_voisins_ignore": [(GRILLE, 'elif m["ecart_pct"] != ecart_exige:', 'elif False:')],
    "Z14_frais_multiplicateur_ignore": [(GRILLE, 'elif not m["multiplicateur_des_frais"] >= mult:', 'elif False:')],
    "Z15_frais_sans_reference": [(GRILLE, '    if r:\n        return None, r\n    return mult, ""', '    return mult, ""')],
    "Z16_D5_wilson_sur_les_operations": [(GRILLE, 'bas = wilson_bas(n_obs, wr)', 'bas = wilson_bas(len(gains), wr)')],
    "Z17_fiche_non_nommee_admise": [(VOISINS[0], '    if not isinstance(fiche_id, str) or not fiche_id.strip():\n        return None, "fiche non '
                                     'nommée : %r" % (fiche_id,)\n    if fiches is None:',
                                     '    if False:\n        return None, "fiche non nommée : %r" % (fiche_id,)\n    if fiches is None:')],
    "Z18_declaration_ancree_sur_toutes_les_fiches": [(DECL, 'T.premier_regard(racine, annees_d_examen, fiche_id)',
                                                      'T.premier_regard(racine, annees_d_examen, "BONNE")')],
    # lot I1FIX3 (29-11-2026), L4-3 : les drapeaux retirés par la loi v2 (A-1066, A-1068) ne décident plus en cas 2 (G19)
    "Z19_L43_drapeaux_retires_encore_conditions": [(GRILLE, '        if cas == "2" and cle in RETIRES_EN_CAS_2:\n',
                                                    '        if False:\n')],
    "Z20_L43_retire_sans_objet_refuse": [(GRILLE, '            if cas == "2" and cle in RETIRES_EN_CAS_2 and role == "AFFICHAGE":\n',
                                          '            if False:\n')],
    # N22 du superviseur de la réunion 3 : la garde d'entrée de la grille ne regarde plus le gain des opérations
    # (sur 6b10eac75 ce sabotage était MUET ; il fait tomber G12 par le cas « ops NaN déjà convertie »)
    "Z21_N22_garde_des_ops_sans_gain_fini": [(GRILLE, '                      and all(isinstance(o, dict) and '
                                              '_nombre_fini(o.get("net")) for o in ops),',
                                              '                      and all(isinstance(o, dict) for o in ops),')],
    # (fusion finale, 11-12-2026) G1b : la composition perd le quinzième champ du contrat (A-1394) → G1b doit rougir
    "F01_composition_sans_les_lignes": [("programmes/AFFICHER_LE_VERDICT.py",
                                         '"lignes_de_la_composition": list(rendu.get("lignes_de_la_composition") or []),',
                                         "")],
}


def charger(chemin, nom):
    """Charge un programme par son chemin.
    ① RÔLE — Prendre le module éprouvé dans la copie. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — chemin, nom.
    ④ CONDITIONS D'ENTRÉE — le fichier existe. ⑤ SORTIE — UNE valeur : le module. [rend: 1]
    ⑥ TRAITEMENT — spec_from_file_location, exécution, rangé dans sys.modules sous son nom. ⑦ UNITÉ — —.
    ⑧ POURQUOI — les modules du bloc s'importent entre eux par leur nom : ils doivent trouver la copie.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — charge du code. ⑪ TERMINAISON — Rend la main ; lève. [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    sys.modules[nom] = m
    spec.loader.exec_module(m)
    return m


TABLE_SYNTHETIQUE = """texte avant
  **LES SEUILS DE CETTE LOI** — synthétique, pour l'épreuve

  | clé | valeur | ce qu'elle veut dire | source |
  |---|---|---|---|
  | seuil_de_preuve | 0,05 ÷ k | gain | épreuve |
  | plancher_observations | 30 | plancher | épreuve |
  | seuil_du_hasard | 0,05 ÷ k | hasard | épreuve |
  | tirages_du_hasard_maximum | 1000000 | plafond d'A-1133 (lot I1FIX3) | épreuve |
  | kelly_minimum | 0,05 | filet | épreuve |
  | taux_face_au_point_mort | {c7} | ancien C7 | épreuve |
  | borne_basse_du_gain | condition | ancien C8 | épreuve |
  | refutation_borne_haute | 0,05 | réfutée | épreuve |
  | gain_un_jeton | affichage | Q-G2 | épreuve |
  | epoque_perdante | 0,05 | époque | épreuve |
  | surapprentissage_maximum | 0,30 | PBO | épreuve |
  | sharpe_degonfle_risque_maximum | 0,05 | contrôle 1 de R-505 v2, sans ÷ k (A-1095 corrigée) | épreuve |
  | voisins | 26 voisins à ±10 %, tous gagnants | drapeau | épreuve |
  | frais_doubles | courtage et taxe × 2, gain > 0 | drapeau | épreuve |
  | creux_un_jeton | affichage | Q-G2 | épreuve |
  | embargo_sans_duree | {emb} | embargo | épreuve |

texte après
"""


def ops_synthetiques(gains, pas=3, debut="2030-01-01"):
    """Fabrique des opérations qui ne se chevauchent pas, une tous les `pas` jours ouvrés de calendrier fictif.
    ① RÔLE — Donner à la grille des opérations indépendantes par construction. ② CONTEXTE D'APPEL — `cas`.
    ③ ENTRÉE — les gains en euros, l'écart, la date de départ. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs : les opérations, la liste triée des séances. [rend: 2]
    ⑥ TRAITEMENT — séances = jours consécutifs ; entrée au rang i·pas, sortie au rang i·pas+1. ⑦ UNITÉ — euros, jours.
    ⑧ POURQUOI — sans chevauchement, les observations retenues valent le nombre d'opérations (plancher maîtrisé).
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    import datetime as dt
    d0 = dt.date.fromisoformat(debut)
    seances = [(d0 + dt.timedelta(days=i)).isoformat() for i in range(len(gains) * pas + 5)]
    ops = []
    for i, g in enumerate(gains):
        ops.append({"net": float(g), "net_glissement_paye": float(g), "date_signal": seances[i * pas], "date_entree": seances[i * pas],
                    "date_sortie": seances[i * pas + 1], "valeur": "X"})
    return ops, seances




def _net(o, net):
    """Rend une copie de l'opération dont le gain change — `net` ET `net_glissement_paye` (glissement nul).
    ① RÔLE — réunion 3 (exigence 2 du superviseur de la réunion 2) : la grille est STRICTE, elle juge le gain
    glissement payé ; une perturbation qui ne changerait que `net` ne toucherait plus le gain jugé. [rend: 1] [sort: non]"""
    return dict(o, net=net, net_glissement_paye=net)
def poser_la_portee(d, C, portee):
    """Écrit sous `d` les réglages du registre des essais (portée du regard) et un fichier des déclarations vide.
    ① RÔLE — Donner aux cas du regard la racine que lit B2 (`regards_sur_les_annees` lit la portée dans
    `donnees/REGLAGES_DU_REGISTRE_DES_ESSAIS.csv` depuis le lot B2 du 11-11-2026). ② CONTEXTE D'APPEL — `cas` (R9,
    G15). ③ ENTRÉE — le dossier, le module des contrats, la portée (« fiche », « lignee », « toutes »).
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune valeur. [rend: 0] ⑥ TRAITEMENT — écrire les deux fichiers.
    ⑦ UNITÉ — —. ⑧ POURQUOI — la portée est un réglage lu, jamais écrit dans le code (mission B2).
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit deux fichiers. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    os.makedirs(os.path.join(d, "donnees"), exist_ok=True)
    with open(os.path.join(d, "donnees/REGLAGES_DU_REGISTRE_DES_ESSAIS.csv"), "w", encoding="utf-8") as f:
        f.write("cle,valeur,statut,source\nportee_du_regard,%s,épreuve,épreuve\n"
                "calibrage_compte_comme_regard,oui,épreuve,épreuve\n"
                "poussees_des_regards,3,épreuve,épreuve (mission REGARD)\n"
                "depot_des_regards,%s,épreuve,épreuve (REGARD)\n" % (portee, os.path.join(d, ".depot_nu")))
    with open(os.path.join(d, "donnees/DECLARATIONS_DATEES.csv"), "w", encoding="utf-8") as f:
        f.write(",".join(C.DECLARATION_DATEE) + "\n")


IDS_DE_L_EPREUVE = ("SYN", "AUTRE", "AUTRE2", "C5-essai3", "BONNE", "ENTRE", "TARDIVE", "MEME", "NEUVE", "DISQUE")


def poser_le_registre(d):
    """Écrit sous `d` un registre des stratégies minimal qui porte les fiches de l'épreuve.
    ① RÔLE — `preenregistrer` refuse une fiche inconnue du registre des stratégies depuis B2 (N1 du relecteur neuf du
    lot B, tour 4) : chaque racine jetable doit donc porter ses fiches. ② CONTEXTE D'APPEL — `cas` (G15, R1 à R9,
    D4). ③ ENTRÉE — le dossier. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune valeur. [rend: 0] ⑥ TRAITEMENT —
    écrire `donnees/cac40_strategies.csv` : en-tête « id », une ligne par identifiant de IDS_DE_L_EPREUVE.
    ⑦ UNITÉ — —. ⑧ POURQUOI — voir ①. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit un fichier.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    os.makedirs(os.path.join(d, "donnees"), exist_ok=True)
    # le chemin du registre se lit au contrat chargé par `cas` (R-708 ; enquête du 15-11-2026, C3)
    with open(os.path.join(d, sys.modules["CONTRATS_DES_FICHIERS"].REGISTRE_DES_STRATEGIES), "w", encoding="utf-8") as f:
        f.write("id\n" + "".join(i + "\n" for i in IDS_DE_L_EPREUVE))
    reglages = os.path.join(d, "donnees/REGLAGES_DU_REGISTRE_DES_ESSAIS.csv")
    if not os.path.exists(reglages):        # le seul réglage de l'écriture (mission REGARD) ; la portée reste absente
        with open(reglages, "w", encoding="utf-8") as f:
            f.write("cle,valeur,statut,source\npoussees_des_regards,3,épreuve,épreuve (mission REGARD)\n"
                    "depot_des_regards,%s,épreuve,épreuve (REGARD)\n" % os.path.join(d, ".depot_nu"))
    avec_depot_distant(d)


def avec_depot_distant(d):
    """Fait de `d` un dépôt git qui a SON dépôt distant nu, où vit la branche des regards (mission REGARD).
    ① RÔLE — Depuis le 12-11-2026, le registre des essais vit sur la branche des regards du dépôt distant de la branche
    principale, jamais sur le disque de travail. ② CONTEXTE D'APPEL — `poser_le_registre`. ③ ENTRÉE — le dossier.
    ④ CONDITIONS D'ENTRÉE — git. ⑤ SORTIE — aucune valeur. [rend: 0] ⑥ TRAITEMENT — `git init -b main` si `d/.git`
    manque ; dépôt nu `d/.depot_nu`, exclu par `.git/info/exclude`, déclaré « origin » s'il n'y en a pas.
    ⑦ UNITÉ — —. ⑧ POURQUOI — un dépôt distant par racine : deux racines ne partagent pas leurs regards.
    ⑨ CE QUI CLOCHE — le dépôt distant est un dossier local, jamais GitHub. ⑩ EFFET — écrit sous `d`.
    ⑪ TERMINAISON — Rend la main ; lève. [sort: non]"""
    g = lambda *a: subprocess.run(["git", "-C", d] + list(a), capture_output=True, check=True, text=True).stdout
    if not os.path.isdir(os.path.join(d, ".git")):
        g("init", "-q", "-b", "main")
    if not g("remote").strip():
        nu = os.path.join(d, ".depot_nu")
        subprocess.run(["git", "init", "-q", "--bare", nu], capture_output=True, check=True)
        with open(os.path.join(d, ".git", "info", "exclude"), "a", encoding="utf-8") as f:
            f.write("\n.depot_nu/\n")
        g("remote", "add", "origin", nu)


def au_disque(d, T):
    """Recopie sous `d/registre_essais/` les entrées de la branche des regards, pour éprouver le code qui lit encore le
    registre SUR LA BRANCHE PRINCIPALE (`nombre_d_essais(commit=…)`, `premier_regard`, l'ancrage de B3).
    ① RÔLE — Garder éprouvé, tel quel, le code d'avant la mission REGARD que celle-ci ne touche pas (B3 gelé : le
    retrait de l'ancrage par l'histoire attend Jean-Luc). ② CONTEXTE D'APPEL — R5, R8, D4. ③ ENTRÉE — le dossier, le
    module du registre. ④ CONDITIONS D'ENTRÉE — un dépôt distant (`avec_depot_distant`). ⑤ SORTIE — aucune valeur.
    [rend: 0] ⑥ TRAITEMENT — lire les octets de l'union de la branche, écrire ceux qui manquent. ⑦ UNITÉ — —.
    ⑧ POURQUOI — EN PRODUCTION, PLUS RIEN N'ÉCRIT LE REGISTRE SUR LA BRANCHE PRINCIPALE : ce geste est celui de
    l'épreuve, pas du système (conséquence déclarée dans echanges/A_RELIRE_REGARD.md). ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — écrit des fichiers. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    sommet, _r = T._sommet_distant(d)
    fichiers, _d = T._octets_de_la_branche(d, sommet) if sommet else ({}, [])
    os.makedirs(os.path.join(d, "registre_essais"), exist_ok=True)
    for f, o in fichiers.items():
        if not os.path.exists(os.path.join(d, "registre_essais", f)):
            open(os.path.join(d, "registre_essais", f), "wb").write(o)


def retoucher_sur_la_branche(d, T, nom, octets):
    """Pousse sur la branche des regards un commit EN AVANCE RAPIDE qui remplace (octets donnés) ou EFFACE (None)
    l'entrée `nom` — ce que le serveur accepte (superviseur J, M3).
    ① RÔLE — Fabriquer la retouche ou l'effacement commis. ② CONTEXTE D'APPEL — R3, l'épreuve du regard unique.
    ③ ENTRÉE — le dossier, le module du registre, le nom (16 hex), les octets ou None. ④ CONDITIONS D'ENTRÉE — l'entrée
    est au sommet. ⑤ SORTIE — aucune valeur. [rend: 0] ⑥ TRAITEMENT — arbre du sommet, entrée remplacée ou retirée,
    `commit-tree`, poussée sans forçage. ⑦ UNITÉ — —. ⑧ POURQUOI — l'ajout seul est une propriété de la LECTURE.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — pousse vers le dépôt distant local. ⑪ TERMINAISON — Rend la main ; lève. [sort: non]"""
    distant, ref, _suivi = T._depot_des_regards()
    sommet, _r = T._sommet_distant(d)
    git = T.git_de(d)
    _c, arbre = git("ls-tree", sommet, "registre_essais/")
    lignes = []
    for l in arbre.decode().splitlines():
        meta, _t, chemin = l.partition("\t")
        if os.path.basename(chemin) == nom + ".json":
            if octets is None:
                continue
            _c, blob = git("hash-object", "-w", "--stdin", entree=octets)
            meta = "100644 blob " + blob.decode().strip()
        lignes.append("%s\t%s" % (meta, os.path.basename(chemin)))
    _c, sous = git("mktree", entree="".join(l + "\n" for l in lignes).encode())
    haut_texte = ("040000 tree %s\tregistre_essais\n" % sous.decode().strip()) if lignes else ""
    _c, haut = git("mktree", entree=haut_texte.encode())
    c1, commit = git("-c", "user.name=e", "-c", "user.email=e@e", "commit-tree", haut.decode().strip(), "-p", sommet,
                     "-m", "retouche")
    commit = commit.decode().strip()
    if c1 != 0 or len(commit) != 40:          # jamais « push :<branche> », qui SUPPRIMERAIT la branche des regards
        raise RuntimeError("retouche : commit-tree impossible")
    code, _s = git("push", "-q", distant, "%s:%s" % (commit, ref))
    if code != 0:
        raise RuntimeError("retouche non poussée")


def cas(copie, racine):
    """Joue tous les cas sur une copie des programmes du bloc et rend leurs résultats.

    ① RÔLE — Le cœur de l'épreuve. ② CONTEXTE D'APPEL — le mode « --cas ». ③ ENTRÉE — le dossier de la copie, la
    racine. ④ CONDITIONS D'ENTRÉE — celles de l'en-tête. ⑤ SORTIE — UNE liste de (nom, vert : booléen, détail).
    [rend: 1] ⑥ TRAITEMENT — G : la grille ; R : le registre des essais ; D : la déclaration ; V1 : vrais cours.
    ⑦ UNITÉ — —. ⑧ POURQUOI — voir l'en-tête. ⑨ CE QUI CLOCHE — voir l'en-tête. ⑩ EFFET — dossiers temporaires.
    ⑪ TERMINAISON — rend la main ; une erreur dans un cas le rend rouge. [sort: non]
    """
    sys.path.insert(0, os.path.join(copie, "programmes"))
    COMMUN = charger(os.path.join(copie, "programmes/COMMUN.py"), "COMMUN")
    C = charger(os.path.join(copie, "programmes/CONTRATS_DES_FICHIERS.py"), "CONTRATS_DES_FICHIERS")
    J = charger(os.path.join(copie, GRILLE), "MODULE_JUGEMENT")
    T = charger(os.path.join(copie, ESSAIS), "TENIR_LE_REGISTRE_DES_ESSAIS")
    D = charger(os.path.join(copie, DECL), "DECLARER_UNE_STRATEGIE")
    res = []

    def ok(nom, cond, det=""):
        """Range un cas. ① RÔLE — noter. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — nom, condition, détail.
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune valeur. [rend: 0] ⑥ TRAITEMENT — ajouter. ⑦ UNITÉ — —.
        ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — modifie `res`. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        res.append((nom, bool(cond), det))

    def essai(nom, f):
        """Joue un cas, une exception le rend rouge. ① RÔLE — isoler. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — nom,
        fonction. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune valeur. [rend: 0] ⑥ TRAITEMENT — appeler.
        ⑦ UNITÉ — —. ⑧ POURQUOI — une erreur n'est pas un vert. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — `res`.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        try:
            f()
        except Exception as ex:
            res.append((nom, False, "%s: %s" % (type(ex).__name__, str(ex)[:200])))

    table = lambda c7="condition", emb="plus longue détention observée, au moins 21": J.table_de_la_loi(
        TABLE_SYNTHETIQUE.format(c7=c7, emb=emb))
    # DES MESURES, JAMAIS UN ÉTAT (simplification 1) : la grille calcule l'état
    tout_passe = {"kelly": {"kelly": 0.2, "gain_moyen_net_eur": 500.0},
                  "voisins": {"n_voisins": 26, "n_voisins_gagnants": 26, "ecart_pct": 10.0},
                  "frais_doubles": {"gain_moyen_frais_doubles_eur": 300.0, "multiplicateur_des_frais": 2.0},
                  "gain_un_jeton": {"gain_un_jeton_eur": 1000.0},
                  "creux_un_jeton": {"creux_un_jeton_eur": -2000.0}}
    mesures_cas2 = {"surapprentissage": {"pbo": 0.10, "nombre_d_essais": 5},
                    "sharpe_degonfle": {"sharpe_degonfle": 0.999, "nombre_d_essais": 5, "versions_couvertes": 5}}

    def hasard(net, n, au_dessus=0):
        """Un étalon de hasard synthétique : `n` tirages, dont `au_dessus` font au moins aussi bien que `net`.
        ① RÔLE — maîtriser p. ② CONTEXTE D'APPEL — les cas G. ③ ENTRÉE — net, nombre, nombre au-dessus.
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : un rendu au format d'`etalon_hasard`. [rend: 1]
        ⑥ TRAITEMENT — gains sous `net`, puis `au_dessus` gains au-dessus. ⑦ UNITÉ — euros. ⑧ POURQUOI — vérité connue.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        g = sorted([net - 1000.0 - i for i in range(n - au_dessus)] + [net + 1.0 + i for i in range(au_dessus)])
        # RECALÉ LE 28-12-2026 (A-1668) : le contrôle ne tire plus rien. Le rendu synthétique porte la MÊME probabilité qu'avant,
        # (1 + au_dessus) ÷ (1 + n), calculée ici et non lue au programme ; les gains restent, pour les modes affichés
        return {"mode": "meme_type", "n_tirages": n, "gains_des_tirages": g, "signaux_sans_type": [],
                "operations_sans_type": 0, "signaux_absents_du_decoupage": [],
                "a_meteo_egale": {"p": (1.0 + au_dessus) / (1.0 + n), "operations_comparees": None, "impossible": "",
                                  "ne_prouve_rien": "", "historique_du_reglage": True, "avertissements": []}}

    # Une stratégie au gain franc : 60 opérations, 40 gagnantes à +900 €, 20 perdantes à −300 € (point mort fictif 40 %).
    bonnes, seances = ops_synthetiques([900] * 40 + [-300] * 20)
    import random
    random.Random(7).shuffle(bonnes)   # gains mêlés, dates gardées dans l'ordre
    for i, o in enumerate(bonnes):
        o["date_signal"] = o["date_entree"] = seances[i * 3]
        o["date_sortie"] = seances[i * 3 + 1]
    net_bon = sum(o["net"] for o in bonnes)
    # LES ÉPOQUES SONT DÉCLARÉES, LA GRILLE LES CALCULE (D1) : deux moitiés des années d'examen synthétiques
    _m = len(seances) // 2
    # A-1197 (lot essai-m1-juge) : la case nomme le découpage figé ; la grille reçoit le type de chaque séance
    _types = lambda ss: {s: ("HAUSSE_CALME" if i < len(ss) // 2 else "BAISSE_CALME") for i, s in enumerate(ss)}
    _case = C.MARQUE_DES_TYPES_DE_MARCHE_FIGES + " fictif.csv @ " + "0" * 16
    epoques_args = dict(epoques_declarees=_case, types_des_seances_d_examen=_types(seances),
                        annees_d_examen="%s..%s" % (seances[0], seances[-1]), seances_d_examen=seances,
                        # lot J (03-12-2026) : le contrôle 3 du jour même reçoit le réglage et le découpage du jour
                        # même ; ici une version « toujours », toutes les séances en hausse calme
                        ou_la_version_joue={"quand_jouer": "toujours", "jour_meme": True,
                                            "types_du_jour_meme": {s: "HAUSSE_CALME" for s in seances}})

    def g_base(**kw):
        """La grille sur la bonne stratégie, tout fourni, avec des remplacements. ① RÔLE — un appel de référence.
        ② CONTEXTE D'APPEL — les cas G. ③ ENTRÉE — les arguments à remplacer. ④ CONDITIONS D'ENTRÉE — —.
        ⑤ SORTIE — UNE valeur : le rendu de la grille. [rend: 1] ⑥ TRAITEMENT — composer, appeler. ⑦ UNITÉ — —.
        ⑧ POURQUOI — un cas = un écart à la référence. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        a = dict(table=table(), cas="1", k=1, ops=bonnes, point_mort_pct=40.0, declaration_manquants=[],
                 seances_hors_examen=0, regards_anterieurs=[], hasard=[hasard(net_bon, 2000)],
                 mesures_externes=tout_passe, **epoques_args)
        a.update(kw)
        if isinstance(a["hasard"], list) and isinstance(a["ops"], list):      # chaque rendu compare les opérations de la grille
            a["hasard"] = [dict(h, a_meteo_egale=dict(h["a_meteo_egale"], operations_comparees=len(a["ops"])))
                           if "a_meteo_egale" in h else h for h in a["hasard"]]
        return J.grille_de_validation(**a)

    VALIDEE = C.MOTS_DU_VERDICT[0]

    # G0 — VRAIE LIGNE (R-732) : la table de R-505 du REGISTRE du jour se lit ; la version 2 n'a plus de ligne du plancher (30).
    def g0():
        t = J.table_de_la_loi(open(os.path.join(racine, "gouvernance/REGISTRE_REGLES.md"), encoding="utf-8").read())
        # la ligne « plancher_observations » (30), que la grille ne lisait plus depuis A-782 (14-11-2026), est partie avec la
        # version 1 de la loi (A-1071, A-1103 ; A-1679) : son retour, ou la perte du seuil de preuve, fait rougir ce cas
        ok("G0 table réelle de R-505 : plus de plancher_observations, seuil_de_preuve = 0,05 ÷ k (k = 69 → 0,000725)",
           "plancher_observations" not in t
           and abs(J.seuil_de_la_loi(t, "seuil_de_preuve", 69)[0] - 0.05 / 69) < 1e-15,
           "%r" % (J.seuil_de_la_loi(t, "seuil_de_preuve", 69),))
        # (lot GRILLE, 28-11-2026 : R-505 v2, A-1084 et A-1085 : C7 et C8 sont des AFFICHAGES donnés par la loi, plus lus à la table)
        # (lot I1FIX3, 29-11-2026) la table réelle RECOUVERTE des seuils en attente, comme la porte du juge la compose
        # (JUGER_UNE_FICHE, A-1093) : sans eux, le plafond d'A-1133 manque et le contrôle ⑥ est INCONNU
        t = dict(t, **J.table_des_seuils_en_attente(racine))
        # (A-1679) la version 2 retire voisins et frais_doubles ; au cas 1 le juge les exige encore (question QA-1) : la vraie table
        # n'y valide rien (G0c), et la référence se joue avec les deux lignes de la version 1
        rv = g_base(table=t)
        ok("G0c table réelle de la version 2, cas 1 : jamais Validée, premier bloquant voisins",
           rv["verdict"] != VALIDEE and rv["premier_controle_bloquant"] == "voisins", (rv["verdict"], rv["premier_controle_bloquant"]))
        t.update({"voisins": {"valeur": "26 voisins à ±10 %, tous gagnants", "sens": "version 1", "source": "DÉL-D36"},
                  "frais_doubles": {"valeur": "courtage et taxe × 2, gain > 0", "sens": "version 1", "source": "DÉL-D36"}})
        r = g_base(table=t)
        ok("G0b table réelle : C7 et C8 affichés par la loi v2, la référence est Validée",
           r["verdict"] == VALIDEE and r["controles"]["taux_face_au_point_mort"]["role"] == "AFFICHAGE",
           "%s / %s / %s" % (r["verdict"], r["motif"], r["premier_controle_bloquant"]))
    essai("G0", g0)

    def compose(r):
        """Compose un verdict complet autour du rendu de la grille. ① RÔLE — confronter au contrat VERDICT.
        ② CONTEXTE D'APPEL — G1. ③ ENTRÉE — le rendu de la grille. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur :
        la liste des écarts. [rend: 1] ⑥ TRAITEMENT — remplir ce que le juge ajoutera, confronter. ⑦ UNITÉ — —.
        ⑧ POURQUOI — la grille rend la partie du verdict qui lui revient. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        # Fusion finale (11-12-2026, réparation du rouge G1b du passage 48825861624) : la composition passe par
        # `AFFICHER_LE_VERDICT.composer_le_verdict`, la SEULE composition du verdict (R-708 : deux implémentations
        # d'une même chose divergent toujours). Avant, ce cas recopiait les champs à la main et a perdu le quinzième
        # (« lignes_de_la_composition », A-1394) le jour où le contrat l'a gagné.
        A = charger(os.path.join(copie, "programmes/AFFICHER_LE_VERDICT.py"), "AFFICHER_LE_VERDICT")
        rendu = dict(r, affichages=r.get("affichages") or {
            a: {"etat": "INCONNU", "valeur": None, "confiance": None, "raison": ""} for a in C.AFFICHAGES_DU_VERDICT})
        lu = dict(regle="R-505 v1 du 04-11-2026", date_verdict="2030-12-31T20:00:00+01:00", fiche_id="SYN", cas="1",
                  declaration={"date_declaration": "x", "empreinte": "y"}, k=1, empreinte_code_juge="z",
                  preenregistrement="p")
        return C.ecarts_d_une_entree("verdict composé", A.composer_le_verdict(rendu, lu), "VERDICT")

    def g1():
        r = g_base()
        ok("G1 stratégie au gain franc, hasard battu (2000 tirages) : Validée", r["verdict"] == VALIDEE,
           "%s / %s / %s" % (r["verdict"], r["motif"], r["premier_controle_bloquant"]))
        ok("G1c seize contrôles, dans l'ordre du contrat", list(r["controles"]) == list(C.CONTROLES_DU_VERDICT))
        ecarts = compose(r)
        ok("G1b le verdict composé avec la grille, VRAIES époques comprises, tient le contrat VERDICT "
           "(la grille ne garde que les champs du contrat)", not ecarts, "; ".join(ecarts)[:300])
    essai("G1", g1)

    def g2():
        # RECALÉ LE 28-12-2026 (A-1668) : le contrôle ne tire plus rien ; DÉL-D38 se vérifie à la fonction qui la porte (S03, Y02), et
        # la grille doit refuser un rendu tiré au sort, l'ancien calcul
        d38 = [charger(os.path.join(copie, C2), "C2_G2").juger_la_barre(0.001, n_, s_)[0] for n_, s_ in ((15, 0.05), (20, 0.05), (21, 0.05), (25, 0.04))]
        ok("G2h DÉL-D38 : 15 et 20 tirages pour 0,05, 25 pour 0,04 → INCONNU ; 21 pour 0,05 → jugé",
           d38 == ["INCONNU", "INCONNU", "PASSE", "INCONNU"], d38)
        r = g_base(hasard=[{c_: v_ for c_, v_ in hasard(net_bon, 2000).items() if c_ != "a_meteo_egale"}])
        ok("G2 un rendu tiré au sort (l'ancien calcul) : hasard INCONNU, pas de validation",
           r["verdict"] == C.MOTS_DU_VERDICT[2] and r["motif"] == "MESURE MANQUANTE bat_le_hasard", r["motif"])
        r = g_base(hasard=[hasard(net_bon, 2000, au_dessus=150)])
        ok("G2b 150 tirages sur 2000 font mieux : p = 151/2001 > 0,05 → NE BAT PAS LE HASARD",
           r["motif"] == "NE BAT PAS LE HASARD" and abs(r["controles"]["bat_le_hasard"]["valeur"] - 151 / 2001) < 1e-12,
           "%s %r" % (r["motif"], r["controles"]["bat_le_hasard"]["valeur"]))
        # G2c RENVERSÉ LE 28-11-2026 (réunion I1, A-1081) : l'action au hasard (mode « valeur ») s'AFFICHE sans décider ;
        # avant, le plus grand p de tous les modes décidait.
        r = g_base(hasard=[hasard(net_bon, 2000), dict(hasard(net_bon, 2000, au_dessus=150), mode="valeur")])
        bh = r["controles"]["bat_le_hasard"]
        ok("G2c l'action au hasard battue de peu ne décide pas : le jour au hasard du même type décide, l'autre s'affiche",
           bh["etat"] == "PASSE" and abs(bh["detail"]["affiches"]["valeur"]["p"] - 151 / 2001) < 1e-12, (bh["etat"],
                                                                                                         bh.get("detail")))
        r = g_base(hasard=[dict(hasard(net_bon, 2000), mode="valeur")])
        ok("G2e sans rendu du même type : INCONNU, pas de validation (A-1081)",
           r["controles"]["bat_le_hasard"]["etat"] == "INCONNU" and r["verdict"] != C.MOTS_DU_VERDICT[0], r["motif"])
        # G2f (28-11-2026, lot I1FIX : garde de X12) : un rendu SANS MODE à côté du bon est hors contrat → INCONNU
        sans = {k_: v_ for k_, v_ in hasard(net_bon, 2000).items() if k_ != "mode"}
        r = g_base(hasard=[hasard(net_bon, 2000), sans])
        ok("G2f un rendu du hasard sans mode : INCONNU, jamais lu comme un affichage inoffensif",
           r["controles"]["bat_le_hasard"]["etat"] == "INCONNU", r["controles"]["bat_le_hasard"].get("raison"))
        # G2g RECALÉ LE 28-12-2026 (A-1668) : le détail du contrôle ⑥ portait les comptes de l'ancien tirage ; il porte désormais la note à
        # météo égale entière, avertissements compris, et le nombre d'opérations comparées
        h = hasard(net_bon, 2000)
        h["a_meteo_egale"]["avertissements"] = ["phrase témoin"]
        dt = g_base(hasard=[h])["controles"]["bat_le_hasard"].get("detail") or {}
        ok("G2g le détail du contrôle ⑥ porte l'avertissement écrit et le nombre d'opérations",
           (dt.get("a_meteo_egale") or {}).get("avertissements") == ["phrase témoin"] and dt.get("operations_de_la_version") == len(bonnes),
           {c_: dt.get(c_) for c_ in ("a_meteo_egale", "operations_de_la_version")})
        # G2i (A-1668, Jean-Luc, 28-12-2026 à 23h02) : un contrôle qui ne prouve rien ne valide jamais, même avec une p minuscule
        h = hasard(net_bon, 2000)
        h["a_meteo_egale"]["ne_prouve_rien"] = "achat à prix fixé"
        r = g_base(hasard=[h])
        ok("G2i « ce contrôle ne prouve rien » : INCONNU, jamais Validée",
           r["controles"]["bat_le_hasard"]["etat"] == "INCONNU" and r["verdict"] == C.MOTS_DU_VERDICT[2], r["verdict"])
        p, n, _ = J.p_du_hasard(10.0, {"gains_des_tirages": list(range(11))})
        ok("G2d p_du_hasard : 11 tirages 0..10, la stratégie à 10 → p = 2/12", abs(p - 2 / 12) < 1e-12 and n == 11)
        lus = [J.p_du_hasard(10.0, {"gains_des_tirages": g}) for g in ([1.0, float("nan"), 3.0], [float("nan")] * 3, [1.0, float("inf")])]
        ok("G2d-nan p_du_hasard : un tirage illisible (NaN, infini) → aucune probabilité, la raison dite", all(x[0] is None and x[2] for x in lus), repr(lus))
        lus = {}
        for v in (float("nan"), -0.1, 1.5, float("inf"), True, None, "0.01"):
            h = hasard(net_bon, 2000)
            h["a_meteo_egale"]["p"] = v
            try:
                r = g_base(hasard=[h])
                lus[repr(v)] = (r["controles"]["bat_le_hasard"]["etat"], r["verdict"] != VALIDEE)
            except Exception as ex:  # noqa: BLE001 — une exception est un rouge, pas une épreuve qui tombe
                lus[repr(v)] = "%s : %s" % (type(ex).__name__, ex)
        ok("G2j à météo égale : une probabilité illisible (NaN, hors de 0 à 1, vrai, absente, texte) → INCONNU, jamais BLOQUE ni PASSE",
           all(x == ("INCONNU", True) for x in lus.values()), repr(lus))
    essai("G2", g2)

    def courbe_de(gains, mode="au_cours"):
        """Une courbe du compte synthétique : une séance par gain, rendement = gain ÷ 100 000 €.
        ① RÔLE — donner à la voie RÉFUTÉE la courbe qu'elle exige depuis le lot V (A-1071). ② CONTEXTE D'APPEL — G3,
        G14-r, G3c à G3f. ③ ENTRÉE — gains en euros, mode. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : un
        dictionnaire au format de `courbe_du_compte` (clés lues par la grille : mode, rendements). [rend: 1]
        ⑥ TRAITEMENT — diviser. ⑦ UNITÉ — fraction par séance. ⑧ POURQUOI — vérité connue, sans cours. ⑨ CE QUI CLOCHE —
        la fonction réelle de la courbe a ses propres épreuves (EPREUVES_DE_LA_COURBE_DU_COMPTE). ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        return {"mode": mode, "rendements": [g / 100000.0 for g in gains]}

    def g3():
        mauvaises, _s = ops_synthetiques([-900] * 40 + [300] * 20)
        c_m = courbe_de([o["net"] for o in mauvaises])
        r = g_base(ops=mauvaises, hasard=[hasard(sum(o["net"] for o in mauvaises), 2000, au_dessus=1500),],
                   courbe_du_compte=c_m)
        ok("G3 stratégie perdante franche : RÉFUTÉE", r["verdict"] == C.MOTS_DU_VERDICT[1], r["verdict"])
        # LOT V (03-12-2026, A-1071 ; R-505 v2 l. 67) : RÉFUTÉE se juge sur la COURBE DU COMPTE AU COURS, jamais sur les
        # gains par opération. G3c : sans courbe, la voie est fermée · G3d : courbe lissée, fermée · G3e : opérations
        # perdantes mais courbe qui gagne → pas RÉFUTÉE (la courbe décide) · G3f : opérations qui gagnent, courbe qui
        # perd franchement → RÉFUTÉE (la courbe décide, dans l'autre sens).
        r = g_base(ops=mauvaises)
        ok("G3c sans courbe du compte : jamais RÉFUTÉE (voie fermée, A-1071)", r["verdict"] != C.MOTS_DU_VERDICT[1],
           r["verdict"])
        r = g_base(ops=mauvaises, courbe_du_compte=courbe_de([o["net"] for o in mauvaises], mode="lissee"))
        ok("G3d courbe lissée : jamais RÉFUTÉE", r["verdict"] != C.MOTS_DU_VERDICT[1], r["verdict"])
        r = g_base(ops=mauvaises, courbe_du_compte=courbe_de([900] * 40 + [-300] * 20))
        ok("G3e opérations perdantes, courbe gagnante : pas RÉFUTÉE (la courbe décide)",
           r["verdict"] != C.MOTS_DU_VERDICT[1], r["verdict"])
        r = g_base(courbe_du_compte=c_m)
        ok("G3f opérations gagnantes, courbe franchement perdante : RÉFUTÉE (la courbe décide)",
           r["verdict"] == C.MOTS_DU_VERDICT[1], r["verdict"])
        # LOT V (A-1068 (c)) : le gain JUGÉ est glissement compris. Mêmes opérations que la référence, chacune portant un
        # `net_glissement_paye` de 2 000 € sous son `net` : le contrôle du gain passe à la référence et bloque ici.
        glisse = [dict(o, net_glissement_paye=o["net"] - 2000.0) for o in bonnes]
        r0, r = g_base(), g_base(ops=glisse)
        e0, e1 = r0["controles"]["gain_bat_zero"]["etat"], r["controles"]["gain_bat_zero"]["etat"]
        ok("G3g gain jugé glissement compris : la référence passe le gain, la même avec 2 000 € de glissement bloque",
           e0 == "PASSE" and e1 == "BLOQUE" and r["verdict"] != VALIDEE, "%s → %s, %s" % (e0, e1, r["verdict"]))
        t = J.table_de_la_loi(TABLE_SYNTHETIQUE.format(c7="condition", emb="30").replace(
            "  | refutation_borne_haute | 0,05 | réfutée | épreuve |\n", ""))
        r = g_base(ops=mauvaises, table=t)
        ok("G3b sans la ligne refutation_borne_haute : jamais RÉFUTÉE, NE BAT PAS ZÉRO",
           r["verdict"] == C.MOTS_DU_VERDICT[2] and r["motif"] == "NE BAT PAS ZÉRO", "%s / %s" % (r["verdict"], r["motif"]))
    essai("G3", g3)

    def g4():
        r = g_base(declaration_manquants=["lignee", "hypothese"])
        ok("G4 déclaration sans lignée : NON JUGEABLE, motif « lignee »",
           r["verdict"] == C.MOTS_DU_VERDICT[3] and r["motif"] == "lignee", "%s / %s" % (r["verdict"], r["motif"]))
        r = g_base(seances_hors_examen=12)
        ok("G4b 12 séances hors des années d'examen : NON TRANCHÉE (DONNÉES DE CHOIX)",
           r["motif"] == "DONNÉES DE CHOIX", r["motif"])
        r = g_base(regards_anterieurs=["0123456789abcdef"])
        ok("G4c second regard : pas de validation", r["verdict"] != VALIDEE, r["verdict"])
    essai("G4", g4)

    def g5():
        # C7 : 40 opérations, 30 % de gagnantes à +5 000 €, 70 % de perdantes à −500 € ; point mort 50 %.
        # pas = 5 jours : 200 jours, au moins 5 blocs de 28 jours pour le p du gain (A-782, `BLOCS_MINIMUM`)
        rares, s5 = ops_synthetiques(([5000] * 3 + [-500] * 7) * 4, pas=5)
        hz = [hasard(sum(o["net"] for o in rares), 2000)]
        m5 = len(s5) // 2      # les époques suivent la période de ces opérations (deux moitiés)
        base5 = dict(ops=rares, point_mort_pct=50.0, hasard=hz,
                     epoques_declarees=_case, types_des_seances_d_examen=_types(s5),
                     annees_d_examen="%s..%s" % (s5[0], s5[-1]), seances_d_examen=s5,
                     # lot J : le contrôle 3 du jour même suit la période de ces opérations
                     ou_la_version_joue={"quand_jouer": "toujours", "jour_meme": True,
                                         "types_du_jour_meme": {s: "HAUSSE_CALME" for s in s5}})
        r = g_base(**base5)
        # (lot GRILLE, 28-11-2026 : R-505 v2, A-1084 : le taux face au point mort est AFFICHÉ, il ne décide pas)
        ok("G5 C7 : taux sous le point mort → BLOQUE affiché, la stratégie reste Validée",
           r["verdict"] == VALIDEE and r["controles"]["taux_face_au_point_mort"]["etat"] == "BLOQUE"
           and r["controles"]["taux_face_au_point_mort"]["role"] == "AFFICHAGE",
           "%s / %s" % (r["verdict"], r["premier_controle_bloquant"]))
        r = g_base(table=table(c7="affichage"), **base5)
        ok("G5b C7 en affichage (la table change, le code non) : Validée", r["verdict"] == VALIDEE,
           "%s / %s / %s" % (r["verdict"], r["motif"], r["premier_controle_bloquant"]))
        t = J.table_de_la_loi(TABLE_SYNTHETIQUE.format(c7="condition", emb="30").replace(
            "  | taux_face_au_point_mort | condition | ancien C7 | épreuve |\n", ""))
        r = g_base(table=t)
        ok("G5c ligne de C7 absente de la table : le rôle vient de la loi v2 (AFFICHAGE), Validée",
           r["verdict"] == VALIDEE and r["controles"]["taux_face_au_point_mort"]["role"] == "AFFICHAGE", r["motif"])
    essai("G5", g5)

    def g6():
        r = g_base(k=10)
        ok("G6 seuil « 0,05 ÷ k » avec k = 10 : seuil de preuve 0,005",
           abs(r["seuil_de_preuve"] - 0.005) < 1e-15, "%r" % r["seuil_de_preuve"])
        r = g_base(k="INCONNU")
        # depuis A-782 le minimum d'observations (④) se calcule au seuil de preuve : sans k, ④ ET ⑤ sont INCONNUS
        ok("G6b k INCONNU : observations et gain INCONNUS, pas de validation",
           r["motif"] == "MESURE MANQUANTE observations_independantes"
           and r["controles"]["gain_bat_zero"]["etat"] == "INCONNU", r["motif"])
        # 6 opérations, 2 perdantes (q = 1/3, A-782) : minimum = ln(0,05) ÷ ln(2/3) = 7,39 → 8
        peu, _s = ops_synthetiques([900, 900, -300] * 2)
        r = g_base(ops=peu, hasard=[hasard(sum(o["net"] for o in peu), 2000)])
        ok("G6c 6 observations sous le minimum calculé de 8 (A-782) : TROP PETIT",
           r["motif"] == "TROP PETIT" and r["controles"]["observations_independantes"]["seuil"] == 8, r["motif"])
    essai("G6", g6)

    def g7():
        r = g_base(cas="2", mesures_externes=tout_passe)
        ok("G7 cas 2 sans mesure de surapprentissage : INCONNU, pas de validation",
           r["motif"] == "MESURE MANQUANTE surapprentissage", r["motif"])
        r = g_base(cas="1")
        ok("G7b cas 1 : le surapprentissage est SANS_OBJET",
           r["controles"]["surapprentissage"]["etat"] == "SANS_OBJET")
        r = g_base(mesures_externes={**tout_passe, "voisins": {"n_voisins": 26, "n_voisins_gagnants": 25, "ecart_pct": 10.0}})
        # cas 1 : inchangé (le retrait des voisins, A-1066, ne vaut qu'en cas 2 — RETIRES_EN_CAS_2, lot I1FIX3)
        ok("G7c drapeau des voisins levé (25 gagnants sur 26) : DRAPEAU", r["motif"] == "DRAPEAU", r["motif"])
        r = g_base(mesures_externes={**tout_passe, "kelly": {"kelly": 0.01, "gain_moyen_net_eur": 500.0}})
        ok("G7d Kelly 0,01 sous 0,05 : KELLY", r["motif"] == "KELLY", r["motif"])
        r = g_base(mesures_externes={c: v for c, v in tout_passe.items() if c != "gain_un_jeton"})
        # (lot GRILLE, 28-11-2026 : R-505 v2, A-1092, A-1114 : le jeu en un jeton est de l'étape 6, hors du verdict)
        ok("G7e gain en un jeton non mesuré : SANS_OBJET affiché, Validée",
           r["verdict"] == VALIDEE and r["controles"]["gain_un_jeton"]["etat"] == "SANS_OBJET",
           r["motif"])
    essai("G7", g7)

    def g8():
        # C8 : borne basse du gain sous zéro (gains très dispersés, moyenne faible), C7 en affichage pour l'isoler
        dispersees, _s = ops_synthetiques([20000, -19000] * 30)
        r = g_base(ops=dispersees, table=table(c7="affichage"), point_mort_pct=10.0,
                   hasard=[hasard(sum(o["net"] for o in dispersees), 2000)])
        ok("G8 C8 : borne basse du gain moyen sous zéro → pas de validation",
           r["verdict"] != VALIDEE and r["controles"]["borne_basse_du_gain"]["etat"] == "BLOQUE",
           "%s / %s" % (r["verdict"], r["controles"]["borne_basse_du_gain"]))
    essai("G8", g8)

    def g9():
        A = COMMUN.HORIZON_AUCUNE
        e, _r = J.embargo_de_la_strategie(A, bonnes, seances, table(emb="35"))
        ok("G9 embargo « aucune », table = 35 : 35 séances", e == 35, repr(e))
        longues = [dict(o) for o in bonnes]
        longues[5]["date_sortie"] = seances[5 * 3 + 40]
        e, _r = J.embargo_de_la_strategie(A, longues, seances, table())
        ok("G9b « plus longue détention, au moins 21 » : la détention de 40 séances l'emporte", e == 40, repr(e))
        e, _r = J.embargo_de_la_strategie(A, bonnes, seances, table())
        ok("G9c détentions d'une séance : le plancher écrit, 21, l'emporte", e == 21, repr(e))
        e, r = J.embargo_de_la_strategie(20, bonnes, seances, table())
        ok("G9d horizon entier : aucun embargo imposé (la coupure garde sa règle)", e is None and r == "")
        t = J.table_de_la_loi(TABLE_SYNTHETIQUE.format(c7="condition", emb="30").replace(
            "  | embargo_sans_duree | 30 | embargo | épreuve |\n", ""))
        e, r = J.embargo_de_la_strategie(A, bonnes, seances, t)
        ok("G9e ligne absente : pas d'embargo, la raison le dit", e is None and "absente" in r, r)
        # le contrat du lot 0 : « aucune » sans embargo explicite fait tomber la coupure et les fenêtres
        # la coupure reçoit sa frontière (exigée depuis le 12-11-2026, mission TRI : la frontière est une donnée établie
        # une fois, lue partout et jamais recalculée, R-708 ; décision du superviseur du tri, tour 3 ; réparation G9 du
        # 13-11-2026, superviseur R-759) : le refus attendu en G9f reste CELUI DE L'HORIZON « aucune », et G9g compare
        # les deux membres sur la MÊME frontière
        for nom, f in (("coupure", lambda **k: J.coupure_70_30(bonnes, seances,
                                                             frontiere=J.frontiere_de_la_fiche({}, seances, None), **k)),
                       ("fenetres", lambda **k: J.fenetres_glissantes(bonnes, seances, n=3, **k))):
            if nom == "coupure":
                # DEPUIS LE 28-11-2026 (A-1106, lot L1CORR2) la coupure coupe « aucune » par la PURGE, embargo publié de
                # 21 séances : elle ne refuse plus ; les fenêtres glissantes, non visées, refusent toujours
                rc = f(horizon=A)
                ok("G9f coupure : « aucune » sans embargo est coupée par la purge (embargo 21, A-1106)",
                   rc.get("embargo_seances") == 21 and "n_purgees" in rc, rc.get("embargo_seances"))
            else:
                # DEPUIS LE 02-12-2026 (lot A645, décision de Jean-Luc du 02-12-2026 à 13h20 : « aucune » est un
                # réglage voulu) les fenêtres coupent « aucune » comme la coupure : purge, embargo publié de 21 séances
                rf = f(horizon=A)
                ok("G9f fenetres : « aucune » sans embargo est coupée par la purge (embargo 21, lot A645)",
                   rf.get("embargo_seances") == 21 and "n_purgees" in rf, rf.get("embargo_seances"))
            cle = "embargo_seances" if nom == "coupure" else "embargo"
            a, b = f(horizon=A, **{cle: 25}), f(horizon=20, **{cle: 25})
            if nom == "coupure":
                ok("G9g %s : « aucune » avec embargo 25 = horizon 20 avec embargo 25" % nom, a == b)
            else:
                # la purge retire des fenêtres de « aucune » exactement ses purgées, rien d'autre
                ok("G9g fenetres : « aucune » avec embargo 25 = horizon 20 avec embargo 25, moins ses purgées",
                   sum(x["n"] for x in b["fenetres"]) - sum(x["n"] for x in a["fenetres"]) == a["n_purgees"]
                   and a["embargo_seances"] == b["embargo_seances"] == 25,
                   (sum(x["n"] for x in a["fenetres"]), sum(x["n"] for x in b["fenetres"]), a.get("n_purgees")))
    essai("G9", g9)

    def g10():
        try:
            J.table_de_la_loi(TABLE_SYNTHETIQUE.format(c7="condition", emb="30") .replace(
                "  | kelly_minimum | 0,05 | filet | épreuve |\n",
                "  | kelly_minimum | 0,05 | filet | épreuve |\n  | kelly_minimum | 0,10 | filet | épreuve |\n"))
            ok("G10 une clé écrite deux fois est refusée", False, "acceptée")
        except ValueError:
            ok("G10 une clé écrite deux fois est refusée", True)
        try:
            J.table_de_la_loi("rien ici")
            ok("G10b titre absent : refus", False)
        except ValueError:
            ok("G10b titre absent : refus", True)
    essai("G10", g10)

    def g10c():
        # le DOMAINE, là où la strictesse ne suffit pas : 0 est « plus strict » que toute référence « <= », mais n'est pas
        # une probabilité ; « 0,05 ÷ k » avec k = 0 non plus
        t0 = lambda cle: J.table_de_la_loi(TABLE_SYNTHETIQUE.format(c7="condition", emb="30").replace(
            "| %s | 0,05 |" % cle, "| %s | 0 |" % cle))
        ok("G10c domaine : refutation_borne_haute « 0 » refusée (pas une probabilité)",
           J.seuil_de_la_loi(t0("refutation_borne_haute"), "refutation_borne_haute")[0] is None)
        t1 = J.table_de_la_loi(TABLE_SYNTHETIQUE.format(c7="condition", emb="30").replace(
            "| seuil_de_preuve | 0,05 ÷ k |", "| seuil_de_preuve | 0 |"))
        ok("G10d domaine : seuil_de_preuve « 0 » refusé", J.seuil_de_la_loi(t1, "seuil_de_preuve", 1)[0] is None)
    essai("G10c", g10c)

    # ── G11 à G13 : CAS GÉNÉRÉS DEPUIS LE CONTRAT (superviseur R-759, point 3) ──
    import copy, math
    NAN = float("nan")
    reference = g_base()

    def g11():
        # niveau du verdict : chaque clé de CONTROLES_DU_VERDICT, isolément, mise hors de l'état qui autorise
        base = copy.deepcopy(reference["controles"])
        ok("G11-0 la référence passe l'inclusion", J.verdict_par_inclusion(base, C.CONTROLES_DU_VERDICT, "1") == "")
        n_cas = n_bons = 0
        for cle in C.CONTROLES_DU_VERDICT:
            role = base[cle]["role"]
            pert = [("etat", "INCONNU"), ("etat", "ROUGE"), ("etat", "passe"), ("etat", NAN), ("etat", None),
                    ("role", "affichage"), ("role", None), ("absente", None), ("pas_un_dict", None)]
            pert += [("etat", "BLOQUE")] if role == "CONDITION" else []
            # lot GRILLE (28-11-2026) : SANS_OBJET est admis pour HORS_DU_VERDICT (A-1068, A-1092, A-1114) ; éprouvé en G11c
            pert += [("etat", "SANS_OBJET")] if cle not in J.SANS_OBJET_EN_CAS_1 and cle not in J.HORS_DU_VERDICT else []
            for champ, v in pert:
                x = copy.deepcopy(base)
                if champ == "absente":
                    del x[cle]
                elif champ == "pas_un_dict":
                    x[cle] = "PASSE"
                else:
                    x[cle][champ] = v
                n_cas += 1
                n_bons += J.verdict_par_inclusion(x, C.CONTROLES_DU_VERDICT, "1") == cle
        ok("G11 %d perturbations isolées de la référence (16 clés × état/rôle hors contrat, BLOQUE, INCONNU, NaN, "
           "SANS_OBJET hors ⑧) : chacune nomme sa clé, jamais « Validée »" % n_cas, n_bons == n_cas,
           "%d / %d" % (n_bons, n_cas))
        x = copy.deepcopy(base)
        for cle in J.SANS_OBJET_EN_CAS_1:
            x[cle]["etat"] = "SANS_OBJET"
        y = copy.deepcopy(base)
        for cle in J.HORS_DU_VERDICT:
            y[cle]["etat"] = "SANS_OBJET"
        z = copy.deepcopy(y)
        for cle in J.HORS_DU_VERDICT:
            z[cle]["role"] = "CONDITION"
        ok("G11c HORS_DU_VERDICT en SANS_OBJET : admis en AFFICHAGE, refusé en CONDITION (lot GRILLE)",
           J.verdict_par_inclusion(y, C.CONTROLES_DU_VERDICT, "1") == "",
           J.verdict_par_inclusion(y, C.CONTROLES_DU_VERDICT, "1"))
        ok("G11d HORS_DU_VERDICT en SANS_OBJET et en CONDITION : refusé",
           J.verdict_par_inclusion(z, C.CONTROLES_DU_VERDICT, "1") in J.HORS_DU_VERDICT)
        ok("G11b ⑧ SANS_OBJET : admis en cas 1, refusé en cas 2",
           J.verdict_par_inclusion(x, C.CONTROLES_DU_VERDICT, "1") == ""
           and J.verdict_par_inclusion(x, C.CONTROLES_DU_VERDICT, "2") == "surapprentissage")
    essai("G11", g11)

    def g12():
        # niveau des ENTRÉES : chaque canal, isolément, BLOQUE / INCONNU / hors contrat / NaN → jamais « Validée » ;
        # puis CHAQUE CHAMP de chaque mesure retiré un par un, puis mal typé (superviseur, N-A)
        ext = lambda cle, v: {**tout_passe, cle: v} if v is not None else {c: w for c, w in tout_passe.items() if c != cle}
        ops_nan = [dict(o) for o in bonnes]; ops_nan[3]["net"] = ops_nan[3]["net_glissement_paye"] = NAN
        # N22 du superviseur de la réunion 3 : ci-dessus, c'est la CONVERSION stricte qui refuse le NaN ; la garde
        # d'entrée de la grille (`_garde_d_entree`, « liste d'opérations au gain fini ») n'est plus atteinte. Une
        # opération DÉJÀ convertie (case `net_frais_et_taxe` présente) traverse la conversion telle quelle
        # (idempotence) : avec `net` NaN, seule la garde l'arrête — c'est elle que ce cas prouve.
        ops_nan_convertie = [dict(o) for o in bonnes]
        ops_nan_convertie[3] = dict(ops_nan_convertie[3], net=NAN, net_glissement_paye=NAN, net_frais_et_taxe=100.0)
        peu, _s = ops_synthetiques([900, 900, -300] * 2)   # minimum calculé 8 > 6 (A-782)
        h_nan = hasard(net_bon, 2000); h_nan["a_meteo_egale"]["p"] = NAN
        t_c7 = lambda v: J.table_de_la_loi(TABLE_SYNTHETIQUE.format(c7=v, emb="30"))
        t_val = lambda cle, v: J.table_de_la_loi("\n".join(
            l if not l.strip().startswith("| %s |" % cle) else "  | %s | %s | x | x |" % (cle, v)
            for l in TABLE_SYNTHETIQUE.format(c7="condition", emb="30").split("\n")))
        cas2 = lambda cle, v: dict(cas="2", mesures_externes={**tout_passe, **mesures_cas2,
                                                             **({cle: v} if v is not None else {})})
        cas2_sans = lambda cle: dict(cas="2", mesures_externes={c: v for c, v in {**tout_passe, **mesures_cas2}.items()
                                                               if c != cle})
        perturbations = {
            "declaration BLOQUE": dict(declaration_manquants=["lignee"]),
            "declaration INCONNU": dict(declaration_manquants=None),
            "declaration hors contrat": dict(declaration_manquants=""),
            "declaration NaN": dict(declaration_manquants=[NAN]),
            "annees BLOQUE": dict(seances_hors_examen=3),
            "annees INCONNU": dict(seances_hors_examen=None),
            "annees texte": dict(seances_hors_examen="0"),
            "annees négatif": dict(seances_hors_examen=-5),
            "annees booléen": dict(seances_hors_examen=False),
            "annees NaN": dict(seances_hors_examen=NAN),
            "regard BLOQUE": dict(regards_anterieurs=["0123456789abcdef"]),
            "regard INCONNU": dict(regards_anterieurs=None),
            "regard hors contrat 'False'": dict(regards_anterieurs="False"),
            "regard booléen": dict(regards_anterieurs=False),
            "regard NaN": dict(regards_anterieurs=[NAN]),
            "observations BLOQUE (6 sous le minimum calculé de 8)": dict(ops=peu, hasard=[hasard(sum(o["net"] for o in peu), 2000)]),
            "ops INCONNU": dict(ops=None),
            "ops hors contrat": dict(ops="x"),
            "ops NaN": dict(ops=ops_nan),
            "ops NaN déjà convertie (garde d'entrée, N22)": dict(ops=ops_nan_convertie),
            "gain BLOQUE (k énorme)": dict(k=10 ** 9),
            "k INCONNU": dict(k=None),
            "k booléen": dict(k=True),
            "k NaN": dict(k=NAN),
            "hasard BLOQUE": dict(hasard=[hasard(net_bon, 2000, au_dessus=200)]),
            "hasard INCONNU": dict(hasard=None),
            "hasard dict seul": dict(hasard=hasard(net_bon, 2000)),
            "hasard NaN": dict(hasard=[h_nan]),
            "hasard tout NaN (NaN >= x vaut faux : p minimal)": dict(hasard=[{"n_tirages": 2000,
                                                                              "gains_des_tirages": [NAN] * 2000}]),
            "hasard un mode illisible": dict(hasard=[hasard(net_bon, 2000), {"motif": "x"}]),
            "hasard liste vide": dict(hasard=[]),
            "epoques déclarées absentes": dict(epoques_declarees=None),
            "epoques déclarées vides": dict(epoques_declarees=""),
            "epoques déclarées illisibles": dict(epoques_declarees="2030-01-01 à 2030-06-30"),
            "epoques avec un trou": dict(epoques_declarees="%s..%s ; %s..%s" % (seances[0], seances[_m - 2],
                                                                             seances[_m], seances[-1])),
            "epoques qui débordent": dict(epoques_declarees="%s..%s ; %s..%s" % (seances[0], seances[_m - 1],
                                                                              seances[_m], "2099-12-31")),
            "epoques en dictionnaire (un état venu de l'appelant)": dict(epoques_declarees={"etat": "PASSE"}),
            "types de marché absents (A-1197)": dict(types_des_seances_d_examen=None),
            "types de marché avec une séance sans type (A-1197)": dict(
                types_des_seances_d_examen={s: x for s, x in _types(seances).items() if s != seances[3]}),
            "annees d'examen absentes": dict(annees_d_examen=None),
            "annees d'examen illisibles": dict(annees_d_examen="toujours"),
            "seances absentes": dict(seances_d_examen=None),
            "seances vides": dict(seances_d_examen=[]),
            "seances mal typées": dict(seances_d_examen=[1, 2, 3]),
            "seances illisibles": dict(seances_d_examen=["hier"] + seances[1:]),
            "epoques : une époque perdante (gains de la 1re moitié retournés)": dict(
                ops=[_net(o, -abs(o["net"]) - 100) if o["date_entree"] < seances[_m] else o for o in bonnes]),
            "kelly BLOQUE": dict(mesures_externes=ext("kelly", {"kelly": 0.01, "gain_moyen_net_eur": 1.0})),
            "kelly INCONNU": dict(mesures_externes=ext("kelly", None)),
            "kelly texte": dict(mesures_externes=ext("kelly", {"kelly": "0.2", "gain_moyen_net_eur": 1.0})),
            "kelly NaN": dict(mesures_externes=ext("kelly", {"kelly": NAN, "gain_moyen_net_eur": 1.0})),
            "kelly état PASSE vide (N-A)": dict(mesures_externes=ext("kelly", {"etat": "PASSE"})),
            "voisins BLOQUE": dict(mesures_externes=ext("voisins", {"n_voisins": 26, "n_voisins_gagnants": 25, "ecart_pct": 10.0})),
            "voisins trop peu (10 sur 10)": dict(mesures_externes=ext("voisins", {"n_voisins": 10, "n_voisins_gagnants": 10,
                                                                                 "ecart_pct": 10.0})),
            "voisins mesurés à ±5 % (la table dit ±10 %)": dict(mesures_externes=ext(
                "voisins", {"n_voisins": 26, "n_voisins_gagnants": 26, "ecart_pct": 5.0})),
            "D4 table « 1 voisin à ±10 % », 1 sur 1": dict(table=t_val("voisins", "1 voisins à ±10 %, tous gagnants"),
                                                       mesures_externes=ext("voisins", {"n_voisins": 1,
                                                                                        "n_voisins_gagnants": 1,
                                                                                        "ecart_pct": 10.0})),
            "D4 table « 26 voisins à ±1 % », mesurés à ±1 %": dict(
                table=t_val("voisins", "26 voisins à ±1 %, tous gagnants"),
                mesures_externes=ext("voisins", {"n_voisins": 26, "n_voisins_gagnants": 26, "ecart_pct": 1.0})),
            "frais mesurés × 1 (la table dit × 2)": dict(mesures_externes=ext(
                "frais_doubles", {"gain_moyen_frais_doubles_eur": 300.0, "multiplicateur_des_frais": 1.0})),
            "table « frais × 1 », mesurés × 1": dict(table=t_val("frais_doubles", "courtage et taxe × 1, gain > 0"),
                                                    mesures_externes=ext("frais_doubles", {
                                                        "gain_moyen_frais_doubles_eur": 300.0,
                                                        "multiplicateur_des_frais": 1.0})),
            "ligne frais_doubles illisible": dict(table=t_val("frais_doubles", "doublés")),
            "voisins INCONNU": dict(mesures_externes=ext("voisins", None)),
            "voisins état PASSE vide (N-A)": dict(mesures_externes=ext("voisins", {"etat": "PASSE"})),
            "frais doublés BLOQUE": dict(mesures_externes=ext("frais_doubles", {"gain_moyen_frais_doubles_eur": -1.0,
                                                                                "multiplicateur_des_frais": 2.0})),
            "frais doublés INCONNU": dict(mesures_externes=ext("frais_doubles", None)),
            "frais doublés NaN": dict(mesures_externes=ext("frais_doubles", {"gain_moyen_frais_doubles_eur": NAN,
                                                                             "multiplicateur_des_frais": 2.0})),
            "frais doublés état PASSE vide (N-A)": dict(mesures_externes=ext("frais_doubles", {"etat": "PASSE"})),
            "gain un jeton INCONNU": dict(mesures_externes=ext("gain_un_jeton", None)),
            "creux un jeton INCONNU": dict(mesures_externes=ext("creux_un_jeton", None)),
            "creux un jeton état PASSE vide (N-A)": dict(mesures_externes=ext("creux_un_jeton", {"etat": "PASSE"})),
            "cas ' 1'": dict(cas=" 1"), "cas INCONNU": dict(cas=None), "cas entier": dict(cas=1),
            "point mort BLOQUE (99)": dict(point_mort_pct=99.0),
            "point mort INCONNU": dict(point_mort_pct=None),
            "point mort texte": dict(point_mort_pct="40"),
            "point mort NaN": dict(point_mort_pct=NAN),
            "point mort négatif": dict(point_mort_pct=-1.0),
            "rôle de C7 illisible, C7 BLOQUE": dict(table=t_c7("conditionnel à Q-G3 : affichage en attendant"),
                                                    point_mort_pct=99.0),
            # « rôle de C7 « Condition (n°352) » » RETIRÉ le 28-11-2026 (lot GRILLE) : le rôle de C7 n'est plus lu à la
            # table, la loi v2 le donne (AFFICHAGE, A-1084) — une case illisible ne peut plus rien changer.
            "N-D seuil de preuve « 5 ÷ k », k = 69 (0,072 : une probabilité, mais moins stricte)":
                dict(table=t_val("seuil_de_preuve", "5 ÷ k"), k=69, hasard=[hasard(net_bon, 20000)]),
            "N-D seuil de preuve « 1 »": dict(table=t_val("seuil_de_preuve", "1")),
            "N-D seuil du hasard « 1 »": dict(table=t_val("seuil_du_hasard", "1")),
            "seuil du hasard 0,00135 (n°352, retiré) écrit à la table, k = 69 (décision n°42 : 0,05 ÷ 69 = 0,000725)":
                dict(table=t_val("seuil_du_hasard", "0,00135"), k=69, hasard=[hasard(net_bon, 20000)]),
            "N-D kelly_minimum 0,01 (sous 0,05)": dict(table=t_val("kelly_minimum", "0,01")),
            # « N-D plancher 29 » RETIRÉ le 14-11-2026 : la ligne plancher_observations n'est plus lue (A-782)
            "N-D surapprentissage_maximum 0,5 (cas 2)": dict(table=t_val("surapprentissage_maximum", "0,5"),
                                                            **cas2("surapprentissage", None)),
            "seuil du hasard illisible (0,05 / k)": dict(table=t_val("seuil_du_hasard", "0,05 / k")),
            "voisins illisible à la table": dict(table=t_val("voisins", "beaucoup de voisins")),
        }
        for cle in ("surapprentissage", "sharpe_degonfle"):
            perturbations["cas 2, " + cle + " absent"] = cas2_sans(cle)
            perturbations["cas 2, " + cle + " état PASSE vide (N-A)"] = cas2(cle, {"etat": "PASSE"})
        perturbations["cas 2, surapprentissage BLOQUE (0,40)"] = cas2("surapprentissage", {"pbo": 0.40, "nombre_d_essais": 5})
        perturbations["cas 2, Sharpe dégonflé BLOQUE (0,90)"] = cas2("sharpe_degonfle", {"sharpe_degonfle": 0.90, "nombre_d_essais": 5, "versions_couvertes": 5})
        perturbations["cas 2, nombre d'essais 0"] = cas2("surapprentissage", {"pbo": 0.1, "nombre_d_essais": 0})
        perturbations["cas 2, pbo négatif (−0,01)"] = cas2("surapprentissage", {"pbo": -0.01, "nombre_d_essais": 5})
        perturbations["cas 2, Sharpe dégonflé au-dessus de 1"] = cas2("sharpe_degonfle", {"sharpe_degonfle": 1.01,
                                                                                         "nombre_d_essais": 5, "versions_couvertes": 5})
        for cle in ("surapprentissage", "sharpe_degonfle"):
            # D2 : k = 69, une correction qui compte 1 essai
            # lot SHARPE (A-1152) : pour le Sharpe dégonflé, ce sont les versions couvertes qui sont confrontées à k
            kw = cas2(cle, dict(mesures_cas2[cle], **{J.ESSAIS_CONFRONTES_A_K[cle]: 1}))
            kw["mesures_externes"] = {c: (dict(v, **{J.ESSAIS_CONFRONTES_A_K[c]: 69}) if c in mesures_cas2 and c != cle
                                          else v)
                                      for c, v in kw["mesures_externes"].items()}
            perturbations["D2 cas 2, k = 69, %s compté sur 1 essai" % cle] = dict(kw, k=69,
                                                                                hasard=[hasard(net_bon, 20000)])
        # CHAQUE CHAMP DE CHAQUE MESURE, retiré puis mal typé (champs lus au contrat ou à la proposition de B)
        mesures = {**tout_passe, **mesures_cas2}
        for cle, m in mesures.items():
            base_kw = cas2(cle, None) if cle in mesures_cas2 else {}
            for champ in list(m):
                sans = {c: v for c, v in m.items() if c != champ}
                faux = dict(m, **{champ: "x"})
                for nom, v in (("retiré", sans), ("mal typé", faux), ("NaN", dict(m, **{champ: NAN}))):
                    kw = dict(base_kw) if base_kw else {}
                    kw["mesures_externes"] = {**(kw.get("mesures_externes") or tout_passe), cle: v}
                    perturbations["%s.%s %s" % (cle, champ, nom)] = kw
        temoin = g_base(**cas2("surapprentissage", None))
        ok("G12-0 témoin : en cas 2, toutes les MESURES fournies, la référence est Validée", temoin["verdict"] == VALIDEE,
           "%s / %s" % (temoin["verdict"], temoin["motif"]))
        r = g_base(mesures_externes={c: {"etat": "PASSE"} for c in tout_passe})
        ok("G12-0b témoin INVERSÉ (N-A) : des états « PASSE » sans mesure ne valident JAMAIS",
           r["verdict"] != VALIDEE, "%s / %s" % (r["verdict"], r["motif"]))
        tombes, affichees = [], []
        # lot GRILLE (28-11-2026) : une perturbation qui ne touche qu'un AFFICHAGE de R-505 v2 (voisins, C7, C8, A-1066,
        # A-1084, A-1085) ou un contrôle HORS_DU_VERDICT (frais doublés A-1068 ; un jeton A-1092, A-1114) ne retient
        # plus le verdict : elle est rangée à part quand un affichage a changé d'état par rapport au témoin et qu'aucune
        # CONDITION n'a changé ; une CONDITION qui passe à tort fait toujours « tomber ».
        ref_c = g_base()["controles"]
        for nom, kw in perturbations.items():
            try:
                r = g_base(**kw)
                if r["verdict"] == VALIDEE:
                    chg = {c for c in r["controles"] if r["controles"][c]["etat"] != ref_c[c]["etat"]}
                    if chg and all(r["controles"][c]["role"] == "AFFICHAGE" for c in chg):
                        affichees.append(nom)
                    else:
                        tombes.append(nom)
            except Exception as ex:
                tombes.append("%s (%s: %s)" % (nom, type(ex).__name__, str(ex)[:60]))
        ok("G12 %d entrées perturbées une à une (BLOQUE / INCONNU / hors contrat / NaN / champ retiré ou mal typé / "
           "seuil moins strict) : aucune « Validée », aucune erreur" % len(perturbations), not tombes,
           "; ".join(tombes)[:400])
        ok("G12b perturbations d'un AFFICHAGE seul : Validée par la loi v2 (lot GRILLE) — %d" % len(affichees),
           len(affichees) > 0 and all(any(m in n for m in ("voisins", "frais", "jeton", "point mort", "C7", "C8",
                                                            "borne", "taux"))
                                      for n in affichees), "; ".join(affichees)[:400])
    essai("G12", g12)

    def g13():
        # le rôle vient de la loi ou de la table, jamais de l'appelant
        r = g_base(mesures_externes={c: dict(v, role="AFFICHAGE", etat="BLOQUE") for c, v in tout_passe.items()})
        ok("G13 un rôle ou un état écrit par l'appelant est ignoré (mesures ; les époques n'en reçoivent plus)",
           r["controles"]["epoques"]["role"] == "CONDITION" and r["controles"]["voisins"]["role"] == "CONDITION"
           and r["verdict"] == VALIDEE, r["verdict"])
        for cle in J.ROLE_LU_A_LA_TABLE:
            for valeur, attendu in (("condition", "CONDITION"), ("affichage", "AFFICHAGE")):
                lignes = TABLE_SYNTHETIQUE.format(c7="condition", emb="30").split("\n")
                lignes = [l if not l.strip().startswith("| %s |" % cle) else "  | %s | %s | x | x |" % (cle, valeur)
                          for l in lignes]
                r = g_base(table=J.table_de_la_loi("\n".join(lignes)))
                ok("G13 %s : la table dit « %s », la grille rend %s" % (cle, valeur, attendu),
                   r["controles"][cle]["role"] == attendu, r["controles"][cle]["role"])
    essai("G13", g13)

    def g19():
        # L4-3 (Cowork, lot L4 ; lot I1FIX3, 29-11-2026) — la loi v2 retire les drapeaux « voisins » (A-1066 : carte
        # AFFICHÉE, sans seuil couperet) et « frais doublés » (A-1068 : abandonné, remplacé par le glissement). En cas 2,
        # une stratégie qui passe tout le reste est Validée même si ses voisins ne gagnent pas tous (25 sur 26) et si les
        # frais doublés ne sont pas mesurés ; les deux contrôles sont AFFICHÉS (SANS_OBJET), la mesure reçue gardée.
        ext = {**tout_passe, **mesures_cas2, "voisins": {"n_voisins": 26, "n_voisins_gagnants": 25, "ecart_pct": 10.0}}
        del ext["frais_doubles"]
        r = g_base(cas="2", mesures_externes=ext)
        cv, cf = r["controles"]["voisins"], r["controles"]["frais_doubles"]
        ok("G19 L4-3 : en cas 2, voisins 25/26 et frais doublés absents → Validée ; les deux SANS_OBJET en AFFICHAGE",
           r["verdict"] == VALIDEE and (cv["etat"], cv["role"]) == ("SANS_OBJET", "AFFICHAGE")
           and (cf["etat"], cf["role"]) == ("SANS_OBJET", "AFFICHAGE") and "BLOQUE" in cv["raison"]
           and "A-1066" in cv["raison"], (r["verdict"], r["motif"], cv["etat"], cv["role"], cv["raison"][:70]))
        r1 = g_base(cas="1", mesures_externes={**tout_passe, "voisins": ext["voisins"]})
        ok("G19b en cas 1, inchangé : voisins 25/26 → DRAPEAU", r1["motif"] == "DRAPEAU", (r1["verdict"], r1["motif"]))
    essai("G19", g19)

    def g14():
        # LES FRONTIÈRES, générées : pour chaque comparaison de la grille, juste sous / sur / juste au-dessus du seuil.
        # La table des comparaisons couvre chaque CONDITION du contrat qui compare un nombre à un seuil ; la couverture
        # se vérifie depuis CONTROLES_DU_VERDICT (G14-0).
        eps = 1e-9
        tv = lambda cle, v: J.table_de_la_loi("\n".join(
            l if not l.strip().startswith("| %s |" % cle) else "  | %s | %s | x | x |" % (cle, v)
            for l in TABLE_SYNTHETIQUE.format(c7="condition", emb="30").split("\n")))
        from decimal import Decimal
        nombre = lambda x: format(Decimal(x), "f").replace(".", ",")      # exact : la case relue redonne le même flottant
        etat = lambda r, cle: r["controles"][cle]["etat"]
        # ⑤ (A-782) : le p du bootstrap-t dépend du seuil reçu (sa précision), « p = seuil » n'est donc pas atteignable ;
        # la frontière se vérifie par la PROPRIÉTÉ « PASSE ⟺ p rendu < seuil » sur trois séries de p connus d'avance
        moyen = ops_synthetiques([900] * 20 + [-800] * 20, pas=5)[0]     # p de l'ordre de 0,03 à 0,05 ÷ 1
        _rnd_m = __import__("random").Random(11); _g = [o["net"] for o in moyen]; _rnd_m.shuffle(_g)
        moyen = [_net(o, g) for o, g in zip(moyen, _g)]
        h10 = hasard(net_bon, 20000, au_dessus=10)      # p = 11 / 20001, loin de la borne 1 / tirages (DÉL-D38)
        p_hz = g_base(hasard=[h10])["controles"]["bat_le_hasard"]["valeur"]
        c7 = reference["controles"]["taux_face_au_point_mort"]["valeur"]
        n_obs = reference["controles"]["observations_independantes"]["valeur"]
        bb = reference["controles"]["borne_basse_du_gain"]["valeur"]
        # DEUX ÉPOQUES MAÎTRISÉES : 30 opérations dans la première (séances 0 à 89), 30 dans la seconde
        import random as _rnd

        def deux(g1, g2):
            """Opérations en deux époques. ① RÔLE — maîtriser chaque époque. ② CONTEXTE D'APPEL — G14.
            ③ ENTRÉE — les gains de la 1re et de la 2de époque. ④ CONDITIONS D'ENTRÉE — 30 gains au plus dans la 1re.
            ⑤ SORTIE — UNE valeur : les opérations. [rend: 1] ⑥ TRAITEMENT — mêler chaque liste (graine fixe), une
            opération tous les 3 jours. ⑦ UNITÉ — euros. ⑧ POURQUOI — vérité connue. ⑨ CE QUI CLOCHE — —.
            ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
            g1, g2 = list(g1), list(g2)
            _rnd.Random(3).shuffle(g1); _rnd.Random(4).shuffle(g2)
            o1, _s = ops_synthetiques(g1)
            o2, _s = ops_synthetiques(g2, debut=ep_s[90])
            return o1 + o2
        ep_s = seances
        # A-1197 : deux types de marché, les 90 premières séances et les suivantes
        ep_args = dict(epoques_declarees=_case,
                       types_des_seances_d_examen={s: ("HAUSSE_CALME" if i < 90 else "BAISSE_CALME")
                                                   for i, s in enumerate(ep_s)},
                       annees_d_examen="%s..%s" % (ep_s[0], ep_s[-1]), seances_d_examen=ep_s)
        tiede = [900] * 13 + [-800] * 17          # moyenne −63 € : perdante, pas « à coup sûr » (p ≈ 0,3)
        franche = [900] * 20 + [-300] * 10
        ep_une, ep_zero = deux(tiede, franche), deux(tiede, tiede[:29])
        ep_seule = deux(franche, [900])
        frontieres = {
            # clé : [(libellé, arguments de g_base, état attendu)]
            "gain_bat_zero": [
                ("série franche, seuil 0,05", dict(), "PASSE"),
                ("série tiède, seuil 0,05 : p rendu au-dessus", dict(ops=moyen), "PROPRIETE"),
                ("série tiède, seuil 0,01", dict(ops=moyen, table=tv("seuil_de_preuve", "0,01")), "PROPRIETE"),
                ("série tiède, seuil 0,2 ÷ k refusé (moins strict) → INCONNU",
                 dict(ops=moyen, table=tv("seuil_de_preuve", "0,2")), "INCONNU"),
                ("série au gain moyen nul, seuil 0,05", dict(ops=ops_synthetiques([900, -900] * 20, pas=5)[0]), "BLOQUE"),
            ],
            "bat_le_hasard": [
                ("seuil juste au-dessus de p", dict(table=tv("seuil_du_hasard", nombre(p_hz * 1.0001)), hasard=[h10]), "PASSE"),
                ("seuil = p", dict(table=tv("seuil_du_hasard", nombre(p_hz)), hasard=[h10]), "BLOQUE"),
                ("seuil juste sous p", dict(table=tv("seuil_du_hasard", nombre(p_hz * 0.9999)), hasard=[h10]), "BLOQUE"),
            ],
            "taux_face_au_point_mort": [
                ("point mort = borne − 1", dict(point_mort_pct=c7 - 1), "PASSE"),
                ("point mort = borne", dict(point_mort_pct=c7), "BLOQUE"),
                ("point mort = borne + ε", dict(point_mort_pct=c7 + 1e-6), "BLOQUE"),
            ],
            "borne_basse_du_gain": [
                ("borne basse décalée à +1 €", dict(ops=[_net(o, o["net"] - bb + 1) for o in bonnes]), "PASSE"),
                ("borne basse décalée à 0 €", dict(ops=[_net(o, o["net"] - bb) for o in bonnes]), "BLOQUE"),
                ("borne basse décalée à −1 €", dict(ops=[_net(o, o["net"] - bb - 1) for o in bonnes]), "BLOQUE"),
            ],
            "kelly": [
                ("kelly = minimum + ε", dict(mesures_externes={**tout_passe, "kelly": {"kelly": 0.05 + eps, "gain_moyen_net_eur": 1.0}}), "PASSE"),
                ("kelly = minimum", dict(mesures_externes={**tout_passe, "kelly": {"kelly": 0.05, "gain_moyen_net_eur": 1.0}}), "PASSE"),
                ("kelly = minimum − ε", dict(mesures_externes={**tout_passe, "kelly": {"kelly": 0.05 - eps, "gain_moyen_net_eur": 1.0}}), "BLOQUE"),
            ],
            "frais_doubles": [
                ("gain +ε", dict(mesures_externes={**tout_passe, "frais_doubles": {"gain_moyen_frais_doubles_eur": eps, "multiplicateur_des_frais": 2.0}}), "PASSE"),
                ("gain 0", dict(mesures_externes={**tout_passe, "frais_doubles": {"gain_moyen_frais_doubles_eur": 0.0, "multiplicateur_des_frais": 2.0}}), "BLOQUE"),
                ("gain −ε", dict(mesures_externes={**tout_passe, "frais_doubles": {"gain_moyen_frais_doubles_eur": -eps, "multiplicateur_des_frais": 2.0}}), "BLOQUE"),
            ],
            "voisins": [
                ("26 sur 26", dict(mesures_externes={**tout_passe, "voisins": {"n_voisins": 26, "n_voisins_gagnants": 26, "ecart_pct": 10.0}}), "PASSE"),
                ("25 sur 26", dict(mesures_externes={**tout_passe, "voisins": {"n_voisins": 26, "n_voisins_gagnants": 25, "ecart_pct": 10.0}}), "BLOQUE"),
                ("27 sur 27", dict(mesures_externes={**tout_passe, "voisins": {"n_voisins": 27, "n_voisins_gagnants": 27, "ecart_pct": 10.0}}), "BLOQUE"),
            ],
            "annees_d_examen": [("0 séance hors examen", dict(seances_hors_examen=0), "PASSE"),
                                ("1 séance hors examen", dict(seances_hors_examen=1), "BLOQUE")],
            "surapprentissage": [
                ("pbo = maximum − ε", dict(cas="2", mesures_externes={**tout_passe, **mesures_cas2, "surapprentissage": {"pbo": 0.30 - eps, "nombre_d_essais": 5}}), "PASSE"),
                # lot L3-FIX (relecture V1 du lot L3, D6) : « au-dessus du seuil, la stratégie n'est pas validée » (R-505 v2) ;
                # « greater than 0.05 » (Bailey et al. 2017) — une PBO ÉGALE au maximum PASSE
                ("pbo = maximum", dict(cas="2", mesures_externes={**tout_passe, **mesures_cas2, "surapprentissage": {"pbo": 0.30, "nombre_d_essais": 5}}), "PASSE"),
                ("pbo = maximum + ε", dict(cas="2", mesures_externes={**tout_passe, **mesures_cas2, "surapprentissage": {"pbo": 0.30 + eps, "nombre_d_essais": 5}}), "BLOQUE"),
            ],
            # D3 (M07) : « 1 − 0,95 = 0,050000000000000044 » n'est pas une frontière en flottants ; 0,03125 = 2⁻⁵ et
            # 0,96875 = 1 − 2⁻⁵ sont exacts : 1 − 0,96875 == 0,03125, sans arrondi
            "sharpe_degonfle": [
                ("1 − dsr juste sous le seuil (dsr = nextafter(0,96875, 1))", dict(cas="2", table=tv("sharpe_degonfle_risque_maximum", "0,03125"), mesures_externes={**tout_passe, **mesures_cas2, "sharpe_degonfle": {"sharpe_degonfle": math.nextafter(0.96875, 1.0), "nombre_d_essais": 5, "versions_couvertes": 5}}), "PASSE"),
                ("1 − dsr = seuil exactement (0,03125)", dict(cas="2", table=tv("sharpe_degonfle_risque_maximum", "0,03125"), mesures_externes={**tout_passe, **mesures_cas2, "sharpe_degonfle": {"sharpe_degonfle": 0.96875, "nombre_d_essais": 5, "versions_couvertes": 5}}), "BLOQUE"),
                ("1 − dsr juste au-dessus du seuil", dict(cas="2", table=tv("sharpe_degonfle_risque_maximum", "0,03125"), mesures_externes={**tout_passe, **mesures_cas2, "sharpe_degonfle": {"sharpe_degonfle": math.nextafter(0.96875, 0.0), "nombre_d_essais": 5, "versions_couvertes": 5}}), "BLOQUE"),
                # D2 : nombre d'essais confronté à k (k = 10)
                ("D2 nombre d'essais = k", dict(cas="2", k=10, mesures_externes={**tout_passe, "surapprentissage": {"pbo": 0.1, "nombre_d_essais": 10}, "sharpe_degonfle": {"sharpe_degonfle": 0.999999, "nombre_d_essais": 10, "versions_couvertes": 10}}), "PASSE"),
                ("D2 nombre d'essais = k − 1", dict(cas="2", k=10, mesures_externes={**tout_passe, "surapprentissage": {"pbo": 0.1, "nombre_d_essais": 10}, "sharpe_degonfle": {"sharpe_degonfle": 0.999999, "nombre_d_essais": 9, "versions_couvertes": 9}}), "INCONNU"),
            ],
            "gain_un_jeton": [
                ("gain +ε", dict(mesures_externes={**tout_passe, "gain_un_jeton": {"gain_un_jeton_eur": eps}}), "PASSE"),
                ("gain 0", dict(mesures_externes={**tout_passe, "gain_un_jeton": {"gain_un_jeton_eur": 0.0}}), "BLOQUE"),
                ("gain −ε", dict(mesures_externes={**tout_passe, "gain_un_jeton": {"gain_un_jeton_eur": -eps}}), "BLOQUE"),
            ],
            "creux_un_jeton": [   # aucune limite à la table : mesuré → affiché ; non mesuré → INCONNU
                ("mesuré", dict(), "PASSE"),
                ("non mesuré", dict(mesures_externes={c: v for c, v in tout_passe.items() if c != "creux_un_jeton"}),
                 "SANS_OBJET"),   # lot GRILLE : hors du verdict (étape 6, A-1092, A-1114)
            ],
            "declaration": [("0 champ manquant", dict(declaration_manquants=[]), "PASSE"),
                            ("1 champ manquant", dict(declaration_manquants=["lignee"]), "BLOQUE")],
            "regard_unique": [("0 regard antérieur", dict(regards_anterieurs=[]), "PASSE"),
                              ("1 regard antérieur", dict(regards_anterieurs=["0123456789abcdef"]), "BLOQUE")],
            "epoques": [
                # le minimum (k = 1, deux moitiés : 1) — une gagnante sur deux le fait, zéro ne le fait pas
                ("1 époque gagnante, minimum 1", dict(ops=ep_une, **ep_args), "PASSE"),
                ("0 époque gagnante, minimum 1", dict(ops=ep_zero, **ep_args), "PASSE"),   # A-1096 : affiché (lot GRILLE)
                # un type d'une seule opération : trop peu pour PROUVER une perte → le type passe, affiché (R-505 v2,
                # ⓔ : « à coup sûr » exige la PREUVE d'une perte ; lot essai-m1-juge, A-1197 ; était INCONNU, M11)
                ("un type d'une seule opération", dict(ops=ep_seule, **ep_args), "PASSE"),
            ],
        }
        # LOT J (03-12-2026) : le contrôle 3 du jour même (`types_ou_elle_joue`) — les types se lisent au jour du
        # SIGNAL de chaque opération ; avant ep_s[90] hausse calme, ensuite baisse agitée
        def ou(ops, qj="toujours", sans=()):
            """Le réglage et le découpage du jour même de ces opérations. ① RÔLE — l'entrée du contrôle 3.
            ② CONTEXTE D'APPEL — G14. ③ ENTRÉE — les opérations, le réglage, des dates à retirer du découpage.
            ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : les arguments de g_base. [rend: 1]
            ⑥ TRAITEMENT — un type par date de signal. ⑦ UNITÉ — —. ⑧ POURQUOI — vérité connue. ⑨ CE QUI CLOCHE — —.
            ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
            types = {o["date_signal"]: ("HAUSSE_CALME" if o["date_signal"] < ep_s[90] else "BAISSE_AGITEE")
                     for o in ops if o["date_signal"] not in sans}
            return dict(ops=ops, ou_la_version_joue={"quand_jouer": qj, "jour_meme": True,
                                                     "types_du_jour_meme": types})
        pertes_franches = [-300.0 - 7 * i for i in range(30)]
        tj_perdant, tj_tiede = deux(franche, pertes_franches), deux(franche, tiede)
        tj_rare, tj_aucune = deux(franche, [-5000]), ops_synthetiques(franche)[0]
        frontieres["types_ou_elle_joue"] = [
            ("30 pertes différentes dans la baisse agitée : perdant à coup sûr", ou(tj_perdant), "BLOQUE"),
            ("perdant tiède (p ≈ 0,3) : pas de preuve", ou(tj_tiede), "PASSE"),
            ("une seule perte : trop peu pour prouver (A-1107)", ou(tj_rare), "PASSE"),
            ("aucune opération dans trois types (A-1113)", ou(tj_aucune), "PASSE"),
            ("réglage HAUSSE, un achat en baisse : INCONNU", ou(tj_rare, "HAUSSE"), "INCONNU"),
            ("réglage BAISSE : la hausse n'est pas jugée, mais un achat y tombe : INCONNU", ou(tj_perdant, "BAISSE"),
             "INCONNU"),
            ("jour du signal absent du découpage : INCONNU (A-1118 (b))",
             ou(tj_rare, sans=(tj_rare[-1]["date_signal"],)), "INCONNU"),
        ]
        # ④ (A-782) : minimum = arrondi supérieur de ln(seuil) ÷ ln(1 − q) ; 6 opérations, 3 perdantes, q = 1/2 → minimum = log2(1/seuil)
        six = ops_synthetiques([900, -300] * 3)[0]
        frontieres["observations_independantes"] = [
            ("seuil 0,016 : minimum 6 = n_obs", dict(ops=six, table=tv("seuil_de_preuve", "0,016")), "PASSE"),
            ("seuil 0,015 : minimum 7 = n_obs + 1", dict(ops=six, table=tv("seuil_de_preuve", "0,015")), "BLOQUE"),
            ("seuil 0,05 : minimum 5 < n_obs", dict(ops=six), "PASSE"),
        ]
        # PROPRIÉTÉ, PAS ÉNUMÉRATION (D3) : CHAQUE contrôle du contrat a ses frontières, sans exception nommée
        manque = sorted(set(C.CONTROLES_DU_VERDICT) - set(frontieres))
        ok("G14-0 chaque contrôle de CONTROLES_DU_VERDICT a ses frontières (aucune exclusion)", not manque,
           "sans frontière : %s" % manque)
        # la frontière de « perdante à coup sûr » : p de la 1re époque d'ep_une, mesuré, puis seuil = p, p × 1,0001
        p1 = g_base(ops=ep_une, **ep_args)["controles"]["epoques"]["detail"]["epoques"][0]["p_perdante"]
        # A-1246 (Jean-Luc, 04-12-2026 à 00h13) : un SECOND test, du signe, juge le type au MÊME seuil ; relevé ici à
        # p ≈ 0,3, il bloque l'époque tiède (17 pertes sur 30 contre 27 sur 60 pour la stratégie). G14-p éprouve la
        # frontière du test de STUDENT : « dit » lit dans la raison que Student a bloqué (seul ou avec le signe) —
        # recalage essai-signe du 04-12-2026 ; sans lui, le signe ferait rougir les deux cas « pas à coup sûr ».
        # Depuis A-1255 (Jean-Luc, 04-12-2026 à 20h14) le signe ne bloque plus : seule « bloqué par le test de Student »
        # peut encore paraître ; l'autre mot est gardé (il ne coûte rien et rougirait si le blocage double revenait).
        dit = lambda r: any(m in r["controles"]["epoques"]["raison"]
                            for m in ("bloqué par le test de Student", "bloqué par les deux tests"))
        ok("G14-p p de l'époque tiède mesuré, dans ]0,05 ; 1[ (la référence de strictesse l'admet)", 0.05 < p1 < 1, repr(p1))
        ok("G14-p seuil d'époque = p : Student ne dit pas « perdante à coup sûr » (p < seuil, strictement)",
           not dit(g_base(ops=ep_une, table=tv("epoque_perdante", nombre(p1)), **ep_args)))
        ok("G14-p seuil d'époque = p × 1,0001 : Student dit « perdante à coup sûr »",
           dit(g_base(ops=ep_une, table=tv("epoque_perdante", nombre(p1 * 1.0001)), **ep_args)))
        ok("G14-p seuil d'époque = p × 0,9999 : Student ne dit pas « perdante à coup sûr »",
           not dit(g_base(ops=ep_une, table=tv("epoque_perdante", nombre(p1 * 0.9999)), **ep_args)))
        # UN TYPE AUX OBSERVATIONS NON MESURABLES N'EST JAMAIS ADMIS (03-12-2026, lot essai-m1-porte ; cible de Y10, muet
        # depuis A-1197 : aucun cas ne faisait passer la grille par la branche « mesure manquante » d'un TYPE) — la
        # dernière opération d'ep_une (type BAISSE_CALME, série franche) reçoit une date de sortie illisible : ses
        # observations indépendantes sont INCONNUES, p ne se calcule pas (motif « MESURE MANQUANTE ») ; l'autre type
        # (tiède, p ≈ 0,3) n'est pas perdant à coup sûr. Attendu : le contrôle ⑦ INCONNU, sa raison commence par
        # « MESURE MANQUANTE » et nomme le type ; jamais PASSE (R-734 : un contrôle qui n'a pas pu se mesurer).
        ep_sans_mesure = [dict(o) for o in ep_une]
        ep_sans_mesure[-1]["date_sortie"] = "illisible"
        r_sm = g_base(ops=ep_sans_mesure, **ep_args)["controles"]["epoques"]
        ok("G14-m un type aux observations non mesurables (date de sortie illisible) : contrôle ⑦ INCONNU, "
           "« MESURE MANQUANTE », type nommé, jamais PASSE",
           r_sm["etat"] == "INCONNU" and r_sm["raison"].startswith("MESURE MANQUANTE")
           and "type BAISSE_CALME" in r_sm["raison"], "%s · %s" % (r_sm["etat"], r_sm["raison"][:300]))
        # la frontière de RÉFUTÉE (M03) : la borne haute au niveau p, puis p × 1,0001
        # LOT V : la frontière se lit sur la COURBE DU COMPTE (une séance = une observation), plus sur les opérations
        mauvaises, _s = ops_synthetiques([-900] * 40 + [300] * 20)
        c_m = courbe_de([o["net"] for o in mauvaises])
        p_ref = J.probabilite_epoque_perdante(c_m["rendements"], len(c_m["rendements"]))["p_perdante"]
        ok("G14-r niveau de réfutation = p : pas RÉFUTÉE (p < niveau, strictement)", 0 < p_ref < 0.05
           and g_base(ops=mauvaises, courbe_du_compte=c_m,
                      table=tv("refutation_borne_haute", nombre(p_ref)))["verdict"] != C.MOTS_DU_VERDICT[1],
           repr(p_ref))
        ok("G14-r niveau de réfutation = p × 1,0001 : RÉFUTÉE",
           g_base(ops=mauvaises, courbe_du_compte=c_m,
                  table=tv("refutation_borne_haute", nombre(p_ref * 1.0001)))["verdict"]
           == C.MOTS_DU_VERDICT[1])
        faux = []
        for cle, cas_ in frontieres.items():
            for lib, kw, attendu in cas_:
                r = g_base(**kw)
                if attendu == "PROPRIETE":     # ⑤ : l'état suit le p RENDU, comparé strictement au seuil
                    x = r["controles"][cle]
                    attendu = "PASSE" if x["valeur"] < x["seuil"] else "BLOQUE"
                if etat(r, cle) != attendu:
                    faux.append("%s %s : %s au lieu de %s" % (cle, lib, etat(r, cle), attendu))
        ok("G14 frontières (juste sous / sur / juste au-dessus) de %d comparaisons" % sum(len(v) for v in frontieres.values()),
           not faux, "; ".join(faux)[:500])
    essai("G14", g14)

    def g15():
        # LES CINQ CAS NOMMÉS PAR LE SUPERVISEUR (3e saisine)
        mauvaises, _s = ops_synthetiques([-900] * 40 + [300] * 20)
        # (04-12-2026, essai-y05) G15a reçoit la COURBE DU COMPTE de G3 : depuis le lot V (7ab103bb6, A-1071), sans
        # courbe la voie RÉFUTÉE est fermée d'office (G3c), et G15a ne pouvait plus voir Y05 (MUET, GitHub passage
        # 47251199769). Avec la courbe, sans regard ce cas serait RÉFUTÉE (G3) : seul le regard l'en empêche.
        r = g_base(ops=mauvaises, regards_anterieurs=["0123456789abcdef"],
                   hasard=[hasard(sum(o["net"] for o in mauvaises), 2000, au_dessus=1500)],
                   courbe_du_compte=courbe_de([o["net"] for o in mauvaises]))
        ok("G15a RÉFUTÉE avec un regard antérieur : pas RÉFUTÉE, motif DONNÉES DE CHOIX",
           r["verdict"] == C.MOTS_DU_VERDICT[2] and r["motif"] == "DONNÉES DE CHOIX", "%s / %s" % (r["verdict"], r["motif"]))
        d = tempfile.mkdtemp(prefix="b_g15_")
        poser_le_registre(d)
        poser_la_portee(d, C, "fiche")
        hyp = {"empreinte_des_reglages": "0000000000000004",   # CARNET partie 1 : les réglages par leur empreinte
               "periode": "2030-01-01..2030-12-31", "bareme": "Fortuneo"}
        try:
            T.preenregistrer(d, "AUTRE", dict(hyp, periode="1999-01-04..2000-01-03"))
            vus, raison = T.regards_sur_les_annees(d, "2000-01-03..2023-12-29", "AUTRE")
            ok("G15b une période qui FINIT sur la première séance d'examen est un regard", len(vus or []) == 1, raison)
            T.preenregistrer(d, "AUTRE2", dict(hyp, periode="1998-01-05..2000-01-02"))
            vus2, _r = T.regards_sur_les_annees(d, "2000-01-03..2023-12-29", "AUTRE2")
            ok("G15c une période qui finit LA VEILLE n'en est pas un", vus2 == [])
        finally:
            shutil.rmtree(d)
    essai("G15", g15)

    def g16():
        # D3 (M05, M06) : LA STRICTESSE À SA FRONTIÈRE, générée depuis les deux tables de références — chaque seuil
        # accepté À la référence et du côté strict, refusé du côté laxiste (écart de 0,1 %, ou d'une unité si entier)
        tv = lambda cle, v: J.table_de_la_loi("\n".join(
            l if not l.strip().startswith("| %s |" % cle) else "  | %s | %s | x | x |" % (cle, v)
            for l in TABLE_SYNTHETIQUE.format(c7="condition", emb="30").split("\n")))
        ecrit = lambda x: ("%.12g" % x).replace(".", ",")
        entiers = {"embargo_sans_duree", "voisins_nombre"}
        lecteurs = {
            "voisins_nombre": lambda x: J._voisins_exiges(tv("voisins", "%s voisins à ±10 %%, tous gagnants" % ecrit(x)))[0],
            "voisins_ecart_pct": lambda x: J._voisins_exiges(tv("voisins", "26 voisins à ±%s %%, tous gagnants" % ecrit(x)))[0],
            "frais_multiplicateur": lambda x: J._frais_exiges(tv("frais_doubles", "courtage et taxe × %s, gain > 0"
                                                                  % ecrit(x)))[0],
        }
        faux, n = [], 0
        for refs in (J.REFERENCES_DE_STRICTESSE, J.REFERENCES_DES_DRAPEAUX):
            for cle, (sens, texte, _src) in refs.items():
                r = float(texte.split("÷")[0].strip().replace(",", "."))
                par_k = "÷" in texte
                pas = (1.0, 1.0) if cle in entiers else (r * 0.001, r * 0.001)
                strict = r - pas[0] if sens == "<=" else r + pas[1]
                laxe = r + pas[0] if sens == "<=" else r - pas[1]
                lire = lecteurs.get(cle) or (lambda x, cle=cle, par_k=par_k: J.seuil_de_la_loi(
                    tv(cle, ecrit(x) + (" ÷ k" if par_k else "")), cle, 69)[0])
                for lib, x, accepte in (("= référence", r, True), ("plus strict", strict, True), ("plus laxiste", laxe, False)):
                    n += 1
                    if (lire(x) is not None) != accepte:
                        faux.append("%s %s (%s) : %s" % (cle, lib, ecrit(x), "refusé" if accepte else "accepté"))
        ok("G16 strictesse à la frontière : %d cas générés depuis les références (numériques et drapeaux)" % n,
           not faux and n == 3 * (len(J.REFERENCES_DE_STRICTESSE) + len(J.REFERENCES_DES_DRAPEAUX)), "; ".join(faux)[:400])
    essai("G16", g16)

    def g17():
        # D1 : les époques se calculent DANS la grille ; aucune entrée ne porte plus leur état
        import inspect
        params = inspect.signature(J.grille_de_validation).parameters
        ok("G17 la grille n'a plus d'entrée « epoques » (un état d'époques ne peut plus venir de l'appelant)",
           "epoques" not in params and {"epoques_declarees", "annees_d_examen", "seances_d_examen"} <= set(params))
        # le minimum se calcule au seuil de preuve DU JUGEMENT : k = 69 → 0,05 ÷ 69 → 2 (deux moitiés), pas 1 (0,05)
        r = g_base(k=69, hasard=[hasard(net_bon, 20000)])
        # A-1197 : les parts sont celles des séances d'examen de chaque type portant des séances (deux moitiés)
        _tt = list(epoques_args["types_des_seances_d_examen"].values())
        _parts = [_tt.count(x) / len(_tt) for x in ("HAUSSE_CALME", "BAISSE_CALME")]
        attendu = J.minimum_d_epoques_gagnantes(_parts, 0.05 / 69, 0.05)["minimum"]
        a_005 = J.minimum_d_epoques_gagnantes(_parts, 0.05, 0.05)["minimum"]
        ok("G17b k = 69 : minimum d'époques gagnantes = %r (calculé à 0,05 ÷ 69), pas %r (0,05)" % (attendu, a_005),
           r["controles"]["epoques"]["detail"]["minimum_d_epoques_gagnantes"] == attendu and attendu != a_005,
           repr(r["controles"]["epoques"]["detail"]))
        # « gagnante » se calcule : une époque à −5 000 € de moyenne n'est jamais gagnante
        ops = [_net(o, -5000.0 - i) if o["date_entree"] < seances[_m] else o for i, o in enumerate(bonnes)]
        r = g_base(ops=ops)
        ep = r["controles"]["epoques"]["detail"]["epoques"]
        ok("G17c une époque à −5 000 € n'est pas gagnante, et le contrôle ne passe pas",
           ep[0]["gagnante"] is False and r["controles"]["epoques"]["etat"] != "PASSE", repr(ep[0]))
    essai("G17", g17)

    def g18():
        # D5 : la borne de Wilson du taux se calcule sur les observations RETENUES, pas sur le nombre d'opérations.
        # Chaque opération doublée aux mêmes dates : 120 opérations, au plus 60 qui ne se recouvrent pas.
        doubles = [dict(o) for o in bonnes for _ in range(2)]
        r = g_base(ops=doubles, hasard=[hasard(2 * net_bon, 2000)])
        n_obs = r["controles"]["observations_independantes"]["valeur"]
        wr = 100.0 * sum(1 for o in doubles if o["net"] > 0) / len(doubles)
        ok("G18 opérations doublées : observations retenues %r < 120 opérations" % n_obs, n_obs is not None and n_obs < 120)
        ok("G18b C7 : borne de Wilson sur %r observations (%.4f), pas sur 120 opérations (%.4f)"
           % (n_obs, J.wilson_bas(n_obs, wr), J.wilson_bas(120, wr)),
           r["controles"]["taux_face_au_point_mort"]["valeur"] == J.wilson_bas(n_obs, wr)
           and J.wilson_bas(n_obs, wr) < J.wilson_bas(120, wr), repr(r["controles"]["taux_face_au_point_mort"]))
    essai("G18", g18)


    # ── LE REGISTRE DES ESSAIS ──
    hyp = {"empreinte_des_reglages": "0000000000000004",   # CARNET partie 1 : les réglages par leur empreinte
           "periode": ["2030-01-01", "2030-12-31"], "bareme": "Fortuneo"}

    def r1():
        # Depuis la mission REGARD (12-11-2026), le registre vit sur la branche des regards : une entrée ne s'y efface
        # pas (l'union des ajouts reste lue), d'où UNE racine par défaut fabriqué.
        d = tempfile.mkdtemp(prefix="b_r1_")
        poser_le_registre(d)
        try:
            ok("R0 registre absent : 0 essai", T.nombre_d_essais(d) == (0, ""))
            p = T.preenregistrer(d, "SYN", hyp)
            T.preenregistrer(d, "SYN", dict(hyp))
            ok("R1 la même hypothèse deux fois : 1 essai", T.nombre_d_essais(d) == (1, ""), repr(T.nombre_d_essais(d)))
            # « 20 » ET « AUCUNE » (CARNET partie 1, 14-11-2026) : la durée entre dans l'hypothèse par l'empreinte des
            # réglages du JUGE, calculée ici sur la vraie ligne 70 de C5-EI-PARAMS (R-732), durée 30 puis « aucune ».
            # le juge et le registre de la RACINE : la copie de cette épreuve ne porte pas le juge
            JS = charger(os.path.join(racine, "programmes/JUGE_DES_STRATEGIES.py"), "JUGE_DES_STRATEGIES")
            l70 = [l for l in C.lignes_du_registre(os.path.join(racine, C.REGISTRE_DES_STRATEGIES))
                   if l["id"] == "C5-EI-PARAMS"][-1]
            lm = JS.lire_module_du_jour(racine)
            e30 = JS.empreinte_des_reglages(l70, lm)[0]
            e_aucune = JS.empreinte_des_reglages(dict(l70, horizon=COMMUN.MOT_DE_L_HORIZON_AUCUNE), lm)[0]
            T.preenregistrer(d, "SYN", dict(hyp, empreinte_des_reglages=e30))
            T.preenregistrer(d, "SYN", dict(hyp, empreinte_des_reglages=e_aucune))
            ok("R1b « aucune » et « 30 » (vraie ligne, empreintes du juge %s / %s) : 2 essais de plus" % (e30, e_aucune),
               e30 != e_aucune and T.nombre_d_essais(d) == (3, ""), repr(T.nombre_d_essais(d)))
            lus, _df = T.lire_le_registre(d)
            ecrits = [lus[n] for n in sorted(lus)]
            try:
                T.preenregistrer(d, "SYN", dict(hyp, horizon=20))
                refus = ""
            except ValueError as ex:
                refus = str(ex)
            ok("R1c une case de réglage recopiée à côté de l'empreinte : refusée (une seule définition, R-708)",
               "en trop" in refus, refus)
            T.preenregistrer(d, "AUTRE", dict(hyp, empreinte_des_reglages="0000000000000005"))
            ok("R1d compte par fiche : SYN 3, AUTRE 1",
               T.nombre_d_essais(d, fiche_id="SYN") == (3, "") and T.nombre_d_essais(d, fiche_id="AUTRE") == (1, ""))
            T.inscrire_le_resultat(d, p, {"n": 3})
            ok("R2 un résultat ne compte pas comme un essai", T.nombre_d_essais(d) == (4, ""))
            try:
                T.inscrire_le_resultat(d, "0000000000000000", {"n": 1})
                ok("R2b résultat sans préenregistrement refusé", False)
            except FileNotFoundError:
                ok("R2b résultat sans préenregistrement refusé", True)
            # création exclusive : la même entrée deux fois ne s'écrase pas
            try:
                T._ecrire(d, dict(ecrits[0]), "NATURES_DES_ENTREES_D_ESSAI")
                ok("R4 création exclusive : écrire deux fois la même entrée", False, "écrasée sans erreur")
            except FileExistsError:
                ok("R4 création exclusive : écrire deux fois la même entrée", True)
        finally:
            shutil.rmtree(d)
        import hashlib
        # une entrée orpheline poussée à la main se voit
        d = tempfile.mkdtemp(prefix="b_r2c_")
        poser_le_registre(d)
        try:
            T.preenregistrer(d, "SYN", hyp)
            orph = {"nature": "RESULTAT", "horodatage_paris": "x", "alea": "00000000",
                    "preenregistrement": "ffffffffffffffff", "resultat": None, "echec": "E: x"}
            octets = (json.dumps(orph, sort_keys=True, indent=1) + "\n").encode()
            T._pousser_l_entree(d, hashlib.sha256(octets).hexdigest()[:16], octets)
            n, raison = T.nombre_d_essais(d)
            ok("R2c résultat orphelin : registre abîmé, compte INCONNU", n == "INCONNU" and "préenregistrement" in raison,
               raison)
        finally:
            shutil.rmtree(d)
        # une entrée retouchée se voit : sous son nom (« altérée ») ou par un commit qui la remplace (« modifiée »)
        d = tempfile.mkdtemp(prefix="b_r3_")
        poser_le_registre(d)
        try:
            p = T.preenregistrer(d, "SYN", hyp)
            sommet, _r = T._sommet_distant(d)
            t0 = T._octets_de_la_branche(d, sommet)[0][p + ".json"]
            retoucher_sur_la_branche(d, T, p, t0.replace(b'"alea": "', b'"alea": "9', 1))
            n, raison = T.nombre_d_essais(d)
            ok("R3 entrée retouchée par un commit poussé : compte INCONNU (« modifiée »)",
               n == "INCONNU" and "modifiée" in raison, raison)
        finally:
            shutil.rmtree(d)
        d = tempfile.mkdtemp(prefix="b_r3b_")
        poser_le_registre(d)
        try:
            p = T.preenregistrer(d, "SYN", hyp)
            sommet, _r = T._sommet_distant(d)
            t0 = T._octets_de_la_branche(d, sommet)[0][p + ".json"]
            T._pousser_l_entree(d, "0123456789abcdef", t0.replace(b'"alea": "', b'"alea": "9', 1))
            n, raison = T.nombre_d_essais(d)
            ok("R3b entrée poussée sous un nom qui n'est pas l'empreinte de ses octets : compte INCONNU (« altérée »)",
               n == "INCONNU" and "altérée" in raison, raison)
        finally:
            shutil.rmtree(d)
    essai("R1", r1)

    def depot_jetable():
        """Un dépôt git jetable sur la branche « main ». ① RÔLE — éprouver l'ordre de l'histoire.
        ② CONTEXTE D'APPEL — les cas R et D. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — git.
        ⑤ SORTIE — DEUX valeurs : le dossier et la fonction g(*args, date=None) qui lance git. [rend: 2]
        ⑥ TRAITEMENT — init sur « main », identité fixe. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — crée un dossier. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        d = tempfile.mkdtemp(prefix="b_git_")
        poser_le_registre(d)
        env = dict(os.environ, GIT_AUTHOR_NAME="b", GIT_AUTHOR_EMAIL="b@x", GIT_COMMITTER_NAME="b",
                   GIT_COMMITTER_EMAIL="b@x")
        g0 = lambda *a, date=None: subprocess.run(["git", "-C", d] + list(a), capture_output=True, check=True,
                                                  env=dict(env, **({"GIT_COMMITTER_DATE": date,
                                                                    "GIT_AUTHOR_DATE": date} if date else {})))

        def g(*a, date=None):
            """Lance git ; après un commit sur « main », la branche principale du contrat la suit (REGARD tour 3).
            ① RÔLE — l'ancre d'un regard est la branche principale qu'il voit. ② CONTEXTE D'APPEL — R5, R8, D4.
            ③ ENTRÉE — arguments, date. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le processus. [rend: 1]
            ⑥ TRAITEMENT — lancer ; si commit sur main, `update-ref refs/remotes/origin/main HEAD`. ⑦ UNITÉ — —.
            ⑧ POURQUOI — sans dépôt distant de main, la référence est posée à la main. ⑨ CE QUI CLOCHE — —.
            ⑩ EFFET — git écrit. ⑪ TERMINAISON — Rend la main ; lève. [sort: non]"""
            r = g0(*a, date=date)
            if a[:1] == ("commit",) and g0("symbolic-ref", "--short", "HEAD").stdout.strip() == b"main":
                g0("update-ref", "refs/remotes/origin/main", "HEAD")
            return r
        g("init", "-q", "-b", "main")
        return d, g

    def r5():
        d, g = depot_jetable()
        try:
            # LE REGISTRE RECOPIÉ SUR LA BRANCHE PRINCIPALE PAR L'ÉPREUVE (`au_disque`) : le code qui le lit à un commit est
            # gardé tel quel ; en production, plus rien ne l'y écrit (mission REGARD, conséquence déclarée).
            T.preenregistrer(d, "SYN", hyp); au_disque(d, T)
            g("add", "-A"); g("commit", "-qm", "a", date="2030-01-10T12:00:00+01:00")
            c1 = subprocess.run(["git", "-C", d, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
            T.preenregistrer(d, "SYN", dict(hyp, empreinte_des_reglages="0000000000000006")); au_disque(d, T)
            # commit AJOUTÉ APRÈS, mais daté AVANT (un rebase ou un amend change les dates) : l'ordre fait foi
            g("add", "-A"); g("commit", "-qm", "b", date="2029-06-01T12:00:00+01:00")
            T.preenregistrer(d, "SYN", dict(hyp, empreinte_des_reglages="0000000000000007"))   # poussé sur la branche des regards, jamais commité ici
            ok("R5 compte au premier commit : 1 essai (le second, antidaté, vient après dans l'histoire)",
               T.nombre_d_essais(d, c1, branche="main") == (1, ""), repr(T.nombre_d_essais(d, c1, branche="main")))
            ok("R5b compte au sommet : 2 (l'essai non commité n'y est pas)",
               T.nombre_d_essais(d, "main", branche="main") == (2, ""))
            ok("R5c compte sans date : la branche des regards, 3", T.nombre_d_essais(d) == (3, ""))
            g("checkout", "-q", "-b", "cote"); g("commit", "-q", "--allow-empty", "-m", "hors branche")
            cote = subprocess.run(["git", "-C", d, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
            g("checkout", "-q", "main")
            ok("R5d un commit qui n'est pas sur la branche principale : INCONNU",
               T.nombre_d_essais(d, cote, branche="main")[0] == "INCONNU")
            # un effacement commis rougit
            f = subprocess.run(["git", "-C", d, "ls-files", "registre_essais"], capture_output=True,
                               text=True).stdout.split()[0]
            g("rm", "-q", f); g("commit", "-qm", "menage")
            n, raison = T.nombre_d_essais(d, c1, branche="main")
            ok("R5e une entrée effacée puis commitée : compte INCONNU, même à un commit d'avant",
               n == "INCONNU" and "effacée" in raison, raison)
        finally:
            shutil.rmtree(d)
    essai("R5", r5)

    def r6():
        d = tempfile.mkdtemp(prefix="b_r6_")
        poser_le_registre(d)
        try:
            p = T.preenregistrer(d, "SYN", hyp)
            T.inscrire_le_resultat(d, p, {"n": 1})
            T.inscrire_le_resultat(d, p, {"n": 2})
            n, raison = T.nombre_d_essais(d)
            ok("R6 deux résultats pour un même essai : registre abîmé, INCONNU", n == "INCONNU" and "résultats" in raison,
               raison)
        finally:
            shutil.rmtree(d)
        d = tempfile.mkdtemp(prefix="b_r7_")
        poser_le_registre(d)
        try:
            import hashlib
            p = T.preenregistrer(d, "SYN", hyp)
            e = json.loads(json.dumps(T.lire_le_registre(d)[0][p]))
            e["hypothese"]["empreinte_des_reglages"] = "0000000000000009"   # l'hypothèse change, l'empreinte écrite non ; le nom est RECALCULÉ
            octets = (json.dumps(e, sort_keys=True, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
            T._pousser_l_entree(d, hashlib.sha256(octets).hexdigest()[:16], octets)
            n, raison = T.nombre_d_essais(d)
            ok("R7 hypothèse retouchée, nom recalculé : l'empreinte d'hypothèse recalculée le voit",
               n == "INCONNU" and "empreinte d'hypothèse" in raison, raison)
        finally:
            shutil.rmtree(d)
        d, g = depot_jetable()
        cl = tempfile.mkdtemp(prefix="b_r8_")
        try:
            T.preenregistrer(d, "SYN", hyp); au_disque(d, T); g("add", "-A"); g("commit", "-qm", "a")
            T.preenregistrer(d, "SYN", dict(hyp, empreinte_des_reglages="0000000000000005")); au_disque(d, T); g("add", "-A"); g("commit", "-qm", "b")
            subprocess.run(["git", "clone", "-q", "--depth", "1", "file://" + d, cl + "/c"], capture_output=True, check=True)
            n, raison = T.nombre_d_essais(cl + "/c", "HEAD", branche="HEAD")
            ok("R8 clone superficiel : INCONNU", n == "INCONNU" and "superficiel" in raison, raison)
        finally:
            shutil.rmtree(d); shutil.rmtree(cl)
    essai("R6", r6)

    def r9():
        d = tempfile.mkdtemp(prefix="b_r9_")
        poser_le_registre(d)
        poser_la_portee(d, C, "fiche")
        examen = "2000-01-03..2023-12-29"
        try:
            T.preenregistrer(d, "SYN", dict(hyp, periode=["2024-01-02", "2026-10-30"]))
            b = T.preenregistrer(d, "SYN", dict(hyp, periode="2010-01-04..2012-12-31"))
            vus, r = T.regards_sur_les_annees(d, examen, "SYN")
            ok("R9 regards de SYN sur 2000-2023 : la seule entrée 2010-2012 (2024-2026 n'en est pas)", vus == [b],
               repr((vus, r)))
            c = T.preenregistrer(d, "C5-essai3", dict(hyp, periode="2001-01-02..2005-12-30", empreinte_des_reglages="0000000000000005"))
            vus, r = T.regards_sur_les_annees(d, examen, "SYN")
            ok("R9b portée « fiche » (RÉGLAGE lu, lot B2 ; la lignée s'éprouve dans l'épreuve de B2) : l'essai d'une "
               "AUTRE fiche sans lien (« C5-essai3 ») n'est pas un regard de SYN", vus == [b], repr((vus, r)))
            ok("R9b2 ... et c'est un regard de « C5-essai3 »", T.regards_sur_les_annees(d, examen, "C5-essai3")[0] == [c])
            ok("R9c le jugement lui-même s'exclut par « sauf »",
               T.regards_sur_les_annees(d, examen, "SYN", sauf=(b,))[0] == [])
            T.preenregistrer(d, "AUTRE", dict(hyp, periode="n'importe quoi"))
            ok("R9d2 la période illisible d'une AUTRE fiche ne rend pas SYN inconnue",
               T.regards_sur_les_annees(d, examen, "SYN")[0] == [b])
            T.preenregistrer(d, "SYN", dict(hyp, periode="n'importe quoi"))
            vus, r = T.regards_sur_les_annees(d, examen, "SYN")
            ok("R9d une période illisible de la fiche : INCONNU (on ne sait pas si elle a regardé)", vus is None, r)
            ok("R9e années d'examen illisibles : INCONNU", T.regards_sur_les_annees(d, "x", "SYN")[0] is None)
            ok("R9f fiche non nommée (« » ou None) : INCONNU, et la raison dit « non nommée » (pas « inconnue »)",
               all(T.regards_sur_les_annees(d, examen, x)[0] is None
                   and "non nommée" in T.regards_sur_les_annees(d, examen, x)[1] for x in ("", None)))
        finally:
            shutil.rmtree(d)
    essai("R9", r9)

    # ── LA DÉCLARATION DATÉE ──
    def ligne_complete(fiche="SYN", date="2030-01-05T10:00:00+01:00"):
        """Une déclaration complète synthétique. ① RÔLE — un cas. ② CONTEXTE D'APPEL — les cas D. ③ ENTRÉE — fiche,
        date. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le dictionnaire. [rend: 1] ⑥ TRAITEMENT — remplir
        chaque champ du contrat. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        # dates À LA SECONDE : depuis A-1293 (05-12-2026), l'écrivain refuse une ligne nouvelle à la minute
        l = {c: "valeur de l'épreuve" for c in C.DECLARATION_DATEE}
        l.update(fiche_id=fiche, date_declaration=date, cas="1", reglages='{"tp": 0.04, "horizon": "aucune"}',
                 regard_sans_decision="", parametres_libres="2", date_regle_univers="2029-12-01", lignee="aucune")
        # parametres_libres et date_regle_univers : contrôlés depuis la mission B3 (defauts_par_champ) ;
        # lignee « aucune » : une lignée LISIBLE (lue par B2 depuis le 11-11-2026) — fusion J des deux intentions
        return l

    def d1():
        with open(os.path.join(racine, C.DECLARATIONS_DATEES), encoding="utf-8-sig") as f:
            entete = next(csv.reader(f))
        ok("D1 vraie ligne : l'en-tête du fichier du dépôt est le contrat DECLARATION_DATEE", entete == C.DECLARATION_DATEE)
        ok("D1b une ligne complète n'a aucun défaut", D.defauts_d_une_declaration(ligne_complete()) == [],
           repr(D.defauts_d_une_declaration(ligne_complete())))
        sans = ligne_complete(); sans["lignee"] = "  "
        ok("D1c une lignée vide est un défaut", any("lignee" in x for x in D.defauts_d_une_declaration(sans)))
    essai("D1", d1)

    def entete_reelle(d):
        """Pose dans le dépôt jetable `d` le fichier des déclarations réduit à l'EN-TÊTE réel du dépôt.
        ① RÔLE — l'état de départ de D2 et D4. ② CONTEXTE D'APPEL — `d2`, `d4`. ③ ENTRÉE — `d` : le dépôt jetable.
        ④ CONDITIONS D'ENTRÉE — `d`/donnees existe. ⑤ SORTIE — aucune valeur [rend: rien]. ⑥ TRAITEMENT — lire la première
        ligne du vrai fichier, l'écrire seule. ⑦ UNITÉ — —. ⑧ POURQUOI — réunion 3, D1-R2 (décision du Chat de 21h33) :
        D2 et D4 copiaient le vrai fichier ENTIER en supposant « en-tête seul ». Depuis D1 (02-12-2026), il porte la ligne
        d'IND-001-RETEST ; le registre FICTIF de l'épreuve (IDS_DE_L_EPREUVE) ne la connaît pas, et l'écrivain refuse —
        à raison — tout le fichier (« fiche IND-001-RETEST inconnue du registre »). Le défaut est dans l'HYPOTHÈSE de
        l'épreuve, pas dans le code : seule la forme réelle (l'en-tête, contrat DECLARATION_DATEE) sert ici ; D1 garde
        la vraie ligne. ⑨ CE QUI CLOCHE — une seconde ligne réelle n'est plus éprouvée par D2/D4 (elle l'est par B3,
        L1b, et par DECLARER --controler). ⑩ EFFET — écrit un fichier sous `d`. ⑪ TERMINAISON — rend la main.
        [sort: non]"""
        with open(os.path.join(racine, C.DECLARATIONS_DATEES), "rb") as f:
            premiere = f.readline()
        with open(os.path.join(d, C.DECLARATIONS_DATEES), "wb") as f:
            f.write(premiere)

    def d2():
        d = tempfile.mkdtemp(prefix="b_d2_")
        poser_le_registre(d)
        try:
            os.makedirs(os.path.join(d, "donnees"), exist_ok=True)
            entete_reelle(d)
            avant = open(os.path.join(d, C.DECLARATIONS_DATEES), "rb").read()
            n = D.ajouter_une_declaration(d, ligne_complete())
            D.ajouter_une_declaration(d, ligne_complete("AUTRE", "2030-01-06T10:00:00+01:00"))
            apres = open(os.path.join(d, C.DECLARATIONS_DATEES), "rb").read()
            ok("D2 ajout seul : l'ancien fichier est un préfixe exact, deux lignes de plus",
               apres.startswith(avant) and apres.count(b"\n") == avant.count(b"\n") + 2 and n == 2, "ligne %r" % n)
            l = C.declaration_de_la_fiche(d, "SYN", "2030-02-01T00:00+01:00")
            ok("D2b la lecture du contrat retrouve la déclaration", l is not None and l["cas"] == "1")
            mauvaise = ligne_complete(); mauvaise["hypothese"] = ""
            try:
                D.ajouter_une_declaration(d, mauvaise)
                ok("D3 incomplète : refusée", False)
            except ValueError:
                ok("D3 incomplète : refusée, fichier inchangé",
                   open(os.path.join(d, C.DECLARATIONS_DATEES), "rb").read() == apres)
        finally:
            shutil.rmtree(d)
    essai("D2", d2)

    def d4():
        d, g = depot_jetable()
        try:
            examen = "2000-01-03..2023-12-29"
            os.makedirs(os.path.join(d, "donnees"), exist_ok=True)
            entete_reelle(d)
            # la portée du regard, lue par B2 : le VRAI réglage du dépôt (« lignee » au 11-11-2026)
            shutil.copy(os.path.join(racine, T.REGLAGES), os.path.join(d, T.REGLAGES))
            reg = os.path.join(d, T.REGLAGES)     # son dépôt commun : son dépôt nu local (mission REGARD, tour 2)
            texte = "".join(l for l in open(reg, encoding="utf-8").read().splitlines(True)
                            if not l.startswith("depot_des_regards,"))
            open(reg, "w", encoding="utf-8").write(texte + "depot_des_regards,%s,épreuve,épreuve\n"
                                                   % os.path.join(d, ".depot_nu"))
            g("add", "-A"); g("commit", "-qm", "entete", date="2030-01-01T12:00:00+01:00")
            # BONNE : déclarée, commitée, PUIS regardée
            D.ajouter_une_declaration(d, ligne_complete("BONNE", "2030-01-05T10:00:00+01:00"))
            g("add", "-A"); g("commit", "-qm", "decl bonne", date="2030-01-05T10:00:00+01:00")
            T.preenregistrer(d, "BONNE", dict(hyp, periode="2001-01-02..2005-12-30"))
            g("add", "-A"); g("commit", "-q", "--allow-empty", "-m", "regard bonne", date="2030-01-06T10:00:00+01:00")
            # ENTRE : regardée, déclarée, regardée encore (superviseur : « premier_regard min → max »)
            T.preenregistrer(d, "ENTRE", dict(hyp, periode="2002-01-02..2003-12-30"))
            g("add", "-A"); g("commit", "-q", "--allow-empty", "-m", "regard 1 entre", date="2030-01-06T12:00:00+01:00")
            D.ajouter_une_declaration(d, ligne_complete("ENTRE", "2030-01-07T10:00:00+01:00"))
            g("add", "-A"); g("commit", "-qm", "decl entre", date="2030-01-07T10:00:00+01:00")
            T.preenregistrer(d, "ENTRE", dict(hyp, periode="2004-01-02..2005-12-30"))
            g("add", "-A"); g("commit", "-q", "--allow-empty", "-m", "regard 2 entre", date="2030-01-08T10:00:00+01:00")
            # TARDIVE : regardée PUIS déclarée, dans un commit daté AVANT le regard (rebase, amend)
            T.preenregistrer(d, "TARDIVE", dict(hyp, periode="2001-01-02..2005-12-30"))
            g("add", "-A"); g("commit", "-q", "--allow-empty", "-m", "regard tardive", date="2030-01-10T10:00:00+01:00")
            D.ajouter_une_declaration(d, ligne_complete("TARDIVE", "2030-01-04T10:00:00+01:00"))
            g("add", "-A"); g("commit", "-qm", "decl tardive", date="2030-01-02T10:00:00+01:00")
            # MEME : déclaration et regard dans le MÊME commit
            T.preenregistrer(d, "MEME", dict(hyp, periode="2001-01-02..2005-12-30"))
            D.ajouter_une_declaration(d, ligne_complete("MEME", "2030-01-11T10:00:00+01:00"))
            g("add", "-A"); g("commit", "-qm", "les deux")
            # NEUVE : déclarée et commitée APRÈS les regards d'AUTRES fiches, jamais regardée elle-même
            D.ajouter_une_declaration(d, ligne_complete("NEUVE", "2030-01-12T10:00:00+01:00"))
            g("add", "-A"); g("commit", "-qm", "decl neuve")
            l, r = D.declaration_engagee(d, "BONNE", examen)
            ok("D4 déclarée, commitée, puis regardée : engagée", l is not None and l["fiche_id"] == "BONNE", r)
            l, r = D.declaration_engagee(d, "TARDIVE", examen)
            ok("D4b regardée puis déclarée, commit antidaté : NON engagée (l'ordre fait foi, pas la date)", l is None, r)
            l, r = D.declaration_engagee(d, "MEME", examen)
            ok("D4c déclarée dans le commit même du premier regard : NON engagée", l is None, r)
            l, r = D.declaration_engagee(d, "NEUVE", examen)
            ok("D4d HORS LIGNÉE : déclarée après les regards d'AUTRES fiches sans lien (lignées « aucune »), jamais "
               "regardée : engagée",
               l is not None and l["fiche_id"] == "NEUVE", r)
            l, r = D.declaration_engagee(d, "ENTRE", examen)
            ok("D4g déclarée entre le premier et le second regard : NON engagée (le PREMIER regard fait l'ancre)",
               l is None, r)
            l, r = D.declaration_engagee(d, "NEUVE", "2026-01-02..2026-06-30")
            ok("D4h sans aucun regard sur SES années d'examen, déclarée sur la branche : engagée", l is not None, r)
            D.ajouter_une_declaration(d, ligne_complete("DISQUE", "2030-01-13T10:00:00+01:00"))
            l, r = D.declaration_engagee(d, "DISQUE", examen)
            ok("D4e écrite sur le disque, pas commitée : NON engagée", l is None, r)
            # un effacement de déclaration APRÈS le regard ne change pas l'ancre
            chemin = os.path.join(d, C.DECLARATIONS_DATEES)
            lignes = open(chemin, encoding="utf-8").read().split("\n")
            open(chemin, "w", encoding="utf-8").write("\n".join(lignes[:1] + lignes[2:]))
            g("add", "-A"); g("commit", "-qm", "effacement")
            l, r = D.declaration_engagee(d, "BONNE", examen)
            ok("D4f une déclaration effacée APRÈS le regard : la ligne d'avant le regard fait toujours foi (ancre du "
               "regard, décision « Reparer » du 12-11-2026)", l is not None and l["fiche_id"] == "BONNE", r)
        finally:
            shutil.rmtree(d)
    essai("D4", d4)

    def d5():
        fiches = C.lire_les_fiches(racine)
        f = fiches["C5E10-QA-V1"]
        j, s = D.empreintes_du_code(racine, f["module_signal"])
        ok("D5 vraie fiche C5E10-QA-V1 : deux empreintes de 16 caractères",
           len(j) == 16 and len(s) == 16 and all(c in "0123456789abcdef" for c in j + s), "%s %s" % (j, s))
        d = tempfile.mkdtemp(prefix="b_d5_")
        try:
            os.makedirs(os.path.join(d, "programmes"))
            shutil.copy(os.path.join(racine, "emp.py"), os.path.join(d, "emp.py"))
            for _p in D.programmes_du_juge(racine):  # A-1257 : l'empreinte couvre la fermeture des imports du juge
                shutil.copy(os.path.join(racine, _p), os.path.join(d, _p))
            src = open(os.path.join(racine, "programmes/JUGE_DES_STRATEGIES.py"), encoding="utf-8").read()
            os.makedirs(os.path.dirname(os.path.join(d, f["module_signal"])), exist_ok=True)
            shutil.copy(os.path.join(racine, f["module_signal"]), os.path.join(d, f["module_signal"]))
            open(os.path.join(d, "programmes/JUGE_DES_STRATEGIES.py"), "w", encoding="utf-8").write(
                src.replace('"""', '"""Texte ajouté. ', 1))
            j2, _s = D.empreintes_du_code(d, f["module_signal"])
            open(os.path.join(d, "programmes/JUGE_DES_STRATEGIES.py"), "w", encoding="utf-8").write(src + "\nX_B = 1\n")
            j3, _s = D.empreintes_du_code(d, f["module_signal"])
            ok("D5b un texte changé ne change pas l'empreinte ; du code changé la change", j2 == j and j3 != j)
        finally:
            shutil.rmtree(d)
    essai("D5", d5)

    # ── V1 : DE VRAIS COURS (2024-2026, années déjà vues — aucun regard) ──
    def v1():
        JU = charger(os.path.join(racine, "programmes/JUGE_DES_STRATEGIES.py"), "JUGE_DES_STRATEGIES")
        P = charger(os.path.join(racine, "programmes/MODULE_POSITIONS.py"), "MODULE_POSITIONS")
        mnemo = JU.table_mnemoniques(JU.trouver(racine, "REFERENTIEL_VALEURS"))
        lu = JU.charger_cours(os.path.join(racine, "donnees/cours_maitre.csv"))
        cours = {}
        for m in ("AC", "AI", "AIR", "CS"):
            cle = mnemo.get(m, JU.cle_valeur(m))
            cours[cle] = [b for b in lu.get(cle, []) if "2024-01-02" <= b["date"] <= "2026-10-30"]
        sig = JU.SignalNomme(lambda s: [{"i": k} for k in range(0, len(s) - 1, 15)], {}, "épreuve B, V1")
        fiche = {"id": "B-V1", "tp": "4%", "sl": "2.5%", "horizon": "20", "univers": "AC, AI, AIR, CS",
                 "entree": "DÉFAUT", "donnees_demandees": "cours", "periode": "2024-01-02..2026-10-30"}
        ops, _ = JU.jouer(fiche, cours, mnemo, sig, P)
        t = J.table_de_la_loi(open(os.path.join(racine, "gouvernance/REGISTRE_REGLES.md"), encoding="utf-8").read())
        pm = J.point_mort_des_operations(0.04, 0.025, ops, P)
        r = J.grille_de_validation(t, "1", 69, ops=ops, point_mort_pct=pm, declaration_manquants=[],
                                   seances_hors_examen=0, regards_anterieurs=[])
        ok("V1 vrais cours, signal périodique (%d opérations) : verdict au contrat, jamais Validée sans hasard" % len(ops),
           len(ops) > 30 and r["verdict"] in C.MOTS_DU_VERDICT and r["verdict"] != VALIDEE
           and list(r["controles"]) == list(C.CONTROLES_DU_VERDICT),
           "%s / %s / obs %s / p_gain %s" % (r["verdict"], r["motif"], r["controles"]["observations_independantes"]["valeur"],
                                             r["controles"]["gain_bat_zero"]["valeur"]))
    essai("V1", v1)
    return res


def preparer(racine, sab):
    """Copie les programmes du bloc et leurs voisins, et applique un sabotage.
    ① RÔLE — Donner à chaque sabotage sa copie. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la racine, le nom ou « Z0 ».
    ④ CONDITIONS D'ENTRÉE — chaque texte visé est présent UNE fois. ⑤ SORTIE — UNE valeur : le dossier. [rend: 1]
    ⑥ TRAITEMENT — copier, remplacer. ⑦ UNITÉ — —. ⑧ POURQUOI — une cible introuvable ne sabote rien : elle lève.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — crée un dossier temporaire. ⑪ TERMINAISON — rend la main ou lève LookupError.
    [sort: non]"""
    d = tempfile.mkdtemp(prefix="b5a_%s_" % sab)
    os.makedirs(os.path.join(d, "programmes"))
    for f in (GRILLE, ESSAIS, DECL) + VOISINS:
        shutil.copy(os.path.join(racine, f), os.path.join(d, f))
    for f, a, b in ([] if sab == "Z0" else SABOTAGES[sab]):
        p = os.path.join(d, f)
        t = open(p, encoding="utf-8").read()
        if t.count(a) != 1:
            shutil.rmtree(d)
            raise LookupError("sabotage %s : le texte visé est présent %d fois dans %s" % (sab, t.count(a), f))
        open(p, "w", encoding="utf-8").write(t.replace(a, b))
    return d


def jouer(racine, sab):
    """Relance ce programme en « --cas » sur la copie d'un sabotage et rend ses lignes.
    ① RÔLE — Isoler chaque copie dans son processus (les modules ont les mêmes noms). ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — racine, sabotage. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste de (nom, vert, détail).
    [rend: 1] ⑥ TRAITEMENT — préparer, relancer (borné à 600 s), lire le JSON, effacer la copie. ⑦ UNITÉ — —.
    ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — dossiers temporaires. ⑪ TERMINAISON — rend la main ; un
    dépassement rend un cas rouge. [sort: non]"""
    d = preparer(racine, sab)
    try:
        r = subprocess.run([sys.executable, "-B", ICI, "--cas", d, racine], capture_output=True, text=True, timeout=600)
        try:
            return [tuple(x) for x in json.loads(r.stdout.strip().splitlines()[-1])]
        except (ValueError, IndexError):
            return [("relance", False, (r.stderr or r.stdout)[-400:])]
    except subprocess.TimeoutExpired:
        return [("relance", False, "plus de 600 s")]
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main(argv):
    """Joue Z0 puis les sabotages demandés.
    ① RÔLE — Le chef d'orchestre. ② CONTEXTE D'APPEL — la ligne de commande. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — « --cas » : jouer les
    cas et écrire leur JSON ; sinon Z0, puis les sabotages ; afficher. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731, R-734.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    if argv[:1] == ["--cas"]:
        print(json.dumps(cas(argv[1], argv[2]), ensure_ascii=False))
        return 0
    if not argv:
        print(__doc__.split("\n\n")[2])
        return 2
    racine = os.path.abspath(argv[0])
    for f in ("gouvernance/REGISTRE_REGLES.md", "donnees/DECLARATIONS_DATEES.csv", "donnees/cours_maitre.csv", "emp.py"):
        if not os.path.exists(os.path.join(racine, f)):
            print("DONNÉE MANQUANTE : %s" % f)
            return 2
    demandes = []
    if len(argv) > 1:
        demandes = list(SABOTAGES) if argv[1] == "--saboter" else [argv[1]]
        if any(s not in SABOTAGES for s in demandes):
            print("sabotage inconnu : %s" % argv[1])
            return 2
    try:
        z0 = jouer(racine, "Z0")
    except LookupError as ex:
        print(ex)
        return 2
    rouges = [x for x in z0 if not x[1]]
    for nom, vert, det in z0:
        print("  %s  %s%s" % ("VERT " if vert else "ROUGE", nom, ("  — " + det) if (det and not vert) else ""))
    print("== Z0 : %d cas, %d rouge(s)" % (len(z0), len(rouges)))
    code = 1 if rouges else 0
    for s in demandes:
        try:
            r = jouer(racine, s)
        except LookupError as ex:
            print(ex)
            return 2
        mord = [n for n, v, _d in r if not v]
        print("  %s  %s — %s" % ("MORD " if mord else "MUET ", s, ", ".join(mord[:4]) if mord else "aucun cas ne rougit"))
        if not mord:
            code = 1
    print("VERDICT : %s" % ("conforme" if code == 0 else "NON CONFORME"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
