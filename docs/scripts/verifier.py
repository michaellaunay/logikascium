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
3. que chaque lien relatif mene a un fichier qui existe, et, s'il vise un
   titre, que ce titre est dans le fichier vise ; qu'aucun lien n'est sans
   cible, et que tout lien ecrit s'affiche en lien ; la cible est decoupee
   en chemin, question et titre vise avant d'etre decodee, comme dans un
   navigateur : un diese ecrit par son code fait partie du chemin ; une barre
   finale annonce un dossier, comme un dernier segment fait d'un point ou de
   deux ; un lien relatif ne pose pas de question, n'ecrit pas une barre
   oblique par son code, et n'en ecrit pas deux de suite : un navigateur y lit
   un segment vide, que le depot ne lit pas ; son chemin, une fois son code
   lu, ne porte aucun caractere de commande ; un lien ne vise pas une partie
   d'un fichier dont ce controle ne lit pas les titres, mais le fichier
   entier ; la cible d'une image est un fichier d'image ;
4. que les hypotheses sont numerotees sans trou ni doublon, et que toute
   hypothese (H12), decision (D04), tout scenario (S07) et tout essai de la
   recette (R03, T2) cite existe ;
5. que chaque scenario a sa fiche QQOQCP, son essai dans la recette, et
   qu'analyse.md y mene par un lien qui s'affiche ; qu'aucune fiche QQOQCP
   n'existe sans son scenario ;
6. que chaque essai de la recette est cite dans un lot de lots.md, et un seul
   (colonne << Essais >> du tableau d'ensemble, reconnu a ses titres) ; qu'un
   lot ne cite aucun essai que la recette n'a pas, et n'en cite aucun deux
   fois, pas plus qu'un scenario ;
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
    un essai, un scenario, un lot sont ceux que la cellule affiche, pas ceux
    que porte la cible ou le titre d'un lien, ni le texte qui remplace une
    image ; les cellules que ce programme interprete s'ecrivent en texte seul,
    et d'une facon prevue : << Quand >> et << Qui >> d'un essai T, << Essais >>
    et << Scenarios >> d'un lot ;
12. qu'aucune decision ni aucun scenario n'a deux fichiers ;
13. qu'un tableau en est un : aucune ligne qui commence par une barre verticale
    ne reste hors d'un tableau qui s'affiche, qu'elle commence ainsi dans le
    fichier ou seulement a l'affichage ; toute ligne d'un tableau, dans
    tout fichier, a autant de cellules que le tableau a de colonnes ; chaque
    ligne d'un tableau attendu (essais, hypotheses, lots, demonstrations, index
    des fiches) porte un identifiant lisible ; aucune cellule obligatoire
    n'est vide de texte visible ; aucun fichier ne porte de commentaire ni
    de balise HTML hors du code : ce texte-la ne s'affiche pas ; aucune image
    n'est ecrite dans une cellule de tableau ni dans un titre ; aucune ligne
    de tableau n'est ecrite dans une citation ou dans une liste ;
14. qu'un fichier dit qui il est : pour une decision, un scenario, une fiche
    QQOQCP et un croquis, le nom du fichier, le type et le numero de l'en-tete
    et le titre s'accordent ; que ce titre est le seul titre de premier niveau
    qui s'affiche ; que ce numero est un nombre entier, et qu'aucune cle d'un
    en-tete n'est ecrite deux fois ;
15. qu'un renvoi est ecrit d'une seule facon et se lit jusqu'au bout de ses
    chiffres (une hypothese 116 ecrite avec un zero devant n'est pas H116),
    dans ce qui est ecrit comme dans ce qui s'affiche, texte et code ; que le
    tableau des hypotheses et les deux tableaux d'essais existent, a leurs
    titres ;
16. qu'aucun fichier ne porte un caractere qui trompe l'oeil ou le programme :
    une espace qui n'est pas l'espace ordinaire, un caractere qui ne se voit
    pas, une lettre d'un autre alphabet que le latin, un chiffre d'une autre
    ecriture, un signe qui se pose sur le caractere d'avant ; qu'il soit ecrit
    tel quel ou par son code ;
17. qu'aucun fichier n'emploie, hors du code, une ecriture que GitHub ou le
    site lisent autrement que du texte : un tilde, qui barre ; une accolade
    suivie de deux-points, deux dollars qui se suivent, deux dollars dans un
    meme paragraphe ou une meme cellule, un crochet suivi d'un accent
    circonflexe, un asterisque suivi d'un crochet, une case a cocher en tete
    d'une puce ; ni une adresse ecrite nue (www. ou http), ni une adresse
    de courriel ecrite nue, dont GitHub fait un lien qu'aucun controle ne
    suit : elle s'ecrit dans un lien, ou en code ;
18. que le journal ne se reecrit pas : ses entrees sont numerotees sans trou ;
    sous son titre, il ne porte que des entrees, chacune ouverte par un titre
    de la forme attendue ; son chapeau, du titre a la premiere entree, et
    chacune de ses entrees sont encore, lettre pour lettre, ceux dont
    l'empreinte a ete gardee dans elicitation/journal.sha256, le chapeau sous
    le numero 0 ; ce fichier porte ses lignes dans l'ordre, de 0 a la derniere
    entree, sans trou ; une entree sans empreinte est une faute, que make
    journal ne repare que pour les dernieres entrees, et une empreinte sans
    entree aussi ; chaque morceau se termine par sa derniere ligne de texte,
    suivie d'une ligne vide au plus ; et, quand le dossier est dans un depot
    Git, chaque empreinte que portait son dernier enregistrement est encore
    dans le fichier, inchangee et dans le meme ordre ;
19. qu'une reponse du porteur du projet est citee par les hypotheses qu'elle
    tranche, et par elles seules : une colonne << Tranche >> remplie commence
    par un jour, nomme une reponse que le journal porte, et la cite en entier,
    d'un guillemet a l'autre ; elle peut en citer plusieurs, et chacune est
    jugee : ses mots, et le jour sous lequel elle est citee, le dernier que la
    colonne ecrit avant elle, de quelque facon qu'il soit ponctue, qui est
    celui de l'entree du journal ou elle se lit ; les mots << Reponse Q... >> n'y
    sont ecrits que pour citer ainsi, une forme que le programme ne lit pas
    etant une faute et non un silence ; quand la question du journal nomme des
    hypotheses, elles seules citent sa reponse ; le journal dit lui-meme, dans
    un tableau << Reponse | Hypotheses qui la citent >>, quelles hypotheses
    citent chaque reponse, la derniere ligne ecrite pour une reponse
    l'emportant, et les deux listes se comparent dans les deux sens ; toute
    reponse donnee apres le jour ou le fichier des hypotheses a ete cree a sa
    ligne, et est citee ainsi par une hypothese au moins ;
20. qu'une decision et les hypotheses disent la meme chose de ce qui les lie :
    la ligne << Fonde >> d'une fiche de decision cite chaque hypothese dont la
    colonne << Pese sur >> nomme cette decision, et n'en cite aucune autre ;
21. qu'une liste numerotee porte les numeros que le lecteur affiche : il ne
    retient que le premier numero d'une liste et compte ensuite de un en un,
    si bien qu'un numero saute ou repete s'affiche autrement qu'il est ecrit ;
22. que le texte du bandeau de copie n'a qu'une source : hors des rapports de
    contre-lecture et du journal, tout texte qui commence, en gras, par
    << Copie du >> ou << Copy made on >> porte une date et rien d'autre dans sa
    partie en gras, et se poursuit, dates et heures mises a part, comme l'un
    des textes des deux tableaux d'etats du croquis 02 ; la section de ce
    croquis qui rappelle les redactions d'avant n'est pas comparee, ni un
    texte abrege par des points de suspension.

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

La lecture du Markdown est commune au controle des ordres de passage : elle est
dans lecture.py, qui la confie a un lecteur de Markdown (markdown-it-py). Ce
programme ne juge que ce que ce lecteur rend : un titre, un tableau, une
cellule, un lien sont ceux qui s'affichent. Deux exceptions, voulues : un
identifiant (H02, T35, le numero d'un lot) se lit tel qu'il est ecrit dans sa
cellule, sans gras ni lien ; et un renvoi se cherche aussi dans le texte brut,
pour qu'un renvoi faux ne se cache ni dans l'en-tete ni dans un lien defini a
part.

Les rapports de contre-lecture et les dessins ne passent que les controles 1
et 2 : les premiers sont gardes tels qu'ils ont ete rendus et citent les
fautes qu'ils denoncent, les seconds sont fabriques.

Le programme eprouver_verifier.py (make eprouver) rejoue des specifications
faussees expres et s'assure que chacune est refusee, puis des retouches que
rien n'interdit, et s'assure que chacune est acceptee : il en dit le nombre.

Ce que le programme ne verifie pas : qu'un renvoi est pertinent, ni qu'une
cellule dit quelque chose de juste. Il dit qu'une reponse est citee dans ses
mots, pas qu'elle est bien lue, ni que le verdict ecrit devant elle est le bon. Il dit que << S02 >> existe, pas que
l'hypothese qui le cite pese vraiment sur lui ; qu'un essai dit quoi faire et
quoi constater, pas que ce constat prouve ce qu'il annonce ; qu'un lot a une
demonstration, pas qu'elle montre ce que ses essais constatent. Il ne suit pas
les liens qui sortent du depot, ni les titres vises dans un rapport de
contre-lecture, garde tel qu'il a ete rendu. La comparaison au depot Git ne
porte que sur ce qui n'est pas encore enregistre : le journal et ses
empreintes reecrits ensemble, puis enregistres, s'accordent de nouveau, et
seul l'historique du depot le montre.

Demande PyYAML et markdown-it-py (paquets python3-yaml et python3-markdown-it).
Sort en erreur s'il trouve quelque chose.
"""
import re
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML est requis : sudo apt install python3-yaml")

from lecture import (MOIS, Document, barre_codee, blancs_de_trop, chapeau_du_journal, decouper, dit_quelque_chose,
                     empreinte, entrees_du_journal, est_un_trait, refuses, segment_vide)

RACINE = Path(__file__).resolve().parent.parent
# Ecrit avec des codes de caracteres pour que ce fichier ne contienne pas lui-meme la suite cherchee.
ACCOLADES = re.compile("\x7b[\x7b\x25]")
BINAIRES = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".ico", ".woff", ".woff2"}
# Ce qu'une image peut viser : un fichier qu'un navigateur affiche en image.
IMAGES = {".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp"}
AILLEURS = re.compile(r"^(https?:|mailto:)")

# Les titres auxquels le programme reconnait les tableaux qu'il lit.
TITRES_HYPOTHESES = ("#", "Ce qui est supposé", "Pourquoi ce choix par défaut", "Pèse sur", "Tranché")
TITRES_REPONSES = ("#", "Question", "Pourquoi elle compte", "Réponse")
TITRES_RATTACHEMENTS = ("Réponse", "Hypothèses qui la citent")
TITRES_ESSAIS_R = ("N°", "Scénario", "Préparer", "Faire", "Constater", "Qui")
TITRES_ESSAIS_T = ("N°", "Ce que l'on constate", "Quand", "Qui", "Vient de")
TITRES_LOTS = ("Lot", "Ce qu'il livre", "Scénarios", "Essais", "Décisions")
TITRES_DEMONSTRATIONS = ("Lot", "Démonstration")
TITRES_INDEX = ("Fiche", "Scénario", "« Non dit » dans le tableau", "Points repris", "Hypothèses concernées")
# Les cellules que ce programme interprete : du texte seul, ecrit d'une facon prevue.
QUAND = re.compile(r"(?:Une fois|Une fois par correction|Après chaque [^,|]+), (?:au|à la fin du|à partir du) lot [0-9]+"
                   r"(?: : [^|]+)?")
QUI = ("Programme", "Personne", "Programme, personne")
ESSAIS_D_UN_LOT = re.compile(r"[RT][0-9]+(?:, [RT][0-9]+)*")
SCENARIOS_D_UN_LOT = re.compile(r"Aucun|Aucun en entier|[0-9]+(?:, [0-9]+)*")
# Le bandeau de copie : sa partie en gras, puis ce qui se compare une fois les dates et les heures mises a part.
BANDEAU = re.compile(r"\*\*(Copie du|Copy made on)([^*]*)\*\*")
JOUR_ECRIT = re.compile(r"[0-9]{1,2}(?:er)? (?:" + "|".join(MOIS) + r")(?: [0-9]{4})?"
                        r"|[0-9]{1,2} (?:January|February|March|April|May|June|July|August|September|October|November"
                        r"|December)(?: [0-9]{4})?")
HEURE = re.compile(r"[0-9]{1,2} h [0-9]{2}|[0-9]{1,2}:[0-9]{2} (?:am|pm)")
DATE_SEULE = re.compile(r" (?:" + JOUR_ECRIT.pattern + r")\.")
# Les sections du croquis 02 qui font foi, et celle qui rappelle les redactions d'avant.
SECTIONS_DU_BANDEAU = ("Les cinq états", "Les mêmes textes")
SECTION_D_AVANT = "D'où vient cette rédaction"


class SansDoublon(yaml.SafeLoader):
    """Lit un en-tete comme yaml.safe_load, mais refuse une cle ecrite deux fois : YAML garderait la derniere
    sans rien dire, et le lecteur lirait la premiere."""


def _table_sans_doublon(lecteur, noeud, deep=False):
    vues = set()
    for cle, _ in noeud.value:
        nom = lecteur.construct_object(cle, deep=deep)
        if nom in vues:
            raise yaml.constructor.ConstructorError(None, None, f"clé « {nom} » écrite deux fois", cle.start_mark)
        vues.add(nom)
    return lecteur.construct_mapping(noeud, deep)


SansDoublon.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _table_sans_doublon)


def est_un_nombre(x):
    """Vrai pour une suite de chiffres ordinaires : un exposant ou un chiffre d'une autre ecriture n'en font
    pas un."""
    return re.fullmatch(r"[0-9]+", x) is not None


def renvois_mal_ecrits(brut, lettre, chiffres_minimum, forme):
    """Rend ([numeros bien ecrits], [ecritures fautives]) pour les renvois d'une lettre suivie de chiffres.

    Toute la suite de chiffres est lue : H0116 n'est pas H116, et T999 n'est pas T99. Une lettre suivie de
    moins de chiffres que chiffres_minimum n'est pas un renvoi : H2 et D4 sont des etats de la recette.
    """
    bons, fautifs = set(), set()
    for chiffres in set(re.findall(rf"\b{lettre}([0-9]+)\b", brut)):
        if len(chiffres) < chiffres_minimum:
            continue
        if lettre + chiffres == forme(int(chiffres)):
            bons.add(int(chiffres))
        else:
            fautifs.add(lettre + chiffres)
    return sorted(bons), sorted(fautifs)


def rang(nom):
    """La lettre et le nombre d'un essai : R01 et R1 ont le meme rang."""
    return (nom[0], int(nom[1:]))


def forme_attendue(nom):
    """R01 pour l'essai d'un scenario, T1 pour un autre essai."""
    return f"R{int(nom[1:]):02d}" if nom[0] == "R" else f"T{int(nom[1:])}"


def identite(f, entete, premiers_titres):
    """Rend les fautes d'un fichier qui ne dit pas qui il est : nom, type, numero et titre doivent s'accorder.

    Le titre est le titre de premier niveau qui s'affiche, et il n'y en a qu'un : une ligne de diese ecrite
    dans un bloc de code n'en est pas un, et un second titre ferait douter du premier.
    """
    genres = (
        ("decisions", r"D(\d\d)-.*\.md", "decision", "numero", "décision D{n:02d}",
         r"Décision D(\d+)", r"D(\d+) "),
        ("scenarios", r"(\d\d)-.*\.md", "scenario", "numero", "scénario {n:02d}", r"Scénario (\d+)", None),
        ("qqoqcp", r"(\d\d)\.md", "qqoqcp", "scenario", "fiche {n:02d}", r"QQOQCP (\d+)", r"QQOQCP (\d+) "),
        ("croquis", r"(\d\d)-(?!.*\.excalidraw\.md).*\.md", "croquis", None, "croquis {n:02d}",
         r"Croquis (\d+)", r"Croquis (\d+) "),
    )
    fautes = []
    for dossier, motif, genre, champ, nom, dans_le_titre, dans_le_h1 in genres:
        m = re.fullmatch(motif, f.name, re.A)
        if f.parent.name != dossier or not m:
            continue
        n = int(m.group(1))
        qui = nom.format(n=n)
        if entete.get("type") != genre:
            fautes.append(f"{qui} : l'en-tête dit type « {entete.get('type')} », attendu « {genre} »")
        if champ is not None:
            if champ not in entete:
                fautes.append(f"{qui} : pas de « {champ} » dans l'en-tête")
            elif type(entete[champ]) is not int or entete[champ] != n:
                fautes.append(f"{qui} : l'en-tête dit {champ} {entete[champ]}")
        t = re.search(dans_le_titre, str(entete.get("titre", "")), re.A)
        if not t or int(t.group(1)) != n:
            fautes.append(f"{qui} : le titre de l'en-tête ne porte pas son numéro (« {entete.get('titre')} »)")
        if len(premiers_titres) != 1:
            fautes.append(f"{qui} : {len(premiers_titres)} titres de premier niveau, attendu 1")
        if dans_le_h1 is not None:
            titre = premiers_titres[0] if premiers_titres else ""
            t = re.match(dans_le_h1, titre, re.A)
            if not t or int(t.group(1)) != n:
                fautes.append(f"{qui} : son titre ne porte pas son numéro (« {titre} »)")
    return fautes


def entre_guillemets(texte):
    """Les passages qu'un texte met entre guillemets, chacun en entier, sans ceux qu'un autre contient."""
    trouve, debut, profondeur = [], 0, 0
    for i, c in enumerate(texte):
        if c == "«":
            if profondeur == 0:
                debut = i + 1
            profondeur += 1
        elif c == "»" and profondeur:
            profondeur -= 1
            if profondeur == 0:
                trouve.append(texte[debut:i].strip())
    return trouve


def enregistrees_dans_le_depot(fichier):
    """Les lignes d'un fichier dans le dernier enregistrement du depot Git qui le suit, ou None s'il n'y en a
    pas : pas de depot ici, pas de client Git, ou un fichier qui n'a jamais ete enregistre."""
    try:
        r = subprocess.run(["git", "-C", str(fichier.parent), "show", f"HEAD:./{fichier.name}"],
                           capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.splitlines() if r.returncode == 0 else None


def cite_tel_quel(f):
    """Vrai pour un fichier qu'on ne controle pas ligne a ligne : un dessin, dont le texte est fabrique, et un
    rapport de contre-lecteur, garde tel qu'il a ete rendu, qui cite entre guillemets les fichiers qu'il a lus."""
    return f.name.endswith(".excalidraw.md") or ("contre-lecture" in f.parts and f.name.startswith("rapport"))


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
    par_chemin = {f.resolve(): f for f in fichiers}
    textes, lus, ancres_a_voir = {}, {}, []

    def lu(f):
        """Le fichier tel que le lecteur de Markdown le rend ; un fichier absent se lit comme un fichier vide."""
        if f not in lus:
            lus[f] = Document(textes.get(f, ""))
        return lus[f]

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
            entete = yaml.load(m.group(1), Loader=SansDoublon) or {}
        except yaml.YAMLError as e:
            fautes.append(f"{rel} : en-tête illisible ({str(e).splitlines()[0]})")
            continue
        if not entete.get("genere") and "metadata_verifiees" not in entete:
            fautes.append(f"{rel} : ni « genere », ni « metadata_verifiees » dans l'en-tête")
        if cite_tel_quel(f):
            continue
        doc = lu(f)
        # 14. un fichier dit qui il est
        fautes.extend(identite(f, entete, doc.premiers_titres()))

        # 16. aucun caractere qui trompe l'oeil ou le programme, ecrit tel quel ou par son code
        ecrits = {}
        for n, code, pourquoi in refuses(brut):
            ecrits.setdefault(code, (n, pourquoi))
        for code, (n, pourquoi) in sorted(ecrits.items()):
            fautes.append(f"{rel}:{n} : caractère refusé, {code} ({pourquoi})")
        for code, pourquoi in sorted({(code, pourquoi) for _, code, pourquoi in refuses(doc.texte)
                                      if code not in ecrits}):
            fautes.append(f"{rel} : caractère refusé dans ce qui s'affiche, {code} ({pourquoi}), écrit par son code")

        # 13. un tableau en est un ; rien de cache hors du code
        for groupe in doc.groupes_egares():
            titres, reste = groupe[0], groupe[1:]
            if reste and est_un_trait(reste[0].brutes) and reste[0].ecrites != titres.ecrites:
                fautes.append(f"{rel}:{reste[0].numero} : la ligne de tirets a {reste[0].ecrites} colonne(s) pour "
                              f"{titres.ecrites} titre(s) : ce n'est plus un tableau")
            else:
                fautes.append(f"{rel}:{titres.numero} : {len(groupe)} ligne(s) de tableau hors de tout tableau : "
                              "le lecteur y voit du texte et des barres")
        for t in doc.tableaux:
            for l in t.lignes:
                if l.ecrites != len(t.titres):
                    fautes.append(f"{rel}:{l.numero} : {l.ecrites} cellule(s) écrite(s) pour un tableau de "
                                  f"{len(t.titres)} colonne(s) : le lecteur ne voit pas celles de trop, et voit "
                                  "vides celles qui manquent")
        for n, ou in doc.images_ou:
            fautes.append(f"{rel}:{n} : image dans {ou} : ce qu'elle nomme ne se lit que là où elle ne s'affiche pas")
        for n in doc.ailleurs:
            fautes.append(f"{rel}:{n} : ligne de tableau dans une citation ou une liste : un tableau ne s'y écrit pas")
        for n, extrait in doc.barres_vues:
            fautes.append(f"{rel}:{n} : ligne qui s'affiche comme une ligne de tableau, hors de tout tableau "
                          f"(« {extrait} »)")
        for n, extrait in doc.html:
            if extrait.startswith("<!--"):
                fautes.append(f"{rel} : commentaire HTML, dont le texte ne s'affiche pas (ligne {n})")
            else:
                fautes.append(f"{rel} : balise HTML hors du code (« {extrait[:40]} », ligne {n})")

        # 17. rien que GitHub ou le site lisent autrement que du texte
        for n, ecriture in doc.autrement:
            fautes.append(f"{rel}:{n} : « {ecriture} » hors du code : GitHub ou le site en font autre chose que du texte")

        # 21. une liste numerotee porte les numeros que le lecteur affiche
        for n, ecrit, affiche in doc.numeros:
            fautes.append(f"{rel}:{n} : numéro {ecrit} écrit dans une liste numérotée, là où le lecteur affiche "
                          f"{affiche} : il ne retient que le premier numéro d'une liste, et compte ensuite de un en un")

        # 3. liens relatifs
        for n, extrait in doc.restes:
            fautes.append(f"{rel}:{n} : lien écrit qui ne s'affiche pas en lien (« {extrait} »)")
        for cible in dict.fromkeys(doc.liens):
            if AILLEURS.match(cible):
                continue
            if not cible:
                fautes.append(f"{rel} : lien sans cible")
                continue
            chemin, question, titre_vise, barre_finale = decouper(cible)
            if any(ord(c) < 32 or ord(c) == 127 for c in chemin):
                fautes.append(f"{rel} : lien vers « {cible!r} », dont le chemin porte, une fois son code lu, un "
                              "caractère de commande : aucun fichier ne s'appelle ainsi")
                continue
            try:
                vise = (f.parent / chemin).resolve() if chemin else f.resolve()
                existe = vise.exists()
            except (OSError, ValueError):
                fautes.append(f"{rel} : lien vers « {cible!r} », dont le chemin ne se lit pas")
                continue
            if question:
                fautes.append(f"{rel} : lien vers « {cible} », qui pose une question à un fichier du dépôt")
            elif barre_codee(cible):
                fautes.append(f"{rel} : lien vers « {cible} », dont le chemin écrit une barre oblique par son code : "
                              "un navigateur n'y lit pas un séparateur")
            elif segment_vide(cible):
                fautes.append(f"{rel} : lien vers « {cible} », dont le chemin écrit deux barres obliques de suite : "
                              "un navigateur y lit un segment vide, que le dépôt ne lit pas")
            elif not existe:
                fautes.append(f"{rel} : lien vers « {cible} », qui n'existe pas")
            elif barre_finale and not vise.is_dir():
                fautes.append(f"{rel} : lien vers « {cible} », qui mène à un fichier alors que sa barre finale "
                              "annonce un dossier" + ("" if cible.partition("#")[0].partition("?")[0].endswith("/")
                                                      else " : un navigateur retire le point qui la suit"))
            elif titre_vise and vise in par_chemin and not cite_tel_quel(par_chemin[vise]):
                ancres_a_voir.append((rel, cible, par_chemin[vise], titre_vise))
            elif titre_vise and vise not in par_chemin and not vise.is_dir():
                fautes.append(f"{rel} : lien vers « {cible} », qui vise une partie d'un fichier dont ce contrôle ne "
                              "lit pas les titres : le lien se fait vers le fichier entier")
        for cible in dict.fromkeys(doc.images):
            if cible and not AILLEURS.match(cible) and Path(decouper(cible)[0]).suffix.lower() not in IMAGES:
                fautes.append(f"{rel} : image dont la cible, « {cible} », n'est pas un fichier d'image")

    for rel, cible, vise, titre_vise in ancres_a_voir:
        if titre_vise not in lu(vise).ancres():
            fautes.append(f"{rel} : lien vers « {cible} », dont l'ancre n'est celle d'aucun titre du fichier visé")

    # 4. hypotheses, decisions, scenarios, essais
    hyp = lu(base / "elicitation" / "hypotheses.md")
    lignes_hyp = hyp.identifiees(r"H[0-9]+\b.*")
    numeros = [int(re.match(r"H([0-9]+)", l.brutes[0]).group(1)) for l in lignes_hyp]
    if numeros != list(range(1, len(numeros) + 1)):
        fautes.append("hypotheses.md : numérotation avec trou, doublon ou désordre")
    # 10. une hypothese dit ce qu'elle suppose, pourquoi, et sur quoi elle pese
    if not any(t.titres == TITRES_HYPOTHESES for t in hyp.tableaux):
        fautes.append(f"hypotheses.md : aucun tableau aux titres attendus ({' | '.join(TITRES_HYPOTHESES)})")
    for l in lignes_hyp:
        ecrit = l.brutes[0]
        nom = f"H{int(re.match(r'H([0-9]+)', ecrit).group(1)):02d}"
        if ecrit not in (nom, nom + " ★"):
            fautes.append(f"hypothèse {nom} : numéro mal écrit (« {ecrit[:12]} »), attendu {nom}")
        if l.titres is None:
            fautes.append(f"hypothèse {nom} : ligne hors de tout tableau")
        elif l.titres != TITRES_HYPOTHESES:
            fautes.append(f"hypothèse {nom} : dans un tableau qui n'a pas les titres attendus "
                          f"({' | '.join(TITRES_HYPOTHESES)})")
        elif l.ecrites != len(l.titres):
            fautes.append(f"hypothèse {nom} : {l.ecrites} cellules pour un tableau de {len(l.titres)} colonnes")
        elif not all(dit_quelque_chose(x) for x in l.visibles[1:4]):
            fautes.append(f"hypothèse {nom} : cellule vide")

    for t in hyp.tableaux:
        if t.titres != TITRES_HYPOTHESES:
            continue
        for l in t.lignes:
            if not l.brutes or not re.fullmatch(r"H[0-9]+\b.*", l.brutes[0]):
                fautes.append("hypotheses.md : ligne illisible dans le tableau des hypothèses "
                              f"(« {(l.brutes or [''])[0][:30]} »)")

    # 18. le journal ne se reecrit pas : chaque morceau garde l'empreinte prise le jour ou il a ete arrete
    journal = base / "elicitation" / "journal.md"
    brut_du_journal = textes.get(journal, "")
    entrees = entrees_du_journal(brut_du_journal)
    if [e.numero for e in entrees] != list(range(1, len(entrees) + 1)):
        fautes.append("journal.md : entrées numérotées avec trou, doublon ou désordre")
    # Un titre que le lecteur voit et que le programme ne compte pas ouvrirait un texte que rien ne garde.
    titres_du_journal = lu(journal).titres if journal in textes else []
    if not titres_du_journal or titres_du_journal[0][0] != 1:
        fautes.append("journal.md : le fichier ne commence pas par son titre")
    debuts = {e.debut for e in entrees}
    for _, texte, numero in titres_du_journal[1:]:
        if numero not in debuts:
            fautes.append(f"journal.md:{numero} : « {texte[:60]} » est un titre, et n'ouvre aucune entrée : sous son "
                          "titre, le journal n'a que des entrées, écrites « ## Entrée 3, 16 décembre 2026 : … »")
    fichier_des_empreintes, gardees, ecrites = journal.with_name("journal.sha256"), {}, []
    compare = "non comparé au dépôt Git"
    if not fichier_des_empreintes.exists():
        fautes.append("journal.sha256 : le fichier des empreintes du journal manque (make journal le fait)")
    else:
        ecrites = fichier_des_empreintes.read_text(encoding="utf-8").splitlines()
        for n, ligne in enumerate(ecrites, 1):
            m = re.fullmatch(r"(0|[1-9][0-9]*) ([0-9a-f]{64})", ligne)
            if not m or int(m.group(1)) in gardees:
                fautes.append(f"journal.sha256:{n} : ligne illisible, ou entrée citée deux fois")
            else:
                gardees[int(m.group(1))] = m.group(2)
        if list(gardees) != list(range(len(gardees))):
            fautes.append("journal.sha256 : les empreintes ne se suivent pas de 0, celle du chapeau, à la dernière "
                          "entrée, sans trou ni désordre")
        if 0 not in gardees:
            fautes.append("journal.sha256 : l'empreinte du chapeau du journal, numéro 0, manque")
        elif gardees[0] != empreinte(chapeau_du_journal(brut_du_journal)):
            fautes.append("journal.md : le chapeau, du titre à la première entrée, n'est plus celui dont l'empreinte "
                          "a été gardée : dans le journal on ajoute, on ne réécrit pas")
        for e in entrees:
            if e.numero not in gardees:
                fautes.append(f"journal.md : l'entrée {e.numero} n'a pas d'empreinte gardée (make journal ajoute celles des "
                              "dernières entrées, et ne comble pas un trou)")
            elif gardees[e.numero] != empreinte(e.texte):
                fautes.append(f"journal.md : l'entrée {e.numero} n'est plus celle dont l'empreinte a été gardée : "
                              "dans le journal on ajoute, on ne réécrit pas")
        for n in sorted(set(gardees) - {e.numero for e in entrees} - {0}):
            fautes.append(f"journal.md : l'entrée {n}, dont l'empreinte est gardée, n'y est plus")
        for n in blancs_de_trop(brut_du_journal, entrees):
            morceau = "le chapeau" if n == 0 else f"l'entrée {n}"
            fautes.append(f"journal.md : {morceau} ne se termine pas par sa dernière ligne de texte, sans espace "
                          "après elle, suivie d'une ligne vide au plus")
        # Les deux fichiers reecrits ensemble s'accordent encore : seul le depot dit ce qui etait garde.
        enregistrees = enregistrees_dans_le_depot(fichier_des_empreintes)
        if enregistrees is not None:
            reste = iter(ecrites)
            if not all(ligne in reste for ligne in enregistrees):
                fautes.append("journal.sha256 : une empreinte que le dernier enregistrement du dépôt portait a été "
                              "changée, retirée ou déplacée")
            compare = f"comparé aux {len(enregistrees)} empreinte(s) du dernier enregistrement du dépôt Git"

    # 19. une reponse du porteur du projet est citee, en entier, par les hypotheses qu'elle tranche, et par elles seules
    reponses, lignes_reponses = {}, lu(journal).identifiees(r"Q[0-9]+")
    if [l.brutes[0] for l in lignes_reponses] != [f"Q{n}" for n in range(1, len(lignes_reponses) + 1)]:
        fautes.append("journal.md : réponses numérotées avec trou, doublon ou désordre")
    for l in lignes_reponses:
        ou = [e for e in entrees if e.debut <= l.numero <= e.fin]
        if l.titres != TITRES_REPONSES or l.ecrites != len(TITRES_REPONSES) or not ou:
            fautes.append(f"journal.md : la réponse {l.brutes[0]} n'est pas dans un tableau aux titres attendus "
                          f"({' | '.join(TITRES_REPONSES)}), sous une entrée")
        else:
            # Ses mots, le jour de son entree, et les hypotheses que sa question nomme.
            reponses[l.brutes[0]] = (entre_guillemets(" ".join(l.visibles[3].split())), ou[0].jour,
                                     set(re.findall(r"\bH[0-9]+\b", l.visibles[1])))
    # Ce que le journal dit lui-meme des hypotheses qui citent chaque reponse : la derniere ligne ecrite l'emporte.
    attendues = {}
    for l in lu(journal).identifiees(r"Réponse Q[0-9]+"):
        q = l.brutes[0].split()[1]
        dites = (re.fullmatch(r"H[0-9]+(?:, H[0-9]+)*", " ".join(l.visibles[1].split()))
                 if l.titres == TITRES_RATTACHEMENTS and l.ecrites == len(TITRES_RATTACHEMENTS) else None)
        if not dites or not any(e.debut <= l.numero <= e.fin for e in entrees):
            fautes.append(f"journal.md:{l.numero} : la ligne « {l.brutes[0]} » n'est pas dans un tableau aux titres "
                          f"attendus ({' | '.join(TITRES_RATTACHEMENTS)}), sous une entrée, ou ne nomme pas ses "
                          "hypothèses une à une, séparées par une virgule")
        elif q not in reponses:
            fautes.append(f"journal.md:{l.numero} : la ligne « {l.brutes[0]} » nomme une réponse que le journal "
                          "ne porte pas")
        else:
            attendues[q] = {f"H{int(h[1:]):02d}" for h in dites.group(0).split(", ")}
    cree = re.search(r"^date_creation: ([0-9]{4})-([0-9]{2})-([0-9]{2})$", textes.get(base / "elicitation" / "hypotheses.md", ""),
                     re.M)
    depuis = tuple(int(x) for x in cree.groups()) if cree else (0, 0, 0)
    citees, citent = set(), {}
    # Un jour, de quelque facon qu'il soit ponctue : un point apres lui ne le cache pas.
    un_jour = re.compile(r"([0-9]{1,2})(?:er)? (" + "|".join(MOIS) + r") ([0-9]{4})")
    for l in lignes_hyp:
        if l.titres != TITRES_HYPOTHESES or l.ecrites != len(l.titres) or not dit_quelque_chose(l.visibles[4]):
            continue
        nom, tranche = l.brutes[0].split()[0], " ".join(l.visibles[4].split())
        jours_ecrits = list(un_jour.finditer(tranche))
        commence_par_un_jour = (bool(jours_ecrits) and jours_ecrits[0].start() == 0
                                and tranche[jours_ecrits[0].end():].startswith(" : "))
        if not commence_par_un_jour:
            fautes.append(f"hypothèse {nom} : la colonne « Tranché » ne commence pas par le jour de la réponse")
        cites = list(re.finditer(r"Réponse (Q[0-9]+) du journal : « ", tranche))
        if not cites:
            fautes.append(f"hypothèse {nom} : la colonne « Tranché » ne cite pas la réponse qui la tranche, sous la "
                          "forme « Réponse Q… du journal : », suivie de ses mots entre guillemets")
        # Les mots « Réponse Q… » ne s'ecrivent que pour citer : une forme que le programme ne lit pas est une faute.
        lues = {c.start() for c in cites}
        for m in re.finditer(r"Réponse\s+Q[0-9]+", tranche):
            if m.start() not in lues:
                fautes.append(f"hypothèse {nom} : la colonne « Tranché » écrit « {m.group(0)} » sans la citer sous "
                              "la forme attendue, « Réponse Q… du journal : », puis ses mots entre guillemets, une "
                              "espace après le premier et avant le second")
        # Une colonne peut citer plusieurs reponses : chacune est jugee, et non la premiere seule.
        for cite in cites:
            if cite.group(1) not in reponses:
                fautes.append(f"hypothèse {nom} : la colonne « Tranché » cite la réponse {cite.group(1)}, que le "
                              "journal ne porte pas")
                continue
            mots, jour, nommees = reponses[cite.group(1)]
            suite = tranche[cite.end():]
            if not any(suite.startswith(m + " »") for m in mots):
                fautes.append(f"hypothèse {nom} : la colonne « Tranché » cite la réponse {cite.group(1)} autrement "
                              "qu'elle n'est écrite au journal : ses mots se citent en entier, d'un guillemet à "
                              "l'autre")
                continue
            citees.add(cite.group(1))
            citent.setdefault(cite.group(1), set()).add(f"H{int(nom[1:]):02d}")
            # Le jour sous lequel une reponse est citee est le dernier que la colonne ecrit avant elle.
            avant = [x for x in jours_ecrits if x.end() <= cite.start()]
            if commence_par_un_jour and avant:
                j, mois, annee = avant[-1].groups()
                if (int(annee), MOIS.get(mois, 0), int(j)) != jour:
                    ou = "commence par le" if avant[-1].start() == 0 else "écrit, avant de la citer, le"
                    fautes.append(f"hypothèse {nom} : la colonne « Tranché » {ou} {j} {mois} {annee}, qui "
                                  f"n'est pas le jour de l'entrée du journal où se lit la réponse {cite.group(1)}")
            if nommees and nom not in nommees:
                fautes.append(f"hypothèse {nom} : la colonne « Tranché » cite la réponse {cite.group(1)}, que le "
                              f"journal donne à une question sur {', '.join(sorted(nommees))}")
    for q, (_, jour, _) in sorted(reponses.items(), key=lambda x: int(x[0][1:])):
        if jour > depuis and q not in citees:
            fautes.append(f"journal.md : la réponse {q}, donnée après l'écriture des hypothèses, n'est citée mot "
                          "pour mot dans la colonne « Tranché » d'aucune d'elles")
        if (jour > depuis or q in citent) and q not in attendues:
            fautes.append(f"journal.md : aucune ligne « Réponse {q} » ne dit quelles hypothèses citent cette réponse")
    for q in sorted(attendues, key=lambda x: int(x[1:])):
        for h in sorted(attendues[q] - citent.get(q, set()), key=lambda x: int(x[1:])):
            fautes.append(f"hypothèse {h} : le journal dit qu'elle cite la réponse {q}, et sa colonne « Tranché » ne "
                          "la cite pas")
        for h in sorted(citent.get(q, set()) - attendues[q], key=lambda x: int(x[1:])):
            fautes.append(f"hypothèse {h} : sa colonne « Tranché » cite la réponse {q}, que le journal donne à "
                          f"{', '.join(sorted(attendues[q], key=lambda x: int(x[1:])))}")

    # 12. une decision, un scenario : un seul fichier
    fiches_decisions = sorted(p.name for p in (base / "decisions").glob("D[0-9][0-9]-*.md"))
    decisions = {n[:3] for n in fiches_decisions}
    for d in sorted(decisions):
        combien = sum(1 for n in fiches_decisions if n[:3] == d)
        if combien > 1:
            fautes.append(f"décision {d} : {combien} fichiers")
    # 20. une decision et les hypotheses disent la meme chose de ce qui les lie
    pese = {}
    for l in lignes_hyp:
        if l.titres == TITRES_HYPOTHESES and l.ecrites == len(l.titres):
            nom = f"H{int(re.match(r'H([0-9]+)', l.brutes[0]).group(1)):02d}"
            for d in re.findall(r"\bD[0-9]{2}\b", l.visibles[3]):
                pese.setdefault(d, set()).add(nom)
    for n in fiches_decisions:
        d = n[:3]
        ligne = next((x for x in textes.get(base / "decisions" / n, "").split("\n") if "**Fonde**" in x), None)
        dit = re.search(r"\bhypothèses? ([^;.]*)", ligne) if ligne else None
        if not dit:
            fautes.append(f"décision {d} : aucune ligne « Fonde » ne dit sur quelles hypothèses elle repose")
            continue
        fonde = set()
        for a, b in re.findall(r"\bH([0-9]+)(?: ★)?(?: à H([0-9]+))?", dit.group(1)):
            fonde.update(f"H{k:02d}" for k in range(int(a), int(b or a) + 1))
        for h in sorted(pese.get(d, set()) - fonde, key=lambda x: int(x[1:])):
            fautes.append(f"décision {d} : l'hypothèse {h} dit peser sur elle, et sa ligne « Fonde » ne la cite pas")
        for h in sorted(fonde - pese.get(d, set()), key=lambda x: int(x[1:])):
            fautes.append(f"décision {d} : sa ligne « Fonde » cite l'hypothèse {h}, qui ne dit pas peser sur elle")
    # 22. le texte du bandeau de copie n'a qu'une source : les deux tableaux d'etats du croquis 02
    croquis_bandeau = base / "analyse" / "croquis" / "02-bandeau.md"
    sections = {}
    if croquis_bandeau in textes:
        titres_2 = [(numero, texte) for niveau, texte, numero in lu(croquis_bandeau).titres if niveau == 2]
        for k, (numero, texte) in enumerate(titres_2):
            fin = titres_2[k + 1][0] if k + 1 < len(titres_2) else len(lu(croquis_bandeau).lignes) + 1
            sorte = ("source" if texte.startswith(SECTIONS_DU_BANDEAU)
                     else "avant" if texte.startswith(SECTION_D_AVANT) else None)
            sections.update((n, sorte) for n in range(numero, fin))

    def bandeaux(f):
        """(numero de ligne, partie en gras faite d'une date seule ou non, suite sans ses dates ni ses heures)
        pour chaque texte de bandeau ecrit hors du code."""
        d = lu(f)
        for i, ligne in enumerate(d.lignes):
            if i in d.en_code:
                continue
            for m in BANDEAU.finditer(ligne):
                suite = ligne[m.end():]
                fins = [x for x in (suite.find("»"), suite.find('"'), suite.find(" | ")) if x >= 0]
                suite = suite[:min(fins)] if fins else suite
                yield (i + 1, DATE_SEULE.fullmatch(m.group(2)) is not None,
                       HEURE.sub("<heure>", JOUR_ECRIT.sub("<jour>", suite)).strip())

    source = {suite for n, bien, suite in (bandeaux(croquis_bandeau) if croquis_bandeau in textes else [])
              if sections.get(n) == "source" and bien and suite != "…"}
    if not source:
        fautes.append("croquis 02 : aucun texte de bandeau dans ses tableaux d'états : les autres fichiers n'ont "
                      "plus à quoi se comparer")
    for f in fichiers:
        if cite_tel_quel(f) or f == journal or "contre-lecture" in f.parts or f not in textes:
            continue
        for n, bien, suite in bandeaux(f):
            ou = sections.get(n) if f == croquis_bandeau else None
            if ou == "avant" or (ou == "source" and bien):
                continue
            if not bien:
                fautes.append(f"{f.relative_to(RACINE)}:{n} : texte de bandeau dont la partie en gras porte autre "
                              "chose qu'une date, après « Copie du » ou « Copy made on »")
            elif suite != "…" and suite not in source:
                fautes.append(f"{f.relative_to(RACINE)}:{n} : texte de bandeau « {suite[:70]} », qui n'est aucun de "
                              "ceux des tableaux d'états du croquis 02")
    scenarios = sorted((base / "analyse" / "scenarios").glob("[0-9]*.md"))
    num_scenarios = {s.name[:2] for s in scenarios}
    for n in sorted(num_scenarios):
        combien = sum(1 for s in scenarios if s.name[:2] == n)
        if combien > 1:
            fautes.append(f"scénario {n} : {combien} fichiers")
    recette = lu(base / "recette.md")
    lignes_essais = recette.identifiees(r"[RT][0-9]+")
    noms_essais = [l.brutes[0] for l in lignes_essais]
    essais = set(noms_essais)

    # 7. une recette vide est une faute ; un essai n'a qu'une ligne, entiere, dans son tableau, sans cellule vide
    if not essais:
        fautes.append("recette.md : aucun essai, ni ligne R ni ligne T")
    for attendus, lesquels in ((TITRES_ESSAIS_R, "R"), (TITRES_ESSAIS_T, "T")):
        combien = sum(1 for t in recette.tableaux if t.titres == attendus)
        if combien != 1:
            fautes.append(f"recette.md : {combien} tableau(x) aux titres attendus pour les essais {lesquels} "
                          f"({' | '.join(attendus)})")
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
    for l in lignes_essais:
        nom = l.brutes[0]
        attendus = TITRES_ESSAIS_R if nom.startswith("R") else TITRES_ESSAIS_T
        if l.titres is None:
            fautes.append(f"essai {nom} : ligne hors de tout tableau")
        elif l.titres != attendus:
            fautes.append(f"essai {nom} : dans un tableau qui n'a pas les titres attendus ({' | '.join(attendus)})")
        elif l.ecrites != len(l.titres):
            fautes.append(f"essai {nom} : {l.ecrites} cellules pour un tableau de {len(l.titres)} colonnes")
        elif not all(dit_quelque_chose(x) for x in l.visibles):
            fautes.append(f"essai {nom} : cellule vide")
        elif nom.startswith("T"):
            # 11. un essai T nomme le lot ou il passe pour la premiere fois : dans ce que sa cellule affiche
            nommes = sorted(set(re.findall(r"\blot ([0-9]+)\b", l.visibles[l.titres.index("Quand")])), key=int)
            if len(nommes) != 1:
                fautes.append(f"essai {nom} : la colonne « Quand » doit nommer un lot, et un seul")
            else:
                lot_dit[nom] = nommes[0]
            for colonne, prevue in (("Quand", QUAND.fullmatch), ("Qui", QUI.__contains__)):
                ecrit = l.brutes[l.titres.index(colonne)]
                if ecrit != l.visibles[l.titres.index(colonne)] or not prevue(ecrit):
                    fautes.append(f"essai {nom} : la colonne « {colonne} » ne s'écrit qu'en texte seul, "
                                  "d'une des façons prévues")

    # 13. toute ligne d'un tableau d'essais porte un numero lisible
    for t in recette.tableaux:
        if t.titres not in (TITRES_ESSAIS_R, TITRES_ESSAIS_T):
            continue
        for l in t.lignes:
            if not l.brutes or not re.fullmatch(r"[RT][0-9]+", l.brutes[0]):
                fautes.append("recette.md : ligne illisible dans un tableau d'essais "
                              f"(« {(l.brutes or [''])[0][:30]} »)")

    # 8. un essai R porte le numero de son scenario, et ce scenario existe
    for l in lignes_essais:
        nom = l.brutes[0]
        if not nom.startswith("R"):
            continue
        n = int(nom[1:])
        cellule = l.brutes[1] if len(l.brutes) > 1 else ""
        if not est_un_nombre(cellule) or int(cellule) != n:
            fautes.append(f"essai {nom} : rattaché au scénario « {cellule} », attendu {n}")
        if f"{n:02d}" not in num_scenarios:
            fautes.append(f"essai {nom} : pas de scénario {n:02d}")
    # 15. les renvois : dans ce qui est ecrit, et dans ce qui s'affiche
    for f, brut in textes.items():
        if cite_tel_quel(f):
            continue
        rel = f.relative_to(RACINE)
        partout = brut + "\n" + lu(f).texte
        for lettre, minimum, forme, connus, quoi in (
                ("H", 2, lambda n: f"H{n:02d}", set(numeros), "{}, qui n'existe pas"),
                ("D", 2, lambda n: f"D{n:02d}", {int(d[1:]) for d in decisions}, "{}, qui n'existe pas"),
                ("S", 2, lambda n: f"S{n:02d}", {int(s) for s in num_scenarios}, "{}, qui n'existe pas"),
                ("R", 1, lambda n: f"R{n:02d}", {int(e[1:]) for e in essais if e[0] == "R"},
                 "l'essai {}, qui n'est pas dans la recette"),
                ("T", 1, lambda n: f"T{n}", {int(e[1:]) for e in essais if e[0] == "T"},
                 "l'essai {}, qui n'est pas dans la recette")):
            bons, fautifs = renvois_mal_ecrits(partout, lettre, minimum, forme)
            for ecrit in fautifs:
                fautes.append(f"{rel} : renvoi mal écrit, {ecrit} (attendu {forme(int(ecrit[1:]))})")
            for n in bons:
                if n not in connus:
                    fautes.append(f"{rel} : cite " + quoi.format(forme(n)))

    # 5. scenarios : analyse.md mene a chacun par un lien qui s'affiche, pas par une mention ni par un lien
    #    defini a part que rien n'emploie
    analyse = base / "analyse" / "analyse.md"
    menes = {(analyse.parent / decouper(cible)[0]).resolve() for texte, cible in lu(analyse).liens_vus
             if dit_quelque_chose(texte) and not AILLEURS.match(cible) and decouper(cible)[0]}
    for s in scenarios:
        n = s.name[:2]
        if not (base / "analyse" / "qqoqcp" / (n + ".md")).exists():
            fautes.append(f"scénario {n} : pas de fiche QQOQCP")
        if s.resolve() not in menes:
            fautes.append(f"scénario {n} : absent de analyse.md")
        if "R" + n not in essais:
            fautes.append(f"scénario {n} : pas d'essai R{n} dans la recette")
    for n in sorted({p.name[:2] for p in (base / "analyse" / "qqoqcp").glob("[0-9][0-9].md")} - num_scenarios):
        fautes.append(f"fiche {n} : pas de scénario {n}")

    # 6. chaque essai est dans un lot, et un seul ; 11. le plan des lots se tient
    lots = lu(base / "lots.md")
    ensemble = [t.lignes for t in lots.tableaux if t.titres == TITRES_LOTS]
    montres = [t.lignes for t in lots.tableaux if t.titres == TITRES_DEMONSTRATIONS]
    vus, lots_du_scenario, numeros_lots = {}, {}, []
    if len(ensemble) != 1:
        fautes.append(f"lots.md : {len(ensemble)} tableau(x) aux titres attendus pour le tableau d'ensemble "
                      f"({' | '.join(TITRES_LOTS)})")
    else:
        for l in ensemble[0]:
            c = l.brutes
            if l.ecrites != len(TITRES_LOTS) or not est_un_nombre(c[0]):
                fautes.append(f"lots.md : ligne du tableau d'ensemble illisible (« {(c or [''])[0]} »)")
                continue
            if not all(dit_quelque_chose(x) for x in l.visibles):
                fautes.append(f"lots.md : cellule vide à la ligne du lot {c[0]}")
            for colonne, motif in (("Essais", ESSAIS_D_UN_LOT), ("Scénarios", SCENARIOS_D_UN_LOT)):
                if not motif.fullmatch(c[TITRES_LOTS.index(colonne)]):
                    fautes.append(f"lots.md : la colonne « {colonne} » du lot {c[0]} ne s'écrit qu'en numéros, "
                                  "séparés par une virgule et une espace")
            numeros_lots.append(int(c[0]))
            # Un essai, un scenario : ceux que la cellule affiche, pas ceux que cache la cible d'un lien.
            cites_e = re.findall(r"\b([RT][0-9]+)\b", l.visibles[TITRES_LOTS.index("Essais")])
            cites_s = re.findall(r"\b([0-9]+)\b", l.visibles[TITRES_LOTS.index("Scénarios")])
            # Les numeros se comparent avant d'etre reunis : un numero ecrit deux fois est une faute, pas un de moins.
            for e in sorted({x for x in cites_e if cites_e.count(x) > 1}, key=rang):
                fautes.append(f"lots.md : le lot {c[0]} cite deux fois l'essai {e}")
            for s in sorted({x for x in cites_s if cites_s.count(x) > 1}, key=int):
                fautes.append(f"lots.md : le lot {c[0]} cite deux fois le scénario {s}")
            for e in sorted(set(cites_e), key=rang):
                vus.setdefault(e, []).append(c[0])
            for s in sorted(set(cites_s), key=int):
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
            for l in montres[0]:
                c = l.brutes
                if (l.ecrites != len(TITRES_DEMONSTRATIONS) or not est_un_nombre(c[0])
                        or not dit_quelque_chose(l.visibles[1])):
                    fautes.append("lots.md : ligne du tableau des démonstrations illisible ou vide "
                                  f"(« {(c or [''])[0]} »)")
                    continue
                demontres.append(int(c[0]))
            for n in sorted(set(numeros_lots) - set(demontres)):
                fautes.append(f"lot {n} : pas de démonstration dans lots.md")
            for n in sorted(set(demontres) - set(numeros_lots)):
                fautes.append(f"lots.md : une démonstration pour le lot {n}, qui n'est pas dans le tableau d'ensemble")
            if len(demontres) != len(set(demontres)):
                fautes.append("lots.md : un lot a plusieurs démonstrations")

    # 9. l'index des fiches QQOQCP compte juste
    index = lu(base / "analyse" / "qqoqcp" / "README.md")
    fiche_de_l_index = r"\[[0-9][0-9]\]\([0-9][0-9]\.md\)"
    annonces = {}
    for t in index.tableaux:
        if t.titres != TITRES_INDEX:
            continue
        for l in t.lignes:
            if not l.brutes or not re.fullmatch(fiche_de_l_index, l.brutes[0]):
                fautes.append(f"index des fiches : ligne illisible (« {(l.brutes or [''])[0][:30]} »)")
    for l in index.identifiees(fiche_de_l_index):
        c = l.brutes
        libelle, cible = re.fullmatch(r"\[([0-9][0-9])\]\(([0-9][0-9])\.md\)", c[0]).groups()
        if libelle != cible:
            fautes.append(f"index des fiches : le libellé {libelle} mène à {cible}.md")
        if cible in annonces:
            fautes.append(f"index des fiches : la fiche {cible} y a plusieurs lignes")
        annonces.setdefault(cible, None)
        if l.titres != TITRES_INDEX or l.ecrites != len(TITRES_INDEX):
            fautes.append(f"index des fiches : la ligne de la fiche {cible} n'est pas dans le tableau attendu "
                          f"({' | '.join(TITRES_INDEX)})")
            continue
        dans_le_tableau, repris = c[TITRES_INDEX.index("« Non dit » dans le tableau")], c[TITRES_INDEX.index("Points repris")]
        if est_un_nombre(dans_le_tableau) and est_un_nombre(repris):
            annonces[cible] = (int(dans_le_tableau), int(repris))
        else:
            fautes.append(f"index des fiches : la ligne de la fiche {cible} n'annonce pas deux nombres")
    for s in scenarios:
        n = s.name[:2]
        chemin = base / "analyse" / "qqoqcp" / f"{n}.md"
        if chemin not in textes:
            continue  # deja signale au controle 5
        if n not in annonces:
            fautes.append(f"fiche {n} : absente de l'index des fiches (qqoqcp/README.md)")
            continue
        if annonces[n] is None:
            continue  # ligne illisible, deja signalee
        fiche = lu(chemin)
        # Dans les lignes du tableau qui s'affichent, celles dont la premiere cellule est en gras.
        dans_tableau = sum(len(re.findall(r"\*\*non dit", " | ".join(l.brutes), re.I))
                           for t in fiche.tableaux for l in t.lignes if l.brutes and l.brutes[0].startswith("**"))
        repris = fiche.puces_sous("Non dit") or 0
        if (dans_tableau, repris) != annonces[n]:
            fautes.append(f"fiche {n} : l'index annonce {annonces[n][0]} « non dit » dans le tableau et "
                          f"{annonces[n][1]} point(s) repris ; la fiche en a {dans_tableau} et {repris}")

    print(f"{langue}/ : {len(fichiers)} fichiers Markdown, {len(numeros)} hypothèses, "
          f"{len(decisions)} décisions, {len(scenarios)} scénarios, {len(essais)} essais ; "
          f"{transformes} fichiers de docs/ passés au contrôle des caractères réservés ; {len(fautes)} faute(s).")
    print(f"{langue}/ : fichier des empreintes du journal {compare}.")
    for x in fautes:
        print("  " + x)
    sys.exit(1 if fautes else 0)


if __name__ == "__main__":
    main()
