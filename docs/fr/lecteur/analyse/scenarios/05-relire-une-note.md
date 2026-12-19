---
schema_version: 1
uid: "01MA6YQJ3RY0EZ0KW3N6363G1X"
titre: "Lecteur de notes — Scénario 05 — Relire une note quand la vérification échoue"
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
resume: "Karim rouvre un cours au moment où GitHub limite les demandes."
auteurs:
  - "Codex (agent)"
langue: fr
date_creation: 2026-12-19
date_modification: 2026-12-19
confidentialite: publique
publication: []
rag: false
metadata_verifiees: false
numero: 5
cas_utilisation: 2
acteur_principal: Visiteur
nature: panne
crud:
  Page:
    C: [1, 4, 6]
    U: [2, 3, 4, 5, 6]
  Index:
    R: [2, 3, 4, 5]
    U: [6]
  Note:
    R: [3]
  Liste:
    C: [5, 6]
---
# Relire une note quand la vérification échoue

## Résumé

Karim rouvre un cours au moment où GitHub limite les demandes. Il peut encore lire le cours grâce à l'index gardé par son navigateur. Il découvre ensuite que la liste et le texte peuvent devenir indisponibles séparément.

## Acteurs en jeu

- **Karim**, visiteur, rouvre un cours et revient à la liste.
- Le **lecteur de notes** consulte le cache local du navigateur. Les demandes de numéro de publication et de fichier vont à **GitHub**.

## Prérequis

Le navigateur exécute JavaScript. Une première visite a laissé un index dans le cache local. Les réponses de GitHub sont simulées pour provoquer chaque incident.

## Étapes du scénario

1. Karim rouvre [Apprendre](https://www.logikascium.com/notes.html?note=cours%2FApprendre.md) dans une nouvelle page. GitHub ne donne pas le numéro de publication.
2. Le lecteur de notes retrouve l'index dans le cache local. Un avertissement apparaît sur la page au-dessus du contenu.
3. GitHub fournit encore la note demandée au numéro de l'index conservé. La page affiche le cours sous l'avertissement.
4. Karim recharge la page. Cette fois GitHub confirme le numéro de l'index, mais ne fournit plus la note. Karim lit « Note indisponible » et « Revenir à l'index ».
5. Karim clique sur « Revenir à l'index ». La page présente la liste tirée de l'index. Il y voit toujours « Apprendre ».
6. Plus tard, il recharge la page. GitHub fournit un nouveau numéro de publication et les chemins correspondants. Le lecteur de notes remplace l'index du cache local. La page présente la nouvelle liste.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant K as Karim
    participant L as Lecteur de notes
    participant C as Cache local
    participant G as GitHub
    K->>L: Rouvrir Apprendre
    L->>C: Lire le dernier index
    C-->>L: Index et numéro
    L->>G: Demander le numéro de publication
    G-->>L: Vérification impossible
    L-->>K: Avertissement
    L->>G: Lire Apprendre à ce numéro
    G-->>L: Note
    L-->>K: Cours sous l'avertissement
    K->>L: Recharger la page
    L->>G: Vérifier puis lire
    G-->>L: Numéro confirmé, fichier indisponible
    L-->>K: Note indisponible
    K->>L: Revenir à l'index
    L-->>K: Liste
    K->>L: Recharger plus tard
    L->>G: Vérifier et redemander les chemins
    G-->>L: Nouvelle publication
    L->>C: Remplacer l'index
    L-->>K: Nouvelle liste
```

À l'étape 4, la lecture de la note échoue. La matrice ne lui attribue donc aucune lecture réussie à cette étape. Sans cache et sans réponse exploitable pour les chemins, c'est « Index indisponible » qui s'affiche.

Ce scénario relève du cas d'utilisation « Rouvrir une adresse ».

[QQOQCP 05](../qqoqcp/05.md) · [Croquis](../croquis/README.md) · [Retour aux scénarios](../analyse.md#scénarios)
