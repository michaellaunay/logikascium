#!/usr/bin/env python3
"""Eprouve le verificateur : il doit refuser une specification faussee.

    python3 scripts/eprouver_verifier.py [langue]        (ou : make eprouver)

Un controle qui ne refuse rien ne prouve rien. Ce programme copie docs/ dans un
dossier provisoire, y fausse une chose a la fois, lance le verificateur de la
copie et s'assure qu'il sort en erreur en nommant la faute. La copie intacte,
elle, doit passer.

Les dix specifications faussees :

1. la ligne de l'essai T1 est ecrite deux fois dans la recette ;
2. l'essai R02 est rattache au scenario 1 ;
3. la recette n'a plus aucune ligne d'essai ;
4. un essai est cite dans deux lots ;
5. un essai n'est cite dans aucun lot ;
6. un lot cite un essai qui n'est pas dans la recette ;
7. un fichier cite une hypothese qui n'existe pas ;
8. le tableau des lots n'a plus de colonne d'essais lisible ;
9. un fichier contient une suite de caracteres reservee a l'outil de l'hebergeur ;
10. l'index des fiches QQOQCP annonce, pour la fiche 01, un point repris de trop.

Les trois premieres viennent de la contre-lecture du 17 decembre 2026, qui les
avait essayees a la main : le verificateur les acceptait toutes les trois. La
dixieme vient de la relecture faite avant le second enregistrement : l'index,
tenu a la main, comptait mal deux fiches depuis le premier.

Rien n'est ecrit dans docs/ : tout se passe dans le dossier provisoire, qui est
supprime a la fin. Sort en erreur si une specification faussee est acceptee, ou
si la specification intacte est refusee.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
ESSAI = re.compile(r"^\| ([RT]\d+) \|")
LOT = re.compile(r"^\| (\d+) \|")


def lignes_de_lots(texte):
    """Rend [(indice de ligne, cellules)] pour les lignes du tableau d'ensemble des lots."""
    trouve = []
    for i, ligne in enumerate(texte.split("\n")):
        if not LOT.match(ligne):
            continue
        cellules = ligne.strip().strip("|").split("|")
        if len(cellules) >= 5:
            trouve.append((i, cellules))
    return trouve


def recrire_lot(texte, indice, cellules):
    lignes = texte.split("\n")
    lignes[indice] = "|" + "|".join(cellules) + "|"
    return "\n".join(lignes)


def doubler_t1(base):
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| T1 |"))
    lignes.insert(i, lignes[i])
    f.write_text("\n".join(lignes), encoding="utf-8")


def deplacer_r02(base):
    f = base / "recette.md"
    texte = f.read_text(encoding="utf-8")
    neuf, n = re.subn(r"^\| R02 \| 2 \|", "| R02 | 1 |", texte, flags=re.M)
    assert n == 1, "ligne R02 introuvable"
    f.write_text(neuf, encoding="utf-8")


def vider_la_recette(base):
    f = base / "recette.md"
    lignes = [l for l in f.read_text(encoding="utf-8").split("\n") if not ESSAI.match(l)]
    f.write_text("\n".join(lignes), encoding="utf-8")


def essai_dans_deux_lots(base):
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    lots = lignes_de_lots(texte)
    premier = re.search(r"[RT]\d{1,2}", lots[0][1][3]).group(0)
    indice, cellules = lots[-1]
    cellules[3] = cellules[3].rstrip() + ", " + premier + " "
    f.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def essai_dans_aucun_lot(base):
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    indice, cellules = lignes_de_lots(texte)[0]
    cellules[3] = " Aucun "
    f.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def essai_inconnu(base):
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    indice, cellules = lignes_de_lots(texte)[-1]
    cellules[3] = cellules[3].rstrip() + ", T99 "
    f.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def hypothese_inconnue(base):
    f = base / "lots.md"
    f.write_text(f.read_text(encoding="utf-8") + "\nVoir aussi H199.\n", encoding="utf-8")


def lots_illisibles(base):
    f = base / "lots.md"
    lignes = [l for l in f.read_text(encoding="utf-8").split("\n") if not LOT.match(l)]
    f.write_text("\n".join(lignes), encoding="utf-8")


def caracteres_reserves(base):
    f = base / "lots.md"
    # Ecrit avec des codes de caracteres pour que ce fichier ne contienne pas lui-meme la suite cherchee.
    f.write_text(f.read_text(encoding="utf-8") + "\nUn exemple : \x7b\x7b nom \x7d\x7d.\n", encoding="utf-8")


def index_des_fiches_faux(base):
    f = base / "analyse" / "qqoqcp" / "README.md"
    texte = f.read_text(encoding="utf-8")
    nouveau, n = re.subn(r"^(\| \[01\]\(01\.md\) \|[^|]*\| *\d+ *\| *)(\d+)( *\|)",
                         lambda m: m.group(1) + str(int(m.group(2)) + 1) + m.group(3), texte, flags=re.M)
    assert n == 1, "ligne de la fiche 01 introuvable dans l'index"
    f.write_text(nouveau, encoding="utf-8")


CAS = [
    ("la ligne T1 écrite deux fois", doubler_t1, "essai T1 : 2 lignes dans la recette"),
    ("R02 rattaché au scénario 1", deplacer_r02, "essai R02 : rattaché au scénario « 1 », attendu 2"),
    ("une recette sans aucun essai", vider_la_recette, "recette.md : aucun essai"),
    ("un essai dans deux lots", essai_dans_deux_lots, "dans plusieurs lots"),
    ("un essai dans aucun lot", essai_dans_aucun_lot, "dans aucun lot de lots.md"),
    ("un essai inconnu cité par un lot", essai_inconnu, "cite l'essai T99, qui n'est pas dans la recette"),
    ("une hypothèse inconnue citée", hypothese_inconnue, "cite H199, qui n'existe pas"),
    ("un tableau des lots illisible", lots_illisibles, "lots.md : aucun essai dans la colonne"),
    ("une suite de caractères réservée", caracteres_reserves, "suite de caractères réservée"),
    ("un index des fiches qui compte mal", index_des_fiches_faux, "fiche 01 : l'index annonce"),
]


def verifier(copie, langue):
    r = subprocess.run([sys.executable, str(copie / "scripts" / "verifier.py"), langue],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def main():
    langue = sys.argv[1] if len(sys.argv) > 1 else "fr"
    echecs = []
    with tempfile.TemporaryDirectory(prefix="eprouver-") as tmp:
        intacte = Path(tmp) / "intacte"
        shutil.copytree(RACINE, intacte)
        code, sortie = verifier(intacte, langue)
        if code != 0:
            echecs.append("la spécification intacte est refusée :\n" + sortie)
        for n, (nom, fausser, attendu) in enumerate(CAS, 1):
            copie = Path(tmp) / f"cas{n}"
            shutil.copytree(RACINE, copie)
            fausser(copie / langue)
            code, sortie = verifier(copie, langue)
            if code == 0:
                echecs.append(f"cas {n}, {nom} : accepté, alors qu'il devait être refusé")
            elif attendu not in sortie:
                echecs.append(f"cas {n}, {nom} : refusé, mais sans dire « {attendu} »")
    print(f"{langue}/ : la spécification intacte, puis {len(CAS)} spécifications faussées ; "
          f"{len(echecs)} écart(s).")
    for x in echecs:
        print("  " + x)
    sys.exit(1 if echecs else 0)


if __name__ == "__main__":
    main()
