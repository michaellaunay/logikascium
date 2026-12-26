---
titre: "CF Scénario 02 : Lire une note illustrée sans JavaScript"
type: scenario
numero: 2
cas_utilisation: 1
acteur_principal: "Visiteur"
nature: "nominal"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
crud:
  Copie froide:
    R: [1, 2, 3, 4, 6, 7]
  Dessin:
    R: [2, 5, 7]
  Diagramme:
    R: [3]
  Lien mort:
    R: [6]
---
# **Lire une note illustrée sans JavaScript**
## Résumé
Une note n'est pas faite que de texte. Inès, toujours sans JavaScript, ouvre quatre copies froides qui montrent ce que devient le reste : des dessins tracés à l'avance, un diagramme donné sous forme de texte, un dessin trop lourd pour la page, un lien mort, et un dessin qui a sa propre copie.

## Acteurs en jeu
- **Inès** : la visiteuse. Son navigateur n'exécute pas JavaScript.
- **Hébergeur** : sert les pages et les dessins.

## Prérequis
- La mise à jour des copies du 6 décembre 2026 a réussi (scénario 12).
- La note « Kunereti, l'innovation participative répartie » inclut quatorze dessins et contient un diagramme.
- Le cours « Informatique » donne un lien vers un dessin qui pèse 4,1 Mo une fois tracé.
- Le cours « Parsing Expression Grammars (PEG) » cite une note « Tests », qui n'est pas publique.
- La carte des cours est un dessin qui porte un en-tête de note : elle a sa copie froide.

## Étapes du scénario
1. Inès ouvre la copie froide de la note « Kunereti, l'innovation participative répartie », à l'adresse `/note/fr/projets/kunereti/presentation-kunereti.html`. Elle lit le bandeau de copie, puis le texte.
2. À l'endroit du premier croquis d'écran, elle voit le dessin, tracé dans la page. Les treize autres dessins sont à leur place, plus bas. Chaque dessin est aussi un lien : elle clique sur le premier et arrive sur la copie froide de ce dessin, où il occupe toute la largeur de la page.
3. À l'endroit du diagramme, elle lit la mention « **Diagramme** : son tracé demande JavaScript. En voici le texte. », suivie du texte du diagramme dans un bloc de code.
4. Elle ouvre la copie froide du cours « Informatique » et y trouve le lien « CoursInformatique », suivi de la mention « dessin, 4,1 Mo ».
5. Elle clique sur ce lien. L'hébergeur lui sert le dessin, seul, à sa taille réelle : la page défile. Trop lourd pour être tracé dans une copie froide, il a été tracé dans un fichier à part.
6. Elle ouvre la copie froide du cours « Parsing Expression Grammars (PEG) ». À la fin du texte, le mot « Tests » est en grisé ; quand elle laisse le pointeur dessus, elle lit « note non publiée ». Ce lien mort ne se clique pas.
7. Elle ouvre enfin la copie froide de la note d'index des cours et y clique sur « Vue graphique ». Elle arrive sur la copie froide de la carte des cours, à l'adresse `/note/fr/cours/index-cours-excalidraw.html` : un bandeau de copie, le titre « Carte cours », puis le dessin, tracé dans la page.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant I as Inès
    participant H as Hébergeur
    I->>H: Ouvre la note de présentation de Kunereti
    H-->>I: Copie froide, quatorze dessins tracés
    Note over I: Le diagramme se lit en texte, sous sa mention
    I->>H: Ouvre le cours « Informatique »
    H-->>I: Copie froide, lien vers un dessin de 4,1 Mo
    I->>H: Clique sur le lien du dessin
    H-->>I: Le dessin, seul, tracé à l'avance
    I->>H: Ouvre « Parsing Expression Grammars (PEG) »
    H-->>I: Copie froide, « Tests » en grisé
    I->>H: Ouvre la carte des cours
    H-->>I: Copie froide d'un dessin, tracé dans la page
```

Le texte d'un diagramme n'est pas son dessin : c'est ce que le scénario concède, et que l'auteur a accepté le 22 décembre 2026 (réponse Q8, hypothèse H04). Les deux dossiers comptent 972 diagrammes, dont 722 dans trois cours. Un dessin, lui, est tracé avant d'arriver sur le site, et le navigateur l'affiche sans JavaScript. La réponse Q8 citait aussi les dessins, et la question a été posée. Le 26 décembre 2026, l'auteur a tranché : un navigateur sait montrer le SVG, la forme sous laquelle un dessin est tracé, et rien ne doit l'en empêcher (réponse Q38, hypothèse H133). Ce qu'il perd sans JavaScript, c'est le panneau d'agrandissement du lecteur de notes : Inès agrandit avec son navigateur (hypothèse H76). La copie d'un dessin ne déclare que ce que son dessin porte : sans résumé ni date dans son en-tête, elle n'en invente pas (hypothèse H101). Un lien vers une image, enfin, mène à cette image, que le site sert (hypothèse H100).

Cas d'utilisation : « Lire une note sans JavaScript ». Retour à l'analyse : [analyse.md](../analyse.md).
