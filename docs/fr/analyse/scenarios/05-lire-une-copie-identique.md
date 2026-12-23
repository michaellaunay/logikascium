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
date_modification: 2026-12-23
metadata_verifiees: false
crud:
  Copie froide:
    R: [2, 4, 7]
  Note publique:
    R: [3, 4]
---
# **Lire une copie identique à l'original**
## Résumé
Karim, administrateur système, cherche un cours sur Docker. Un moteur de recherche lui propose la page du site. JavaScript fonctionne dans son navigateur : la page fait sa vérification, constate qu'elle est identique à l'original, et le dit dans son bandeau. À l'écran, rien d'autre ne bouge.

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
5. Le bandeau change de texte : « **Copie du 1er décembre 2026.** Conforme à la version GitHub vérifiée le 8 décembre 2026 à 15 h 32. » Le lien « Consulter l'original sur GitHub » reste à sa place. Le texte du cours n'est pas retouché ; la page ne saute pas.
6. Le lecteur de notes met en couleurs les blocs de code (hypothèse H78).
7. Karim clique sur le lien « Les namespaces Linux ». La copie froide de ce cours s'affiche ; trois minutes ont passé, le lecteur de notes ne réinterroge pas GitHub et fait sa vérification avec la liste qu'il a gardée. Le bandeau de cette autre copie indique lui aussi : « … Conforme à la version GitHub vérifiée le 8 décembre 2026 à 15 h 32. »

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
    L-->>K: Bandeau « Copie du 1er décembre. Conforme à la version vérifiée le 8 à 15 h 32 »
    L-->>K: Met le code en couleurs
```

C'est le cas de loin le plus fréquent : après une publication réussie, toutes les copies froides sont identiques à leur original. La vérification doit donc être discrète. Le bandeau dit la copie « conforme », et non plus « à jour » : c'est le texte que l'auteur a préféré le 23 décembre 2026 (réponse Q23, hypothèse H138). Karim lit dès la deuxième étape ; ce qui suit ne déplace rien sous ses yeux. Le jour et l'heure affichés sont ceux de la dernière réponse de GitHub, pas ceux de l'ouverture de la page : une page restée ouverte jusqu'au lendemain dit encore vrai. Une liste gardée ne sert qu'à confirmer : si elle avait montré une différence, le lecteur de notes aurait réinterrogé GitHub avant de rien changer à l'écran (hypothèse H20).

Cas d'utilisation : « Lire la note à jour ». Retour à l'analyse : [analyse.md](../analyse.md).
