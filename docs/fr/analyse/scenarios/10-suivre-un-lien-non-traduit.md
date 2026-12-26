---
titre: "CF Scénario 10 : Suivre un lien vers une note non traduite"
type: scenario
numero: 10
cas_utilisation: 4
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
    R: [1, 2]
  Page introuvable:
    R: [6]
  Sommaire:
    R: [3, 4]
  Page d'accueil:
    R: [5]
---
# **Suivre un lien vers une note non traduite**
## Résumé
Il y a plus de notes en français qu'en anglais, et c'est assumé. Dans la copie froide anglaise du cours « Docker », un lien mène à un cours qui n'a pas de traduction : il est signalé, et conduit à la copie française. Le sommaire anglais, lui, ne liste que ce qui est traduit, et dit combien il en manque.

## Acteurs en jeu
- **Sarah** : la visiteuse.
- **Hébergeur** : sert les pages.
- **GitHub** : dit à la page introuvable quels fichiers porte le dépôt public.

## Prérequis
- Le cours « Docker » a une traduction (scénario 18) ; le cours « Les namespaces Linux » n'en a pas.
- La langue d'affichage de Sarah est l'anglais.

## Étapes du scénario
1. Dans la copie froide anglaise du cours « Docker », Sarah lit un lien « Les namespaces Linux », suivi de la mention « (in French) ».
2. Elle clique. Elle arrive sur la copie froide française du cours, à l'adresse `/note/fr/cours/les-namespaces-linux.html`. La page est en français, bandeau de copie compris ; elle ne propose pas de lien « English », puisqu'il n'y a pas de copie anglaise.
3. Elle revient en arrière, puis ouvre le sommaire anglais des cours. Seul « Docker » y figure, sous la phrase « 1 of 91 courses is available in English. »
4. Elle clique sur le lien qui suit cette phrase, « See all courses, in French ». L'hébergeur lui sert le sommaire français des cours.
5. Elle retourne à la page d'accueil, toujours affichée en anglais. Le lien vers le cours sur OSIA, qui n'a pas de traduction, y porte la mention « (in French) » et vise la copie froide française.
6. Elle tape elle-même l'adresse `/note/en/cours/les-namespaces-linux.html`. Cette copie n'existe pas : l'hébergeur lui sert la page introuvable. JavaScript fonctionne sur son poste : la page cherche d'abord, dans le dépôt public, une traduction de ce cours. Il n'y en a pas. La page garde alors son texte : elle est écrite dans les deux langues et donne les liens vers les sommaires.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant S as Sarah
    participant H as Hébergeur
    participant P as Page introuvable
    participant G as GitHub
    S->>H: Clique sur « Les namespaces Linux (in French) »
    H-->>S: Copie froide française
    S->>H: Ouvre le sommaire anglais des cours
    H-->>S: 1 of 91, une seule ligne
    S->>H: Clique sur « See all courses, in French »
    H-->>S: Sommaire français
    S->>H: Tape une adresse anglaise qui n'existe pas
    H-->>S: Page introuvable
    P->>G: Demande la liste des fichiers du dépôt public
    G-->>P: Aucune traduction de ce cours
    P-->>S: Garde son texte, et ses liens vers les sommaires
```

C'est la réponse Q5 : pas de traduction, pas de page anglaise. On ne fabrique pas de page anglaise à moitié française, et l'on ne cache pas non plus que la note existe : le lien y mène, en prévenant. La page française, elle, ne dit rien en anglais : Sarah n'a que le bouton de retour de son navigateur (hypothèse H88). La première copie froide anglaise n'existera que le jour où une traduction d'un cours ou d'un projet sera publiée : au 6 décembre 2026, il n'y en a aucune. La recherche de l'étape 6 vient de la réponse Q9 : une adresse bâtie comme celle d'une copie ne reste sans suite que si aucune note publique n'y répond (hypothèse H128). Si une traduction de ce cours avait été publiée sans avoir encore sa copie, la page aurait conduit Sarah au lecteur de notes, qui la lui aurait affichée : c'est le scénario 23, en français.

Cas d'utilisation : « Lire en anglais ». Retour à l'analyse : [analyse.md](../analyse.md).
