#!/usr/bin/env python3
"""Tableau de suivi glossaire x scenarios.

Lit analyse/glossaire.md et analyse/scenarios/*.md dans le dossier de langue
donne (fr par defaut) et ecrit analyse/suivi.md.

Regles :
  - un terme par entree du glossaire, de la forme  - **Terme** : definition ;
  - la derniere phrase d'une entree peut declarer  Variantes : a, b, c.
  - on ne compte ni l'en-tete YAML, ni les blocs de code, ni le code en ligne
    (les mots-cles de Mermaid et les adresses fausseraient le compte), ni les
    titres, ni la ligne finale << Cas d'utilisation : ... >> : ce sont les mots
    du gabarit, les memes dans tous les scenarios ;
  - analyse/mots-courants.txt liste les mots relus et juges sans regle metier :
    ils ne sont plus proposes comme termes manquants ;
  - chaque mot d'un terme admet un s ou un x final ;
  - la forme la plus longue l'emporte : << bandeau de copie >> n'est pas compte
    comme << copie >>.

Usage :
    python3 scripts/suivi_glossaire.py [langue] [--detail "Terme"]

Rien n'est demande a un modele : ce qui se compte est compte ici.
"""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent

MOTS_VIDES = set("""
a à ai ainsi alors après assez au aucun aucune aussi autre autres aux avant avec avoir bien
car ce ceci cela celle celles celui cependant ces cet cette ceux chaque chez comme comment
dans de depuis des deux devant doit donc dont du elle elles en encore entre est et eu fait
faire fois font hors ici il ils je jusqu la le les leur leurs lors lui mais me même mêmes mes
moins mon ne ni non nos notre nous on ont ou où par parce pas peu peut plus pour pourquoi
puis qu quand que quel quelle quelles quels qui quoi rien sa sans se sera ses si son sont sous
sur ta tant te tes toi ton tous tout toute toutes très trop tu un une vers voici voilà vos
votre vous y été être toujours jamais déjà seule seul seulement lit voit clique ouvre arrive
the of in is at to it its this that and on not
""".split())


def lire_glossaire(chemin):
    """Renvoie la liste [(terme, [formes])] dans l'ordre du fichier."""
    termes = []
    for n, ligne in enumerate(chemin.read_text(encoding="utf-8").splitlines(), 1):
        m = re.match(r"^- \*\*(.+?)\*\* : (.*)$", ligne)
        if not m:
            if ligne.startswith("- **"):
                print(f"  attention, glossaire ligne {n} : entrée ignorée, on attend « - **Terme** : définition ».",
                      file=sys.stderr)
            continue
        terme, definition = m.group(1).strip(), m.group(2).strip()
        formes = [terme]
        v = re.search(r"Variantes : ([^.]+)\.\s*$", definition)
        if v:
            formes += [x.strip() for x in v.group(1).split(",") if x.strip()]
        elif "Variantes :" in definition:
            print(f"  attention, glossaire ligne {n} : les variantes de « {terme} » sont ignorées ; "
                  "elles doivent finir la ligne et se terminer par un point.", file=sys.stderr)
        termes.append((terme, formes))
    return termes


def motif(forme):
    """Expression reguliere d'une forme : casse ignoree, pluriel admis, mots entiers."""
    mots = []
    for mot in forme.lower().replace("’", "'").split():
        m = re.escape(mot)
        if not re.search(r"[sxz]$", mot):
            m += "(?:s|x)?"
        mots.append(m)
    return re.compile(r"(?<![\w-])" + r"\s+".join(mots) + r"(?![\w-])", re.IGNORECASE)


def texte_utile(brut):
    """Retire l'en-tete YAML, les blocs de code et le code en ligne."""
    t = re.sub(r"\A---\n.*?\n---\n", "", brut, flags=re.S)
    t = re.sub(r"^```.*?^```[ \t]*$", " ", t, flags=re.S | re.M)
    t = re.sub(r"`[^`\n]*`", " ", t)
    t = re.sub(r"^#{1,6} .*$", " ", t, flags=re.M)
    t = re.sub(r"^Cas d'utilisation : .*$", " ", t, flags=re.M)
    return t.replace("’", "'")


def compter(texte, formes_triees):
    """Compte chaque terme dans le texte ; renvoie (compte par terme, occurrences, reste)."""
    masque = list(texte)
    comptes, occurrences = {}, []
    for forme, terme, rx in formes_triees:
        for m in rx.finditer(texte):
            a, b = m.span()
            if any(c == "\0" for c in masque[a:b]):
                continue
            for i in range(a, b):
                masque[i] = "\0"
            comptes[terme] = comptes.get(terme, 0) + 1
            occurrences.append((a, b, terme))
    return comptes, occurrences, "".join(masque)


def cle_de(mot):
    """Forme de regroupement d'un mot : minuscules, sans s ni x final."""
    return re.sub(r"(?<=.{4})[sx]$", "", mot.lower())


def lire_mots_courants(chemin):
    """Mots relus et juges sans regle metier (un par ligne, # pour commenter)."""
    if not chemin.exists():
        return set()
    mots = set()
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        ligne = ligne.split("#")[0]
        mots.update(cle_de(m) for m in ligne.split())
    return mots


def mots_hors_glossaire(restes, courants, seuil=4):
    """Mots et groupes de deux mots presents dans au moins << seuil >> scenarios."""
    presence, formes = {}, {}
    for numero, reste in restes.items():
        vus = set()
        for segment in reste.split("\0"):
            mots = re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", segment.lower())
            cles = []
            for mot in mots:
                cle = cle_de(mot)
                if len(mot) < 4 or mot in MOTS_VIDES or cle in courants:
                    cles.append(None)
                    continue
                formes.setdefault(cle, {}).setdefault(mot, 0)
                formes[cle][mot] += 1
                cles.append(cle)
            for i, cle in enumerate(cles):
                if cle is None:
                    continue
                vus.add(cle)
                if i + 1 < len(cles) and cles[i + 1] is not None:
                    vus.add(cle + " " + cles[i + 1])
        for cle in vus:
            presence.setdefault(cle, set()).add(numero)
    lignes = []
    for cle, numeros in presence.items():
        if len(numeros) < seuil:
            continue
        affichage = " ".join(max(formes[c], key=formes[c].get) if c in formes else c for c in cle.split())
        lignes.append((-len(numeros), affichage, sorted(numeros)))
    return sorted(lignes)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    detail = None
    if "--detail" in sys.argv:
        i = sys.argv.index("--detail")
        if i + 1 >= len(sys.argv):
            sys.exit('--detail attend un terme du glossaire, par exemple : --detail "Page relais"')
        detail = sys.argv[i + 1]
        args = [a for a in args if a != detail]
    langue = args[0] if args else "fr"
    base = RACINE / langue / "analyse"
    termes = lire_glossaire(base / "glossaire.md")
    if not termes:
        sys.exit("Aucun terme lu dans " + str(base / "glossaire.md"))
    formes_triees = sorted(
        ((f, t, motif(f)) for t, formes in termes for f in formes),
        key=lambda x: (-len(x[0]), x[0]),
    )
    scenarios = sorted((base / "scenarios").glob("[0-9]*.md"))
    if not scenarios:
        sys.exit("Aucun scénario dans " + str(base / "scenarios"))

    par_scenario, restes, numeros = {}, {}, []
    for chemin in scenarios:
        numero = chemin.name[:2]
        numeros.append(numero)
        texte = texte_utile(chemin.read_text(encoding="utf-8"))
        comptes, occurrences, reste = compter(texte, formes_triees)
        par_scenario[numero] = comptes
        restes[numero] = reste
        if detail:
            for a, b, terme in sorted(occurrences):
                if terme.lower() == detail.lower():
                    avant = texte[max(0, a - 45):a].replace("\n", " ")
                    apres = texte[b:b + 45].replace("\n", " ")
                    print(f"{numero}  …{avant}[{texte[a:b]}]{apres}…")
    if detail:
        total = sum(c.get(t, 0) for c in par_scenario.values() for t, _ in termes if t.lower() == detail.lower())
        print(f"Total pour « {detail} » : {total}")
        return

    n = len(numeros)
    lignes = [
        "---",
        'titre: "CF Tableau de suivi glossaire × scénarios"',
        "type: controle",
        "genere: true",
        "langue: " + langue,
        "---",
        "# Tableau de suivi glossaire × scénarios",
        "",
        "> [!CAUTION]",
        "> **Fichier généré : ne pas le modifier à la main.** Il est refait par `make suivi` (dossier `docs/`),",
        "> à partir de `glossaire.md` et des fichiers de `scenarios/`. Pour le changer, on corrige le glossaire",
        "> ou un scénario, puis on le régénère. Ce qui en a été tiré est consigné dans [controles.md](controles.md).",
        "",
        f"{len(termes)} termes, {n} scénarios. Ne sont comptés ni l'en-tête des fichiers, ni les titres, ni les blocs de code, ni le code en ligne.",
        "",
        "## Emploi de chaque terme",
        "",
        "| Terme | Occurrences | Scénarios | Lesquels |",
        "| --- | ---: | ---: | --- |",
    ]
    stats = []
    for terme, _ in termes:
        ou = [num for num in numeros if par_scenario[num].get(terme)]
        total = sum(par_scenario[num].get(terme, 0) for num in numeros)
        stats.append((terme, total, ou))
        lignes.append(f"| {terme} | {total} | {len(ou)} | {', '.join(ou) if ou else '—'} |")

    def liste(titre, elements, vide):
        lignes.extend(["", "## " + titre, ""])
        if elements:
            lignes.extend("- " + e for e in elements)
        else:
            lignes.append(vide)

    liste("Termes employés dans aucun scénario",
          [t for t, total, ou in stats if not ou], "Aucun.")
    liste("Termes employés dans un seul scénario",
          [f"{t} (scénario {ou[0]})" for t, total, ou in stats if len(ou) == 1], "Aucun.")
    seuil_haut = 3 * n / 4
    liste("Termes employés dans plus des trois quarts des scénarios",
          [f"{t} ({len(ou)} sur {n})" for t, total, ou in stats if len(ou) > seuil_haut], "Aucun.")

    lignes.extend(["", "## Mots présents dans au moins quatre scénarios et absents du glossaire", "",
                   "Mots de quatre lettres ou plus, et groupes de deux mots, une fois retirés les termes du glossaire",
                   "et les mots outils. Un « s » ou un « x » final est ignoré. Les titres des fichiers ne sont pas lus.", "",
                   "| Mot ou groupe | Scénarios | Lesquels |", "| --- | ---: | --- |"])
    courants = lire_mots_courants(base / "mots-courants.txt")
    manquants = mots_hors_glossaire(restes, courants)
    for moins, affichage, nums in manquants:
        lignes.append(f"| {affichage} | {-moins} | {', '.join(nums)} |")
    if not manquants:
        lignes.append("| (aucun) | | |")
    lignes.extend(["", f"{len(courants)} mots relus et jugés courants sont écartés de cette liste : voir [mots-courants.txt](mots-courants.txt)."])

    lignes.extend(["", "## Matrice", "", "Nombre d'occurrences du terme dans le scénario.", "",
                   "| Terme | " + " | ".join(numeros) + " |",
                   "| --- |" + " ---: |" * n])
    for terme, _ in termes:
        cases = [str(par_scenario[num].get(terme, "")) or "·" for num in numeros]
        lignes.append(f"| {terme} | " + " | ".join(c if c else "·" for c in cases) + " |")

    sortie = base / "suivi.md"
    sortie.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    nulle_part = sum(1 for _, _, ou in stats if not ou)
    print(f"{sortie.relative_to(RACINE)} : {len(termes)} termes, {n} scénarios, {nulle_part} terme(s) employé(s) nulle part, "
          f"{len(manquants)} mot(s) fréquent(s) absent(s) du glossaire.")


if __name__ == "__main__":
    main()
