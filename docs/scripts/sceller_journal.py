#!/usr/bin/env python3
"""Garde l'empreinte des entrees du journal qui n'en ont pas encore.

    python3 scripts/sceller_journal.py [langue]        (ou : make journal)

Dans le journal on ajoute, on ne reecrit pas. Le verificateur s'en assure en
comparant chaque entree a l'empreinte gardee dans elicitation/journal.sha256,
une ligne par morceau : son numero, une espace, l'empreinte de son texte. La
ligne 0 est celle du chapeau, du titre du fichier a sa premiere entree : il
dit les regles du journal. Les suivantes sont celles des entrees, dans l'ordre.

Ce programme ajoute au fichier les lignes qui manquent **a la fin** : celles
des entrees ecrites depuis le dernier passage. **Il ne change jamais une ligne
deja ecrite, et ne comble pas un trou** : les lignes deja ecrites doivent etre
celles des premiers morceaux, de 0 a la derniere entree gardee, dans l'ordre,
chacune encore exacte. Un morceau dont l'empreinte est gardee et qui a change
est une faute ; une ligne qui manque au milieu en est une aussi, car la
remettre d'office garderait l'empreinte d'un texte reecrit. Corriger l'une ou
l'autre se fait a la main, ce qui se voit dans l'historique du depot.

A lancer quand une entree est arretee, avant de l'enregistrer. Sort en erreur,
sans rien ecrire, dans chacun de ces cas, ou si le journal ne se lit pas.
"""
import re
import sys
from pathlib import Path

from lecture import chapeau_du_journal, empreinte, entrees_du_journal

RACINE = Path(__file__).resolve().parent.parent


def nom_du_morceau(numero):
    return "le chapeau" if numero == 0 else f"l'entrée {numero}"


def main():
    langue = sys.argv[1] if len(sys.argv) > 1 else "fr"
    journal = RACINE / langue / "elicitation" / "journal.md"
    fichier = journal.with_name("journal.sha256")
    brut = journal.read_text(encoding="utf-8")
    entrees = entrees_du_journal(brut)
    if [e.numero for e in entrees] != list(range(1, len(entrees) + 1)):
        sys.exit(f"{journal.name} : entrées numérotées avec trou, doublon ou désordre ; rien n'est écrit")
    attendues = [(0, empreinte(chapeau_du_journal(brut)))] + [(e.numero, empreinte(e.texte)) for e in entrees]
    lignes = fichier.read_text(encoding="utf-8").splitlines() if fichier.exists() else []
    for n, ligne in enumerate(lignes, 1):
        m = re.fullmatch(r"(0|[1-9][0-9]*) ([0-9a-f]{64})", ligne)
        if not m:
            sys.exit(f"{fichier.name}:{n} : ligne illisible ; rien n'est écrit")
        if n > len(attendues):
            sys.exit(f"{fichier.name}:{n} : empreinte d'une entrée que le journal ne porte pas ; rien n'est écrit")
        numero, valeur = attendues[n - 1]
        if int(m.group(1)) != numero:
            sys.exit(f"{fichier.name}:{n} : cette ligne devrait être celle du numéro {numero} : les empreintes se "
                     "suivent de 0, celle du chapeau, à la dernière entrée gardée, et ce programme ne comble pas un "
                     "trou ; rien n'est écrit")
        if m.group(2) != valeur:
            sys.exit(f"{journal.name} : {nom_du_morceau(numero)} a changé depuis que son empreinte est gardée ; "
                     "rien n'est écrit")
    nouvelles = attendues[len(lignes):]
    if nouvelles:
        lignes += [f"{numero} {valeur}" for numero, valeur in nouvelles]
        fichier.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print(f"{langue}/elicitation/{fichier.name} : {len(entrees)} entrée(s) au journal, "
          f"{len(nouvelles)} empreinte(s) ajoutée(s), aucune changée.")


if __name__ == "__main__":
    main()
