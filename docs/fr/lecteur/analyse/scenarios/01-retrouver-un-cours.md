---
schema_version: 1
uid: "01MA6YQJ3MSQTC63AV2CNK2QH7"
titre: "Lecteur de notes — Scénario 01 — Retrouver un cours et partager un passage"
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
resume: "Karim cherche un cours qui parle de métacognition."
auteurs:
  - "Codex (agent)"
langue: fr
date_creation: 2026-12-19
date_modification: 2026-12-19
confidentialite: publique
publication: []
rag: false
metadata_verifiees: false
numero: 1
cas_utilisation: 1
acteur_principal: Visiteur
nature: nominal
crud:
  Page:
    C: [1]
    R: [6]
    U: [2, 5, 7, 8]
  Index:
    C: [2]
    R: [5, 8]
  Liste:
    C: [2]
    U: [3, 4]
    R: [6]
  Note:
    R: [5, 8]
---
# Retrouver un cours et partager un passage

## Résumé

Karim cherche un cours qui parle de métacognition. Il se souvient du nom du fichier après un premier essai infructueux. Il veut donner à Inès l'adresse d'une partie précise.

## Acteurs en jeu

- **Karim**, visiteur, choisit le cours.
- Le **navigateur** garde l'index. Le **lecteur de notes** prépare la liste et le cours.
- **GitHub** donne la publication, les chemins puis les textes.

## Prérequis

Le cache local est vide. Le navigateur exécute JavaScript. Le résumé du cours « Apprendre » contient le mot « métacognition ».

## Étapes du scénario

1. Karim ouvre la [rubrique des cours](https://www.logikascium.com/notes.html?dossier=cours). La page indique « Chargement… ».
2. Le lecteur de notes construit l'index et le garde dans le cache local. La page affiche la liste des cours avec le filtre « Filtrer les notes… ».
3. Karim tape `métacognition` dans le filtre. La liste ne montre plus la rubrique.
4. Il remplace ce mot par `APPRENDRE`. La liste montre « Apprendre » seul. Le nombre inscrit à côté de « Cours » reste le même.
5. Il clique sur « Apprendre ». À l'aide de l'index, le lecteur de notes ouvre la note. La page montre le fil d'Ariane « Notes › cours › Apprendre », la fiche, le sommaire et le texte.
6. Karim lit « métacognition » dans le résumé de la fiche. En bas de la fiche, « Source » renvoie à la vidéo « Mieux Apprendre & étudier ». Le filtre de la liste ne cherchait dans aucun de ces textes de la page.
7. Il choisit « 2.1 La difficulté n'est pas automatiquement utile » dans le sommaire. L'adresse de la page se termine désormais par le nom de la partie après le signe `#`. Il copie cette adresse.
8. Il suit le lien « Obsidian » dans le texte. Le lecteur de notes utilise le même index. La page montre la note « Obsidian ».

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant K as Karim
    participant L as Lecteur de notes
    participant G as GitHub
    K->>L: Ouvrir les cours
    L->>G: Demander la publication puis les chemins
    G-->>L: Numéro et chemins
    L-->>K: Liste et filtre
    K->>L: Chercher métacognition puis APPRENDRE
    L-->>K: Aucun cours puis Apprendre
    K->>L: Ouvrir Apprendre
    L->>G: Lire Apprendre
    G-->>L: Note
    L-->>K: Fiche, sommaire et texte
    K->>L: Choisir une partie
    L-->>K: Adresse du passage
    K->>L: Suivre Obsidian
    L->>G: Lire Obsidian
    G-->>L: Note
    L-->>K: Autre cours
```

Ce scénario relève du cas d'utilisation « Parcourir les notes ».

[QQOQCP 01](../qqoqcp/01.md) · [Croquis](../croquis/README.md) · [Retour aux scénarios](../analyse.md#scénarios)
