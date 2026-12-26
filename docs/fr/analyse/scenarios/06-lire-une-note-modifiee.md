---
titre: "CF Scénario 06 : Lire une note modifiée depuis sa copie"
type: scenario
numero: 6
cas_utilisation: 3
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
    R: [2, 3, 4]
  Note publique:
    R: [3, 4]
  Diagramme:
    R: [4]
---
# **Lire une note modifiée depuis sa copie**
## Résumé
Michaël a corrigé le cours « Docker » le 14 décembre, mais la mise à jour des copies a échoué ce jour-là. Le 15, Karim rouvre la page : la copie froide date du 1er décembre. La vérification montre que l'original a changé ; la page fait le remplacement. Karim lit la note à jour, à la même adresse, sans perdre l'endroit où il en était.

## Acteurs en jeu
- **Karim** : le visiteur.
- **Hébergeur** : sert la copie froide du 1er décembre.
- **Lecteur de notes** : fait la vérification, puis le remplacement.
- **GitHub** : donne l'original.

## Prérequis
- Le 14 décembre 2026, Michaël a corrigé le cours « Docker » et l'a publié. La mise à jour des copies a échoué (scénario 13) : la copie froide est toujours celle du 1er décembre.

## Étapes du scénario
1. Le 15 décembre, Karim ouvre son marque-page, `/note/fr/cours/docker.html`.
2. L'hébergeur lui sert la copie froide. Karim voit le bandeau de copie (« **Copie du 1er décembre 2026.** … ») et va à la partie sur les réseaux, qu'il commence à lire.
3. Le lecteur de notes fait la vérification : l'empreinte de la note dans le dépôt public n'est plus celle que la copie froide a retenue.
4. Il lit le texte de l'original sur GitHub et prépare la note à jour à part, sans rien changer encore à l'écran : il la met en forme, met son code en couleurs et trace ses diagrammes. Pendant ce temps, Karim lit toujours la copie froide.
5. Tout est calculé : il fait le remplacement, d'un coup. La note à jour prend la place du texte de la copie froide. La page reste sur la partie que Karim lisait, repérée par son titre et, quand ce titre se répète, par son rang.
6. Le bandeau change de texte : « Source de cette note sur github.com : `https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Docker.md`, créée le 27 janvier 2023 et mise à jour le 14 décembre 2026. » Il ne parle plus de la copie froide.
7. La fiche de la note indique maintenant « modifiée le 14 décembre 2026 ».
8. Karim poursuit sa lecture. L'adresse de la page n'a pas changé.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant K as Karim
    participant H as Hébergeur
    participant L as Lecteur de notes
    participant G as GitHub
    K->>H: Ouvre /note/fr/cours/docker.html
    H-->>K: Copie froide du 1er décembre
    L->>G: Liste des fichiers et de leurs empreintes
    G-->>L: L'empreinte de la note a changé
    L->>G: Lit le texte de l'original
    G-->>L: Texte du 14 décembre
    L->>L: Met la note en forme, colore le code, trace les diagrammes
    L-->>K: Remplacement, à l'endroit où il lisait
    L-->>K: Bandeau « Source de cette note sur github.com », ses deux dates
```

C'est la réponse Q3 : la note à jour, d'office. Le remplacement ne se fait qu'une fois la note prête, pour que Karim ne voie jamais une page vide. Depuis le 25 décembre 2026, une note prête a son code en couleurs et ses diagrammes tracés : l'auteur veut que la copie reste affichée tant que la mise en forme de la note du dépôt public « n'est pas entièrement calculée » (réponse Q36). L'attente est bornée à huit secondes ; passé ce délai, la page fait le remplacement, et les diagrammes qui restent sont tracés ensuite (hypothèse H143). La page ne propose pas de revenir à la copie froide (hypothèse H19). Le texte du bandeau est celui que l'auteur a donné le 22 décembre 2026 (réponse Q10) : l'adresse de l'original, écrite en entier, puis la date de création et la date de modification que porte son en-tête (hypothèse H130). Jusque-là, le bandeau rappelait la date de copie. Une copie change aussi quand ce qu'elle inclut a changé, ou quand un de ses liens ne mène plus au même endroit : la vérification porte sur tout cela.

Cas d'utilisation : « Lire la note à jour ». Retour à l'analyse : [analyse.md](../analyse.md).
