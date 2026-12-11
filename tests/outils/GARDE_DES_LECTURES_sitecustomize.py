# -*- coding: utf-8 -*-
"""GARDE DES LECTURES — crochet d'audit posé dans chaque processus Python d'une répétition à blanc. Simulation
uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. A-1380 ② (décision de Jean-Luc du 10-12-2026 à 18h44, réponse « 1 » à « Que ferait un expert ? ») :
la répétition à blanc du juge se joue sur les seuls 70 % d'IND-001-RETEST, « sans jamais regarder les années d'examen ».
Ce fichier est COPIÉ, sous le nom « sitecustomize.py », dans un dossier temporaire placé en tête de PYTHONPATH par
tests/REPETITION_A_BLANC_DU_JUGE_Jeu_10-12-2026.py : Python l'importe AU DÉMARRAGE de chaque processus (module `site`),
avant le programme. Il note, dans le journal nommé par la variable GARDE_DES_LECTURES_JOURNAL, chaque fichier ouvert et
chaque sous-processus lancé ; la répétition confronte ensuite ce journal à la frontière 70/30.

① RÔLE — Rendre VÉRIFIABLE, après coup, la liste de tout ce que la chaîne a ouvert.
② CONTEXTE D'APPEL — Importé par `site` au démarrage de tout processus Python lancé avec ce dossier dans PYTHONPATH
  (pas sous « python -I », « -E » ou « -S » : la répétition note ces lancements et les refuse).
③ ENTRÉE — La variable d'environnement GARDE_DES_LECTURES_JOURNAL (chemin absolu du journal) ; absente : rien.
④ CONDITIONS D'ENTRÉE — Python 3.8 ou plus (sys.addaudithook).
⑤ SORTIE — Aucune valeur.
⑥ TRAITEMENT — ① ouvrir le journal en ajout (O_APPEND : lignes entières même à plusieurs processus) · ② écrire une
  ligne DEBUT (pid, argv) · ③ poser le crochet : événement « open » → ligne OUVRE (chemin absolu, mode) ; événement
  « subprocess.Popen » → ligne LANCE (exécutable, arguments) · ④ chercher un AUTRE sitecustomize.py plus loin dans
  sys.path et l'exécuter (celui de la machine n'est pas perdu).
⑦ UNITÉ — —
⑧ POURQUOI — Une garde qui ne voit que les fichiers qu'on CROIT lus n'est pas une preuve : le crochet voit ce que
  chaque processus ouvre réellement, enfants compris (R-734 : un contrôle qui n'a pas tourné doit se voir — la
  répétition exige la ligne DEBUT du processus JOUER_LES_VERSIONS).
⑨ CE QUI CLOCHE — ① Un processus lancé avec -I, -E ou -S n'importe pas ce fichier : il n'est vu que par la ligne LANCE
  de son parent. ② Un programme non Python (git, sh) n'est pas suivi. ③ os.write n'émet pas d'événement : le journal
  ne se voit pas lui-même. ④ Une ligne au-delà de 3 500 octets est coupée.
⑩ EFFET — Écrit le journal ; exécute un éventuel sitecustomize suivant.
⑪ TERMINAISON — Rend la main.
"""
import json as _json
import os as _os
import sys as _sys

_CHEMIN = _os.environ.get("GARDE_DES_LECTURES_JOURNAL")


def _ecrire(fd, objet):
    """Écrit une ligne JSON dans le journal.

    ① RÔLE — Une ligne par événement. ② CONTEXTE D'APPEL — le crochet et l'installation. ③ ENTRÉE — le descripteur,
    l'objet. ④ CONDITIONS D'ENTRÉE — fd ouvert en ajout. ⑤ SORTIE — Aucune valeur. [rend: 0] ⑥ TRAITEMENT — JSON,
    coupé à 3 500 octets, une écriture. ⑦ UNITÉ — octets. ⑧ POURQUOI — O_APPEND et une seule écriture courte : pas de
    mélange entre processus. ⑨ CE QUI CLOCHE — en-tête ⑨ ④. ⑩ EFFET — écrit. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    ligne = _json.dumps(objet, ensure_ascii=True, default=str).encode("ascii")[:3500] + b"\n"
    try:
        _os.write(fd, ligne)
    except OSError:
        pass


def _installer(chemin):
    """Ouvre le journal, écrit DEBUT et pose le crochet.

    ① RÔLE — En-tête ①. ② CONTEXTE D'APPEL — l'import de ce module. ③ ENTRÉE — le chemin du journal.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune valeur. [rend: 0] ⑥ TRAITEMENT — en-tête ⑥ ① à ③.
    ⑦ UNITÉ — —. ⑧ POURQUOI — en-tête ⑧. ⑨ CE QUI CLOCHE — un journal impossible à ouvrir : aucun crochet, et la
    répétition, ne trouvant pas DEBUT, rend CONTRÔLE IMPOSSIBLE. ⑩ EFFET — ouvre le journal. ⑪ TERMINAISON — rend la
    main. [sort: non]"""
    try:
        fd = _os.open(chemin, _os.O_WRONLY | _os.O_APPEND | _os.O_CREAT, 0o644)
    except OSError:
        return
    pid = _os.getpid()
    _ecrire(fd, {"e": "DEBUT", "pid": pid, "argv": list(_sys.argv), "orig": list(getattr(_sys, "orig_argv", []))})

    def crochet(evenement, args):
        """Note les ouvertures et les lancements.

        ① RÔLE — en-tête ⑥ ③. ② CONTEXTE D'APPEL — Python, à chaque événement d'audit. ③ ENTRÉE — le nom, les
        arguments. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune valeur. [rend: 0] ⑥ TRAITEMENT — « open » avec un
        chemin texte ou octets → OUVRE ; « subprocess.Popen » → LANCE. ⑦ UNITÉ — —. ⑧ POURQUOI — en-tête ⑧.
        ⑨ CE QUI CLOCHE — un descripteur entier (os.fdopen) n'a pas de chemin : ignoré. ⑩ EFFET — écrit.
        ⑪ TERMINAISON — rend la main. [sort: non]"""
        if evenement == "open":
            p = args[0]
            if isinstance(p, bytes):
                p = p.decode("utf-8", "replace")
            if isinstance(p, str):
                _ecrire(fd, {"e": "OUVRE", "pid": pid, "p": _os.path.abspath(p), "m": args[1]})
        elif evenement == "subprocess.Popen":
            _ecrire(fd, {"e": "LANCE", "pid": pid, "x": args[0], "a": [str(a) for a in (args[1] or [])]})

    _sys.addaudithook(crochet)


def _suivant():
    """Exécute le sitecustomize suivant dans sys.path, s'il y en a un.

    ① RÔLE — en-tête ⑥ ④. ② CONTEXTE D'APPEL — l'import de ce module. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — Aucune valeur. [rend: 0] ⑥ TRAITEMENT — le premier sitecustomize.py d'un autre dossier que celui-ci.
    ⑦ UNITÉ — —. ⑧ POURQUOI — ne pas retirer à la machine son propre réglage. ⑨ CE QUI CLOCHE — une erreur du suivant
    est avalée (la garde n'en dépend pas). ⑩ EFFET — exécute du code de la machine. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    ici = _os.path.dirname(_os.path.abspath(__file__))
    for d in _sys.path:
        f = _os.path.join(d or ".", "sitecustomize.py")
        if _os.path.abspath(d or ".") != ici and _os.path.isfile(f):
            try:
                import importlib.util as _u
                spec = _u.spec_from_file_location("_sitecustomize_suivant", f)
                spec.loader.exec_module(_u.module_from_spec(spec))
            except Exception:  # noqa: BLE001
                pass
            return


if _CHEMIN:
    _installer(_CHEMIN)
_suivant()
