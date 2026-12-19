---
schema_version: 1
uid: "01MA6YQJ3SW2B7FQZ13QE6DN1T"
titre: "Lecteur de notes — Scénario 06 — Accéder au texte sans JavaScript"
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
resume: "Inès ouvre l'adresse qu'elle a reçue de Karim."
auteurs:
  - "Codex (agent)"
langue: fr
date_creation: 2026-12-19
date_modification: 2026-12-19
confidentialite: publique
publication: []
rag: false
metadata_verifiees: false
numero: 6
cas_utilisation: 2
acteur_principal: Visiteur
nature: limite
crud:
  Page:
    C: [1]
    R: [2, 3]
---
# Accéder au texte sans JavaScript

## Résumé

Inès ouvre l'adresse qu'elle a reçue de Karim. Son navigateur n'exécute pas JavaScript. Elle découvre où aller chercher le Markdown et ce qu'il lui reste à retrouver elle-même.

## Acteurs en jeu

- **Inès**, visiteuse, dispose de l'adresse d'une partie du cours.
- L'**hébergeur** sert la page. Le **navigateur** montre le lien vers **GitHub**.

## Prérequis

JavaScript est désactivé avant l'ouverture de l'adresse. L'hébergeur est joignable.

## Étapes du scénario

1. Inès ouvre l'adresse de la partie choisie par Karim. Le navigateur crée la page avec le menu « Accueil Prestation Notes Contact » et « Chargement… ».
2. Elle lit sur la page « Ce lecteur a besoin de JavaScript pour aller chercher les notes. » Le texte du cours n'apparaît pas.
3. Elle repère la phrase « Les fichiers Markdown restent lisibles directement sur GitHub. » Le lien de la page mène à l'accueil du dépôt public.
4. Inès relève `cours/Apprendre.md` dans l'adresse de départ. Sur GitHub, elle devra retrouver ce fichier, puis la partie citée par Karim.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant I as Inès
    participant N as Navigateur
    participant H as Hébergeur
    I->>N: Ouvrir l'adresse du passage
    N->>H: Demander la page
    H-->>N: Page avec le lien de secours
    N-->>I: Chargement… et explication
    Note over N: Aucune demande de note à GitHub
    I->>N: Relever la destination du lien
    N-->>I: Accueil de NotesPubliques
```

La consultation sur GitHub commence en dehors du lecteur. L'évolution proposée pour ce même cas figure dans [l'analyse des copies froides](../../../analyse/scenarios/01-lire-un-cours-sans-javascript.md).

Ce scénario relève du cas d'utilisation « Rouvrir une adresse ».

[QQOQCP 06](../qqoqcp/06.md) · [Croquis](../croquis/README.md) · [Retour aux scénarios](../analyse.md#scénarios)
