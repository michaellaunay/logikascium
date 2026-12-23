#!/usr/bin/env python3
"""Deux commandes qui se croisent : tous les ordres de passage d'un modele reduit.

    python3 scripts/ordres_de_passage.py [langue]        (ou : make ordres)

La decision D04 donne, dans un tableau, cinquante nombres : ce programme les
recalcule, lit ce tableau, et sort en erreur si un nombre cite n'est pas celui
qu'il trouve, si une ligne ne porte pas le libelle de sa regle, si les titres
des colonnes ne sont pas ceux qu'il attend, ou si le tableau ne se lit plus.
Les hypotheses H107 et H111 et l'essai T27 de la recette renvoient a ce tableau.

Le modele. Une premiere commande met les copies a jour a partir de l'etat B du
depot public ; elle a deja fabrique ses pages. Il lui reste : la derniere
question a GitHub avant l'envoi (v), l'envoi au depot du site (e), le constat
apres l'envoi quand la regle en a un (c), puis rendre le tour (f). Une seconde
commande publie l'etat D, ou une note de l'etat B n'est plus publique (p), puis
demande la mise a jour des copies (m) : memes pas.

Une mise a jour qui constate que l'un des deux depots a bouge, ou dont l'envoi
est refuse, jette ce qu'elle a fabrique, repart de ce que GitHub donne a cet
instant et repasse par la question d'avant l'envoi. Au-dela du nombre de
reprises que la regle permet, elle renonce, et le dit.

Chaque regle est jouee depuis deux sites de depart :

- A : le retrait change le site. La note retiree y avait deja sa copie ;
- D : le retrait ramene le site a son etat de depart. La note retiree venait
  d'etre publiee, et la mise a jour qui suit le retrait n'a rien a envoyer.

Sept regles sont comparees :

- renonce : la seconde, trouvant le tour pris, s'arrete. C'etait la regle
  ecrite le 17 decembre 2026 ;
- attend : la seconde publie, puis attend le tour pour mettre a jour. Le poste
  a note cette publication : la premiere la croit, et repart sur elle ;
- attend, publication non notee : la meme, quand la chaine n'a pas encore note
  sa publication (H114, H125). La premiere ne la croit pas : elle s'arrete, et
  le dit ; la mise a jour de la seconde, qui attendait le tour, fait le reste ;
- un tour : la seconde attend le tour avant meme de publier (H107) ;
- deux postes, sans constat : pas de tour commun ; un envoi qui n'est pas force
  est refuse si la branche a bouge, et la mise a jour repart une fois (H95).
  C'etait la regle ecrite le 18 decembre 2026 ;
- deux postes : la meme, avec le constat apres l'envoi (H111) et deux reprises.
  C'etait la regle ecrite le 19 decembre 2026 : le premier poste y repart sur
  la publication du second ;
- deux postes, avec la memoire du poste : la meme, mais un poste ne croit, du
  depot public, que ce qu'il y a publie (H125). Devant la publication de
  l'autre, il ne repart pas : il s'arrete, et le dit.

Pour chaque ordre de passage, quatre questions. A la fin, le site montre-t-il
autre chose que le depot public sans qu'aucune commande l'ait dit ? Le
montre-t-il alors qu'une commande s'est arretee en le disant ? Un envoi a-t-il
porte un etat plus ancien que le depot public du moment ? Une commande
a-t-elle renonce, en le disant ?

Ce que le modele ne dit pas : la frequence de ces ordres ; une commande qui
meurt en route ; un envoi dont la reponse se perd ; l'hebergeur, qui met en
ligne apres l'envoi ; un troisieme poste, une seconde publication pendant la
meme mise a jour ; un tour qui dure plus de dix minutes. Un meme defaut y est
compte autant de fois qu'il y a de facons de placer les pas qui le suivent.
"""
import sys
from pathlib import Path

from lecture import Document, cellules, est_un_trait

RACINE = Path(__file__).resolve().parent.parent

# nom, libelle dans D04, tour commun, ce que fait la seconde devant un tour pris, constat apres l'envoi, reprises,
# memoire du poste (H125)
REGLES = (
    ("renonce", "La seconde s'arrête (version du 17 décembre)", True, "renonce", False, 1, False),
    ("attend", "La seconde publie, puis attend le tour pour mettre à jour", True, "attend", True, 2, False),
    ("attend, publication non notée", "La seconde publie sans que le poste l'ait noté, puis attend le tour",
     True, "attend", True, 2, True),
    ("un tour", "La seconde attend le tour avant de publier", True, "tour", True, 2, False),
    ("deux postes, sans constat", "Deux postes, sans constat après l'envoi (version du 18 décembre)",
     False, None, False, 1, False),
    ("deux postes", "Deux postes, avec le constat après l'envoi (version du 19 décembre)", False, None, True, 2, False),
    ("deux postes, avec la mémoire", "Deux postes, avec le constat et la mémoire du poste", False, None, True, 2, True),
)
DEPARTS = (("A", "Le retrait change le site"), ("D", "Le retrait le ramène à son état de départ"))
INDIFFERENT = "L'un ou l'autre"
TITRES = ("Règle", "Site de départ", "Ordres de passage", "Le site finit en retard, sans que rien le dise",
          "Le site finit en retard, une commande l'ayant dit", "Un envoi porte des pages déjà périmées",
          "Une commande renonce, en le disant")


def ordres(tour_commun, seconde, constat, reprises_max, site_depart, memoire=False):
    """Enumere tous les ordres de passage. Rend la liste des mondes finaux.

    Un monde : (depot public, site, numero de la branche du site, qui tient le tour,
    envois perimes, une commande a renonce en le disant).
    Une commande : (pas, numero de la branche dont elle part, etat dont elle a fabrique, reprises).
    """
    finaux = []

    def pas_mise_a_jour(monde, qui, commande):
        source, site, revision, tour, perimes, renonce = monde
        pas, base, bati, reprises = commande

        def repartir():
            """Jette ce qui a ete fabrique et repart de ce que GitHub donne a cet instant (H95, H111).

            Avec la memoire du poste (H125), une commande ne repart pas sur une publication qu'elle n'a pas
            faite : le depot public n'est plus celui dont elle a fabrique, elle s'arrete, et le dit.
            """
            if (memoire and bati != source) or reprises >= reprises_max:  # elle renonce, et le dit
                libre = None if (tour_commun and tour == qui) else tour
                return (source, site, revision, libre, perimes, True), ("fin", base, bati, reprises)
            return monde, ("v", revision, source, reprises + 1)

        apres_envoi = "c" if constat else "f"
        if pas == "v":  # derniere question a GitHub avant l'envoi
            if bati != source or base != revision:
                return repartir()
            return monde, ("e", base, bati, reprises)
        if pas == "e":  # envoi, jamais force
            if base != revision:  # envoi refuse : la branche du site a bouge
                return repartir()
            if bati == site:  # rien a changer : rien n'est envoye
                return monde, (apres_envoi, base, bati, reprises)
            perime = perimes + (1 if bati != source else 0)
            return (source, bati, revision + 1, tour, perime, renonce), (apres_envoi, revision + 1, bati, reprises)
        if pas == "c":  # constat apres l'envoi : le depot public a-t-il bouge ? (H111)
            if bati != source:
                return repartir()
            return monde, ("f", base, bati, reprises)
        if pas == "f":  # rend le tour
            libre = None if (tour_commun and tour == qui) else tour
            return (source, site, revision, libre, perimes, renonce), ("fin", base, bati, reprises)
        return None

    def pas_premiere(monde, a):
        return pas_mise_a_jour(monde, "premiere", a) if a[0] != "fin" else None

    def pas_seconde(monde, b):
        source, site, revision, tour, perimes, renonce = monde
        pas = b[0]
        if pas == "fin":
            return None
        libre = (not tour_commun) or tour in (None, "seconde")
        if pas == "t":  # un tour : elle attend avant de publier
            if not libre:
                return "attend"
            return (source, site, revision, "seconde", perimes, renonce), ("p",) + b[1:]
        if pas == "p":  # publie l'etat D
            return ("D", site, revision, tour, perimes, renonce), ("m",) + b[1:]
        if pas == "m":  # demande la mise a jour des copies
            if not libre:
                if seconde == "renonce":
                    return monde, ("fin",) + b[1:]  # la demande est perdue, sans un mot
                return "attend"
            pris = "seconde" if tour_commun else tour
            return (source, site, revision, pris, perimes, renonce), ("v", revision, source, 0)
        return pas_mise_a_jour(monde, "seconde", b)

    def aller(monde, a, b):
        suite_a, suite_b = pas_premiere(monde, a), pas_seconde(monde, b)
        if suite_a is None and suite_b is None:
            finaux.append(monde)
            return
        if suite_a is None and suite_b == "attend":
            raise SystemExit("interblocage : la seconde attend un tour que personne ne rendra")
        if suite_a is not None:
            aller(suite_a[0], suite_a[1], b)
        if suite_b is not None and suite_b != "attend":
            aller(suite_b[0], a, suite_b[1])

    depart = ("B", site_depart, 0, "premiere" if tour_commun else None, 0, False)
    aller(depart, ("v", 0, "B", 0), ("t" if seconde == "tour" else "p", 0, None, 0))
    return finaux


def bilan(finaux):
    """(ordres, fins en retard sans le dire, fins en retard dites, ordres avec un envoi perime, ordres ou une
    commande renonce)."""
    return (len(finaux), sum(1 for m in finaux if m[0] != m[1] and not m[5]),
            sum(1 for m in finaux if m[0] != m[1] and m[5]),
            sum(1 for m in finaux if m[4] > 0), sum(1 for m in finaux if m[5]))


def lignes_attendues():
    """Les lignes que le tableau de D04 doit porter : (libelle de la regle, site de depart, cinq nombres)."""
    attendues, ecarts = [], []
    for nom, libelle, tour_commun, seconde, constat, reprises, memoire in REGLES:
        trouves = [bilan(ordres(tour_commun, seconde, constat, reprises, lettre, memoire)) for lettre, _ in DEPARTS]
        if tour_commun:
            if trouves[0] != trouves[1]:
                ecarts.append(f"règle « {nom} » : les deux sites de départ ne donnent pas les mêmes nombres, "
                              f"{trouves[0]} et {trouves[1]}")
            attendues.append((nom, libelle, INDIFFERENT, trouves[0]))
        else:
            for (lettre, depart), trouve in zip(DEPARTS, trouves):
                attendues.append((nom, libelle, depart, trouve))
    return attendues, ecarts


def tableau_cite(langue):
    """Les lignes du tableau des regles de la decision D04 : celui dont les titres sont TITRES.

    Rend (lignes, None), ou (None, pourquoi) si la fiche manque, si le tableau ne s'y trouve pas une fois, ou
    s'il ne s'affiche pas en tableau : ecrit dans un bloc de code, en retrait, ou sous une ligne de tirets qui
    n'en est pas une, le lecteur n'y voit pas un tableau.
    """
    fiches = sorted((RACINE / langue / "decisions").glob("D04-*.md"))
    if len(fiches) != 1:
        return None, "fiche introuvable"
    doc = Document(fiches[0].read_text(encoding="utf-8"))
    affiches = [t for t in doc.tableaux if t.titres and t.titres[0] == TITRES[0] and len(t.titres) == len(TITRES)]
    egares = [l for l in doc.egarees() if l.brutes and l.brutes[0] == TITRES[0] and l.ecrites == len(TITRES)]
    if len(affiches) + len(egares) != 1:
        return None, (f"{len(affiches) + len(egares)} tableau(x) dont la première colonne s'intitule "
                      f"« {TITRES[0]} » et qui a {len(TITRES)} colonnes")
    if egares:
        n, titres = egares[0].numero, egares[0].brutes
        if tuple(titres) != TITRES:
            return None, "les titres des colonnes ne sont pas ceux que le modèle attend : " + " | ".join(titres)
        trait = cellules(doc.lignes[n]) if n < len(doc.lignes) else None
        if trait is None or len(trait) != len(TITRES) or not est_un_trait(trait):
            return None, (f"la ligne de tirets, sous les titres, n'a pas {len(TITRES)} colonnes : "
                          "ce n'est plus un tableau")
        return None, f"ses lignes ne s'affichent pas en tableau (ligne {n})"
    if affiches[0].titres != TITRES:
        return None, ("les titres des colonnes ne sont pas ceux que le modèle attend : "
                      + " | ".join(affiches[0].titres))
    # Une ligne qui n'a pas ses six cellules ecrites est rendue par ce nombre de cellules, vides.
    return [l.brutes if l.ecrites == len(TITRES) else [""] * l.ecrites for l in affiches[0].lignes], None


def main():
    langue = sys.argv[1] if len(sys.argv) > 1 else "fr"
    attendues, ecarts = lignes_attendues()
    print("Deux commandes qui se croisent : ordres de passage, fins en retard sans le dire, fins en retard dites, "
          "ordres avec un envoi périmé, ordres où une commande renonce en le disant.")
    for nom, libelle, depart, trouve in attendues:
        print(f"  {nom:<30} {depart:<42} {trouve[0]:>5} {trouve[1]:>3} {trouve[2]:>3} {trouve[3]:>5} {trouve[4]:>4}")
    citees, pourquoi = tableau_cite(langue)
    nombres = 0
    if citees is None:
        ecarts.append(f"{langue}/decisions/D04 : le tableau des règles ne se lit plus ({pourquoi})")
    else:
        if len(citees) != len(attendues):
            ecarts.append(f"{langue}/decisions/D04 : {len(citees)} ligne(s) dans le tableau des règles, "
                          f"le modèle en donne {len(attendues)}")
        for rang, (nom, libelle, depart, trouve) in enumerate(attendues):
            if rang >= len(citees):
                break
            c = citees[rang]
            if len(c) != len(TITRES):
                ecarts.append(f"ligne {rang + 1} du tableau : {len(c)} cellule(s), {len(TITRES)} attendues")
                continue
            if c[0] != libelle:
                ecarts.append(f"ligne {rang + 1} du tableau : la règle citée est « {c[0]} », attendu « {libelle} »")
            if c[1] != depart:
                ecarts.append(f"ligne {rang + 1} du tableau : le site de départ cité est « {c[1]} », "
                              f"attendu « {depart} »")
            if not all(x.isascii() and x.isdigit() for x in c[2:]):
                ecarts.append(f"ligne {rang + 1} du tableau : les cinq dernières cellules ne sont pas des nombres")
                continue
            cite = tuple(int(x) for x in c[2:])
            nombres += len(cite)
            if cite != trouve:
                ecarts.append(f"règle « {nom} », {depart.lower()} : la décision D04 cite {cite}, "
                              f"le modèle donne {trouve}")
    print(f"{langue}/ : {nombres} nombre(s) cité(s) par la décision D04 ; {len(ecarts)} écart(s).")
    for x in ecarts:
        print("  ÉCART : " + x)
    sys.exit(1 if ecarts else 0)


if __name__ == "__main__":
    main()
