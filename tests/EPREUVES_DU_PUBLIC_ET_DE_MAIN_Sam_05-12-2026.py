#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_PUBLIC_ET_DE_MAIN — Sam 05-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Dans la nuit du 04 au 05-12-2026 (A-1316), main a été modifié sans republier le dépôt public : le
circuit du soir a refusé de tourner toute la nuit. Le radar (programmes/audit_ecosysteme.py) porte désormais un
maillon 20 « PUBLIC DIFFÉRENT DE MAIN » qui lance programmes/REPUBLIER.py --verifier sur le clone public que le
circuit lui annonce par GARDE_CODE. Ces épreuves prouvent que le maillon rougit quand il le doit, qu'il ne passe
jamais au vert sans vérification, et qu'elles-mêmes rougissent quand on retire ou affaiblit le maillon.

① RÔLE — Lancer le radar ENTIER sur le dépôt donné, avec un clone public FABRIQUÉ localement (aucun réseau), et lire
  la ligne « [20-Public] » de son rapport.
② CONTEXTE D'APPEL — À la main, avant toute livraison qui touche le maillon 20 du radar ou programmes/REPUBLIER.py :
  python3 -B tests/EPREUVES_DU_PUBLIC_ET_DE_MAIN_Sam_05-12-2026.py <racine du dépôt privé> [--saboter]
③ ENTRÉE — La ligne de commande : la racine d'un dépôt privé (clone ou worktree, sur une branche nommée) ;
  « --saboter » joue les sabotages au lieu des épreuves (les deux ensemble dépassent deux minutes, A-1268).
④ CONDITIONS D'ENTRÉE — La racine porte programmes/audit_ecosysteme.py, programmes/REPUBLIER.py,
  programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py et le fichier d'épreuve réel du cas A-1316
  (tests/EPREUVES_DE_LA_BOUCLE_DE_CHECK_Ven_16-10-2026.py) ; git est installé.
⑤ SORTIE — UNE valeur : le code de sortie. Sans --saboter : 0 si E1 à E4 sont vertes, 1 sinon. Avec --saboter : 0 si
  CHAQUE sabotage fait rougir l'épreuve qu'il vise, 1 si l'un d'eux la laisse verte, 2 si l'ancre d'un sabotage est
  introuvable (le sabotage ne prouverait plus rien).
⑥ TRAITEMENT — ① fabriquer un clone public « égal » : dépôt git vide sur la branche de la racine, rempli par
  FABRIQUER_LE_CIRCUIT_PUBLIC.py, commité · ② en dériver, par clone local, les variantes : « différent » (le fichier
  d'épreuve réel du cas A-1316 modifié au public) et « autre branche » (même contenu, branche renommée : le fabricant
  refuse, REPUBLIER rend 2) · ③ épreuves :
  E1 public différent → une ligne « ❌ [20-Public] PUBLIC DIFFÉRENT DE MAIN » qui nomme le fichier ;
  E2 public égal → « ✅ [20-Public] » ;
  E3 aucun GARDE_CODE → « ⚠️ [20-Public] PUBLIC NON VÉRIFIABLE », aucun ✅ du maillon ;
  E4 clone public sur une autre branche → « ⚠️ [20-Public] PUBLIC NON VÉRIFIABLE », ni ✅ ni ❌ ;
  ④ sabotages, chacun sur une COPIE du radar sous un dossier temporaire, posée à côté de liens vers les autres
  programmes (le vrai fichier n'est jamais touché) ; d'abord un TÉMOIN, la copie non sabotée, qui doit être verte
  sur E1 et E4 (sinon code 2) :
  S1 l'appel du maillon retiré → E1 doit rougir ; S2 le code 1 compté comme égal → E1 doit rougir ; S3 un code
  inattendu compté comme égal (vert par défaut) → E4 doit rougir.
⑦ UNITÉ — —
⑧ POURQUOI — R-731 (tout code passe la boucle : épreuves avec sabotages) ; R-732 (un cas vient d'une vraie ligne :
  le fichier d'épreuve réellement en retard au public le 05-12-2026, nommé par REPUBLIER --verifier dans A-1316).
  Un jeu d'épreuves se sabote contre sa propre correction : une épreuve qui reste verte quand on retire ce qu'elle
  teste est une décoration.
⑨ CE QUI CLOCHE — ① Le cas exact d'A-1316 côté programmes/ (BOUCLE_DE_CHECK.py) n'atteint jamais le radar dans le
  circuit (le pas « Poser les programmes publics » arrête le passage avant) ; E1 éprouve donc le fichier tests/, qui
  est l'écart que le radar peut réellement voir. ② Le clone public est fabriqué depuis l'ARBRE DE TRAVAIL de la
  racine, pas depuis un commit : des modifications non commitées entrent au public fabriqué (c'est le comportement
  du fabricant). ③ L'épreuve n'est pas inscrite à tests/LANCEMENT_DES_EPREUVES.json : elle ne tourne pas sur GitHub.
⑩ EFFET — Écrit puis efface des dossiers temporaires (clones publics, copies du radar). Le radar, lancé avec une
  sortie en tuyau, n'écrit aucun rapport au dépôt (`_sortie_mene_au_rituel` rend faux). Ne touche pas au réseau.
⑪ TERMINAISON — Sort du programme par sys.exit. Chaque commande lancée est bornée (git 60 s, fabricant 300 s, radar
  300 s) : aucun appel ne peut ne pas revenir.
"""
import os
import shutil
import subprocess
import sys
import tempfile

RADAR = "programmes/audit_ecosysteme.py"
FABRICANT = "programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py"
CAS_REEL = "tests/EPREUVES_DE_LA_BOUCLE_DE_CHECK_Ven_16-10-2026.py"   # nommé par REPUBLIER --verifier, A-1316
APPEL = '_maillon_du_public_et_de_main(PROJ, os.environ.get("GARDE_CODE", ""))\n'
SABOTAGES = {
    "S1": ("E1", APPEL, "pass\n"),
    "S2": ("E1", "    if r.returncode == 0:\n", "    if r.returncode in (0, 1):\n"),
    "S3": ("E4", "    if r.returncode == 0:\n", "    if r.returncode != 1:\n"),
}
IDENTITE = ["-c", "user.name=epreuve", "-c", "user.email=epreuve@local"]


def lancer(commande, dossier=None, borne=60, env=None):
    """Lance une commande, sortie capturée, bornée ; rend le CompletedProcess.

    ① RÔLE — Le seul lanceur de ces épreuves.
    ② CONTEXTE D'APPEL — Toutes les fonctions.
    ③ ENTRÉE — `commande` (liste) · `dossier` · `borne` (s) · `env`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le CompletedProcess.
      [rend: 1]
    ⑥ TRAITEMENT — subprocess.run.
    ⑦ UNITÉ — `borne` en secondes.
    ⑧ POURQUOI — Aucun appel sans borne.
    ⑨ CE QUI CLOCHE — Un dépassement lève TimeoutExpired, qui arrête les épreuves (code non nul).
    ⑩ EFFET — Celui de la commande.
    ⑪ TERMINAISON — Rend la main après `borne` secondes au plus.
      [sort: non]
    """
    return subprocess.run(commande, cwd=dossier, capture_output=True, text=True, timeout=borne, env=env)


def fabriquer_les_publics(racine, base):
    """Fabrique les trois clones publics : égal, différent, autre branche ; rend leurs chemins.

    ① RÔLE — Donner au radar des clones publics connus sans réseau.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` : le dépôt privé · `base` : un dossier temporaire vide.
    ④ CONDITIONS D'ENTRÉE — La racine est sur une branche nommée.
    ⑤ SORTIE — UNE valeur : le dictionnaire {« egal », « different », « branche »} → chemin.
      [rend: 1]
    ⑥ TRAITEMENT — git init sur la branche de la racine ; fabricant ; commit ; deux clones locaux, l'un avec le cas réel
      modifié et commité, l'autre passé sur une branche « autre-branche ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le fabricant refuse un clone public d'une autre branche (`refus_de_branche`) : c'est le cas «
      invérifiable » réel le plus sûr.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `base`.
    ⑪ TERMINAISON — Rend la main, ou lève RuntimeError si une étape refuse.
      [sort: non]
    """
    branche = lancer(["git", "-C", racine, "rev-parse", "--abbrev-ref", "HEAD"]).stdout.strip()
    if not branche or branche == "HEAD":
        raise RuntimeError("la racine n'est pas sur une branche nommée")
    egal = os.path.join(base, "egal")
    os.makedirs(egal)
    for c in (["git", "init", "-q", "-b", branche, egal],
              [sys.executable, "-B", os.path.join(racine, FABRICANT), racine, egal],
              ["git", "-C", egal, "add", "-A"],
              ["git", "-C", egal] + IDENTITE + ["commit", "-qm", "public fabrique"]):
        r = lancer(c, borne=300)
        if r.returncode != 0:
            raise RuntimeError(f"{' '.join(c[:3])} : {(r.stdout + r.stderr)[-300:]}")
    different = os.path.join(base, "different")
    autre = os.path.join(base, "branche")
    for d in (different, autre):
        if lancer(["git", "clone", "-q", "-b", branche, egal, d]).returncode != 0:
            raise RuntimeError("clone local refusé")
    with open(os.path.join(different, CAS_REEL), "a", encoding="utf-8") as f:
        f.write("# le public n'est plus celui de main (épreuve A-1316)\n")
    if lancer(["git", "-C", different] + IDENTITE + ["commit", "-qam", "public en retard"]).returncode != 0:
        raise RuntimeError("commit du public en retard refusé")
    if lancer(["git", "-C", autre, "checkout", "-q", "-b", "autre-branche"]).returncode != 0:
        raise RuntimeError("branche du public refusée")
    return {"egal": egal, "different": different, "branche": autre}


def lignes_du_maillon(racine, radar, public):
    """Lance le radar sur `racine`, GARDE_CODE = `public` (absent si None) ; rend ses lignes « [20-Public] ».

    ① RÔLE — Un passage du radar entier.
    ② CONTEXTE D'APPEL — `epreuves`.
    ③ ENTRÉE — `racine` · `radar` : le chemin du radar à lancer (le vrai, ou une copie sabotée) · `public` : un chemin
      ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes du rapport qui contiennent « [20-Public] ».
      [rend: 1]
    ⑥ TRAITEMENT — environnement copié, GARDE_CODE posé ou retiré, radar lancé en tuyau.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le radar est un script de module : on l'éprouve tel qu'il tourne le soir.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui du radar (aucun rapport écrit, sortie en tuyau).
    ⑪ TERMINAISON — Rend la main après 300 s au plus.
      [sort: non]
    """
    env = dict(os.environ)
    env.pop("GARDE_CODE", None)
    if public:
        env["GARDE_CODE"] = public
    r = lancer([sys.executable, "-B", radar, racine], borne=300, env=env)
    return [l for l in (r.stdout + r.stderr).splitlines() if "[20-Public]" in l]


def epreuves(racine, radar, publics, lesquelles):
    """Joue les épreuves demandées ; rend {nom : (vert ?, lignes)}.

    ① RÔLE — Le verdict de E1 à E4.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` · `radar` · `publics` (de `fabriquer_les_publics`) · `lesquelles` : noms d'épreuves.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le dictionnaire.
      [rend: 1]
    ⑥ TRAITEMENT — voir l'en-tête, élément ⑥, point ③ (E1 à E4).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Chaque épreuve exige EXACTEMENT une ligne du maillon : zéro ligne (maillon retiré) rougit.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance le radar.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    cas = {"E1": publics["different"], "E2": publics["egal"], "E3": None, "E4": publics["branche"]}
    res = {}
    for nom in lesquelles:
        lignes = lignes_du_maillon(racine, radar, cas[nom])
        un = len(lignes) == 1
        l = lignes[0] if un else ""
        if nom == "E1":
            vert = un and l.startswith("❌ [20-Public] PUBLIC DIFFÉRENT DE MAIN") and CAS_REEL in l
        elif nom == "E2":
            vert = un and l.startswith("✅ [20-Public]")
        else:
            vert = un and l.startswith("⚠️ [20-Public] PUBLIC NON VÉRIFIABLE")
        res[nom] = (vert, lignes)
    return res


def copie_du_radar(racine, base, nom, texte):
    """Pose `texte` comme radar dans base/nom/programmes/, à côté de liens vers les autres programmes ; rend son chemin.

    ① RÔLE — Une copie du radar qui tourne comme l'original, sans toucher au vrai fichier.
    ② CONTEXTE D'APPEL — `main`, pour le témoin et chaque sabotage.
    ③ ENTRÉE — `racine` · `base` · `nom` : sous-dossier · `texte` : le radar (sabotés ou non).
    ④ CONDITIONS D'ENTRÉE — base/nom n'existe pas.
    ⑤ SORTIE — UNE valeur : le chemin de la copie.
      [rend: 1]
    ⑥ TRAITEMENT — liens symboliques vers chaque fichier de racine/programmes/ sauf le radar ; radar écrit.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le radar importe des modules posés à côté de lui (programmes/COMMUN.py) : une copie seule plante, et un
      sabotage « mordrait » sur ce plantage.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sous `base`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    dossier = os.path.join(base, nom, "programmes")
    os.makedirs(dossier)
    source = os.path.join(racine, "programmes")
    for n in os.listdir(source):
        if n != os.path.basename(RADAR) and os.path.isfile(os.path.join(source, n)):
            os.symlink(os.path.join(source, n), os.path.join(dossier, n))
    copie = os.path.join(dossier, os.path.basename(RADAR))
    with open(copie, "w", encoding="utf-8") as f:
        f.write(texte)
    return copie


def main():
    """Épreuves ou sabotages ; sort avec le code (voir l'en-tête, ⑤).

    ① RÔLE — Voir l'en-tête.
    ② CONTEXTE D'APPEL — La ligne de commande.
    ③ ENTRÉE — sys.argv.
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — Rien : sort.
      [rend: rien]
    ⑥ TRAITEMENT — fabriquer les publics ; épreuves, ou pour chaque sabotage : copie du radar, ancre remplacée, épreuve
      visée rejouée.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un sabotage dont l'ancre manque ne prouve rien : code 2.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Voir l'en-tête.
    ⑪ TERMINAISON — Sort par sys.exit.
      [sort: oui]
    """
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    racine = os.path.abspath(args[0] if args else ".")
    base = tempfile.mkdtemp(prefix="epreuve_public_main_")
    try:
        publics = fabriquer_les_publics(racine, base)
        vrai_radar = os.path.join(racine, RADAR)
        if "--saboter" not in sys.argv:
            res = epreuves(racine, vrai_radar, publics, ["E1", "E2", "E3", "E4"])
            for nom, (vert, lignes) in res.items():
                print(f"{'VERT ' if vert else 'ROUGE'} {nom} : {' / '.join(lignes) or '(aucune ligne [20-Public])'}"[:400])
            sys.exit(0 if all(v for v, _ in res.values()) else 1)
        texte = open(vrai_radar, encoding="utf-8").read()
        # LE TÉMOIN : la copie NON sabotée, posée de la même façon, doit être verte sur les épreuves visées ; sinon
        # un sabotage « mordrait » pour une autre raison (premier essai du 05-12-2026 : la copie seule, sans
        # programmes/COMMUN.py à côté d'elle, plantait — les trois sabotages « mordaient » sur zéro ligne).
        temoin = copie_du_radar(racine, base, "temoin", texte)
        visees = sorted({v for v, _, _ in SABOTAGES.values()})
        res = epreuves(racine, temoin, publics, visees)
        for nom, (vert, lignes) in res.items():
            print(f"{'VERT ' if vert else 'ROUGE'} témoin {nom} : {' / '.join(lignes) or '(aucune ligne)'}"[:300])
        if not all(v for v, _ in res.values()):
            print("TÉMOIN ROUGE : la copie non sabotée échoue, les sabotages ne prouveraient rien")
            sys.exit(2)
        code = 0
        for s, (visee, ancre, remplacement) in SABOTAGES.items():
            if texte.count(ancre) != 1:
                print(f"ANCRE ABSENTE {s} : le sabotage ne prouverait rien")
                code = max(code, 2)
                continue
            copie = copie_du_radar(racine, base, "sabotage_" + s, texte.replace(ancre, remplacement, 1))
            vert, lignes = epreuves(racine, copie, publics, [visee])[visee]
            print(f"{'MORD ' if not vert else 'MUET '} {s} → {visee} {'rougit' if not vert else 'RESTE VERTE'} : "
                  f"{' / '.join(lignes) or '(aucune ligne [20-Public])'}"[:400])
            if vert:
                code = max(code, 1)
        sys.exit(code)
    finally:
        shutil.rmtree(base, ignore_errors=True)


if __name__ == "__main__":
    main()
