---
titre: "CF Scénario 23 : Lire une note qui n'a pas encore sa copie"
type: scenario
numero: 23
cas_utilisation: 3
acteur_principal: "Visiteur"
nature: "panne"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-26
date_modification: 2026-12-26
metadata_verifiees: false
crud:
  Page introuvable:
    R: [2, 3]
  Note publique:
    R: [4, 6]
  Copie froide:
    R: [8]
  Diagramme:
    R: [7]
---
# **Lire une note qui n'a pas encore sa copie**
## Résumé
Michaël vient de publier un nouveau cours, « Podman », et en donne aussitôt l'adresse à Karim. L'hébergeur n'a pas encore mis la copie froide en ligne : l'adresse ne mène à aucun fichier. La page introuvable retrouve la note dans le dépôt public et conduit Karim au lecteur de notes, qui l'affiche comme il affichait les notes avant les copies froides. Dix minutes plus tard, la même adresse sert la copie.

## Acteurs en jeu
- **Karim** : le visiteur. JavaScript fonctionne sur son poste.
- **Hébergeur** : n'a pas encore la copie ; sert la page introuvable, puis le lecteur de notes.
- **Lecteur de notes** : affiche la note, lue sur GitHub.
- **GitHub** : donne la liste des fichiers du dépôt public, puis l'original.

## Prérequis
- Nous sommes le 6 décembre 2026. Michaël vient de publier deux nouveaux cours, dont « Podman » (scénario 12) : la note est dans le dépôt public, et sa copie froide vient de partir au dépôt du site.
- L'hébergeur met quelques minutes à mettre en ligne ce qu'il reçoit : il ne sert pas encore cette copie.
- Michaël écrit à Karim l'adresse du cours : `https://www.logikascium.com/note/fr/cours/podman.html`.

## Étapes du scénario
1. Karim clique sur l'adresse reçue.
2. L'hébergeur n'a aucun fichier à cette adresse : il répond « introuvable » et sert la page introuvable.
3. La page introuvable reconnaît une adresse de la forme de celle d'une copie. Karim lit « Recherche de la note… » à la place du texte de la page.
4. Elle demande à GitHub la liste des fichiers du dépôt public, y trouve la note `cours/Podman.md`, dont le chemin donne cette adresse, et lit son en-tête : la note est publique.
5. Elle conduit Karim au lecteur de notes, et lui remet ce qu'elle a vérifié. La barre d'adresse montre maintenant l'adresse du lecteur de notes.
6. Le lecteur de notes écrit « Chargement… ». Il demande à GitHub où en est le dépôt public, y lit le texte de l'original, vérifie de nouveau que la note est publique, et la met en forme.
7. Karim lit le cours, comme il lisait une note avant les copies froides : le texte d'abord, puis les diagrammes, à mesure qu'ils sont tracés.
8. Dix minutes plus tard, Karim clique de nouveau sur l'adresse reçue. L'hébergeur lui sert la copie froide du cours, sous son bandeau de copie ; la vérification la trouve identique à l'original (scénario 5).

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant K as Karim
    participant H as Hébergeur
    participant P as Page introuvable
    participant L as Lecteur de notes
    participant G as GitHub
    K->>H: Ouvre /note/fr/cours/podman.html
    H-->>K: Réponse « introuvable », page introuvable
    P-->>K: « Recherche de la note… »
    P->>G: Demande la liste des fichiers du dépôt public
    G-->>P: cours/Podman.md s'y trouve
    P->>G: Lit l'en-tête de la note
    G-->>P: La note est publique
    P->>L: Conduit au lecteur de notes, avec ce qu'elle a vérifié
    L-->>K: « Chargement… »
    L->>G: Demande où en est le dépôt public
    G-->>L: La même publication
    L->>G: Lit le texte de l'original
    G-->>L: Texte du cours
    L-->>K: La note, mise en forme dans le navigateur
    K->>H: Rouvre l'adresse, dix minutes plus tard
    H-->>K: Copie froide du cours
```

C'est la réponse Q9, que la réponse Q36 a confirmée le 25 décembre 2026 : une note publique dont le site n'a pas la copie s'affiche comme avant les copies froides, avec le message qui dit le chargement, et sa mise en forme se fait dans le navigateur. La copie est là pour accélérer, non pour tenir la place de la note : tant qu'elle manque, Karim ne reste pas devant une page introuvable. Le cas est rare et court, puisque la copie se fait à la publication ; la règle vaut pour toute note publique, hors périmètre compris (hypothèse H128). Le scénario concède trois choses. La note se lit à l'adresse du lecteur de notes, et non à l'adresse demandée : c'est une lecture de la réponse, que soumet la question 52 du [besoin](../../elicitation/besoin.md). Le trajet pose trois questions à GitHub, sur les soixante de l'heure : deux pour la page introuvable, une pour le lecteur de notes. Et sans JavaScript, la page introuvable garde son texte : rien, sur ce site, ne peut aller chercher une note sans programme. L'ordre dans lequel le lecteur de notes affiche ce qu'il calcule est celui d'aujourd'hui, et l'auteur l'a confirmé le 26 décembre 2026 : afficher dès qu'il y a du texte, mettre en forme en affichant, ne pas faire attendre (réponse Q37, hypothèse H143).

Cas d'utilisation : « Lire la note à jour ». Retour à l'analyse : [analyse.md](../analyse.md).
