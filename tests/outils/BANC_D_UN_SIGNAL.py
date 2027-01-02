#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""BANC_D_UN_SIGNAL.py — Ven 01-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Les épreuves communes aux sept modules de signal du 01-01-2027 (ceux qui n'achètent pas une baisse). Chaque
épreuve ne décrit que ce qui lui est propre : ses réglages, son calcul lent, ses cas à la main, ses sabotages.
Les vrais cours sont ceux du témoin des 20 ans, COUPÉS AU 12-10-2018, dernière séance avant l'examen (R-505).

LES ÉPREUVES, jouées pour chaque réglage
  E1 vrais cours : le module rend les signaux d'un calcul lent, écrit dans l'épreuve, sur une table rangée par séance.
  E2 vrais cours : le nombre d'achats et leur liste (par son empreinte) sont ceux figés dans l'épreuve.
  E3 à la main : les cas de l'épreuve, dont un sur de vraies lignes de cours (R-732).
  E4 pas d'avenir et mémoire : tous les cours coupés un soir et la série réduite à la mémoire déclarée donnent la même
     décision ce soir-là, sur des soirs répartis et des soirs de signal.
  E5 les banques de R-204 : les clés exclues sont celles du référentiel ; aucune ne signale, chacune signalerait sans cela.
  E6 composition du jour : aucun signal un soir où l'action n'est pas dans l'indice, alors qu'il y en aurait sans ce contrôle.
  E7 refus : réglages, dates, cours, marché mal formés → ValueError ; le juge accepte la fiche.

① RÔLE — Voir le sens. ② CONTEXTE D'APPEL — Chargé par les sept épreuves. ③ ENTRÉE — Voir `jouer`. ④ CONDITIONS D'ENTRÉE — Le
témoin des 20 ans et le référentiel sont dans la copie. ⑤ SORTIE — Le module expose `jouer`, `table`, `marche_de` et `jours`.
[rend: 4] ⑥ TRAITEMENT — — ⑦ UNITÉ — Euros, séances. ⑧ POURQUOI — Sept fois le même banc divergeraient (R-708).
⑨ CE QUI CLOCHE — Le calcul lent est du même auteur que le module ; les empreintes de E2 ont été prises APRÈS l'accord de E1,
elles gardent contre un changement futur et ne prouvent rien de plus. ⑩ EFFET — Lit seulement. ⑪ TERMINAISON — Boucles bornées.
[sort: non]
"""
import hashlib
import importlib.util
import json
import os
import sys

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("epreuve_retour_moyenne", os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "EPREUVES_DU_SIGNAL_RETOUR_MOYENNE_Jeu_24-12-2026.py"))
COMMUN = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(COMMUN)
FIN = COMMUN.FIN
FENETRES = "programmes/MODULE_SIGNAL_FENETRES.py"
PLANTAGE = "PLANTAGE"          # début du détail d'une épreuve qui n'a pas pu finir
R204 = ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]


def jours(n, debut=0):
    """Rend n dates de séances inventées, 28 par mois. ① RÔLE — cas à la main. ② CONTEXTE D'APPEL — les épreuves.
    ③ ENTRÉE — `n` · `debut` : combien en sauter. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste. [rend: 1]
    ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    return ["%04d-%02d-%02d" % (2001 + k // 336, 1 + k // 28 % 12, 1 + k % 28) for k in range(debut, debut + n)]


def marche_de(J, jeu, passages=None):
    """Rend la vue du juge sur un jeu inventé. ① RÔLE — cas à la main. ② CONTEXTE D'APPEL — les épreuves. ③ ENTRÉE — `J` : le
    juge · `jeu` : {action : séances} · `passages` : {action : [(entrée, sortie)]} ou None. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une `VueDuMarche`. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    return J.VueDuMarche(jeu, sorted(jeu), None if passages is None else {"passages": passages})


def table(cours, seances):
    """Range chaque action en une case par séance de la bourse, vide sans cours, effacée avant chaque long trou.

    ① RÔLE — La matière du calcul lent. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — `cours` : {action : séances} · `seances` : le
    calendrier. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : {action : (cases, debut)} ; `debut[k]` est la première case
    lisible au soir k. [rend: 1] ⑥ TRAITEMENT — plus de 20 cases vides entre deux cours : le passé repart de là.
    ⑦ UNITÉ — séances. ⑧ POURQUOI — la règle de la vue du juge, réécrite sans elle. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend. [sort: non]
    """
    rang, rendu = {d: k for k, d in enumerate(seances)}, {}
    for v, s in cours.items():
        cases, debut, vides, ici = [None] * len(seances), [], 0, 0
        for b in s:
            cases[rang[b["date"]]] = b
        for k, b in enumerate(cases):
            vides = vides + 1 if b is None else vides
            if b is not None:
                ici = k if vides > 20 else ici
                vides = 0
            debut.append(ici)
        rendu[v] = (cases, debut)
    return rendu


def _lents(cas, tab, dans, seances):
    """Rend les signaux du calcul lent. ① RÔLE — la référence de E1. ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — `cas` : un
    réglage éprouvé · `tab` : voir `table` · `dans` : l'appartenance à l'indice · `seances`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : l'ensemble des (jour, action). [rend: 1] ⑥ TRAITEMENT — l'état lent de chaque soir, puis la même
    règle d'achat, écrite autrement : tout l'état d'abord, le passage ensuite. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    r, rendu = cas["reglages"], set()
    if "lent_marche" in cas:
        return cas["lent_marche"]({v: t for v, t in tab.items() if v not in r["exclues"]}, dans, seances, r)
    for v, (cases, debut) in tab.items():
        if v in r["exclues"]:
            continue
        etats = cas["lent"](cases, debut, seances, r)
        for k, e in enumerate(etats):
            if e is True and dans(v, seances[k]) and (r.get("achat", cas.get("achat", "etat")) == "etat"
                                                      or (k and etats[k - 1] is False)):
                rendu.add((seances[k], v))
    return rendu


def _fiche(module, cas):
    """Rend les cases du registre que le juge lit. ① RÔLE — éprouver avant l'inscription. ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `module` : son chemin · `cas`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : un dictionnaire. [rend: 1]
    ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — la fiche n'est pas encore au registre. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend. [sort: non]
    """
    return {"id": cas["fiche"], "entree": "Open J+1", "donnees_demandees": "cours + cours de toutes les valeurs",
            "module_signal": module, "fonction_signal": cas["fonction"],
            "reglages_signal": json.dumps(cas["reglages"], ensure_ascii=False)}


def _jouee(nom, epreuve, r):
    """Joue une épreuve et range son résultat ; un plantage la rend ROUGE, à son nom, au lieu d'arrêter le banc.

    ① RÔLE — Dire QUELLE épreuve ne finit pas. ② CONTEXTE D'APPEL — `_eprouver`, une fois par épreuve. ③ ENTRÉE — `nom` ·
    `epreuve` : une fonction sans argument qui rend (tenu, détail) · `r` : les résultats, complétés ici. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai si l'épreuve a fini. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — Contrôleur 2, D9 ②
    (01-01-2027) : un seuil de présence changé faisait planter tout le banc, sans dire quelle épreuve. ⑨ CE QUI CLOCHE — Le
    détail commence par PLANTAGE : `jouer` s'en sert pour ne pas compter un plantage comme la dent d'un sabotage.
    ⑩ EFFET — complète `r`. ⑪ TERMINAISON — rend. [sort: non]
    """
    try:
        r[nom] = epreuve()
        return True
    except Exception as e:
        r[nom] = (False, "%s %s : %s" % (PLANTAGE, type(e).__name__, e))
        return False


def _eprouver(code, module, cas, mains, refus, monde, racine, coupes, commun=None):
    """Joue E1 à E7 pour un réglage, sur un texte de module. ① RÔLE — toutes les épreuves. ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `code` : le texte · `module` : son chemin · `cas` · `mains`, `refus` : voir `jouer` · `monde` : ce que `jouer` a
    lu · `racine` · `coupes` : combien de soirs coupés de chaque sorte · `commun` : un texte saboté de
    MODULE_SIGNAL_FENETRES, ou None. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur :
    {nom : (tenu, détail)}. [rend: 1] ⑥ TRAITEMENT — voir l'en-tête. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — exécute le texte. ⑪ TERMINAISON — rend, ou lève. [sort: non]
    """
    J, cours, lecture, mnemo, seances, dans, vue, lents = (monde[c] for c in (
        "J", "cours", "lecture", "mnemo", "seances", "dans", "vue", "lents"))
    m = {"__file__": os.path.join(racine, module)}
    exec(compile(code, module, "exec"), m)
    if commun is not None:
        exec(compile(commun, FENETRES, "exec"), m["F"].__dict__)
    # UNE VUE NEUVE PAR TEXTE : un classement rangé dans la vue par le module juste servirait au module saboté, et E1 resterait
    # verte (vu le 01-01-2027 sur les actions calmes). Seul le calendrier, calculé par un module jamais saboté, est gardé.
    gardes = {c: x for c, x in vue._faits.items() if c[0] == "seances_du_marche"}
    monde["vue"] = vue = J.VueDuMarche(cours, sorted(cours), lecture)
    vue._faits.update(gardes)
    f, regles, r = m[cas["fonction"]], cas["reglages"], {}
    lus = set()

    def e1():
        """E1 : voir l'en-tête."""
        lus.update({(x[g["i"]]["date"], v) for v, s in cours.items() for x in J.couper_aux_trous(s, lecture["trous"].get(v, []))
               for g in f(x, vue.pour(v), **regles)})
        attendus = lents[cas["fiche"]]
        ecarts = sorted(lus ^ attendus)
        return (bool(lus) and not ecarts, "%d signaux du module, %d du calcul lent, "
                                                            "%d écart(s) %s" % (len(lus), len(attendus), len(ecarts), ecarts[:2]))
    if not _jouee("E1 vrais cours : les signaux du calcul lent", e1, r):
        return r                                             # sans les signaux du module, rien d'autre ne peut se jouer
    attendus = lents[cas["fiche"]]

    def e2():
        """E2 : voir l'en-tête."""
        suivante = dict(zip(seances, seances[1:]))
        achats = sorted("%s %s" % (j, v) for j, v in lus if j in suivante and dans(v, suivante[j]))
        e = hashlib.sha256("\n".join(achats).encode("utf-8")).hexdigest()[:16]
        return ((len(achats), e) == cas["achats"], "%d achats du %s au %s, empreinte %s" % (
            len(achats), achats[0][:10] if achats else "—", achats[-1][:10] if achats else "—", e))

    def e3():
        """E3 : voir l'en-tête."""
        x = mains(m, J, cours)
        faux = [(n, lu) for n, lu, voulu in x if lu != voulu]
        return (bool(x) and not faux, "%d cas ; faux : %s" % (len(x), faux or "aucun"))

    def e4():
        """E4 : voir l'en-tête."""
        memoire, faux, vus, oui = m["memoire_" + cas["fonction"]](**regles), [], 0, 0
        marques = sorted({j for j, _v in attendus})
        for j in sorted({l[q * len(l) // coupes] for l in (seances, marques) if l for q in range(coupes)}):
            coupe = {v: [b for b in s if b["date"] <= j] for v, s in cours.items()}
            coupe = {v: s for v, s in coupe.items() if s}
            vc = J.VueDuMarche(coupe, sorted(coupe), lecture)
            for v, s in coupe.items():
                if s[-1]["date"] == j:
                    court = s[-memoire:]
                    vus, oui = vus + 1, oui + ((j, v) in lus)
                    if any(g["i"] == len(court) - 1 for g in f(court, vc.pour(v), **regles)) != ((j, v) in lus):
                        faux.append((j, v))
        return (vus > 15 * coupes and oui > 0 and not faux, "%d décisions coupées dont %d achats, "
                                                  "%d écart(s) %s" % (vus, oui, len(faux), faux[:2]))

    def e5():
        """E5 : voir l'en-tête."""
        banques = sorted(mnemo[c] for c in ("BNP", "GLE", "ACA", "CS"))
        sans = {v: len(f(cours[v], vue.pour(v), **dict(regles, exclues=[], **cas.get("large", {})))) for v in banques}
        avec = [v for v in banques if f(cours[v], vue.pour(v), **dict(regles, **cas.get("large", {})))]
        return (sorted(regles["exclues"]) == banques and not avec and all(sans.values()),
                                   "sans l'exclusion %s ; avec %s" % (sans, avec))

    def e6():
        """E6 : voir l'en-tête."""
        hors = [x for x in lus if not dans(x[1], x[0])]
        libre = J.VueDuMarche(cours, sorted(cours), None)
        plus = sum(1 for v in ("NOKIA", "SORTIE60", "TEP") if v in cours for g in f(cours[v], libre.pour(v), **regles)
                   if not dans(v, cours[v][g["i"]]["date"]))
        return (not hors and plus > 0, "%d signal hors de l'indice ; %d sans le contrôle" % (len(hors), plus))

    def e7():
        """E7 : voir l'en-tête."""
        j5 = jours(5)
        a = [{"date": d, "open": 9.0, "high": 9.0, "low": 9.0, "close": 9.0, "volume": 5} for d in j5]
        va = marche_de(J, {"A": a}).pour("A")
        mal = lambda c, q: [dict(b, **{c: q}) if k == 1 else b for k, b in enumerate(a)]
        essais = {"réglage %s" % q: (lambda q=q: f(a, va, **dict(regles, **q))) for q in refus + [
            {"exclues": "AXA"}, {"exclues": ["B", "B"]}] + [{"presence": p} for p in (0.2, True, "1") if "presence" in regles]}
        essais.update({"marché absent": lambda: f(a, None, **regles), "ordre inverse": lambda: f(a[::-1], va, **regles),
                       "date en double": lambda: f(a + a[-1:], va, **regles), "mémoire": lambda: m["memoire_" + cas["fonction"]](
                           **dict(regles, **refus[0])),
                       "fiche sans les autres valeurs": lambda: J.signal_de_la_fiche(racine, dict(_fiche(module, cas),
                                                                                                  donnees_demandees="cours"))})
        for champ, q in (("close", 0), ("close", float("nan")), ("close", ""), ("close", -1)):
            essais["%s %r" % (champ, q)] = lambda s=mal(champ, q): f(s, marche_de(J, {"A": s}).pour("A"), **regles)
        admis = [n for n, g in essais.items() if not COMMUN.leve(g)]
        bon = not COMMUN.leve(lambda: J.signal_de_la_fiche(racine, _fiche(module, cas))) and J.manques_du_jeu(_fiche(module, cas)) == []
        return (not admis and bon, "%d refus attendus, admis à tort : %s ; fiche admise par le juge : %s" % (
            len(essais), admis or "aucun", bon))

    for nom, epreuve in (("E2 vrais cours : les achats figés", e2), ("E3 à la main", e3), ("E4 pas d'avenir, mémoire déclarée", e4),
                         ("E5 banques exclues", e5), ("E6 composition du jour", e6), ("E7 refus", e7)):
        _jouee(nom, epreuve, r)
    return r


def jouer(argv, doc, module, les_cas, mains, refus, sabotages, coupes=20):
    """La ligne de commande d'une épreuve de signal.

    ① RÔLE — Lire, éprouver, saboter, conclure. ② CONTEXTE D'APPEL — `main` des sept épreuves. ③ ENTRÉE — `argv` : <racine>
    [--saboter] · `doc` : le texte d'usage · `module` : chemin relatif · `les_cas` : la liste des réglages éprouvés, chacun
    {"fiche", "fonction", "reglages", "achats": (nombre, empreinte), "lent" ou "lent_marche"} · `mains` : (module, juge, cours)
    → [(nom, obtenu, attendu)] · `refus` : des réglages faux, par fonction ou en une liste · `sabotages` : {nom : (texte,
    remplaçant, épreuve visée, fiche)}, avec « commun » en cinquième quand le texte est celui de MODULE_SIGNAL_FENETRES · `coupes` : voir `_eprouver`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage. [rend: 1]
    ⑥ TRAITEMENT — Si la fiche est déjà au registre, ses réglages doivent être ceux d'ici. Un sabotage doit trouver son texte
    UNE fois et faire rougir l'épreuve VISÉE ; un plantage ne compte pas, et il est nommé. ⑦ UNITÉ — —
    ⑧ POURQUOI — Un sabotage vu ailleurs que prévu ne prouve pas l'épreuve qu'il vise. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Imprime. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1:
        print(doc)
        return 2
    racine = os.path.abspath(pos[0])
    J, cours, lecture, mnemo = COMMUN.lire_les_cours(racine)
    import CONTRATS_DES_FICHIERS as C
    seances = [d for d in lecture["seances"] if d <= FIN]
    dans = lambda v, j: J.dans_l_indice(lecture["passages"].get(v, []), j)
    tab, mauvais = table(cours, seances), []
    monde = {"J": J, "cours": cours, "lecture": lecture, "mnemo": mnemo, "seances": seances, "dans": dans,
             "vue": J.VueDuMarche(cours, sorted(cours), lecture), "lents": {}}
    registre = C.fiches_du_registre(os.path.join(racine, C.REGISTRE_DES_STRATEGIES))
    with open(os.path.join(racine, module), encoding="utf-8") as fh:
        code = fh.read()
    des_refus = lambda cas: refus[cas["fonction"]] if isinstance(refus, dict) else refus
    for cas in les_cas:
        monde["lents"][cas["fiche"]] = _lents(cas, tab, dans, seances)
        inscrite = registre.get(cas["fiche"])
        print("fiche %s : %s %s ; %d actions, dernière séance lue %s ; %s" % (
            cas["fiche"], cas["fonction"], json.dumps(cas["reglages"], ensure_ascii=False), len(cours),
            max(s[-1]["date"] for s in cours.values()), "au registre" if inscrite and inscrite["module_signal"]
            else "au registre, sans module de signal" if inscrite else "pas encore au registre"), flush=True)
        if inscrite and inscrite["module_signal"] and (json.loads(inscrite["reglages_signal"]), inscrite["fonction_signal"], inscrite["module_signal"]) != (
                cas["reglages"], cas["fonction"], module):
            print("  ROUGE la fiche du registre n'a pas les réglages éprouvés ici")
            mauvais.append(cas["fiche"])
        for nom, (tenu, detail) in _eprouver(code, module, cas, mains, des_refus(cas), monde, racine, coupes).items():
            print("  %s %s — %s" % ("VERT " if tenu else "ROUGE", nom, detail), flush=True)
            mauvais += [] if tenu else ["%s %s" % (cas["fiche"], nom)]
    with open(os.path.join(racine, FENETRES), encoding="utf-8") as fh:
        fenetres = fh.read()
    for nom, (avant, apres, vise, fiche, *ou) in sabotages.items() if "--saboter" in argv else ():
        texte = fenetres if ou else code
        if texte.count(avant) != 1:
            raise ValueError("%s : texte trouvé %d fois" % (nom, texte.count(avant)))
        texte = texte.replace(avant, apres)
        cas = next(c for c in les_cas if c["fiche"] == fiche)
        try:
            rouges = [n.split()[0] + (" (plantage)" if d.startswith(PLANTAGE) else "") for n, (tenu, d) in _eprouver(code if ou else texte, module, cas, mains, des_refus(cas), monde,
                                                                 racine, min(coupes, 12), texte if ou else None).items() if not tenu]
        except Exception as e:
            rouges = ["PLANTAGE %s : %s" % (type(e).__name__, e)]
        print("  %s %s — visé %s, rouges %s" % ("MORD       " if vise in rouges else "NE MORD PAS", nom, vise, " · ".join(rouges)),
              flush=True)
        mauvais += [] if vise in rouges else [nom]
    print("VERDICT : %s" % ("conforme" if not mauvais else "NON CONFORME %s" % mauvais))
    return 1 if mauvais else 0
