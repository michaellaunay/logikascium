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
   (colonne << Essais >> du tableau d'ensemble, reconnu a ses titres) ; qu'un
   lot ne cite aucun essai que la recette n'a pas ;
7. que la recette n'est pas vide, qu'aucun essai n'y a deux lignes, que chaque
   ligne d'essai est dans le tableau prevu pour elle, reconnu a ses titres,
   qu'elle a autant de cellules que ce tableau a de colonnes, et qu'aucune de
   ces cellules n'est vide ; que le numero d'un essai est ecrit d'une seule
   facon (R01, T1) ;
8. que chaque essai R porte, dans sa deuxieme colonne, le numero du scenario
   dont il tire son nom (R02 : scenario 2), et que ce scenario existe ;
9. que l'index des fiches QQOQCP (analyse/qqoqcp/README.md) annonce, pour chaque
   fiche, autant de << non dit >> que son tableau en porte, et autant de points
   repris que sa section << Non dit >> en compte ; que chaque ligne de l'index
   mene a la fiche dont elle porte le numero, qu'aucune fiche n'y a deux
   lignes, et que le tableau de l'index porte les titres attendus ;
10. qu'aucune hypothese n'a perdu son texte, sa raison ou ce sur quoi elle
    pese ; que chaque ligne d'hypothese est dans un tableau qui porte les
    titres attendus, et que son numero est ecrit d'une seule facon (H02) ;
11. que le plan des lots se tient : les lots sont numerotes sans trou ni
    doublon ; chaque lot a sa demonstration, et chaque demonstration son lot ;
    chaque scenario est dans un lot, et un seul ; un essai R est dans le lot de
    son scenario ; un essai T est dans le lot que nomme sa colonne << Quand >> ;
12. qu'aucune decision ni aucun scenario n'a deux fichiers ;
13. qu'un tableau en est un : la ligne de tirets, sous les titres, a autant de
    colonnes qu'eux, sans quoi rien ne s'affiche en tableau ; que chaque ligne
    d'un tableau attendu (essais, hypotheses, lots, demonstrations, index des
    fiches) porte un identifiant lisible ; qu'aucune cellule obligatoire n'est
    vide de texte visible ; et qu'aucun fichier ne porte de commentaire ni de
    balise HTML hors du code : ce texte-la ne s'affiche pas ;
14. qu'un fichier dit qui il est : pour une decision, un scenario, une fiche
    QQOQCP et un croquis, le nom du fichier, le type et le numero de l'en-tete
    et le titre s'accordent.

Les controles 4 a 8 ne dependent plus de la presence d'essais : une recette
vide, ou un tableau qui ne se lit plus, est une faute et non un silence.

Une ligne de tableau se lit cellule par cellule, espaces retires : deux espaces
la ou il en faut un ne changent rien a ce que montre le tableau, et ne doivent
rien changer a ce que le programme y lit. Les numeros se comparent dans les
deux sens : un scenario sans essai est une faute, un essai sans scenario aussi.

Un tableau se reconnait a ses titres, et une colonne a son titre, pas a son
rang : une ligne sortie de son tableau, ou deux titres echanges, changent ce
que le lecteur comprend, et sont des fautes. Les titres attendus sont ecrits
plus bas, en francais ; qui renomme une colonne les y renomme aussi.

Le programme eprouver_verifier.py (make eprouver) rejoue cinquante-quatre
specifications faussees expres et s'assure que chacune est refusee.

Ce que le programme ne verifie pas : qu'un renvoi est pertinent, ni qu'une
cellule dit quelque chose de juste. Il dit que << S02 >> existe, pas que
l'hypothese qui le cite pese vraiment sur lui ; qu'un essai dit quoi faire et
quoi constater, pas que ce constat prouve ce qu'il annonce ; qu'un lot a une
demonstration, pas qu'elle montre ce que ses essais constatent.

Demande PyYAML (paquet python3-yaml). Sort en erreur s'il trouve quelque chose.
"""
import html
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

# Les titres auxquels le programme reconnait les tableaux qu'il lit.
TITRES_HYPOTHESES = ("#", "Ce qui est supposé", "Pourquoi ce choix par défaut", "Pèse sur", "Tranché")
TITRES_ESSAIS_R = ("N°", "Scénario", "Préparer", "Faire", "Constater", "Qui")
TITRES_ESSAIS_T = ("N°", "Ce que l'on constate", "Quand", "Qui", "Vient de")
TITRES_LOTS = ("Lot", "Ce qu'il livre", "Scénarios", "Essais", "Décisions")
TITRES_DEMONSTRATIONS = ("Lot", "Démonstration")
TITRES_INDEX = ("Fiche", "Scénario", "« Non dit » dans le tableau", "Points repris", "Hypothèses concernées")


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


def est_un_trait(c):
    """Vrai pour la ligne de tirets qui suit les titres d'un tableau."""
    return bool(c) and all(re.fullmatch(r":?-+:?", x) for x in c)


def lignes_de_tableau(texte, premiere):
    """Rend [(cellules, titres)] pour les lignes de tableau dont la premiere cellule satisfait le motif.

    Les titres sont ceux du tableau ou la ligne se trouve ; None quand la ligne n'est precedee d'aucune
    ligne de titres : elle n'est alors dans aucun tableau, et ne s'affiche pas comme une ligne de tableau.
    """
    trouve, titres, precedente = [], None, None
    for ligne in texte.splitlines():
        c = cellules(ligne)
        if c is None:
            titres, precedente = None, None
            continue
        if titres is None and precedente is not None and est_un_trait(c) and len(c) == len(precedente):
            titres = tuple(precedente)
        elif re.fullmatch(premiere, c[0]):
            trouve.append((c, titres))
        precedente = c
    return trouve


def tableaux(texte):
    """Rend [(titres, lignes)] : chaque tableau du texte, avec ses titres et les cellules de ses lignes."""
    trouve, courant, precedente = [], None, None
    for ligne in texte.splitlines():
        c = cellules(ligne)
        if c is None:
            courant, precedente = None, None
            continue
        if courant is None and precedente is not None and est_un_trait(c) and len(c) == len(precedente):
            courant = (tuple(precedente), [])
            trouve.append(courant)
        elif courant is not None:
            courant[1].append(c)
        precedente = c
    return trouve


def rang(nom):
    """La lettre et le nombre d'un essai : R01 et R1 ont le meme rang."""
    return (nom[0], int(nom[1:]))


def forme_attendue(nom):
    """R01 pour l'essai d'un scenario, T1 pour un autre essai."""
    return f"R{int(nom[1:]):02d}" if nom[0] == "R" else f"T{int(nom[1:])}"


def traits_boiteux(texte):
    """Rend [(numero de ligne, colonnes des titres, colonnes des tirets)] pour chaque ligne de tirets qui
    suit une ligne de titres sans avoir autant de colonnes qu'elle : ce qui suit ne s'affiche pas en tableau."""
    trouve, dans_un_tableau, precedente, cloture = [], False, None, None
    for n, ligne in enumerate(texte.splitlines(), 1):
        m = re.match(r"\s*(\x60\x60\x60|~~~)", ligne)
        if m and cloture is None:
            cloture, dans_un_tableau, precedente = m.group(1), False, None
            continue
        if cloture is not None:
            if m and m.group(1) == cloture:
                cloture = None
            continue
        c = cellules(ligne)
        if c is None:
            dans_un_tableau, precedente = False, None
            continue
        if not dans_un_tableau and precedente is not None and est_un_trait(c):
            if len(c) == len(precedente):
                dans_un_tableau = True
            else:
                trouve.append((n, len(precedente), len(c)))
        precedente = c
    return trouve


def texte_visible(cellule):
    """Ce qu'un lecteur voit d'une cellule : sans commentaire ni balise HTML, sans la cible d'un lien,
    les entites remplacees par leur caractere."""
    t = re.sub(r"<!--.*?(-->|\Z)", "", cellule, flags=re.S)
    t = re.sub(r"</?[A-Za-z][A-Za-z0-9-]*(\s[^>]*)?/?>", "", t)
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    return html.unescape(t)


def dit_quelque_chose(cellule):
    """Vrai si la cellule montre au moins une lettre ou un chiffre : un tiret seul ne dit rien, un
    commentaire HTML ou un lien sans texte non plus."""
    return any(x.isalnum() for x in texte_visible(cellule))


def identite(base, f, entete, brut):
    """Rend les fautes d'un fichier qui ne dit pas qui il est : nom, type, numero et titre doivent s'accorder."""
    genres = (
        ("decisions", r"D(\d\d)-.*\.md", "decision", "numero", "décision D{n:02d}",
         r"Décision D(\d+)", r"# D(\d+) "),
        ("scenarios", r"(\d\d)-.*\.md", "scenario", "numero", "scénario {n:02d}", r"Scénario (\d+)", None),
        ("qqoqcp", r"(\d\d)\.md", "qqoqcp", "scenario", "fiche {n:02d}", r"QQOQCP (\d+)", r"# QQOQCP (\d+) "),
        ("croquis", r"(\d\d)-(?!.*\.excalidraw\.md).*\.md", "croquis", None, "croquis {n:02d}",
         r"Croquis (\d+)", r"# Croquis (\d+) "),
    )
    fautes = []
    for dossier, motif, genre, champ, nom, dans_le_titre, dans_le_h1 in genres:
        m = re.fullmatch(motif, f.name)
        if f.parent.name != dossier or not m:
            continue
        n = int(m.group(1))
        qui = nom.format(n=n)
        if entete.get("type") != genre:
            fautes.append(f"{qui} : l'en-tête dit type « {entete.get('type')} », attendu « {genre} »")
        if champ is not None:
            if champ not in entete:
                fautes.append(f"{qui} : pas de « {champ} » dans l'en-tête")
            elif entete[champ] != n:
                fautes.append(f"{qui} : l'en-tête dit {champ} {entete[champ]}")
        t = re.search(dans_le_titre, str(entete.get("titre", "")))
        if not t or int(t.group(1)) != n:
            fautes.append(f"{qui} : le titre de l'en-tête ne porte pas son numéro (« {entete.get('titre')} »)")
        if dans_le_h1 is not None:
            h1 = re.search(r"^# .*$", brut, re.M)
            t = re.match(dans_le_h1, h1.group(0)) if h1 else None
            if not t or int(t.group(1)) != n:
                fautes.append(f"{qui} : son titre ne porte pas son numéro (« {h1.group(0) if h1 else ''} »)")
    return fautes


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
        # 14. un fichier dit qui il est
        fautes.extend(identite(base, f, entete, brut))

        # 3. liens relatifs
        if f.name.endswith(".excalidraw.md"):
            continue
        # Un rapport de contre-lecteur cite, entre guillemets, des liens des fichiers qu'il a lus :
        # ils ne menent nulle part depuis son dossier, et on ne les controle pas.
        if "contre-lecture" in f.parts and f.name.startswith("rapport"):
            continue
        # 13. un tableau en est un ; rien d'invisible hors du code
        for n, titres, tirets in traits_boiteux(brut):
            fautes.append(f"{rel}:{n} : la ligne de tirets a {tirets} colonne(s) pour {titres} titre(s) : "
                          "ce n'est plus un tableau")
        hors_code = sans_code(brut)
        if "<!--" in hors_code:
            fautes.append(f"{rel} : commentaire HTML, dont le texte ne s'affiche pas")
        balise = re.search(r"</?[A-Za-z][A-Za-z0-9-]*(\s[^>\n]*)?/?>", hors_code)
        if balise:
            fautes.append(f"{rel} : balise HTML hors du code (« {balise.group(0)[:40]} »)")
        for cible in LIEN.findall(hors_code):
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
    for c, titres in lignes_hyp:
        nom = "H" + re.match(r"H(\d+)", c[0]).group(1)
        if not re.fullmatch(r"H\d{2,3}( ★)?", c[0]):
            fautes.append(f"hypothèse {nom} : numéro mal écrit, attendu H{int(nom[1:]):02d}")
        if titres is None:
            fautes.append(f"hypothèse {nom} : ligne hors de tout tableau")
        elif titres != TITRES_HYPOTHESES:
            fautes.append(f"hypothèse {nom} : dans un tableau qui n'a pas les titres attendus "
                          f"({' | '.join(TITRES_HYPOTHESES)})")
        elif len(c) != len(titres):
            fautes.append(f"hypothèse {nom} : {len(c)} cellules pour un tableau de {len(titres)} colonnes")
        elif not all(dit_quelque_chose(x) for x in c[1:4]):
            fautes.append(f"hypothèse {nom} : cellule vide")

    for titres, lignes in tableaux(textes.get(hyp, "")):
        if titres != TITRES_HYPOTHESES:
            continue
        for c in lignes:
            if not re.fullmatch(r"H\d+\b.*", c[0]):
                fautes.append(f"hypotheses.md : ligne illisible dans le tableau des hypothèses (« {c[0][:30]} »)")

    # 12. une decision, un scenario : un seul fichier
    fiches_decisions = sorted(p.name for p in (base / "decisions").glob("D[0-9][0-9]-*.md"))
    decisions = {n[:3] for n in fiches_decisions}
    for d in sorted(decisions):
        combien = sum(1 for n in fiches_decisions if n[:3] == d)
        if combien > 1:
            fautes.append(f"décision {d} : {combien} fichiers")
    scenarios = sorted((base / "analyse" / "scenarios").glob("[0-9]*.md"))
    num_scenarios = {s.name[:2] for s in scenarios}
    for n in sorted(num_scenarios):
        combien = sum(1 for s in scenarios if s.name[:2] == n)
        if combien > 1:
            fautes.append(f"scénario {n} : {combien} fichiers")
    recette = textes.get(base / "recette.md", "")
    lignes_essais = lignes_de_tableau(recette, r"[RT]\d+")
    noms_essais = [c[0] for c, _ in lignes_essais]
    essais = set(noms_essais)

    # 7. une recette vide est une faute ; un essai n'a qu'une ligne, entiere, dans son tableau, sans cellule vide
    if not essais:
        fautes.append("recette.md : aucun essai, ni ligne R ni ligne T")
    groupes = {}
    for nom in noms_essais:
        groupes.setdefault(rang(nom), []).append(nom)
    for cle in sorted(groupes):
        attendu = forme_attendue(groupes[cle][0])
        for nom in sorted(set(groupes[cle])):
            if nom != attendu:
                fautes.append(f"essai {nom} : numéro mal écrit, attendu {attendu}")
        if len(groupes[cle]) > 1:
            fautes.append(f"essai {attendu} : {len(groupes[cle])} lignes dans la recette")
    lot_dit = {}
    for c, titres in lignes_essais:
        attendus = TITRES_ESSAIS_R if c[0].startswith("R") else TITRES_ESSAIS_T
        if titres is None:
            fautes.append(f"essai {c[0]} : ligne hors de tout tableau")
        elif titres != attendus:
            fautes.append(f"essai {c[0]} : dans un tableau qui n'a pas les titres attendus ({' | '.join(attendus)})")
        elif len(c) != len(titres):
            fautes.append(f"essai {c[0]} : {len(c)} cellules pour un tableau de {len(titres)} colonnes")
        elif not all(dit_quelque_chose(x) for x in c):
            fautes.append(f"essai {c[0]} : cellule vide")
        elif c[0].startswith("T"):
            # 11. un essai T nomme le lot ou il passe pour la premiere fois
            nommes = sorted(set(re.findall(r"\blot (\d+)\b", c[titres.index("Quand")])), key=int)
            if len(nommes) != 1:
                fautes.append(f"essai {c[0]} : la colonne « Quand » doit nommer un lot, et un seul")
            else:
                lot_dit[c[0]] = nommes[0]

    # 13. toute ligne d'un tableau d'essais porte un numero lisible
    for titres, lignes in tableaux(recette):
        if titres not in (TITRES_ESSAIS_R, TITRES_ESSAIS_T):
            continue
        for c in lignes:
            if not re.fullmatch(r"[RT]\d+", c[0]):
                fautes.append(f"recette.md : ligne illisible dans un tableau d'essais (« {c[0][:30]} »)")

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
            if e not in essais:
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

    # 6. chaque essai est dans un lot, et un seul ; 11. le plan des lots se tient
    lots = tableaux(textes.get(base / "lots.md", ""))
    ensemble = [lignes for titres, lignes in lots if titres == TITRES_LOTS]
    montres = [lignes for titres, lignes in lots if titres == TITRES_DEMONSTRATIONS]
    vus, lots_du_scenario, numeros_lots = {}, {}, []
    if len(ensemble) != 1:
        fautes.append(f"lots.md : {len(ensemble)} tableau(x) aux titres attendus pour le tableau d'ensemble "
                      f"({' | '.join(TITRES_LOTS)})")
    else:
        for c in ensemble[0]:
            if len(c) != len(TITRES_LOTS) or not c[0].isdigit():
                fautes.append(f"lots.md : ligne du tableau d'ensemble illisible (« {c[0]} »)")
                continue
            if not all(dit_quelque_chose(x) for x in c):
                fautes.append(f"lots.md : cellule vide à la ligne du lot {c[0]}")
            numeros_lots.append(int(c[0]))
            for e in sorted(set(re.findall(r"\b([RT]\d+)\b", c[TITRES_LOTS.index("Essais")])), key=rang):
                vus.setdefault(e, []).append(c[0])
            for s in sorted(set(re.findall(r"\b(\d+)\b", c[TITRES_LOTS.index("Scénarios")])), key=int):
                lots_du_scenario.setdefault(int(s), []).append(c[0])
        if numeros_lots != list(range(len(numeros_lots))):
            fautes.append("lots.md : lots numérotés avec trou, doublon ou désordre")
        if not vus:
            fautes.append("lots.md : aucun essai dans la colonne « Essais » du tableau d'ensemble")
        for e in sorted(essais, key=rang):
            if e not in vus:
                fautes.append(f"essai {e} : dans aucun lot de lots.md")
            elif len(vus[e]) > 1:
                fautes.append(f"essai {e} : dans plusieurs lots ({', '.join(vus[e])})")
            elif e in lot_dit and lot_dit[e] != vus[e][0]:
                fautes.append(f"essai {e} : la recette le place au lot {lot_dit[e]}, lots.md au lot {vus[e][0]}")
            elif e[0] == "R" and lots_du_scenario.get(int(e[1:]), vus[e]) != vus[e]:
                fautes.append(f"essai {e} : cité au lot {vus[e][0]}, alors que son scénario est au lot "
                              f"{', '.join(lots_du_scenario[int(e[1:])])}")
        for e in sorted(set(vus) - essais, key=rang):
            fautes.append(f"lots.md : le lot {vus[e][0]} cite l'essai {e}, qui n'est pas dans la recette")
        if vus:
            for n in sorted(num_scenarios):
                ou = lots_du_scenario.get(int(n), [])
                if len(ou) != 1:
                    fautes.append(f"scénario {n} : dans {len(ou)} lot(s) de lots.md (colonne « Scénarios »), attendu 1")
            for n in sorted(set(lots_du_scenario) - {int(x) for x in num_scenarios}):
                fautes.append(f"lots.md : cite le scénario {n}, qui n'existe pas")
        if len(montres) != 1:
            fautes.append(f"lots.md : {len(montres)} tableau(x) aux titres attendus pour les démonstrations "
                          f"({' | '.join(TITRES_DEMONSTRATIONS)})")
        else:
            demontres = []
            for c in montres[0]:
                if len(c) != len(TITRES_DEMONSTRATIONS) or not c[0].isdigit() or not dit_quelque_chose(c[1]):
                    fautes.append(f"lots.md : ligne du tableau des démonstrations illisible ou vide (« {c[0]} »)")
                    continue
                demontres.append(int(c[0]))
            for n in sorted(set(numeros_lots) - set(demontres)):
                fautes.append(f"lot {n} : pas de démonstration dans lots.md")
            for n in sorted(set(demontres) - set(numeros_lots)):
                fautes.append(f"lots.md : une démonstration pour le lot {n}, qui n'est pas dans le tableau d'ensemble")
            if len(demontres) != len(set(demontres)):
                fautes.append("lots.md : un lot a plusieurs démonstrations")

    # 9. l'index des fiches QQOQCP compte juste
    index = textes.get(base / "analyse" / "qqoqcp" / "README.md", "")
    annonces = {}
    for titres, lignes in tableaux(index):
        if titres != TITRES_INDEX:
            continue
        for c in lignes:
            if not re.fullmatch(r"\[\d\d\]\(\d\d\.md\)", c[0]):
                fautes.append(f"index des fiches : ligne illisible (« {c[0][:30]} »)")
    for c, titres in lignes_de_tableau(index, r"\[\d\d\]\(\d\d\.md\)"):
        libelle, cible = re.fullmatch(r"\[(\d\d)\]\((\d\d)\.md\)", c[0]).groups()
        if libelle != cible:
            fautes.append(f"index des fiches : le libellé {libelle} mène à {cible}.md")
        if cible in annonces:
            fautes.append(f"index des fiches : la fiche {cible} y a plusieurs lignes")
        annonces.setdefault(cible, None)
        if titres != TITRES_INDEX or len(c) != len(TITRES_INDEX):
            fautes.append(f"index des fiches : la ligne de la fiche {cible} n'est pas dans le tableau attendu "
                          f"({' | '.join(TITRES_INDEX)})")
            continue
        dans_le_tableau, repris = c[TITRES_INDEX.index("« Non dit » dans le tableau")], c[TITRES_INDEX.index("Points repris")]
        if dans_le_tableau.isdigit() and repris.isdigit():
            annonces[cible] = (int(dans_le_tableau), int(repris))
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
        if annonces[n] is None:
            continue  # ligne illisible, deja signalee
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
