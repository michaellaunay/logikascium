#!/usr/bin/env python3
"""Deux commandes qui se croisent : tous les ordres de passage d'un modele reduit.

    python3 scripts/ordres_de_passage.py [langue]        (ou : make ordres)

La decision D04 donne, dans un tableau, douze nombres : ce programme les
recalcule, lit ce tableau, et sort en erreur si un nombre cite n'est pas celui
qu'il trouve, ou si le tableau ne se lit plus. L'hypothese H107 et l'essai T27
de la recette renvoient a ce tableau.

Le modele. Une premiere commande met les copies a jour a partir de l'etat B du
depot public, ou la note Theta est publique ; elle tient deja le tour. Il lui
reste trois pas : la derniere question a GitHub (v), l'envoi au depot du site
(e), puis rendre le tour (f). Une seconde commande publie l'etat D, ou Theta
n'est plus publique (p), puis demande la mise a jour des copies (m) : derniere
question, envoi, tour rendu.

Quatre regles sont comparees :

- renonce : la seconde, trouvant le tour pris, s'arrete. C'etait la regle
  ecrite le 17 decembre 2026 ; les dix ordres de passage sont ceux du modele
  que le contre-lecteur donne en annexe de son second rapport ;
- attend : la seconde publie, puis attend le tour pour mettre a jour ;
- un tour : la seconde attend le tour avant meme de publier (H107) ;
- deux postes : pas de tour commun. Chaque poste a son exemplaire du depot du
  site ; un envoi qui n'est pas force est refuse si la branche a bouge, et la
  mise a jour repart une fois de ce que GitHub donne (H95).

Pour chaque ordre de passage, deux questions : a la fin, le site montre-t-il
autre chose que le depot public sans qu'aucune commande l'ait dit ? Un envoi
a-t-il porte un etat plus ancien que le depot public du moment ?

Ce que le modele ne dit pas : la frequence de ces ordres, les pannes, les
delais de l'hebergeur. Une reprise y reussit toujours.
"""
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
REGLES = ("renonce", "attend", "un tour", "deux postes")


def pas_mise_a_jour(monde, qui, commande, tour_commun):
    """Un pas d'une mise a jour des copies : rend le nouveau monde, ou None si elle a fini."""
    source, site, revision, tour, perimes, renonce = monde
    pas, base, bati, reprises = commande

    def repartir(suite):
        """Jette ce qui a ete fabrique et repart de ce que GitHub donne a cet instant (H95)."""
        if reprises >= 1:  # elle a deja recommence une fois : elle renonce, et le dit
            libre = None if (tour_commun and tour == qui) else tour
            return (source, site, revision, libre, perimes, True), ("fin", base, bati, reprises)
        return monde, (suite, revision, source, reprises + 1)

    if pas == "v":  # derniere question a GitHub
        if bati != source or base != revision:
            return repartir("e")  # la reprise est supposee reussir : elle mene a l'envoi
        return monde, ("e", base, bati, reprises)
    if pas == "e":  # envoi, jamais force
        if base != revision:  # envoi refuse : la branche du site a bouge
            return repartir("v")
        if bati == site:  # rien a changer : rien n'est envoye
            return monde, ("f", base, bati, reprises)
        perime = perimes + (1 if bati != source else 0)
        return (source, bati, revision + 1, tour, perime, renonce), ("f", revision + 1, bati, reprises)
    if pas == "f":  # rend le tour
        libre = None if (tour_commun and tour == qui) else tour
        return (source, site, revision, libre, perimes, renonce), ("fin", base, bati, reprises)
    return None


def ordres(regle):
    """Enumere tous les ordres de passage. Rend la liste des mondes finaux."""
    tour_commun = regle != "deux postes"
    finaux = []

    def pas_premiere(monde, a):
        return pas_mise_a_jour(monde, "premiere", a, tour_commun) if a[0] != "fin" else None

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
        if pas == "p":  # publie l'etat D : Theta n'est plus publique
            return ("D", site, revision, tour, perimes, renonce), ("m",) + b[1:]
        if pas == "m":  # demande la mise a jour des copies
            if not libre:
                if regle == "renonce":
                    return monde, ("fin",) + b[1:]  # la demande est perdue, sans un mot
                return "attend"
            pris = "seconde" if tour_commun else tour
            return (source, site, revision, pris, perimes, renonce), ("v", revision, source, 0)
        return pas_mise_a_jour(monde, "seconde", b, tour_commun)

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

    depart = ("B", "A", 0, "premiere" if tour_commun else None, 0, False)
    aller(depart, ("v", 0, "B", 0), ("t" if regle == "un tour" else "p", 0, None, 0))
    return finaux


def nombres_cites(langue):
    """Les nombres du tableau de la decision D04, une ligne par regle, dans l'ordre de REGLES.

    Ce sont les lignes de tableau a quatre cellules dont les trois dernieres sont des nombres.
    Rend None si la fiche manque, ou si elle n'a pas exactement une telle ligne par regle.
    """
    fiches = sorted((RACINE / langue / "decisions").glob("D04-*.md"))
    if len(fiches) != 1:
        return None
    cites = []
    for ligne in fiches[0].read_text(encoding="utf-8").splitlines():
        ligne = ligne.strip()
        if not ligne.startswith("|"):
            continue
        cellules = [c.strip() for c in ligne.strip("|").split("|")]
        if len(cellules) == 4 and all(c.isdigit() for c in cellules[1:]):
            cites.append(tuple(int(c) for c in cellules[1:]))
    return cites if len(cites) == len(REGLES) else None


def main():
    langue = sys.argv[1] if len(sys.argv) > 1 else "fr"
    ecarts = []
    cites = nombres_cites(langue)
    if cites is None:
        ecarts.append(f"{langue}/decisions/D04 : le tableau des quatre règles ne se lit plus")
    print("Deux commandes qui se croisent : ordres de passage, fins en retard sans le dire, envois périmés.")
    for rang, regle in enumerate(REGLES):
        finaux = ordres(regle)
        muets = sum(1 for m in finaux if m[0] != m[1] and not m[5])
        perimes = sum(1 for m in finaux if m[4] > 0)
        trouve = (len(finaux), muets, perimes)
        print(f"  {regle:<12} {len(finaux):>4} ordre(s) ; {muets:>2} fin(s) en retard sans le dire ; "
              f"{perimes:>3} ordre(s) avec un envoi périmé")
        if cites is not None and cites[rang] != trouve:
            ecarts.append(f"règle « {regle} » : la décision D04 cite {cites[rang]}, le modèle donne {trouve}")
    print(f"{langue}/ : {0 if cites is None else 3 * len(cites)} nombre(s) cité(s) par la décision D04 ; "
          f"{len(ecarts)} écart(s).")
    for x in ecarts:
        print("  ÉCART : " + x)
    sys.exit(1 if ecarts else 0)


if __name__ == "__main__":
    main()
