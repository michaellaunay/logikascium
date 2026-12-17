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
   dans analyse.md ;
6. que chaque essai de la recette est cite dans un lot de lots.md, et un seul
   (colonne << Essais >> du tableau d'ensemble) ;
7. que la recette n'est pas vide, et qu'aucun essai n'y a deux lignes ;
8. que chaque essai R porte, dans sa deuxieme colonne, le numero du scenario
   dont il tire son nom (R02 : scenario 2) ;
9. que l'index des fiches QQOQCP (analyse/qqoqcp/README.md) annonce, pour chaque
   fiche, autant de << non dit >> que son tableau en porte, et autant de points
   repris que sa section << Non dit >> en compte.

Les controles 4 a 8 ne dependent plus de la presence d'essais : une recette
vide, ou un tableau qui ne se lit plus, est une faute et non un silence. Le
programme eprouver_verifier.py (make eprouver) rejoue dix specifications
faussees expres et s'assure que chacune est refusee.

Ce que le programme ne verifie pas : qu'un renvoi est pertinent. Il dit que
<< S02 >> existe, pas que l'hypothese qui le cite pese vraiment sur lui.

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
    numeros = [int(x) for x in re.findall(r"^\| H(\d+)", textes.get(hyp, ""), re.M)]
    if numeros != list(range(1, len(numeros) + 1)):
        fautes.append("hypotheses.md : numérotation avec trou, doublon ou désordre")
    decisions = {p.name[:3] for p in (base / "decisions").glob("D[0-9][0-9]-*.md")}
    scenarios = sorted((base / "analyse" / "scenarios").glob("[0-9]*.md"))
    num_scenarios = {s.name[:2] for s in scenarios}
    recette = textes.get(base / "recette.md", "")
    lignes_essais = re.findall(r"^\| ([RT]\d+) \|", recette, re.M)
    essais = set(lignes_essais)

    # 7. une recette vide est une faute ; un essai n'a qu'une ligne
    if not essais:
        fautes.append("recette.md : aucun essai, ni ligne R ni ligne T")
    for e in sorted(essais, key=lambda x: (x[0], int(x[1:]))):
        if lignes_essais.count(e) > 1:
            fautes.append(f"essai {e} : {lignes_essais.count(e)} lignes dans la recette")

    # 8. un essai R porte le numero de son scenario
    for m in re.finditer(r"^\| R(\d+) \|([^|]*)\|", recette, re.M):
        cellule = m.group(2).strip()
        if not cellule.isdigit() or int(cellule) != int(m.group(1)):
            fautes.append(f"essai R{m.group(1)} : rattaché au scénario « {cellule} », attendu {int(m.group(1))}")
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

    # 6. chaque essai est dans un lot, et un seul
    lots = textes.get(base / "lots.md", "")
    vus = {}
    for ligne in lots.splitlines():
        m = re.match(r"^\| (\d+) \|", ligne)
        if not m:
            continue
        cellules = [c.strip() for c in ligne.strip().strip("|").split("|")]
        if len(cellules) < 5:
            continue
        for e in re.findall(r"\b([RT]\d{1,2})\b", cellules[3]):
            vus.setdefault(e, []).append(m.group(1))
    if not vus:
        fautes.append("lots.md : aucun essai dans la colonne « Essais » du tableau d'ensemble")
    for e in sorted(essais, key=lambda x: (x[0], int(x[1:]))):
        if e not in vus:
            fautes.append(f"essai {e} : dans aucun lot de lots.md")
        elif len(vus[e]) > 1:
            fautes.append(f"essai {e} : dans plusieurs lots ({', '.join(vus[e])})")

    # 9. l'index des fiches QQOQCP compte juste
    index = textes.get(base / "analyse" / "qqoqcp" / "README.md", "")
    annonces = {m.group(1): (int(m.group(2)), int(m.group(3)))
                for m in re.finditer(r"^\| \[(\d\d)\]\(\d\d\.md\) \|[^|]*\| *(\d+) *\| *(\d+) *\|", index, re.M)}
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
