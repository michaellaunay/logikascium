#!/usr/bin/env python3
"""Les deux langues d'une note : toutes les configurations d'une paire de copies.

    python3 scripts/deux_langues.py [langue]        (ou : make langues)

L'hypothese H121 dit que les deux langues d'une note se decident ensemble : la
mise a jour garde le plus grand ensemble de copies ou aucune ne declare, de son
autre langue, autre chose que ce qui sera. Elle cite des nombres. Ce programme
les recalcule, et sort en erreur si H121 en cite d'autres : ce qui se calcule
est calcule par un programme du depot.

Les domaines de l'enumeration. Pour chaque langue, trois choses :

- l'ancienne copie, celle que porte la branche servie. Quatre cas : aucune ;
  seule, elle ne designe aucune copie de l'autre langue ; liee, elle designe
  l'autre a l'adresse que le plan lui donne ; mal liee, elle la designe a une
  autre adresse ;
- ce que donne la passe. Trois cas : la copie est refaite ; la mise en forme
  echoue ; la note n'a plus lieu d'avoir une copie ;
- quand la mise en forme echoue et qu'il y a une ancienne copie : elle remplit,
  ou non, les quatre premieres conditions de H115. C'est ce qui en fait une
  candidate.

Soit, par langue, 4 x 3 = 12 cas, dont 3 se dedoublent : 15 situations. Pour
les deux langues : 15 x 15 = 225 configurations.

La condition qui en retient une partie : l'etat precedent est l'un de ceux que
le generateur produit. Il y en a quatre : aucune copie ; la copie francaise
seule ; la copie anglaise seule, quand la note francaise est publique et n'a
pas de copie (H109) ; les deux copies, liees l'une a l'autre. Soit 3 x 3, 4 x 3,
3 x 4 et 4 x 4 : 9 + 12 + 12 + 16 = 49 configurations.

Pour chaque configuration, le programme cherche les plus grands ensembles de
copies gardees ou rien de ce qu'une copie gardee declare n'est faux, et compte
les configurations ou deux ensembles de meme taille conviennent : les egalites,
que H121 departage en gardant la copie francaise. Le choix ne depend que de la
configuration : l'ordre de lecture des notes n'y entre pas.

Ce que le programme ne dit pas : que le futur generateur suit cette regle. La
recette l'essaie (T36). Il n'enumere pas non plus ce qu'une copie montre par
inclusion, ni les fichiers qu'elle partage avec une autre (H115).

Sort en erreur si H121 ne cite pas les nombres calcules, ou si une egalite se
presente ailleurs que dans l'etat que H121 nomme.
"""
import sys
from itertools import product
from pathlib import Path

from lecture import Document

RACINE = Path(__file__).resolve().parent.parent
ANCIEN = ("aucune", "seule", "liee", "mal liee")
PASSE = ("refaite", "echec", "plus de note")
PRODUITS = {("aucune", "aucune"), ("seule", "aucune"), ("aucune", "seule"), ("liee", "liee")}


def candidates(ancien, passe, admise):
    return [l for l in (0, 1) if passe[l] == "echec" and ancien[l] != "aucune" and admise[l]]


def convient(garde, ancien, passe):
    """Vrai si rien de ce que declare une copie gardee n'est faux une fois ce choix fait."""
    for l in garde:
        autre = 1 - l
        l_autre_a_une_copie = passe[autre] == "refaite" or autre in garde
        if ancien[l] == "seule" and l_autre_a_une_copie:
            return False
        if ancien[l] == "liee" and not l_autre_a_une_copie:
            return False
        if ancien[l] == "mal liee":
            return False
    return True


def meilleurs(ancien, passe, admise):
    c = candidates(ancien, passe, admise)
    possibles = [g for g in ([], [0], [1], [0, 1]) if all(x in c for x in g) and convient(g, ancien, passe)]
    taille = max(len(g) for g in possibles)
    return [g for g in possibles if len(g) == taille]


def enumerer():
    """(configurations, dont produites, egalites parmi les produites, egalites parmi les autres, etats des egalites)"""
    total = produites = egal_produites = egal_autres = 0
    etats = set()
    for ancien in product(ANCIEN, repeat=2):
        for passe in product(PASSE, repeat=2):
            choix = [(True, False) if passe[l] == "echec" and ancien[l] != "aucune" else (True,) for l in (0, 1)]
            for admise in product(*choix):
                total += 1
                egalite = len(meilleurs(ancien, passe, admise)) > 1
                if ancien in PRODUITS:
                    produites += 1
                    egal_produites += egalite
                else:
                    egal_autres += egalite
                if egalite:
                    etats.add(ancien)
    return total, produites, egal_produites, egal_autres, etats


def dit(n):
    return {0: "aucune égalité", 1: "une seule"}.get(n, str(n))


def main():
    langue = sys.argv[1] if len(sys.argv) > 1 else "fr"
    total, produites, egal_produites, egal_autres, etats = enumerer()
    ecarts = []
    if etats - {("seule", "seule")}:
        ecarts.append("une égalité se présente ailleurs que dans l'état que H121 nomme, deux copies dont aucune "
                      f"ne désigne l'autre : {sorted(etats)}")
    attendu = (f"sur {total} configurations, dont {produites} partent d'un état que le générateur produit : "
               f"{dit(egal_produites)} parmi celles-ci, {dit(egal_autres)} parmi les autres")
    fichier = RACINE / langue / "elicitation" / "hypotheses.md"
    lignes = Document(fichier.read_text(encoding="utf-8")).identifiees(r"H121\b.*") if fichier.exists() else []
    if len(lignes) != 1 or lignes[0].visibles is None:
        ecarts.append("hypotheses.md : la ligne de H121 ne se lit pas dans son tableau")
    elif attendu not in " ".join(" | ".join(lignes[0].visibles).split()):
        ecarts.append(f"hypotheses.md : H121 ne dit pas « {attendu} »")
    print(f"{langue}/ : {total} configurations de deux langues, dont {produites} depuis un état que le générateur "
          f"produit ; {egal_produites} et {egal_autres} égalité(s) ; {len(ecarts)} écart(s).")
    for x in ecarts:
        print("  " + x)
    sys.exit(1 if ecarts else 0)


if __name__ == "__main__":
    main()
