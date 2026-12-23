---
titre: "CF Scénario 08 : Ouvrir la copie d'une note retirée entre-temps"
type: scenario
numero: 8
cas_utilisation: 3
acteur_principal: "Visiteur"
nature: "contestation"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-23
metadata_verifiees: false
crud:
  Copie froide:
    R: [2, 4]
  Note publique:
    R: [3]
  Sommaire:
    R: [5, 6]
---
# **Ouvrir la copie d'une note retirée entre-temps**
## Résumé
Michaël a retiré une note, mais la mise à jour des copies n'a pas abouti : la copie froide est encore sur le site. Karim l'ouvre depuis un marque-page. La page constate que l'original n'existe plus, masque le texte de la copie et le dit. Pour qui a JavaScript, la page montre l'état du jour ; et l'état du jour est que la note n'est plus là.

## Acteurs en jeu
- **Karim** : le visiteur.
- **Hébergeur** : sert encore la copie froide.
- **Lecteur de notes** : constate le retrait.
- **GitHub** : donne la liste des fichiers du dépôt public.

## Prérequis
- Nous sommes le 18 janvier 2027. Michaël a retiré la note « Lulilo : sujet de stage » et publié (étapes 1 et 2 du scénario 16).
- Cette fois, l'envoi des copies au dépôt du site a échoué, comme au scénario 13 : la copie froide de la note est encore servie.

## Étapes du scénario
1. Karim ouvre son marque-page, `/note/fr/projets/lulilo/lulilo-sujet-de-stage.html`.
2. L'hébergeur lui sert la copie froide, avec son bandeau de copie.
3. Le lecteur de notes fait la vérification : la note n'est plus dans le dépôt public.
4. Il masque le titre, la fiche de la note, la table des matières et le texte ; plus rien dans la page ne nomme la note. Le bandeau change de texte : « **Cette note n'est plus publiée à cette adresse.** Son auteur l'a retirée ou renommée ; la copie qui se trouvait ici a été masquée. » Un lien suit : « Sommaire des projets ».
5. Karim clique sur « Sommaire des projets ». L'hébergeur lui sert le sommaire, qui date du 12 janvier (scénario 15) et cite encore la note.
6. Le lecteur de notes fait la vérification du sommaire et en enlève la ligne de la note.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant K as Karim
    participant H as Hébergeur
    participant L as Lecteur de notes
    participant G as GitHub
    K->>H: Ouvre la copie froide de la note retirée
    H-->>K: Copie froide, encore sur le site
    L->>G: Liste des fichiers du dépôt public
    G-->>L: La note n'y est plus
    L-->>K: Masque le texte
    L-->>K: Bandeau « Cette note n'est plus publiée »
    K->>H: Ouvre le sommaire des projets
    L-->>K: Enlève la ligne de la note
```

Ce scénario répond à une contestation possible : « vous avez retiré cette note, et votre site la montre encore ». Avec JavaScript, non. Sans JavaScript, oui, jusqu'à la mise à jour des copies suivante : c'est le délai accepté à la question Q2. Un robot qui n'exécute pas JavaScript continue lui aussi de lire la copie pendant ce délai. D'où l'importance du compte rendu du scénario 13, qui dit à l'auteur que le site n'a pas suivi. Le bandeau dit « retirée ou renommée » parce que la page ne peut pas faire la différence : quand la note n'est plus à sa place dans le dépôt public, rien sur le site ne dit encore où elle est allée. Le sommaire, lui, se corrige et montre la note sous son nouveau nom, si elle en a un. C'est le prix de ce choix : une note seulement renommée est masquée de la même façon, jusqu'à la mise à jour des copies suivante (hypothèse H16). L'auteur a accepté ce prix le 22 décembre 2026 : la note renommée reçoit alors sa copie (réponse Q11). Une note déplacée sans changer de nom échappe à ce sort : la page la retrouve par son nom, reconnaît son identifiant et l'affiche (scénario 21). Le même bandeau s'affiche quand la note est encore dans le dépôt public mais n'y est plus déclarée publique (scénario 14, hypothèse H82). Il s'affiche aussi quand une autre note, d'un autre identifiant, a pris la place de l'original : la page ne montre jamais une note sous l'adresse et la date de copie d'une autre (hypothèse H97). Une copie anglaise suit la même règle quand c'est sa note française qui est retirée : avec JavaScript, elle est masquée elle aussi, sans attendre la mise à jour des copies (hypothèse H110).

Cas d'utilisation : « Lire la note à jour ». Retour à l'analyse : [analyse.md](../analyse.md).
