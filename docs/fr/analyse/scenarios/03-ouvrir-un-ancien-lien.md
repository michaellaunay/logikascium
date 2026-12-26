---
titre: "CF Scénario 03 : Ouvrir un ancien lien vers le lecteur de notes"
type: scenario
numero: 3
cas_utilisation: 1
acteur_principal: "Visiteur"
nature: "panne"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
crud:
  Sommaire:
    R: [4]
  Copie froide:
    R: [5, 7]
  Registre des copies:
    R: [6]
---
# **Ouvrir un ancien lien vers le lecteur de notes**
## Résumé
Avant les copies froides, on partageait une note par l'adresse du lecteur de notes. Ces liens circulent encore. Inès en ouvre un sans JavaScript : le lecteur de notes ne peut rien afficher, ni même savoir quelle note était demandée. Il le dit, et lui montre le chemin des sommaires. Le lendemain, sur un poste où JavaScript fonctionne, le même lien la conduit à la copie froide.

## Acteurs en jeu
- **Inès** : la visiteuse.
- **Hébergeur** : sert le lecteur de notes et les copies.
- **Lecteur de notes** : ne s'exécute qu'à la seconde visite.

## Prérequis
- Un message de forum de novembre 2026 cite l'adresse `https://www.logikascium.com/notes.html?note=cours/Docker.md`.
- La mise à jour des copies du 6 décembre 2026 a réussi (scénario 12).

## Étapes du scénario
1. Inès clique sur le lien du message. Son navigateur n'exécute pas JavaScript.
2. L'hébergeur lui sert la page du lecteur de notes. Rien ne s'y exécute : la note demandée n'est pas affichée.
3. Elle lit, à la place : « Cette page a besoin de JavaScript pour afficher une note. Les cours et les projets se lisent sans JavaScript : **sommaire des cours**, **sommaire des projets**. Les autres notes se lisent sur GitHub. » Le même texte suit en anglais.
4. Elle clique sur « sommaire des cours ». L'hébergeur lui sert le sommaire.
5. Elle y retrouve « Docker » et ouvre sa copie froide (la suite est celle du scénario 1).
6. Le lendemain, à la bibliothèque, elle rouvre le lien du message sur un poste où JavaScript fonctionne. Le lecteur de notes consulte le registre des copies, que le site sert : la note demandée a une copie froide. Il n'a rien eu à demander à GitHub.
7. Il la conduit d'office à l'adresse de cette copie, `/note/fr/cours/docker.html`. L'ancien lien n'apparaît plus dans la barre d'adresse. Si le lien avait visé une partie du cours, elle serait arrivée à cette partie.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant I as Inès
    participant H as Hébergeur
    participant L as Lecteur de notes
    I->>H: Ouvre notes.html?note=cours/Docker.md sans JavaScript
    H-->>I: Page du lecteur de notes, rien ne s'exécute
    Note over I: Elle lit le message et ses deux liens
    I->>H: Clique sur « sommaire des cours »
    H-->>I: Sommaire, puis copie froide de « Docker »
    I->>H: Rouvre le lien, avec JavaScript
    H-->>L: Page du lecteur de notes
    L->>H: Demande le registre des copies
    H-->>L: La note a une copie froide
    L-->>I: Conduit à /note/fr/cours/docker.html
```

C'est un scénario d'échec : sans JavaScript, la page ne peut pas lire sa propre adresse, donc pas deviner la note voulue. Le mieux qu'elle puisse faire est de ne pas laisser Inès dans une impasse. Avec JavaScript, un même cours n'a plus qu'une adresse (hypothèse H28, acceptée par la réponse Q13), et l'ancien lien y conduit même quand GitHub ne répond pas (hypothèse H103). Le lecteur de notes n'affiche plus une note du périmètre que dans un cas : quand sa copie froide manque, et que la page introuvable, qui a trouvé la note dans le dépôt public, la lui confie (hypothèse H128, acceptée dans sa règle par la réponse Q36 ; scénario 23).

Cas d'utilisation : « Lire une note sans JavaScript ». Retour à l'analyse : [analyse.md](../analyse.md).
