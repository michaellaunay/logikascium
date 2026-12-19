#!/usr/bin/env python3
"""Eprouve le verificateur : il doit refuser une specification faussee.

    python3 scripts/eprouver_verifier.py [langue]        (ou : make eprouver)

Un controle qui ne refuse rien ne prouve rien. Ce programme copie docs/ dans un
dossier provisoire, y fausse une chose a la fois, lance le verificateur de la
copie, ou le controle des ordres de passage, et s'assure qu'il sort en erreur
en nommant la faute. La copie intacte, elle, doit passer les deux.

Les trente-quatre specifications faussees :

1. la ligne de l'essai T1 est ecrite deux fois dans la recette ;
2. l'essai R02 est rattache au scenario 1 ;
3. la recette n'a plus aucune ligne d'essai ;
4. un essai est cite dans deux lots ;
5. un essai n'est cite dans aucun lot ;
6. un lot cite un essai qui n'est pas dans la recette ;
7. un fichier cite une hypothese qui n'existe pas ;
8. le tableau des lots n'a plus de colonne d'essais lisible ;
9. un fichier contient une suite de caracteres reservee a l'outil de l'hebergeur ;
10. l'index des fiches QQOQCP annonce, pour la fiche 01, un point repris de trop ;
11. un essai R23 est ajoute a la recette et a un lot, sans scenario 23 ;
12. la ligne de l'essai T26 garde son numero et perd tout le reste ;
13. dans l'index des fiches QQOQCP, le libelle 11 mene a la fiche 14 ;
14. la ligne de l'essai T26 est ecrite deux fois, la seconde avec deux espaces
    autour de son numero ;
15. la ligne de l'hypothese H02 est ecrite deux fois, de la meme facon ;
16. une ligne de lot ecrite autrement (elle commence par deux espaces) cite un
    essai qu'un autre lot cite deja : c'est la lecture de la ligne qui est
    eprouvee ici, pas le lot de trop, que le cas 21 eprouve ;
17. une fiche QQOQCP porte le numero 23, sans scenario 23 ;
18. l'hypothese H02 garde son numero et perd son texte ;
19. la ligne de l'essai T34 est separee de son tableau par une ligne vide, et
    reduite a deux cellules ;
20. la ligne de l'essai R01 est ecrite une seconde fois sous le nom R1, et R1
    est cite par un lot ;
21. l'essai T34 quitte son lot pour un lot 10, que rien d'autre ne connait ;
22. dans le tableau des regles de la decision D04, deux libelles de regles sont
    echanges, sans toucher aux nombres ;
23. dans le meme tableau, les titres des deux dernieres colonnes sont echanges ;
24. dans le meme tableau, un nombre est change ;
25. dans le meme tableau, une ligne est retiree ;
26. la ligne de l'hypothese H02 est separee de son tableau par une ligne vide ;
27. dans le tableau d'ensemble des lots, les titres << Scenarios >> et
    << Essais >> sont echanges ;
28. dans l'index des fiches QQOQCP, les titres des deux colonnes de nombres
    sont echanges ;
29. l'essai R01 quitte le lot de son scenario pour le lot suivant ;
30. un lot n'a plus de demonstration ;
31. la decision D04 a deux fichiers ;
32. le scenario 12 a deux fichiers ;
33. la colonne << Quand >> de l'essai T34 ne nomme plus de lot ;
34. l'hypothese H02 est ecrite H2.

Les cas 22 a 25 sont juges par le controle des ordres de passage
(ordres_de_passage.py), tous les autres par le verificateur (verifier.py).

Les trois premieres viennent de la contre-lecture du 17 decembre 2026, qui les
avait essayees a la main : le verificateur les acceptait toutes les trois. La
dixieme vient de la relecture faite avant le second enregistrement : l'index,
tenu a la main, comptait mal deux fiches depuis le premier. Les quatre
suivantes, 11 a 14, viennent de la contre-lecture de la reprise, rendue le 17
decembre 2026 au soir et traitee le 18 : elle les avait essayees de la meme
facon, et le verificateur les acceptait toutes les quatre. Les quatre
suivantes, 15 a 18, ont ete cherchees ensuite, sur le meme modele : une ligne
ecrite autrement, un numero compare dans un seul sens, une ligne videe de son
texte.

Les cinq suivantes, 19 a 23, viennent de la troisieme contre-lecture, rendue le
18 decembre 2026 au soir et traitee le 19 : les deux programmes les acceptaient
toutes les cinq. Les cas 24 et 25 sont les deux qu'elle avait vus refuses : ils
sont rejoues pour qu'ils le restent. Les neuf derniers ont ete cherches
ensuite, sur le meme modele : une ligne sortie de son tableau, deux titres
echanges, un numero ecrit autrement, un fichier en double, un plan des lots
qui ne se tient plus.

Rien n'est ecrit dans docs/ : tout se passe dans le dossier provisoire, qui est
supprime a la fin. Sort en erreur si une specification faussee est acceptee, ou
si la specification intacte est refusee par l'un des deux programmes.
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
VERIFICATEUR, ORDRES = "verifier.py", "ordres_de_passage.py"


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


def essai_sans_scenario(base):
    """R23, scenario 23, dans la recette et au dernier lot : il n'y a pas de scenario 23."""
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| R22 | 22 |"))
    lignes.insert(i + 1, "| R23 | 23 |" + lignes[i][len("| R22 | 22 |"):])
    f.write_text("\n".join(lignes), encoding="utf-8")
    g = base / "lots.md"
    texte = g.read_text(encoding="utf-8")
    indice, cellules = lignes_de_lots(texte)[-1]
    cellules[3] = cellules[3].rstrip() + ", R23 "
    g.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def essai_vide(base):
    """La ligne de T26 garde son numero et perd tout le reste."""
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| T26 |"))
    n = len(lignes[i].strip().strip("|").split("|"))
    lignes[i] = "| T26 |" + "  |" * (n - 1)
    f.write_text("\n".join(lignes), encoding="utf-8")


def index_qui_se_trompe_de_fiche(base):
    """Dans l'index des fiches, le libelle 11 mene a la fiche 14 ; les nombres ne changent pas."""
    f = base / "analyse" / "qqoqcp" / "README.md"
    texte = f.read_text(encoding="utf-8")
    nouveau, n = re.subn(r"^\| \[11\]\(11\.md\) \|", "| [11](14.md) |", texte, flags=re.M)
    assert n == 1, "ligne de la fiche 11 introuvable dans l'index"
    f.write_text(nouveau, encoding="utf-8")


def doubler_autrement(fichier, debut):
    """Ecrit une seconde fois la ligne qui commence par << | debut | >>, avec deux espaces autour du numero."""
    lignes = fichier.read_text(encoding="utf-8").split("\n")
    marque = "| " + debut + " |"
    i = next(k for k, l in enumerate(lignes) if l.startswith(marque))
    lignes.insert(i + 1, "|  " + debut + "  |" + lignes[i][len(marque):])
    fichier.write_text("\n".join(lignes), encoding="utf-8")


def doubler_t26_autrement(base):
    doubler_autrement(base / "recette.md", "T26")


def doubler_h02_autrement(base):
    doubler_autrement(base / "elicitation" / "hypotheses.md", "H02")


def lot_de_trop_ecrit_autrement(base):
    """Un lot 10, dont la ligne commence par deux espaces, cite un essai du premier lot."""
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    lots = lignes_de_lots(texte)
    premier = re.search(r"[RT]\d{1,2}", lots[0][1][3]).group(0)
    lignes = texte.split("\n")
    lignes.insert(lots[-1][0] + 1, "|  10 | Un lot de trop | Aucun | " + premier + " | D01 |")
    f.write_text("\n".join(lignes), encoding="utf-8")


def fiche_sans_scenario(base):
    """Une fiche QQOQCP de plus, la 23, copiee de la 22 : il n'y a pas de scenario 23."""
    dossier = base / "analyse" / "qqoqcp"
    shutil.copyfile(dossier / "22.md", dossier / "23.md")


def hypothese_vide(base):
    """La ligne de H02 garde son numero et ce sur quoi elle pese ; elle perd son texte et sa raison."""
    f = base / "elicitation" / "hypotheses.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| H02 |"))
    cellules = lignes[i].strip().strip("|").split("|")
    cellules[1] = cellules[2] = "  "
    lignes[i] = "|" + "|".join(cellules) + "|"
    f.write_text("\n".join(lignes), encoding="utf-8")


def essai_hors_de_son_tableau(base):
    """T34 est separe de son tableau par une ligne vide, et reduit a deux cellules."""
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| T34 |"))
    lignes[i] = "| T34 | Le quart |"
    lignes.insert(i, "")
    f.write_text("\n".join(lignes), encoding="utf-8")


def essai_sous_un_autre_nom(base):
    """La ligne de R01 est ecrite une seconde fois sous le nom R1, et R1 est cite par le lot de R01."""
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| R01 |"))
    lignes.insert(i + 1, "| R1 |" + lignes[i][len("| R01 |"):])
    f.write_text("\n".join(lignes), encoding="utf-8")
    g = base / "lots.md"
    texte = g.read_text(encoding="utf-8")
    indice, cellules = next((i, c) for i, c in lignes_de_lots(texte) if re.search(r"\bR01\b", c[3]))
    cellules[3] = cellules[3].replace("R01", "R01, R1", 1)
    g.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def essai_dans_un_lot_de_plus(base):
    """T34 quitte son lot pour un lot 10, que rien d'autre ne connait."""
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    indice, cellules = next((i, c) for i, c in lignes_de_lots(texte) if re.search(r"\bT34\b", c[3]))
    cellules[3], n = re.subn(r", T34\b", "", cellules[3])
    assert n == 1, "T34 introuvable dans son lot"
    texte = recrire_lot(texte, indice, cellules)
    lignes = texte.split("\n")
    lignes.insert(lignes_de_lots(texte)[-1][0] + 1, "| 10 | Un lot de plus | Aucun | T34 | D05 |")
    f.write_text("\n".join(lignes), encoding="utf-8")


def regles_de_d04(base):
    """Rend (fichier, lignes du fichier, indices des lignes du tableau des regles, titres compris)."""
    f = next((base / "decisions").glob("D04-*.md"))
    lignes = f.read_text(encoding="utf-8").split("\n")
    debut = next(k for k, l in enumerate(lignes) if l.startswith("| Règle |"))
    fin = debut
    while fin + 1 < len(lignes) and lignes[fin + 1].startswith("|"):
        fin += 1
    assert fin - debut >= 3, "tableau des règles introuvable"
    return f, lignes, list(range(debut, fin + 1))


def decouper(ligne):
    return ligne.strip().strip("|").split("|")


def recoller(cellules):
    return "|" + "|".join(cellules) + "|"


def d04_libelles_echanges(base):
    """Le libelle de la premiere regle et celui de la derniere sont echanges ; les nombres ne bougent pas."""
    f, lignes, rangs = regles_de_d04(base)
    premiere, derniere = decouper(lignes[rangs[2]]), decouper(lignes[rangs[-1]])
    assert premiere[0] != derniere[0], "les deux lignes portent la même règle"
    premiere[0], derniere[0] = derniere[0], premiere[0]
    lignes[rangs[2]], lignes[rangs[-1]] = recoller(premiere), recoller(derniere)
    f.write_text("\n".join(lignes), encoding="utf-8")


def d04_titres_echanges(base):
    """Les titres des deux dernieres colonnes sont echanges ; les lignes ne bougent pas."""
    f, lignes, rangs = regles_de_d04(base)
    titres = decouper(lignes[rangs[0]])
    titres[-1], titres[-2] = titres[-2], titres[-1]
    lignes[rangs[0]] = recoller(titres)
    f.write_text("\n".join(lignes), encoding="utf-8")


def d04_nombre_change(base):
    """Sur la derniere ligne, le nombre de fins en retard sans que rien le dise augmente de un."""
    f, lignes, rangs = regles_de_d04(base)
    derniere = decouper(lignes[rangs[-1]])
    derniere[3] = " " + str(int(derniere[3]) + 1) + " "
    lignes[rangs[-1]] = recoller(derniere)
    f.write_text("\n".join(lignes), encoding="utf-8")


def d04_ligne_retiree(base):
    """La derniere ligne du tableau des regles est retiree."""
    f, lignes, rangs = regles_de_d04(base)
    del lignes[rangs[-1]]
    f.write_text("\n".join(lignes), encoding="utf-8")


def hypothese_hors_de_son_tableau(base):
    """H02 est separee de son tableau par une ligne vide ; elle garde toutes ses cellules."""
    f = base / "elicitation" / "hypotheses.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| H02 |"))
    lignes.insert(i, "")
    f.write_text("\n".join(lignes), encoding="utf-8")


def echanger_deux_titres(fichier, premier, second):
    """Echange deux titres de colonnes voisins, sans toucher aux lignes."""
    texte = fichier.read_text(encoding="utf-8")
    avant = "| " + premier + " | " + second + " |"
    assert texte.count(avant) == 1, "titres introuvables"
    fichier.write_text(texte.replace(avant, "| " + second + " | " + premier + " |"), encoding="utf-8")


def titres_des_lots_echanges(base):
    echanger_deux_titres(base / "lots.md", "Scénarios", "Essais")


def titres_de_l_index_echanges(base):
    echanger_deux_titres(base / "analyse" / "qqoqcp" / "README.md", "« Non dit » dans le tableau", "Points repris")


def essai_loin_de_son_scenario(base):
    """R01 quitte le lot de son scenario pour le lot suivant."""
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    lots = lignes_de_lots(texte)
    rang_du_lot = next(k for k, (i, c) in enumerate(lots) if re.search(r"\bR01\b", c[3]))
    indice, cellules = lots[rang_du_lot]
    cellules[3], n = re.subn(r"\bR01, ", "", cellules[3])
    assert n == 1, "R01 introuvable dans son lot"
    texte = recrire_lot(texte, indice, cellules)
    indice, cellules = lignes_de_lots(texte)[rang_du_lot + 1]
    cellules[3] = cellules[3].rstrip() + ", R01 "
    f.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def lot_sans_demonstration(base):
    """La derniere ligne du tableau des demonstrations est retiree."""
    f = base / "lots.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    debut = next(k for k, l in enumerate(lignes) if l.startswith("| Lot | Démonstration |"))
    fin = debut
    while fin + 1 < len(lignes) and lignes[fin + 1].startswith("|"):
        fin += 1
    assert fin - debut >= 3, "tableau des démonstrations introuvable"
    del lignes[fin]
    f.write_text("\n".join(lignes), encoding="utf-8")


def decision_en_double(base):
    """La fiche de la decision D04 existe deux fois, sous deux noms."""
    fiche = next((base / "decisions").glob("D04-*.md"))
    shutil.copyfile(fiche, fiche.with_name("D04-une-autre.md"))


def scenario_en_double(base):
    """Le scenario 12 existe deux fois, sous deux noms."""
    fiche = next((base / "analyse" / "scenarios").glob("12-*.md"))
    shutil.copyfile(fiche, fiche.with_name("12-un-autre.md"))


def essai_sans_lot_nomme(base):
    """La colonne << Quand >> de T34 ne nomme plus de lot."""
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| T34 |"))
    cellules = decouper(lignes[i])
    assert "lot" in cellules[2], "la troisième cellule de T34 ne nomme pas de lot"
    cellules[2] = " Une fois "
    lignes[i] = recoller(cellules)
    f.write_text("\n".join(lignes), encoding="utf-8")


def hypothese_mal_numerotee(base):
    """H02 est ecrite H2 : le numero reste le meme, pas sa forme."""
    f = base / "elicitation" / "hypotheses.md"
    texte = f.read_text(encoding="utf-8")
    neuf, n = re.subn(r"^\| H02 \|", "| H2 |", texte, flags=re.M)
    assert n == 1, "ligne H02 introuvable"
    f.write_text(neuf, encoding="utf-8")


CAS = [
    ("la ligne T1 écrite deux fois", doubler_t1, "essai T1 : 2 lignes dans la recette", VERIFICATEUR),
    ("R02 rattaché au scénario 1", deplacer_r02, "essai R02 : rattaché au scénario « 1 », attendu 2", VERIFICATEUR),
    ("une recette sans aucun essai", vider_la_recette, "recette.md : aucun essai", VERIFICATEUR),
    ("un essai dans deux lots", essai_dans_deux_lots, "dans plusieurs lots", VERIFICATEUR),
    ("un essai dans aucun lot", essai_dans_aucun_lot, "dans aucun lot de lots.md", VERIFICATEUR),
    ("un essai inconnu cité par un lot", essai_inconnu, "cite l'essai T99, qui n'est pas dans la recette", VERIFICATEUR),
    ("une hypothèse inconnue citée", hypothese_inconnue, "cite H199, qui n'existe pas", VERIFICATEUR),
    ("un tableau des lots illisible", lots_illisibles, "lots.md : aucun essai dans la colonne", VERIFICATEUR),
    ("une suite de caractères réservée", caracteres_reserves, "suite de caractères réservée", VERIFICATEUR),
    ("un index des fiches qui compte mal", index_des_fiches_faux, "fiche 01 : l'index annonce", VERIFICATEUR),
    ("un essai R23 sans scénario 23", essai_sans_scenario, "essai R23 : pas de scénario 23", VERIFICATEUR),
    ("l'essai T26 vidé de son texte", essai_vide, "essai T26 : cellule vide", VERIFICATEUR),
    ("un index des fiches qui se trompe de fiche", index_qui_se_trompe_de_fiche,
     "index des fiches : le libellé 11 mène à 14.md", VERIFICATEUR),
    ("la ligne T26 écrite deux fois, autrement", doubler_t26_autrement, "essai T26 : 2 lignes dans la recette",
     VERIFICATEUR),
    ("la ligne H02 écrite deux fois, autrement", doubler_h02_autrement,
     "hypotheses.md : numérotation avec trou, doublon ou désordre", VERIFICATEUR),
    ("une ligne de lot écrite autrement, qui cite un essai déjà cité", lot_de_trop_ecrit_autrement,
     "dans plusieurs lots", VERIFICATEUR),
    ("une fiche QQOQCP sans scénario", fiche_sans_scenario, "fiche 23 : pas de scénario 23", VERIFICATEUR),
    ("l'hypothèse H02 vidée de son texte", hypothese_vide, "hypothèse H02 : cellule vide", VERIFICATEUR),
    ("l'essai T34 sorti de son tableau", essai_hors_de_son_tableau, "essai T34 : ligne hors de tout tableau",
     VERIFICATEUR),
    ("l'essai R01 écrit une seconde fois sous le nom R1", essai_sous_un_autre_nom,
     "essai R1 : numéro mal écrit, attendu R01", VERIFICATEUR),
    ("l'essai T34 dans un lot de plus", essai_dans_un_lot_de_plus,
     "essai T34 : la recette le place au lot 3, lots.md au lot 10", VERIFICATEUR),
    ("D04 : deux libellés de règles échangés", d04_libelles_echanges, "la règle citée est", ORDRES),
    ("D04 : deux titres de colonnes échangés", d04_titres_echanges,
     "les titres des colonnes ne sont pas ceux que le modèle attend", ORDRES),
    ("D04 : un nombre changé", d04_nombre_change, "la décision D04 cite", ORDRES),
    ("D04 : une ligne retirée", d04_ligne_retiree, "ligne(s) dans le tableau des règles", ORDRES),
    ("l'hypothèse H02 sortie de son tableau", hypothese_hors_de_son_tableau,
     "hypothèse H02 : ligne hors de tout tableau", VERIFICATEUR),
    ("les titres « Scénarios » et « Essais » des lots échangés", titres_des_lots_echanges,
     "lots.md : 0 tableau(x) aux titres attendus pour le tableau d'ensemble", VERIFICATEUR),
    ("deux titres de l'index des fiches échangés", titres_de_l_index_echanges,
     "index des fiches : la ligne de la fiche 01 n'est pas dans le tableau attendu", VERIFICATEUR),
    ("l'essai R01 loin du lot de son scénario", essai_loin_de_son_scenario,
     "essai R01 : cité au lot 4, alors que son scénario est au lot 3", VERIFICATEUR),
    ("un lot sans démonstration", lot_sans_demonstration, "lot 9 : pas de démonstration", VERIFICATEUR),
    ("la décision D04 en double", decision_en_double, "décision D04 : 2 fichiers", VERIFICATEUR),
    ("le scénario 12 en double", scenario_en_double, "scénario 12 : 2 fichiers", VERIFICATEUR),
    ("l'essai T34 sans lot nommé", essai_sans_lot_nomme,
     "essai T34 : la colonne « Quand » doit nommer un lot, et un seul", VERIFICATEUR),
    ("l'hypothèse H02 écrite H2", hypothese_mal_numerotee, "hypothèse H2 : numéro mal écrit, attendu H02",
     VERIFICATEUR),
]


def lancer(copie, programme, langue):
    r = subprocess.run([sys.executable, "-B", str(copie / "scripts" / programme), langue],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def copier(vers):
    shutil.copytree(RACINE, vers, ignore=shutil.ignore_patterns("__pycache__"))


def main():
    langue = sys.argv[1] if len(sys.argv) > 1 else "fr"
    echecs = []
    with tempfile.TemporaryDirectory(prefix="eprouver-") as tmp:
        intacte = Path(tmp) / "intacte"
        copier(intacte)
        for programme in (VERIFICATEUR, ORDRES):
            code, sortie = lancer(intacte, programme, langue)
            if code != 0:
                echecs.append(f"la spécification intacte est refusée par {programme} :\n" + sortie)
        for n, (nom, fausser, attendu, programme) in enumerate(CAS, 1):
            copie = Path(tmp) / f"cas{n}"
            copier(copie)
            fausser(copie / langue)
            code, sortie = lancer(copie, programme, langue)
            if code == 0:
                echecs.append(f"cas {n}, {nom} : accepté par {programme}, alors qu'il devait être refusé")
            elif attendu not in sortie:
                echecs.append(f"cas {n}, {nom} : refusé par {programme}, mais sans dire « {attendu} »")
    print(f"{langue}/ : la spécification intacte, puis {len(CAS)} spécifications faussées ; "
          f"{len(echecs)} écart(s).")
    for x in echecs:
        print("  " + x)
    sys.exit(1 if echecs else 0)


if __name__ == "__main__":
    main()
