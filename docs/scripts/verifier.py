#!/usr/bin/env python3
"""Controles de forme de la specification.

    python3 scripts/verifier.py [langue]        (ou : make verifier)

Verifie :

1. que, dans tout le dossier docs/, aucun fichier que l'outil de l'hebergeur
   (Jekyll) transformerait ne contient une suite de caracteres qu'il prendrait
   pour une instruction : une accolade ouvrante suivie d'une autre accolade
   ouvrante ou d'un signe pour cent. Une telle suite, mal formee, fait echouer la
   mise en ligne de tout le site. Sont transformes : les fichiers Markdown, et
   tout fichier qui commence par un en-tete entre deux lignes de trois tirets ;
2. que chaque fichier Markdown de <langue>/ a un en-tete YAML lisible, et que
   tout fichier qui n'est pas fabrique par un programme porte la propriete
   metadata_verifiees ;
3. que chaque lien relatif mene a un fichier qui existe ;
4. que les hypotheses sont numerotees sans trou ni doublon, et que toute
   hypothese (H12), decision (D04), tout scenario (S07) et tout essai de la
   recette (R03, T2) cite existe ;
5. que chaque scenario a sa fiche QQOQCP, son essai dans la recette, et figure
   dans analyse.md ; qu'aucune fiche QQOQCP n'existe sans son scenario ;
6. que chaque essai de la recette est cite dans un lot de lots.md, et un seul
   (colonne << Essais >> du tableau d'ensemble) ;
7. que la recette n'est pas vide, qu'aucun essai n'y a deux lignes, que la
   ligne d'un essai a autant de cellules que son tableau a de colonnes, et
   qu'aucune de ces cellules n'est vide ;
8. que chaque essai R porte, dans sa deuxieme colonne, le numero du scenario
   dont il tire son nom (R02 : scenario 2), et que ce scenario existe ;
9. que l'index des fiches QQOQCP (analyse/qqoqcp/README.md) annonce, pour chaque
   fiche, autant de << non dit >> que son tableau en porte, et autant de points
   repris que sa section << Non dit >> en compte ; que chaque ligne de l'index
   mene a la fiche dont elle porte le numero, et qu'aucune fiche n'y a deux
   lignes ;
10. qu'aucune hypothese n'a perdu son texte, sa raison ou ce sur quoi elle pese.

Les controles 4 a 8 ne dependent plus de la presence d'essais : une recette
vide, ou un tableau qui ne se lit plus, est une faute et non un silence.

Une ligne de tableau se lit cellule par cellule, espaces retires : deux espaces
la ou il en faut un ne changent rien a ce que montre le tableau, et ne doivent
rien changer a ce que le programme y lit. Les numeros se comparent dans les
deux sens : un scenario sans essai est une faute, un essai sans scenario aussi.

Le programme eprouver_verifier.py (make eprouver) rejoue dix-huit
specifications faussees expres et s'assure que chacune est refusee.

Ce que le programme ne verifie pas : qu'un renvoi est pertinent, ni qu'une
cellule dit quelque chose de juste. Il dit que << S02 >> existe, pas que
l'hypothese qui le cite pese vraiment sur lui ; qu'un essai dit quoi faire et
quoi constater, pas que ce constat prouve ce qu'il annonce.

Demande PyYAML (paquet python3-yaml). Sort en erreur s'il trouve quelque chose.
"""
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML est requis : sudo apt install python3-yaml")

RACINE = Path(__file__).resolve().parent.parent
# Ecrit avec des codes de caracteres pour que ce fichier ne contienne pas lui-meme la suite cherchee.
ACCOLADES = re.compile("\x7b[\x7b\x25]")
LIEN = re.compile(r"!?\[[^\]\n]*\]\(([^)\s]+)\)")
BINAIRES = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".ico", ".woff", ".woff2"}


def sans_code(texte):
    """Retire les blocs de code et le code en ligne : un lien n'y est pas un lien."""
    texte = re.sub(r"^(```|~~~).*?^\1\s*$", "", texte, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", texte)


def cellules(ligne):
    """Les cellules d'une ligne de tableau, sans les espaces qui les entourent ; None si ce n'en est pas une."""
    ligne = ligne.strip()
    if not ligne.startswith("|"):
        return None
    ligne = ligne[1:]
    if ligne.endswith("|"):
        ligne = ligne[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", ligne)]


def lignes_de_tableau(texte, premiere):
    """Rend [(cellules, largeur)] pour les lignes de tableau dont la premiere cellule satisfait le motif.

    La largeur est le nombre de colonnes de la ligne de titres du tableau ou la ligne se trouve ;
    None quand la ligne n'est precedee d'aucune ligne de titres.
    """
    trouve, largeur, precedente = [], None, None
    for ligne in texte.splitlines():
        c = cellules(ligne)
        if c is None:
            largeur, precedente = None, None
            continue
        if precedente is not None and all(re.fullmatch(r":?-+:?", x) for x in c):
            largeur = len(precedente)
        elif re.fullmatch(premiere, c[0]):
            trouve.append((c, largeur))
        precedente = c
    return trouve


def dit_quelque_chose(cellule):
    """Vrai si la cellule contient au moins une lettre ou un chiffre : un tiret seul ne dit rien."""
    return any(x.isalnum() for x in cellule)


def main():
    langue = sys.argv[1] if len(sys.argv) > 1 else "fr"
    base = RACINE / langue
    fautes = []

    # 1. suites de caracteres reservees, dans tout docs/
    transformes = 0
    for f in sorted(p for p in RACINE.rglob("*") if p.is_file() and p.suffix.lower() not in BINAIRES):
        try:
            brut = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if f.suffix.lower() not in (".md", ".markdown") and not brut.startswith("---\n"):
            continue  # copie telle quelle par l'outil de l'hebergeur
        transformes += 1
        for n, ligne in enumerate(brut.splitlines(), 1):
            if ACCOLADES.search(ligne):
                fautes.append(f"{f.relative_to(RACINE)}:{n} : suite de caractères réservée à l'outil de l'hébergeur")

    fichiers = sorted(base.rglob("*.md"))
    textes = {}
    for f in fichiers:
        rel = f.relative_to(RACINE)
        brut = f.read_text(encoding="utf-8")
        textes[f] = brut

        # 2. en-tete
        m = re.match(r"\A---\n(.*?)\n---\n", brut, re.S)
        if not m:
            fautes.append(f"{rel} : pas d'en-tête")
            continue
        try:
            entete = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError as e:
            fautes.append(f"{rel} : en-tête illisible ({str(e).splitlines()[0]})")
            continue
        if not entete.get("genere") and "metadata_verifiees" not in entete:
            fautes.append(f"{rel} : ni « genere », ni « metadata_verifiees » dans l'en-tête")

        # 3. liens relatifs
        if f.name.endswith(".excalidraw.md"):
            continue
        # Un rapport de contre-lecteur cite, entre guillemets, des liens des fichiers qu'il a lus :
        # ils ne menent nulle part depuis son dossier, et on ne les controle pas.
        if "contre-lecture" in f.parts and f.name.startswith("rapport"):
            continue
        for cible in LIEN.findall(sans_code(brut)):
            if re.match(r"^(https?:|mailto:|#)", cible):
                continue
            chemin = (f.parent / cible.split("#")[0]).resolve()
            if not chemin.exists():
                fautes.append(f"{rel} : lien vers « {cible} », qui n'existe pas")

    # 4. hypotheses, decisions, scenarios, essais
    hyp = base / "elicitation" / "hypotheses.md"
    lignes_hyp = lignes_de_tableau(textes.get(hyp, ""), r"H\d+\b.*")
    numeros = [int(re.match(r"H(\d+)", c[0]).group(1)) for c, _ in lignes_hyp]
    if numeros != list(range(1, len(numeros) + 1)):
        fautes.append("hypotheses.md : numérotation avec trou, doublon ou désordre")
    # 10. une hypothese dit ce qu'elle suppose, pourquoi, et sur quoi elle pese
    for c, largeur in lignes_hyp:
        nom = "H" + re.match(r"H(\d+)", c[0]).group(1)
        if largeur is not None and len(c) != largeur:
            fautes.append(f"hypothèse {nom} : {len(c)} cellules pour un tableau de {largeur} colonnes")
        elif len(c) < 4 or not all(dit_quelque_chose(x) for x in c[1:4]):
            fautes.append(f"hypothèse {nom} : cellule vide")
    decisions = {p.name[:3] for p in (base / "decisions").glob("D[0-9][0-9]-*.md")}
    scenarios = sorted((base / "analyse" / "scenarios").glob("[0-9]*.md"))
    num_scenarios = {s.name[:2] for s in scenarios}
    recette = textes.get(base / "recette.md", "")
    lignes_essais = lignes_de_tableau(recette, r"[RT]\d+")
    noms_essais = [c[0] for c, _ in lignes_essais]
    essais = set(noms_essais)

    # 7. une recette vide est une faute ; un essai n'a qu'une ligne, entiere, sans cellule vide
    if not essais:
        fautes.append("recette.md : aucun essai, ni ligne R ni ligne T")
    for e in sorted(essais, key=lambda x: (x[0], int(x[1:]))):
        if noms_essais.count(e) > 1:
            fautes.append(f"essai {e} : {noms_essais.count(e)} lignes dans la recette")
    for c, largeur in lignes_essais:
        if largeur is not None and len(c) != largeur:
            fautes.append(f"essai {c[0]} : {len(c)} cellules pour un tableau de {largeur} colonnes")
        elif len(c) < 2 or not all(dit_quelque_chose(x) for x in c):
            fautes.append(f"essai {c[0]} : cellule vide")

    # 8. un essai R porte le numero de son scenario, et ce scenario existe
    for c, _ in lignes_essais:
        if not c[0].startswith("R"):
            continue
        n = int(c[0][1:])
        cellule = c[1] if len(c) > 1 else ""
        if not cellule.isdigit() or int(cellule) != n:
            fautes.append(f"essai {c[0]} : rattaché au scénario « {cellule} », attendu {n}")
        if f"{n:02d}" not in num_scenarios:
            fautes.append(f"essai {c[0]} : pas de scénario {n:02d}")
    for f, brut in textes.items():
        if f.name.endswith(".excalidraw.md"):
            continue
        rel = f.relative_to(RACINE)
        # Les rapports des contre-lecteurs sont cites tels qu'ils ont ete rendus : on n'y controle pas les renvois.
        if "contre-lecture" in f.parts and f.name.startswith("rapport"):
            continue
        for h in sorted(set(re.findall(r"\bH(\d{2,3})\b", brut))):
            if int(h) not in numeros:
                fautes.append(f"{rel} : cite H{h}, qui n'existe pas")
        for d in sorted(set(re.findall(r"\bD(\d{2})\b", brut))):
            if "D" + d not in decisions:
                fautes.append(f"{rel} : cite D{d}, qui n'existe pas")
        for s in sorted(set(re.findall(r"\bS(\d{2})\b", brut))):
            if s not in num_scenarios:
                fautes.append(f"{rel} : cite S{s}, qui n'existe pas")
        for e in sorted(set(re.findall(r"\b([RT]\d{1,2})\b", brut))):
            if e not in essais and re.match(r"^(R\d\d|T\d{1,2})$", e):
                fautes.append(f"{rel} : cite l'essai {e}, qui n'est pas dans la recette")

    # 5. scenarios
    analyse = textes.get(base / "analyse" / "analyse.md", "")
    for s in scenarios:
        n = s.name[:2]
        if not (base / "analyse" / "qqoqcp" / (n + ".md")).exists():
            fautes.append(f"scénario {n} : pas de fiche QQOQCP")
        if "scenarios/" + s.name not in analyse:
            fautes.append(f"scénario {n} : absent de analyse.md")
        if "R" + n not in essais:
            fautes.append(f"scénario {n} : pas d'essai R{n} dans la recette")
    for n in sorted({p.name[:2] for p in (base / "analyse" / "qqoqcp").glob("[0-9][0-9].md")} - num_scenarios):
        fautes.append(f"fiche {n} : pas de scénario {n}")

    # 6. chaque essai est dans un lot, et un seul
    lots = textes.get(base / "lots.md", "")
    vus = {}
    for ligne in lots.splitlines():
        c = cellules(ligne)
        if not c or not c[0].isdigit() or len(c) < 5:
            continue
        for e in sorted(set(re.findall(r"\b([RT]\d{1,2})\b", c[3]))):
            vus.setdefault(e, []).append(c[0])
    if not vus:
        fautes.append("lots.md : aucun essai dans la colonne « Essais » du tableau d'ensemble")
    for e in sorted(essais, key=lambda x: (x[0], int(x[1:]))):
        if e not in vus:
            fautes.append(f"essai {e} : dans aucun lot de lots.md")
        elif len(vus[e]) > 1:
            fautes.append(f"essai {e} : dans plusieurs lots ({', '.join(vus[e])})")

    # 9. l'index des fiches QQOQCP compte juste
    index = textes.get(base / "analyse" / "qqoqcp" / "README.md", "")
    annonces = {}
    for c, _ in lignes_de_tableau(index, r"\[\d\d\]\(\d\d\.md\)"):
        libelle, cible = re.fullmatch(r"\[(\d\d)\]\((\d\d)\.md\)", c[0]).groups()
        if libelle != cible:
            fautes.append(f"index des fiches : le libellé {libelle} mène à {cible}.md")
        if cible in annonces:
            fautes.append(f"index des fiches : la fiche {cible} y a plusieurs lignes")
        if len(c) >= 4 and c[2].isdigit() and c[3].isdigit():
            annonces[cible] = (int(c[2]), int(c[3]))
        else:
            fautes.append(f"index des fiches : la ligne de la fiche {cible} n'annonce pas deux nombres")
    for s in scenarios:
        n = s.name[:2]
        fiche = textes.get(base / "analyse" / "qqoqcp" / f"{n}.md")
        if fiche is None:
            continue  # deja signale au controle 5
        if n not in annonces:
            fautes.append(f"fiche {n} : absente de l'index des fiches (qqoqcp/README.md)")
            continue
        tableau = "\n".join(l for l in fiche.splitlines() if l.startswith("| **"))
        dans_tableau = len(re.findall(r"\*\*non dit", tableau, re.I))
        m = re.search(r"^## Non dit[^\n]*\n(.*?)(?=^## |\Z)", fiche, re.M | re.S)
        repris = len(re.findall(r"^- ", m.group(1), re.M)) if m else 0
        if (dans_tableau, repris) != annonces[n]:
            fautes.append(f"fiche {n} : l'index annonce {annonces[n][0]} « non dit » dans le tableau et "
                          f"{annonces[n][1]} point(s) repris ; la fiche en a {dans_tableau} et {repris}")

    print(f"{langue}/ : {len(fichiers)} fichiers Markdown, {len(numeros)} hypothèses, "
          f"{len(decisions)} décisions, {len(scenarios)} scénarios, {len(essais)} essais ; "
          f"{transformes} fichiers de docs/ passés au contrôle des caractères réservés ; {len(fautes)} faute(s).")
    for x in fautes:
        print("  " + x)
    sys.exit(1 if fautes else 0)


if __name__ == "__main__":
    main()
