#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_VERROU_DE_L_EXAMEN — Jeu 24-12-2026 (Paris)
EN ESSAI · Rôle : prouver qu'une fiche marquée « EXAMEN FERMÉ » n'ouvre jamais son examen final, et qu'une fiche sans
marque n'est pas gênée (`_examen_ferme` de `programmes/JUGER_UNE_FICHE.py`). SIMULATION UNIQUEMENT : aucun ordre réel.
Quand l'appeler : à chaque changement de la porte du juge ou de la marque au contrat des fichiers.

POURQUOI (BACKLOG A-1647) : la stratégie C-209 est « à l'essai », années de réglage seulement. Or l'examen final, le
regard UNIQUE sur les années jamais vues (R-505 ③), suit l'entraînement sans geste humain (A-1375). Un examen ouvert par
erreur ne se refait pas.

COMMENT : la vraie porte du dépôt est appelée. Ses voisins sont remplacés par des TÉMOINS qui notent leur appel : la
lecture de la déclaration, la préparation des cours d'examen, l'inscription du regard et le jeu. Aucun ne travaille : rien
n'est lu des années d'examen, rien n'est inscrit, aucun réseau. Le registre des stratégies est fabriqué, à partir de la
fiche préparée de C-209 et de vraies lignes du registre (R-732).

USAGE
    python3 tests/EPREUVES_DU_VERROU_DE_L_EXAMEN_Jeu_24-12-2026.py <racine> [--saboter]

LES ÉPREUVES
  V1 une fiche marquée, jugée seule : refusée, aucun témoin appelé, et la raison nomme la fiche et la marque.
  V2 L'ENVOI (le chemin réel après la moulinette) : la MÈRE est marquée, la case de ses deux versions est vide ; l'envoi
     entier est refusé sans regard, aucun témoin appelé, et la raison arrive jusqu'au refus de l'envoi.
  V3 la même mère SANS la marque : la porte continue (la déclaration est lue), même si une version porte encore l'ancienne
     marque. Le verrou ne ferme donc pas tout, et rouvrir se fait à un seul endroit.
  V4 « examen ferme », en minuscules et sans accents, au milieu d'une phrase : fermé. « à renseigner », vide : ouvert.
  V7 LE MÊME SIGNAL : une fiche fille écrite à la main, sans marque, et un envoi dont la mère est sans marque, sont fermés
     dès qu'une autre fiche du registre nomme le même module et la même fonction et porte la marque ; une fiche d'un
     autre signal, ou d'une autre fonction du même module, reste ouverte.
  V8 LE MOT « EXAMEN » SANS LA MARQUE : « L'EXAMEN EST FERMÉ », « EXAMEN BLOQUÉ », le texte de la première fiche préparée
     (« NE PAS INSCRIRE AVANT D'AVOIR BLOQUÉ L'EXAMEN AUTOMATIQUE ») : refusé, et la raison dit quoi écrire.
  V5 mère absente du registre : la case de la version décide ; marquée, elle est fermée ; non marquée, le verrou se tait et
     c'est la porte d'envoi qui refuse, sans inscrire de regard (« mère de l'envoi inconnue »). Marque de moulinette mal
     formée : fermé, dans le doute.
  V6 LE VRAI REGISTRE : toute fiche du signal de C-209 est fermée (sauf si sa case commence par « EXAMEN ROUVERT »), la fiche
     préparée aussi, et toute fiche fermée s'explique par une case qui parle d'examen, la sienne ou celle d'une fiche de
     même fonction. Rejouée avec une autre stratégie fermée exprès : verte encore (superviseur du 24-12-2026, §3 cas 3).
  V9 LE MÊME CODE (réserve R2) : le module de C-209 écrit « ./programmes/… », « programmes//… », ou recopié sous un autre
     nom, reste le même signal : fermé. Une version de ce signal rattachée à une AUTRE mère, même rouverte : fermée.
  V10 OUVRIR EST UN GESTE ÉCRIT (réserve R1) : une ligne ancienne marquée, la dernière sans marque : fermé, « MARQUE PERDUE » ;
     « EXAMEN ROUVERT (Jean-Luc, date, mots) » : la porte continue, même si une jumelle est fermée ; sans date, sans mots,
     recopié du modèle, ou à côté de la marque : fermé ; rouverte, puis une ligne sans rien : fermé.
  V11 « RÉEXAMEN » dans une phrase ordinaire : ni la fiche ni ses jumelles ne sont gênées.
LES SABOTAGES : voir SABOTAGES ; chacun change le texte de la porte en mémoire, l'épreuve NOMMÉE doit rougir.
CODE DE SORTIE : 0 tout est vert (et chaque sabotage a mordu) ; 1 sinon ; 2 si l'épreuve ne peut pas tourner (R-734).
"""
import csv
import importlib.util
import os
import sys
import tempfile

sys.dont_write_bytecode = True
PORTE = os.path.join("programmes", "JUGER_UNE_FICHE.py")
FICHE = os.path.join("etudes", "C209_GROS_VOLUME_Jeu_24-12-2026", "FICHE_PREPAREE_NON_INSCRITE.csv")
MODULE_C209 = "programmes/MODULE_SIGNAL_ABSORPTION.py"

SABOTAGES = {
    "S1_verrou_retire": ("    ferme = _examen_ferme(racine, fiches, fiche)\n", "    ferme = \"\"\n", "V2"),
    "S2_version_lue_au_lieu_de_la_mere": ("fiches.items() if marque and C.cle", "fiches.items() if False and C.cle", "V3"),
    "S3_raison_dite_mais_on_continue": ('        raisons["examen_ferme"] = ferme\n        return rendre(cas=None, k="INCONNU", '
                                        'declaration_manquants=None)\n', '        raisons["examen_ferme"] = ferme\n', "V1"),
    "S4_accents_et_casse_exiges": ("        if ferme in case:\n",
                                   "        if C.MARQUE_D_EXAMEN_FERME in (f.get(C.COLONNE_DE_L_EXAMEN_FERME) or \"\"):\n", "V4"),
    "S9_jumelle_ignoree": ("not version(f) and signal(f) in signaux]", "False]", "V7"),
    "S10_fonction_ignoree": ("module, fonction, _reglages = JS.declaration_du_signal(f)",
                             "module = fonction = JS.declaration_du_signal(f)[0]", "V7"),   # recalé le 28-12-2026 (lecture unique)
    "S11_copies_des_versions_comptees": ("if not version(f) and signal(f)", "if signal(f)", "V3"),
    "S12_illisible_admis": ('CASE ILLISIBLE" if "EXAMEN" in case else ""', 'CASE ILLISIBLE" if False else ""', "V8"),
    "S5_mere_absente_copie_ignoree": ("C.cle_d_identite(marque[0])), fiche)", "C.cle_d_identite(marque[0])), {} if marque else fiche)", "V5"),
    "S8_mere_inconnue_envoyee": ("    if not refus and mere is None:\n", "    if False:\n", "V5"),
    "S6_tout_fermer": ('CASE ILLISIBLE" if "EXAMEN" in case else ""', 'CASE ILLISIBLE"', "V6"),
    "S7_marque_mal_formee_admise": ('        return "EXAMEN FERMÉ : la fiche mère ne se lit pas (%s) — dans le doute, '
                                    'l\'examen ne s\'ouvre pas" % e\n', '        return ""\n', "V5"),
    "S13_nom_ecrit_au_lieu_du_code": ("JS.lire_module_du_jour(racine)(module) or module)\n", "module)\n", "V9"),
    "S14_signal_de_la_fiche_jugee_ignore": ("signaux = {signal(fiche), signal(decide)}", "signaux = {signal(decide)}", "V9"),
    "S15_marque_perdue_admise": ("        if any(ferme in nu(t) for t in", "        if False and any(ferme in nu(t) for t in", "V10"),
    "S16_rouvert_sans_date_ni_mots": ("if re.match(C.MOTIF_D_EXAMEN_ROUVERT, case):", 'if case.startswith("EXAMEN ROUVERT"):', "V10"),
    "S17_jumelle_ferme_la_rouverte": ("if etat(decide) is None else set())", "if False else set())", "V10"),
    "S18_reexamen_compte": ('.replace("REEXAMEN", "")', "", "V11"),
}


class Arret(Exception):
    """Levée par un témoin : la porte a dépassé le verrou. ① RÔLE — arrêter là, sans rien lire. ② CONTEXTE D'APPEL — les
    témoins. ③ ENTRÉE — — ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — [rend: rien] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — — [sort: non]"""


def porte_depuis(racine, texte):
    """Fabrique la porte du juge depuis son texte. ① RÔLE — la vraie porte, ou une copie sabotée en mémoire. ② CONTEXTE
    D'APPEL — `main`. ③ ENTRÉE — `racine`, `texte`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le module. [rend: 1]
    ⑥ TRAITEMENT — compiler sous le vrai chemin : ses voisins se trouvent comme d'habitude. ⑦ UNITÉ — — ⑧ POURQUOI — aucune
    copie du dépôt. ⑨ CE QUI CLOCHE — — ⑩ EFFET — charge les modules du juge. ⑪ TERMINAISON — rend la main, ou lève.
    [sort: non]"""
    chemin = os.path.join(racine, PORTE)
    m = importlib.util.module_from_spec(importlib.util.spec_from_file_location("porte_sous_epreuve", chemin))
    exec(compile(texte, chemin, "exec"), m.__dict__)
    return m


def epreuves(P, racine, modele):
    """Joue V1 à V11 et rend leurs verdicts.

    ① RÔLE — Toutes les épreuves. ② CONTEXTE D'APPEL — `main`, une fois par porte. ③ ENTRÉE — `P` : la porte · `racine` ·
      `modele` : la fiche préparée. Le vrai registre est lu ici, avant de remplacer sa lecture.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : {nom: (vert, détail)}. [rend: 1]
    ⑥ TRAITEMENT — poser les témoins, jouer chaque cas, remettre les vrais voisins. ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — La branche et le réglage « quand jouer » sont supposés bons : ce ne sont pas eux qu'on éprouve.
    ⑩ EFFET — Remplace des fonctions le temps de l'appel. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    C, appels, registre, lignes = P.C, [], {}, []
    vraies = C.lignes_du_registre(os.path.join(racine, C.REGISTRE_DES_STRATEGIES))

    def temoin(nom):
        """Fabrique un témoin. ① RÔLE — noter un appel, puis arrêter. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — `nom`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : une fonction. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — note. ⑪ TERMINAISON — rend la main. [sort: non]"""
        def appele(*_a, **_k):
            """Le témoin. ① RÔLE — noter. ⑤ SORTIE — aucune : lève Arret. [rend: rien] [sort: non]"""
            appels.append(nom)
            raise Arret(nom)
        return appele
    poses = [(P, "_head_est_la_branche", lambda _r: (True, "")), (P.VC, "quand_jouer_de_la_chaine", lambda *_a, **_k: None),
             (C, "lire_les_fiches", lambda _r: registre),
             (C, "lignes_du_registre", lambda _chemin: lignes), (C, "identite_de_la_fiche", lambda _r, i: (i, "")),
             (P.D, "lire_la_declaration", temoin("déclaration lue")), (P, "_preparer_le_jeu", temoin("cours d'examen lus")),
             (P.TR, "preenregistrer", temoin("REGARD INSCRIT")), (P, "_jouer_les_annees_d_examen", temoin("EXAMEN JOUÉ"))]
    avant = [(o, n, getattr(o, n)) for o, n, _f in poses]
    version = lambda i, mere, **k: dict(modele, id=i, origine="%s %s E01" % (C.MARQUE_DE_MOULINETTE, mere), **k)

    def jouer(fiches, seule=None, anciennes=()):
        """Appelle la porte. ① RÔLE — un cas. ② CONTEXTE D'APPEL — V1 à V10. ③ ENTRÉE — `fiches` : le registre · `seule` :
        une fiche jugée seule, sinon l'envoi des versions · `anciennes` : les lignes remplacées, au-dessus. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : les témoins
        appelés ; la raison du verrou et le refus de l'envoi, ou None. [rend: 2] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — celui des témoins. ⑪ TERMINAISON — rend la main. [sort: non]"""
        registre.clear()
        registre.update({f["id"]: f for f in fiches})
        lignes[:] = list(anciennes) + list(fiches)
        del appels[:]
        try:
            if seule:
                rendus = {seule: P.juger_une_fiche(racine, seule, "2")}
            else:
                envoi = [f["id"] for f in fiches if f["origine"]]
                rendus = P.juger_un_envoi(racine, (modele["id"], "E01"), envoi, "2")
        except Arret:
            return list(appels), None
        return list(appels), [(r["lu"]["raisons"].get("examen_ferme", ""), (r["lu"].get("envoi") or {}).get("refus", ""),
                               r["lu"]["regard"], r["verdict"]) for r in rendus.values()]

    def verrou(fiches, f, anciennes=()):
        """Appelle le verrou seul. ① RÔLE — un cas sans la porte. ② CONTEXTE D'APPEL — V4 à V11. ③ ENTRÉE — `fiches` : les
        lignes du registre · `f` : la fiche jugée · `anciennes` : les lignes remplacées. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : la raison, ou "". [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — remplace `lignes`. ⑪ TERMINAISON — rend la main. [sort: non]"""
        lignes[:] = list(anciennes) + list(fiches)
        return P._examen_ferme(racine, {x["id"]: x for x in fiches}, f)

    def controle_du_registre(toutes):
        """V6 sur les lignes d'un registre. ① RÔLE — dire si ce que le verrou ferme s'explique. ② CONTEXTE D'APPEL — V6, deux
        fois. ③ ENTRÉE — `toutes` : les lignes, dans l'ordre. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : vert ; les
        fiches fermées. [rend: 2] ⑥ TRAITEMENT — dernière ligne par identifiant ; fermées ; C-209 non rouverte ⊂ fermées ;
        chaque fermée a une case qui parle d'examen, la sienne ou celle d'une fiche de même fonction. ⑦ UNITÉ — —
        ⑧ POURQUOI — fermer une autre stratégie est légitime. ⑨ CE QUI CLOCHE — la « même fonction » est plus large que le
        même code. ⑩ EFFET — celui de `verrou`. ⑪ TERMINAISON — rend la main. [sort: non]"""
        fiches = {x["id"]: x for x in toutes}
        fermees = {i for i, f in fiches.items() if verrou(list(fiches.values()), f, toutes)}
        parlent = [x for x in toutes if "examen" in (x.get("bloque_par") or "").lower()]
        c209 = {i for i, f in fiches.items() if os.path.basename(f.get("module_signal") or "") == os.path.basename(MODULE_C209)
                and not (f.get("bloque_par") or "").startswith("EXAMEN ROUVERT")}
        return (len(fiches) > 50 and c209 <= fermees and all(any(i == x["id"] or fiches[i]["fonction_signal"] == x["fonction_signal"]
                                                                for x in parlent) for i in fermees)), sorted(fermees)
    r, ouvre = {}, dict(modele, bloque_par="")
    try:
        for o, n, f in poses:
            setattr(o, n, f)
        a, x = jouer([modele], seule=modele["id"])
        r["V1"] = (a == [] and bool(x) and modele["id"] in x[0][0] and C.MARQUE_D_EXAMEN_FERME in x[0][0] and x[0][2] is None
                   and x[0][3] != C.MOTS_DU_VERDICT[0], "témoins appelés %s ; %s" % (a, x))
        deux = lambda case: [version("ABSORPTION-5-E01-000%d" % k, modele["id"], bloque_par=case) for k in (1, 2)]
        a, x = jouer([modele] + deux(""))
        r["V2"] = (a == [] and bool(x) and len(x) == 2 and all(y[0] and C.MARQUE_D_EXAMEN_FERME in y[1] and y[2] is None
                                                             for y in x), "témoins appelés %s ; %s" % (a, x and x[0][1][:230]))
        a3, x3 = jouer([ouvre] + deux(modele["bloque_par"]))
        r["V3"] = (a3 == ["déclaration lue"] and x3 is None, "mère sans marque, témoins appelés %s" % a3)
        dit = lambda t: verrou([], dict(modele, bloque_par=t))
        dits = {t: dit(t)[:len(C.MARQUE_D_EXAMEN_FERME)] for t in
                ("examen ferme", "stratégie à l'essai : Examen  fermé le 24-12", "à renseigner", "", "—")}
        r["V4"] = (list(dits.values()) == [C.MARQUE_D_EXAMEN_FERME] * 2 + [""] * 3, str(dits))
        fille = dict(modele, id="FILLE-A-LA-MAIN", bloque_par="")
        autres = [dict(fille, id="AUTRE-FONCTION", fonction_signal="une_autre"),
                  dict(fille, id="AUTRE-MODULE", module_signal="programmes/MODULE_SIGNAL_RSI_REBOND.py"),
                  dict(fille, id="SANS-SIGNAL", module_signal="", fonction_signal="")]
        tout = [modele, fille] + autres
        a7, x7 = jouer([ouvre, dict(modele, id="JUMELLE-MARQUEE")] + deux(""))
        libres = [f["id"] for f in autres if not verrou(tout, f)]
        rf = verrou(tout, fille)
        r["V7"] = (modele["id"] in rf and C.MARQUE_D_EXAMEN_FERME in rf and a7 == [] and bool(x7)
                   and all("JUMELLE-MARQUEE" in y[0] for y in x7) and len(libres) == 3
                   and verrou(autres + [dict(autres[2], id="M", bloque_par=modele["bloque_par"])], autres[2]) == "",
                   "fille : %s ; envoi : témoins %s ; restent ouvertes %s" % (rf[:110], a7, libres))
        flous = {t: dit(t) for t in ("L'EXAMEN EST FERMÉ", "EXAMEN-FERMÉ", "EXAMENS FERMÉS", "EXAMEN BLOQUÉ",
                                     "NE PAS INSCRIRE AVANT D'AVOIR BLOQUÉ L'EXAMEN AUTOMATIQUE ; A-1645")}
        r["V8"] = (all("ILLISIBLE" in y and "pour fermer, « %s »" % C.MARQUE_D_EXAMEN_FERME in y for y in flous.values()),
                   "%d textes refusés ; par exemple : %s" % (sum(map(bool, flous.values())), dit("EXAMEN BLOQUÉ")))
        a5, x5 = jouer(deux(modele["bloque_par"]))
        libre = verrou([], deux("")[0])
        # LA PORTE D'ENVOI, mère absente et aucune marque : tout ce qui précède est supposé bon, l'envoi doit s'arrêter seul
        garde = [(o, n, getattr(o, n)) for o, n in ((P, "_avant_le_regard"), (P, "_refus_de_l_envoi"), (P, "_rendre"),
                                                    (C, "identite_de_la_fiche"))]
        connus = {f["id"] for f in deux("")}
        try:
            P._avant_le_regard = lambda _r, _v, _c, _m, etat: etat.update(decl=dict(annees_d_examen="", bareme=""), fiche={})
            P._refus_de_l_envoi = lambda *_a: ("", {v: ("x", "y") for v in connus})
            P._rendre = lambda etat, _entrees: {"lu": etat["lu"], "verdict": ""}
            C.identite_de_la_fiche = lambda _r, i: (i, "") if i in connus else (None, "absente")
            P.JS.empreinte_des_reglages, vraie = (lambda *_a: ("x", "")), P.JS.empreinte_des_reglages
            try:
                a6, x6 = jouer(deux(""))
            finally:
                P.JS.empreinte_des_reglages = vraie
        finally:
            for o, n, f in garde:
                setattr(o, n, f)
        mal = verrou([], dict(modele, origine=C.MARQUE_DE_MOULINETTE + " TROIS MOTS ICI", bloque_par=""))
        r["V5"] = (a5 == [] and bool(x5) and all(y[0] for y in x5) and libre == "" and a6 == [] and bool(x6)
                   and all("mère de l'envoi inconnue" in y[1] for y in x6) and "ne se lit pas" in mal,
                   "mère absente, version marquée : témoins %s, fermée ; non marquée : verrou %r, témoins %s, refus de "
                   "l'envoi « %s » ; marque mal formée : %s" % (a5, libre, a6, x6 and x6[0][1][:60], mal[:60]))
        v6, fermees = controle_du_registre(vraies)
        autre = dict([x for x in vraies if x["id"] == "FORCE-REL-252"][-1], bloque_par="EXAMEN FERMÉ (fermée exprès, épreuve)")
        v6b, fermees_b = controle_du_registre(vraies + [autre])
        prete = verrou(vraies + [modele], modele)
        r["V6"] = (v6 and v6b and "FORCE-REL-252" in fermees_b and bool(prete),
                   "%d fiches au vrai registre, fermées %s ; FORCE-REL-252 fermée exprès : %s ; fiche préparée fermée : %s"
                   % (len({x["id"] for x in vraies}), fermees, fermees_b, bool(prete)))
        # V9 — LE CODE, pas le nom ; et le signal de la fiche jugée, pas seulement celui de sa mère
        with tempfile.TemporaryDirectory() as dossier:
            copie = os.path.join(dossier, "MODULE_RECOPIE.py")
            with open(MODULE_C209, encoding="utf-8") as h, open(copie, "w", encoding="utf-8") as g:
                g.write(h.read() + "\n# un commentaire de plus\n")
            ecrits = {ch: verrou([modele, dict(fille, module_signal=ch)], dict(fille, module_signal=ch))
                      for ch in ("./" + MODULE_C209, MODULE_C209.replace("/", "//"), copie)}
        oui = "EXAMEN ROUVERT (Jean-Luc, 05-01-2027 à 10h, « on ouvre »)"
        etrangere = dict(version("V-ETRANGERE", "AUTRE-MODULE"), bloque_par="")
        adoptees = [verrou([modele, dict(autres[1], bloque_par=t), etrangere], etrangere) for t in ("", oui)]
        r["V9"] = (all(modele["id"] in y for y in list(ecrits.values()) + adoptees),
                   "chemins %s ; version d'une autre mère, sans marque puis rouverte : %s"
                   % ([bool(y) for y in ecrits.values()], [y[:60] for y in adoptees]))
        # V10 — ouvrir est un geste écrit
        muette = dict(modele, bloque_par="À L'ESSAI : années de réglage seulement")
        perdues = [verrou([f], f, [modele]) for f in (ouvre, muette)] + [verrou([ouvre], ouvre, [modele, dict(modele, bloque_par=oui)])]
        a10, x10 = jouer([ouvre] + deux(""), anciennes=[modele])
        rouverte = dict(modele, bloque_par=oui)
        a11, x11 = jouer([rouverte, dict(modele, id="JUMELLE-MARQUEE")] + deux(""), anciennes=[modele])
        ratees = [verrou([f], f, [modele]) for f in (dict(modele, bloque_par=t) for t in (
            "EXAMEN ROUVERT", "EXAMEN ROUVERT (Jean-Luc)", "EXAMEN ROUVERT (Jean-Luc, date, mots)", "EXAMEN ROUVERT (Jean-Luc, 05-01-2027, )",
            "l'" + oui, oui + " ; EXAMEN FERMÉ"))]
        r["V10"] = (all("MARQUE PERDUE" in y for y in perdues) and a10 == [] and bool(x10) and all("MARQUE PERDUE" in y[0] for y in x10)
                    and a11 == ["déclaration lue"] and x11 is None and all(ratees),
                    "marque perdue : %s ; envoi : témoins %s ; rouverte, jumelle fermée : témoins %s ; ouvertures mal écrites "
                    "refusées : %d sur %d" % (perdues[0][:60], a10, a11, sum(map(bool, ratees)), len(ratees)))
        # V11 — « réexamen » est un autre mot
        phrases = [dict(modele, bloque_par=t) for t in ("Attend le réexamen du barème", "Le réexamen ferme la question du barème")]
        genees = [verrou([f, fille], g) for f in phrases for g in (f, fille)]
        r["V11"] = (not any(genees), "%d cas, gênés : %s" % (len(genees), [y[:80] for y in genees if y] or "aucun"))
    finally:
        for o, n, f in avant:
            setattr(o, n, f)
    return r


def main(argv):
    """Joue les épreuves, puis les sabotages sur demande.

    ① RÔLE — Le point d'entrée. ② CONTEXTE D'APPEL — La ligne de commande. ③ ENTRÉE — `argv` : la racine, `--saboter`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code de sortie. [rend: 1]
    ⑥ TRAITEMENT — lire la porte et la fiche préparée ; jouer ; saboter en mémoire. ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — lit des fichiers. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1 or not os.path.isfile(os.path.join(args[0], PORTE)):
        print("USAGE : <racine du dépôt> [--saboter]")
        return 2
    racine = os.path.abspath(args[0])
    os.chdir(racine)
    sys.path.insert(0, os.path.join(racine, "programmes"))
    with open(PORTE, encoding="utf-8") as h:
        texte = h.read()
    with open(FICHE, encoding="utf-8", newline="") as h:
        modele = list(csv.DictReader(h))[0]
    r = epreuves(porte_depuis(racine, texte), racine, modele)
    for n, (ok, d) in r.items():
        print("  %s %s — %s" % ("VERT  " if ok else "ROUGE ", n, d))
    rouges, muets = [n for n, (ok, _d) in r.items() if not ok], []
    print("== Z0 : %d épreuves, %d rouge(s)" % (len(r), len(rouges)))
    if "--saboter" in argv and not rouges:
        for nom, (avant, apres, vise) in SABOTAGES.items():
            if texte.count(avant) != 1:
                print("== %s : ANCRE TROUVÉE %d FOIS — l'épreuve ne peut pas tourner" % (nom, texte.count(avant)))
                return 2
            s = epreuves(porte_depuis(racine, texte.replace(avant, apres)), racine, modele)
            vus = [n for n, (ok, _d) in s.items() if not ok]
            print("== %s : rouges %s (visé %s) → %s" % (nom, vus, vise, "MORD" if vise in vus else "NE MORD PAS"))
            if vise not in vus:
                muets.append(nom)
        print("== %d sabotages, %d muet(s)" % (len(SABOTAGES), len(muets)))
    print("VERDICT : %s" % ("conforme" if not rouges and not muets else "ÉCHEC · rouges %s · muets %s" % (rouges, muets)))
    return 1 if rouges or muets else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
