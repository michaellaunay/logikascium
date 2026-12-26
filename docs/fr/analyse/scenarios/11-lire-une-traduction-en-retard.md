---
titre: "CF Scénario 11 : Lire une traduction en retard sur sa note source"
type: scenario
numero: 11
cas_utilisation: 4
acteur_principal: "Visiteur"
nature: "contestation"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
crud:
  Copie froide:
    R: [1, 2, 5, 6, 8]
    U: [7]
  Traduction:
    R: [3, 6]
    U: [7]
  Note publique:
    R: [7]
---
# **Lire une traduction en retard sur sa note source**
## Résumé
Michaël a corrigé le cours « Docker » et l'a publié sans attendre que la traduction soit refaite. La copie froide anglaise est donc à jour par rapport à son original, la traduction publiée, mais cette traduction est en retard sur sa note source. L'avis de traduction le dit. Sarah doute d'une phrase et va la relire dans la note française.

## Acteurs en jeu
- **Sarah** : la visiteuse.
- **Hébergeur** : sert les pages.
- **Lecteur de notes** : fait la vérification.
- **GitHub** : dit où en est le dépôt public.
- **Traducteur automatique** : refait la traduction, à la fin.

## Prérequis
- La traduction du cours « Docker » date du 20 décembre 2026 (scénario 18).
- Le 5 janvier 2027, Michaël a corrigé la note française et publié. Ce jour-là, le traducteur automatique n'a pas refait la traduction : son budget était épuisé. La chaîne de publication a publié quand même, comme elle le fait toujours. La mise à jour des copies a réussi.
- Sarah lit le 7 janvier.

## Étapes du scénario
1. Sarah ouvre l'adresse `/note/en/cours/docker.html`. L'hébergeur lui sert la copie froide anglaise, refaite le 5 janvier.
2. Elle lit le bandeau de copie : « **Copy made on 5 January 2027.** … »
3. Elle lit l'avis de traduction, qui a une phrase de plus : « **Machine translation, not reviewed.** The French original is the reference. The French note has changed since this translation was made. »
4. Dans la partie sur les volumes, une phrase lui paraît fausse.
5. Elle clique sur « French original ». Elle arrive en haut de la copie froide française et y retrouve la partie sur les volumes ; le passage y a été corrigé le 5 janvier.
6. Elle revient à la copie anglaise. Le lecteur de notes a fait la vérification, et trouvé la copie identique à la traduction publiée. Le bandeau dit maintenant : « **Copy made on 5 January 2027.** Checked on 7 January 2027 at 10:05 am, it is identical to the source. The source of this note is in my GitHub repository: `https://github.com/michaellaunay/NotesPubliques/blob/master/locale/en/cours/Docker.md`, created on 27 January 2023 and updated on 31 August 2026. » L'avis de traduction, lui, n'a pas changé : la traduction est toujours en retard sur sa note source.
7. Le 9 janvier, Michaël relance la traduction de ses cours. Le traducteur automatique refait la traduction du cours « Docker » à partir de la note source corrigée, et la mise à jour des copies refait la copie anglaise.
8. Sarah rouvre la copie froide anglaise. L'avis de traduction n'a plus que ses deux premières phrases : la traduction n'est plus en retard.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant S as Sarah
    participant H as Hébergeur
    participant L as Lecteur de notes
    participant G as GitHub
    S->>H: Ouvre la copie froide anglaise
    H-->>S: Bandeau de copie, avis de traduction en retard
    Note over S: Une phrase lui paraît fausse
    S->>H: Clique sur « French original »
    H-->>S: Copie froide française, passage corrigé
    S->>H: Revient à la copie anglaise
    L->>G: Vérification de la traduction
    G-->>L: Empreintes identiques
    L-->>S: Bandeau « Checked on 7 January at 10:05 am, identical to the source », l'avis reste
    Note over S,H: Le 9 janvier, la traduction est refaite
    S->>H: Rouvre la copie froide anglaise
    H-->>S: Avis de traduction sans la phrase de retard
```

« Identique » et « en retard » ne parlent pas de la même chose, et la page doit pouvoir montrer les deux à la fois. Cette copie est identique à ce qui est publié : son bandeau le dit, avec le jour de la copie, puis le jour et l'heure de la vérification (réponse Q41, hypothèse H146). Et ce qui est publié est une traduction que sa note source a dépassée : l'avis de traduction le dit. Les deux dates du bandeau sont celles que la traduction porte : le traducteur automatique les a recopiées de la note française le jour où il a traduit, et elles ne disent rien de ce que Michaël a corrigé le 5 janvier (hypothèse H130). Le retard se constate sans rien demander à personne : la traduction retient l'empreinte de sa note source. La copie anglaise a été refaite le 5 janvier alors que la traduction n'avait pas bougé, parce que son avis de traduction devait changer. Si la mise à jour des copies avait échoué ce jour-là, la copie anglaise serait restée celle du 20 décembre, sans la troisième phrase. Avec JavaScript, la page l'aurait ajoutée elle-même : elle voit dans le dépôt public que la note source a changé, la relit, et refait le calcul du traducteur automatique. Elle retirerait la phrase de la même façon si la note source revenait à son texte d'avant (hypothèse H83).

Cas d'utilisation : « Lire en anglais ». Retour à l'analyse : [analyse.md](../analyse.md).
