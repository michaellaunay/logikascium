#!/usr/bin/env python3
"""Lecture commune du Markdown de la specification.

Le verificateur (verifier.py) et le controle des ordres de passage
(ordres_de_passage.py) lisent les memes fichiers : ils les lisent ici, de la
meme facon, pour ne juger que ce qu'un lecteur voit.

- Un tableau ne compte que s'il s'affiche en tableau : ses lignes ne sont ni
  dans un bloc de code, ni en retrait de quatre espaces ou plus ; sa ligne de
  tirets a autant de colonnes que ses titres.
- Une cellule ne dit que ce qu'elle affiche : ni commentaire ni balise HTML,
  ni la cible d'un lien, ni le nom d'un lien defini a part.
- Un lien mene quelque part meme quand il porte un titre, quand sa cible est
  entre chevrons, ou quand elle est definie a part, par une ligne [nom]: cible.

La cinquieme contre-lecture (19 decembre 2026) a montre que les deux programmes
lisaient chacun a sa facon, et lisaient un tableau la ou le lecteur voit du
code : c'est ce que ce fichier corrige.
"""
import html
import re

# Ecrit avec des codes de caracteres : \x60 est l'accent grave.
BARRIERE = re.compile(r" {0,3}(\x60{3,}|~{3,})(.*)$")
CODE_EN_LIGNE = re.compile(r"\x60[^\x60\n]*\x60")
TITRE_DE_LIEN = r"(?:\s+(?:\"[^\"\n]*\"|'[^'\n]*'|\([^()\n]*\)))?"
LIEN = re.compile(r"!?\[[^\]\n]*\]\(\s*(<[^<>\n]*>|[^()\s]+)" + TITRE_DE_LIEN + r"\s*\)")
DEFINITION = re.compile(r" {0,3}\[([^\]\n^][^\]\n]*)\]:\s*(<[^<>\n]*>|\S+)" + TITRE_DE_LIEN + r"\s*$")


def lignes_hors_code(texte):
    """Les lignes du texte, dans l'ordre ; celles d'un bloc de code sont rendues vides.

    Un bloc de code s'ouvre par une ligne de trois accents graves ou de trois tildes au moins, precedee de
    trois espaces au plus, et se ferme par une ligne du meme signe, au moins aussi longue, que rien ne suit.
    Les numeros de ligne sont conserves ; un bloc qui ne se ferme pas court jusqu'a la fin du fichier.
    """
    rendu, signe, longueur = [], None, 0
    for ligne in texte.splitlines():
        m = BARRIERE.match(ligne)
        if signe is None:
            if m and not (m.group(1)[0] == "\x60" and "\x60" in m.group(2)):
                signe, longueur = m.group(1)[0], len(m.group(1))
                rendu.append("")
            else:
                rendu.append(ligne)
        else:
            if m and m.group(1)[0] == signe and len(m.group(1)) >= longueur and not m.group(2).strip():
                signe = None
            rendu.append("")
    return rendu


def sans_code(texte):
    """Le texte sans ses blocs de code ni son code en ligne : un lien n'y est pas un lien."""
    return CODE_EN_LIGNE.sub("", "\n".join(lignes_hors_code(texte)))


def cellules(ligne):
    """Les cellules d'une ligne de tableau, sans les espaces qui les entourent ; None si ce n'en est pas une.

    Une ligne en retrait de quatre espaces ou plus, ou d'une tabulation, s'affiche comme du code.
    """
    if re.match(r" {0,3}\t| {4}", ligne):
        return None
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
    Une ligne ecrite dans un bloc de code n'est pas lue du tout.
    """
    trouve, titres, precedente = [], None, None
    for ligne in lignes_hors_code(texte):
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
    for ligne in lignes_hors_code(texte):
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


def traits_boiteux(texte):
    """Rend [(numero de ligne, colonnes des titres, colonnes des tirets)] pour chaque ligne de tirets qui
    suit une ligne de titres sans avoir autant de colonnes qu'elle : ce qui suit ne s'affiche pas en tableau."""
    trouve, dans_un_tableau, precedente = [], False, None
    for n, ligne in enumerate(lignes_hors_code(texte), 1):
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


def nom_de_reference(nom):
    """Le nom d'un lien defini a part, tel que Markdown le compare : sans casse, espaces reduits."""
    return " ".join(nom.split()).casefold()


def definitions(texte):
    """Les liens definis a part, par une ligne [nom]: cible, hors du code : {nom: cible}.

    Une telle ligne ne s'affiche pas ; son nom n'est pas un texte que le lecteur voit.
    """
    trouve = {}
    for ligne in lignes_hors_code(texte):
        m = DEFINITION.match(ligne)
        if m:
            trouve.setdefault(nom_de_reference(m.group(1)), m.group(2).strip("<>"))
    return trouve


def cibles_des_liens(texte):
    """Les cibles de tous les liens du texte, hors du code : ecrites dans le lien, avec ou sans titre, entre
    chevrons ou non, ou definies a part."""
    hors_code = sans_code(texte)
    return [c.strip("<>") for c in LIEN.findall(hors_code)] + list(definitions(texte).values())


def texte_visible(cellule, definis=()):
    """Ce qu'un lecteur voit d'une cellule : sans commentaire ni balise HTML, sans la cible d'un lien ni le
    nom d'un lien defini a part, les entites remplacees par leur caractere."""
    t = re.sub(r"<!--.*?(-->|\Z)", "", cellule, flags=re.S)
    t = re.sub(r"</?[A-Za-z][A-Za-z0-9-]*(\s[^>]*)?/?>", "", t)
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)

    def par_reference(m):
        nom = m.group(2) if m.group(2).strip() else m.group(1)
        return m.group(1) if nom_de_reference(nom) in definis else m.group(0)

    t = re.sub(r"!?\[([^\]]*)\]\[([^\]]*)\]", par_reference, t)
    return html.unescape(t)


def dit_quelque_chose(cellule, definis=()):
    """Vrai si la cellule montre au moins une lettre ou un chiffre : un tiret seul ne dit rien, un
    commentaire HTML ou un lien sans texte non plus."""
    return any(x.isalnum() for x in texte_visible(cellule, definis))
