---
titre: "CF Scénario 05 : Lire une copie identique à l'original"
type: scenario
numero: 5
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
    R: [2, 4, 7]
  Note publique:
    R: [3, 4]
---
# **Lire une copie identique à l'original**
## Résumé
Karim, administrateur système, cherche un cours sur Docker. Un moteur de recherche lui propose la page du site. JavaScript fonctionne dans son navigateur : la page fait sa vérification, constate qu'elle est identique à l'original, et son bandeau donne alors la source de la note à la place du jour de la copie. À l'écran, rien d'autre ne bouge.

## Acteurs en jeu
- **Karim** : le visiteur.
- **Hébergeur** : sert la copie froide.
- **Lecteur de notes** : le programme de la page ; fait la vérification.
- **GitHub** : dit où en est le dépôt public.

## Prérequis
- Nous sommes le 8 décembre 2026. Le cours « Docker » n'a pas changé depuis la mise en service du 1er décembre (scénario 19) : sa copie froide date de ce jour-là.
- Le moteur de recherche a retenu la page (scénario 4).

## Étapes du scénario
1. Karim cherche « cours docker rootless buildkit » dans un moteur de recherche et clique sur le résultat intitulé « Docker ».
2. L'hébergeur lui sert la copie froide, à l'adresse `/note/fr/cours/docker.html`. Karim voit aussitôt le bandeau de copie (« **Copie du 1er décembre 2026.** … ») et le texte du cours : il peut commencer à lire.
3. Le lecteur de notes demande à GitHub si le dépôt public a changé, puis la liste de ses fichiers avec leur empreinte.
4. Il compare les empreintes que la copie froide a retenues, celle de la note et celles de ce qu'elle inclut, à celles du dépôt public. Elles sont identiques.
5. Le bandeau change de texte : « La source de cette note est sur mon dépôt GitHub : `https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Docker.md`, créée le 27 janvier 2023 et mise à jour le 31 août 2026. » L'adresse est un lien, qui mène à la note sur GitHub. Le texte du cours n'est pas retouché ; la page ne saute pas.
6. Le lecteur de notes met en couleurs les blocs de code (hypothèse H78).
7. Karim clique sur le lien « Les namespaces Linux ». La copie froide de ce cours s'affiche ; trois minutes ont passé, le lecteur de notes ne réinterroge pas GitHub et fait sa vérification avec la liste qu'il a gardée. Le bandeau de cette autre copie change de même : il donne l'adresse de ce cours dans le dépôt public, et ses deux dates.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant K as Karim
    participant H as Hébergeur
    participant L as Lecteur de notes
    participant G as GitHub
    K->>H: Ouvre /note/fr/cours/docker.html
    H-->>K: Copie froide, bandeau de copie
    L->>G: Le dépôt public a-t-il changé ?
    G-->>L: Liste des fichiers et de leurs empreintes
    L->>L: Compare aux empreintes retenues par la copie
    L-->>K: Bandeau « La source de cette note est sur mon dépôt GitHub », ses deux dates
    L-->>K: Met le code en couleurs
```

C'est le cas de loin le plus fréquent : après une publication réussie, toutes les copies froides sont identiques à leur original. La vérification doit donc être discrète. Depuis le 26 décembre 2026, le bandeau ne dit plus la copie « conforme » : il dit où est la source de la note, dans les mots que l'auteur a donnés ce jour-là, et c'est le texte d'une note remplacée (réponses Q39 et Q40, hypothèses H130, H131 et H145). Karim lit dès la deuxième étape ; ce qui suit ne déplace rien sous ses yeux, même quand le bandeau gagne une ligne. Le bandeau ne donne plus le jour ni l'heure de la vérification : une page restée ouverte jusqu'au lendemain dit encore vrai, puisqu'elle ne dit rien de l'instant. Le pied de page, lui, garde le jour de la copie : c'est encore elle que Karim lit. Une liste gardée ne sert qu'à confirmer : si elle avait montré une différence, le lecteur de notes aurait réinterrogé GitHub avant de rien changer à l'écran (hypothèse H20).

Cas d'utilisation : « Lire la note à jour ». Retour à l'analyse : [analyse.md](../analyse.md).
