---
schema_version: 1
uid: "01MA6YQJ3NQRT5RTN0C4YEW4B4"
titre: "Lecteur de notes — Scénario 02 — Lire un chapitre composé de plusieurs notes"
type: scenario
statut: brouillon
para: projet
domaines:
  - communication
themes:
  - informatique
  - markdown
  - obsidian
  - analyse
  - scenarios
resume: "Karim lit le premier chapitre du livre GNU Linux."
auteurs:
  - "Codex (agent)"
langue: fr
date_creation: 2026-12-19
date_modification: 2026-12-19
confidentialite: publique
publication: []
rag: false
metadata_verifiees: false
numero: 2
cas_utilisation: 1
acteur_principal: Visiteur
nature: nominal
crud:
  Page:
    C: [1]
    U: [2, 6]
    R: [5]
  Index:
    R: [1, 3, 4]
  Liste:
    C: [1]
    R: [2]
  Note:
    R: [2, 3, 4, 6]
  Inclusion:
    C: [3, 4]
    R: [5, 6]
---
# Lire un chapitre composé de plusieurs notes

## Résumé

Karim lit le premier chapitre du livre GNU Linux. Le chapitre donne un extrait, puis le texte entier d'un autre cours. Karim remonte de l'extrait au passage d'origine.

## Acteurs en jeu

- **Karim**, visiteur, lit et suit les liens.
- Le **lecteur de notes** assemble le chapitre avec les fichiers que lui donne **GitHub**.

## Prérequis

Le navigateur exécute JavaScript. L'index de la publication est déjà dans le cache local. Le dossier « Livres de cours › GNU Linux » et les deux cours cités sont publics.

## Étapes du scénario

1. Karim ouvre le [livre GNU Linux](https://www.logikascium.com/notes.html?dossier=Livres%20de%20cours%2FGNU%20Linux). La page présente la liste tirée de l'index. « GNU Linux — Sommaire » vient en tête.
2. Dans la liste, il choisit « GNU Linux — 01 — D'Unix à Linux ». Le lecteur de notes ouvre la note. La page affiche la fiche et le début du chapitre.
3. Le lecteur de notes retrouve « GNULinux » dans l'index. La première inclusion montre « ↪ GNULinux › Histoire », le titre de la partie et la ligne « Voir Historique Linux » de cette note.
4. Le lecteur de notes retrouve « Historique Linux » dans l'index. La seconde inclusion montre « ↪ Historique Linux », puis tout le corps de cette note.
5. Karim compare les deux inclusions. Malgré les nombreux titres du second cours, la page du chapitre ne propose aucun sommaire de ses parties.
6. Il clique sur « ↪ GNULinux › Histoire » dans la première inclusion. La page ouvre la note source « GNULinux » à la partie « Histoire ». L'adresse se termine par `#histoire`.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant K as Karim
    participant L as Lecteur de notes
    participant G as GitHub
    K->>L: Choisir le premier chapitre
    L->>G: Lire le chapitre
    G-->>L: Texte et deux inclusions
    L-->>K: Début du chapitre
    L->>G: Lire GNULinux
    G-->>L: Note entière
    L-->>K: Partie Histoire
    L->>G: Lire Historique Linux
    G-->>L: Note entière
    L-->>K: Corps du second cours
    K->>L: Suivre la première source
    L->>G: Ouvrir GNULinux seul
    G-->>L: Note entière
    L-->>K: Cours à la partie Histoire
```

Le chapitre ne porte lui-même que deux titres de niveau 2. Le lien « Sommaire » de l'encadré du livre renvoie à une autre note. Il reste visible.

Ce scénario relève du cas d'utilisation « Parcourir les notes ».

[QQOQCP 02](../qqoqcp/02.md) · [Croquis](../croquis/README.md) · [Retour aux scénarios](../analyse.md#scénarios)
