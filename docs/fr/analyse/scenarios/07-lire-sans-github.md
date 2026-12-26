---
titre: "CF Scénario 07 : Lire une copie quand GitHub ne répond pas"
type: scenario
numero: 7
cas_utilisation: 3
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
  Copie froide:
    R: [2, 4, 6]
  Diagramme:
    R: [5]
---
# **Lire une copie quand GitHub ne répond pas**
## Résumé
Karim est au bureau, où le réseau filtre une partie de GitHub. La page ne peut pas faire sa vérification. Elle ne casse pas : la copie froide reste, et son bandeau dit qu'elle n'a pas pu être vérifiée. Le résultat est le même quand GitHub est en panne, ou quand il refuse de répondre à un poste qui l'a trop interrogé.

## Acteurs en jeu
- **Karim** : le visiteur.
- **Hébergeur** : sert la copie froide.
- **Lecteur de notes** : tente la vérification.
- **GitHub** : ne répond pas.

## Prérequis
- La mise à jour des copies du 6 décembre 2026 a réussi (scénario 12). Le cours « Les namespaces Linux » n'a pas changé depuis la mise en service du 1er décembre.
- Depuis le poste de Karim, GitHub ne répond pas aux questions du lecteur de notes.

## Étapes du scénario
1. Karim ouvre l'adresse `/note/fr/cours/les-namespaces-linux.html`.
2. L'hébergeur lui sert la copie froide. Karim voit le bandeau de copie (« **Copie du 1er décembre 2026.** … ») et le texte : il commence à lire.
3. Le lecteur de notes demande à GitHub si le dépôt public a changé. Au bout de huit secondes, il n'a pas de réponse et renonce.
4. Le texte reste celui de la copie froide. Le bandeau change de texte : « **Copie du 1er décembre 2026.** Elle n'a pas pu être vérifiée. La source de cette note est sur mon dépôt GitHub : `https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Docker.md`. » L'adresse de la source reste à sa place, sans les dates de la note.
5. Le lecteur de notes met quand même le code en couleurs et trace les diagrammes : ces deux tâches ne dépendent pas de GitHub (hypothèse H78).
6. Karim ouvre un autre cours. La copie froide s'affiche avec le même bandeau, qui dit qu'elle n'a pas pu être vérifiée ; le lecteur de notes ne réinterroge pas GitHub avant cinq minutes.
7. Karim clique, dans le bandeau, sur l'adresse de la source. Son navigateur lui dit que la page est inaccessible : il sait que le blocage vient de son réseau.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant K as Karim
    participant H as Hébergeur
    participant L as Lecteur de notes
    participant G as GitHub
    K->>H: Ouvre la copie froide
    H-->>K: Copie froide, bandeau de copie
    L->>G: Le dépôt public a-t-il changé ?
    Note over L,G: Pas de réponse en huit secondes
    L-->>K: Bandeau « Copie du 1er décembre 2026. Elle n'a pas pu être vérifiée »
    L-->>K: Code en couleurs, diagrammes tracés
```

La copie froide sert aussi à cela : le site reste lisible quand GitHub ne l'est pas, ce qui n'est pas le cas du lecteur de notes d'aujourd'hui. Le bandeau ne prétend rien : il ne dit pas la copie identique à l'original, il ne dit pas qu'elle est périmée, il dit ce que la page n'a pas pu faire. Ce texte est une proposition de l'agent, sur le modèle de celui que l'auteur a préféré le 23 décembre 2026 (réponse Q23, hypothèse H138). Depuis le 26 décembre 2026, il finit par la phrase qui donne la source de la note, sans ses dates : la page n'a rien pu vérifier (réponse Q41, hypothèse H146). GitHub n'accepte que soixante questions par heure d'un même poste : un visiteur assidu, ou plusieurs derrière la même connexion, tombent dans ce scénario sans aucune panne. Une salle de cours de trente postes y tombe en une minute. Un refus ou une erreur de GitHub n'est jamais lu comme un retrait : seul un dépôt public qui répond, et où la note manque, mène au scénario 8.

Cas d'utilisation : « Lire la note à jour ». Retour à l'analyse : [analyse.md](../analyse.md).
