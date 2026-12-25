#!/usr/bin/env python3
"""Les deux langues d'une note : toutes les configurations d'une paire de copies.

    python3 scripts/deux_langues.py [langue]        (ou : make langues)

L'hypothese H121 dit que les deux langues d'une note se decident ensemble : la
mise a jour garde le plus grand ensemble de copies ou aucune ne declare, de son
autre langue, autre chose que ce qui sera, et, a egalite, garde la copie
francaise. Elle cite des nombres. Ce programme les recalcule, calcule le choix
final, et sort en erreur si H121 en cite d'autres ou decide autrement : ce qui
se calcule est calcule par un programme du depot.

Les domaines de l'enumeration. Pour chaque langue, trois choses :

- l'ancienne copie, celle que porte la branche servie. Quatre cas : aucune ;
  seule, elle ne designe aucune copie de l'autre langue ; liee, elle designe
  l'autre a l'adresse que le plan lui donne ; mal liee, elle la designe a une
  autre adresse ;
- ce que donne la passe. Trois cas : la copie est refaite ; la mise en forme
  echoue ; la note n'a plus lieu d'avoir une copie ;
- quand la mise en forme echoue et qu'il y a une ancienne copie : elle est
  admise, ou non. Admise veut dire qu'elle remplit les quatre premieres
  conditions de H115, dont celle d'etre a l'adresse que le plan lui donne, et
  qu'elle ne dit qu'une chose de son autre langue : une copie dont le lien et
  les declarations ne designent pas la meme copie n'est pas admise, et n'a donc
  pas d'autre place dans l'enumeration. C'est ce qui fait d'une copie une
  candidate.

Soit, par langue, 4 x 3 = 12 cas, dont 3 se dedoublent : 15 situations. Pour
les deux langues : 15 x 15 = 225 configurations.

Deux familles en sont mises a part.

La premiere : l'etat precedent est l'un de ceux que le generateur produit, et
les adresses n'ont pas change depuis. Il y en a quatre : aucune copie ; la
copie francaise seule ; la copie anglaise seule, quand la note francaise est
publique et n'a pas de copie (H109) ; les deux copies, liees l'une a l'autre.
Soit 3 x 3, 4 x 3, 3 x 4 et 4 x 4 : 9 + 12 + 12 + 16 = 49 configurations.

La seconde, ajoutee apres la huitieme contre-lecture : le generateur a produit
les deux copies, liees l'une a l'autre, puis la note a ete renommee. Les deux
adresses ont change ensemble (H67) : chaque ancienne copie designe l'autre a
une adresse qui n'est plus celle du plan, et n'est plus elle-meme a la sienne.
Pour le programme, elles sont toutes deux mal liees, et aucune n'est admise :
3 x 3 = 9 configurations. Avant cette contre-lecture, la premiere famille
portait seule le nom d'<< etat que le generateur produit >>, alors que le
generateur produit aussi celui-ci.

Pour chaque configuration, le programme cherche les plus grands ensembles de
copies gardees ou rien de ce qu'une copie gardee declare n'est faux, et compte
les configurations ou deux ensembles de meme taille conviennent : les egalites.
Puis il fait le choix final : le seul ensemble qui convient, ou, a egalite,
celui qui garde la copie de la langue prioritaire. Il le fait deux fois, la
paire lue dans un ordre puis dans l'autre, et s'assure que les memes copies
sont gardees : le choix ne depend que de la configuration.

Une note renommee sans que son adresse change, comme Oeuvre ecrit avec ou sans
ligature, n'est pas une famille de plus. Ses deux copies restent liees l'une a
l'autre, a des adresses qui sont encore celles du plan ; aucune n'est admise,
parce que la note n'est plus au meme chemin (H115). C'est l'une des seize
configurations du dernier etat de la premiere famille : mise en forme en echec
des deux cotes, aucune ancienne copie admise. La neuvieme contre-lecture a
demande ce cas ; la recette le joue (T26, onzieme cas, et T36).

Ce que le programme ne dit pas : que le futur generateur suit cette regle. La
recette l'essaie (T36). Il n'enumere pas non plus ce qu'une copie montre par
inclusion, ni les fichiers qu'elle partage avec une autre (H115).

Sort en erreur :

- si une egalite se presente ailleurs que dans l'etat que H121 nomme ;
- si le choix final depend de l'ordre de lecture ;
- si la justification de H121 ne cite pas les nombres calcules, ou si la ligne
  de H121 cite un nombre de configurations ailleurs, ou plus d'une fois : un
  ancien nombre garde dans une autre cellule ne tient pas lieu du nombre
  courant ;
- si l'enonce de H121 ne garde pas, a egalite, la copie de la langue
  prioritaire, si la ligne le dit d'une autre langue, ou si elle le dit plus
  d'une fois, quelle que soit la casse : un ancien choix garde a cote du
  choix courant ne tient pas lieu de lui ;
- si l'essai T36 de la recette n'attend pas le meme choix dans ce que l'on
  constate, ou si sa ligne dit plus d'une fois quelle copie est gardee et
  laquelle est supprimee, dans cette cellule ou dans une autre.
"""
import re
import sys
from itertools import product
from pathlib import Path

from lecture import Document

RACINE = Path(__file__).resolve().parent.parent
ANCIEN = ("aucune", "seule", "liee", "mal liee")
PASSE = ("refaite", "echec", "plus de note")
# Les etats que le generateur produit, tant que les adresses n'ont pas change.
PRODUITS = {("aucune", "aucune"), ("seule", "aucune"), ("aucune", "seule"), ("liee", "liee")}
# La paire qu'il a produite, et que sa note, renommee depuis, a fait changer d'adresse.
RENOMMEE = ("mal liee", "mal liee")
# Les langues, dans l'ordre des configurations, et celle que H121 garde a egalite.
LANGUES = ("française", "anglaise")
PRIORITAIRE = "française"
NOMBRES = re.compile(r"sur [0-9]+ configurations")
# Toute phrase qui dit quelle copie est gardee a egalite, quelle que soit sa casse et ou qu'elle soit ecrite.
EGALITE = re.compile(r"égalité\b[^.;]*?\bcopie (\w+)", re.I)
# Tout constat de la forme attendue dans l'essai T36, quel que soit l'ordre des deux langues.
CONSTAT = re.compile(r"la copie (\w+) est gardée(?:,| et) la copie (\w+) supprimée", re.I)


def candidates(ancien, passe, admise):
    return [l for l in (0, 1) if passe[l] == "echec" and ancien[l] != "aucune" and admise[l]]


def convient(garde, ancien, passe):
    """Vrai si rien de ce que declare une copie gardee n'est faux une fois ce choix fait."""
    for l in garde:
        autre = 1 - l
        l_autre_a_une_copie = passe[autre] == "refaite" or autre in garde
        if ancien[l] == "seule" and l_autre_a_une_copie:
            return False
        if ancien[l] == "liee" and not l_autre_a_une_copie:
            return False
        if ancien[l] == "mal liee":
            return False
    return True


def meilleurs(ancien, passe, admise):
    c = candidates(ancien, passe, admise)
    possibles = [g for g in ([], [0], [1], [0, 1]) if all(x in c for x in g) and convient(g, ancien, passe)]
    taille = max(len(g) for g in possibles)
    return [g for g in possibles if len(g) == taille]


def choix_final(ancien, passe, admise, langues=LANGUES):
    """Les langues dont l'ancienne copie est gardee : le seul plus grand ensemble qui convient, ou, a egalite,
    celui qui garde la copie de la langue prioritaire. Les langues sont donnees dans l'ordre de la paire."""
    retenus = meilleurs(ancien, passe, admise)
    if len(retenus) > 1:
        retenus = [g for g in retenus if langues.index(PRIORITAIRE) in g]
    assert len(retenus) == 1, "la priorité ne départage pas"
    return frozenset(langues[l] for l in retenus[0])


def renommee(ancien, passe, admise):
    """Vrai pour une paire produite puis renommee : deux copies mal liees, dont aucune n'est admise."""
    return ancien == RENOMMEE and not any(admise[l] for l in (0, 1) if passe[l] == "echec")


def enumerer():
    """Rend un dictionnaire : le nombre de configurations, celui de chaque famille, les egalites de chacune, les
    etats ou une egalite se presente, et les configurations ou le choix final depend de l'ordre de lecture."""
    r = {"total": 0, "produites": 0, "renommees": 0, "egal_familles": 0, "egal_autres": 0,
         "etats": set(), "selon_l_ordre": []}
    for ancien in product(ANCIEN, repeat=2):
        for passe in product(PASSE, repeat=2):
            choix = [(True, False) if passe[l] == "echec" and ancien[l] != "aucune" else (True,) for l in (0, 1)]
            for admise in product(*choix):
                r["total"] += 1
                egalite = len(meilleurs(ancien, passe, admise)) > 1
                if ancien in PRODUITS:
                    r["produites"] += 1
                    r["egal_familles"] += egalite
                elif renommee(ancien, passe, admise):
                    r["renommees"] += 1
                    r["egal_familles"] += egalite
                else:
                    r["egal_autres"] += egalite
                if egalite:
                    r["etats"].add(ancien)
                # Le meme choix, la paire lue dans l'autre ordre.
                dans_l_ordre = choix_final(ancien, passe, admise)
                a_l_envers = choix_final(ancien[::-1], passe[::-1], admise[::-1], LANGUES[::-1])
                if dans_l_ordre != a_l_envers:
                    r["selon_l_ordre"].append((ancien, passe, admise))
    return r


def dit(n):
    return {0: "aucune égalité", 1: "une seule"}.get(n, str(n))


def ligne_de(fichier, motif):
    """Les cellules, telles qu'elles se voient, de la seule ligne de tableau dont la premiere cellule satisfait le
    motif ; None si elle manque, si elle est ecrite deux fois ou si elle ne s'affiche dans aucun tableau."""
    lignes = Document(fichier.read_text(encoding="utf-8")).identifiees(motif) if fichier.exists() else []
    if len(lignes) != 1 or lignes[0].visibles is None:
        return None
    return [" ".join(c.split()) for c in lignes[0].visibles]


def main():
    langue = sys.argv[1] if len(sys.argv) > 1 else "fr"
    r = enumerer()
    ecarts = []
    if r["etats"] - {("seule", "seule")}:
        ecarts.append("une égalité se présente ailleurs que dans l'état que H121 nomme, deux copies dont aucune "
                      f"ne désigne l'autre : {sorted(r['etats'])}")
    if r["selon_l_ordre"]:
        ecarts.append(f"le choix final dépend de l'ordre de lecture dans {len(r['selon_l_ordre'])} configuration(s)")
    familles = r["produites"] + r["renommees"]
    attendu = (f"sur {r['total']} configurations, dont {r['produites']} partent d'un état que le générateur produit, "
               f"aux adresses que le plan donne encore, et {r['renommees']} d'une paire qu'il a produite et que sa "
               f"note, renommée depuis, a fait changer d'adresse : {dit(r['egal_familles'])} parmi ces {familles}, "
               f"{dit(r['egal_autres'])} parmi les autres")
    choix = f"À égalité, elle garde la copie {PRIORITAIRE}"
    c = ligne_de(RACINE / langue / "elicitation" / "hypotheses.md", r"H121\b.*")
    if c is None or len(c) < 3:
        ecarts.append("hypotheses.md : la ligne de H121 ne se lit pas dans son tableau")
    else:
        partout = " | ".join(c)
        if attendu not in c[2]:
            ecarts.append(f"hypotheses.md : H121 ne dit pas, dans sa justification, « {attendu} »")
        cites = NOMBRES.findall(partout)
        if len(cites) != 1:
            ecarts.append(f"hypotheses.md : H121 cite {len(cites)} fois un nombre de configurations, attendu une "
                          "seule, dans sa justification : un ancien nombre ne tient pas lieu du nombre courant")
        # La phrase s'arrete la : une suite qui la reserve a un autre temps, ou a une autre regle, la dement.
        if not re.search(re.escape(choix) + r"(?= :|\.|;)", c[1]):
            ecarts.append(f"hypotheses.md : H121 ne dit pas, dans son énoncé, « {choix} », suivi de deux-points, "
                          "d'un point ou d'un point-virgule")
        dits = EGALITE.findall(partout)
        autres = sorted(set(dits) - {PRIORITAIRE})
        if autres:
            ecarts.append(f"hypotheses.md : H121 garde aussi, à égalité, la copie {', '.join(autres)}")
        if len(dits) != 1:
            ecarts.append(f"hypotheses.md : H121 dit {len(dits)} fois quelle copie elle garde à égalité, attendu "
                          "une seule, dans son énoncé : un ancien choix ne tient pas lieu du choix courant")
    autre = next(x for x in LANGUES if x != PRIORITAIRE)
    constat = f"la copie {PRIORITAIRE} est gardée, la copie {autre} supprimée"
    t = ligne_de(RACINE / langue / "recette.md", r"T36")
    if t is None:
        ecarts.append("recette.md : la ligne de l'essai T36 ne se lit pas dans son tableau")
    else:
        constats = [m.group(0).lower() for m in CONSTAT.finditer(" | ".join(t))]
        if len(t) < 2 or constat not in t[1]:
            ecarts.append(f"recette.md : l'essai T36 ne dit pas, dans ce que l'on constate, « {constat} », le choix "
                          "que H121 fait à égalité")
        if len(constats) != 1:
            ecarts.append(f"recette.md : l'essai T36 dit {len(constats)} fois quelle copie est gardée et laquelle "
                          "est supprimée, attendu une seule, dans ce que l'on constate : un ancien résultat ne "
                          "tient pas lieu du résultat courant")
    print(f"{langue}/ : {r['total']} configurations de deux langues, dont {r['produites']} depuis un état que le "
          f"générateur produit et {r['renommees']} depuis une paire renommée ; {r['egal_familles']} et "
          f"{r['egal_autres']} égalité(s) ; choix final calculé dans les deux ordres ; {len(ecarts)} écart(s).")
    for x in ecarts:
        print("  " + x)
    sys.exit(1 if ecarts else 0)


if __name__ == "__main__":
    main()
