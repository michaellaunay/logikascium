---
schema_version: 1
uid: "01MA6YQJ3FT14ZK5PKGGQFYB27"
titre: "Le lecteur de notes Markdown de Logikascium"
type: index
statut: brouillon
para: projet
domaines:
  - communication
themes:
  - informatique
  - markdown
  - obsidian
  - logikascium
  - documentation
resume: "Retrouver un cours, lire un chapitre composé de plusieurs notes et comprendre ce que le navigateur demande à GitHub."
auteurs:
  - "Codex (agent)"
langue: fr
date_creation: 2026-12-19
date_modification: 2026-12-19
confidentialite: publique
publication: []
rag: false
metadata_verifiees: false
---
# Le lecteur de notes Markdown

Ouvrons les [cours](https://www.logikascium.com/notes.html?dossier=cours). Dans « Filtrer les notes… », écrivons `Apprendre`. Il reste une ligne. Ouvrons-la. Le mot *métacognition* figure dans le résumé. Revenons à la liste et cherchons ce mot. Le cours disparaît. Pourquoi ?

**Le filtre cherche dans les noms affichés.** Pour dresser la liste, le lecteur n'a besoin que des chemins des fichiers publiés sur [NotesPubliques](https://github.com/michaellaunay/NotesPubliques). C'est au moment du choix qu'il demande le texte de la note et le met en forme dans le navigateur.

## Lire une note

| Je veux… | Par où commencer |
| --- | --- |
| Retrouver une note | Ouvrir [Notes](https://www.logikascium.com/notes.html), taper une partie du nom de fichier. Effacer le filtre pour retrouver la liste |
| Donner à quelqu'un l'adresse d'un passage | Ouvrir [Apprendre](https://www.logikascium.com/notes.html?note=cours%2FApprendre.md), cliquer sur un titre du « Sommaire » et copier l'adresse avec ce qui suit le `#` |
| Savoir d'où vient le texte d'un chapitre | Dans le [livre GNU Linux](https://www.logikascium.com/notes.html?dossier=Livres%20de%20cours%2FGNU%20Linux), ouvrir le premier chapitre. Le lien précédé de « ↪ » ramène à la note d'origine |
| Parcourir les cours par sujet | Ouvrir la [carte des cours](https://www.logikascium.com/notes.html?note=cours%2F_INDEX_cours.excalidraw.md). Sur un grand dessin, régler le zoom et cliquer dans le cadre du cours |
| Comprendre un lien grisé, une note absente ou un index ancien | Partir du [message à l'écran](fonctionnement.md#quand-la-lecture-échoue) |

Pour remonter depuis le cours, utiliser le fil d'Ariane « Notes › cours › Apprendre ». « cours » ramène à la rubrique. « Notes » ramène à toutes les rubriques.

> [!NOTE]
> **État du lecteur au 19 décembre 2026.** Il faut JavaScript pour afficher une note sur le site. Si le navigateur le désactive, la page renvoie au dépôt public. Les [copies froides](../README.md) décrivent une évolution proposée. Les [mesures de décembre](../etat-des-lieux.md) indiquent sur quel ensemble de notes elle repose.

## Comprendre l'affichage

```mermaid
flowchart LR
    Auteur["Auteur dans Obsidian"] -->|publication| Depot["NotesPubliques"]
    Site["Logikascium"] -->|notes.html et programmes| Navigateur["Navigateur"]
    Depot -->|liste des fichiers| Navigateur
    Depot -->|note demandée et inclusions| Navigateur
    Navigateur -->|mise en forme| Page["Fiche, sommaire et texte"]
```

- **J'écris une note.** [Du Markdown à la page](ecrire-une-note.md) donne un exemple et détaille les propriétés de l'en-tête, les liens, les inclusions, les images, les formules et les dessins.
- **J'entretiens le site.** [Du clic à l'affichage](fonctionnement.md) suit une adresse dans le programme, distingue les caches et situe chaque panne.
- **Je veux vérifier ce qui est décrit.** Les [essais](analyse/controles.md) donnent les manipulations, les observations et les limites de la vérification.

## Lire l'analyse

| Étape | Ce qu'elle permet de vérifier |
| --- | --- |
| [Besoin, acteurs et cas d'utilisation](analyse/analyse.md) | Qui intervient une fois les fichiers publiés |
| [Glossaire métier](analyse/glossaire.md) | Ce que désignent « index », « sommaire », « source » et « note non publiée » |
| [Scénarios](analyse/analyse.md#scénarios) et [tableau de suivi](analyse/suivi.md) | Dans quels scénarios chaque terme du glossaire intervient |
| [Fiches QQOQCP](analyse/qqoqcp/README.md), [objets](analyse/objets.md) et [matrice CRUD](analyse/crud.md) | Ce que le lecteur doit connaître et ce qu'il garde après la fermeture de la page |
| [Croquis des écrans](analyse/croquis/README.md) | Ce que voit le visiteur, y compris quand une demande échoue |

La démarche vient du [meetup du 20 novembre 2026](https://www.logikascium.com/notes.html?dossier=meetup%2F2026-11-20), de MU26 00 à MU26 08. Les fiches reprennent le socle de l'[annexe B du cours Obsidian OSIA](https://www.logikascium.com/notes.html?note=cours%2FObsidian%20OSIA%20Construire%20son%20syst%C3%A8me%20d%27exploitation%20personnel%20augment%C3%A9%20par%20l%27IA.md#annexe-b-appliquer-le-modèle-métier-à-un-coffre-existant). Les [conventions du dossier](analyse/controles.md#conventions-du-dossier) précisent les champs propres à l'analyse.
