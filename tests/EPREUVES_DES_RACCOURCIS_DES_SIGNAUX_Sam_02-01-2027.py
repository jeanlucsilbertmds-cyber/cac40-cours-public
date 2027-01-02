#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_RACCOURCIS_DES_SIGNAUX_Sam_02-01-2027.py — Sam 02-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Le 02-01-2027, l'épreuve « un signal ne voit pas l'avenir » a dépassé son délai sur GitHub (DR-2). Les signaux lents
ont reçu des RACCOURCIS : programmes/MODULE_SIGNAL_FENETRES.py déduit la liste des séances d'un soir de celle de la veille, et ne lit
pas le marché aux soirs que les seuls cours de l'action écartent ; MODULE_SIGNAL_INDICATEURS ne calcule un CCI que s'il sert. Un
raccourci ne doit changer AUCUN signal : chaque épreuve confronte ici le calcul avec raccourci au même calcul sans lui.
Les marchés sont TIRÉS AU HASARD (graines écrites), pleins de ce que les vrais cours ont rarement : cours absents, longs trous,
entrées et sorties de l'indice, égalités, volumes nuls. Les vrais cours sont joués par les épreuves de chaque module (leur E1).

USAGE
    python3 -B tests/EPREUVES_DES_RACCOURCIS_DES_SIGNAUX_Sam_02-01-2027.py <racine> [--saboter]

LES ÉPREUVES
  R1 le calendrier déduit de la veille est celui du calcul entier, et il sert souvent.
  R2 chaque signal rend les mêmes soirs avec et sans raccourci, et le raccourci écarte des soirs.
  R3 à la main : une fenêtre de 30 séances qui contient 49 cours de l'action, par-dessus un long trou ; le raccourci doit renoncer.
  R4 RIEN N'EST GARDÉ D'UN APPEL À L'AUTRE : le même signal joué deux fois, la vue remise à neuf entre les deux, relit autant le marché.
     Sinon un résultat calculé sur une série coupée resservirait à la série entière, et l'épreuve d'arrivée ne verrait plus l'avenir.
  R5 le CCI et le CMF demandés séance par séance sont ceux de la colonne entière.
LES SABOTAGES (--saboter) — chacun change un module en mémoire ; l'épreuve NOMMÉE doit rougir.

① RÔLE — Voir le sens. ② CONTEXTE D'APPEL — À la main, ou par la certification. ③ ENTRÉE — `<racine>`. ④ CONDITIONS D'ENTRÉE — Les
modules de signal et le juge sont dans la copie. ⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage
muet · 2 usage. ⑥ TRAITEMENT — Voir les épreuves. ⑦ UNITÉ — Séances. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — Des marchés inventés ;
même auteur que les raccourcis. ⑩ EFFET — Lit seulement. ⑪ TERMINAISON — Boucles bornées. [sort: oui — code]
"""
import datetime
import importlib.util
import os
import random
import sys

sys.dont_write_bytecode = True
TOUS = {"presence": 0.7, "exclues": []}
# (module, fonction, réglages courts)
SIGNAUX = [
    ("PLUS_HAUT", "signaux_plus_haut", dict(TOUS, nombre=8, mesure="cloture", calme=0)),
    ("PLUS_HAUT", "signaux_plus_haut", dict(TOUS, nombre=8, mesure="plus_haut", calme=3)),
    ("CROISEMENT_MOYENNES", "signaux_croisement_moyennes", dict(TOUS, courte=3, longue=12)),
    ("DRAPEAU", "signaux_drapeau", {"mat": 3, "pause": 3, "hausse": 0.02, "ecart": 0.05, "exclues": []}),
    ("VOLUME_EXCEPTIONNEL", "signaux_volume_exceptionnel", dict(TOUS, periode=10, part=0.3, fois=0, hausse=0, tendance=0, echeances="gardees")),
    ("VOLUME_EXCEPTIONNEL", "signaux_volume_exceptionnel", dict(TOUS, periode=10, part=0, fois=1.2, hausse=0.01, tendance=8, echeances="ecartees")),
    ("ELAN", "signaux_macd", dict(TOUS, rapide=2, lente=4, signal=2, chauffe=12)),
    ("ELAN", "signaux_macd_flux", dict(TOUS, rapide=2, lente=4, signal=2, flux=3, seuil_flux=0, tendance=10, achat="passage", chauffe=20)),
    ("ELAN", "signaux_tsi_accumulation", dict(TOUS, longue=3, courte=2, flux=3, seuil_flux=0, tendance=10, achat="passage", chauffe=20)),
    ("ELAN", "signaux_tsi_accumulation", dict(TOUS, longue=3, courte=2, flux=3, seuil_flux=0, tendance=10, achat="etat", chauffe=20)),
    ("ELAN", "signaux_adx_hausse", dict(TOUS, periode=3, recul=3, seuil=25, achat="passage", chauffe=12)),
]
# nom : (module, texte, remplaçant, épreuve qui doit rougir)
SABOTAGES = {
    "S1 membres changés, liste déduite quand même": ("FENETRES", """ and (
                    recents.keys() == _membres_du_soir(marche, soir))""", "", "R1"),
    "S2 séance sautée entre deux soirs": ("FENETRES", 's[0]["date"] <= soir', "True", "R1"),
    "S3 liste déduite trop longue": ("FENETRES", "> soir}))[-nombre:]", "> soir}))", "R1"),
    "S4 long trou ignoré": ("FENETRES", "j - hier < JOURS_D_UN_LONG_TROU", "True", "R3"),
    "S5 fenêtre pleine oubliée": ("FENETRES", "range(mini, min(nombre, k + 1) + 1)", "range(mini, max(mini + 1, min(nombre, k + 1)))", "R2"),
    "S6 la veille prise pour ce soir": ("FENETRES", "possibles(k - 1)[1]", "possibles(k)[1]", "R2"),
    "S7 calendrier gardé d'un appel à l'autre": (
        "FENETRES", 'return marche.une_fois(("seances_du_marche", jour, nombre), calculer)',
        'return _COMMUN.__dict__.setdefault("garde", {}).setdefault((jour, nombre), None) or _COMMUN.garde.__setitem__('
        '(jour, nombre), calculer()) or _COMMUN.garde[jour, nombre]', "R4"),
    "S8 plus haut cherché trop loin": ("PLUS_HAUT", "[k - exiges:k])", "[max(0, k - nombre - calme - 3):k])", "R2"),
    "S9 bornes des deux moyennes échangées": ("CROISEMENT_MOYENNES", "return c_haut >= l_bas, c_bas <= l_haut", "return c_bas >= l_haut, c_haut <= l_bas", "R2"),
    "S10 pied du mât trop près": ("DRAPEAU", "k - pause - mat):k - pause]", "k - pause - 1):k - pause]", "R2"),
    "S11 pause trop serrée": ("DRAPEAU", "ecart * c[-1] * (1 + F.LARGE)", "0.8 * ecart * c[-1]", "R2"),
    "S12 rang du volume trop sévère": ("VOLUME_EXCEPTIONNEL", "<= part * periode + F.LARGE", "<= part * periode - 2", "R2"),
    "S13 condition fausse prise pour inconnue": ("ELAN", "            return False, True\n", "            return False, False\n", "R2"),
    "S14 repère de l'ADX trop haut": ("ELAN", "return min(c), max(c)", "return max(c), max(c)", "R2"),
    "S15 une séance de moins dans le CCI": ("INDICATEURS", 'self.s["seances"][t - self.n + 1:t + 1]', 'self.s["seances"][min(t, t - self.n + 2):t + 1]', "R5"),
    "S16 CCI sans arrondi": ("INDICATEURS", "_arrondir(x)\n        return self", "x\n        return self", "R5"),
}


def jours(n):
    """Rend n jours ouvrés depuis le 03-01-2000. ① RÔLE — des séances inventées, à de vraies dates : un long trou se voit en jours.
    ② CONTEXTE D'APPEL — `marche_au_hasard`, `eprouver`. ③ ENTRÉE — `n`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste.
    [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    d0 = datetime.date(2000, 1, 3)
    return [(d0 + datetime.timedelta(days=k // 5 * 7 + k % 5)).isoformat() for k in range(n)]


def marche_au_hasard(J, graine):
    """Invente un marché difficile. ① RÔLE — la matière de R1, R2, R4 et R5. ② CONTEXTE D'APPEL — `eprouver`. ③ ENTRÉE — `J` : le
    juge · `graine`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : {action : séances} ; une fonction qui rend une vue neuve.
    [rend: 2] ⑥ TRAITEMENT — quatre actions, 160 séances ; des cours absents (de 1 à 12 %), un long trou une fois sur deux, une
    absence de l'indice une fois sur deux ; cours arrondis au dixième, pour des égalités ; un volume sur vingt nul. ⑦ UNITÉ — euros.
    ⑧ POURQUOI — voir le sens. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    h, d, cours, passages = random.Random(graine), jours(160), {}, {}
    for v in "ABCD":
        absent, trou, prix, s = h.choice((0.01, 0.04, 0.12)), h.randrange(20, 120) if h.random() < 0.5 else 999, 20.0, []
        for k, jour in enumerate(d):
            prix = max(5.0, round(prix * (1 + h.gauss(0.001, 0.012)), 1))
            if h.random() < absent or trou <= k < trou + 24:
                continue
            haut, bas = round(prix + h.choice((0, 0.1, 0.3)), 1), round(prix - h.choice((0, 0.1, 0.3)), 1)
            s.append({"date": jour, "open": prix, "high": haut, "low": bas, "close": prix,
                      "volume": 0 if h.random() < 0.05 else h.randrange(100, 400)})
        cours[v], sortie = s, h.randrange(30, 120)
        passages[v] = [(d[0], d[sortie]), (d[sortie + h.randrange(1, 15)], None)] if h.random() < 0.5 else [(d[0], None)]
    return cours, lambda: J.VueDuMarche(cours, sorted(cours), {"passages": passages})


def eprouver(racine, J, sabotage=None, graines=40):
    """Joue R1 à R5. ① RÔLE — toutes les épreuves. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `racine` · `J` · `sabotage` : (module, texte,
    remplaçant), ou None · `graines` : combien de marchés. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : {nom : (tenu, détail)}.
    [rend: 1] ⑥ TRAITEMENT — voir l'en-tête. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — exécute les modules.
    ⑪ TERMINAISON — rend, ou lève. [sort: non]
    """
    modules, r = {}, {}

    def charger(nom):
        """Un module de signal, saboté s'il est visé, lui ou son module commun. ① RÔLE — charger. ② CONTEXTE D'APPEL — `eprouver`. ③ ENTRÉE — `nom`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI
        CLOCHE — — ⑩ EFFET — exécute. ⑪ TERMINAISON — rend, ou lève si le texte visé n'est pas là une fois. [sort: non]
        """
        if nom not in modules:
            chemin = os.path.join(racine, "programmes", "MODULE_SIGNAL_%s.py" % nom)
            spec = importlib.util.spec_from_file_location("raccourci_" + nom.lower(), chemin)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            for cible, ou in ((nom, m), ("FENETRES", getattr(m, "F", None))):
                if sabotage and sabotage[0] == cible and ou is not None:
                    with open(ou.__file__, encoding="utf-8") as fh:
                        texte = fh.read()
                    if texte.count(sabotage[1]) != 1:
                        raise ValueError("texte trouvé %d fois : %r" % (texte.count(sabotage[1]), sabotage[1]))
                    commun = m.F if cible == nom and hasattr(m, "F") else None
                    exec(compile(texte.replace(sabotage[1], sabotage[2]), ou.__file__, "exec"), ou.__dict__)
                    if commun is not None:
                        m.F = commun
            modules[nom] = m
        return modules[nom]

    marches, relus = [marche_au_hasard(J, g) for g in range(graines)], []
    for nom, fonction, reglages in SIGNAUX:                    # R4 d'abord : un module qui garde n'a encore rien gardé
        m = charger(nom)
        vue_unique, lectures = marches[0][1](), []
        lire = vue_unique.membres
        vue_unique.membres = lambda *a: lectures.append(a) or lire(*a)
        for _tour in (1, 2):
            vue_unique._faits.clear()
            del lectures[:]
            getattr(m, fonction)(marches[0][0]["A"], vue_unique.pour("A"), **reglages)
            relus.append((fonction, len(lectures)))
    F = charger("PLUS_HAUT").F
    faux, vus, entiers, d_origine = [], 0, 0, F._COMMUN.seances_du_marche
    for g, (cours, vue) in enumerate(marches):
        h = random.Random(1000 + g)
        for nombre in (2, 5, 30):
            for v, s in cours.items():
                avant, lu, m, comptes = [], 0, vue().pour(v), []
                F._COMMUN.seances_du_marche = lambda *a: comptes.append(1) or d_origine(*a)
                for k, b in enumerate(s):
                    if h.random() < 0.1 or v not in m.membres(b["date"], 1):
                        continue                               # un soir que `parcourir` ne lirait pas
                    avant = F.seances_du_marche(m, b["date"], nombre, avant, k - lu)
                    lu, vus = k, vus + 1
                    if avant != d_origine(vue().pour(v), b["date"], nombre):
                        faux.append((g, nombre, v, b["date"]))
                F._COMMUN.seances_du_marche = d_origine
                entiers += len(comptes)
    r["R1 le calendrier déduit"] = (not faux and entiers < 0.6 * vus, "%d soirs, dont %d par le calcul entier ; %d écart(s) %s" % (
        vus, entiers, len(faux), faux[:2]))
    faux, comptes_r2 = [], []
    for nom, fonction, reglages in SIGNAUX:
        m = charger(nom)
        d_avant, signaux, ecartes, soirs = m.F.parcourir, 0, 0, 0
        for g, (cours, vue) in enumerate(marches):
            for v, s in cours.items():
                avec = getattr(m, fonction)(s, vue().pour(v), **reglages)
                lus = []

                def sans_raccourci(serie, profondeur, etat, achat="etat", mensuel=False, possibles=None):
                    """`parcourir` sans `possibles`. ① RÔLE — la référence de R2. ② CONTEXTE D'APPEL — le module. ③ ENTRÉE — celle de
                    `parcourir`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
                    ⑨ CE QUI CLOCHE — — ⑩ EFFET — note les soirs écartés. ⑪ TERMINAISON — rend. [sort: non]
                    """
                    lus.extend(possibles(k)[0] for k in range(len(serie.dates)) if serie)
                    return d_avant(serie, profondeur, etat, achat, mensuel)
                m.F.parcourir = sans_raccourci
                sans = getattr(m, fonction)(s, vue().pour(v), **reglages)
                m.F.parcourir = d_avant
                signaux, soirs, ecartes = signaux + len(sans), soirs + len(lus), ecartes + lus.count(False)
                if avec != sans:
                    faux.append((fonction, g, v, avec[:3], sans[:3]))
        comptes_r2.append("%s %d signaux, %d %% écartés" % (fonction[8:], signaux, 100 * ecartes // max(1, soirs)))
        if signaux < graines // 4 or not ecartes:
            faux.append((fonction, "trop peu de signaux ou aucun soir écarté"))
    r["R2 avec et sans raccourci"] = (not faux, "%s ; %d écart(s) %s" % (" · ".join(comptes_r2), len(faux), faux[:2]))
    # R3 : A a tous ses cours sauf du rang 100 au rang 120 (21 séances, un long trou) ; B n'a rien du rang 80 au rang 99, ni du rang 101
    # au rang 120 ; C, hors de l'indice, a tout. Au rang 125, les 30 dernières séances vues commencent au rang 56 : A y a 49 cours.
    # Leur moyenne est (20 × 10 + 24 × 100 + 4 × 50 + 80) ÷ 49 = 58,8 : 80 la dépasse. Celle des 30 derniers cours serait 89,7.
    d = jours(126)
    prix = {k: 10 if k < 76 else 100 if k < 100 else 50 if k < 125 else 80 for k in range(126) if not 100 <= k <= 120}
    fait = lambda p: [{"date": d[k], "close": x, "high": x, "low": x, "volume": 1} for k, x in sorted(p.items())]
    jeu = {"A": fait(prix), "B": fait({k: 1 for k in range(126) if not (80 <= k <= 99 or 101 <= k <= 120)}), "C": fait({k: 1 for k in range(126)})}
    vue = J.VueDuMarche(jeu, sorted(jeu), {"passages": {"A": [(d[0], None)], "B": [(d[0], None)], "C": []}})
    x = [jeu["A"][g["i"]]["date"] for g in charger("CROISEMENT_MOYENNES").signaux_croisement_moyennes(
        jeu["A"], vue.pour("A"), 1, 30, 0.95, [])]
    r["R3 long trou, à la main"] = (x[-1:] == [d[125]], x)
    inegaux = [(a, b) for a, b in zip(relus[::2], relus[1::2]) if a != b or not a[1]]
    r["R4 rien gardé d'un appel à l'autre"] = (not inegaux, "%d signaux, lectures du marché au premier et au second appel différentes : %s" % (
        len(relus) // 2, inegaux[:2] or "aucune"))
    m, faux, vus = charger("INDICATEURS"), [], 0
    for g, (cours, _vue) in enumerate(marches[:10]):
        for nom in m.PAR_FENETRE:
            for n in (1, 5, 14):
                entier = m._valeurs(m._colonnes(cours["A"]), nom, [n])
                demande = m._ALaDemande(m._colonnes(cours["A"]), nom, [n])
                vus += len(entier)
                faux += [(g, nom, n, t) for t in range(len(entier)) if demande[t] != entier[t]]
    r["R5 CCI et CMF à la demande"] = (not faux and vus > 5000, "%d valeurs, %d écart(s) %s" % (vus, len(faux), faux[:2]))
    return r


def main(argv):
    """La ligne de commande. ① RÔLE — éprouver, saboter, conclure. ② CONTEXTE D'APPEL — le terminal, la certification. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — un plantage ne compte pas comme une dent.
    ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — imprime. ⑪ TERMINAISON — rend. [sort: non]
    """
    places = [a for a in argv[1:] if not a.startswith("--")]
    if len(places) != 1 or [a for a in argv[1:] if a.startswith("--") and a != "--saboter"]:
        print(__doc__)
        return 2
    racine = os.path.abspath(places[0])
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import JUGE_DES_STRATEGIES as J
    mauvais = []
    for nom, (tenu, detail) in eprouver(racine, J).items():
        print("  %s %s — %s" % ("VERT " if tenu else "ROUGE", nom, detail), flush=True)
        mauvais += [] if tenu else [nom]
    for nom, (module, avant, apres, vise) in SABOTAGES.items() if "--saboter" in argv else ():
        try:
            rouges = [n.split()[0] for n, (tenu, _d) in eprouver(racine, J, (module, avant, apres)).items() if not tenu]
        except Exception as e:
            rouges = ["PLANTAGE %s : %s" % (type(e).__name__, e)]
        print("  %s %s — visé %s, rouges %s" % ("MORD       " if vise in rouges else "NE MORD PAS", nom, vise, " · ".join(rouges)), flush=True)
        mauvais += [] if vise in rouges else [nom]
    print("VERDICT : %s" % ("conforme" if not mauvais else "NON CONFORME %s" % mauvais))
    return 1 if mauvais else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
