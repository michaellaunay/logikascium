#!/usr/bin/env python3
"""Matrice CRUD objets x scenarios.

Lit analyse/objets.md, analyse/glossaire.md et le champ << crud >> de l'en-tete de
chaque scenario, puis ecrit analyse/crud.md.

Champ attendu dans l'en-tete d'un scenario :

    crud:
      Copie froide:
        R: [2, 3]
        U: [6]

Regle : pas d'etape, pas de lettre. Chaque lettre cite les etapes qui la
justifient ; le programme verifie que ces etapes existent, que l'objet figure dans
objets.md et dans le glossaire. Il signale aussi, pour qu'un humain les relise :

- les etapes citees qui ne nomment l'objet d'aucune facon (alerte) ;
- les etapes citees qui ne le nomment que par un mot voisin, pris dans
  << Se reconnait a >> (<< page >>, << texte >>...) : le controle y est faible ;
- les etapes qui nomment un objet par son nom alors qu'aucune lettre ne les cite.

Il lit aussi, dans objets.md, la fiche de chaque objet (titre << ### Objet >>) :
qui le cree, a quels objets il renvoie, et une ligne par donnee avec les numeros
des scenarios qui l'exigent. Il en tire quatre listes : les donnees qu'un seul
scenario demande, celles qu'aucun ne demande, les objets qui ne portent qu'une
donnee ou aucune, et les donnees rattachees a un scenario dont le champ << crud >>
ne touche pas l'objet.

Ce que le programme ne sait pas faire : dire si une etape cree, lit, modifie ou
supprime. Il compare des mots, pas des actions.

Usage :
    python3 scripts/crud.py [langue]

Demande PyYAML (paquet python3-yaml).
"""
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML est requis : sudo apt install python3-yaml")

RACINE = Path(__file__).resolve().parent.parent
LETTRES = ("C", "R", "U", "D")
NOMS = {"C": "créé", "R": "lu", "U": "modifié", "D": "supprimé"}


def motif(forme):
    mots = []
    for mot in forme.lower().replace("’", "'").split():
        m = re.escape(mot)
        if not re.search(r"[sxz]$", mot):
            m += "(?:s|x)?"
        mots.append(m)
    return re.compile(r"(?<![\w-])" + r"\s+".join(mots) + r"(?![\w-])", re.IGNORECASE)


def lire_entrees(chemin, cle):
    """Entrees  - **Terme** : texte.  Renvoie {terme: [formes]} ; << cle >> introduit les autres formes."""
    entrees = {}
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^- \*\*(.+?)\*\* : (.*)$", ligne)
        if not m:
            continue
        formes = [m.group(1).strip()]
        v = re.search(cle + r" : ([^.]+)\.\s*$", m.group(2))
        if v:
            formes += [x.strip() for x in v.group(1).split(",") if x.strip()]
        entrees[m.group(1).strip()] = formes
    return entrees


def lire_fiches(chemin):
    """Fiches  ### Objet  de objets.md. Renvoie {objet: {createur, renvois, donnees}}.

    Une donnee est un triplet (texte, pourquoi, numeros) ; numeros vaut None quand
    la colonne << Scenarios >> ne se lit pas, et [] quand elle porte un tiret.
    """
    texte = chemin.read_text(encoding="utf-8")
    fiches = {}
    for m in re.finditer(r"^### (.+?)[ \t]*\n(.*?)(?=^###? |\Z)", texte, re.S | re.M):
        corps = m.group(2)
        createur = re.search(r"^- Créé par : (.+)\.[ \t]*$", corps, re.M)
        renvois = re.search(r"^- Renvoie à : (.+)\.[ \t]*$", corps, re.M)
        donnees = []
        for ligne in corps.splitlines():
            if not ligne.startswith("| ") or ligne.startswith("| ---") or ligne.startswith("| Donnée"):
                continue
            cases = [c.strip() for c in ligne.strip().strip("|").split(" | ")]
            if len(cases) != 3:
                donnees.append((ligne.strip(), "", None))
                continue
            brut = cases[2]
            if brut in ("—", "-", "–"):
                numeros = []
            elif re.fullmatch(r"\d\d(, \d\d)*", brut):
                numeros = brut.split(", ")
            else:
                numeros = None
            donnees.append((cases[0], cases[1], numeros))
        fiches[m.group(1).strip()] = {
            "createur": createur.group(1).strip() if createur else None,
            "renvois": None if not renvois else (
                [] if renvois.group(1).strip() == "rien"
                else [x.strip() for x in renvois.group(1).split(",") if x.strip()]),
            "donnees": donnees,
        }
    return fiches


def lire_scenario(chemin):
    brut = chemin.read_text(encoding="utf-8")
    m = re.match(r"\A---\n(.*?)\n---\n", brut, re.S)
    entete = yaml.safe_load(m.group(1)) if m else {}
    corps = brut[m.end():] if m else brut
    section = re.search(r"^## Étapes du scénario\s*\n(.*?)(?=^## |\Z)", corps, re.S | re.M)
    etapes = {}
    if section:
        for e in re.finditer(r"^(\d+)\. (.*)$", section.group(1), re.M):
            etapes[int(e.group(1))] = e.group(2).replace("’", "'")
    return entete or {}, etapes


def main():
    langue = sys.argv[1] if len(sys.argv) > 1 else "fr"
    base = RACINE / langue / "analyse"
    objets = lire_entrees(base / "objets.md", "Se reconnaît à")
    glossaire = lire_entrees(base / "glossaire.md", "Variantes")
    if not objets:
        sys.exit("Aucun objet lu dans " + str(base / "objets.md"))

    erreurs, alertes = [], []
    for objet in objets:
        if objet not in glossaire:
            erreurs.append(f"L'objet « {objet} » n'est pas un terme du glossaire.")
    motifs = {o: [motif(f) for f in dict.fromkeys(objets[o] + glossaire.get(o, []))] for o in objets}
    # Formes strictes : le nom de l'objet et ses variantes du glossaire, sans les mots voisins.
    stricts = {o: [motif(f) for f in dict.fromkeys([o] + glossaire.get(o, []))] for o in objets}

    scenarios = sorted((base / "scenarios").glob("[0-9]*.md"))
    numeros, matrice, sans_objet = [], {o: {} for o in objets}, []
    voisins, sans_lettre = [], []
    for chemin in scenarios:
        numero = chemin.name[:2]
        numeros.append(numero)
        entete, etapes = lire_scenario(chemin)
        crud = entete.get("crud") or {}
        if not isinstance(crud, dict) or not crud:
            sans_objet.append(numero)
            erreurs.append(f"Scénario {numero} : pas de champ « crud » dans l'en-tête, ou champ vide.")
            crud = {}
        if not etapes:
            erreurs.append(f"Scénario {numero} : aucune étape numérotée sous « Étapes du scénario ».")
        citees = {o: set() for o in objets}
        for objet, lettres in crud.items():
            if objet not in objets:
                erreurs.append(f"Scénario {numero} : « {objet} » n'est pas dans objets.md.")
                continue
            if not isinstance(lettres, dict):
                erreurs.append(f"Scénario {numero}, {objet} : on attend des lettres suivies d'étapes, par exemple « R: [2, 3] ».")
                continue
            for lettre, cites in lettres.items():
                if lettre not in LETTRES:
                    erreurs.append(f"Scénario {numero}, {objet} : lettre inconnue « {lettre} ».")
                    continue
                if isinstance(cites, int) and not isinstance(cites, bool):
                    cites = [cites]
                if not isinstance(cites, list) or not cites or not all(isinstance(x, int) and not isinstance(x, bool) for x in cites):
                    erreurs.append(f"Scénario {numero}, {objet} : la lettre {lettre} doit citer des numéros d'étapes, par exemple « {lettre}: [2, 3] ».")
                    continue
                for n in cites:
                    if n not in etapes:
                        erreurs.append(f"Scénario {numero}, {objet} : la lettre {lettre} cite l'étape {n}, qui n'existe pas.")
                        continue
                    citees[objet].add(n)
                    if not any(rx.search(etapes[n]) for rx in motifs[objet]):
                        alertes.append(f"Scénario {numero}, étape {n} : citée pour {objet} ({lettre}), mais l'étape ne le nomme pas.")
                    elif not any(rx.search(etapes[n]) for rx in stricts[objet]):
                        voisins.append(f"Scénario {numero}, étape {n} : {objet} ({lettre})")
                matrice[objet].setdefault(numero, "")
                matrice[objet][numero] += lettre
        for objet in objets:
            oubliees = [n for n in sorted(etapes) if n not in citees[objet]
                        and any(rx.search(etapes[n]) for rx in stricts[objet])]
            if oubliees:
                sans_lettre.append(f"Scénario {numero}, {objet} : étape(s) {', '.join(map(str, oubliees))}")

    # Fiches des objets : createur, renvois, donnees.
    fiches = lire_fiches(base / "objets.md")
    seules, orphelines, ecarts, pauvres = [], [], [], []
    for nom in fiches:
        if nom not in objets:
            erreurs.append(f"objets.md : la fiche « {nom} » ne correspond à aucun objet de la liste.")
    for objet in objets:
        fiche = fiches.get(objet)
        if fiche is None:
            erreurs.append(f"objets.md : l'objet « {objet} » n'a pas de fiche (titre « ### {objet} »).")
            continue
        if not fiche["createur"]:
            erreurs.append(f"objets.md, {objet} : la ligne « - Créé par : … . » manque.")
        if fiche["renvois"] is None:
            erreurs.append(f"objets.md, {objet} : la ligne « - Renvoie à : … . » manque (écrire « rien » s'il ne renvoie à rien).")
        else:
            for cible in fiche["renvois"]:
                if cible not in objets:
                    erreurs.append(f"objets.md, {objet} : renvoie à « {cible} », qui n'est pas un objet.")
        if len(fiche["donnees"]) <= 1:
            pauvres.append(f"{objet} : {len(fiche['donnees'])} donnée")
        for texte, _, cites in fiche["donnees"]:
            court = texte if len(texte) <= 90 else texte[:87].rstrip() + "…"
            if cites is None:
                erreurs.append(f"objets.md, {objet} : la colonne « Scénarios » de « {court} » doit porter des numéros à deux chiffres séparés par des virgules, ou un tiret.")
                continue
            for numero in cites:
                if numero not in numeros:
                    erreurs.append(f"objets.md, {objet} : « {court} » cite le scénario {numero}, qui n'existe pas.")
                elif numero not in matrice[objet]:
                    ecarts.append(f"{objet}, scénario {numero} : « {court} »")
            if not cites:
                orphelines.append(f"{objet} : « {court} »")
            elif len(cites) == 1:
                seules.append(f"{objet} : « {court} » (scénario {cites[0]})")

    n = len(numeros)
    lignes = [
        "---",
        'titre: "CF Matrice CRUD objets × scénarios"',
        "type: controle",
        "genere: true",
        "langue: " + langue,
        "---",
        "# Matrice CRUD objets × scénarios",
        "",
        "> [!CAUTION]",
        "> **Fichier généré : ne pas le modifier à la main.** Il est refait par `make crud` (dossier `docs/`),",
        "> à partir de `objets.md` et du champ `crud` de l'en-tête de chaque scénario. Pour le changer, on corrige",
        "> un scénario ou la liste des objets, puis on le régénère. Ce qui en a été tiré est consigné dans [controles.md](controles.md).",
        "",
        f"{len(objets)} objets, {n} scénarios. C = créé, R = lu, U = modifié, D = supprimé.",
        "",
        "## Matrice",
        "",
        "| Objet | " + " | ".join(numeros) + " | Bilan |",
        "| --- |" + " :---: |" * n + " :---: |",
    ]
    bilans = {}
    for objet in objets:
        cases, vues = [], set()
        for numero in numeros:
            brut = matrice[objet].get(numero, "")
            vues.update(brut)
            cases.append("".join(l for l in LETTRES if l in brut) or "·")
        bilans[objet] = vues
        bilan = "".join(l if l in vues else "–" for l in LETTRES)
        lignes.append(f"| {objet} | " + " | ".join(cases) + f" | {bilan} |")

    def liste(titre, elements, vide):
        lignes.extend(["", "## " + titre, ""])
        lignes.extend(("- " + e for e in elements) if elements else [vide])

    for lettre in LETTRES:
        liste(f"Objets jamais {NOMS[lettre]}s", [o for o in objets if lettre not in bilans[o]], "Aucun.")
    liste("Scénarios qui ne touchent aucun objet", sans_objet, "Aucun.")
    liste("Étapes citées qui ne nomment pas l'objet", alertes, "Aucune.")
    liste("Erreurs", erreurs, "Aucune.")
    lignes.extend(["", "## À relire par un humain", "",
                   "Le programme compare des mots, pas des actions. Les deux listes qui suivent ne sont pas des fautes :",
                   "elles disent où une relecture est utile."])
    liste("Étapes citées qui ne nomment l'objet que par un mot voisin", voisins, "Aucune.")
    liste("Étapes qui nomment un objet sans qu'aucune lettre les cite", sans_lettre, "Aucune.")

    lignes.extend(["", "## Ce que portent les objets", "",
                   "Tiré des fiches de [objets.md](objets.md). Ces listes non plus ne sont pas des fautes : une donnée",
                   "qu'un seul scénario demande est peut-être de trop, ou ce scénario est peut-être le seul à dire une règle.",
                   "",
                   "| Objet | Créé par | Renvoie à | Données |",
                   "| --- | --- | --- | ---: |"])
    for objet in objets:
        fiche = fiches.get(objet) or {"createur": None, "renvois": None, "donnees": []}
        renvois = ", ".join(fiche["renvois"]) if fiche["renvois"] else "rien"
        lignes.append(f"| {objet} | {fiche['createur'] or '?'} | {renvois} | {len(fiche['donnees'])} |")
    liste("Données demandées par un seul scénario", seules, "Aucune.")
    liste("Données qu'aucun scénario ne demande", orphelines, "Aucune.")
    liste("Objets qui ne portent qu'une donnée, ou aucune", pauvres, "Aucun.")
    liste("Données rattachées à un scénario qui ne touche pas l'objet", ecarts, "Aucune.")

    sortie = base / "crud.md"
    sortie.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print(f"{sortie.relative_to(RACINE)} : {len(objets)} objets, {n} scénarios, {len(alertes)} alerte(s), {len(erreurs)} erreur(s) ; "
          f"à relire : {len(voisins)} citation(s) par un mot voisin, {len(sans_lettre)} mention(s) sans lettre ; "
          f"données : {len(seules)} d'un seul scénario, {len(orphelines)} d'aucun, {len(ecarts)} écart(s) avec les champs crud.")
    sys.exit(1 if erreurs else 0)


if __name__ == "__main__":
    main()
