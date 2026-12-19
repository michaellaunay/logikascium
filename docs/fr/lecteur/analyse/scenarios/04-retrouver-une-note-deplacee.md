---
schema_version: 1
uid: "01MA6YQJ3QYYDZE4H5NR46SGAR"
titre: "Lecteur de notes — Scénario 04 — Retrouver une note déplacée"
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
resume: "Sarah a conservé l'adresse d'une présentation de Kunereti."
auteurs:
  - "Codex (agent)"
langue: fr
date_creation: 2026-12-19
date_modification: 2026-12-19
confidentialite: publique
publication: []
rag: false
metadata_verifiees: false
numero: 4
cas_utilisation: 2
acteur_principal: Visiteur
nature: variante
crud:
  Page:
    C: [1]
    U: [2, 5, 6]
    R: [3, 4]
  Index:
    R: [2, 5, 6]
  Note:
    R: [2, 5]
  Dessin:
    R: [5]
  Liste:
    C: [6]
---
# Retrouver une note déplacée

## Résumé

Sarah a conservé l'adresse d'une présentation de Kunereti. Le dossier du projet a changé de place. Sarah lit pourtant le texte et ses croquis, puis ouvre le dossier actuel.

## Acteurs en jeu

- **Sarah**, visiteuse, reprend un ancien marque-page.
- Le **lecteur de notes** cherche le fichier. **GitHub** donne la présentation et les dessins.

## Prérequis

Le navigateur exécute JavaScript. L'index de la publication est en cache. Un seul fichier se nomme `présentation_kunereti.md`. Il se trouve dans `projets/Kunereti`.

## Étapes du scénario

1. Sarah ouvre [son ancienne adresse](https://www.logikascium.com/notes.html?file=kunereti%2Fpr%C3%A9sentation_kunereti). La page indique « Chargement… ».
2. Le lecteur de notes ne trouve plus le chemin dans l'index. Il retrouve la note par son nom. La page affiche « Notes › projets › Kunereti › présentation_kunereti ».
3. Sarah compare le fil d'Ariane de la page avec la barre d'adresse. Le premier indique « projets ». La seconde conserve l'ancienne adresse.
4. Elle lit la fiche de la page. L'onglet porte le titre « Kunereti, l'innovation participative répartie ». Le texte commence par un titre et l'encadré « Texte d'anticipation ».
5. Le lecteur de notes retrouve dans l'index les dessins cités par la note. Les quatorze dessins apparaissent dans le texte de la page.
6. Sarah clique sur « Kunereti » dans le fil d'Ariane. Le lecteur de notes utilise l'index pour présenter sur la page la liste du dossier actuel.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant S as Sarah
    participant L as Lecteur de notes
    participant G as GitHub
    S->>L: Ouvrir le marque-page
    L->>L: Chercher le chemin puis le nom
    L->>G: Lire la présentation dans projets/Kunereti
    G-->>L: Note
    L-->>S: Chemin actuel, fiche et texte
    loop Pour chaque dessin cité
        L->>G: Lire le dessin
        G-->>L: Dessin
        L-->>S: Croquis dans la page
    end
    S->>L: Suivre Kunereti
    L-->>S: Liste du dossier actuel
```

Ce rattrapage s'applique à l'adresse que Sarah ouvre. Un lien écrit avec un ancien chemin à l'intérieur d'une note suit une règle différente.

Ce scénario relève du cas d'utilisation « Rouvrir une adresse ».

[QQOQCP 04](../qqoqcp/04.md) · [Croquis](../croquis/README.md) · [Retour aux scénarios](../analyse.md#scénarios)
