"""ALLONGER_L_INDICE_CAC40.py — Sam 28-11-2026 (Paris) — allonge l'indice CAC 40 du dépôt, sans réécrire une ligne.

À QUOI IL SERT : donnees/sources_indice/INDICE_CAC40.csv (contrat INDICE_CAC40 : date, bnains, yahoo) s'arrêtait au
02-10-2026, alors que les 30 % jugés par R-505 vont jusqu'au 11-11-2026 : 28 dates de signal n'avaient pas de type de
marché, et par décision de Jean-Luc (BACKLOG A-1118, 28-11-2026 à 15h48, « 1 ») le contrôle 2 « mieux que le hasard »
rend INCONNU tant que le fichier n'est pas allongé. Ce programme ajoute, À LA FIN du fichier, les séances qui manquent.
SUR QUOI IL REPOSE — CE QUI A DÉJÀ FONCTIONNÉ (A-1120, Jean-Luc, 28-11-2026 17h10) : le fichier a été écrit le
07-10-2026 par etudes/outils/LIRE_L_INDICE_CAC40.py (commit c95e8df6b), depuis la même source et la même lecture :
Yahoo ^FCHI (query2.finance.yahoo.com/v8/finance/chart, intervalle d'un jour), date prise en temps universel, clôture
arrondie à deux décimales, colonne bnains vide après le 28-02-2017 (bnains n'a plus rien). La réponse de Yahoo avait été
retéléchargée le 24-10-2026 et l'indice refait identique à l'octet (commit 4f5f175f3). On ne fait que prolonger.
LES QUATRE GARDE-FOUS : ① une séance DÉJÀ au fichier que Yahoo rend aujourd'hui autrement est SIGNALÉE et RIEN n'est
écrit (A-231 : une séance qui change est signalée, jamais écrasée ; trancher revient à Jean-Luc) · ② une séance que
Yahoo rend à l'intérieur de la période du fichier et qui n'y est pas (un trou) est signalée, rien n'est écrit · ③ chaque
séance neuve est confrontée à la clôture lue chez ABC (donnees/indice_cac40_quotidien.csv, écrite chaque soir par
programmes/METEO_DU_MARCHE.py) : un écart de plus de METEO_DU_MARCHE.ECART_SOURCES (0,1 %) arrête tout, car la météo
du soir refuserait alors d'écrire (« un seul désaccord, rien n'est écrit ») · ④ le fichier allongé doit se lire par
CALENDRIER_DE_LA_BOURSE.lire_les_seances sans erreur et sans alerte nouvelle ; sinon l'ancien est remis à l'octet.
COMMENT S'EN SERVIR : python3 -B programmes/ALLONGER_L_INDICE_CAC40.py <racine> [--brut <réponse de Yahoo .json>]
  Sans --brut, il télécharge (le réseau doit joindre query2.finance.yahoo.com) et range la réponse au dépôt dans
  donnees/sources_indice/bruts_yahoo_<JJ-MM-AAAA>/ (comme le 24-10-2026), pour que l'allongement se refasse sans réseau.
LE REGISTRE DE PROVENANCE (A-1139, décision de Jean-Luc du 29-11-2026 à 17h42, « J'accepte tes 2 propositions, mais
elles doivent être absolument autoportantes et très documentées. Qu'on sache pourquoi on a fait quoi et à partir de
quoi. ») : à chaque allongement, CE PROGRAMME réinscrit lui-même l'empreinte du fichier allongé à sa ligne de
donnees/PROVENANCE_DES_FICHIERS.csv (`inscrire_la_provenance`, R-754 : ce qu'un programme peut faire, un programme le
fait), avec la date de la dernière séance contenue, l'état précédent (son empreinte) et la réponse de Yahoo lue. Sans
cette ligne, le contrôle K23 (CONTROLER_L_HISTORIQUE_LONG) refuse tout fichier fabriqué sur l'indice : c'est ce qui est
arrivé le 29-11-2026 (relecture de Cowork, 17h02, « PAS DE DÉPLOYABLE »). Un allongement dont l'état précédent ou la
réponse lue ne se trouve pas au registre n'est pas écrit (code 2).
Code de sortie : 0 écrit ou rien à ajouter · 2 arguments, réseau ou lecture · 3 désaccord, trou ou écart : rien écrit.

LES ONZE ÉLÉMENTS (R-752), pour le programme entier — le détail est dans la fiche de `main` :
① RÔLE — Allonger donnees/sources_indice/INDICE_CAC40.csv des séances closes qui y manquent, par ajout à la fin, et
  réinscrire sa ligne au registre de provenance ; sinon dire pourquoi rien n'est écrit.
② CONTEXTE D'APPEL — Le circuit du soir de GitHub, pas « Allonger l indice CAC 40 » de .github/workflows/collecte_abc.yml,
  sans --brut (BACKLOG A-1138, branché le 02-12-2026) ; à la main, par le Chat ; les épreuves.
③ ENTRÉE — La ligne de commande : la racine du dépôt, puis éventuellement « --brut <réponse de Yahoo .json> ».
④ CONDITIONS D'ENTRÉE — Celles de `main` : l'indice, le fichier quotidien d'ABC, programmes/, la liste d'Euronext et
  le registre ; sans --brut, le réseau joint Yahoo.
⑤ SORTIE — UNE valeur : le code de sortie (0, 2 ou 3, ci-dessus).
⑥ TRAITEMENT — Celui de `main`.
⑦ UNITÉ — Points d'indice ; dates de Paris.
⑧ POURQUOI — A-1118, A-1120, A-1139, A-1138 (ci-dessus).
⑨ CE QUI CLOCHE — Ceux de `main` et des fonctions.
⑩ EFFET — Écrit l'indice (par ajout), le registre de provenance et, sans --brut, la réponse de Yahoo au dépôt.
⑪ TERMINAISON — Celle de `main` : le téléchargement est borné à 60 secondes.
Simulation uniquement.
"""
import csv, datetime, hashlib, importlib, io, json, os, sys, urllib.request
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from CONTRATS_DES_FICHIERS import INDICE_CAC40, PROVENANCE_DES_FICHIERS, TELECHARGEMENT   # déclarés une fois (R-708)

INDICE = os.path.join("donnees", "sources_indice", "INDICE_CAC40.csv")
QUOTIDIEN = os.path.join("donnees", "indice_cac40_quotidien.csv")
PROVENANCE = os.path.join("donnees", "PROVENANCE_DES_FICHIERS.csv")   # le registre de provenance (A-578, K23)
MOI = "programmes/ALLONGER_L_INDICE_CAC40.py"   # le producteur inscrit au registre (A-1139 ①)
ADRESSE = "https://query2.finance.yahoo.com/v8/finance/chart/%5EFCHI?period1={debut}&period2={fin}&interval=1d"
UA = "Mozilla/5.0"          # celui d'etudes/outils/LIRE_L_INDICE_CAC40.py, qui a fonctionné
RECOUVREMENT = 45           # jours civils relus AVANT la dernière séance du fichier, pour confronter (garde-fou ①)
PARIS = ZoneInfo("Europe/Paris")


def seances_de_yahoo(reponse, avant):
    """Rend les clôtures de l'indice que porte une réponse de Yahoo, séance par séance.

    ① RÔLE — Lire la réponse de Yahoo exactement comme LIRE_L_INDICE_CAC40.py l'a lue le 07-10-2026.
    ② CONTEXTE D'APPEL — `main` ; les épreuves.
    ③ ENTRÉE — `reponse` : le JSON de Yahoo déjà décodé · `avant` : date ISO ; seules les séances STRICTEMENT avant
      sont gardées.
    ④ CONDITIONS D'ENTRÉE — `reponse["chart"]["result"][0]` porte `timestamp` et `indicators.quote[0].close`
      (sinon KeyError ou IndexError, que `main` rattrape).
    ⑤ SORTIE — UNE valeur : {date ISO : clôture arrondie à 0,01}.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque instant : la date en temps universel ; la clôture gardée si elle existe, est positive
      et tombe avant `avant`.
    ⑦ UNITÉ — Points d'indice ; dates de séance.
    ⑧ POURQUOI — R-708 : même lecture que l'outil qui a écrit le fichier, pour que la suite se raccorde. `avant` écarte
      la séance du jour : en cours de séance, Yahoo rend un cours provisoire, pas une clôture.
    ⑨ CE QUI CLOCHE — La lecture est RECOPIÉE de la boucle de `main` d'etudes/outils/LIRE_L_INDICE_CAC40.py (elle n'y
      est pas une fonction qu'on pourrait importer) : deux copies peuvent diverger (R-708) — à consigner au BACKLOG.
      La date en temps universel tombe le jour de Paris parce que la séance ouvre à 9 h (déjà au ⑨ de l'outil).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Une boucle sur une liste finie.
      [sort: non]
    """
    r = reponse["chart"]["result"][0]
    yahoo = {}
    for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]):
        d = datetime.datetime.fromtimestamp(t, datetime.timezone.utc).date().isoformat()
        if c is not None and c > 0 and d < avant:
            yahoo[d] = round(c, 2)
    return yahoo


def lire_le_fichier(chemin):
    """Lit le fichier de l'indice tel qu'il est au dépôt : ses octets et ses lignes.

    ① RÔLE — Donner à `main` de quoi confronter (les lignes) et de quoi prouver qu'aucune ligne n'a changé (les octets).
    ② CONTEXTE D'APPEL — `main` ; les épreuves.
    ③ ENTRÉE — `chemin` : donnees/sources_indice/INDICE_CAC40.csv ou sa copie.
    ④ CONDITIONS D'ENTRÉE — L'en-tête est exactement le contrat INDICE_CAC40 ; le fichier finit par un saut de ligne
      (sinon ValueError : ajouter derrière collerait la première ligne neuve à la dernière).
    ⑤ SORTIE — DEUX valeurs : les octets du fichier ; {date : (bnains, yahoo)} en texte, tels qu'écrits.
      [rend: 2]
    ⑥ TRAITEMENT — lire les octets ; vérifier la fin de ligne ; décoder ; vérifier l'en-tête ; ranger chaque ligne.
    ⑦ UNITÉ — Texte.
    ⑧ POURQUOI — Le fichier grandit et n'est jamais réécrit : l'écriture se fait en gardant ces octets en tête.
    ⑨ CE QUI CLOCHE — Le reste du contrat (date stricte, week-end, cours positif) n'est pas vérifié ici : il l'est par
      CALENDRIER_DE_LA_BOURSE.lire_les_seances, appelé par `main` sur le fichier allongé.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    octets = open(chemin, "rb").read()
    if not octets.endswith(b"\n"):
        raise ValueError(f"{chemin} : ne finit pas par un saut de ligne")
    lignes = list(csv.reader(octets.decode("utf-8-sig").splitlines()))
    if not lignes or lignes[0] != list(INDICE_CAC40):
        raise ValueError(f"{chemin} : en-tête {lignes[0] if lignes else 'absent'} au lieu de {INDICE_CAC40}")
    return octets, {l[0]: (l[1], l[2]) for l in lignes[1:] if l}


def confronter(connu, yahoo, abc, ecart_max):
    """Sépare les séances de Yahoo en neuves, désaccords, trous et écarts à ABC.

    ① RÔLE — Dire ce qui peut s'ajouter et ce qui doit tout arrêter (garde-fous ①, ② et ③ de l'en-tête).
    ② CONTEXTE D'APPEL — `main` ; les épreuves.
    ③ ENTRÉE — `connu` : {date : (bnains, yahoo)} du fichier · `yahoo` : {date : clôture} de `seances_de_yahoo` ·
      `abc` : {date : clôture} du fichier quotidien d'ABC · `ecart_max` : fraction (0,001 = 0,1 %).
    ④ CONDITIONS D'ENTRÉE — `connu` n'est pas vide ; ses dates s'écrivent AAAA-MM-JJ (le tri en texte est l'ordre).
    ⑤ SORTIE — QUATRE valeurs : la liste triée des séances neuves (après la dernière du fichier) ; la liste des
      désaccords (date, au fichier, chez Yahoo) ; la liste des trous (dates) ; la liste des écarts à ABC (date, Yahoo,
      ABC) — une séance neuve absente d'ABC n'est pas un écart (ABC ne remonte qu'au 05-10-2026).
      [rend: 4]
    ⑥ TRAITEMENT — Pour chaque séance de Yahoo : au fichier avec une colonne yahoo remplie → comparée au centième ;
      au fichier sans colonne yahoo (six séances de bnains seul) → laissée ; absente et avant la dernière → trou ;
      après la dernière → neuve, puis confrontée à ABC.
    ⑦ UNITÉ — Points d'indice.
    ⑧ POURQUOI — A-231 (signaler, jamais écraser) ; la météo du soir compare l'historique et ABC à 0,1 % près.
    ⑨ CE QUI CLOCHE — Une séance présente au fichier et ABSENTE de la réponse de Yahoo n'est pas signalée.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Une boucle sur un dictionnaire fini.
      [sort: non]
    """
    derniere = max(connu)
    neuves, desaccords, trous, ecarts = [], [], [], []
    for d in sorted(yahoo):
        if d in connu:
            ecrit = connu[d][1]
            if ecrit.strip() and round(float(ecrit), 2) != yahoo[d]:
                desaccords.append((d, ecrit, yahoo[d]))
        elif d < derniere:
            trous.append(d)
        else:
            neuves.append(d)
            if d in abc and abs(yahoo[d] / abc[d] - 1) > ecart_max:
                ecarts.append((d, yahoo[d], abc[d]))
    return neuves, desaccords, trous, ecarts


def inscrire_la_provenance(racine, avant, source, adresse, jour, neuves, derniere):
    """Réinscrit au registre de provenance la ligne du fichier de l'indice qui vient d'être allongé.

    ① RÔLE — Que la ligne de donnees/sources_indice/INDICE_CAC40.csv au registre de provenance suive le fichier à
      chaque allongement : son empreinte, son producteur, ce qu'il contient et à partir de quoi (A-1139 ①).
    ② CONTEXTE D'APPEL — `main`, une fois, juste après l'écriture du fichier allongé et sa relecture par le calendrier ;
      `verifier_la_provenance` a déjà dit, AVANT l'écriture, que tout est inscrit.
    ③ ENTRÉE — `racine` : la racine du dépôt · `avant` : les octets du fichier avant l'allongement · `source` : la
      réponse de Yahoo lue, chemin depuis la racine (barres obliques) · `adresse` : l'adresse http(s) d'où elle vient
      si ce programme vient de la télécharger, sinon None (elle est alors déjà inscrite) · `jour` : la date de Paris,
      AAAA-MM-JJ · `neuves` : les dates ajoutées, dans l'ordre · `derniere` : la dernière séance d'avant.
    ④ CONDITIONS D'ENTRÉE — Le registre a EXACTEMENT UNE ligne pour le fichier de l'indice, à l'empreinte de `avant`
      (vérifié par `verifier_la_provenance`) ; le fichier allongé est écrit.
    ⑤ SORTIE — AUCUNE valeur rendue.
      [rend: rien]
      [refus: non — ne rend rien]
    ⑥ TRAITEMENT — ① lire le registre tel quel (fins de ligne d'origine) · ② si `adresse` : ajouter (ou mettre à
      jour, même chemin) la ligne « téléchargement » de la réponse, avec son empreinte, son adresse et le jour · ③ la
      ligne de l'indice : empreinte du fichier allongé, producteur MOI, `lu` = les sources déjà inscrites plus la
      réponse lue (triées, sans doublon), `le` = le jour, `preuve` = POURQUOI, QUOI, À PARTIR DE QUOI, puis la preuve
      d'avant sous « ÉTAT PRÉCÉDENT » · ④ réécrire le registre entier par un fichier partiel remplacé d'un geste.
    ⑦ UNITÉ — Des empreintes SHA-256 (64 caractères hexadécimaux), des dates AAAA-MM-JJ, des chemins.
    ⑧ POURQUOI — A-1139 ① (Jean-Luc, 29-11-2026 17h42) : le fichier de l'indice est FABRIQUÉ par ce programme ; son
      empreinte est réinscrite à CHAQUE allongement, par le programme lui-même (R-754), et chaque inscription dit la
      date de la dernière séance contenue. Une empreinte recopiée à la main se périme sans bruit (R-728) : le
      29-11-2026, l'allongement non inscrit a fait refuser par K23 l'historique des 20 ans et la table des dividendes.
      `lu` GARDE les sources de l'état précédent (les archives bnains et la réponse de Yahoo du 24-10-2026, lues par
      etudes/outils/LIRE_L_INDICE_CAC40.py) : le fichier est leur contenu à l'octet, plus les séances ajoutées ; sans
      elles, la chaîne de K23 ne remonterait plus jusqu'aux téléchargements d'origine. Une seule ligne par fichier,
      mise à jour : c'est la forme du registre (aucun chemin n'y figure deux fois au 29-11-2026, et
      FABRIQUER_LA_TABLE_DES_DIVIDENDES.verifier_au_carnet exige une ligne par chemin).
    ⑨ CE QUI CLOCHE — ① `lu` dit les SOURCES du contenu, pas seulement les fichiers ouverts par ce programme : le
      fichier lui-même (il ne peut pas se citer, K23 y verrait une boucle), donnees/indice_cac40_quotidien.csv et le
      calendrier d'Euronext sont lus pour CONFRONTER, sans qu'aucune valeur n'en soit recopiée ; la preuve le dit en
      clair. ② La preuve grandit d'un paragraphe à chaque allongement (l'état précédent y est recopié). ③ Si le
      registre ne peut pas être écrit, `main` remet l'ancien fichier de l'indice (rien n'est laissé à moitié).
    ⑩ EFFET — Réécrit donnees/PROVENANCE_DES_FICHIERS.csv.
    ⑪ TERMINAISON — Rend la main, ou lève OSError ou ValueError (ligne absente ou en double).
      [sort: non]
    """
    chemin = os.path.join(racine, PROVENANCE)
    brut = open(chemin, encoding="utf-8", newline="").read()
    fin = "\r\n" if "\r\n" in brut else "\n"
    lignes = list(csv.reader(io.StringIO(brut)))
    if lignes[0] != PROVENANCE_DES_FICHIERS:
        raise ValueError(f"{PROVENANCE} : en-tête {lignes[0]} au lieu du contrat {PROVENANCE_DES_FICHIERS}")
    i = {c: lignes[0].index(c) for c in PROVENANCE_DES_FICHIERS}
    moi_indice = INDICE.replace(os.sep, "/")
    empreinte_source = hashlib.sha256(open(os.path.join(racine, source), "rb").read()).hexdigest()
    if adresse:
        ligne = [""] * len(PROVENANCE_DES_FICHIERS)
        ligne[i["fichier"]], ligne[i["sha256"]], ligne[i["produit_par"]] = source, empreinte_source, TELECHARGEMENT
        ligne[i["adresse"]], ligne[i["le"]] = adresse, jour
        ligne[i["preuve"]] = (f"téléchargée le {jour} (Paris) par {MOI}, pour allonger {moi_indice} (BACKLOG A-1118 ; "
                              f"inscrite par le programme lui-même, A-1139) ; réponse HTTP de réussite (urlopen lève une "
                              f"erreur sinon, et le programme s'arrête avant d'écrire)")
        deja = [k for k, l in enumerate(lignes) if k and l and l[i["fichier"]] == source]
        if len(deja) > 1:
            raise ValueError(f"{PROVENANCE} : {source} y a {len(deja)} lignes")
        if deja:
            lignes[deja[0]] = ligne
        else:
            lignes.append(ligne)
    siennes = [l for l in lignes[1:] if l and l[i["fichier"]] == moi_indice]
    if len(siennes) != 1:
        raise ValueError(f"{PROVENANCE} : {moi_indice} y a {len(siennes)} ligne(s), au lieu d'une")
    l = siennes[0]
    ancienne = hashlib.sha256(avant).hexdigest()
    nouvelle = hashlib.sha256(open(os.path.join(racine, INDICE), "rb").read()).hexdigest()
    precedent = (f"produit par {l[i['produit_par']]} le {l[i['le']]}, empreinte {l[i['sha256']]} — "
                 f"{l[i['preuve']]}")
    lus = sorted({x.strip() for x in l[i["lu"]].split(";") if x.strip()} | {source})
    l[i["sha256"]], l[i["produit_par"]], l[i["lu"]], l[i["le"]] = nouvelle, MOI, ";".join(lus), jour
    l[i["preuve"]] = (
        f"POURQUOI : que le contrôle 2 « mieux que le hasard » de R-505 trouve un type de marché pour chaque jour jugé "
        f"(BACKLOG A-1118, décision de Jean-Luc du 28-11-2026 à 15h48, « 1 ») ; fichier FABRIQUÉ par {MOI}, qui "
        f"réinscrit cette ligne à chaque allongement (BACKLOG A-1139, décision de Jean-Luc du 29-11-2026 à 17h42 ; "
        f"R-754). QUOI : allongé le {jour} de {len(neuves)} séance(s), du {neuves[0]} au {neuves[-1]}, par ajout à la "
        f"fin ; aucune ligne existante réécrite ; DERNIÈRE SÉANCE CONTENUE : {neuves[-1]}. À PARTIR DE QUOI : l'état "
        f"précédent de ce même fichier, recopié à l'octet ({len(avant)} octets, empreinte {ancienne}, dernière séance "
        f"{derniere}) ; la réponse de Yahoo ^FCHI {source} (empreinte {empreinte_source}, inscrite à ce registre "
        f"comme téléchargement) ; confronté, sans rien en recopier, aux clôtures d'ABC de "
        f"{QUOTIDIEN.replace(os.sep, '/')} (écart admis : METEO_DU_MARCHE.ECART_SOURCES) et au calendrier d'Euronext. "
        f"La colonne lu garde les sources de l'état précédent et y ajoute la réponse lue. ÉTAT PRÉCÉDENT : {precedent}")
    sortie = io.StringIO()
    csv.writer(sortie, lineterminator=fin).writerows(lignes)
    with open(chemin + ".partiel", "w", encoding="utf-8", newline="") as f:
        f.write(sortie.getvalue())
    os.replace(chemin + ".partiel", chemin)


def verifier_la_provenance(racine, avant, source):
    """Dit, AVANT d'écrire, pourquoi l'allongement ne pourrait pas être inscrit au registre ; rend "" s'il le peut.

    ① RÔLE — Refuser un allongement dont l'origine ne se remonterait pas (A-1139 ①).
    ② CONTEXTE D'APPEL — `main`, après `confronter` et avant toute écriture.
    ③ ENTRÉE — `racine` · `avant` : les octets actuels du fichier de l'indice · `source` : la réponse de Yahoo fournie
      par --brut, chemin depuis la racine, ou None si ce programme vient de la télécharger.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : "" (inscriptible) ou le motif du refus, en clair.
      [rend: 1]
    ⑥ TRAITEMENT — ① le registre existe et porte l'en-tête du contrat · ② le fichier de l'indice y a EXACTEMENT UNE
      ligne, à l'empreinte de `avant` · ③ si `source` : elle est dans la racine et y a EXACTEMENT UNE ligne,
      « téléchargement », à son empreinte.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un état précédent non inscrit, ou une réponse lue d'origine inconnue, ferait inscrire une chaîne que K23
      ne peut pas remonter : mieux vaut ne rien écrire et le dire (code 2) que d'écrire un fichier refusé la nuit.
    ⑨ CE QUI CLOCHE — Vérifie l'inscription, pas que l'adresse inscrite rende bien ces octets.
    ⑩ EFFET — Lit le registre et la réponse.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        with open(os.path.join(racine, PROVENANCE), encoding="utf-8", newline="") as f:
            lecteur = csv.DictReader(f)
            registre = list(lecteur)
            if lecteur.fieldnames != PROVENANCE_DES_FICHIERS:
                return f"{PROVENANCE} : en-tête {lecteur.fieldnames} au lieu du contrat"
    except OSError as e:
        return f"registre de provenance illisible : {e}"
    moi_indice = INDICE.replace(os.sep, "/")
    siennes = [r for r in registre if r["fichier"] == moi_indice]
    if len(siennes) != 1 or siennes[0]["sha256"].strip().lower() != hashlib.sha256(avant).hexdigest():
        return (f"l'état actuel de {moi_indice} n'est pas inscrit une fois, à son empreinte, au registre de provenance "
                f"({len(siennes)} ligne(s)) : son origine ne se remonterait pas (A-1139)")
    if source is not None:
        if source.startswith("../") or os.path.isabs(source):
            return f"la réponse {source} n'est pas dans le dépôt : son origine ne se remonterait pas"
        lignes = [r for r in registre if r["fichier"] == source]
        e = hashlib.sha256(open(os.path.join(racine, source), "rb").read()).hexdigest()
        if len(lignes) != 1 or lignes[0]["produit_par"] != TELECHARGEMENT or lignes[0]["sha256"].strip().lower() != e:
            return (f"la réponse {source} n'est pas inscrite une fois, comme téléchargement et à son empreinte, au "
                    f"registre de provenance : son origine ne se remonterait pas (A-1139)")
    return ""


def main(argv, maintenant=None):
    """Allonge le fichier de l'indice ; rend le code de sortie.

    ① RÔLE — Ajouter à la fin de l'indice CAC 40 les séances closes qui y manquent, ou dire pourquoi rien n'est écrit.
    ② CONTEXTE D'APPEL — Le circuit du soir de GitHub, pas « Allonger l indice CAC 40 » de
      .github/workflows/collecte_abc.yml, sans --brut (BACKLOG A-1138, branché le 02-12-2026) ; à la main, par le
      Chat ; les épreuves.
    ③ ENTRÉE — `argv` : la racine du dépôt, puis éventuellement « --brut <fichier> » · `maintenant` : instant de Paris
      (None = l'horloge), pour les épreuves.
    ④ CONDITIONS D'ENTRÉE — La racine porte le fichier de l'indice, le fichier quotidien d'ABC, programmes/ et la liste
      d'Euronext ; sans --brut, le réseau joint Yahoo.
    ⑤ SORTIE — UNE valeur : 0 (écrit, ou rien à ajouter), 2 (arguments, réseau, lecture, calendrier qui refuse,
      provenance non inscriptible ou registre non écrit — A-1139),
      3 (désaccord, trou ou écart à ABC : rien n'est écrit).
      [rend: 1]
    ⑥ TRAITEMENT — ① lire le fichier · ② la réponse de Yahoo : --brut, ou téléchargée de la dernière séance moins
      RECOUVREMENT jours jusqu'à aujourd'hui, et rangée au dépôt · ③ `seances_de_yahoo` avant aujourd'hui (Paris) ·
      ④ `confronter` ; un désaccord, un trou ou un écart → afficher, rendre 3 · ⑤ rien de neuf → rendre 0 · ⑥ écrire
      les octets d'avant suivis des lignes neuves (date, bnains vide, yahoo), dans un fichier partiel remplacé d'un
      geste · ⑦ relire par CALENDRIER_DE_LA_BOURSE.lire_les_seances ; s'il lève ou si ses alertes augmentent, remettre
      les octets d'avant et rendre 2 · ⑧ (A-1139) avant ⑥, `verifier_la_provenance` : un refus → rendre 2, rien
      n'est écrit ; après ⑦, `inscrire_la_provenance` ; s'il échoue, remettre les octets d'avant et rendre 2.
    ⑦ UNITÉ — Points d'indice ; dates de Paris.
    ⑧ POURQUOI — A-1118 (allonger le fichier) et A-1120 (reprendre ce qui a fonctionné) ; R-754 : un programme refait
      le geste à l'identique.
    ⑨ CE QUI CLOCHE — ① Lancé chaque soir depuis le 02-12-2026 (A-1138) : un soir où il échoue, le fichier garde un
      jour de retard de plus, jusqu'au soir suivant qui réussit (le pas du circuit le dit en rouge).
      ② Le calendrier ne couvre que 2026 : la météo (épreuves E2-E10) suppose huit jours de bourse après la fin de
      l'historique, ce qui casse si le fichier atteint la mi-décembre 2026. ③ Yahoo peut réviser une clôture : c'est
      le garde-fou ① qui le voit, sur RECOUVREMENT jours seulement.
    ⑩ EFFET — Écrit donnees/sources_indice/INDICE_CAC40.csv (par ajout), réécrit sa ligne (et celle de la réponse
      téléchargée) au registre donnees/PROVENANCE_DES_FICHIERS.csv et, sans --brut, la réponse de Yahoo sous
      donnees/sources_indice/bruts_yahoo_<JJ-MM-AAAA>/. Réseau sans --brut.
    ⑪ TERMINAISON — Le téléchargement est borné à 60 secondes, sans nouvel essai ; le reste est fini ; rend
      un code (0, 2 ou 3) au bloc final, qui seul sort par sys.exit.
      [sort: non]
    """
    forme_juste = len(argv) == 1 or (len(argv) == 3 and argv[1] == "--brut")
    if not forme_juste or not os.path.isdir(argv[0]):
        print("USAGE : ALLONGER_L_INDICE_CAC40.py <racine> [--brut <réponse de Yahoo .json>]")
        return 2
    racine = argv[0]
    maintenant = maintenant or datetime.datetime.now(PARIS)
    aujourd_hui = maintenant.date().isoformat()
    cible = os.path.join(racine, INDICE)
    try:
        avant, connu = lire_le_fichier(cible)
        derniere = max(connu)
        adresse = None
        if len(argv) == 3:
            brut = open(argv[2], "rb").read()
            source = os.path.relpath(os.path.abspath(argv[2]), os.path.abspath(racine)).replace(os.sep, "/")
        else:
            debut = datetime.datetime.fromisoformat(derniere).replace(tzinfo=datetime.timezone.utc) \
                - datetime.timedelta(days=RECOUVREMENT)
            fin = datetime.datetime.fromisoformat(aujourd_hui).replace(tzinfo=datetime.timezone.utc)
            url = ADRESSE.format(debut=int(debut.timestamp()), fin=int(fin.timestamp()))
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                brut = r.read()
            dossier = os.path.join(racine, "donnees", "sources_indice",
                                   "bruts_yahoo_" + maintenant.strftime("%d-%m-%Y"))
            os.makedirs(dossier, exist_ok=True)
            nom = os.path.join(dossier, f"FCHI_{debut.date().isoformat()}_{aujourd_hui}.json")
            open(nom, "wb").write(brut)
            source, adresse = os.path.relpath(nom, racine).replace(os.sep, "/"), url
            print(f"réponse de Yahoo rangée : {os.path.relpath(nom, racine)}")
        yahoo = seances_de_yahoo(json.loads(brut), aujourd_hui)
        sys.path.insert(0, os.path.join(racine, "programmes"))
        met = importlib.import_module("METEO_DU_MARCHE")
        cal = importlib.import_module("CALENDRIER_DE_LA_BOURSE")
        abc = met.lire_serie(os.path.join(racine, QUOTIDIEN), "close")
        alertes_avant = len(cal.lire_les_seances(racine)["alertes"])
    except (OSError, ValueError, KeyError, IndexError, TypeError) as e:
        print(f"ARRÊT — {type(e).__name__} : {e}")
        return 2
    neuves, desaccords, trous, ecarts = confronter(connu, yahoo, abc, met.ECART_SOURCES)
    print(f"fichier : {len(connu)} séances, la dernière le {derniere} · Yahoo : {len(yahoo)} séances closes "
          f"({min(yahoo) if yahoo else '—'} → {max(yahoo) if yahoo else '—'}) · neuves : {len(neuves)}")
    for d, ecrit, y in desaccords:
        print(f"❌ DÉSACCORD le {d} : {ecrit} au fichier, {y} chez Yahoo — signalé, rien n'est écrit (A-231)")
    for d in trous:
        print(f"❌ TROU le {d} : Yahoo rend une séance que le fichier n'a pas — rien n'est écrit")
    for d, y, a in ecarts:
        print(f"❌ ÉCART À ABC le {d} : {y} chez Yahoo, {a} chez ABC — rien n'est écrit")
    if desaccords or trous or ecarts:
        return 3
    if not neuves:
        print("rien à ajouter")
        return 0
    refus = verifier_la_provenance(racine, avant, None if adresse else source)
    if refus:
        print(f"ARRÊT — {refus} ; rien n'est écrit")
        return 2
    neuf = avant + "".join(f"{d},,{yahoo[d]}\n" for d in neuves).encode("utf-8")
    with open(cible + ".partiel", "wb") as f:
        f.write(neuf)
    os.replace(cible + ".partiel", cible)
    try:
        alertes = cal.lire_les_seances(racine)["alertes"]
        if len(alertes) > alertes_avant:
            raise ValueError(f"alertes nouvelles du calendrier : {alertes[alertes_avant:]}")
    except (OSError, ValueError) as e:
        with open(cible + ".partiel", "wb") as f:
            f.write(avant)
        os.replace(cible + ".partiel", cible)
        print(f"ARRÊT — le calendrier refuse le fichier allongé, l'ancien est remis : {e}")
        return 2
    try:
        inscrire_la_provenance(racine, avant, source, adresse, aujourd_hui, neuves, derniere)
    except (OSError, ValueError) as e:
        with open(cible + ".partiel", "wb") as f:
            f.write(avant)
        os.replace(cible + ".partiel", cible)
        print(f"ARRÊT — le registre de provenance n'a pas pu être écrit, l'ancien fichier est remis : {e}")
        return 2
    print(f"provenance inscrite : {PROVENANCE}, ligne de {INDICE} (empreinte, dernière séance {neuves[-1]}, A-1139)")
    print(f"écrit : {INDICE} — {len(neuves)} séances ajoutées, du {neuves[0]} au {neuves[-1]} ; "
          f"les {len(avant)} octets d'avant inchangés")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
