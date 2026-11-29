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
Code de sortie : 0 écrit ou rien à ajouter · 2 arguments, réseau ou lecture · 3 désaccord, trou ou écart : rien écrit.
Simulation uniquement.
"""
import csv, datetime, importlib, json, os, sys, urllib.request
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from CONTRATS_DES_FICHIERS import INDICE_CAC40   # les champs, déclarés une fois (R-708)

INDICE = os.path.join("donnees", "sources_indice", "INDICE_CAC40.csv")
QUOTIDIEN = os.path.join("donnees", "indice_cac40_quotidien.csv")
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


def main(argv, maintenant=None):
    """Allonge le fichier de l'indice ; rend le code de sortie.

    ① RÔLE — Ajouter à la fin de l'indice CAC 40 les séances closes qui y manquent, ou dire pourquoi rien n'est écrit.
    ② CONTEXTE D'APPEL — À la main, par le Chat (aucun circuit ne le lance au 28-11-2026) ; les épreuves.
    ③ ENTRÉE — `argv` : la racine du dépôt, puis éventuellement « --brut <fichier> » · `maintenant` : instant de Paris
      (None = l'horloge), pour les épreuves.
    ④ CONDITIONS D'ENTRÉE — La racine porte le fichier de l'indice, le fichier quotidien d'ABC, programmes/ et la liste
      d'Euronext ; sans --brut, le réseau joint Yahoo.
    ⑤ SORTIE — UNE valeur : 0 (écrit, ou rien à ajouter), 2 (arguments, réseau, lecture, calendrier qui refuse),
      3 (désaccord, trou ou écart à ABC : rien n'est écrit).
      [rend: 1]
    ⑥ TRAITEMENT — ① lire le fichier · ② la réponse de Yahoo : --brut, ou téléchargée de la dernière séance moins
      RECOUVREMENT jours jusqu'à aujourd'hui, et rangée au dépôt · ③ `seances_de_yahoo` avant aujourd'hui (Paris) ·
      ④ `confronter` ; un désaccord, un trou ou un écart → afficher, rendre 3 · ⑤ rien de neuf → rendre 0 · ⑥ écrire
      les octets d'avant suivis des lignes neuves (date, bnains vide, yahoo), dans un fichier partiel remplacé d'un
      geste · ⑦ relire par CALENDRIER_DE_LA_BOURSE.lire_les_seances ; s'il lève ou si ses alertes augmentent, remettre
      les octets d'avant et rendre 2.
    ⑦ UNITÉ — Points d'indice ; dates de Paris.
    ⑧ POURQUOI — A-1118 (allonger le fichier) et A-1120 (reprendre ce qui a fonctionné) ; R-754 : un programme refait
      le geste à l'identique.
    ⑨ CE QUI CLOCHE — ① Aucun circuit du soir ne le lance : le fichier se remettra à retarder dès le 30-11-2026.
      ② Le calendrier ne couvre que 2026 : la météo (épreuves E2-E10) suppose huit jours de bourse après la fin de
      l'historique, ce qui casse si le fichier atteint la mi-décembre 2026. ③ Yahoo peut réviser une clôture : c'est
      le garde-fou ① qui le voit, sur RECOUVREMENT jours seulement.
    ⑩ EFFET — Écrit donnees/sources_indice/INDICE_CAC40.csv (par ajout) et, sans --brut, la réponse de Yahoo sous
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
        if len(argv) == 3:
            brut = open(argv[2], "rb").read()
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
    print(f"écrit : {INDICE} — {len(neuves)} séances ajoutées, du {neuves[0]} au {neuves[-1]} ; "
          f"les {len(avant)} octets d'avant inchangés")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
