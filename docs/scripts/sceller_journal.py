#!/usr/bin/env python3
"""Garde l'empreinte des entrees du journal qui n'en ont pas encore.

    python3 scripts/sceller_journal.py [langue]        (ou : make journal)

Dans le journal on ajoute, on ne reecrit pas. Le verificateur s'en assure en
comparant chaque entree a l'empreinte gardee dans elicitation/journal.sha256,
une ligne par entree : son numero, une espace, l'empreinte de son texte.

Ce programme ajoute au fichier les lignes qui manquent : celles des entrees
ecrites depuis le dernier passage. **Il ne change jamais une ligne deja
ecrite.** Une entree dont l'empreinte est gardee et qui a change est une faute,
que le verificateur signale ; la corriger demande de reprendre l'entree, ou de
retirer sa ligne a la main, ce qui se voit dans l'historique du depot.

A lancer quand une entree est arretee, avant de l'enregistrer. Sort en erreur
si une entree deja gardee a change, ou si le fichier des empreintes ne se lit
pas.
"""
import re
import sys
from pathlib import Path

from lecture import empreinte, entrees_du_journal

RACINE = Path(__file__).resolve().parent.parent


def main():
    langue = sys.argv[1] if len(sys.argv) > 1 else "fr"
    journal = RACINE / langue / "elicitation" / "journal.md"
    fichier = journal.with_name("journal.sha256")
    entrees = entrees_du_journal(journal.read_text(encoding="utf-8"))
    lignes = fichier.read_text(encoding="utf-8").splitlines() if fichier.exists() else []
    gardees = {}
    for n, ligne in enumerate(lignes, 1):
        m = re.fullmatch(r"([0-9]+) ([0-9a-f]{64})", ligne)
        if not m or int(m.group(1)) in gardees:
            sys.exit(f"{fichier.name}:{n} : ligne illisible, ou entrée citée deux fois ; rien n'est écrit")
        gardees[int(m.group(1))] = m.group(2)
    changees = [e.numero for e in entrees if e.numero in gardees and gardees[e.numero] != empreinte(e.texte)]
    if changees:
        sys.exit(f"{journal.name} : entrée(s) {', '.join(map(str, changees))} changée(s) depuis que leur empreinte "
                 "est gardée ; rien n'est écrit")
    nouvelles = [e for e in entrees if e.numero not in gardees]
    if nouvelles:
        lignes += [f"{e.numero} {empreinte(e.texte)}" for e in nouvelles]
        fichier.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print(f"{langue}/elicitation/{fichier.name} : {len(entrees)} entrée(s) au journal, "
          f"{len(nouvelles)} empreinte(s) ajoutée(s), aucune changée.")


if __name__ == "__main__":
    main()
