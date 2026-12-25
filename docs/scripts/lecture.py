#!/usr/bin/env python3
"""Lecture commune du Markdown de la specification.

Le verificateur (verifier.py) et le controle des ordres de passage
(ordres_de_passage.py) lisent les memes fichiers : ils les lisent ici, de la
meme facon, pour ne juger que ce qu'un lecteur voit.

Depuis la sixieme contre-lecture (21 decembre 2026), ce fichier ne devine plus
le Markdown par des motifs : il le fait lire par markdown-it-py, regle sur
CommonMark avec les tableaux, et travaille sur ce que ce lecteur en tire.
La septieme (22 decembre 2026) a montre ce que cette lecture laissait encore
passer : le texte qui remplace une image comptait pour du texte affiche, une
cible de lien etait decodee avant d'etre decoupee, et une ligne de tableau
ecrite dans une citation n'etait pas cherchee. La huitieme (22 decembre 2026) en
a montre quatre de plus : un chemin termine par un point, qu'un navigateur lit
comme un dossier ; une barre oblique ecrite par son code, qu'il ne lit pas
comme un separateur ; une ligne qui s'affiche comme une ligne de tableau sans
commencer, dans le fichier, par une barre verticale ; une image dont la cible
n'est pas une image.

- Un titre est un titre qui s'affiche : pas une ligne de diese ecrite dans un
  bloc de code.
- Un tableau ne compte que s'il s'affiche en tableau. Une ligne qui commence
  par une barre verticale et ne s'affiche dans aucun tableau est une ligne
  egaree : elle est rendue a part, avec son numero. Il en va de meme d'une
  ligne qui s'affiche avec une barre verticale en tete sans en avoir une dans
  le fichier, parce que la barre y est ecrite par son code ou derriere une
  barre oblique inversee : le lecteur y voit la meme chose.
- Une cellule a deux lectures. Ce qui est ecrit sert a lire un identifiant,
  qui doit etre ecrit tel quel, sans gras ni lien. Ce qui se voit sert a savoir
  si la cellule dit quelque chose, et ce qu'elle nomme : ni la cible d'un
  lien, ni son titre, ni un commentaire.
- Une ligne de tableau a autant de cellules que le tableau a de colonnes : le
  lecteur de Markdown n'affiche pas celles de trop, et affiche vides celles
  qui manquent. Le nombre de cellules ecrites est donc compte a part.
- Une image n'est pas du texte : quand elle s'affiche, le lecteur ne voit pas
  le texte qui la remplace. Ce texte n'entre donc pas dans ce qui se voit ; il
  est rendu a part. Une image n'a sa place ni dans une cellule de tableau ni
  dans un titre, ou les programmes lisent des numeros : elle y est rendue a
  part aussi.
- Un lien mene la ou le lecteur de Markdown le resout : cible entre
  parentheses qui en contient d'autres, titre, chevrons, definition a part,
  meme ecrite sur deux lignes. Sa cible est rendue telle qu'elle est ecrite :
  c'est decouper() qui en separe le chemin, la question et le titre vise,
  avant de decoder chacun, comme le fait un navigateur. Un chemin se lit
  segment par segment, comme une adresse et non comme un chemin du poste : un
  dernier segment vide, ou fait d'un ou deux points, annonce un dossier ; une
  barre oblique ecrite par son code ne separe rien pour un navigateur, et
  n'est donc pas admise. Un lien defini a part et jamais employe ne
  s'affiche pas : il compte pour ce qu'il vise, pas pour un lien que le
  lecteur peut suivre. Un lien ecrit qui ne s'affiche pas en lien, parce que
  sa cible contient une espace ou que son nom n'est defini nulle part, est
  rendu a part.
- Une ancre est celle que GitHub donne a un titre : minuscules ; lettres,
  chiffres, tirets et soulignes gardes ; espaces devenues tirets ; un numero
  pour un titre repete.
- Un renvoi se lit dans le texte tel qu'il s'affiche : une entite qui cache
  un chiffre n'y change rien.
- GitHub et le site ne lisent pas tout a fait le meme Markdown que ce
  lecteur. Hors du code, sept ecritures sont rendues a part, parce que l'un
  des deux en fait autre chose que du texte : le tilde, qui barre un texte
  sur GitHub ; l'accolade suivie de deux-points, qui donne une instruction
  au lecteur du site, jusqu'a cacher un passage ; deux dollars qui se
  suivent, qui y ouvrent une formule ; deux dollars dans un meme paragraphe
  ou une meme cellule, entre lesquels GitHub compose une formule, qui peut
  ne rien afficher ; le crochet suivi d'un accent circonflexe, qui appelle
  une note de bas de page ; l'asterisque suivi d'un crochet, qui y definit
  une abreviation ; la case a cocher en tete d'une puce, que GitHub dessine.
- Un caractere qui ne se voit pas, une espace qui n'est pas l'espace
  ordinaire, une lettre d'un autre alphabet que le latin, un chiffre d'une
  autre ecriture, un signe qui se pose sur le caractere d'avant : chacun
  change ce que le programme lit sans changer ce que l'auteur voit, ou
  l'inverse. Ils sont rendus a part, qu'ils soient ecrits tels quels ou par
  leur code.

Les cinq premieres contre-lectures avaient chacune trouve une ecriture que les
motifs ne prevoyaient pas. La sixieme en a trouve sept de plus, et a propose
de confier la lecture a un seul lecteur de Markdown : c'est fait ici.

Limites. GitHub affiche ces fichiers avec un lecteur de la meme famille que
celui-ci ; le site les rend avec un autre (kramdown), qui affiche par exemple
en tableau des lignes sans ligne de tirets. Les deux suivent les memes regles
pour ce que la specification emploie ; un ecart entre eux, sur une ecriture
rare, ne serait pas vu. Un tableau ne s'ecrit ni dans une citation ni dans une
liste : une ligne qui y commence par une barre verticale est rendue a part,
qu'elle s'y affiche en tableau ou non.

Demande markdown-it-py (paquet python3-markdown-it).
"""
import hashlib
import re
import sys
import unicodedata
from urllib.parse import unquote

try:
    from markdown_it import MarkdownIt
except ImportError:
    sys.exit("markdown-it-py est requis : sudo apt install python3-markdown-it")

LECTEUR = MarkdownIt("commonmark").enable("table")
ENTETE = re.compile(r"\A---\n.*?\n---\n", re.S)
BARRE = re.compile(r"(?<!\\)\|")
# Ce que GitHub ou le site lisent autrement que du texte, hors du code.
AUTREMENT = ("~", "{:", "$$", "[^", "*[")
# Le nom d'une image entre deux deux-points, un mot en minuscules : la documentation de GitHub dit qu'il en fait
# cette image, sans dire dans quels textes ; rien n'a ete publie pour le voir.
RACCOURCI = re.compile(r"(?<![A-Za-z0-9:/]):[a-z][a-z0-9_+-]*:(?![A-Za-z0-9/])")
# Une adresse que GitHub reconnait seule, et dont il fait un lien : aucun controle ne la suit.
ADRESSE_NUE = re.compile(r"(?<![^\s*_~(])(?:www\.|https?://)[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)+")
# Une adresse de courriel ecrite nue : GitHub en fait un lien aussi, que rien ne suit non plus.
COURRIEL_NU = re.compile(r"(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")
# Le numero ecrit en tete d'un element de liste numerotee, quand le lecteur de Markdown ne le rend pas.
NUMERO_DE_LISTE = re.compile(r"\s*(?:>\s*)*([0-9]{1,9})[.)]")
# Une ligne de tableau ecrite dans une citation ou dans une liste : les marques, puis une barre verticale.
AILLEURS_QU_EN_TETE = re.compile(r"\s*(?:(?:>|[-*+]|[0-9]{1,9}[.)])[ \t]*)+\|")
CASE_A_COCHER = re.compile(r"\[[ xX]\](?:\s|$)")
# Un segment de chemin qu'un navigateur retire : un point ou deux, ecrits tels quels ou par leur code.
POINTS = re.compile(r"(?:\.|%2e){1,2}", re.I)


def cellules(ligne):
    """Les cellules ecrites sur une ligne qui commence par une barre verticale, sans les espaces qui les
    entourent ; None pour toute autre ligne. Une barre precedee d'une barre oblique inversee ne separe rien."""
    ligne = ligne.strip()
    if not ligne.startswith("|"):
        return None
    ligne = ligne[1:]
    if ligne.endswith("|") and not ligne.endswith("\\|"):
        ligne = ligne[:-1]
    return [c.strip() for c in BARRE.split(ligne)]


def cellules_ecrites(ligne):
    """Le nombre de cellules ecrites sur une ligne qui s'affiche dans un tableau, comptees comme le lecteur
    de Markdown les compte : une barre en tete et une barre en fin de ligne ne font pas de cellule."""
    c = BARRE.split(ligne.strip())
    if c and c[0] == "":
        c.pop(0)
    if c and c[-1] == "":
        c.pop()
    return len(c)


def est_un_trait(c):
    """Vrai pour la ligne de tirets qui suit les titres d'un tableau."""
    return bool(c) and all(re.fullmatch(r":?-+:?", x) for x in c)


def visible(jetons, code=True):
    """Ce qu'un lecteur voit d'une suite de jetons en ligne : le texte, et le code si on le demande. Ni balise
    ni commentaire HTML, ni la cible ni le titre d'un lien, ni le texte qui remplace une image : quand l'image
    s'affiche, le lecteur ne le voit pas."""
    morceaux = []
    for j in jetons or []:
        if j.type == "text" or (code and j.type == "code_inline"):
            morceaux.append(j.content)
        elif j.type in ("softbreak", "hardbreak"):
            morceaux.append(" ")
    return "".join(morceaux)


def remplacements(jetons):
    """Le texte qui remplace chaque image d'une suite de jetons en ligne."""
    trouve = []
    for j in jetons or []:
        if j.type == "image":
            dedans = "".join(e.content for e in j.children or [] if e.type in ("text", "code_inline"))
            trouve.append(dedans if j.children else j.content)
    return trouve


def decouper(cible):
    """(chemin, question posee ou non, titre vise, barre finale) d'une cible de lien relative, telle qu'elle
    est ecrite.

    Le decoupage se fait avant le decodage, comme dans un navigateur : un diese ou un point d'interrogation
    ecrit par son code fait partie du chemin, et ne separe rien. La barre finale est gardee a part : elle
    annonce un dossier. Un dernier segment fait d'un point ou de deux, ecrits tels quels ou par leur code,
    l'annonce aussi : un navigateur le retire et garde la barre qui le precede.
    """
    reste, _, titre_vise = cible.partition("#")
    chemin, question, _ = reste.partition("?")
    dernier = chemin.rsplit("/", 1)[-1]
    annonce = bool(chemin) and (dernier == "" or POINTS.fullmatch(dernier) is not None)
    return unquote(chemin), bool(question), unquote(titre_vise), annonce


def barre_codee(cible):
    """Vrai si le chemin d'une cible relative ecrit une barre oblique par son code : le depot y lit un
    separateur une fois le code decode, un navigateur n'en lit pas, et ils ne visent plus le meme fichier."""
    chemin = cible.partition("#")[0].partition("?")[0]
    return re.search(r"%2f", chemin, re.I) is not None


def segment_vide(cible):
    """Vrai si le chemin d'une cible relative ecrit deux barres obliques de suite. Un navigateur y lit un
    segment vide, et c'est lui qu'un double point retire, a la place du dossier qui precede ; le depot n'y lit
    qu'une barre. Les deux ne visent plus le meme fichier."""
    chemin = cible.partition("#")[0].partition("?")[0]
    return "//" in chemin


ENTREE = re.compile(r"^## Entrée ([0-9]+), ([0-9]{1,2})(?:er)? ([a-zéû]+) ([0-9]{4}) :")
MOIS = {"janvier": 1, "février": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6, "juillet": 7, "août": 8,
        "septembre": 9, "octobre": 10, "novembre": 11, "décembre": 12}


class Entree:
    """Une entree du journal : son numero, son jour (annee, mois, jour), sa premiere et sa derniere ligne dans
    le fichier, et son texte, du titre a la ligne qui precede l'entree suivante."""
    __slots__ = ("numero", "jour", "debut", "fin", "texte")

    def __init__(self, numero, jour, debut, fin, texte):
        self.numero, self.jour, self.debut, self.fin, self.texte = numero, jour, debut, fin, texte


def entrees_du_journal(brut):
    """Les entrees d'un journal, dans l'ordre du fichier. Une entree commence a un titre de deuxieme niveau
    de la forme << Entrée 3, 16 décembre 2026 : >>, et va jusqu'au titre de l'entree suivante."""
    lignes = brut.split("\n")
    debuts = [(i, ENTREE.match(l)) for i, l in enumerate(lignes)]
    debuts = [(i, m) for i, m in debuts if m and m.group(3) in MOIS]
    trouve = []
    for k, (i, m) in enumerate(debuts):
        fin = debuts[k + 1][0] if k + 1 < len(debuts) else len(lignes)
        jour = (int(m.group(4)), MOIS[m.group(3)], int(m.group(2)))
        trouve.append(Entree(int(m.group(1)), jour, i + 1, fin, "\n".join(lignes[i:fin]).rstrip()))
    return trouve


def empreinte(texte):
    """L'empreinte d'une entree du journal : celle de son texte, tel qu'il est ecrit."""
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def chapeau_du_journal(brut):
    """Le chapeau d'un journal : de son titre a la ligne qui precede sa premiere entree, sans l'en-tete du
    fichier, dont la date change a chaque reprise. Il dit les regles du fichier, et se garde comme une entree,
    sous le numero 0."""
    lignes = brut.split("\n")
    entrees = entrees_du_journal(brut)
    premiere = entrees[0].debut - 1 if entrees else len(lignes)
    titre = next((i for i, l in enumerate(lignes[:premiere]) if l.startswith("# ")), None)
    return "" if titre is None else "\n".join(lignes[titre:premiere]).rstrip()


def blancs_de_trop(brut, entrees):
    """Les numeros des morceaux d'un journal, 0 pour le chapeau, qui ne se terminent pas par leur derniere
    ligne de texte, sans espace apres elle, suivie d'une ligne vide au plus : celle qui precede le titre de
    l'entree suivante, ou la fin du fichier. L'empreinte d'un morceau ne compte pas ces blancs : sans cette
    regle, on en ajouterait sans qu'elle change."""
    lignes = brut.split("\n")
    fins = ([(0, entrees[0].debut - 1)] if entrees else []) + [(e.numero, e.fin) for e in entrees]
    trouve = []
    for numero, fin in fins:
        # lignes[fin - 1] est la derniere ligne du morceau : du texte sans espace final, ou une ligne vide que
        # precede une telle ligne.
        derniere = lignes[fin - 1] if fin >= 1 else ""
        if derniere == "" and fin >= 2:
            derniere = lignes[fin - 2]
        if not derniere.strip() or derniere != derniere.rstrip():
            trouve.append(numero)
    return trouve


def lignes_vues(jetons):
    """Ce qu'un lecteur voit d'une suite de jetons en ligne, ligne par ligne, code compris."""
    lignes, courante = [], []
    for j in jetons or []:
        if j.type in ("text", "code_inline"):
            courante.append(j.content)
        elif j.type in ("softbreak", "hardbreak"):
            lignes.append("".join(courante))
            courante = []
    lignes.append("".join(courante))
    return lignes


def liens_de(jetons):
    """Rend ([(texte visible, cible)] pour les liens, [cible] pour les images) d'une suite de jetons en ligne.
    Les cibles sont rendues telles qu'elles sont ecrites : decouper() les separe et les decode.

    Une image n'est pas un lien : le lecteur la voit, ou voit le texte qui la remplace, et ne peut pas la suivre.
    """
    liens, images, ouverts = [], [], []
    for j in jetons or []:
        if j.type == "link_open":
            ouverts.append((j.attrGet("href") or "", []))
            continue
        if j.type == "link_close":
            if ouverts:
                cible, dedans = ouverts.pop()
                liens.append((visible(dedans), cible))
            continue
        for _, dedans in ouverts:
            dedans.append(j)
        if j.type == "image":
            images.append(j.attrGet("src") or "")
    return liens, images


def est_latin(x):
    """Vrai pour une lettre de l'alphabet latin, accentuee ou non, et pour un chiffre ordinaire."""
    return x.isalnum() and (x.isascii() or unicodedata.name(x, "").startswith("LATIN "))


def dit_quelque_chose(vu):
    """Vrai si ce qui se voit montre au moins une lettre ou un chiffre : un tiret seul ne dit rien, une espace
    insecable non plus, ni une lettre d'une autre ecriture qui ne s'afficherait pas."""
    return any(est_latin(x) for x in vu)


def refuses(texte):
    """[(numero de ligne, code du caractere, pourquoi)] pour chaque caractere que la specification n'emploie
    pas, parce qu'il trompe l'oeil ou le programme."""
    trouve = []
    for n, ligne in enumerate(texte.split("\n"), 1):
        for ch in ligne:
            if ch in " \t" or "!" <= ch <= "~":
                continue
            genre = unicodedata.category(ch)
            if genre == "Zs":
                pourquoi = "espace qui n'est pas l'espace ordinaire"
            elif genre[0] in "ZC":
                pourquoi = "caractère qui ne se voit pas"
            elif genre[0] == "M":
                pourquoi = "signe qui se pose sur le caractère d'avant"
            elif genre == "Nd":
                pourquoi = "chiffre d'une autre écriture"
            elif genre[0] == "L" and not unicodedata.name(ch, "").startswith("LATIN "):
                pourquoi = "lettre d'un autre alphabet"
            else:
                continue
            trouve.append((n, f"U+{ord(ch):04X}", pourquoi))
    return trouve


def ancre(titre):
    """L'ancre que GitHub donne a un titre."""
    garde = "".join(x for x in titre.strip().lower()
                    if x.isalnum() or x in "-_ " or unicodedata.category(x)[0] == "M")
    return garde.replace(" ", "-")


class Ligne:
    """Une ligne de tableau.

    numero     son numero dans le fichier
    brutes     ses cellules telles qu'elles sont ecrites
    visibles   ses cellules telles qu'elles se voient ; None pour une ligne egaree
    ecrites    le nombre de cellules ecrites sur la ligne, qui peut differer du nombre de colonnes
    titres     les titres du tableau ou elle s'affiche ; None pour une ligne egaree
    """
    __slots__ = ("numero", "brutes", "visibles", "ecrites", "titres")

    def __init__(self, numero, brutes, ecrites, affichee):
        self.numero, self.brutes, self.ecrites = numero, brutes, ecrites
        self.visibles, self.titres = ([], ()) if affichee else (None, None)


class Tableau:
    """Un tableau qui s'affiche : ses titres tels qu'ils se voient, ses lignes, et ses bornes dans le fichier."""
    __slots__ = ("titres", "lignes", "debut", "fin")

    def __init__(self, debut, fin):
        self.titres, self.lignes, self.debut, self.fin = (), [], debut, fin


class Document:
    """Un fichier Markdown, tel que le lecteur de Markdown le rend.

    titres      [(niveau, texte visible, numero de ligne)]
    tableaux    [Tableau]
    liens_vus   [(texte visible, cible)] pour les liens qui s'affichent : ceux que le lecteur peut suivre
    liens       toutes les cibles, telles qu'elles sont ecrites : liens qui s'affichent, images, liens definis
                a part
    images      les cibles des images, telles qu'elles sont ecrites
    barres_vues [(numero de ligne, extrait)] pour chaque ligne qui s'affiche, hors de tout tableau, avec une
                barre verticale en tete
    remplace    [(numero de ligne, texte)] pour le texte qui remplace chaque image
    images_ou   [(numero de ligne, "une cellule de tableau" ou "un titre")] pour chaque image ecrite la ou les
                programmes lisent des numeros
    ailleurs    [numero de ligne] pour chaque ligne de tableau ecrite dans une citation ou dans une liste
    html        [(numero de ligne, extrait)] pour chaque balise ou commentaire HTML hors du code
    restes      [(numero de ligne, extrait)] pour chaque lien ecrit qui ne s'affiche pas en lien
    autrement   [(numero de ligne, ecriture)] pour chaque ecriture que GitHub ou le site lisent autrement
    numeros     [(numero de ligne, numero ecrit, numero affiche)] pour chaque element d'une liste numerotee dont
                le numero ecrit n'est pas celui que le lecteur affiche : il ne retient que le premier numero d'une
                liste, et compte ensuite de un en un
    texte       tout ce qui s'affiche, code compris : c'est la qu'on cherche les renvois
    """

    def __init__(self, brut):
        self.brut = brut
        entete = ENTETE.match(brut)
        # Les lignes de l'en-tete sont rendues vides : les numeros de ligne restent ceux du fichier.
        corps = "\n" * entete.group(0).count("\n") + brut[entete.end():] if entete else brut
        self.lignes = corps.split("\n")
        self.env = {}
        self.jetons = LECTEUR.parse(corps, self.env)
        self.titres, self.tableaux, self.liens, self.liens_vus, self.html, self.restes = [], [], [], [], [], []
        self.autrement, self.remplace, self.images_ou, self.images, self.barres_vues = [], [], [], [], []
        self.en_code, self.en_tableau = set(), set()
        self.numeros = []
        self._ancres = None
        morceaux, tableau, ligne, dans_les_titres = [], None, None, False
        for i, j in enumerate(self.jetons):
            if j.type in ("fence", "code_block"):
                self.en_code.update(range(j.map[0], j.map[1]))
                morceaux.append(j.content)
            elif j.type == "html_block":
                self.html.append((j.map[0] + 1, j.content.strip()))
            elif j.type == "heading_open":
                self.titres.append((int(j.tag[1]), visible(self.jetons[i + 1].children), j.map[0] + 1))
                if remplacements(self.jetons[i + 1].children):
                    self.images_ou.append((j.map[0] + 1, "un titre"))
            elif j.type == "ordered_list_open":
                affiche = int(j.attrGet("start") or 1)
                for x in self.jetons[i + 1:]:
                    if x.type == "ordered_list_close" and x.level == j.level:
                        break
                    if x.type == "list_item_open" and x.level == j.level + 1:
                        ecrit = x.info if x.info and x.info.isdigit() else None
                        if ecrit is None and x.map:
                            m = NUMERO_DE_LISTE.match(self.lignes[x.map[0]])
                            ecrit = m.group(1) if m else None
                        if ecrit is not None and int(ecrit) != affiche:
                            self.numeros.append((x.map[0] + 1 if x.map else 0, int(ecrit), affiche))
                        affiche += 1
            elif j.type == "list_item_open":
                suite = [x for x in self.jetons[i + 1:i + 3] if x.type == "inline"]
                if suite and CASE_A_COCHER.match(suite[0].content):
                    self.autrement.append((j.map[0] + 1, "[ ] ou [x] en tête d'une puce"))
            elif j.type == "table_open":
                tableau = Tableau(j.map[0], j.map[1])
                self.tableaux.append(tableau)
                self.en_tableau.update(range(j.map[0], j.map[1]))
            elif j.type == "table_close":
                tableau = None
            elif j.type == "thead_open":
                dans_les_titres = True
            elif j.type == "thead_close":
                dans_les_titres = False
            elif j.type == "tr_open" and tableau is not None:
                ligne = Ligne(j.map[0] + 1, [], cellules_ecrites(self.lignes[j.map[0]]), True)
            elif j.type == "tr_close" and ligne is not None:
                if dans_les_titres:
                    tableau.titres = tuple(ligne.visibles)
                else:
                    ligne.titres = tableau.titres
                    tableau.lignes.append(ligne)
                ligne = None
            elif j.type == "inline":
                numero = j.map[0] + 1 if j.map else 0
                vu = visible(j.children)
                trouves, images = liens_de(j.children)
                morceaux.append(vu)
                self.liens_vus.extend(trouves)
                self.liens.extend([cible for _, cible in trouves] + images)
                self.images.extend(images)
                if ligne is None:
                    for rang, vue in enumerate(lignes_vues(j.children)):
                        if vue.lstrip().startswith("|"):
                            self.barres_vues.append((numero + rang, vue.strip()[:60]))
                for e in j.children or []:
                    if e.type == "html_inline":
                        self.html.append((numero, e.content.strip()))
                hors_code = "".join(e.content for e in j.children or [] if e.type == "text")
                reste = re.search(r"\]\(|\]\[", hors_code)
                if reste:
                    self.restes.append((numero, hors_code[max(0, reste.start() - 25):reste.end() + 25]))
                self.autrement.extend((numero, ecriture) for ecriture in AUTREMENT if ecriture in hors_code)
                self.autrement.extend((numero, m.group(0)) for m in RACCOURCI.finditer(hors_code))
                dans_un_lien = 0
                for e in j.children or []:
                    if e.type == "link_open":
                        dans_un_lien += 1
                    elif e.type == "link_close":
                        dans_un_lien -= 1
                    elif e.type == "text" and not dans_un_lien:
                        self.autrement.extend((numero, m.group(0)) for m in ADRESSE_NUE.finditer(e.content))
                        self.autrement.extend((numero, m.group(0)) for m in COURRIEL_NU.finditer(e.content))
                if "$$" not in hors_code and hors_code.count("$") > 1:
                    self.autrement.append((numero, "$ … $"))
                self.remplace.extend((numero, texte) for texte in remplacements(j.children))
                if ligne is not None and remplacements(j.children):
                    self.images_ou.append((numero, "une cellule de tableau"))
                if ligne is not None:
                    ligne.brutes.append(j.content)
                    ligne.visibles.append(vu)
        for definition in self.env.get("references", {}).values():
            self.liens.append(definition.get("href", ""))
        self.texte = "\n".join(morceaux)
        self.ailleurs = [i + 1 for i, l in enumerate(self.lignes)
                         if i not in self.en_code and AILLEURS_QU_EN_TETE.match(l)]

    def premiers_titres(self):
        """Les titres de premier niveau qui s'affichent."""
        return [texte for niveau, texte, _ in self.titres if niveau == 1]

    def ancres(self):
        """Les ancres des titres du fichier, telles que GitHub les donne."""
        if self._ancres is None:
            vues, self._ancres = {}, set()
            for _, texte, _ in self.titres:
                a = ancre(texte)
                n = vues.get(a, 0)
                vues[a] = n + 1
                self._ancres.add(a if n == 0 else f"{a}-{n}")
        return self._ancres

    def egarees(self):
        """Les lignes qui commencent par une barre verticale et ne s'affichent dans aucun tableau : le lecteur
        y voit du texte et des barres."""
        trouve = []
        for i, ligne in enumerate(self.lignes):
            if i in self.en_code or i in self.en_tableau:
                continue
            c = cellules(ligne)
            if c is not None:
                trouve.append(Ligne(i + 1, c, len(c), False))
        return trouve

    def groupes_egares(self):
        """Les lignes egarees, par suites de lignes qui se touchent."""
        groupes = []
        for l in self.egarees():
            if groupes and groupes[-1][-1].numero == l.numero - 1:
                groupes[-1].append(l)
            else:
                groupes.append([l])
        return groupes

    def identifiees(self, motif):
        """Les lignes dont la premiere cellule, telle qu'elle est ecrite, satisfait le motif, dans l'ordre du
        fichier : celles qui s'affichent dans un tableau, et les lignes egarees."""
        trouve = [l for t in self.tableaux for l in t.lignes if l.brutes and re.fullmatch(motif, l.brutes[0])]
        trouve += [l for l in self.egarees() if l.brutes and re.fullmatch(motif, l.brutes[0])]
        return sorted(trouve, key=lambda l: l.numero)

    def puces_sous(self, debut_du_titre):
        """Le nombre de puces de premier rang sous le titre de deuxieme niveau qui commence ainsi, jusqu'au
        titre suivant de ce niveau ; None si ce titre ne s'affiche pas."""
        compte, dedans = None, False
        for i, j in enumerate(self.jetons):
            if j.type == "heading_open" and j.tag == "h2":
                dedans = visible(self.jetons[i + 1].children).startswith(debut_du_titre)
                if dedans and compte is None:
                    compte = 0
            elif dedans and j.type == "list_item_open" and j.level == 1:
                compte += 1
        return compte
