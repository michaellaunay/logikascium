---
schema_version: 1
uid: "01MA6YQJ3PWF1BN49KEFN65E57"
titre: "Lecteur de notes — Scénario 03 — Ouvrir un cours depuis la carte"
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
resume: "Sarah ouvre la carte des cours pour choisir un sujet."
auteurs:
  - "Codex (agent)"
langue: fr
date_creation: 2026-12-19
date_modification: 2026-12-19
confidentialite: publique
publication: []
rag: false
metadata_verifiees: false
numero: 3
cas_utilisation: 1
acteur_principal: Visiteur
nature: nominal
crud:
  Page:
    C: [1]
    U: [2, 3, 4]
  Index:
    R: [1, 4]
  Dessin:
    R: [1, 2, 3, 4]
  Note:
    R: [4]
---
# Ouvrir un cours depuis la carte

## Résumé

Sarah ouvre la carte des cours pour choisir un sujet. À l'échelle de la page, les libellés de la carte sont trop petits. Elle agrandit la carte et passe au cours.

## Acteurs en jeu

- **Sarah**, visiteuse, parcourt le dessin.
- Le **lecteur de notes** trace la carte et reconnaît les liens. **GitHub** fournit les fichiers.

## Prérequis

Le navigateur exécute JavaScript. L'index est à jour. La fenêtre mesure 1 280 × 940 pixels. Le dessin ne tient pas dans la page à une taille lisible.

## Étapes du scénario

1. Sarah ouvre la [carte des cours](https://www.logikascium.com/notes.html?note=cours%2F_INDEX_cours.excalidraw.md). La page indique « Notes › cours › _INDEX_cours ». Le lecteur de notes a retrouvé le dessin dans l'index.
2. La page montre le dessin dans un panneau avec les commandes « − », « + », « Largeur » et « 100 % ».
3. Sarah clique sur « 100 % ». La page montre le dessin à sa taille réelle. Elle fait défiler le panneau jusqu'au cadre « Apprendre ».
4. Elle clique dans le cadre du dessin, à côté du texte. Le lecteur de notes retrouve la note « Apprendre » dans l'index. La page affiche le fil d'Ariane, la fiche et le cours.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant S as Sarah
    participant L as Lecteur de notes
    participant G as GitHub
    S->>L: Ouvrir la carte
    L->>G: Lire le dessin
    G-->>L: Formes, textes et liens
    L-->>S: Panneau et commandes de zoom
    S->>L: Afficher à taille réelle
    L-->>S: Dessin agrandi
    S->>L: Choisir le cadre Apprendre
    L->>G: Lire Apprendre
    G-->>L: Note
    L-->>S: Cours
```

Dans cette carte, le rectangle et le texte « Apprendre » sont deux éléments superposés. Le lien est porté par le rectangle. Un clic au milieu du texte peut rester sans effet.

Ce scénario relève du cas d'utilisation « Parcourir les notes ».

[QQOQCP 03](../qqoqcp/03.md) · [Croquis](../croquis/README.md) · [Retour aux scénarios](../analyse.md#scénarios)
