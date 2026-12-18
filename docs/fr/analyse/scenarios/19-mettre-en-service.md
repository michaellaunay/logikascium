---
titre: "CF Scénario 19 : Mettre les copies froides en service"
type: scenario
numero: 19
cas_utilisation: 5
acteur_principal: "Auteur"
nature: "nominal"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-18
metadata_verifiees: false
crud:
  Périmètre:
    C: [1]
  Note publique:
    R: [3, 8]
  Dessin:
    R: [3]
  Copie froide:
    C: [3]
    R: [7, 8, 9]
  Sommaire:
    C: [3]
    R: [7]
  Registre des copies:
    C: [3]
    R: [8, 9]
  Plan du site:
    C: [3]
  Compte rendu:
    C: [4, 8]
    R: [4, 8]
  Consignes aux robots:
    C: [5]
  Page introuvable:
    C: [5]
  Page d'accueil:
    U: [6]
---
# **Mettre les copies froides en service**
## Résumé
Le premier jour, le site n'a aucune copie froide, ni plan du site, ni consignes aux robots. Michaël règle le périmètre, lance la première mise à jour des copies dans son exemplaire du dépôt du site, relit le résultat, le fait envoyer par la commande, qui le refait d'abord, puis fait ce qu'aucun programme ne peut faire à sa place : imposer HTTPS chez l'hébergeur et soumettre le site aux moteurs de recherche.

## Acteurs en jeu
- **Michaël** : l'auteur.
- **Générateur de copies** : fait la première mise à jour des copies, puis l'envoie.
- **GitHub** : donne le dépôt public ; reçoit le dépôt du site.
- **Hébergeur** : met le site en ligne ; reçoit le réglage HTTPS.
- **Moteur de recherche** : reçoit l'adresse du site et de son plan.

## Prérequis
- Nous sommes le 1er décembre 2026. Le générateur de copies et le lecteur de notes modifié sont prêts, et la recette est passée.
- Le périmètre compte 148 notes et 16 dessins qui portent un en-tête de note. Aucune note n'y a de traduction.
- Le site n'a ni plan du site, ni consignes aux robots, ni page introuvable.
- La note d'index de l'analyse de Kunereti ne reçoit plus la même adresse qu'une autre note : Michaël l'a renommée dans son coffre, ou il a déclaré pour elle une exception dans les réglages du site.
- Il a noté ce que le moteur de recherche sait aujourd'hui des dix notes qu'il suivra (scénario 20).

## Étapes du scénario
1. Michaël fixe le périmètre : `cours` et `projets`.
2. Il tape `make copies` dans son exemplaire du dépôt du site.
3. Le générateur de copies lit le dépôt public sur GitHub et applique le garde-fou de publication à chaque note. Il crée les 164 copies froides, trace à part le dessin trop lourd pour une page, crée les sommaires français, le registre des copies et le plan du site.
4. Le générateur de copies écrit le compte rendu, que Michaël lit : « Copies froides : 164 créées, 0 refaite, 0 supprimée, 0 inchangée. Pages nouvelles : 164, dont la liste est dans le registre des copies. Anglais : aucune traduction dans le périmètre. 1 copie dépasse 2 Mo : cours/Obsidian OSIA… Rien n'a été envoyé. »
5. Il ajoute au site les deux fichiers écrits pour l'occasion : les consignes aux robots et la page introuvable.
6. Il corrige la page d'accueil : ses liens vers des notes du périmètre visent maintenant les copies froides, ses liens vers les dossiers `cours` et `projets` visent les sommaires, et le message qu'elle affiche sans JavaScript donne les liens vers les sommaires.
7. Sur son poste, il ouvre trois copies froides dans son navigateur, sans JavaScript puis avec, et parcourt les sommaires.
8. Il enregistre ce qu'il a écrit lui-même aux étapes 1, 5 et 6. Puis il tape `make copies POUSSER=1`. Le générateur de copies refait la mise à jour, à partir du dépôt public tel que GitHub le donne à cet instant. Rien n'a changé depuis l'étape 3 : chaque fichier est bien celui que le registre des copies décrit. Il enregistre alors les copies froides et envoie le tout à GitHub. Le compte rendu se termine par « Envoi au dépôt du site : fait. »
9. L'hébergeur met le site en ligne. Michaël tape `make copies EN_LIGNE=1` : la commande lui dit que le site sert bien ce qui a été envoyé. Sur le site en ligne, il ouvre un ancien lien vers le lecteur de notes. Le lecteur de notes lit le registre des copies et le conduit à la copie froide.
10. Dans les réglages de l'hébergeur, il impose HTTPS : toute adresse du site demandée sans chiffrement est désormais renvoyée à son adresse chiffrée.
11. Il soumet le site et son plan aux moteurs de recherche, dans les outils qu'ils fournissent pour cela.
12. Dans son coffre, il indique à la chaîne de publication où se trouve l'exemplaire du dépôt du site réservé à la mise à jour des copies.
13. À partir de ce jour, quand Michaël tape `make publier POUSSER=1`, la chaîne de publication enchaîne sur la mise à jour des copies (scénario 12).

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant M as Michaël
    participant Gen as Générateur de copies
    participant G as GitHub
    participant H as Hébergeur
    participant Mot as Moteur de recherche
    M->>M: Écrit le périmètre
    M->>Gen: make copies
    Gen->>G: Lit le dépôt public
    Gen->>Gen: 164 copies, sommaires, registre, plan du site
    Gen-->>M: Compte rendu, 164 créées, rien d'envoyé
    M->>M: Consignes aux robots, page introuvable, page d'accueil
    M->>Gen: make copies POUSSER=1
    Gen->>G: Relit le dépôt public, rien n'a changé
    Gen->>G: Enregistre et envoie le dépôt du site
    G->>H: Le site est mis en ligne
    M->>H: Impose HTTPS
    M->>Mot: Soumet le site et son plan
    M->>M: Dit à la chaîne de publication où est le dépôt du site
```

Ce scénario n'était pas dans la première liste : c'est la matrice CRUD qui l'a réclamé, parce qu'aucun scénario ne créait le registre des copies, le plan du site, les consignes aux robots ni la page introuvable. La première mise à jour se fait à la main et sans envoi automatique, pour que Michaël puisse regarder les pages nouvelles avant de les montrer : il en ouvre quelques-unes, et la liste de toutes est dans le registre des copies. Il ne les envoie pas lui-même pour autant : à l'étape 8, la commande refait tout à partir du dépôt public du moment, et n'envoie que si rien n'a changé depuis sa relecture. Ce jour-là, la chaîne de publication n'est pas encore reliée au site : une note retirée pendant la relecture n'aurait fait bouger ni le site, ni rien de ce que Michaël regarde, et sa copie serait partie avec les autres (hypothèse H106). Les étapes 10 et 11 ne peuvent pas être confiées à un programme : l'une demande les droits du propriétaire du site, l'autre de prouver qu'on le possède.

Cas d'utilisation : « Mettre à jour les copies ». Retour à l'analyse : [analyse.md](../analyse.md).
