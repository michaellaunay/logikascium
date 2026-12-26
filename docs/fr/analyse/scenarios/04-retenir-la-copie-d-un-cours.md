---
titre: "CF Scénario 04 : Retenir la copie d'un cours"
type: scenario
numero: 4
cas_utilisation: 2
acteur_principal: "Robot"
nature: "acteur automatique"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
crud:
  Consignes aux robots:
    R: [1]
  Plan du site:
    R: [2, 9]
  Copie froide:
    R: [3, 4, 5, 6, 7]
---
# **Retenir la copie d'un cours**
## Résumé
Le robot d'un moteur de recherche visite le site sans exécuter JavaScript. Il lit les consignes aux robots, le plan du site, puis la copie froide du cours « SEO ». Il y trouve un texte complet, une adresse de référence, et de quoi situer la page par rapport à son original. Le moteur de recherche retient la page et la propose sous le titre de la note.

## Acteurs en jeu
- **Robot** : visite les pages ; n'exécute pas JavaScript.
- **Hébergeur** : sert les pages et les deux fichiers destinés aux robots.
- **Moteur de recherche** : retient la page, puis la propose.

## Prérequis
- La mise à jour des copies du 6 décembre 2026 a réussi (scénario 12).
- Le cours « SEO » n'a pas changé depuis la mise en service du 1er décembre (scénario 19) : sa copie froide date de ce jour-là. Il n'a pas de traduction.

## Étapes du scénario
1. Le robot lit les consignes aux robots du site. Rien ne lui est interdit ; il y trouve l'adresse du plan du site.
2. Il lit le plan du site : la page d'accueil, les sommaires et une adresse par copie de note. Chaque copie y porte le jour du dernier changement de sa note. Les copies de dessins n'y figurent pas.
3. Il visite l'adresse `/note/fr/cours/seo.html`. L'hébergeur lui sert la copie froide.
4. Il lit ce que la page déclare d'elle-même : son titre, « SEO », suivi du nom du site ; sa description, qui est le résumé de la note ; sa langue, le français ; son adresse de référence, qui est l'adresse qu'il vient de visiter. Elle ne déclare pas d'autre langue.
5. Il lit la déclaration destinée aux moteurs de recherche : la page est un article de Michaël Launay, modifié le 29 août 2026, sous licence CC BY-SA 4.0 ; elle est tirée d'un original dont l'adresse sur GitHub est donnée ; cette déclaration a été écrite le 1er décembre 2026, jour de la copie.
6. Il lit le texte de la page : d'abord le bandeau de copie, marqué pour ne pas servir d'extrait, qui dit le jour de la copie et l'adresse de la source de la note, puis le cours en entier.
7. Il relève les liens de la page : ceux qui mènent à d'autres copies froides, qu'il visitera à leur tour, et celui qui mène à l'original.
8. Le moteur de recherche retient la page. À une recherche sur les mots du cours, il propose l'adresse `/note/fr/cours/seo.html`, sous le titre « SEO », avec un extrait tiré du résumé ou du texte de la note.
9. Quelques jours plus tard, le robot relit le plan du site : le cours « SEO » y porte toujours le 29 août 2026. Il n'a pas de raison de relire sa copie tout de suite.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant R as Robot
    participant H as Hébergeur
    participant M as Moteur de recherche
    R->>H: Lit les consignes aux robots
    H-->>R: Tout est permis, adresse du plan du site
    R->>H: Lit le plan du site
    H-->>R: Une adresse par copie, avec le jour où sa note a changé
    R->>H: Visite /note/fr/cours/seo.html
    H-->>R: Copie froide complète, sans JavaScript
    R->>R: Lit titre, description, adresse de référence, déclaration
    R->>R: Lit le bandeau de copie puis le cours
    R->>M: Remet la page et ses liens
    M->>M: Retient la page sous le titre « SEO »
```

Deux choses ne dépendent pas du site. Le moteur de recherche décide seul de retenir la page et de l'extrait qu'il montre ; le marquage du bandeau est une demande, que Google et Bing disent suivre. Et la note existe aussi sur GitHub, où un robot peut la lire : c'est le moteur qui choisit laquelle des deux adresses il propose. La page fait ce qui est en son pouvoir : elle dit d'où elle vient. Depuis le 26 décembre 2026, son bandeau l'écrit en toutes lettres, dans les mots de l'auteur, et l'adresse de la source y est un lien (réponses Q39 et Q41, hypothèses H145 et H146). Ce que le moteur a retenu se constate après coup : c'est le scénario 20. Ce scénario suppose un robot qui n'exécute pas JavaScript ; celui qui l'exécute voit ce que voit Karim au scénario 5 (hypothèse H74). Le jour que donne le plan du site est celui de la note, pas celui de la copie : une copie refaite parce que la présentation a changé ne fait pas croire au robot que le cours a changé (hypothèse H105).

Cas d'utilisation : « Faire retenir une note par un moteur de recherche ». Retour à l'analyse : [analyse.md](../analyse.md).
